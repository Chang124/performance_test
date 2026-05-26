from mongoengine import (
    Document, EmbeddedDocument,
    StringField, BooleanField, IntField, DateTimeField,
    ObjectIdField, ListField, EmbeddedDocumentField,DynamicField
)
# import seed
from datetime import datetime


meta = {"collection": "actions", "strict": False}


# Define ApprovalDetail
class ApprovalDetail(EmbeddedDocument):
    _id = ObjectIdField()
    name = StringField()
    approvalOrder = IntField()
    approveBy = StringField()
    approvalStatus = StringField()
    note = StringField()
    time = DateTimeField()


# Define Input
class Input(EmbeddedDocument):
    field = StringField(required=True)
    type = StringField()
    defaultValue = DynamicField()
    required = BooleanField(default=False)
    _id = ObjectIdField()


# Define Output
class Output(EmbeddedDocument):
    field = StringField(required=True)
    type = StringField()    
    required = BooleanField(default=False)
    description = StringField()    
    _id = ObjectIdField()


# Define SearchableText
class SearchableText(EmbeddedDocument):
    field = StringField()
    value = StringField()


# Define PreviousAction
class PreviousAction(EmbeddedDocument):
    _id = ObjectIdField()
    name = StringField()
    type = StringField()
    group = StringField()
    nextApprovalOrder = IntField()
    description = StringField()
    isActive = BooleanField(default=True)
    approvalStatus = StringField()
    inputs = ListField(EmbeddedDocumentField(Input))
    newInputs = ListField(EmbeddedDocumentField(Input))
    outputs = ListField(EmbeddedDocumentField(Output))
    newOutputs = ListField(EmbeddedDocumentField(Output))
    approvalDetail = ListField(EmbeddedDocumentField(ApprovalDetail))
    scriptId = StringField()
    isDeleted = BooleanField(default=False)
    createdAt = DateTimeField()
    createdBy = ObjectIdField()
    updatedAt = DateTimeField()
    updatedBy = ObjectIdField()
    deletedAt = DateTimeField()
    deletedBy = ObjectIdField()
    searchableText = ListField(EmbeddedDocumentField(SearchableText))
    __v = IntField()


# Collection Action
class Action(Document):
    meta = meta
    # _id tự gen
    __v = IntField()
    approvalDetail = ListField(EmbeddedDocumentField(ApprovalDetail)) # đang để các field con giống PreviousAction.approvalDetail
    approvalStatus = StringField()
    createdAt = DateTimeField()
    createdBy = ObjectIdField()
    deletedAt = DateTimeField()
    deletedBy = ObjectIdField()
    description = StringField()
    group = StringField()
    inputs = ListField(EmbeddedDocumentField(Input))
    isActive = BooleanField(default=True)
    isDeleted = BooleanField(default=False)
    name = StringField(required=True)
    newInputs = ListField(EmbeddedDocumentField(Input)) # đang để các dữ liệu giống inputs
    newOutputs = ListField(EmbeddedDocumentField(Output))
    nextApprovalOrder = IntField()
    outputs = ListField(EmbeddedDocumentField(Output)) # đang để các dữ liệu giống newOutputs
    type = StringField()
    updatedAt = DateTimeField()
    updatedBy = ObjectIdField()
    scriptId = StringField() # có collections stripId để relate sang không? có thì đặt là ObjectIdField()
    searchableText = ListField(EmbeddedDocumentField(SearchableText))    
    # previousAction = EmbeddedDocumentField(PreviousAction)


# Seed field
def create_approval_detail():
    approval1 = [
        ApprovalDetail(
            name="Admin",
            approvalOrder=1,
            approveBy="trangnq38",
            approvalStatus="approved",
            note="ok",
            time=datetime.now()
        )
    ]
    return approval1


# def create_input():
#     input1 = [
#         Input(
#             field="command",
#             type="String",
#             defaultValue="A",
#             required=True
#         )
#     ]
#     return input1


def create_new_input():
    new_input1 = [
        Input( # các field con giống input
            field="input_from_multi_pyez",
            type="Array",
            defaultValue="A",
            required=False
        )
    ]
    return new_input1


# def create_output():
#     output1 = [
#         Output(
#             field="latency",
#             type="Boolean",
#             description=""
#         )
#     ]
#     return output1


def create_new_output():
    new_output1 = [
        Output( # các field con giống output
            field="latency",
            type="Boolean",
            description=""
        )
    ]
    return new_output1


def create_search_text():
    search_text1 = [
        SearchableText(
            field="name",
            value="KTM_GET_CHASSIS_ALARM"
        )
    ]
    return search_text1


def create_prev_action(): # đang để 2 actions giống nhau
    prev_action1 = [
        PreviousAction(
            name="1 _JinJa (JinjaRender) adadada",
            type="stepNode",
            group="query_device_info",
            nextApprovalOrder = 0,
            description="Case 1 JinJa (JinjaRender)",
            isActive=False,
            approvalStatus="draft",
            inputs=create_input(),
            newInputs = create_new_input(),
            outputs=create_output(),
            newOutputs = create_new_output(),
            approvalDetail=create_approval_detail(),
            scriptId="IJm2W5YBjWGR-VNu3XKu",
            isDeleted=False,
            createdAt=datetime.now(),
            createdBy=None,
            updatedAt=datetime.now(),
            updatedBy=None,
            searchableText=create_search_text()
        )
    ]
    return prev_action1
