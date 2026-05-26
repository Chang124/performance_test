"""
Standalone script to seed an Action for testing.
Run: python -m lab.action_test
"""
import datetime
from mongoengine import connect, disconnect
from config.config import DB_NAME
from database.mongo_client import get_mongo_uri
from seed_data.seed_action import seed_action
from mongoengine.connection import get_db

if __name__ == "__main__":
    connect(db=DB_NAME, host=get_mongo_uri())
    print("Connected to DB:", get_db().name)

    action = seed_action("data_extract", script_id=None)
    print("Action inserted with id:", action.id)
    disconnect()

# python -m lab.action_test