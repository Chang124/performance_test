import datetime
log_ur1 = {
        "actionId" : None,
        "scriptContent" : """output["success"] = True
output["rs"] = None""",
          "time" : datetime.datetime.now()
}


log_ur2 = {
        "actionId" : None,
        "scriptContent" : """print(data),
output['success'] = True
output['rs'] = {
    "device": {
        "fingerprint": data["fingerprint"],
        "deviceFunc": data["deviceFunc"],
        "deviceModel": data["deviceModel"],
    },
    "impact_data": data["impact_data"]}""",
          "time" : datetime.datetime.now()
}


log_ur2_4 = {
        "actionId" : None,
        "scriptContent" : """print(data),
output['rs'] = {
    "device": {
        "fingerprint": data["fingerprint"],
        "deviceFunc": data["deviceFunc"],
        "deviceModel": data["deviceModel"],
    },
    "impact_data": data["impact_data"]}""",
          "time" : datetime.datetime.now()
}


log_ur3 = {
        "actionId" : None,
        "scriptContent" : """data["url_test"] = "http://localhost:9200"
output["success"] = True
output["rs"] = data["url_test"]""",
        "time" : datetime.datetime.now()
}


log_ur3_2 = {
        "actionId" : None,
        "scriptContent" : """data["url_test"] = "http://localhost:9200
output["success"] = True
output["rs"] = data["url_test"]""",
        "time" : datetime.datetime.now()
}


log_ur3_3 = {
        "actionId" : None,
        "scriptContent" : """output["success"] = True
output["rs"] = None""",
        "time" : datetime.datetime.now()
}


log_ur3_4 = {
        "actionId" : None,
        "scriptContent" : """data["url_test"] = "http://localhost:9999"
output["success"] = True
output["rs"] = data["url_test"]""",
        "time" : datetime.datetime.now()
}
