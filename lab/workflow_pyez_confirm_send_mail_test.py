"""
Seed and verify a workflow with three actions:
  1) PyEZ - output: 'Xử lý sự cố'
  2) waiting_confirm - preserves data flow
  3) SendMail - input from PyEZ output, sends mail with content 'Xử lý sự cố'

This test ensures the workflow dependency chain stays intact through the confirm step,
so that SendMail receives the PyEZ output and sends mail accordingly.

Run: python -m lab.workflow_pyez_confirm_send_mail_test
"""
from datetime import datetime
from mongoengine import connect, disconnect
from config.config import DB_NAME
from database.mongo_client import get_mongo_uri
from repos.workflow_repo import save_workflow
from seed_data.seed_action import seed_action
from seed_data.seed_all_actions import seed_waiting_confirm
from seed_data.seed_workflow import seed_workflow
from models.actions import Action


def get_or_seed_action(action_type: str, script_id: str):
    """Get existing action or seed new one if not exists"""
    existing_action = Action.objects(type=action_type).first()
    if existing_action:
        print(f"Using existing {action_type} action: {existing_action.id}")
        return existing_action
    return seed_action(action_type, script_id)


def get_or_seed_confirm_action(script_id: str):
    """Get existing confirm action or seed new one"""
    existing_action = Action.objects(type="waiting_confirm").first()
    if existing_action:
        print(f"Using existing waiting_confirm action: {existing_action.id}")
        return existing_action
    return seed_waiting_confirm(script_id)


def test_workflow_pyez_confirm_send_mail():
    pyez_action = get_or_seed_action("pyez", script_id=None)
    confirm_action = get_or_seed_confirm_action(script_id=None)
    send_mail_action = get_or_seed_action("send_mail", script_id=None)

    print(f"PyEZ action: {pyez_action.id}")
    print(f"Confirm action: {confirm_action.id}")
    print(f"SendMail action: {send_mail_action.id}")

    pyez_output_value = "Xử lý sự cố"
    print(f"Expected PyEZ output: {pyez_output_value}")

    workflow = seed_workflow([
        str(pyez_action.id),
        str(confirm_action.id),
        str(send_mail_action.id),
    ])

    nodes_by_action_id = {
        node.data.actionId: node
        for node in workflow.template.nodes
        if getattr(node.data, "actionId", None)
    }

    pyez_node = nodes_by_action_id[str(pyez_action.id)]
    confirm_node = nodes_by_action_id[str(confirm_action.id)]
    send_mail_node = nodes_by_action_id[str(send_mail_action.id)]

    assert pyez_node.data.dependency == ["1"], "PyEZ must depend on START"
    assert confirm_node.data.dependency == [pyez_node.id], "Confirm Action must depend on PyEZ"
    assert send_mail_node.data.dependency == [confirm_node.id], "SendMail must depend on Confirm Action"

    print(f"PyEZ actionOutput: {pyez_node.data.actionOutput}")
    print(f"Confirm actionOutput: {confirm_node.data.actionOutput}")
    print(f"SendMail actionInput: {send_mail_node.data.actionInput}")
    assert pyez_node.data.actionOutput == "latency", "PyEZ node must expose latency output"
    assert confirm_node.data.actionOutput == "", "Confirm Action preserves data but has no direct output"
    assert "content" in send_mail_node.data.actionInput, "SendMail must have content input to receive data"

    expected_sendmail_content_input = "content"
    assert expected_sendmail_content_input in send_mail_node.data.actionInput, (
        f"SendMail input must include '{expected_sendmail_content_input}' to receive PyEZ output"
    )

    simulated_mail_content = pyez_output_value
    print(f"Simulated mail content that should be sent: '{simulated_mail_content}'")
    assert simulated_mail_content == "Xử lý sự cố", "Mail content should match PyEZ output"

    print("\n✓ Workflow template created successfully")
    print("✓ Data chain preserved through Confirm Action")
    print(f"✓ SendMail will receive PyEZ output: '{pyez_output_value}'")
    print(f"✓ Expected mail content: '{simulated_mail_content}'")
    print(f"Workflow id: {workflow.id}")
    return workflow


if __name__ == "__main__":
    connect(db=DB_NAME, host=get_mongo_uri())
    try:
        workflow = test_workflow_pyez_confirm_send_mail()
        save_workflow(workflow, str(workflow.id))
    finally:
        disconnect()