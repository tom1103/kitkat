# 5 Parameter Access

## 5.1 Explicit Messages

DeviceNet is based on the CAN protocol. Every message contains an 11 bit CAN identifier field to define the connection ID. These CAN identifiers are also used to determine access priority.

The MAC ID is stored in the header of the message, which is split into 4 different message groups, see Table 5.1.

|10|9|8|7|6|5|4<br>3|2|1|0|Identifier bits|
|---|---|---|---|---|---|---|---|---|---|---|
|0||Group|1 ID|||Source|MAC ID|||Message group 1|
|1|0|||MAC ID|||Group 2 ID|||Message group 2|
|1|1|Group 3 ID||||Source|MAC ID|||Message group 3|
|1|1|1|1|1||Group 4 ID||||Message group 4|
|1|1|1|1|1|1|1<br>X|X|X|X|Invalid CAN identifiers|

**Table 5.1 MAC ID**

It is possible to access frequency converter parameters via the standard DeviceNet service explicit message. Two classes of explicit messages are supported:

Message group 2: Explicit messages take place via pre-defined master/slave connections.

Message group 3: Explicit messages take place via dynamically established lower prioritized connections.

## 5.2 Object Classes

Access is available to the following standard DeviceNet objects.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Class ID 01h</td><td>Identity object</td><td>Class ID 10h</td><td>Parameter group object</td></tr>
<tr><td>Class ID 03h</td><td>DeviceNet object</td><td>Class ID 28h</td><td>Motor data object</td></tr>
<tr><td>Class ID 04h</td><td>Assembly object</td><td>Class ID 29h</td><td>Control supervisory object</td></tr>
<tr><td>Class ID 05h</td><td>Connection object</td><td>Class ID 2Ah</td><td>AC/DC drive object</td></tr>
<tr><td>Class ID 0Fh</td><td>Parameter object</td><td>Class ID 2Bh</td><td>Acknowledge handler object</td></tr>
</table>
</div>

**Table 5.2 Standard DeviceNet Objects**

The following DeviceNet vendor-specific objects are also available: Class ID 100d to 119d Danfoss classes.

The object classes are described in chapter 5.3 DeviceNet Object Classes and chapter 5.4 Danfoss Object Classes.

<span id="page-20"></span>

## 5.3 DeviceNet Object Classes

### 5.3.1 Class ID 01h Identity Object

Class ID 01h identity object is a standard DeviceNet object for identification of the device (frequency converter). Set the heartbeat interval in this object. The attributes supported for this class are listed in Table 5.3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Minimum/Maximum</strong></th><th><strong>Units</strong></th><th><strong>Default</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Vendor</td><td>USINT</td><td>–</td><td>–</td><td>97</td><td>Danfoss Drives Vendor code.</td></tr>
<tr><td>2</td><td>Get</td><td>Device Type</td><td>UNIT</td><td>–</td><td>–</td><td>2</td><td>AD/DC Motor.</td></tr>
<tr><td>3</td><td>Get</td><td>Product Code</td><td>UNIT</td><td>–</td><td>–</td><td>100</td><td>See chapter 3.2.1 EDS File.</td></tr>
<tr><td>4</td><td>Get</td><td>Revision</td><td>UNIT</td><td>–</td><td>–</td><td>–</td><td>Software version on FC 102, FC 202, or FC 300.</td></tr>
<tr><td>5</td><td>Get</td><td>Status</td><td>UNIT</td><td>–</td><td>–</td><td>–</td><td></td></tr>
<tr><td>6</td><td>Get</td><td>Serial Number</td><td>UDINT</td><td>–</td><td>–</td><td>–</td><td>From frequency converter.</td></tr>
<tr><td>7</td><td>Get</td><td>Product Name</td><td>String</td><td>–</td><td>–</td><td>–</td><td>FC 100, FC 202, or FC 300.</td></tr>
<tr><td>10</td><td>Get/Set</td><td>Heartbeat Interval</td><td>USINT</td><td>0–255</td><td>s</td><td>0</td><td>Oﬀ.</td></tr>
</table>
</div>

**Table 5.3 Class ID 0x01**

### 5.3.2 Class ID 03h DeviceNet Object

