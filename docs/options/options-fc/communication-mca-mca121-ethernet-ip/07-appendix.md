# 7 Appendix

## 7.1 Supported CIP Objects

As in all implementations of CIP, EtherNet/IP shares the common object model. Objects are a common way of describing the specific application implemented in a device.

Data is structured in classes, instances, and attributes. A class is a group of objects with the same structure. These groups of objects within a class are called instances. Every instance provides the same data elements called attributes. Each class provides services to access data or to change the state of an object.

**Table 25: Instance Attributes - Class ID 0x01 Identity Object**

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Vendor|Uint (97)|Danfoss Drives vendor code|
|2|Get|Device type|Uint (2)|Drive|
|3|Get|Product code|Uint|Value of parameter12-34 CIP<br>Product Code|
|4|Get|Revision|Struct|Value of parameter12-33 CIP<br>Revision|
|5|Get|Status|WORD|EIP status word (parameter12-30<br>Warning Parameter)|
|6|Get|Serial number|UDINT|Serial number|
|7|Get|Product name|String|Value of parameter15-40 FC Type|
|8|Get|State|Uint|0 = Non-existing<br>1 = Device self-testing<br>2 = Standby<br>3 = Operational<br>4 = Major recoverable fault<br>5 = Major unrecoverable fault<br>6–254 = Reserved<br>255 = Default for get attribute all|
|9|Get|Conf. consistency value|Uint|–|
|10|Get|Heartbeat interval|Uint|–|

**Table 26: Instance Attributes - Class ID 0x04 Assembly Objects**

|**Instance**|**Access**|**Name**|**Size**|**Description**|
|---|---|---|---|---|
|20|Set|ODVA basic speed con-<br>trol output|2 words|–|
|21|Set|ODVA extended speed<br>control output|2 words|–|
|70|Get|ODVA basic speed con-<br>trol input|2 words|–|
|71|Get|ODVA extended speed<br>control input|2 words|–|
|100|Set|Danfoss basic control<br>output|2 words|–|

<span id="page-111"></span>

**Table 26: Instance Attributes - Class ID 0x04 Assembly Objects -** (continued)

|**Instance**|**Access**|**Name**|**Size**|**Description**|
|---|---|---|---|---|
|101|Set|Danfoss extended con-<br>trol output|4 words|–|
|103|Set|Danfoss extended con-<br>trol output|10 words|–|
|150|Get|Danfoss basic control in-<br>put|2 words|–|
|151|Get|Danfoss extended con-<br>trol input|4 words|–|
|153|Get|Danfoss extended con-<br>trol input|10 words|–|

**Table 27: Instance Attributes - Class ID 0x06 Connection Manager**

|**Attributes**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Open requests|Uint|Number of forward open re-<br>quests received.|
|2|Get|Open format rejects|Uint|Number of forward open re-<br>quests rejected due to bad for-<br>mat.|
|3|Get|Open resource rejects|Uint|Number of forward open re-<br>quests rejected due to lack of re-<br>sources.|
|4|Get|Other open rejects|Uint|Number of forward open re-<br>quests rejected due to other rea-<br>sons.|
|5|Get|Close requests|Uint|Number of forward close re-<br>quests received.|
|6|Get|Close format requests|Uint|Number of forward close re-<br>quests rejected due to bad for-<br>mat.|
|7|Get|Close other requests|Uint|Number of forward close re-<br>quests rejected due to other rea-<br>sons.|
|8|Get|Connection timeouts|Uint|Number of connection timeouts.|
|9|Get|Connection entry list|INT|Number of connection entries<br>ConnOpenBits ARRAY of BOOL<br>List of connection data.|

**Table 28: Instance Attribute - Class ID 0x28 Motor Data Object**

|**Attribute**|**Access**|**Name**|**Data type**|**Parameter**|**Description**|
|---|---|---|---|---|---|
|1|Get|Number of attrib-<br>utes supported|USINT|–|7|
|2|Get|List of attributes<br>supported|Array of USINT|–|3,6,7,8,9,12,15|

<span id="page-112"></span>

**Table 28: Instance Attribute - Class ID 0x28 Motor Data Object -** (continued)

