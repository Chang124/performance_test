"""
DEPRECATED: This file contains phase_4 references and is kept for reference only.
Use tests/scripts/ for equivalent functionality.
"""
import pytest
from seed_data.seed_action_log import log as log_data
from repos.elk_repo import insert_log
from repos.action_repo import update_action_with_log
from models.actions import Action
from seed_data.seed_action import seed_action


def test_log_action():
    # Step 0: Seed
    action = seed_action(script_id=None)
    action_id = str(action.id)

    # Step 1: Insert log vào ES
    log_data['actionId'] = str(action_id)
    log_id = insert_log(log_data)

    # Step 2: Update action trong Mongo với log_id
    update_action_with_log(log_id, action_id)

    # Step 3: Kiểm tra lại
    action = Action.objects(id=action_id).first()
    action.reload()
    assert action.scriptId == log_id

# python -m pytest lab/log_action_test.py -v
# pytest lab/log_action_test.py -v --html=report/log_action_test_report.html --self-contained-html