Class ID 03h DeviceNet object is a standard DeviceNet object for configuration and status of the DeviceNet connection. The attributes supported for this class are listed in Table 5.4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Minimum/Maximum</strong></th><th><strong>Units</strong></th><th><strong>Default</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get/Set</td><td>MAC ID</td><td>USINT</td><td>0–63</td><td>–</td><td>63</td><td>Node address.</td></tr>
<tr><td>2</td><td>Get/Set</td><td>Baud rate</td><td>USINT</td><td>0–2</td><td>–</td><td>0</td><td>0=125<br>1=250<br>2=500</td></tr>
<tr><td>4</td><td>Get</td><td>BOC</td><td>–</td><td>–</td><td>–</td><td>–</td><td>Bus-oﬀ counter.</td></tr>
<tr><td>5</td><td>Get</td><td>Allocate information</td><td>–</td><td>–</td><td>–</td><td>–</td><td>Only required if predeﬁned master/slave is implemented.</td></tr>
<tr><td>6</td><td>Get</td><td>MAC ID switch changed</td><td>BOOL</td><td>0–1</td><td>–</td><td>0</td><td>The node address switch has changed since the last power-up/reset.</td></tr>
<tr><td>7</td><td>Get</td><td>Baud rate switched from last power-up</td><td>BOOL</td><td>0–1</td><td>–</td><td>0</td><td>The baud rate switch has changed since the last power-up.</td></tr>
</table>
</div>

**Table 5.4 Class ID 0x03**

<span id="page-21"></span>

### 5.3.3 Class ID 04h Assembly Object

Class ID 04h assembly object is a standard DeviceNet object for transfer of the I/O instances (process data) described in chapter 4 Control. Using class ID 04h assembly object to send or read any of the defined instances, either by polling or explicit messaging. The attributes supported for this class are listed in Table 5.5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Minimum/Maximum</strong></th><th><strong>Units</strong></th><th><strong>Default</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Set</td><td>Data</td><td>ARRAY</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Stub/Full</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Set/Get</td><td>Stub</td><td>Parameter value</td><td>Data type<sup>1)</sup></td><td>Actual value of parameter.</td></tr>
<tr><td>2</td><td>Get</td><td>Stub</td><td>Link path size</td><td>USINT</td><td>Size of link path.</td></tr>
<tr><td>3</td><td>Get</td><td>Stub</td><td>Link path</td><td>ARRAY</td><td>DeviceNet's path to origin of the parameters.</td></tr>
<tr><td>–</td><td>–</td><td>–</td><td>Segment type/port</td><td>BYTE</td><td>–</td></tr>
<tr><td>–</td><td>–</td><td>–</td><td>Segment address</td><td>Path</td><td>–</td></tr>
<tr><td>4</td><td>Get</td><td>Stub</td><td>Descriptor</td><td>WORD</td><td>Description of parameter.</td></tr>
<tr><td>5</td><td>Get</td><td>Stub</td><td>Data type</td><td>EPATH</td><td>Data type code.</td></tr>
<tr><td>6</td><td>Get</td><td>Stub</td><td>Data size</td><td>USINT</td><td>Number of bytes in parameter value.</td></tr>
<tr><td>7</td><td>Get</td><td>Full</td><td>Parameter name string</td><td>SHORT<br>STRING</td><td>Text string representing the parameter name.</td></tr>
<tr><td>8</td><td>Get</td><td>Full</td><td>Units string</td><td>SHORT<br>STRING</td><td>Text string representing the parameter name.</td></tr>
<tr><td>9</td><td>Get/Set</td><td>Full</td><td>Help string</td><td>SHORT<br>STRING</td><td>Text string representing the parameter name.</td></tr>
<tr><td>10</td><td>Get</td><td>Full</td><td>Minimum value</td><td>Data type<sup>1)</sup></td><td>Minimum valid value.</td></tr>
<tr><td>11</td><td>Get</td><td>Full</td><td>Maximum value</td><td>Data type<sup>1)</sup></td><td>Maximum valid value.</td></tr>
<tr><td>12</td><td>Get</td><td>Full</td><td>Default value</td><td>Data type<sup>1)</sup></td><td>Parameters default value.</td></tr>
<tr><td>13</td><td>Get</td><td>Full</td><td>Scaling multiplier</td><td>UINT</td><td>Multiplier for scaling factor.</td></tr>
<tr><td>14</td><td>Get</td><td>Full</td><td>Scaling divisor</td><td>UINT</td><td>Divisor for scaling factor.</td></tr>
<tr><td>15</td><td>Get</td><td>Full</td><td>Scaling base</td><td>UINT</td><td>Base for scaling formula.</td></tr>
<tr><td>16</td><td>Get</td><td>Full</td><td>Scaling oﬀset</td><td>INT</td><td>Oﬀset for scaling formula.</td></tr>
<tr><td>17</td><td>Get</td><td>Full</td><td>Multiplier link</td><td>UINT</td><td>Parameter instance of multiplier source.</td></tr>
<tr><td>18</td><td>Get</td><td>Full</td><td>Divisor link</td><td>UINT</td><td>Parameter instance of divisor source.</td></tr>
<tr><td>19</td><td>Get</td><td>Full</td><td>Base link</td><td>UINT</td><td>Parameter instance of base source.</td></tr>
<tr><td>20</td><td>Get</td><td>Full</td><td>Oﬀset link</td><td>UINT</td><td>Parameter instance of oﬀset source.</td></tr>
<tr><td>21</td><td>Get</td><td>Full</td><td>Decimal precision</td><td>USINT</td><td>Speciﬁes parameter value format.</td></tr>
</table>
</div>

