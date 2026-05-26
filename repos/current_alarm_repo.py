from models.current_alarm import CurrentAlarm
import json


def save_current_alarm(current_alarm: CurrentAlarm) -> CurrentAlarm:
    """Lưu alarm vào DB"""
    current_alarm.save()
    print(f"[Mongo] Curent Alarm saved with id: {current_alarm.id} with workflowId: {current_alarm.workflowId}")
    return current_alarm
