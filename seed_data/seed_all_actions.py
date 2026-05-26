"""
Seed functions cho tất cả 11 action types (tên hàm trùng với action type)
Outputs của tất cả actions chỉ chứa 1 field: `output_name` (type String)
"""
import json
from models.actions import Action, Input, Output
from datetime import datetime
from repos.action_repo import save_action




def seed_multi_pyez(script_id=None):
    """CliExecutionCommand - Execute CLI command via Netmiko"""
    inputs = [
        Input(field="device_host", type="String", defaultValue="118.70.0.137", required=True),
        Input(field="device_type", type="String", defaultValue="junos", required=True),
        Input(field="command", type="String", defaultValue="show interfaces | match up", required=True),
        Input(field="retry", type="Integer", defaultValue=3, required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="CliExecutionCommand",
        type="CliExecutionCommand",
        group="network_operations",
        description="Execute CLI command via Netmiko/Paramiko",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        # scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_ConfigurationTemplating(script_id=None):
    """ConfigurationTemplating - Template-based configuration"""
    inputs = [
        Input(field="template_name", type="String", defaultValue="junos-config", required=True),
        Input(field="template_variables", type="Dictionary", defaultValue={"device": "MX480"}, required=False),
        Input(field="device_target", type="String", defaultValue="118.70.0.125", required=True),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="ConfigurationTemplating",
        type="ConfigurationTemplating",
        group="configuration_management",
        description="Template-based configuration generation and deployment",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_PyPI(script_id=None):
    """PyPI - Python package functions execution"""
    inputs = [
        Input(field="package_name", type="String", defaultValue="netmiko", required=True),
        Input(field="function_name", type="String", defaultValue="ConnectHandler", required=True),
        Input(field="parameters", type="Dictionary", defaultValue={"host": "118.70.0.137"}, required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="PyPI",
        type="PyPI",
        group="python_execution",
        description="Execute Python package functions",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_NetconfIf(script_id=None):
    """NetconfIf - NETCONF interface operations"""
    inputs = [
        Input(field="device_host", type="String", defaultValue="118.70.0.137", required=True),
        Input(field="netconf_operation", type="String", defaultValue="get-config", required=True),
        Input(field="rpc_command", type="String", defaultValue="<get-config/>", required=True),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="NetconfIf",
        type="NetconfIf",
        group="netconf_operations",
        description="NETCONF interface operations for network configuration",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_RestClient(script_id=None):
    """RestClient - REST API calls"""
    inputs = [
        Input(field="api_url", type="String", defaultValue="https://api.example.com/devices", required=True),
        Input(field="http_method", type="String", defaultValue="GET", required=True),
        Input(field="request_body", type="Dictionary", defaultValue={}, required=False),
        Input(field="headers", type="Dictionary", defaultValue={"Authorization": "Bearer token"}, required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="RestClient",
        type="RestClient",
        group="api_integration",
        description="Make REST API calls with configurable headers and body",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_SshClient(script_id=None):
    """SshClient - SSH command execution"""
    inputs = [
        Input(field="ssh_host", type="String", defaultValue="118.70.0.137", required=True),
        Input(field="ssh_user", type="String", defaultValue="admin", required=True),
        Input(field="ssh_password", type="String", defaultValue="password", required=True),
        Input(field="ssh_command", type="String", defaultValue="show system uptime", required=True),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="SshClient",
        type="SshClient",
        group="remote_execution",
        description="Execute commands over SSH connection",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_SnmpIf(script_id=None):
    """SnmpIf - SNMP queries"""
    inputs = [
        Input(field="snmp_host", type="String", defaultValue="118.70.0.137", required=True),
        Input(field="snmp_oid", type="String", defaultValue="1.3.6.1.2.1.1.1.0", required=True),
        Input(field="snmp_version", type="String", defaultValue="2c", required=True),
        Input(field="snmp_community", type="String", defaultValue="public", required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="SnmpIf",
        type="SnmpIf",
        group="monitoring",
        description="Query device information via SNMP protocol",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_SyslogAI(script_id=None):
    """SyslogAI - Syslog analysis with AI"""
    inputs = [
        Input(field="syslog_data", type="String", defaultValue="[Jun  8 09:32:24] ALARM: Line card down", required=True),
        Input(field="analysis_type", type="String", defaultValue="anomaly_detection", required=False),
        Input(field="severity_threshold", type="String", defaultValue="WARNING", required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="SyslogAI",
        type="SyslogAI",
        group="log_analysis",
        description="Analyze syslog messages using AI for anomaly detection",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_CustomPromptAI(script_id=None):
    """CustomPromptAI - LLM-based custom prompt execution"""
    inputs = [
        Input(field="prompt_text", type="String", defaultValue="Analyze the network health", required=True),
        Input(field="model_name", type="String", defaultValue="gpt-4", required=False),
        Input(field="context_data", type="Dictionary", defaultValue={"device": "MX480"}, required=False),
        Input(field="temperature", type="Float", defaultValue=0.7, required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="CustomPromptAI",
        type="CustomPromptAI",
        group="ai_operations",
        description="Execute custom LLM prompts with configurable context",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_PyToolsRunai(script_id=None):
    """PyToolsRunai - Python tools execution with AI"""
    inputs = [
        Input(field="tool_name", type="String", defaultValue="network_analyzer", required=True),
        Input(field="tool_input", type="Dictionary", defaultValue={"targets": ["118.70.0.137"]}, required=True),
        Input(field="ai_assisted", type="Boolean", defaultValue=True, required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="PyToolsRunai",
        type="PyToolsRunai",
        group="python_tools",
        description="Execute Python tools with optional AI assistance",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_MultiPyez(script_id=None):
    """MultiPyez - Multi-device PyEZ operations"""
    inputs = [
        Input(field="list_device", type="Array", defaultValue=[{"host": "118.70.0.137", "type": "cli"}], required=True),
        Input(field="command", type="String", defaultValue="show interfaces", required=True),
        Input(field="retry", type="Integer", defaultValue=3, required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="MultiPyez",
        type="MultiPyez",
        group="process_data",
        description="Execute commands across multiple devices via PyEZ",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




def seed_waiting_confirm(script_id=None):
    """waiting_confirm - Manual approval/confirmation action"""
    inputs = [
        Input(field="confirmation_message", type="String", defaultValue="Please confirm action execution", required=True),
        Input(field="timeout", type="Integer", defaultValue=300, required=False),
        Input(field="approved_by", type="String", defaultValue="admin", required=False),
    ]
    outputs = [Output(field="output_name", type="String", description="")]
    action = Action(
        name="Confirm Action",
        type="waiting_confirm",
        group="approval_control",
        description="Manual approval/confirmation action in workflow",
        inputs=inputs,
        outputs=outputs,
        approvalStatus="approved",
        isActive=True,
        isDeleted=False,
        scriptId=script_id,
        createdAt=datetime.now()
    )
    return save_action(action)




ALL_ACTION_SEEDS = [
    ("CliExecutionCommand", seed_multi_pyez),
    ("ConfigurationTemplating", seed_ConfigurationTemplating),
    ("PyPI", seed_PyPI),
    ("NetconfIf", seed_NetconfIf),
    ("RestClient", seed_RestClient),
    ("SshClient", seed_SshClient),
    ("SnmpIf", seed_SnmpIf),
    ("SyslogAI", seed_SyslogAI),
    ("CustomPromptAI", seed_CustomPromptAI),
    ("PyToolsRunai", seed_PyToolsRunai),
    ("MultiPyez", seed_MultiPyez),
]




def seed_all_actions(script_id=None):
    """Seed tất cả 11 actions và confirm action. Trả về map action_name->id"""
    action_ids = {}
    for action_name, seed_func in ALL_ACTION_SEEDS:
        action = seed_func(script_id=script_id)
        action_ids[action_name] = str(action.id)
        print(f"Seeded {action_name}: {action.id}")


    # Seed confirm action separately
    confirm_action = seed_waiting_confirm(script_id=script_id)
    action_ids["waiting_confirm"] = str(confirm_action.id)
    print(f"Seeded waiting_confirm: {confirm_action.id}")


    return action_ids