"""
Lab test file for quick testing of workflow with all 11 actions
Run: python -m lab.workflow_multi_action_test
"""
from mongoengine import connect, disconnect
from config.config import DB_NAME
from database.mongo_client import get_mongo_uri
from mongoengine.connection import get_db

from seed_data.seed_all_actions import (
    seed_cli_execution_command,
    seed_configuration_templating,
    seed_pypi,
    seed_netconf_if,
    seed_rest_client,
    seed_ssh_client,
    seed_snmp_if,
    seed_syslog_ai,
    seed_custom_prompt_ai,
    seed_py_tools_runai,
    seed_multi_pyez,
    seed_confirm_action,
)
from seed_data.seed_workflow import seed_workflow_parametrize
from models.workflow import Workflow
from helpers.assertions import (
    assert_workflow_exists,
    assert_workflow_template_valid,
    assert_execution_flow_action1_confirm_action2,
    assert_action_status,
)


def create_workflow_with_action(action_seed_func, action_name):
    """Create a workflow: Action1 → Confirm → Action2"""
    # Seed actions
    action1 = action_seed_func(script_id=None)
    confirm_action = seed_confirm_action(script_id=None)
    action2 = seed_cli_execution_command(script_id=None)

    print(f"\n{'='*80}")
    print(f"Testing: {action_name} → Confirm → CliExecutionCommand")
    print(f"{'='*80}")
    print(f"Action1: {action1.id} ({action1.type})")
    print(f"Confirm: {confirm_action.id} ({confirm_action.type})")
    print(f"Action2: {action2.id} ({action2.type})")

    action_map = {
        f"Test 1 {action_name}": str(action1.id),
        "Confirm Action": str(confirm_action.id),
        f"Test 2 CliExecutionCommand": str(action2.id),
    }

    workflow_data = {
        "name": f"Workflow: {action_name} → Confirm → CliExecutionCommand",
        "description": f"Multi-action workflow test for {action_name}",
        "version": 1,
        "template": {
            "nodes": [
                {
                    "id": "1",
                    "type": "input",
                    "data": {"actionId": "1", "label": {"props": {"children": "START"}}},
                    "position": {"x": 100, "y": 150},
                },
                {
                    "id": "node_action1",
                    "type": "stepNode",
                    "data": {
                        "actionName": f"Test 1 {action_name}",
                        "actionId": str(action1.id),
                        "label": f"Action1: {action_name}",
                        "dependency": ["1"],
                        "type": "stepNode",
                    },
                    "position": {"x": 300, "y": 150},
                },
                {
                    "id": "node_confirm",
                    "type": "stepNode",
                    "data": {
                        "actionName": "Confirm Action",
                        "actionId": str(confirm_action.id),
                        "label": "Confirm Action",
                        "dependency": ["node_action1"],
                        "type": "stepNode",
                    },
                    "position": {"x": 550, "y": 250},
                },
                {
                    "id": "node_action2",
                    "type": "stepNode",
                    "data": {
                        "actionName": "Test 2 CliExecutionCommand",
                        "actionId": str(action2.id),
                        "label": "Action2: CliExecutionCommand",
                        "dependency": ["node_confirm"],
                        "type": "stepNode",
                    },
                    "position": {"x": 800, "y": 150},
                },
                {
                    "id": "3",
                    "type": "output",
                    "data": {"actionId": "3", "label": {"props": {"children": "END"}}},
                    "position": {"x": 1050, "y": 150},
                },
            ],
            "edges": [
                {"id": "e1", "source": "1", "target": "node_action1", "data": {"edgeType": "success"}},
                {"id": "e2", "source": "node_action1", "target": "node_confirm", "data": {"edgeType": "success"}},
                {"id": "e3", "source": "node_confirm", "target": "node_action2", "data": {"edgeType": "success"}},
                {"id": "e4", "source": "node_action2", "target": "3", "data": {"edgeType": "success"}},
            ],
            "viewport": {"x": 28.66, "y": 233.37, "zoom": 0.95},
        },
        "approvalStatus": "approved",
        "isActive": True,
    }

    workflow = seed_workflow_parametrize(action_map, workflow_data)

    assert_workflow_exists(workflow)
    assert_workflow_template_valid(workflow)

    nodes_by_id = {node.id: node for node in workflow.template.nodes}
    assert nodes_by_id["node_action1"].data.dependency == ["1"]
    assert nodes_by_id["node_confirm"].data.dependency == ["node_action1"]
    assert nodes_by_id["node_action2"].data.dependency == ["node_confirm"]

    print(f"\n✓ Workflow created successfully: {workflow.id}")
    print(f"✓ Dependency chain verified: Action1 → Confirm → Action2")
    print(f"✓ All assertions passed for {action_name}")

    return workflow


if __name__ == "__main__":
    connect(db=DB_NAME, host=get_mongo_uri())
    print(f"[Mongo] Connected to {get_db().name}")

    try:
        action_configs = [
            (seed_cli_execution_command, "CliExecutionCommand"),
            (seed_configuration_templating, "ConfigurationTemplating"),
            (seed_pypi, "PyPI"),
            (seed_netconf_if, "NetconfIf"),
            (seed_rest_client, "RestClient"),
            (seed_ssh_client, "SshClient"),
            (seed_snmp_if, "SnmpIf"),
            (seed_syslog_ai, "SyslogAI"),
            (seed_custom_prompt_ai, "CustomPromptAI"),
            (seed_py_tools_runai, "PyToolsRunai"),
            (seed_multi_pyez, "MultiPyez"),
        ]

        workflows_created = []
        for action_func, action_name in action_configs:
            try:
                workflow = create_workflow_with_action(action_func, action_name)
                workflows_created.append((action_name, workflow.id))
            except Exception as e:
                print(f"✗ Failed to create workflow for {action_name}: {str(e)}")
                import traceback
                traceback.print_exc()

        print(f"\n{'='*80}")
        print(f"SUMMARY: {len(workflows_created)}/{len(action_configs)} workflows created successfully")
        print(f"{'='*80}")
        for action_name, workflow_id in workflows_created:
            print(f"✓ {action_name}: {workflow_id}")

    finally:
        disconnect()
        print("\n[Mongo] Disconnected")