|**Attribute**|**Access**|**Name**|**Data type**|**Parameter**|**Description**|
|---|---|---|---|---|---|
|3|Get/Set|Motor type|USINT|1-10 Motor<br>Construction|3: PM sync. motor<br>7: Squirrel cage induction<br>motor|
|6|Get/Set|Rated current|Uint|1-24 Motor Current|Unit: 100 mA|
|7|Get/Set|Rated voltage|Uint|1-22 Motor Voltage|Unit: V|
|8|Get/Set|Rated power|UDINT|1-20 Motor Power<br>[kW]|Unit: W|
|9|Get/Set|Rated frequency|Uint|1-23 Motor<br>Frequency|Unit: Hz|
|12|Get/Set|Pole count|Uint|1-39 Motor Poles|Number of poles in the mo-<br>tor|
|15|Get/Set|Base speed|Uint|1-25 Nominal Motor<br>Speed|Unit: RPM|

NOTE: Class ID 0x28 is only available when [5] ODVA is selected in parameter 8-10 Control Word Profile.

**Table 29: Instance Attributes - Class ID 0x29 Control Supervisor Object**

|**Attributes**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Number of attributes<br>supported|USINT|12|
|2|Get|List of supported attrib-<br>utes|Array of USINT|3,4,5,6,7,8,9,10,11,12,13,15|
|3|Get/Set|Run 1 (forward)|Boolean|Drive CTW bit 6=Run 1 XOR Run<br>2<br>Drive CTW bit 15=0|
|4|Get/Set|Run 2 (reverse)|Boolean|Drive CTW bit 6=Run 1 XOR Run<br>2<br>Drive CTW bit 15=1|
|5|Get/Set|Network control|Boolean|Parameter12-32 Net Control<br>value written from option|
|6|Get|State|USINT|The state of the CIP state ma-<br>chine|
|7|Get|Running 1|Boolean|Run 1 AND bit 11 in drive STW|
|8|Get|Running 2|Boolean|Run 2 AND bit 11 in drive STW|
|9|Get|Ready|Boolean|STATE_ENABLED or<br>STATE_STOPPING or<br>STATE_FAULT_STOP from state<br>machine|
|10|Get|Faulted|Boolean|Bit 3 in drive STW|
|11|Get|Warning|Boolean|Bit 7 in drive STW|
|12|Get/Set|Fault reset|Boolean|Bit 7 in drive CTW|

<span id="page-113"></span>

**Table 29: Instance Attributes - Class ID 0x29 Control Supervisor Object -** (continued)

|**Attributes**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|13|Get|Fault code|Uint|Mapping of parameter16-90<br>Alarm Wordto CIP-specific fault<br>codes.|
|15|Get|Control from net|Boolean|Parameter12-31 Net Reference<br>value written from option|

NOTE: Class ID 0x29 is only available when [5] ODVA is selected in parameter 8-10 Control Word Profile.

**Table 30: Attribute 13 Fault Code**

|**CIP malfunction code**|**Meaning**|**Drive code alarm word**|**CIP malfunction mean-**<br>**ing**|**CIP classification**|
|---|---|---|---|---|
|0|No alarm|0000 0000|No fault|–|
|0|Unused|0000 0001|No fault|–|
|4210|Drive overtemperature|0000 0002|Excessive device temper-<br>ature|MAR|
|2240|Ground fault|0000 0004|Short to ground|MAU|
|0|Unused|0000 0008|No fault|–|
|8100|Control word timeout|0000 0010|Communication|MIR|
|2310|Overcurrent|0000 0020|Continuous overcurrent|MAU|
|8302|Torque limit|0000 0040|Torque limiting|MAR|
|4310|Motor thermistor|0000 0080|Excess drive temperature|MAR|
|4310|Motor ETR overtempera-<br>ture|0000 0100|Excess drive temperature|MAR|
|2311|Inverted overloaded|0000 0200|Current inside the device,<br>No. 1|MAR|
|3220|DC-link undervoltage|0000 0400|Undervoltage inside the<br>device|MAR|
|3210|DC-link overvoltage|0000 0800|Overvoltage inside the<br>device|MAR|
|2130|Short circuiting|0000 1000|Short circuit|MAU|
|2213|Inrush fault|0000 2000|Overcurr. during start-up|MAR|
|3130|Mains phase loss|0000 4000|Phase failure|MAU|
|5210|AMT fail|0000 8000|Measurement circuit|MIR|
|1000|Live zero fault|0001 0000|General fault|MAR|
|6100|Internal fault|0002 0000|Internal software fault|MAU|
|7110|Brake resistor power limit|0004 0000|Brake chopper|MAU|
|3300|Motor phase U missing|0008 0000|Output voltage|MAU|
|3300|Motor phase V missing|0010 0000|Output voltage|MAU|
|3300|Motor phase W missing|0020 0000|Output voltage|MAU|

