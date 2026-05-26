import ast
import json
import os
from bson import ObjectId
import pytest
from repos.elk_repo import wait_get_workflow_logs
from seed_data.seed_current_alarm import seed_current_alarm
from repos.current_alarm_repo import save_current_alarm
from models.current_alarm import CurrentAlarm

# Load test data from project root data/ folder
DATA_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "data",
    "workflow_cases.json",
)

with open(DATA_FILE, encoding="utf-8") as f:
    test_data = json.load(f)


@pytest.mark.parametrize(
    "case",
    test_data,
    ids=[c["workflow_id"] for c in test_data],
)
def test_workflow_happy_case(case, request):
    """
    Test execution of a linear workflow: START → A1 → A2 → A3 → END
    """
    workflow_id = case["workflow_id"]

    request.node.description = case["description"]
    request.node.input_data = case["input"]
    request.node.expected_outcome = case["expected"]

    alarm = seed_current_alarm(workflow_id)
    alarm = save_current_alarm(alarm)
    alarm_in_db = CurrentAlarm.objects(id=alarm.id).first()
    wf_logs = wait_get_workflow_logs(str(alarm.id), timeout=120)

    print("\n===== WORKFLOW LOGS =====")
    for i, log in enumerate(wf_logs, 1):
        print(f"\n--- LOG #{i} ---")
        print(json.dumps(log, indent=2, ensure_ascii=False))

    assert alarm_in_db is not None, "Alarm was not saved in MongoDB."
    assert alarm_in_db.workflowId == ObjectId(workflow_id), \
        f"Expected workflow_id '{workflow_id}', got '{alarm_in_db.workflowId}'"
    assert wf_logs, "No workflow logs found in ELK."

    alarm_logs = [log for log in wf_logs if log.get("alarm_id") == str(alarm.id)]
    assert alarm_logs, "No workflow logs for this alarm."

    alarm_in_db.reload()
    import time
    timeout = 30
    elapsed = 0
    interval = 5

    while alarm_in_db.status not in ("PAUSE", "DONE") and elapsed < timeout:
        time.sleep(interval)
        elapsed += interval
        alarm_in_db.reload()

    assert alarm_in_db.status in ("PAUSE", "DONE"), \
        f"Unexpected status: {alarm_in_db.status}"

    if alarm_in_db.status == "PAUSE":
        print("\nWorkflow paused. Simulating user confirm...")
        alarm_in_db.automation_status = "RESUME"
        alarm_in_db.status = "PROCESSING"
        alarm_in_db.save()

        elapsed = 0
        while alarm_in_db.automation_status != "DONE" and elapsed < timeout:
            time.sleep(interval)
            elapsed += interval
            alarm_in_db.reload()

        assert alarm_in_db.automation_status == "DONE", \
            "Workflow did not complete after RESUME"

    wf_logs = wait_get_workflow_logs(str(alarm.id), timeout=120)
    alarm_logs = [log for log in wf_logs if log.get("alarm_id") == str(alarm.id)]
    assert alarm_logs, "No logs found after workflow completion."

    final_log = alarm_logs[-1]
    assert alarm_in_db.workflowId == ObjectId(workflow_id), \
        f"Expected workflow_id '{workflow_id}', got '{alarm_in_db.workflowId}'"
    assert final_log.get("status") in ("SUCCESS", "FAIL"), \
        f"Unexpected workflow status: {final_log.get('status')}"

    details = final_log.get("details", "")
    if final_log["status"] == "FAIL":
        assert details, "Workflow FAIL nhưng không có details"
    elif final_log["status"] == "SUCCESS":
        parsed = ast.literal_eval(details)
        assert all(r.get("status") for r in parsed)


# pytest tests/confirm/confirm_test.py --html=reports/confirm_report.html --self-contained-html
# pytest -k PyEZ -v tests/confirm/confirm_test.py --html=reports/confirm_report.html --self-contained-html