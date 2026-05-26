"""
Standalone script to seed a Workflow.
Run: python -m lab.workflow_test
"""
from seed_data.seed_workflow import seed_workflow
from mongoengine import connect, disconnect
from config.config import DB_NAME
from database.mongo_client import get_mongo_uri
from mongoengine.connection import get_db

if __name__ == "__main__":
    connect(db=DB_NAME, host=get_mongo_uri())
    print("Connected to DB:", get_db().name)

    action_id = ['69f1610dd84723b41dd62914', '69f16f076d1ac8fffc079551', '69f1d5671ab813890952b066']
    workflow = seed_workflow(action_id)
    print("Workflow inserted with id:", workflow.id)
    disconnect()

# python -m lab.workflow_test