<span id="page-114"></span>

**Table 30: Attribute 13 Fault Code -** (continued)

|**CIP malfunction code**|**Meaning**|**Drive code alarm word**|**CIP malfunction mean-**<br>**ing**|**CIP classification**|
|---|---|---|---|---|
|8100|Fieldbus fault|0040 0000|Communication|MIR|
|5112|24 V supply fault|0080 0000|+24 V power supply|MAU|
|3100|Mains failure|0100 0000|Mains voltage|MAR|
|5110|1.8 V supply fault|0200 0000|Low-voltage power sup-<br>ply|MAU|
|7110|Brake resist. short circ.|0400 0000|Brake chopper|MAR|
|7110|Brake chopper fault|0800 0000|Brake chopper|MAR|
|0|Unused|1000 0000|No fault|–|
|0|Unused|2000 0000|No fault|–|
|0|Unused|4000 0000|No fault|–|
|0|Unused|8000 0000|No fault|–|

**Table 31: Services Supported**

|**Service code**|**Service name**|**Service description**|
|---|---|---|
|0Eh|Get_attribute_single|Returns contents of the specified attribute.|
|10h|Set_attribute_single|Sets the contents of the specified attribute.|
|05h|Reset|Resets the drive to its start-up state.|

**Table 32: Instance Attributes - Class ID 0x2A AC/DC Drive Object**

|**Attribute**|**Access rule**|**Information**|**Data type**|**Content**|
|---|---|---|---|---|
|1|Get|Number of attributes<br>supported|USINT|12.|
|2|Get|List of attributes sup-<br>ported|USINT|3,4,6,7,8,18,19,20,21,22,28,29.|
|3|Get|At reference|Boolean|Bit 8 of drive STW.|
|4|Get/Set|Network reference|Boolean|Value written to parameter10-14<br>Net Reference.|
|6|Get/Set|Drive mode|USINT|Mapping of values from parame-<br>ter1-00 Configuration Mode.|
|7|Get|Actual speed|INT|See attribute 22.|
|8|Get/Set|Reference speed|INT|See attribute 22.|
|18|Get/Set|Acceleration time|Uint|Scaled with attribute 28 and writ-<br>ten to parameter3-41 Ramp 1<br>Ramp Up Time.|
|19|Get/Set|Deceleration time|Uint|Scaled with attribute 28 and writ-<br>ten to parameter3-42 Ramp 1<br>Ramp Down Time.|

<span id="page-115"></span>

**Table 32: Instance Attributes - Class ID 0x2A AC/DC Drive Object -** (continued)

|**Attribute**|**Access rule**|**Information**|**Data type**|**Content**|
|---|---|---|---|---|
|20|Get/Set|Low speed limit|Uint|Scaled with attribute 22 and writ-<br>ten to parameter4-11 Motor<br>Speed High Limit [RPM].|
|21|Get/Set|High speed limit|Uint|Scaled with attribute 22 and writ-<br>ten to parameter4-13 Motor<br>Speed Low Limit [RPM].|
|22|Get/Set|Speed scale|SINT|Forms the speed reference and<br>main actual value for the drive to-<br>gether with attributes 7 and 8.|
|28|Get/Set|Time scale|SINT|Scaling factor for all time attrib-<br>utes.|
|29|Get|Ref from net|Boolean|Value of parameter10-14 Net<br>Reference.|

NOTE: Class ID 0x2A is only available when [5] ODVA is selected in parameter 8-10 Control Word Profile.

**Table 33: Attribute 6 Drive Mode**