**Table 5.10 Attributes Supported for Class ID 0F4 Parameter Object**

1) Same data type as the parameter.

<span id="page-26"></span>

### 5.3.6 Class ID 10h Parameter Group Object

Class ID 10h parameter group object defines 14 parameter groups for all parameters of the frequency converters. One class instance exists for each parameter group. A readout of an instance contains the name of the current parameter group.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Instance</strong></th><th colspan="16"><strong>Name (maximum 16 characters)</strong></th></tr>
<tr><td>0</td><td>1</td><td>O</td><td>P</td><td>E</td><td>R</td><td>A</td><td>T</td><td>I</td><td>O</td><td>N</td><td></td><td>D</td><td>I</td><td>S</td><td>P</td><td>L</td><td>.</td></tr>
<tr><td>1</td><td>2</td><td>L</td><td>O</td><td>A</td><td>D</td><td>–</td><td>M</td><td>O</td><td>T</td><td>O</td><td>R</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>2</td><td>3</td><td>B</td><td>R</td><td>A</td><td>K</td><td>E</td><td>S</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>3</td><td>4</td><td>R</td><td>E</td><td>F</td><td>E</td><td>R</td><td>E</td><td>N</td><td>C</td><td>E</td><td>–</td><td>R</td><td>A</td><td>M</td><td>P</td><td>S</td><td>–</td></tr>
<tr><td>4</td><td>5</td><td>L</td><td>I</td><td>M</td><td>I</td><td>T</td><td>S</td><td>–</td><td>W</td><td>A</td><td>R</td><td>N</td><td>I</td><td>N</td><td>G</td><td>S</td><td>–</td></tr>
<tr><td>5</td><td>6</td><td>D</td><td>I</td><td>G</td><td>I</td><td>T</td><td>A</td><td>L</td><td>–</td><td>I</td><td>N</td><td>–</td><td>O</td><td>U</td><td>T</td><td>–</td><td>–</td></tr>
<tr><td>6</td><td>7</td><td>A</td><td>N</td><td>A</td><td>L</td><td>O</td><td>G</td><td>–</td><td>I</td><td>N</td><td>–</td><td>O</td><td>U</td><td>T</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>7</td><td>8</td><td>C</td><td>O</td><td>N</td><td>T</td><td>R</td><td>O</td><td>L</td><td>L</td><td>E</td><td>R</td><td>S</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>8</td><td>9</td><td>C</td><td>O</td><td>M</td><td>M</td><td>.</td><td>–</td><td>A</td><td>N</td><td>D</td><td>–</td><td>O</td><td>P</td><td>T</td><td>I</td><td>O</td><td>N</td></tr>
<tr><td>9</td><td>10</td><td>C</td><td>A</td><td>N</td><td>–</td><td>F</td><td>I</td><td>E</td><td>L</td><td>D</td><td>B</td><td>U</td><td>S</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>10</td><td>11</td><td>S</td><td>P</td><td>E</td><td>C</td><td>I</td><td>A</td><td>L</td><td>–</td><td>F</td><td>U</td><td>N</td><td>C</td><td>T</td><td>I</td><td>O</td><td>N</td></tr>
</table>
</div>

**Table 5.11 Class ID 10h Parameter Group Object**

### 5.3.7 Class ID 28h Motor Data Object

