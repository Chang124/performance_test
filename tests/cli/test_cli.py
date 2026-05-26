import ast
import json
from bson import ObjectId
import pytest
from repos.elk_repo import wait_get_workflow_logs
from seed_data.seed_current_alarm import seed_current_alarm
from repos.current_alarm_repo import save_current_alarm
from models.current_alarm import CurrentAlarm


@pytest.mark.usefixtures("mongo_client")
def test_seed_current_alarm_success(request):
    """
    Test seeding and saving a CurrentAlarm successfully.
    Steps:
        1. Seed a CurrentAlarm with a specific workflow_id.
        2. Save to MongoDB.
        3. Verify alarm is saved with correct fields.
        4. Check workflow logs in ELK for this alarm.
        5. Assert log fields and status.
    """
    request.node.description = "Happy Case - Test CLI"
    request.node.input_data = "command: show version | match Junos"
    request.node.expected_outcome = "Output only include Junos line"

    workflow_id = "69aa798ad3809e81df3ef776"
    alarm = seed_current_alarm(workflow_id)
    alarm = save_current_alarm(alarm)
    alarm_in_db = CurrentAlarm.objects(id=alarm.id).first()
    wf_log = wait_get_workflow_logs(str(alarm.id), timeout=120)

    for i, log in enumerate(wf_log, 1):
        print(f"\n--- LOG #{i} ---")
        for k, v in log.items():
            print(f"{k}: {v}")

    assert alarm_in_db is not None, "Alarm was not saved in MongoDB."
    assert alarm_in_db.highestSeverity == "WARNING", f"Expected highestSeverity 'WARNING', got '{alarm_in_db.highestSeverity}'"
    assert alarm_in_db.workflowId == ObjectId(workflow_id), f"Expected workflow_id '{workflow_id}', got '{alarm_in_db.workflowId}'"
    assert wf_log, "No workflow log found in ELK for this alarm."

    alarm_logs = [log for log in wf_log if log.get("alarm_id") == str(alarm.id)]
    assert alarm_logs, "No workflow log entry for this alarm."

    final_log = alarm_logs[-1]
    assert final_log.get("status") in ("SUCCESS", "FAIL"), f"Unexpected status: {final_log.get('status')}"

    details = final_log.get("details")
    assert details, "No CLI details found in workflow log"

    cli_output = ast.literal_eval(details)
    assert isinstance(cli_output, list)
    assert cli_output, "CLI output list is empty"

    result = cli_output[0]["rs"]
    assert cli_output[0]["status"] is True
    assert "Junos:" in result
    assert "JUNOS-EVO OS" in result


# pytest tests/cli/test_cli.py -v
# pytest tests/cli/test_cli.py --html=reports/cli_report.html --self-contained-html