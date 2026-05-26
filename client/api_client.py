import requests
from config.config import BASE_API_URL


# api impact (1)
def query_alarm(
    headers,
    from_time,
    to_time,
    device=None,
    error_entity=None,
):
    params = {
        "from": from_time,
        "to": to_time,
        "device": device,
        "errorEntity": error_entity,
    }


    # remove None params
    params = {k: v for k, v in params.items() if v is not None}


    return requests.get(
        f"{BASE_API_URL}/api/v1/alarms/query-alarm",
        headers=headers,
        params=params,
        verify=False,
    )
