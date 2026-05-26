from mongoengine import (
    Document, EmbeddedDocument,
    StringField, DateTimeField, BooleanField,
    ListField, IntField, EmbeddedDocumentField, LongField, FloatField, ObjectIdField
)
from datetime import datetime
from models.current_alarm import CurrentAlarm
from seed_data.seed_current_alarm import seed_current_alarm


meta = {"collection": "alarm_impact_network"}


# Define aggregate_impact_summary.
class AggregateImpactSummary(EmbeddedDocument):
    localDevice = StringField(required=True)
    aggregateName = StringField(required=True)
    description = StringField()
    # Before
    linkMemberTotalBefore = IntField()
    linkMemberActiveBefore = IntField()
    totalSpeedBpsBefore = LongField()
    trafficBpsRatioBefore = FloatField()
    linkMemberStatusBefore = StringField()
    trafficStatusBefore = StringField()
    # After
    linkMemberTotalAfter = IntField()
    linkMemberActiveAfter = IntField()
    totalSpeedBpsAfter = LongField()
    trafficBpsRatioAfter = FloatField()
    linkMemberStatusAfter = StringField()
    trafficStatusAfter = StringField()


# analysis after simulation
# LinkMemberSetail trong PhysicalRemoteSummary và AggregateSummary
class LinkMemberDetail(EmbeddedDocument):
    interface_name = StringField()
    aggregate_name = StringField()
    admin_status = StringField()
    oper_status = StringField()
    speed = StringField()
    speed_bps = IntField()
    input_bps = IntField()
    output_bps = IntField()


# In Physical Impact
# Define physical_remote_summary (1)
class PhysicalRemoteSummary(EmbeddedDocument):
    total_input_bps = IntField()
    total_output_bps = IntField()
    total_speed_bps = IntField()
    link_member_total = IntField()
    link_member_active = IntField()
    link_member_detail = ListField(EmbeddedDocumentField(LinkMemberDetail))
    link_member_status = StringField()
    total_traffic_bps_ratio = FloatField()
    traffic_status = StringField()
    remote_device_name = StringField()
    remote_device_ip = StringField()
    remote_device_function = StringField()


# Define aaggregate_summary (2)
class AggregateSummary(EmbeddedDocument):
    total_input_bps = IntField()
    total_output_bps = IntField()
    total_speed_bps = IntField()
    link_member_total = IntField()
    link_member_active = IntField()
    link_member_detail = ListField(EmbeddedDocumentField(LinkMemberDetail))
    link_member_status = StringField()
    total_traffic_bps_ratio = FloatField()
    traffic_status = StringField()
    aggregate_name = StringField()
    description = StringField()
    admin_status = StringField()
    oper_status = StringField()
    input_bps = IntField()
    output_bps = IntField()


# Define component_summary (3)
class ComponentSummary(EmbeddedDocument):
    name = StringField()
    version = StringField()
    part_number = StringField()
    serial_number = StringField()
    model_number = StringField()
    clei_code = StringField()
    description = StringField()
    total_interface_up = IntField()
    total_interface_10 = IntField()
    total_interface_25 = IntField()
    total_interface_40 = IntField()
    total_interface_100 = IntField()
    component_risk_value = IntField()


# PhysicalImpact (1) + (2) + (3)
class PhysicalImpact(EmbeddedDocument):
    local_device_name = StringField()
    local_device_ip = StringField()
    local_device_function = StringField()
    is_primary_device = BooleanField()
    physical_remote_summary = ListField(EmbeddedDocumentField(PhysicalRemoteSummary))
    aggregate_summary = ListField(EmbeddedDocumentField(AggregateSummary))
    component_summary = ListField(EmbeddedDocumentField(ComponentSummary))


# In Logical Impact
# Define Logical Link Detail (1)
class LogicalLinkDetail(EmbeddedDocument):
    interface_name = StringField()
    admin_status = StringField()
    oper_status = StringField()
    ifindex = IntField()
    snmp_index = IntField()


# Define Physical Link Detail (2)
class PhysicalLinkDetail(EmbeddedDocument):
    interface_name = StringField()
    admin_status = StringField()
    oper_status = StringField()
    input_bps = IntField()
    output_bps = IntField()


# Define LogicalRemoteSummary (1) + (2)
class LogicalRemoteSummary(EmbeddedDocument):
    remote_device_name = StringField()
    remote_device_ip = StringField()
    remote_device_function = StringField()
    logical_link_member = IntField()
    physical_link_member = IntField()
    logical_link_detail = ListField(EmbeddedDocumentField(LogicalLinkDetail))
    physical_link_detail = ListField(EmbeddedDocumentField(PhysicalLinkDetail))