|**Value of attribute 6**|**ODVA text**|**Value of parameter**1-00<br>Configuration Mode|**Drive text**|
|---|---|---|---|
|0|Vendor specific|Remaining values not listed be-<br>low.|N/A|
|1|Open-loop speed ctr.|0|Speed open loop|
|2|Closed-loop speed ctr.|1|Speed closed loop|
|3|Torque control|N/A|N/A|
|4|Process control|N/A|N/A|
|5|Position control|N/A|N/A|

**Table 34: Instance Attributes - Class ID 0xF5 Interface Object**

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description of attribute**|**Parameter**|
|---|---|---|---|---|---|
|1|Get|Status|DWORD|Interface status|–|
|2|Get|Configuration capa-<br>bility|DWORD|Interface capability flags|–|
|3|Get/Set|Configuration con-<br>trol|DWORD|Interface control flags|–|
|4|Get|Physical link object|STRUCT of:|Path to physical link object|–|
|||Path size|Uint|Size of path|–|
|||Path|Padded EPATH|Logical segments identify-<br>ing the physical link object|–|

<span id="page-116"></span>

**Table 34: Instance Attributes - Class ID 0xF5 Interface Object -** (continued)

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description of attribute**|**Parameter**|
|---|---|---|---|---|---|
|5|Get/Set|Interface configura-<br>tion|STRUCT of:|TCP/IP network interface<br>configuration|–|
|||IP address|UDINT|The device IP address|12-01 IP Address|
|||Network mask|UDINT|The device network mask|12-02 Subnet Mask|
|||Gateway address|UDINT|Default gateway address|12-03 Default Gateway|
|||Name server|UDINT|Primary name server|12-06 Name Servers, index<br>[0]|
|||Name server 2|UDINT|Secondary name server|12-06 Name Servers, index<br>[1]|
|||Domain name|STRING|Default domain name|12-07 Domain Name|
|6|Get/Set|Host name|STRING|Host name|12-08 Host Name|
|7|Get|–|UDINT|Safety network|–|
|8|Get|–|UDINT|TTL value|–|
|9|Get|–|UDINT|Multicast configuration|–|
|10|Get/Set|–|BOOL|Select ACD|–|
|11|Get|–|USINT|Last conflict detected|–|
|12|Get|–|BOOL|EtherNet/IP quick connect|–|
|13|Get/Set|–|UINT|Encapsulation inactivity<br>timeout|–|

Three instances of the link object are implemented:

- Instances 1 and 2 relate to the physical ports 1 and 2 of the option.

- Instance 3 relates to the internal interface of the option, after the built-in switch.

**Table 35: Instance Attribute - Class ID 0xF6 Link Object**

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description of attribute**|**Parameter**|
|---|---|---|---|---|---|
|1|Get|Interface speed|UDINT|Interface speed in Mbps,|12-13 Link Speed|
|||||that is, 0, 10, 100, 1000, and||
|||||so on.||
|2|Get|Interface flags|DWORD|Interface status flags.|–|
|3|Get|Physical address|ARRAY of 6 USINTs|MAC layer address.|12-09 Physical Address|

<span id="page-117"></span>

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description of attribute**|**Parameter**|
|---|---|---|---|---|---|
|4|Get|Interface counters|STRUCT of:|–|–|
|||In octets|UDINT|Octets received on the in-<br>terface.|12-98 Interface Counters,<br>index [0]|
|||In Ucast packets|UDINT|Unicast packets received<br>on the interface.|12-98 Interface Counters,<br>Index [1]|
|||In NUcast packets|UDINT|Non-unicast packets re-<br>ceived on the interface.|12-98 Interface Counters,<br>Index [2]|
|||In discards|UDINT|Inbound packets received<br>on the interface but dis-<br>carded.|12-98 Interface Counters,<br>Index [3]|
|||In errors|UDINT|Inbound packets that con-<br>tain errors (does not in-<br>clude_In discards_).|12-98 Interface Counters,<br>Index [4]|
|||In unknown protos|UDINT|Inbound packets with un-<br>known protocol.|12-98 Interface Counters,<br>Index [5]|
|||Out octets|UDINT|Octets sent on the inter-<br>face.|12-98 Interface Counters,<br>Index [6]|
|||Out Ucast packets|UDINT|Unicast packets sent on the<br>interface.|12-98 Interface Counters,<br>Index [7]|
|||Out NUcast packets|UDINT|Non-unicast packets sent<br>on the interface.|12-98 Interface Counters,<br>Index [8]|
|||Out discards|UDINT|Outbound packets dis-<br>carded.|12-98 Interface Counters,<br>Index [9]|
|||Out errors|UDINT|Outbound packets that<br>contain errors.|12-98 Interface Counters,<br>Index [10]|

