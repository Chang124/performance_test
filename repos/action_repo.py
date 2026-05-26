from models.actions import Action
from datetime import datetime
import json


def save_action(action: Action):
    """Lưu action vào DB"""
    action.save()
    print(f"[Mongo] Action saved with id: {action.id}, scriptId={action.scriptId}")
    # print("Full action document:")
    # print(json.dumps(action.to_mongo().to_dict(), indent=2, default=str))
    return action


# log lấy actionId từ Mongo nên chắc chắn phải có actionId trong Mongo để update scriptId
def update_action_with_log(log_id: str, action_id: str):
    """Update action trong Mongo với scriptId = log_id"""
    action = Action.objects(id=action_id).first()
    if action:
        action.scriptId = log_id
        action.updatedAt = datetime.now()
        action.save()
        print(f"[Mongo] Updated action {action.id} with scriptId={log_id}")
    else:
        print(f"[Mongo] Action {action_id} not found")