class LogicalSummary(EmbeddedDocument):
    logical_remote_count = IntField()
    logical_remote_status = StringField()
    logical_remote_summary = ListField(EmbeddedDocumentField(LogicalRemoteSummary))


class DeviceDetail(EmbeddedDocument):
    remote_device_name = StringField()
    remote_device_ip = StringField()
    remote_device_function = StringField()
    logical_name = StringField()
    admin_status = StringField()
    oper_status = StringField()


class PhysicalSummary(EmbeddedDocument):
    physical_name = StringField()
    admin_status = StringField()
    oper_status = StringField()
    input_bps = IntField()
    output_bps = IntField()
    device_member = IntField()
    device_detail = ListField(EmbeddedDocumentField(DeviceDetail))


class PhysicalInterfaceSummary(EmbeddedDocument):
    physical_summary_count = IntField()
    physical_summary_status = StringField()
    physical_summary = ListField(EmbeddedDocumentField(PhysicalSummary))


# LogicalImpact
class LogicalImpact(EmbeddedDocument):
    local_device_name = StringField()
    local_device_ip = StringField()
    is_primary_device = BooleanField()
    logical_summary = EmbeddedDocumentField(LogicalSummary)
    physical_interface_summary = EmbeddedDocumentField(PhysicalInterfaceSummary)


# Define analysis_after_simulation
class AnalysisAfterSimulation(EmbeddedDocument):
    physical_impact = ListField(EmbeddedDocumentField(PhysicalImpact))
    logical_impact = ListField(EmbeddedDocumentField(LogicalImpact))


# Define analysis_before_simulation
class AnalysisBeforeSimulation(EmbeddedDocument):
    physical_impact = ListField(EmbeddedDocumentField(PhysicalImpact))
    logical_impact = ListField(EmbeddedDocumentField(LogicalImpact))


# Define fix_commmands
class FixCommand(EmbeddedDocument):
    deviceIp = StringField(required=True)
    deviceName = StringField()
    type = StringField()
    component = ListField(StringField())
    commands = ListField(StringField())


# Define logical_impact_summary
class LogicalImpactSummary(EmbeddedDocument):
    localDevice = StringField(required=True)
    logicalRemoteCountBefore = IntField()
    logicalRemoteStatusBefore = StringField()
    physicalInterfaceCountBefore = IntField()
    physicalInterfaceStatusBefore = StringField()
    logicalRemoteCountAfter = IntField()
    logicalRemoteStatusAfter = StringField()
    physicalInterfaceCountAfter = IntField()
    physicalInterfaceStatusAfter = StringField()


# Define physical_impact_summary
class PhysicalImpactSummary(EmbeddedDocument):
    localDevice = StringField(required=True)
    remoteDeviceName = StringField(required=True)
    linkMemberTotalBefore = IntField()
    linkMemberActiveBefore = IntField()
    totalSpeedBpsBefore = LongField()
    trafficBpsRatioBefore = FloatField()  # Nếu cần chính xác float thì đổi thành FloatField()
    linkMemberStatusBefore = StringField()
    trafficStatusBefore = StringField()
    linkMemberTotalAfter = IntField()
    linkMemberActiveAfter = IntField()
    totalSpeedBpsAfter = LongField()
    trafficBpsRatioAfter = FloatField()
    linkMemberStatusAfter = StringField()
    trafficStatusAfter = StringField()


# Define alarm_impact_network
class AlarmImpact(Document):
    meta = meta
    # _id tự gen
    aggregate_impact_summary = ListField(EmbeddedDocumentField(AggregateImpactSummary))
    analysis_after_simulation = EmbeddedDocumentField(AnalysisAfterSimulation)
    analysis_before_simulation = EmbeddedDocumentField(AnalysisBeforeSimulation)
    createdAt = DateTimeField()
    currentAlarmId = ObjectIdField(required=True)
    fix_commands = ListField(EmbeddedDocumentField(FixCommand))
    logical_impact_summary = ListField(EmbeddedDocumentField(LogicalImpactSummary))
    physical_impact_summary = ListField(EmbeddedDocumentField(PhysicalImpactSummary))


# Seed data
def create_current_alarm_id():
    alarm = CurrentAlarm.objects.first()
    if not alarm:
        alarm = seed_current_alarm()
    return str(alarm.id)