<span id="page-118"></span>

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description of attribute**|**Parameter**|
|---|---|---|---|---|---|
|5|Get|Media counters|STRUCT:|Media-specific|–|
|||Alignment errors|UDINT|Frames received that are<br>not an integral number of<br>octets in length.|12-99 Media Counters,<br>index [0]|
|||FCS errors|UDINT|Frames received that do<br>not pass the FCS check.|12-99 Media Counters,<br>index [1]|
|||Single collision|UDINT|Successfully sent frames<br>which experienced exactly<br>1 collision.|12-99 Media Counters,<br>index [2]|
|||Multiple collisions|UDINT|Successfully sent frames<br>which experienced more<br>than 1 collision.|12-99 Media Counters,<br>index [3]|
|||SQE test errors|UDINT|Number of times the SQE<br>test error message is gener-<br>ated.|12-99 Media Counters,<br>index [4]|
|||Deferred transmis-<br>sions|UDINT|Frame for which the 1st<br>transmission attempt is de-<br>layed because the medium<br>is busy.|12-99 Media<br>Counters12-99 Media<br>Counters, index [5]|
|||Late collisions|UDINT|Number of times a colli-<br>sion is detected later than<br>512 bit times into the trans-<br>mission of a packet.|12-99 Media Counters,<br>index [6]|
|||Excessive collisions|UDINT|Frames for which transmis-<br>sion fails due to excessive<br>collisions.|12-99 Media Counters,<br>index [7]|
|||MAC transmit errors|UDINT|Frames for which transmis-<br>sion fails due to an internal<br>MAC sub layer transmit er-<br>ror.|12-99 Media Counters,<br>index [8]|
|||Carrier sense errors|UDINT|Times that the carrier sense<br>condition was lost or never<br>asserted when attempting<br>to send a frame.|12-99 Media Counters,<br>index [9]|
|||Frame too long|UDINT|Frames received that ex-<br>ceed the maximum al-<br>lowed frame.|12-99 Media Counters,<br>index [10]|
|||MAC receive errors|UDINT|Frame for which reception<br>on an interface fails due to<br>an internal MAC sub layer<br>receive error.|12-99 Media Counters,<br>index [11]|

<span id="page-119"></span>

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description of attribute**|**Parameter**|
|---|---|---|---|---|---|
|6|Set|Interface control|STRUCT of:|Configuration for physical<br>interface.|–|
|||Control bits|WORD|Interface control bits.|–|
|||Forced interface<br>speed|Uint|Speed at which the inter-<br>face shall be forced to op-<br>erate speed in Mbps (10,<br>100, 1000, and so on).|–|
|7|Get|Interface type|SHORT_STRING|Human-readable identifica-<br>tion.|–|
|8|Get|Interface state|USINT|Number of member in the<br>link list.|–|
|9|Get|Admin state|ARRAY OF Uint|Link list between internal<br>and all corresponding ex-<br>ternal interfaces.|–|
|10|Get|Interface label|STRING|–|–|
|11|Get|Interface capability|UINT|–|–|

**Table 36: Services Supported**

|**Service code**|**Supported**||**Service name**|**Description of service**|
|---|---|---|---|---|
||**Class**|**Instance**|||
|01h|Yes|Yes|Get_attribute_all|Returns a predefined listing of the object attributes.|
|0Eh|Yes|Yes|Get_attribute_single|Returns the contents of the specified attribute.|
|10h|–|Yes|Set_attribute_single|Modifies a single attribute.|
|43h|–|Yes|Get_and_clear|Gets, then clears the specified attribute (interface<br>counters or media counters).|

