from datetime import datetime
from models.workflow import Workflow, create_input, create_output, create_approval_history, create_template, SearchableText
from repos.workflow_repo import save_workflow


def seed_workflow(action_id: list[str]):
    """Seed a simple workflow with given action IDs."""
    from datetime import datetime
    workflow_name = f"Workflow_{datetime.now().strftime('%Y%m%d%H%M%S')}"

    workflow = Workflow(
        name=workflow_name,
        description="Workflow seed example",
        inputs=create_input(),
        outputs=create_output(),
        approvalHistory=create_approval_history(),
        approvalStatus="draft",
        isActive=True,
        isDeleted=False,
        createdAt=datetime.now(),
        createdBy=None,
        updatedAt=datetime.now(),
        updatedBy=None,
        version=1,
        template=create_template(action_id),
        searchableText=[
            SearchableText(field="name"),
            SearchableText(field="approvalStatus", value="draft"),
        ],
    )
    return save_workflow(workflow, action_id)


def seed_workflow_parametrize(action_map: dict, workflow_data: dict) -> Workflow:
    """
    Seed workflow from a pre-built data dict (used by multi-action tests).
    """
    workflow = Workflow(
        name=workflow_data["name"],
        description=workflow_data.get("description", ""),
        version=workflow_data.get("version", 1),
        template=workflow_data.get("template"),
        approvalStatus=workflow_data.get("approvalStatus", "approved"),
        isActive=workflow_data.get("isActive", True),
        createdAt=datetime.now(),
        updatedAt=datetime.now(),
    )
    return save_workflow(workflow, str(workflow.id))