# aggregate_impact_summary
def create_aggregate_impact_summary():
    agg_impact_sum1 = [
        AggregateImpactSummary(
            localDevice="DNG-SMC-02",
            aggregateName="ae15",
            description="L3#HKG-DNG#HKG-GW-02-02-et-0/1/9#submarine\\APG\\General\\APG_CAA_202507030001#APG-HKG-DNG/100G-02",
           
            linkMemberTotalBefore=2,
            linkMemberActiveBefore=2,
            totalSpeedBpsBefore=200000000000,
            trafficBpsRatioBefore=0.282,
            linkMemberStatusBefore="OK",
            trafficStatusBefore="OK",
           
            linkMemberTotalAfter=2,
            linkMemberActiveAfter=2,
            totalSpeedBpsAfter=200000000000,
            trafficBpsRatioAfter=0.282,
            linkMemberStatusAfter="OK",
            trafficStatusAfter="OK"
        )
    ]
    return agg_impact_sum1


# LinkMemberDetail
def create_link_member_detail():
    link_mem_detail1 = [
        LinkMemberDetail(
            interface_name="xe-1/0/1",
            aggregate_name="ae12",
            admin_status="up",
            oper_status="up",
            speed="10Gbps",
            speed_bps=10000000000,
            input_bps=115384,
            output_bps=429144
        ),
        LinkMemberDetail(
            interface_name="xe-1/0/1",
            aggregate_name="ae12",
            admin_status="up",
            oper_status="up",
            speed="10Gbps",
            speed_bps=10000000000,
            input_bps=115384,
            output_bps=429144
        )
    ]
    return link_mem_detail1


# PhysicalRemoteSummary (1)
def create_physical_remote_summary():
    physical_remote_sum1 = [
        PhysicalRemoteSummary(
            total_input_bps=230768,
            total_output_bps=858288,
            total_speed_bps=20000000000,
            link_member_total=2,
            link_member_active=2,
            link_member_detail=create_link_member_detail(),
            link_member_status="OK",
            total_traffic_bps_ratio=0,
            traffic_status="OK",
            remote_device_name="HNI-ClearDDoS-02-01",
            remote_device_ip="183.81.85.27",
            remote_device_function="CSOC Gateway Router"
        )
    ]
    return physical_remote_sum1


# AggregateSummary (2)
def create_aggregate_summary():
    aggregate_summary1 = [
        AggregateSummary(
            total_input_bps=230768,
            total_output_bps=858288,
            total_speed_bps=20000000000,
            link_member_total=2,
            link_member_active=2,
            link_member_detail=create_link_member_detail(),
            link_member_status="OK",
            total_traffic_bps_ratio=0,
            traffic_status="OK",
            aggregate_name="ae12",
            description="##L3#GW-LAB#HNI-ClearDDoS-02-01#xe-1/0/1",
            admin_status="up",
            oper_status="up",
            input_bps=230768,
            output_bps=858288            
        )
    ]
    return aggregate_summary1
   
# ComponentSummary (3)
def create_component_summary():


    return [
        ComponentSummary(
            name="FPC 1",
            version="REV 18",
            part_number="750-045372",
            serial_number="CAEM3316",
            model_number="MX-MPC3E-3D",
            clei_code="COUIBBNBAC",
            description="MPCE Type 3 3D",
            total_interface_up=8,
            total_interface_10=8,
            total_interface_25=0,
            total_interface_40=0,
            total_interface_100=0,
            component_risk_value=1
        ),
        ComponentSummary(
            name="FPC 2",
            version="REV 34",
            part_number="750-037358",
            serial_number="CAFH3472",
            model_number="MPC4E-3D-32XGE-SFPP",
            clei_code="IPU3BAEHAA",
            description="MPC4E 3D 32XGE",
            total_interface_up=6,
            total_interface_10=6,
            total_interface_25=0,
            total_interface_40=0,
            total_interface_100=0,
            component_risk_value=1
        )
    ]


# PhysicalImpact (1) + (2) + (3)
def create_physical_impact():
    physical_impact1 = [
        PhysicalImpact(
            local_device_name="HNI-KTM-MX480-LAB",
            local_device_ip="118.70.0.125",
            local_device_function="LAB",
            is_primary_device=False,
            physical_remote_summary=create_physical_remote_summary(),
            aggregate_summary=create_aggregate_summary(),
            component_summary=create_component_summary()
        )
    ]
    return physical_impact1


#  Logical Link Detail (1)
def create_logical_link_detail():
    logical_link_detail1 = [
        LogicalLinkDetail(
            interface_name="ae12.0",
            admin_status="up",
            oper_status="up",
            ifindex=335,
            snmp_index=1264
        )
    ]
    return logical_link_detail1


# Physical Link Detail (2)
def create_physical_link_detail():
    physical_link_detail1 = [
        PhysicalLinkDetail(
            interface_name="ae12",
            admin_status="up",
            oper_status="up",
            input_bps=59528,
            output_bps=461624
        )        
    ]
    return physical_link_detail1


