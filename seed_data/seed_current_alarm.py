from datetime import datetime
from bson import ObjectId


from models.current_alarm import CurrentAlarm, create_error_detail


def seed_current_alarm(workflow_id: str) -> CurrentAlarm:


    alarm_id = ObjectId()


    alarm = CurrentAlarm(
        id=alarm_id,
        automation_status="NEW",
        createdAt=datetime.now(),
        updatedAt=datetime.now(),
        deviceIp="172.27.163.230",
        hostName="Test-Phase4",
        errorDetails=create_error_detail(workflow_id),
        errorEntity="FPC0",
        fingerprint="FPC0|172.27.163.230",
        # highestSeverity="WARNING",
        lastTriggeredTime=datetime.now(),
        logFile="",
        status="NEW",
        triggerAuto=True,
        # workflowId
    )
    return alarm


def seed_current_alarms(workflow_id: str, total: int = 5000):


    now = datetime.now()


    return [
        CurrentAlarm(
            id=ObjectId(),
            automation_status="DONE",
            createdAt=now,
            updatedAt=now,
            deviceIp=f"172.27.163.{(i % 254) + 1}",
            hostName=f"Test-Phase4-{i}",
            errorDetails=create_error_detail(workflow_id),
            errorEntity=f"FPC{i}",
            fingerprint=f"FPC{i}|172.27.163.{(i % 254) + 1}",
            lastTriggeredTime=now,
            logFile="",
            status="NEW",
            triggerAuto=True,
        )
        for i in range(total)
    ]
