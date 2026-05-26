from models.alarm_impact_network import AlarmImpact


def save_alarm_impact(alarm_impact: AlarmImpact, alarm_id: str):
    """Lưu alarm vào DB"""
    alarm_impact.save()
    print(f"[Mongo] Alarm Impact saved with id: {alarm_impact.id} with alarmId: {alarm_id}")
    return alarm_impact
