import uuid


from mongoengine import (
    Document, EmbeddedDocument,
    StringField, BooleanField, IntField, DateTimeField,
    ObjectIdField, ListField, EmbeddedDocumentField, FloatField, DictField, DynamicField
)
# seed import
from datetime import datetime
from models.actions import Action
from seed_data.seed_action_multi import seed_multi_pyez


meta = {"collection": "workflows"}


# Define approvalHistory
class ApprovalHistory(EmbeddedDocument):
    status = StringField()
    note = StringField()
    approver = ObjectIdField()
    timestamp = DateTimeField()




# Define inputs
class InputField(EmbeddedDocument):
    field = StringField(required=True)
    type = StringField()
    defaultValue = StringField()
    description = StringField()
    _id = ObjectIdField()




# Define outputs
class OutputField(EmbeddedDocument):
    field = StringField(required=True)
    type = StringField()
    description = StringField()
    _id = ObjectIdField()


# Define searchableText
class SearchableText(EmbeddedDocument):
    field = StringField()
    value = StringField()


# Define template.node.data
class TemplateNodeData(EmbeddedDocument):
    label = DynamicField()
    actionName = StringField()
    actionId = StringField()
    type = StringField() # loại của node đó
    description = StringField()
    actionInput = StringField()
    actionOutput = StringField()
    dependency = ListField(StringField()) # là rằng buộc để node chạy


# Define template.node - Khai báo sau vì có ảnh hưởng tới template.data
class TemplateNode(EmbeddedDocument):
    id = StringField()
    type = StringField() # loại của node đó - giống cái ở node.data
    sourcePosition = StringField()
    targetPosition = StringField()
    data = EmbeddedDocumentField(TemplateNodeData)
    position = DictField()
    style = DictField()
    measured = DictField()
    selected = BooleanField(default=False)


# Define template.edge - Khai báo sau vì có ảnh hưởng tới template.node
class TemplateEdge(EmbeddedDocument):
    source = StringField() # id node trước
    sourceHandle = StringField() # id node sau
    target = StringField()
    targetHandle = StringField()
    markerEnd = DictField()
    type = StringField()
    data = DictField()
    style = DictField()
    id = StringField()


# Define template.viewport
class TemplateViewport(EmbeddedDocument):
    x = FloatField()
    y = FloatField()
    zoom = FloatField()


# Define template - tổng quát (node + edge + viewport)
class Template(EmbeddedDocument):
    nodes = ListField(EmbeddedDocumentField(TemplateNode))
    edges = ListField(EmbeddedDocumentField(TemplateEdge))
    viewport = EmbeddedDocumentField(TemplateViewport)


# Define previousWorkflow - khai báo SAU vì có ảnh hưởng tới template
class PreviousWorkflow(EmbeddedDocument):
    name = StringField()
    description = StringField()
    version = IntField()
    inputs = ListField(EmbeddedDocumentField(InputField))
    outputs = ListField(EmbeddedDocumentField(OutputField))
    template = EmbeddedDocumentField(Template)
    isActive = BooleanField(default=False)
    approvalStatus = StringField()
    approvalBy = ObjectIdField()
    approvalHistory = ListField(EmbeddedDocumentField(ApprovalHistory))
    nextApprovalLevel = IntField()
    isDeleted = BooleanField(default=False)
    createdAt = DateTimeField()
    createdBy = ObjectIdField()
    updatedAt = DateTimeField()
    updatedBy = ObjectIdField()
    deletedAt = DateTimeField()
    deletedBy = ObjectIdField()
    searchableText = ListField(EmbeddedDocumentField(SearchableText))


# Define Worflow
class Workflow(Document):
    meta = meta
    # _id tự gen
    name = StringField(required=True)
    __v = IntField()
    approvalBy = ObjectIdField()
    approvalHistory = ListField(EmbeddedDocumentField(ApprovalHistory))
    approvalStatus = StringField()
    createdAt = DateTimeField()
    createdBy = ObjectIdField()
    deletedAt = DateTimeField()
    deletedBy = ObjectIdField()
    description = StringField()
    inputs = ListField(EmbeddedDocumentField(InputField))
    isActive = BooleanField(default=False)
    isDeleted = BooleanField(default=False)
    nextApprovalLevel = IntField()
    outputs = ListField(EmbeddedDocumentField(OutputField))
    previousWorkflow = EmbeddedDocumentField(PreviousWorkflow)
    searchableText = ListField(EmbeddedDocumentField(SearchableText))
    template = EmbeddedDocumentField(Template)
    updatedAt = DateTimeField()
    updatedBy = ObjectIdField()
    version = IntField()




