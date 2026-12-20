# 5 Parameter Access

## 5.1 Explicit Messages

DeviceNet is based on the CAN protocol. Every message contains an 11 bit CAN identifier field to define the connection ID. These CAN identifiers are also used to determine access priority.

The MAC ID is stored in the header of the message, which is split into 4 different message groups, see Table 5.1.

|10|9|8|7|6|5|4<br>3|2|1|0|Identifier bits|
|---|---|---|---|---|---|---|---|---|---|---|
|0||Group|1 ID|||Source|MAC ID|||Message group 1|
|1|0|||MA|C ID||Gro|up 2 I|D|Message group 2|
|1|1|Gr|oup 3 I|D||Source|MAC ID|||Message group 3|
|1|1|1|1|1||Grou|p 4 ID|||Message group 4|
|1|1|1|1|1|1|1<br>X|X|X|X|Invalid CAN identifiers|

**Table 5.1 MAC ID**

It is possible to access frequency converter parameters via the standard DeviceNet service explicit message. Two classes of explicit messages are supported:

Message group 2: Explicit messages take place via pre-defined master/slave connections.

Message group 3: Explicit messages take place via dynamically established lower prioritized connections.

## 5.2 Object Classes

Access is available to the following standard DeviceNet objects.

|Class ID 01h|Identity object|Class ID 10h|Parameter group object|
|---|---|---|---|
|Class ID 03h|DeviceNet object|Class ID 28h|Motor data object|
|Class ID 04h|Assembly object|Class ID 29h|Control supervisory object|
|Class ID 05h|Connection object|Class ID 2Ah|AC/DC drive object|
|Class ID 0Fh|Parameter object|Class ID 2Bh|Acknowledge handler object|

**Table 5.2 Standard DeviceNet Objects**

The following DeviceNet vendor-specific objects are also available: Class ID 100d to 119d Danfoss classes.

The object classes are described in chapter 5.3 DeviceNet Object Classes and chapter 5.4 Danfoss Object Classes.

<span id="page-20"></span>

## 5.3 DeviceNet Object Classes

### 5.3.1 Class ID 01h Identity Object

Class ID 01h identity object is a standard DeviceNet object for identification of the device (frequency converter). Set the heartbeat interval in this object. The attributes supported for this class are listed in Table 5.3.

