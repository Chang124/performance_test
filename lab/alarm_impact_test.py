import pytest
from seed_data.seed_alarm_impact import seed_alarm_impact
from models.current_alarm import CurrentAlarm
from models.alarm_impact_network import AlarmImpact


@pytest.mark.testcase(
    input={"seed": "Test Alarm Impact Seed"},
    expected={"exists": True}
)


def test_seed_alarm_impact_insert():
    """Test insert alarm_impact_network và tham chiếu đúng current_alarm"""
    impact = seed_alarm_impact()


    # Lấy alarm đã tạo từ DB
    inserted = AlarmImpact.objects.first()
    assert inserted is not None, "AlarmImpact chưa được insert"


    # Lấy current_alarm đã tạo
    alarm = CurrentAlarm.objects.first()
    assert alarm is not None, "CurrentAlarm chưa được tạo"


    # Kiểm tra tham chiếu currentAlarmId đúng
    assert inserted.currentAlarmId == str(alarm.id), \
        "currentAlarmId trong AlarmImpactNetwork không khớp với CurrentAlarm"
