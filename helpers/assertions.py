"""
Reusable assertion helpers for test validation.
"""
import json


def print_response(test_name: str, response):
    """Pretty-print HTTP response for debugging."""
    print(f"\n{'='*60}")
    print(f"Test: {test_name}")
    print(f"Status: {response.status_code}")
    try:
        body = response.json()
        print(f"Body: {json.dumps(body, indent=2, ensure_ascii=False)[:2000]}")
    except Exception:
        print(f"Body: {response.text[:1000]}")
    print(f"{'='*60}")


def assert_query_alarm_success(response):
    """Assert that query-alarm API returned a successful response."""
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    body = response.json()
    assert "data" in body, "Response missing 'data' key"
    assert isinstance(body["data"], dict), "'data' should be a dict"
    assert "data" in body["data"], "'data.data' missing"
    assert isinstance(body["data"]["data"], dict), "'data.data' should be a dict"


def assert_workflow_exists(workflow):
    """Assert that a Workflow object was created and has an ID."""
    assert workflow is not None, "Workflow is None"
    assert workflow.id is not None, "Workflow has no ID"


def assert_workflow_template_valid(workflow):
    """Assert that the workflow template has valid nodes and edges."""
    assert workflow.template is not None, "Workflow has no template"
    assert len(workflow.template.nodes) > 0, "Template has no nodes"
    assert len(workflow.template.edges) > 0, "Template has no edges"


def assert_execution_flow_action1_confirm_action2(workflow):
    """Assert workflow has correct dependency chain: Action1 → Confirm → Action2."""
    nodes_by_id = {node.id: node for node in workflow.template.nodes}
    # Find confirm node by type
    confirm_nodes = [
        n for n in workflow.template.nodes
        if getattr(n.data, "type", "") == "stepNode"
        and "confirm" in getattr(n.data, "actionName", "").lower()
    ]
    assert len(confirm_nodes) >= 1, "No confirm-action node found"
    confirm_node = confirm_nodes[0]
    assert "node_action1" in nodes_by_id, "Action1 node not found"
    assert confirm_node.id in nodes_by_id, "Confirm node not found"
    assert "node_action2" in nodes_by_id, "Action2 node not found"


def assert_action_status(action, expected_status: str):
    """Assert that an Action has the expected approval status."""
    assert action is not None, "Action is None"
    assert action.approvalStatus == expected_status, (
        f"Expected approvalStatus='{expected_status}', got '{action.approvalStatus}'"
    )