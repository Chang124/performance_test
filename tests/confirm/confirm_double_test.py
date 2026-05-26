import time
from bson import ObjectId
import pytest


from repos.elk_repo import wait_get_workflow_logs
from seed_data.seed_current_alarm import seed_current_alarm
from repos.current_alarm_repo import save_current_alarm
from models.current_alarm import CurrentAlarm


@pytest.mark.xfail(reason="Knowing: confirm action does not complete change status to DONE")
def test_workflow_double_confirm(request):


    # ===== Metadata cho pytest-html =====
    description = "Workflow START → CONFIRM → CONFIRM → END"
    input_data = "2 confirm actions, user confirms"
    expected = "Confirm pauses workflow but does not generate logs"


    request.node.description = description
    request.node.input_data = input_data
    request.node.expected_outcome = expected


    # ===== Seed Alarm =====
    workflow_id = "69a94672e251b75e1d54002c"
    alarm = seed_current_alarm(workflow_id)
    alarm = save_current_alarm(alarm)


    alarm_in_db = CurrentAlarm.objects(id=alarm.id).first()


    assert alarm_in_db is not None, "Alarm not saved in MongoDB"
    assert alarm_in_db.workflowId == ObjectId(workflow_id)


    # ===== Check logs =====
    wf_logs = wait_get_workflow_logs(str(alarm.id), timeout=30)


    alarm_logs = [
        log for log in wf_logs
        if log.get("alarm_id") == str(alarm.id)
    ]


    print(f"Workflow logs count: {len(alarm_logs)}")


    assert len(alarm_logs) == 0, \
        "Confirm workflow should not generate logs"


    # ===== Handle Confirm automatically =====
    alarm_in_db.reload()


    timeout = 120
    interval = 5
    elapsed = 0


    while elapsed < timeout:


        if alarm_in_db.status == "PAUSE":


            print("Workflow paused → Auto RESUME")


            alarm_in_db.automation_status = "RESUME"
            alarm_in_db.status = "PROCESSING"
            alarm_in_db.save()


        elif alarm_in_db.automation_status == "DONE":
            break


        time.sleep(interval)
        elapsed += interval
        alarm_in_db.reload()


    assert alarm_in_db.automation_status == "DONE", "Workflow did not complete"
    assert alarm_in_db.status == "DONE", "Alarm not marked as DONE"


# pytest tests/confirm/confirm_double_test.py -v --html=reports/confirm_double_report.html --self-contained-html