In class ID 28h motor data object, the current motor data can be configured and readout. The instances, attributes, and services supported for this class are listed in Table 5.12.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Generic maximum values</strong></th><th><strong>Units</strong></th><th><strong>Default</strong></th><th><strong>Description</strong></th><th><strong>Parameter</strong><br><strong>reference</strong></th></tr>
<tr><td>3</td><td>Get/set</td><td>Motor type</td><td>USINT</td><td>7</td><td>–</td><td>7</td><td>7 = Squirrel cage asynchronous motor</td><td>Parameter 1-10 Motor Construction</td></tr>
<tr><td>6</td><td>Get/set</td><td>Rated current</td><td>UNIT</td><td>0–100.00</td><td>100 mA</td><td>Drive dependent</td><td>Stator current rating (from motor nameplate)</td><td>Parameter 1-24 Motor Current</td></tr>
<tr><td>7</td><td>Get/set</td><td>Rated voltage</td><td>UNIT</td><td>200–500</td><td>Volt</td><td>Drive dependent</td><td>Base voltage rating (from motor nameplate)</td><td>Parameter 1-22 Motor Voltage</td></tr>
<tr><td>8</td><td>Get/set</td><td>Rated power</td><td>UDINT</td><td>0–18500</td><td>Watt</td><td>Drive dependent</td><td>Power rating at rated frequency (from motor nameplate)</td><td>Parameter 1-20 Motor Power [kW]</td></tr>
<tr><td>9</td><td>Get/set</td><td>Rated frequency</td><td>UNIT</td><td>1–1000</td><td>Hz</td><td>Drive dependent</td><td>Elec. frequency rating (from motor nameplate)</td><td>Parameter 1-23 Motor Frequency</td></tr>
<tr><td>12<sup>1)</sup></td><td>Get/set</td><td>Pole count</td><td>UINT</td><td>–</td><td>–</td><td>Drive dependent</td><td>Pole numbers in the motor</td><td>Parameter 1-39 Motor Poles</td></tr>
<tr><td>15</td><td>Get/set</td><td>Base speed</td><td>UNIT</td><td>100–60000</td><td>RPM</td><td>Drive dependent</td><td>Nominal motor speed (from motor nameplate)</td><td>Parameter 1-25 Motor Nominal Speed</td></tr>
</table>
</div>

**Table 5.12 Class ID 0x28**

<span id="page-27"></span>

### 5.3.8 Class ID 29h Control Supervisory Object

The control supervisory object can be used for process control and monitoring of the frequency converter as an alternative to the I/O instances defined in chapter 4 Control. The attributes supported for this class are listed in Table 5.13.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Minimum/Maximum</strong></th><th><strong>Default</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Get/Set</td><td>Run 1</td><td>Bool</td><td>0–1</td><td>–</td><td>Run fwd, see note below</td></tr>
<tr><td>4</td><td>Get/Set</td><td>Run 2</td><td>Bool</td><td>0–1</td><td>–</td><td>Run rev, see note below</td></tr>
<tr><td>5</td><td>Get/Set</td><td>NetCtrl</td><td>Bool</td><td>0–1</td><td>1</td><td>0 = Local control<br>1 = Control from network</td></tr>
<tr><td>6</td><td>Get</td><td>State</td><td>USINT</td><td>0–7</td><td>–</td><td>0 = Vendor speciﬁc<br>1 = Start-up<br>2 = Not ready<br>3 = Ready<br>4 = Enabled<br>5 = Stop<br>6 = Fault stop<br>7 = Fault</td></tr>
<tr><td>7</td><td>Get</td><td>Running 1</td><td>Bool</td><td>0–1</td><td>0</td><td>0 = Other state<br>1 = (Enable and Run 1)<br>or (Stopping and Running 1)<br>or (Fault Stop and Running 1)</td></tr>
<tr><td>8</td><td>Get</td><td>Running 2</td><td>Bool</td><td>0–1</td><td>0</td><td>0 = Other state<br>1 = (Enable and Run 2)<br>or (Stopping and Running 2)<br>or (Fault Stop and Running 2)</td></tr>
<tr><td>9</td><td>Get</td><td>Ready</td><td>Bool</td><td>0–1</td><td>–</td><td>0 = Other state<br>1 = Ready or Enabled or Stopping</td></tr>
<tr><td>10</td><td>Get</td><td>Fault</td><td>Bool</td><td>0–1</td><td>0</td><td>0 = No faults present<br>1 = Fault occurred (latched)</td></tr>
<tr><td>12</td><td>Get/Set</td><td>Fault Rst</td><td>Bool</td><td>0–1</td><td>–</td><td>0 = No action<br>1 -&gt;1 = Reset fault</td></tr>
<tr><td>13</td><td>Get</td><td>Fault Code</td><td>UINT</td><td>–</td><td>–</td><td></td></tr>
<tr><td>15</td><td>Get</td><td>Ctrl From Net</td><td>Bool</td><td>0–1</td><td>1</td><td>0 = Control is local<br>1 = Control is from network</td></tr>
<tr><td>16</td><td>Get/Set</td><td>DN Fault Mode</td><td>UINT</td><td>0–2</td><td>1</td><td>Action on loss of DeviceNet<br>0 = Fault + Stop<br>1 = Ignore (warning optional)<br>2 = Danfoss speciﬁc</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data</strong><br><strong>type</strong></th><th><strong>Minimum/Maximum</strong></th><th><strong>Default</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Set</td><td>ACK timer</td><td>UINT</td><td>0–65535</td><td>16</td><td>Time to wait for ACK before resending.</td></tr>
<tr><td>2</td><td>Get/Set</td><td>Retry timer</td><td>USINT</td><td>0–255</td><td>1</td><td>Number of ACK-timeouts to wait before producing.<br>RetryLimit_Reache event.</td></tr>
<tr><td>3</td><td>Get/Set</td><td>COS</td><td>UINT</td><td>–</td><td>–</td><td>Connection instance ID</td></tr>
</table>
</div>