# Seed field
def create_approval_history():
    # Approval history
    approval_history1 = [
        ApprovalHistory(
            status="draft",
            note=None,
            approver=None,
            timestamp=datetime(2025, 7, 31, 4, 0, 47, 905000)
        ),
        ApprovalHistory(
            status="approved",
            note="Test",
            approver=None,
            timestamp=datetime(2025, 8, 7, 8, 54, 1, 131000)
        )
    ]
    return approval_history1


def create_input():
    # Inputs & Outputs
    inputs1 = [
        InputField(
            field="fingerprint",
            type="Array",
            defaultValue="FPC0|118.70.0.137",
            description=""
        )
    ]
    return inputs1


def create_output():
    outputs1 = [
        OutputField(
            field="output_name",
            type="String",
            description="output"
        )
    ]
    return outputs1


# Template Viewport
def create_template_viewport():
    viewport1 = TemplateViewport(
        x=28.66,
        y=233.37,
        zoom=0.95
    )
    return viewport1


# Random id của các node
def generate_node_id():
    return uuid.uuid4().hex[:6]


# Template
def create_template(action_ids: list[str]) -> Template:


    START_ID = "1"
    END_ID = "3"


    actions = Action.objects(id__in=action_ids)
    action_map = {str(a.id): a for a in actions}


    # Tạo nodes
    nodes = []
    edges = []
    action_node_map = {}


    # START node
    nodes.append(
        TemplateNode(
            id=START_ID,
            type="input",
            sourcePosition="right",
            data=TemplateNodeData(
                label={"props": {"children": "START"}}
            ),
            position={"x": 100, "y": 150},
            style={"background": "#4caf50", "color": "white"}
        )
    )
    # Loop actions
    previous_node_id = START_ID
    x_position = 300


    # Tạo node cho từng action trong action_ids, nối edge theo thứ tự
    for index, action_id in enumerate(action_ids):
        action = action_map.get(str(action_id))


        if not action:
            raise ValueError(f"Action not found: {action_id}")


        node_id = generate_node_id()
        action_node_map[str(action.id)] = node_id


        # dependency = action chạy trước trong flow
        dependency = [previous_node_id]


        nodes.append(
            TemplateNode(
                id=node_id,
                type="stepNode",
                sourcePosition="right",
                targetPosition="left",
                position={"x": x_position, "y": 150},
                data=TemplateNodeData(
                    label=action.name,
                    actionName=action.name,
                    actionId=str(action.id),
                    type="stepNode",
                    description=action.description,
                    actionInput=",".join([i.field for i in action.inputs]),
                    actionOutput=",".join([o.field for o in action.outputs]),
                    dependency=dependency,
                ),
                style={"background": "#2196f3", "color": "white"}
            )
        )


        if previous_node_id == START_ID:  # START node
            edges.append(
                TemplateEdge(
                    id=f"edge_{previous_node_id}_{node_id}",
                    source=previous_node_id,
                    target=node_id,
                    targetHandle="target-left",
                    data={"edgeType": "success"},
                    markerEnd={"type": "arrowclosed"},
                    type="customedge",
                    style={"stroke": "green"}
                )
            )
        else:
            edges.append(
                TemplateEdge(
                    id=f"edge_{previous_node_id}_{node_id}",
                    source=previous_node_id,
                    sourceHandle="source-right-success",
                    target=node_id,
                    targetHandle="target-left",
                    markerEnd={"type": "arrowclosed"},
                    type="customedge",
                    data={"edgeType": "success"},
                    style={"stroke": "green"}
                )
            )


        previous_node_id = node_id
        x_position += 250


        # Thêm failure edge từ action 1 sang action 2
    if len(action_ids) >= 2:
        source_node = action_node_map[str(action_ids[0])]
        target_node = action_node_map[str(action_ids[1])]


        edges.append(
            TemplateEdge(
                id=f"edge_failure_{source_node}_{target_node}",
                source=source_node,
                sourceHandle="source-right-failure",
                targetHandle="target-left",
                target=target_node,
                markerEnd={"type": "arrowclosed"},
                type="customedge",
                data={"edgeType": "failure"},
                style={"stroke": "red"}
            )
        )
    # END
    nodes.append(
        TemplateNode(
            id=END_ID,
            type="output",
            targetPosition="left",
            data=TemplateNodeData(
                label={"props": {"children": "END"}}
            ),
            position={"x": x_position, "y": 150},
            style={"background": "#f44336", "color": "white"}
        )
    )


    edges.append(
        TemplateEdge(
            id=f"edge_{previous_node_id}_{END_ID}",
            source=previous_node_id,
            target=END_ID,
            markerEnd={"type": "arrowclosed"},
            data={"edgeType": "success"},
            type="customedge",
            style={"stroke": "green"}
        )
    )
    template1 = Template(nodes=nodes, edges=edges, viewport=create_template_viewport())
    return template1