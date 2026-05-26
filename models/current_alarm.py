from mongoengine import (
    DictField, Document, EmbeddedDocument, ObjectIdField,
    StringField, DateTimeField, BooleanField,
    ListField, IntField, EmbeddedDocumentField
)
from datetime import datetime


meta = {"collection": "current_alarms"}


#  Define Error detail
class ErrorDetail(EmbeddedDocument):
    name = StringField(required=True)
    severity = StringField(required=True)
    description = StringField()
    workflowId = ObjectIdField(required=True)
    relatedAlerts = ListField(StringField())
    firstTriggeredTime = DateTimeField()
    lastTriggeredTime = DateTimeField()
    occurrences = IntField(default=1)
    createdAt = DateTimeField()
    updatedAt = DateTimeField()


SEVERITY_RANK = {
    "CRITICAL": 5,
    "MAJOR": 4,
    "WARNING": 3,
    "MINOR": 2,
    "INFO": 1,
}


def create_highest_severity(error_details: list[ErrorDetail]) -> str | None:
    """Trả về severity cao nhất từ list errorDetails"""
    if not error_details:
        return None
    else:
        highest_severity = max(
        error_details,
        key=lambda e: SEVERITY_RANK.get(e.severity, 0)
    ).severity
    return highest_severity




def create_workflow_id(error_details: list[ErrorDetail]) -> str | None:
    """Trả về workflowId của ErrorDetail có severity cao nhất"""
    if not error_details:
        return None
    else:
        highest_workflow = max(
        error_details,
        key=lambda e: SEVERITY_RANK.get(e.severity, 0)
    ).workflowId
    return highest_workflow




def create_logfile(current_alarm_id: str) -> str:
    timestamp = datetime.now().strftime("%y%m%d_%H%M%S")
    return f"{timestamp}_{current_alarm_id}.log"




# Define CurrentAlarm
class CurrentAlarm(Document):
    meta = meta
    # _id tự gen
    automation_status = StringField()
    createdAt = DateTimeField()
    deviceIp = StringField(required=True)
    errorDetails = ListField(EmbeddedDocumentField(ErrorDetail))
    errorEntity = StringField()
    fingerprint = StringField()
    highestSeverity = StringField()
    hostName = StringField()
    lastTriggeredTime = DateTimeField()
    logFile = StringField()
    status = StringField()
    triggerAuto = BooleanField(default=False)
    updatedAt = DateTimeField()
    workflowId = ObjectIdField()
    isManual = BooleanField(default=False)
    stoppedAt = StringField()
    waiting_time = IntField(default=0)
    workflowRunAt = DateTimeField()
    data = DictField()
    pending_nodes = ListField(StringField())
    visited_nodes = ListField(StringField())


    def update_highest_and_workflow(self):
        """Cập nhật lại highestSeverity & workflowId từ errorDetails"""
        self.highestSeverity = create_highest_severity(self.errorDetails)
        self.workflowId = create_workflow_id(self.errorDetails)


    def save(self, *args, **kwargs):
        now = datetime.now()


        if not self.createdAt:
            self.createdAt = now


        self.updatedAt = now
        self.update_highest_and_workflow()


        return super().save(*args, **kwargs)


def create_error_detail(workflow_id: str):
    error_detail1 = [
        ErrorDetail(
            name="XMCHIP:MALLOC: DREF MEMORY PARITY ERROR",
            severity="NOTICE",
            description="XMCHIP.MALLOC: DREF memory parity error on fpc4",
            workflowId="67fe737031ea85a25cbd0563",
            relatedAlerts=["ALARM_118.70.0.120_FPC4_20250418102202_1bb24018"],
            firstTriggeredTime=datetime.now(),
            lastTriggeredTime=datetime.now(),
            occurrences=1,
            createdAt=datetime.now(),
            updatedAt=datetime.now(),
        ),
        ErrorDetail(
            name="XMCHIP:DRAM ECC ERROR SUMMARY",
            severity="WARNING",
            description="XMCHIP:DRAM ECC error summary on fpc4",
            workflowId=workflow_id,
            relatedAlerts=["ALARM_118.70.0.137_FPC4_20250418102301_ee14389e"],
            firstTriggeredTime=datetime.now(),
            lastTriggeredTime=datetime.now(),
            occurrences=1,
            createdAt=datetime.now(),
            updatedAt=datetime.now(),
        )
    ]
    return error_detail1