**Table 37: Class Attribute - Class ID 0x0F Parameter Object**

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description of attribute**|**Content**|
|---|---|---|---|---|---|
|1|Get|Revision|Uint|Revision of object|01|
|2|Get|Maximum instance|Uint|Maximum instance number|Variable|
|3|Get|Number of instances|Uint|Number of instances|Variable|
|8|Get|Parameter class de-<br>scriptor|WORD|Parameter description|0x03|
|9|Get|Configuration as-<br>sembly instance|Uint|Instance number of the<br>configuration assembly|0|
|10|Get/Set|Native language|USINT|Language ID for all charac-<br>ter array accesses|Variable|

<span id="page-120"></span>

**Table 38: Instance Attributes - Class ID 0x0F Parameter Object**

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description**|**Value**|
|---|---|---|---|---|---|
|1|Set/Get|Parameter value|Data type described<br>in attribute 5|Actual value of parameter.|Value of parameter from<br>drive.|
|2|Get|Link path size|USINT|Size of link path.|Variable.|
|3|Get|Link path|ARRAY:|CIP path of the origin of the<br>parameter.|Variable.|
|||Segment type/port|BYTE|–|–|
|||Segment address|Path|–|–|
|4|Get|Descriptor|WORD|Description of parameter.|See standard.|
|5|Get|Data type|EPATH|Data type code.|–|
|6|Get|Data size|USINT|Number of bytes in para-<br>meter value.|Variable.|
|7|Get|Parameter name<br>string|SHORT STRING|Human-readable text string<br>showing the parameter<br>name.|Parameter attribute from<br>the drive.|
|8|Get|Unit string|SHORT STRING|Human-readable text string<br>showing the parameter<br>unit.|Parameter attribute from<br>the drive.|
|9|Get|Help string|SHORT STRING|Human-readable text string<br>showing short online help.|Parameter attribute from<br>the drive.|
|10|Get|Minimum value|Data type described<br>in attribute 5|Generic minimum valid<br>value.|Parameter attribute from<br>the drive.|
|11|Get|Maximum value|Data type described<br>in attribute 5|Generic maximum valid<br>value.|Parameter attribute from<br>the drive.|
|12|Get|Default value|Data type described<br>in attribute 5|Default value of generic pa-<br>rameter.|Parameter attribute from<br>the drive.|
|13|Get|Scaling multiplier|Uint|Multiplier form scaling fac-<br>tor.|1|
|14|Get|Scaling divisor|Uint|Divisor for scaling factor.|1|
|15|Get|Scaling base|Uint|Base for scaling formula.|0|
|16|Get|Scaling offset|INT|Offset for scaling formula.|0|
|17|Get|Multiplier link|Uint|Parameter instance of mul-<br>tiplier source.|0|
|18|Get|Divisor link|Uint|Parameter instance of divi-<br>sor source.|0|
|19|Get|Base link|Uint|Parameter instance of base<br>source.|0|
|20|Get|Offset link|Uint|Parameter instance of off-<br>set source.|0|
|21|Get|Decimal precision|USINT|Specifies the parameter<br>value format.|Variable.|

<span id="page-121"></span>

**Table 39: Services Supported**

|**Service code**|**Supported**||**Service name**|**Description of service**|
|---|---|---|---|---|
||**Class**|**Instance**|||
|0Eh|Yes|Yes|Get_attribute_single|Returns contents of specified attribute.|
|01h|Yes|Yes|Get_attribute_all|Returns predefined listing of object attributes.|
|10h|No|Yes|Set_attriute_single|Modifies attribute.|
|4Bh|No|Yes|Get_Enum_string|Read enumerated string from the parameter in-<br>stance.|

**Table 40: Instance Attributes - Class ID 0x10 Parameter Group Object**

|**Attribute**|**Access rule**|**Name**|**Data type**|**Description**|**Contents**|
|---|---|---|---|---|---|
|1|Get|Group name string|SHORT_STRIN<br>G|Shows group name.|Name of group from the<br>drive.|
|2|Get|Number of group members|Uint|Number of parameters in<br>the group.|Value of n.|
|3|Get|First group parameter<br>(000–099)|Uint|Instance number of para-<br>meter object.|Variable.|
|4|Get|Second group parameter<br>(100–199)|Uint|Instance number of para-<br>meter object.|Variable.|
|...|Get|...|Uint|...|Variable.|
|n+2|Get|n<sup>th</sup>group parameter|Uint|Instance number of para-<br>meter object.|Variable.|