# LogicalRemoteSummary trong LogicalSummary (1) + (2)
def create_logical_remote_summary():
    logical_remote_summary1 = [
        LogicalRemoteSummary(
            remote_device_name="HNI-ClearDDoS-02-01",
            remote_device_ip="183.81.85.27",
            remote_device_function="",
            logical_link_member=1,
            physical_link_member=1,
            logical_link_detail=create_logical_link_detail(),
            physical_link_detail=create_physical_link_detail()
        )
    ]
    return logical_remote_summary1


# LogicalSummary trong LogicalImpact
def create_logical_summary():
    logical_summary1 = LogicalSummary(
            logical_remote_count=2,
            logical_remote_status="OK",
            logical_remote_summary=create_logical_remote_summary()
        )
    return logical_summary1
           
# DeviceDetail trong PhysicalSummary
def create_device_detail():
    deivice1 = [
        DeviceDetail(
            remote_device_name="HNI-ClearDDoS-02-01",
            remote_device_ip="183.81.85.27",
            remote_device_function="",
            logical_name="ae12.0",
            admin_status="up",
            oper_status="up"            
        )
    ]
    return deivice1


# PhysicalSummary trong PhysicalInterfaceSummary
def create_physical_summary():
    physical_summary1 = [
        PhysicalSummary(
            physical_name="ae12",
            admin_status="up",
            oper_status="up",
            input_bps=59528,
            output_bps=461624,
            device_member=1,
            device_detail = create_device_detail()      
        )
    ]
    return physical_summary1


# PhysicalInterfaceSummary trong LogicalImpact
def create_physical_interface_summary():
    physical_interface_summary1 = PhysicalInterfaceSummary(
            physical_summary_count=2,
            physical_summary_status="OK",
            physical_summary=create_physical_summary()
        )
    return physical_interface_summary1


# LogicalImpact
def create_logical_impact():
    logical_impact1= [
        LogicalImpact(
            local_device_name="HNI-KTM-MX480-LAB",
            local_device_ip="118.70.0.125",
            is_primary_device=False,
            logical_summary=create_logical_summary(),
            physical_interface_summary=create_physical_interface_summary()            
        )
    ]
    return logical_impact1


# AnalysisAfterSimulation
def create_analysis_after_simulation():
    analysis_after_simu1 = AnalysisAfterSimulation(
        physical_impact=create_physical_impact(),
        logical_impact=create_logical_impact()            
        )
    return analysis_after_simu1


# AnalysisBeforeSimulation: đang để giống analysis_after_simulation
def create_analysis_before_simulation():
    analysis_before_simu1 = AnalysisBeforeSimulation(
        physical_impact=create_physical_impact(),
        logical_impact=create_logical_impact()            
        )
    return analysis_before_simu1


# FixCommand
def create_fix_commands():
    fix_commnad1 = [
        FixCommand(
            deviceIp="118.70.0.125",
            deviceName="HNI-MX480-LAB",
            type="PRIMARY",
            component=["LINE_CARD"],
            commands=[]            
        )
    ]
    return fix_commnad1


# LogicalImpactSummary
def create_logical_impact_summary():
    logical_impact_summary1 = [
        LogicalImpactSummary(
            localDevice="HNI-KTM-MX480-LAB",
            logicalRemoteCountBefore=2,
            logicalRemoteStatusBefore="OK",
            physicalInterfaceCountBefore=2,
            physicalInterfaceStatusBefore="OK",
            logicalRemoteCountAfter=2,
            logicalRemoteStatusAfter="OK",
            physicalInterfaceCountAfter=2,
            physicalInterfaceStatusAfter="OK"            
        )
    ]
    return logical_impact_summary1


# PhysicalImpactSummary
def create_physical_impact_summary():
    physical_impact_summary1 = [
        PhysicalImpactSummary(
            localDevice="HNI-KTM-MX480-LAB",
            remoteDeviceName="HNI-ClearDDoS-02-01",
            linkMemberTotalBefore=2,
            linkMemberActiveBefore=2,
            totalSpeedBpsBefore=20000000000,
            trafficBpsRatioBefore=0,
            linkMemberStatusBefore="OK",
            trafficStatusBefore="OK",
            linkMemberTotalAfter=2,
            linkMemberActiveAfter=2,
            totalSpeedBpsAfter=20000000000,
            trafficBpsRatioAfter=0,
            linkMemberStatusAfter="OK",
            trafficStatusAfter="OK"            
        )
    ]
    return physical_impact_summary1