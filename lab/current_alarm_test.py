from seed_data.seed_current_alarm import seed_current_alarm
from repos.current_alarm_repo import save_current_alarm


from mongoengine import connect, disconnect
from config.config import DB_NAME
from database.mongo_client import get_mongo_uri
from mongoengine.connection import get_db


if __name__ == "__main__":
    connect(db=DB_NAME, host=get_mongo_uri())
    print("Connected to DB:", get_db().name)


    workflow_id = '69f175972d149717718d64be'
    alarm = seed_current_alarm(workflow_id)
    alarm = save_current_alarm(alarm)
    print("CurrentAlarm inserted with id:", alarm.id)
    disconnect()


# python -m lab.current_alarm_test


# cli = '69aa798ad3809e81df3ef776'


# 2 actions confirm = 69a94672e251b75e1d54002c


# 3 actions: multi - confirm - multi = 69a78c2861ebe7b2c894389d


# pyez: 69ae27073cc8c48198231a11, 69f087e53a5803423c12d132


# send_mail: 69aaaae3c8a8225aab396bea


# rest_call: 69aaab1f102c503f665c7e60, 69f1bfec668e86eef3880d8a


# data_processing: 69aaaba4484893cefcb73f1f, 69f17e5957cd4588302afe8c


# data_extract: 69aaab444dcce75ede9fcd2e,


# netconf: 69ae343fe7d99b0ae9de65a7,


# jinja: 69aaabe981dafe74dc4c2ac4,


# ping: 69aaac05c1c687dd2087846b,


# update_alarm: 69aaac1627f3f105cceb4a7f