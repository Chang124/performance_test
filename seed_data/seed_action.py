from datetime import datetime
from models.actions import Action, create_approval_detail, create_search_text, Input, Output
from models.action_schema import build_inputs, build_outputs
from repos.action_repo import save_action
import json


# Insert ACTION
def seed_action(action_type: str, script_id: str):
    action_name = f"Test_{action_type}_{datetime.now().strftime('%Y%m%d%H%M%S')}"


    action = Action(
        approvalDetail=create_approval_detail(),
        approvalStatus="under_review",
        createdAt=datetime.now(),
        createdBy="67cecf4af2f84dcc8e97b35d",
        description=f"Seed for {action_type}",
        group="query_device_info",
        inputs=build_inputs(action_type),
        isActive=True,
        isDeleted=False,
        name=action_name,
        newInputs=[],
        newOutputs=[],
        nextApprovalOrder=1,
        outputs=build_outputs(action_type),
        type=action_type,
        updatedAt=datetime.now(),
        updatedBy="67cecf4af2f84dcc8e97b35d",
        scriptId=script_id,
        searchableText=create_search_text()
    )
    return save_action(action)