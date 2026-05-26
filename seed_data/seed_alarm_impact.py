from datetime import datetime
from bson import ObjectId
from seed_data.seed_current_alarm import seed_current_alarm
from repos.alarm_impact_repo import save_alarm_impact
from models.alarm_impact_network import (
    AlarmImpact,
    create_aggregate_impact_summary,
    create_analysis_after_simulation,
    create_analysis_before_simulation,
    create_current_alarm_id,
    create_fix_commands,
    create_logical_impact_summary,
    create_physical_impact_summary,
)


def seed_alarm_impact():
    alarm_impact = AlarmImpact(
        aggregate_impact_summary=create_aggregate_impact_summary(),
        analysis_after_simulation=create_analysis_after_simulation(),
        analysis_before_simulation=create_analysis_before_simulation(),
        createdAt=datetime.now(),
        currentAlarmId=create_current_alarm_id(),
        fix_commands=create_fix_commands(),
        logical_impact_summary=create_logical_impact_summary(),
        physical_impact_summary=create_physical_impact_summary(),
    )
    return save_alarm_impact(alarm_impact, str(alarm_impact.currentAlarmId))


def seed_alarm_impact_parametrize(alarm_id: str, seed_data: dict):
    """
    Tạo AlarmImpact từ test data, gắn alarm_id runtime
    """
    alarm_impact = AlarmImpact(
        currentAlarmId=ObjectId(alarm_id),
        analysis_before_simulation=seed_data.get("analysis_before_simulation", {}),
        analysis_after_simulation=seed_data.get("analysis_after_simulation", {}),
        physical_impact_summary=seed_data.get("physical_impact_summary", []),
        aggregate_impact_summary=seed_data.get("aggregate_impact_summary", []),
        logical_impact_summary=seed_data.get("logical_impact_summary", []),
        fix_commands=seed_data.get("fix_commands", []),
        createdAt=datetime.now(),
    )
    return save_alarm_impact(alarm_impact, alarm_id)