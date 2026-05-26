import json
from models.actions import Action, Input, Output
from datetime import datetime
from seed_data.seed_action import save_action


def seed_multi_pyez(script_id=None):
    """
    Tạo base action multi_pyez với input là list_device (list dict) và output (dict)
    """
    # Chuẩn bị input
    list_device_value = [
        {
            "host": "118.70.0.137",
            "type": "cli",
            "command": "show interfaces | match up",
            "retry": 3
        }
    ]    
   
    inputs = [
        Input(
            field="list_device",
            type="Array",
            defaultValue=list_device_value,
            required=True
        )
    ]




    outputs = [
        Output(
            field="output_name",
            type="String",
            description="CLI command output"
        )
    ]




    action = Action(
        name="Test 6",
        type = "pyez_multi",
        group="process_data",
        description="Execute CLI command via Netmiko/Paramiko with pipe support",
        inputs=inputs,
        outputs = outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )


    return save_action(action)


def seed_multi_pyez_parametrize(script_id=None, seed_data=None):
    inputs = []
    for i in seed_data.get("inputs", []):
        dv = i["defaultValue"]
        # Giữ nguyên list_device, còn các field khác thì dump nếu là list/dict
        if i["field"] in ["list_device", "command"]:
            default_value = dv
        else:
            default_value = json.dumps(dv) if isinstance(dv, (dict, list)) else dv


        inputs.append(
            Input(
                field=i["field"],
                type=i["type"],
                defaultValue=default_value,
                required=i["required"]
            )
        )


    outputs = [
        Output(
            field=o["field"],
            type=o["type"],
            description=o.get("description", "")
        ) for o in seed_data.get("outputs", [])
    ]


    action = Action(
        name=seed_data.get("name", "multi_pyez"),
        type=seed_data.get("type", "pyez_multi"),
        group=seed_data.get("group", "Query device info"),
        description=seed_data.get("description", ""),
        inputs=inputs,
        outputs=outputs,
        approvalStatus=seed_data.get("approvalStatus", "approved"),
        isActive=seed_data.get("isActive", True),
        isDeleted=seed_data.get("isDeleted", False),
        scriptId=script_id,
        createdAt=datetime.now()
    )


    return save_action(action)