|**Attribute**|**Access**|**Name**|**Data type**|**Minimum/**<br>**Maximum**|**Units**|**Default**|**Description**|
|---|---|---|---|---|---|---|---|
|1|Get|Vendor|USINT|–|–|97|Danfoss Drives Vendor<br>code.|
|2|Get|Device Type|UNIT|–|–|2|AD/DC Motor.|
|3|Get|Product Code|UNIT|–|–|100|Seechapter 3.2.1 EDS File.|
|4|Get|Revision|UNIT|–|–|–|Software version on FC<br>102, FC 202, or FC 300.|
|5|Get|Status|UNIT|–|–|–||
|6|Get|Serial Number|UDINT|–|–|–|From frequency<br>converter.|
|7|Get|Product Name|String|–|–|–|FC 100, FC 202, or FC<br>300.|
|10|Get/Set|Heartbeat<br>Interval|USINT|0–255|s|0|Off.|

**Table 5.3 Class ID 0x01**

### 5.3.2 Class ID 03h DeviceNet Object

Class ID 03h DeviceNet object is a standard DeviceNet object for configuration and status of the DeviceNet connection. The attributes supported for this class are listed in Table 5.4.

|**Attribute**|**Access**|**Name**|**Data type**|**Minimum/**<br>**Maximum**|**Units**|**Default**|**Description**|
|---|---|---|---|---|---|---|---|
|1|Get/Set|MAC ID|USINT|0–63|–|63|Node address.|
|2|Get/Set|Baud rate|USINT|0–2|–|0|0=125<br>1=250<br>2=500|
|4|Get|BOC|–|–|–|–|Bus-off counter.|
|5|Get|Allocate<br>information|–|–|–|–|Only required if<br>predefined master/slave<br>is implemented.|
|6|Get|MAC ID switch<br>changed|BOOL|0–1|–|0|The node address switch<br>has changed since the<br>last power-up/reset.|
|7|Get|Baud rate<br>switched from<br>last power-up|BOOL|0–1|–|0|The baud rate switch has<br>changed since the last<br>power-up.|

**Table 5.4 Class ID 0x03**

<span id="page-21"></span>

### 5.3.3 Class ID 04h Assembly Object

Class ID 04h assembly object is a standard DeviceNet object for transfer of the I/O instances (process data) described in chapter 4 Control. Using class ID 04h assembly object to send or read any of the defined instances, either by polling or explicit messaging. The attributes supported for this class are listed in Table 5.5.

|**Attribute**|**Access**|**Name**|**Data type**|**Minimum/**|**Units**|**Default**|**Description**|
|---|---|---|---|---|---|---|---|
|||||**Maximum**||||
|3|Set|Data|ARRAY|–|–|–|–|

**Table 5.5 Class ID 0x04**

|**Instance**|**Access**|**Size**|**Description**|**Parameter 10-10 selection**|
|---|---|---|---|---|
|20|Set|2 words|DeviceNet AC/DC profile|Instance 20/70|
|21|Set|2 words|DeviceNet AC/DC profile|Instance 21/71|
|70|Get|2 words|DeviceNet AC/DC profile|Instance 20/70|
|71|Get|2 words|DeviceNet AC/DC profile|Instance 21/71|
|100|Set|2 words|Danfoss specific, no PCD words|Instance 100/150|
|101|Set|4 words|Danfoss specific, 2 PCD words|Instance 101/151|
|150|Get|2 words|Danfoss specific, no PCD words|Instance 100/150|
|151|Get|4 words|Danfoss specific, 2 PCD words|Instance 101/151|

**Table 5.6 Instances**

<span id="page-22"></span>

### 5.3.4 Class ID 05h Connection Object

Class ID 05h connection object is a standard DeviceNet object for allocation and managing I/O and explicit messaging connections. For this class, 3 instances are supported:

- Explicit messages.

- Polled I/O.

- Change of state.

The attributes supported for the different instances are listed in Table 5.7, Table 5.8, and Table 5.9.

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|State|USINT|State of the object.|
|2|Get|Instance type|USINT|Indicates either I/O or explicit message.|
|3|Get|Transport class<br>trigger|USINT|Defines behavior of the connection.|
|4|Get|Produced<br>connection ID|UINT|CAN identifier field when the connection transmits.|
|5|Get|Consumed<br>connection ID|UINT|CAN identifier field value that denotes message to be received.|
|6|Get|Initial<br>communication<br>characteristics|USINT|Defines the message group/groups across which productions and<br>consumptions associated with this connection occur.|
|7|Get|Produced<br>connection size|UINT|Maximum number of bytes transmitted across this connection.|
|8|Get|Consumed<br>connection size|UINT|Maximum number of bytes received across this connection.|
|9|Get/Set|Expected<br>package rate|UINT|Defines value used in transmission trigger timer and inactivity/<br>watchdog timer.|
|12|Get|Watchdog<br>timeout action|USINT|Defines how to handle inactivity/watchdog timeout.|
|13|Get|Produced<br>connection path<br>length|UINT|Number of bytes in the produced connection path attribute.|
|14|Get|Produced<br>connection path|Array of USINT|Specifies the application object/objects whose data is to be produced<br>by these connection objects.|
|15|Get|Consumed<br>connection path<br>length|UINT|Number of bytes in the consumed connection path attribute.|
|16|Get|Consumed<br>connection path|Array of USINT|Specifies the application object/objects that are to receive the data<br>consumed by this connection object.|
|17|Get|Production<br>inhibit time|UINT|Defines minimum time between new data production. This attribute is<br>required for I/O client connection.|

**Table 5.7 Instance 1 Attributes: Explicit Message Instance**

<span id="page-23"></span>

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|State|USINT|State of the object.|
|2|Get|Instance type|USINT|Indicates either I/O or explicit message.|
|3|Get|Transport class<br>trigger|USINT|Defines behavior of the connection.|
|4|Get|Produced<br>connection ID|UINT|CAN identifier field when the connection transmits.|
|5|Get|Consumed<br>connection ID|UINT|CAN identifier field value that denotes message to be received.|
|6|Get|Initial<br>communication<br>characteristics|USINT|Defines the message group/groups across which productions and<br>consumptions associated with this connection occur.|
|7|Get|Produced<br>connection size|UINT|Maximum number of bytes transmitted across this connection.|
|8|Get|Consumed<br>connection size|UINT|Maximum number of bytes received across this connection.|
|9|Get/Set|Expected<br>package rate|UINT|Defines value used in transmission trigger timer and inactivity/<br>watchdog timer.|
|12|Get|Watchdog<br>timeout action|USINT|Defines how to handle inactivity/watchdog timeout.|
|13|Get|Produced<br>connection path<br>length|UINT|Number of bytes in the produced connection path attribute.|
|14|Get|Produced<br>connection path|Array of USINT|Specifies the application object/objects whose data is to be produced<br>by these connection objects.|
|15|Get|Consumed<br>connection path<br>length|UINT|Number of bytes in the consumed connection path attribute.|
|16|Get|Consumed<br>connection path|Array of USINT|Specifies the application object/objects that are to receive the data<br>consumed by this connection object.|
|17|Get|Production<br>inhibit time|UINT|Defines minimum time between new data production. This attribute is<br>required for I/O client connection.|

**Table 5.8 Instance 2 Attributes: Polled I/O**

<span id="page-24"></span>

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|State|USINT|State of the object.|
|2|Get|Instance type|USINT|Indicates either I/O or explicit message.|
|3|Get|Transport class<br>trigger|USINT|Defines behavior of the connection.|
|4|Get|Produced<br>connection ID|UINT|CAN identifier field when the connection transmits.|
|5|Get|Consumed<br>connection ID|UINT|CAN identifier field value that denotes message to be received.|
|6|Get|Initial<br>communication<br>characteristics|USINT|Defines the message group/groups across which productions and<br>consumptions associated with this connection occur.|
|7|Get|Produced<br>connection size|UINT|Maximum number of bytes transmitted across this connection.|
|8|Get|Consumed<br>connection size|UINT|Maximum number of bytes received across this connection.|
|9|Get/Set|Expected<br>package rate|UINT|Defines value used in transmission trigger timer and inactivity/<br>watchdog timer.|
|12|Get|Watchdog<br>timeout action|USINT|Defines how to handle inactivity/watchdog timeout.|
|13|Get|Produced<br>connection path<br>length|UINT|Number of bytes in the produced connection path attribute.|
|14|Get|Produced<br>connection path|Array of USINT|Specifies the application object/objects whose data is to be produced<br>by these connection objects.|
|15|Get|Consumed<br>connection path<br>length|UINT|Number of bytes in the consumed connection path attribute.|
|16|Get|Consumed<br>connection path|Array of USINT|Specifies the application object/objects that are to receive the data<br>consumed by this connection object.|
|17|Get|Production<br>inhibit time|UINT|Defines minimum time between new data production. This attribute is<br>required for I/O client connection.|

**Table 5.9 Instance 4: Change of State/Cycle**

<span id="page-25"></span>

### 5.3.5 Class ID 0F4 Parameter Object

Class ID 0F4 parameter object is an interface to the parameters of the frequency converter. It identifies configurable parameters and supplies their description, including minimum and maximum values and a descriptive text. The attributes supported are listed in Table 5.10.

|**Attribute**|**Access**|**Stub/Full**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|---|
|1|Set/Get|Stub|Parameter value|Data type<sup>1)</sup>|Actual value of parameter.|
|2|Get|Stub|Link path size|USINT|Size of link path.|
|3|Get|Stub|Link path|ARRAY|DeviceNet's path to origin of the parameters.|
|–|–|–|Segment type/port|BYTE|–|
|–|–|–|Segment address|Path|–|
|4|Get|Stub|Descriptor|WORD|Description of parameter.|
|5|Get|Stub|Data type|EPATH|Data type code.|
|6|Get|Stub|Data size|USINT|Number of bytes in parameter value.|
|7|Get|Full|Parameter name<br>string|SHORT<br>STRING|Text string representing the parameter name.|
|8|Get|Full|Units string|SHORT<br>STRING|Text string representing the parameter name.|
|9|Get/Set|Full|Help string|SHORT<br>STRING|Text string representing the parameter name.|
|10|Get|Full|Minimum value|Data type<sup>1)</sup>|Minimum valid value.|
|11|Get|Full|Maximum value|Data type<sup>1)</sup>|Maximum valid value.|
|12|Get|Full|Default value|Data type<sup>1)</sup>|Parameters default value.|
|13|Get|Full|Scaling multiplier|UINT|Multiplier for scaling factor.|
|14|Get|Full|Scaling divisor|UINT|Divisor for scaling factor.|
|15|Get|Full|Scaling base|UINT|Base for scaling formula.|
|16|Get|Full|Scaling offset|INT|Offset for scaling formula.|
|17|Get|Full|Multiplier link|UINT|Parameter instance of multiplier source.|
|18|Get|Full|Divisor link|UINT|Parameter instance of divisor source.|
|19|Get|Full|Base link|UINT|Parameter instance of base source.|
|20|Get|Full|Offset link|UINT|Parameter instance of offset source.|
|21|Get|Full|Decimal precision|USINT|Specifies parameter value format.|

**Table 5.10 Attributes Supported for Class ID 0F4 Parameter Object**

1) Same data type as the parameter.

<span id="page-26"></span>

### 5.3.6 Class ID 10h Parameter Group Object

Class ID 10h parameter group object defines 14 parameter groups for all parameters of the frequency converters. One class instance exists for each parameter group. A readout of an instance contains the name of the current parameter group.

|**Group**|**Instance**|**Name**|**(maxim**|**um 16**|**charac**|**ters)**||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|0|1|O|P|E|R|A|T|I|O|N||D|I|S|P|L|.|
|1|2|L|O|A|D|–|M|O|T|O|R|–|–|–|–|–|–|
|2|3|B|R|A|K|E|S|–|–|–|–|–|–|–|–|–|–|
|3|4|R|E|F|E|R|E|N|C|E|–|R|A|M|P|S|–|
|4|5|L|I|M|I|T|S|–|W|A|R|N|I|N|G|S|–|
|5|6|D|I|G|I|T|A|L|–|I|N|–|O|U|T|–|–|
|6|7|A|N|A|L|O|G|–|I|N|–|O|U|T|–|–|–|
|7|8|C|O|N|T|R|O|L|L|E|R|S|–|–|–|–|–|
|8|9|C|O|M|M|.|–|A|N|D|–|O|P|T|I|O|N|
|9|10|C|A|N|–|F|I|E|L|D|B|U|S|–|–|–|–|
|10|11|S|P|E|C|I|A|L|–|F|U|N|C|T|I|O|N|

**Table 5.11 Class ID 10h Parameter Group Object**

### 5.3.7 Class ID 28h Motor Data Object

In class ID 28h motor data object, the current motor data can be configured and readout. The instances, attributes, and services supported for this class are listed in Table 5.12.

|**Attribute**|**Access**|**Name**|**Data**<br>**type**|**Generic**<br>**maximum**<br>**values**|**Units**|**Default**|**Description**|**Parameter**<br>**reference**|
|---|---|---|---|---|---|---|---|---|
|3|Get/set|Motor<br>type|USINT|7|–|7|7 = Squirrel cage<br>asynchronous motor|Parameter 1-10 Motor<br>Construction|
|6|Get/set|Rated<br>current|UNIT|0–100.00|100 mA|Drive dependent|Stator current rating (from<br>motor nameplate)|Parameter 1-24 Motor<br>Current|
|7|Get/set|Rated<br>voltage|UNIT|200–500|Volt|Drive dependent|Base voltage rating (from<br>motor nameplate)|Parameter 1-22 Motor<br>Voltage|
|8|Get/set|Rated<br>power|UDINT|0–18500|Watt|Drive dependent|Power rating at rated<br>frequency (from motor<br>nameplate)|Parameter 1-20 Motor<br>Power [kW]|
|9|Get/set|Rated<br>frequency|UNIT|1–1000|Hz|Drive dependent|Elec. frequency rating<br>(from motor nameplate)|Parameter 1-23 Motor<br>Frequency|
|12<sup>1)</sup>|Get/set|Pole<br>count|UINT|–|–|Drive dependent|Pole numbers in the<br>motor|Parameter 1-39 Motor<br>Poles|
|15|Get/set|Base<br>speed|UNIT|100–60000|RPM|Drive dependent|Nominal motor speed<br>(from motor nameplate)|Parameter 1-25 Motor<br>Nominal Speed|

**Table 5.12 Class ID 0x28**

<span id="page-27"></span>

### 5.3.8 Class ID 29h Control Supervisory Object

The control supervisory object can be used for process control and monitoring of the frequency converter as an alternative to the I/O instances defined in chapter 4 Control. The attributes supported for this class are listed in Table 5.13.

|**Attribute**|**Access**|**Name**|**Data type**|**Minimum/**<br>**Maximum**|**Default**|**Description**|
|---|---|---|---|---|---|---|
|3|Get/Set|Run 1|Bool|0–1|–|Run fwd, see note below|
|4|Get/Set|Run 2|Bool|0–1|–|Run rev, see note below|
|5|Get/Set|NetCtrl|Bool|0–1|1|0 = Local control<br>1 = Control from network|
|6|Get|State|USINT|0–7|–|0 = Vendor specific<br>1 = Start-up<br>2 = Not ready<br>3 = Ready<br>4 = Enabled<br>5 = Stop<br>6 = Fault stop<br>7 = Fault|
|7|Get|Running 1|Bool|0–1|0|0 = Other state<br>1 = (Enable and Run 1)<br>or (Stopping and Running 1)<br>or (Fault Stop and Running 1)|
|8|Get|Running 2|Bool|0–1|0|0 = Other state<br>1 = (Enable and Run 2)<br>or (Stopping and Running 2)<br>or (Fault Stop and Running 2)|
|9|Get|Ready|Bool|0–1|–|0 = Other state<br>1 = Ready or Enabled or Stopping|
|10|Get|Fault|Bool|0–1|0|0 = No faults present<br>1 = Fault occurred (latched)|
|12|Get/Set|Fault Rst|Bool|0–1|–|0 = No action<br>1 ->1 = Reset fault|
|13|Get|Fault Code|UINT|–|–||
|15|Get|Ctrl From Net|Bool|0–1|1|0 = Control is local<br>1 = Control is from network|
|16|Get/Set|DN Fault Mode|UINT|0–2|1|Action on loss of DeviceNet<br>0 = Fault + Stop<br>1 = Ignore (warning optional)<br>2 = Danfoss specific|

**Table 5.13 Class ID 0x29**

**NOTICE**

**The ODVA drive profile selected in parameter 1-10 Motor Construction is available only when instances 20/70 or 21/71 are selected.**

Illustration 5.1 shows how the frequency converter responds to the various command attributes associated with class ID 0x29.

<span id="page-28"></span>

![](_img/p0028-03.png){width=642px}

**Illustration 5.1 State – Transition Diagram**

### 5.3.9 Class ID 2Ah AC/DC Drive Object

To set and read out a range of frequency converters control and status information, use this object. The attributes supported for this class are listed in Table 5.14.

![](_img/p0028-07.png){width=649px}

**Table 5.14 Class ID 0x2A**

<span id="page-29"></span>

### 5.3.10 Class ID 2Bh Acknowledge Handler Object

To manage message reception acknowledgements, necessary for change-of-state support, use class ID 2Bh acknowledge handler object. The attributes supported for this class are listed in Table 5.15.

|**Attribute**|**Access**|**Name**|**Data**|**Minimum/**|**Default**|**Description**|
|---|---|---|---|---|---|---|
||||**type**|**Maximum**|||
|1|Set|ACK timer|UINT|0–65535|16|Time to wait for ACK before resending.|
|2|Get/Set|Retry timer|USINT|0–255|1|Number of ACK-timeouts to wait before|
|||||||producing.|
|||||||RetryLimit_Reache event.|
|3|Get/Set|COS|UINT|–|–|Connection instance ID|

**Table 5.15 Class ID 0x2B**

## 5.4 Danfoss Object Classes

Use the Danfoss classes for read and write of all parameter values of the frequency converters. A corresponding object class is defined for each parameter group. Table 5.16 shows the classes supported, and their relationship to the parameters.

The class instance and attribute act in the following way:

- 100 added to the parameter group = the value for the class.

- 100 added to the remaining parameter number = the value for the instance.

- 100 added to the array index of the parameter = the value for the attribute.

|**Parameter range**|**Class**|
|---|---|
|Parameter 0-00 – 0-99|Class 100|
|Parameter 1-00 – 1-99|Class 101|
|Parameter 2-00 – 2-99|Class 102|
|Parameter 3-00 – 3-99|Class 103|
|Parameter 4-00 – 4-99|Class 104|
|Parameter 5-00 – 5-99|Class 105|
|Parameter 6-00 – 6-99|Class 106|
|Parameter 7-00 – 7-99|Class 107|
|Parameter 8-00 – 8-99|Class 108|
|Parameter 10-00 – 10-99|Class 110|
|Parameter 11-00 – 11-99|Class 111|
|Parameter 13-00 – 13-99|Class 113|
|Parameter 14-00 – 14-99|Class 114|
|Parameter 15-00 – 15-99|Class 115|
|Parameter 16-00 – 16-99|Class 116|

### 5.4.1 Examples

- **Examples: (fictitious parameters) (all values in decimal) •** Parameter 0-01 Language [index 0] = Class 100; instance 101; attribute 100

   - Parameter 1-00 Configuration Mode [index 0] = Class 101; instance 100; attribute 100

   - Parameter 3-41 Ramp 1 Ramp Up Time [index 0] = Class 103; instance 141; attribute 100

   - Parameter 1-55 U/f Characteristic - U [index 3] = Class 101; instance 155; attribute 103

   - Parameter 6-54 Terminal 42 Output Timeout Preset [index 9] = Class 106; instance 154; attribute 109

   - Parameter 10-01 Baud Rate Select [index 0] = Class 110; instance 101; attribute 100

**Table 5.16 Danfoss Classes**

<span id="page-30"></span>
