from models.workflow import Workflow


def save_workflow(workflow: Workflow, action_id: str):
    """Lưu workflow vào DB"""
    workflow.save()
    print(f"[Mongo] Workflow saved with id: {workflow.id} with actionId: {action_id}")
    return workflow