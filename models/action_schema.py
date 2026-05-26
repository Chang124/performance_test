ACTION_SCHEMAS = {
    "pyez_multi": {
        "inputs": [
            {
                "field": "list_device",
                "type": "Array",
                "required": True,
                "defaultValue": [
                    {
                        "host": "172.27.163.230",
                        "type": "ssh",
                        "command": "show version | match Junos",
                        "retry": 3
                    }
                ]
            }
        ],
        "outputs": [
            {
                "field": "output_pyez_multi",
                "type": "String",
                "required": True,
                "description": "CLI command output"
            }
        ]
    },
    "pyez": {
        "inputs": [
            {
                "field": "host",
                "type": "String",
                "required": True,
                "defaultValue": "172.27.163.230"
            },
            {
                "field": "command",
                "type": "String",
                "required": True,
                "defaultValue": "get-alarm-information"
            },
            {
                "field": "type",
                "type": "String",
                "required": True,
                "defaultValue": "get"
            },
            {
                "field": "filter_xml",
                "type": "String",
                "required": True,
                "defaultValue": ""
            },
            {
                "field": "retry",
                "type": "Number",
                "required": True,
                "defaultValue": 3
            }
        ],
        "outputs": [
            {
                "field": "output_pyez",
                "type": "String",
                "required": True,
                "description": "CLI command output"
            }
        ]
    },
    "send_mail": {
        "inputs": [
            {
                "field": "mail_to",
                "type": "String",
                "required": True,
                "defaultValue": "trangnq38@fpt.com"
            },
                {
                "field": "mail_cc",
                "type": "String",
                "required": True,
                "defaultValue": "trangnq38@fpt.com"
            },
            {
                "field": "subject",
                "type": "String",
                "required": True,
                "defaultValue": "System Alert"
            },
            {
                "field": "content",
                "type": "String",
                "required": True,
                "defaultValue": "output_data_extract"
            }
              ],
        "outputs": []
    },
    "rest_call": {
        "inputs": [
            {
                "field": "type",
                "type": "String",
                "required": True,
                "defaultValue": "POST"
            },
            {
                "field": "base_url",
                "type": "String",
                "required": True,
                "defaultValue": "http://172.27.219.50:3000/api/push-netd-message"
            },
            {
                "field": "headers",
                "type": "Object",
                "required": True,
                "defaultValue": {"Authorization": "aaa", "Content-Type": "application/json"}
            },
            {
                "field": "data",
                "type": "Object",
                "required": True,
                "defaultValue": {"txtMessage": "Link down on FPC 1", "accountMails": ["user1@example.com", "user2@example.com"]}
            },
            {
                "field": "params",
                "type": "Object",
                "required": True,
                "defaultValue": {"priority": "high"}
            }
        ],
        "outputs": [
            {
                "field": "output_rest_call",
                "type": "String",
                "required": True,
                "description": "REST API response"
            }
        ]
    },
    "data_processing": {
        "inputs": [],
        "outputs": [
            {
                "field": "output_name",
                "type": "String",
                "required": True,
                "description": "Processed data output"
            }
        ]
    },
    "data_extract": {
        "inputs": [
            {
                "field": "type",
                "type": "String",
                "required": True,
                "defaultValue": "textfsm"
            },
            {
                "field": "template_extract",
                "type": "String",
                "required": True,
                "defaultValue": "Value INTERFACE (Gi[0-9]+/[0-9]+/[0-9]+)\\n\\nStart\\n  ^Interface ${INTERFACE} -> Record"
            },
            {
                "field": "content_extract",
                "type": "String",
                "required": True,
                "defaultValue": "Interface Gi0/0/0 is up\\nInterface Gi0/0/1 is down"
            }
        ],
        "outputs": [
            {
                "field": "output_data_extract",
                "type": "String",
                "required": True,
                "description": "Extracted data output"
            }
        ],
    },
    "netconf": {
        "inputs": [
            {
                "field": "host",
                "type": "String",
                "required": True,
                "defaultValue": "172.27.163.230"
            },
            {
                "field": "command",
                "type": "String",
                "required": True,
                "defaultValue": ""
            },
            {
                "field": "type",
                "type": "String",
                "required": True,
                "defaultValue": "get"
            },
        ],
        "outputs": [
            {
                "field": "output_netconf",
                "type": "String",
                "required": True,
                "description": "Extracted data output"
            }
        ],
    },
    "jinja": {
        "inputs": [
            {
                "field": "jinja_template",
                "type": "String",
                "required": True,
                "defaultValue": "(sample.jinja)"
            },
            {
                "field": "jinja_data",
                "type": "String",
                "required": False,
                "defaultValue": "jinja_data"
            }
        ],
        "outputs": [
            {
                "field": "output_jinja",
                "type": "String",
                "description": "Rendered template output"
            }
        ]
    },
    "ping": {
        "inputs": [
            {
                "field": "host",
                "type": "String",
                "required": True,
                "defaultValue": "192.168.1.1"
            },
        ],
        "outputs": []
    },
    "update_alarm": {
        "inputs": [
            {
                "field": "data_alarm_for_update",
                "type": "Object",
                "required": True,
                "defaultValue": {"status": "NEW"}
            }
        ],
        "outputs": [            
            {
                "field": "output_update_alarm",
                "type": "String",
                "required": True,
                "description": "update alarm status"
            }
        ]
    },
    "waiting_confirm": {
        "inputs": [
            {
                "field": "payload",
                "type": "Object",
                "required": False
            },
            {
                "field": "waiting_time",
                "type": "Integer",
                "required": True,
                "defaultValue": 30
            }
        ],
        "outputs": []
    }
}


from .actions import Input, Output


def build_inputs(action_type: str):
    schema = ACTION_SCHEMAS[action_type]
    return [Input(**item) for item in schema.get("inputs", [])]




def build_outputs(action_type: str):
    schema = ACTION_SCHEMAS[action_type]
    return [Output(**item) for item in schema.get("outputs", [])]