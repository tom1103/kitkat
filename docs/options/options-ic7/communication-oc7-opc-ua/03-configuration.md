# 3 Configuration

## 3.1 Prerequisites

Make sure that the following requirements are met:

- The system clock is set to a valid time. For more information, refer to the application guide of the application software installed on the drive.

- UaGDS Configuration Tool version 1.1.0 or newer is installed.

- The user account has the SecurityAdmin role. For details on user management, see section _User Management_ in <u>[Industry Application](https://assets.danfoss.com/documents/latest/563920/AB480436531518en-000901.pdf) [for iC7-Automation](https://assets.danfoss.com/documents/latest/563920/AB480436531518en-000901.pdf) [or Motion Application for iC7-Automation.](https://assets.danfoss.com/documents/latest/563921/AB318753549016en-000701.pdf)

## 3.2 User Management

iC7 drives support user management with role-based access control. Users can be assigned 1 or more roles that determine their permissions and the actions they can perform on the drive. User management is done in MyDrive® Insight.

For details on user management, see section _User Management_ [in Industry Application for iC7-Automation](https://assets.danfoss.com/documents/latest/563920/AB480436531518en-000901.pdf) [or Motion Application for iC7-](https://assets.danfoss.com/documents/latest/563921/AB318753549016en-000701.pdf) <u>[Automation. For information on the cybersecurity features of iC7 drives, see Cybersecurity for iC7-Automation Frequency Converters](https://assets.danfoss.com/documents/latest/563921/AB318753549016en-000701.pdf)</u> and <u>[Cybersecurity for iC7 System Products.](https://assets.danfoss.com/documents/latest/452817/BC503123337224en-000101.pdf)</u>

## 3.3 Configuring the OPC UA Connection

### 3.3.1 Configuring OPC UA

OPC UA parameters are in parameter group 10 Connectivity > Protocols > OPC UA.

1. In MyDrive® Insight or the control panel, navigate to 10 Connectivity > Protocols > OPC UA > Configuration.

2. In parameter 10.3.6.2.1 Interface Selection, select the interface for OPC UA.

|**Table 8: Parameter for**|**OPC UA Interface Selection**||||
|---|---|---|---|---|
|**Parameter index**<br>**number**|**Parameter name**|**Parameter num-**<br>**ber**|**Selections**|**Description**|
|10.3.6.2.1|Interface Selection|7086|l<br>None<br>l<br>X0(default)<br>l<br>X1/X2|Select the interface for OPC UA. The se-<br>lection list depends on the available<br>interfaces capable of running OPC UA.<br>UseNoneto disable OPC UA.|

3. In parameter 10.3.6.2.2 Reverse Connect URL, set the OPC UA reverse connection URL.

The parameter is used to define the client receiving reverse connections.

|**Table 9: Parameter for Reverse Connect URL**||||
|---|---|---|---|
|**Parameter index**<br>**number**|**Parameter name**|**Parameter number**|**Description**|
|10.3.6.2.2|Reverse Connect URL|7085|Set OPC UA reverse connection URL. Clear to<br>remove the reverse connection.|

A valid URL contains the OPC scheme, a port number, and a path: [opc_scheme://]fqdn[:port_no][path]

Square brackets indicate optional segments in the URL.

<span id="page-16"></span>

**Table 10: Reverse Connect URL Elements**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Element</strong></th><th><strong>Description</strong></th></tr>
<tr><td>opc_scheme</td><td>opc_scheme allows opc.tcp.</td></tr>
<tr><td>port_no</td><td>port_no allows values 1–65535.</td></tr>
<tr><td>path</td><td>path is any valid path starting with and constructed using slashes (/). Backslash (\) is not sup-ported.</td></tr>
</table>
</div>

Examples of valid URLs:

- ¢ opc.tcp://somehost.example.com:1234/path/to

- ¢ opc.tcp://somehost:1234/path/to

- ¢ opc.tcp://somehost:1234

- ¢ opc.tcp://somehost

- ¢ somehost:1234/path/to

- ¢ somehost.example.com:1234

- ¢ somehost

### 3.3.2 Establishing an OPC UA Connection

##### Prerequisites:

For information on the location of the Ethernet connectors, refer to the product-specific design or installation guide. To use OPC UA, the drive must be ordered with OPC UA OS7UC (+BBUC).

OPC UA can be used on the selected Ethernet connectors. Depending on the Ethernet port usage of the drive, OPC UA use may be restricted to port X0. Establish the connection using a routable IP address (DHCP or static).

[The OPC UA client shown in the examples in this guide is UaExpert. For more information on using UaExpert, see https://www.unified-](https://www.unified-automation.com/) <u>[automation.com/. Any other OPC UA client can also be used to operate OPC UA OS7UC.](https://www.unified-automation.com/)</u>

1. In MyDrive® Insight, select the connection.

![](_img/p0016-17.png){width=638px}

**Figure 5: Selecting the Interface for OPC UA in MyDrive® Insight**

2. Ensure that the server OPC UA status is showing as Running (provisioning mode).

See Figure 7 for information on OPC UA status transitions.

<span id="page-17"></span>

![](_img/p0017-02.png){width=617px}

**Figure 6: OPC UA Status: Running**

<span id="page-18"></span>

![](_img/p0018-01.png){width=638px}

**Figure 7: OPC UA Status Transitions**

3. In UaExpert, select _Add Server_ .

![](_img/p0018-04.png){width=638px}

**Figure 8: Adding a Server in UaExpert**

4. Select _Custom Discovery_ .

<span id="page-19"></span>

![](_img/p0019-01.png){width=638px}

**Figure 9: Using Custom Discovery in UaExpert**

5. Enter the protocol, the IP address, and the port of the device (4840) and click _OK_ .

![](_img/p0019-04.png){width=638px}

**Figure 10: Entering Connection Information in UaExpert**

![](_img/p0019-06.png){width=638px}

*Figure 11: New Server in UaExpert*

6. Expand the server and select the security profile to use.

<span id="page-20"></span>

![](_img/p0020-01.png){width=228px}

**Figure 12: Selecting the Security Profile in UaExpert**

### 3.3.3 Establishing Secure Connection using GDS Push

##### Prerequisites:

- Make sure that the system clock is set to a valid time. For more information, refer to the application guide of the application software installed on the drive.

- Install UaGDS Configuration Tool version 1.1.0 or newer.

- Make sure that the server OPC UA status is showing as Running (provisioning mode) in MyDrive® Insight as shown in Figure 13.

<span id="page-21"></span>

![](_img/p0021-01.png){width=661px}

**Figure 13: Checking OPC UA Status**

- l

- Make sure that the user account has the SecurityAdmin role.

1. Open UaGDS Configuration Tool and register the server by providing the IP address and port number. The IP address should match the OPC UA interface selected in MyDrive® Insight.

<span id="page-22"></span>

![](_img/p0022-01.png){width=638px}

**Figure 14: Registering the Server**

2. Select 1 of the available secure connections and click _Next_ .

![](_img/p0022-04.png){width=638px}

**Figure 15: Selecting a Connection**

3. Enter the username of a user with the SecurityAdmin role and the password of the server, and click _Next_ .

<span id="page-23"></span>

![](_img/p0023-01.png){width=638px}

**Figure 16: Entering User Information**

4. Click _Test Connection_ , check that the _Test connect result_ is _Good_ , and click _Add Server_ .

![](_img/p0023-04.png){width=638px}

**Figure 17: Testing the Connection**
Ensure that the status for the register with UaGDS Configuration Tool is _Succeeded_ .

<span id="page-24"></span>

![](_img/p0024-01.png){width=638px}

*Figure 18: Successful Connection to UaGDS*

5. Using UaExpert as the client, connect to the server with a trusted device using Global Discovery Server.

The client must be part of the same PKI handled by the UaGDS Configuration Tool. Connecting to the server can be done as an authenticated user. No specific role is required.

<span id="page-25"></span>

![](_img/p0025-01.png){width=638px}

**Figure 19: Connecting to the Server**

## 3.4 Asset Management

iC7 Series OPC UA OS7UC implements asset management according to the following specifications:

- OPC 10000-100 Devices

- OPC 40001-1 Machinery Basic Building Blocks

For details, refer to the OPC Foundation website at <u>[https://opcfoundation.org. The Machinery Basic Building Blocks specification defines](https://opcfoundation.org)</u> a IMachineTagNameplateType which is based on the ITagNameplateType defined in OPC 10000-100.

The structure implements the following nodes:

- Hardware Revision

- Location

- Manufacturer

- ManufacturerUrl

- Model

- ProductCode

- ProductInstanceUri

- SerialNumber

<span id="page-26"></span>

## SoftwareRevision

![](_img/p0026-02.png){width=682px}

**Figure 20: Example of Asset Information in UaExpert**

The location node can be set when logged in. All other nodes are read-only.

## 3.5 Device Modeling

The iC7 drive is built as a modular, configurable drive, which can be complemented with 1 or more functional extension options. The number of functional extension option slots depends on the drive type and frame. For details on available option slots, refer to the product-specific guides.

In OPC UA, the main device is represented under the DeviceSet as shown in <u>Figure 21.</u>

![](_img/p0026-08.png){width=689px}

**Figure 21: Example of DeviceSet**

The DeviceSet contains all the information regarding the main components, such as the control unit and power unit, of the device.

When functional extension options, for example, the Basic I/O or General Purpose I/O option, are added to the device, they are listed under _Subdevices_ as shown in <u>Figure 22.</u>

<span id="page-27"></span>

![](_img/p0027-01.png){width=682px}

**Figure 22: Subdevices View**

Each functional extension in the device is listed under the _Subdevices_ (see <u>Figure 23). The number in the square brackets indicates the</u> option slot number. Figure 23 shows an iC7-Automation drive with 6 functional extension options installed.

![](_img/p0027-04.png){width=682px}

**Figure 23: Example of Functional Extension Options in Subdevices**

Information regarding the option can be found under the option itself. The information available for an option is structured in the same way as in the control panel or MyDrive® Insight.

<span id="page-28"></span>

## 3.6 Namespace

The namespace is a URI that identifies the naming authority responsible for assigning the identifier element of the NodeId. Naming authorities include the local Server, the underlying system, standards bodies, and consortia.

The iC7 drives consist of many namespaces. Some are based on standards from the OPC UA foundation, and some are vendor-specific for the specific device. See <u>Figure 24</u> for an example of the NamespaceArray in iC7-Automation.

**Figure 24: Namespace Array in iC7-Automation**

![](_img/p0028-05.png){width=468px}

The following namespace indexes refer to standards coming from the OPC UA foundation:

- Index 0: <u>http://opcfoundation.org/UA/</u>

- Index 3: <u>http://opcfoundation.org/DI/</u>

- Index4: <u>http://opcfoundation.org/UA/Machinery/</u>

The following namespace indexes refer to vendor-pecific implementation:

- Index 1: urn:danfoss.com:iC7-Automation:Industry:136B7309011555G461

- Index 2: urn:danfoss.drives.ic7

- Index 5: urn:danfoss.drives.ic7.types:

- Index 6: urn:danfoss.drives.ic7.alarms

- Index 7: urn:danfoss.drives.ic7.option.basicio.101

The indexes depend on the actual configuration of the device, for example, which slots functional extension options are mounted in.

## 3.7 Accessing Parameters

**Prerequisites:**

- When accessing parameters using OPC UA, it is recommended to allow access only for authorized users. For details on user management, see section _User Management_ [in Industry Application for iC7-Automation](https://assets.danfoss.com/documents/latest/563920/AB480436531518en-000901.pdf) [or Motion Application for iC7-Automation.](https://assets.danfoss.com/documents/latest/563921/AB318753549016en-000701.pdf)

- It is recommended that access is removed for anonymous users when using OPC UA.

<span id="page-29"></span>

- Ensure that a user with adequate user access exists in the system.

Logging in as a user with the ConfigureAdmin role is required to modify parameter settings.

Parameters are shown in UaExpert in a similar tree-view as in MyDrive® Insight. Nodes in the _All Parameters_ view in UaExpert use the parameter number as node ID. To access a node via the OPC UA parameter view, use the parameter number that is shown in the MyDrive Insight parameter view.

The instructions in this section describe logging in as a specific user.

![](_img/p0029-05.png){width=682px}

**Figure 25: Parameter View in MyDrive Insight**

1. In UaExpert, select _Change User_ .

![](_img/p0029-08.png){width=638px}

**Figure 26: Logging into UaExpert**

2. Use the authentication setting configured in MyDrive Insight and enter the password.

![](_img/p0029-11.png){width=638px}

**Figure 27: Changing the User in UaExpert**

3. To locate a parameter in UaExpert, navigate to the parameter in the tree-view under _All Parameters._

<span id="page-30"></span>

![](_img/p0030-01.png){width=638px}

**Figure 28: Parameter View in UaExpert**

4. To view parameter information, click the parameter name.

<span id="page-31"></span>

![](_img/p0031-01.jpg){width=566px}

**Figure 29: Using the Parameter View in UaExpert**

## 3.8 Browse using NodeId, BrowseName, or DisplayName

In OPC UA, there are multiple ways to address a node, known as browsing. Browsing is supported through the following mechanisms:

- Browse by NodeId: The NodeId is identical to the Parameter Number given to the Parameters of the device. Parameter numbers do not change, but their location in the menus may vary based on software version. It is recommended to use the NodeId for permanent clients reading specific device data.

- Browse by BrowseName: BrowseName is a constructed name of the parameter when it was added to OPC UA and remains the same even if DisplayName is updated. The name is constructed so that it conforms to the limitations given by OPC UA BrowseName, for example, no spaces or special characters are allowed. If clients need to show the menu structure as given by the device, and reading or writing data is required, it is recommended to browse using BrowseName and show using DisplayName

<span id="page-32"></span>

- Browse by DisplayName: The DisplayName is linked to the menu index and the current name of the index. The naming of menus can change.

Each mechanism has distinct advantages. When developing a client to access device data, consider compatibility with future product versions.

IMPORTANT: Avoid hardcoding namespace IDs.

Namespaces IDs are semi-dynamic within the device due to the support of 0 to many options of the same or different type. When options are added or removed, the namespace IDs change. It is recommended to always look up the namespace IDs. The product provides unique names for each namespace. It is recommended to list the Namespaces currently available and to look up the Namespace ID to be used based on the name.

## 3.9 Alarms and Conditions

The status of the devices can be monitored using the alarms and conditions feature in OPC UA. The general health status of a device can be read using the DeviceHealth interface. All alarms defined by the device, including options, are located in the folder DeviceHealthAlarms. It is also possible to subscribe to events.

![](_img/p0032-07.png){width=322px}

**Figure 30: Example of DeviceHealthAlarms**

**Table 11: Device Health Statuses**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Name</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>NORMAL</td><td>0</td><td>No fault or warning occurrences active</td></tr>
<tr><td>FAILURE</td><td>1</td><td>Fault active</td></tr>
<tr><td>CHECK_FUNCTION</td><td>2</td><td>Not implemented</td></tr>
<tr><td>OFF_SPEC</td><td>3</td><td>Not implemented</td></tr>
<tr><td>MAINTENANCE_REQUIRED</td><td>4</td><td>Warning active (and no faults)</td></tr>
</table>
</div>

<span id="page-33"></span>

Alarms have a severity and attributes. The higher the number, the more severe the alarm is. The attribute ActiveState can be used to monitor if the alarm is active or not.

**Table 12: Alarm Severity**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Level</strong></th><th><strong>Type</strong></th><th><strong>Severity</strong></th><th><strong>Urgency</strong></th></tr>
<tr><td>Info</td><td>Any</td><td>50</td><td>LOW</td></tr>
<tr><td>Warning</td><td>Any</td><td>450</td><td>MEDIUM</td></tr>
<tr><td>Warning</td><td>Requires a reset</td><td>500</td><td>MEDIUM</td></tr>
<tr><td>Fault</td><td>Requires a reset</td><td>800</td><td>HIGH</td></tr>
<tr><td>Fault</td><td>Protected</td><td>1000</td><td>HIGH</td></tr>
</table>
</div>

When alarms are reset on the drive, they are no longer active on OPC UA. The condition name contains the event number from the event log in MyDrive® Insight and the option slot number where the event originates from.

![](_img/p0033-05.png){width=682px}

**Figure 31: Example of Alarms in UaExpert**

## 3.10 Subscribing to Events

1. Add the event view to _Documents_ in UaExpert.

![](_img/p0033-09.png){width=638px}

**Figure 32: Adding the Event View**

2. Drag the server into the _Configuration_ view.

<span id="page-34"></span>

![](_img/p0034-01.png){width=638px}

**Figure 33: Adding the Server**

-  When alarms are triggered in the server, information about the alarm is shown in the _Alarms_ tab. The condition name contains the event number from the event log in MyDrive® Insight and the option slot number where the event originates from.

![](_img/p0034-04.png){width=643px}

*Figure 34: Viewing Alarms in UaExpert*

When alarms are reset on the drive, they are no longer active on OPC UA.

<span id="page-35"></span>

![](_img/p0035-01.png){width=690px}

*Figure 35: Cleared Alarms in UaExpert*

<span id="page-36"></span>