**Table 5.15 Class ID 0x2B**

## 5.4 Danfoss Object Classes

Use the Danfoss classes for read and write of all parameter values of the frequency converters. A corresponding object class is defined for each parameter group. Table 5.16 shows the classes supported, and their relationship to the parameters.

The class instance and attribute act in the following way:

- 100 added to the parameter group = the value for the class.

- 100 added to the remaining parameter number = the value for the instance.

- 100 added to the array index of the parameter = the value for the attribute.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter range</strong></th><th><strong>Class</strong></th></tr>
<tr><td>Parameter 0-00 – 0-99</td><td>Class 100</td></tr>
<tr><td>Parameter 1-00 – 1-99</td><td>Class 101</td></tr>
<tr><td>Parameter 2-00 – 2-99</td><td>Class 102</td></tr>
<tr><td>Parameter 3-00 – 3-99</td><td>Class 103</td></tr>
<tr><td>Parameter 4-00 – 4-99</td><td>Class 104</td></tr>
<tr><td>Parameter 5-00 – 5-99</td><td>Class 105</td></tr>
<tr><td>Parameter 6-00 – 6-99</td><td>Class 106</td></tr>
<tr><td>Parameter 7-00 – 7-99</td><td>Class 107</td></tr>
<tr><td>Parameter 8-00 – 8-99</td><td>Class 108</td></tr>
<tr><td>Parameter 10-00 – 10-99</td><td>Class 110</td></tr>
<tr><td>Parameter 11-00 – 11-99</td><td>Class 111</td></tr>
<tr><td>Parameter 13-00 – 13-99</td><td>Class 113</td></tr>
<tr><td>Parameter 14-00 – 14-99</td><td>Class 114</td></tr>
<tr><td>Parameter 15-00 – 15-99</td><td>Class 115</td></tr>
<tr><td>Parameter 16-00 – 16-99</td><td>Class 116</td></tr>
</table>
</div>

### 5.4.1 Examples

- **Examples: (fictitious parameters) (all values in decimal) •** Parameter 0-01 Language [index 0] = Class 100; instance 101; attribute 100

   - Parameter 1-00 Configuration Mode [index 0] = Class 101; instance 100; attribute 100

   - Parameter 3-41 Ramp 1 Ramp Up Time [index 0] = Class 103; instance 141; attribute 100

   - Parameter 1-55 U/f Characteristic - U [index 3] = Class 101; instance 155; attribute 103

   - Parameter 6-54 Terminal 42 Output Timeout Preset [index 9] = Class 106; instance 154; attribute 109

   - Parameter 10-01 Baud Rate Select [index 0] = Class 110; instance 101; attribute 100

**Table 5.16 Danfoss Classes**

<span id="page-30"></span>