The CIP class ID 100–199 (0x64 to 0xC7) gives access to all parameters.

**Table 41: Class ID 0x64 to 0xC7 Objects**

|**Class (decimal)**|**Parameter range**|
|---|---|
|100|0-01 to 0-99|
|101|1-00 to 1-99|
|102|2-00 to 2-99|
|103|3-00 to 3-99|
|104|4-00 to 4-99|
|105|5-00 to 5-99|
|106|6-00 to 6-99|
|107|7-00 to 7-99|
|108|8-00 to 8-99|
|109|9-00 to 9-99|
|110|10-00 to 10-99|
|111|11-00 to 11-99|
|...|...|
|199|99-00 to 99-99|

<span id="page-122"></span>

The class instance and attribute act in the following way:

- 100 added to the parameter group = the value for the class.

- 100 added to the remaining parameter number = the value for the instance.

- 100 added to the array index of the parameter = the value for the attribute.

#### Examples:

- Parameter 0-01, index [0] = class 100, instance 101, attribute 100.

- Parameter 1-00, index [0] = class 101, instance 100, attribute 100.

- Parameter 2-59, index [0] = class 102, instance 159, attribute 100.

- Parameter 5-34, index [3] = class 105, instance 134, attribute 103.

- Parameter 6-54, index [9] = class 106, instance 154, attribute 109.

- Parameter 10-01, index [0] = class 110, instance 101, attribute 100.

All values are in decimal.

All parameters are accessed in the active setup (parameter 0-10 Active Set-up).

**Table 42: Services Supported**

|**Service code**|**Supported**||**Service name**|**Description of service**|
|---|---|---|---|---|
||**Class**|**Instance**|||
|0Eh|Yes|Yes|Get_attribute_single|Returns content of the specified attribute.|
|10h|No|Yes|Set_attribute_single|Modifies attribute.|
|4Bh|No|Yes|Get_att_scattered|Returns specified parameter values.|
|4Ch|No|Yes|Set_att_scattered|Set specified parameter values.|

## 7.2 Abbreviations

**Table 43: Definitions of Abbreviations**

|**Abbreviation**|**Definition**|
|---|---|
|API|Actual packet interval|
|CC|Control card|
|CIP™|Common industrial protocol|
|COS|Change of state|
|CTW|Control word|
|DHCP|Dynamic host configuration protocol|
|EIP|EtherNet/IP|
|EMC|Electromagnetic compatibility|
|FC|Frequency converter|
|I/O|Input/output|
|IP|Internet protocol|
|LCP|Local control panel|
|LED|Light-emitting diode|
|LSB|Least significant bit|

<span id="page-123"></span>

**Table 43: Definitions of Abbreviations -** (continued)

|**Abbreviation**|**Definition**|
|---|---|
|MAR|Major recoverable fault|
|MAU|Major unrecoverable fault|
|MAV|Main actual value (actual output)|
|MIR|Minor recoverable fault|
|MRV|Main reference value|
|MSB|Most significant bit|
|Msg|Message|
|N/A|Not applicable|
|ODVA|Open DeviceNet Vendors Association|
|PC|Personal computer|
|PLC|Programmable logic controller|
|PNU|Parameter numbre|
|REF|Reference (=MRV)|
|RTC|Real-time clock|
|STP|Spanning tree control|
|STW|Status word|

## 7.3 Conventions

- Numbered lists indicate procedures.

- Bulleted and dashed lists indicate listings of other information where the order of the information is not relevant.

- Bolded text indicates important information and section headings.

- Italicized text indicates the following:

   - ¢ Cross-reference.

   - ¢ Link.

   - ¢ Footnote.

   - ¢ Alarms/warnings

- Bolded and italicized text indicates the following:

   - ¢ Parameter name.

   - ¢ Parameter option.

   - ¢ Parameter group name.

- All dimensions in drawings are in metric values (imperial values in brackets).

- An asterisk (*) indicates the default setting of a parameter.

<span id="page-124"></span>

<span id="page-125"></span>

<span id="page-126"></span>

![](_img/p0126-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
