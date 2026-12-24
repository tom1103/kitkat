# 4 Control

## 4.1 I/O Assembly Instances

I/O assembly instances are defined process control objects with defined content comprising control and status information. Unlike DeviceNet, it is possible to run with asymmetrical instances. For example, 101/153 = 8 bytes/20 bytes.

It is not possible to mix instances across profiles, for example, 20/100. Assembly instances must be consistent to the ODVA or drive profile.

**Table 2: I/O Assembly Instance Options for Controlling and Monitoring the Drive**

|**Profile (parameter 8-10**<br>**Control Word Profile)**|**Direction**|**Instances**<br>**(decimal)**|**Size**<br>**(bytes)**|**Data**|||||
|---|---|---|---|---|---|---|---|---|
|ODVA|Originator⇒Target|20|4|CTW (20)|REF||||
|||21|4|CTW (21)|REF||||
||Target⇒Originator|70|4|STW (70)|MAV||||
|||71|4|STW (71)|MAV||||
|Drive|Originator⇒Target|100|4|CTW (FC)|REF||||
|||101|8|CTW (FC)|REF|PCD [2]|PCD [3]||
|||103|20|CTW (FC)|REF|PCD [2]|....|PCD [9]|
||Target⇒Originator|150|4|STW (FC)|MAV||||
|||151|8|STW (FC)|MAV|PCD [2]|PCD [9]||
|||153|20|STW (FC)|MAV|PCD [2]|....|PCD [9]|

NOTE: Use of 32-bit process data: To configure a 2-word (32-bit) parameter read/write, use 2 consecutive arrays in parameter 12-21 Process Data Config Write and parameter 12-22 Process Data Config Read, like [2]+[3], [4]+[5], [6]+[7], and so on. Read/write of 2-word values in arrays like [3]+[4], [5]+[6], [7]+[8] is not possible.

## 4.2 Auto Configuration Functionality

It is possible to configure all 10 read and write PCDs from the PLC using the drive I/O configuration.

<span id="page-27"></span>

NOTE: The PCD read and write configuration is only available for the I/O connection 103/153.

1. Add the drive using the EDS files.

2. Click _Drive properties_ > _Go to Module Definition_ .

3. Click _Change_ and add the 103/153 I/O connection.

![](_img/p0027-05.png){width=638px}

4. In the _Input_ row in the dialog box _Module Definition_ , click _Change_ in the column _Data Type_ .

![](_img/p0027-07.png){width=638px}

<span id="page-28"></span>

5. Add the Read PCDs as required for the 10 PCDs and click _OK_ .

6. In the _Output_ row in the dialog box _Module Definition_ , click _Change_ in the column _Data Type_ .

![](_img/p0028-03.png){width=638px}

7. Add the Write PCDs as required for the 10 PCDs and click _OK_ .

8. Download the configuration to the PLC. The Read and Write PCDs are mapped automatically in parameters 9-15 PCD Read, indices [0]–[9] and 9-16 PCD Write, indices [0]–[9].

## 4.3 EtherNet/IP Connections

### 4.3.1 Class-1 Connection

I/O connection using UDP transport. The EtherNet/IP interface supports maximum 1 class-1 connection, but several listen-only connections can be established if multicast is selected as the transport type. This type of connection is used for cyclic I/O and change-ofstate connections. The connection is established with a forward open-command, containing the following information:

- Transport type

- Data size

- Packet rate

- Production inhibit timeout

- Trigger

- Connection points

#### Transport type

Specified for both directions:

- Originator-to-target/target-to-originator

- Point-to-point

- Multicast (target-to-originator only)

<span id="page-29"></span>

#### Data size

Specified in bytes for both directions:

- Originator-to-target

- Target-to-originator

The data size depends on the assembly instance selected in Table 3.

**Table 3: Data Size**

|**Instances (decimal)**||**Data size (bytes)**|
|---|---|---|
|**Originator**⇒**target**|**Target**⇒**originator**||
|20, 21, 100|70, 71, 150|4|
|101|151|8|
|103|153|20|

#### Packet rate

Specified (in ms) for both directions: Originator⇒target/Target⇒originator.

Minimum packet rate supported: 1 ms.

#### Production inhibit timeout

Specifies (in ms) the timeout time for both directions.

#### Trigger

Selects the transport trigger type:

- Cyclic (data is sent based on API).

- Change-of-state (data is sent on change-of-state only). COS filters are set up in parameter 12-38 COS Filter.

#### Connection points

Specified for both directions: Originator⇒target/Target⇒originator.

**Table 4: Connection Points**

|**Profile (parameter 8-10 Control Word Pro-**|**Direction**|**Connection points (decimal)**|
|---|---|---|
|**file**|||
|ODVA|Originator⇒target|20, 21|
||Target⇒originator|70, 71|
|Drive|Originator⇒target|100, 101, 103|
||Target⇒originator|150, 151, 153|

### 4.3.2 Class-3 Connection

Cyclic connection using TCP transport. Maximum 6 class-3 connections are supported. This type of connection is used for explicit messaging. The connection is established with a forward open-command, containing the following information:

- Connection name

- Message parameters

<span id="page-30"></span>

#### Connection name

The given name for the connection.

#### Message parameters

- Service code

- Class

- Instance

- Attribute

- Member

- Request data

### 4.3.3 Control Word Profile

The control profile is selected in parameter 8-10 Control Word Profile.

- ODVA gives access to the ODVA-specific profiles and assembly instances:

   - ¢ 20

   - ¢ 21

   - ¢ 70

   - ¢ 71

- FC profile enables the Danfoss profile and assembly instances:

   - ¢ 100

   - ¢ 101

   - ¢ 103

   - ¢ 150

   - ¢ 151

   - ¢ 153

For more information on the different profiles, refer to the sections _Danfoss FC Profile_ and _ODVA Control Profile_ .

NOTE: Change of control profile: Is it only possible to change the control profile while the drive is stopped. Control word and reference are not recalculated to match the selected profile, but are kept at the last good known value.

### 4.3.4 Change-of-State, COS

The event-controlled operating mode is used to minimize network traffic. Messages are sent only if a defined state or value has changed. Insert COS filters to determine the condition for triggering a COS message (parameter 12-38 COS Filter) for each bit in the different PCD words. The filter acts like a logical AND function: if a bit in the filter is set to 1, the COS function triggers when there is a change to the corresponding bit the for PCD word.

To filter out undesired events for COS, use parameter 12-38 COS Filter. If a filter bit is set to 0, the corresponding I/O instance bit is unable to produce a COS message. By default, all bits in the COS filters are set to 0.

To signal that the connection has not been interrupted, or that the device is not powered off, a heartbeat message is sent within a specified time interval (heartbeat interval). This interval is defined in attribute heartbeat time of the connection objects, Class 0x01.

To avoid that the device produces heavy network traffic when a value changes frequently, a production inhibit time is defined in parameter 12-37 COS Inhibit Timer. This parameter defines the minimum time between 2 COS messages. If parameter 12-37 COS Inhibit Timer is set to 0, the production inhibit timer is disabled.

<span id="page-31"></span>

![](_img/p0031-01.png){width=682px}

**Figure 14: Different PCDs and Corresponding Filter Parameters**

## 4.4 Danfoss FC Profile

### 4.4.1 Control Word According to Danfoss FC Control Profile

![](_img/p0031-05.png){width=682px}

**Figure 15: Parameter 8-10 Control Word Profile set to [1] FC Profile**

**Table 5: Control Word Bits**

|**Bit**|**Bit value=0**|**Bit value=1**|
|---|---|---|
|00|Reference value|External selection lsb|
|01|Reference value|External selection msb|
|02|DC brake|Ramp|
|03|Coasting|No coasting|
|04|Quick stop|Ramp|
|05|Hold output frequency|Use ramp|
|06|Ramp stop|Start|
|07|No function|Reset|
|08|No function|Jog|
|09|Ramp 1|Ramp 2|
|10|Data invalid|Data valid|
|11|No function|Relay 01 active|
|12|No function|Relay 04 active|
|13|Parameter setup|Selection lsb|

<span id="page-32"></span>

**Table 5: Control Word Bits -** (continued)

|**Bit**|**Bit value=0**|**Bit value=1**|
|---|---|---|
|14|Parameter setup|Selection msb|
|15|No function|Reverse|

### 4.4.2 Explanation of the Control Word Bits

#### Bits 00/01, Reference Value

Bits 00 and 01 are used for selecting between the 4 reference values, which are pre-programmed in parameter 3-10 Preset Reference according to the following table.

**Table 6: Reference Values**

|**Programmed reference value**|**Parameter number**|**Bit 01**|**Bit 02**|
|---|---|---|---|
|1|3-10 [0]|0|0|
|2|3-10 [1]|0|1|
|3|3-10 [2]|1|0|
|4|3-10 [3]|1|1|

NOTE: In parameter 8-56 Preset Reference Select, select to define how bits 00/01 are linked with the corresponding function on the digital inputs.

#### Bit 02, DC Brake/Ramp

- Bit 02 = 0 leads to DC braking and stop. The braking current and duration are set in parameter 2-01 DC Brake Current and parameter 2-02 DC Braking Time.

- Bit 02 = 1 leads to ramping according to parameter 3-41 Ramp 1 Ramp Up Time.

#### Bit 03, Coasting/No Coasting

- Bit 03 = 0 leads to a stop.

- Bit 03 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-50 Coasting Select determines how bit 03 is linked with the corresponding function of the digital inputs.

#### Bit 04, Quick Stop/Ramp

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time.

- Bit 04 = 0 leads to a quick stop.

- Bit 04 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-51 Quick Stop Select determines how bit 04 is linked with the corresponding function of the digital inputs.

<span id="page-33"></span>

#### Bit 05, Hold Output Frequency/Use Ramp

- Bit 05 = 0 causes the present output frequency (in Hz) to freeze. The frozen frequency can then be changed only with the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to [21] Speed up and [22] Speed down.

NOTE: If freeze output is active, the drive can only be stopped in the following ways:

- Bit 03 Coasting stop

- Bit 02 DC brake

- Digital input (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to [5] DC brake inverse, [2] Coast inverse, or [3] Coast and reset inv.

#### Bit 06, Ramp Stop/Start

Normal ramp stop using the ramp times of the actual ramp as selected. Additionally, activation of the output relay 1 and 4 if the output frequency is 50 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relays.

- Bit 06 = 0 leads to a stop in which the motor speed is ramped down to stop via the selected ramp-down parameter.

- Bit 06 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-53 Start Select determines how bit 06 is linked with the corresponding functions of the digital inputs.

#### Bit 07, No Function/Reset

- Bit 07 = 0 means that there is no reset.

- Bit 07 = 1 resets a trip. Reset is activated when the signal changes from logic 0 to logic 1.

#### Bit 08, No Function/Jog

- Bit 08 = 1 means that the output frequency is as defined in parameter 3-19 Jog Speed [RPM].

#### Bit 09, Ramp 1/Ramp 2

- Bit 09 = 0 means that ramp 1 is active (parameter 3-40 Ramp 1 Type to parameter 3-47 Ramp 1 S-ramp Ratio at Decel. Start).

- Bit 09 = 1 means that ramp 2 is active (parameter 3-50 Ramp 2 Type to parameter 3-57 Ramp 2 S-ramp Ratio at Decel. Start).

#### Bit 10, Data Invalid/Valid

This bit tells the drive whether the control word should be used or ignored.

- Bit 10 = 0 ignores the control word giving the opportunity to turn off the control word when updating/reading parameters.

- Bit 10 = 1 uses the control word. This function is relevant because the control word is always contained in the telegram, regardless of the type of telegram.

#### Bit 11, No Function/Relay 01 Active

- Bit 11 = 0 means that the relay is not activated.

- Bit 11 = 1 means that relay 01 is activated if [36] Control word bit 11 is selected in parameter 5-40 Function Relay.

#### Bit 12, No Function/Relay 02

- Bit 12 = 0 means that the relay is not activated.

- Bit 12 = 1 means that relay 02 is activated if [37] Control Word Bit 12 is selected in parameter 5-40 Function Relay.

<span id="page-34"></span>

#### Bits 13/14, Setup Selection

Bits 13 and 14 are used for selecting between the 4 parameter setups according to the table below. The function is only possible if [9] Multi set-up has been selected in parameter 0-10 Active Set-up. The selection in parameter 8-55 Set-up Select determines how bits 13 and 14 are linked with the corresponding function of the digital inputs. Changing the setup while the drive is running is only possible if the setups have been linked in parameter 0-12 This Set-up Linked to.

**Table 7: Parameter Setups**

|**Setup**|**Bit 13**|**Bit 13**|
|---|---|---|
|1|0|0|
|2|1|0|
|3|0|1|
|4|1|1|

Bit 15, No Function/Reverse

- Bit 15 = 0 means no reversing.

- Bit 15 = 1 means reversing is active.

NOTE: In the factory setting, reversing is set to [0] Digital input in parameter 8-54 Reversing Select.

NOTE: Bit 15 only activates reversing when [1] Bus, [2] Logic AND, or [3] Logic OR is selected.

### 4.4.3 Status Word According to Danfoss FC Profile (STW)

The status word is used to notify a master, for example, a PC, about the status of the drive.

**Table 8: Status Word Bits**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|00|Control not ready|Control ready|
|01|Drive not ready|Drive ready|
|02|Coasting|Enable|
|03|No error|Trip|
|04|No error|Error (no trip)|
|05|Reserved|–|
|06|No error|Trip lock|
|07|No warning|Warning|
|08|Speed ≠ reference|Speed = reference|
|09|Local operation|Bus control|
|10|Out of frequency limit|Frequency limit OK|
|11|No operation|In operation|
|12|Drive OK|Stopped, autostart|
|13|Voltage OK|Voltage exceeded|

<span id="page-35"></span>

**Table 8: Status Word Bits -** (continued)

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|14|Torque OK|Torque exceeded|
|15|Thermal OK|Timer exceeded|

### 4.4.4 Explanation of the Status Word Bits

Bit 00, Control not Ready/Control Ready

- Bit 00 = 0 means that either bit 00, 01, or 02 of the control word is 0, or the drive is switched off (tripped).

- Bit 00 = 1 means that the drive control is ready, but there is not necessarily power supply to the unit present. For example, this situation could occur if 24 V external supply of the control system is used.

#### Bit 01, Drive not Ready/Drive Ready

Same meaning as bit 00, however, there is a supply of the power unit. The drive is ready when it receives the necessary start signals.

#### Bit 02, Coasting/Enable

- Bit 02 = 0 means that either bit 00, 01, or 02 of the control word is 0, or the drive is switched off (tripped).

- Bit 02 = 1 means that the drive can start the motor when a start command is given.

#### Bit 03, No Error/Trip

- Bit 03 = 0 means that there are no error conditions in the drive.

- Bit 03 = 1 means that the drive has tripped and requires a reset signal before it can start.

#### Bit 04, No Error/Error (no Trip)

- Bit 04 = 0 means that there is no fault in the drive.

- Bit 04 = 1 means that there is a fault in the drive, but it has not tripped.

#### Bit 05, Reserved

- Bit 05 is not used in the status word.

#### Bit 06, No Error/Trip Lock

- Bit 06 = 0 means that the drive is not in fault mode.

- Bit 06 = 1 means that the drive is tripped and locked.

#### Bit 07, No Warning/Warning

- Bit 07 = 0 means that there are no warnings.

- Bit 07 = 1 means that a warning has occurred.

#### Bit 08, Speed ≠ Reference/Speed = Reference

- Bit 08 = 0 means that the current motor speed deviates from the set speed reference value. This situation may occur, for example, when the speed is changed during start/stop through ramp up/ramp down.

- Bit 08 = 1 means that the current motor speed corresponds to the set speed reference value.

#### Bit 09, Local Operation/Bus Control

- Bit 09 = 0 indicates that the drive has been stopped via the [ _Stop_ ] key on the LCP, or that [0] Linked to hand/auto or [2] Local has been selected in parameter 3-13 Reference Site.

<span id="page-36"></span>

- Bit 09 = 1 means that the drive can be controlled via fieldbus/serial communication.

#### Bit 10, Out of Frequency Limit/Frequency Limit OK

- Bit 10 = 0 indicates that the output frequency is outside the limits set in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.

- Bit 10 = 1 means that the output frequency is within the indicated limits.

#### Bit 11, No Operation/In Operation

- Bit 11 = 0 means that the motor does not run.

- Bit 11 = 1 means that the drive has a start signal, or the output frequency is > 0 Hz.

#### Bit 12, Drive OK/Stopped, Autostart

- Bit 12 = 0 means that there is no temporary overloading of the inverter.

- Bit 12 = 1 means that the inverter has stopped due to overloading. However, the drive has not switched off (trip) and will start again after the overloading has ended.

#### Bit 13, Voltage OK/Voltage Exceeded

- Bit 13 = 0 means that the voltage limits of the drive are not exceeded.

- Bit 13 = 1 means that the direct voltage in the DC link of the drive is too low or too high.

#### Bit 14, Torque OK/Torque Exceeded

- Bit 14 = 0 means that the motor torque is below the limits set in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.

- Bit 14 = 1 means that the limit selected in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode is exceeded. The nominal torque can be read in parameter 16-16 Torque [Nm].

#### Bit 15, Thermal OK/Thermal Exceeded

- Bit 15 = 0 indicates that the timers for the motor thermal protection and thermal drive protection have not exceeded 100%.

- Bit 15 = 1 indicates that 1 of the timers has exceeded 100%.

## 4.5 ODVA Control Profile

### 4.5.1 Control Word under Instances 20/70 and 21/71

![](_img/p0036-22.png){width=682px}

**Figure 16: Parameter 8-10 Control Word Profile set to [5] ODVA**

<span id="page-37"></span>

**Table 9: Control Word Bits in Instances 20 and 21**

|**Bit**|**Instance 20**||**Instance 21**||
|---|---|---|---|---|
||**Bit value=0**|**Bit value=1**|**Bit value=0**|**Bit value=1**|
|00|Stop|Run|Fwd stop|Run fwd|
|01|–|–|Stop|Run rev|
|02|No function|Fault reset|No function|Fault reset|
|03|–|–|–|–|
|04|–|–|–|–|
|05|–|–|–|Net ctrl|
|06|–|–|–|Net ref|
|07–15|–|–|–|–|

### 4.5.2 Explanation of the Control Word Bits

#### Bit 00, Run Fwd

Bit 00 = 0 means that the drive has a stop command.

Bit 00 = 1 means that the drive start the motor in clockwise direction.

#### Bit 01, Run Rev

Bit 01=0 means that the drive has a stop command.

Bit 01=1 means that the drive starts in motor in counterclockwise direction.

#### Bit 02, Fault Reset

Bit 02=0 means that there is no trip reset.

Bit 02=1means that a trip is reset.

#### Bit 03, No Function

Bit 03 has no function.

Bit 04, No Function

Bit 04 has no function.

Bit 05, Net Control

Bit 05=0 means that the drive is controlled from the standard inputs.

Bit 05=1 means that EIP controls the drive.

NOTE: Changes affect parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

#### Bit 06, Net Reference

Bit 06=0 means that the reference comes from the standard inputs.

Bit 06=1 means that the reference comes from EIP.

<span id="page-38"></span>

NOTE: Changes affect parameter 3-15 Reference Resource 1 to parameter 3-17 Reference Resource 3. For the speed reference, see <u>4.6.2 Bus Speed Reference Value under Instances 20/70 and 21/71.</u>

### 4.5.3 Status Word under Instance 20/70 and 21/71

![](_img/p0038-03.png){width=682px}

**Figure 17: Status Word in Instances 70 and 71**

NOTE: Bits 00 and 02 in instance 70 are identical to bits 00 and 02 in the more extensive instance 71.

**Table 10: Status Word Bits in Instances 20 and 21**

|**Bit**|**Instance 70**||**Instance 71**||
|---|---|---|---|---|
||**Bit value=0**|**Bit value=1**|**Bit value=0**|**Bit value=1**|
|00|No fault|Fault|No fault|Fault|
|01|–|–|No warning|Warning|
|02|–|Running 1 fwd|–|Running 1 fwd|
|03|–|–|–|Running 2 rev|
|04|–|–|–|Ready|
|05|–|–|–|Ctrl from net|
|06|–|–|–|Ref. from net|
|07|–|–|–|At reference|
|08–15|–|–|State attribute||

### 4.5.4 Explanation of the Status Word Bits

#### Bit 00, Fault

Bit 00=0 means that there are no faults in the drive.

Bit 00=1 means that there is a fault in the drive.

#### Bit 01, Warning

Bit 01=0 means there is no unusual situation.

Bit 01=1 means that an abnormal condition has occurred.

#### Bit 02, Running 1

Bit 02=0 means that the drive is not in 1 of these states, or Run 1 is not set.

<span id="page-39"></span>

Bit 02=1 means that the drive state attribute is enabled or stopping, or fault-stop and bit 0 (Run 1) of the control word are set at the same time.

#### Bit 03, Running 2

Bit 03=0 means that the drive is not in 1 of these states, or Run 2 is not set.

Bit 03=1 means that the drive state attribute is enabled or stopping, or fault-stop and bit 0 (Run 2) of the control word are set at the same time.

#### Bit 04, Ready

Bit 04=0 means that the state attribute is in another state.

Bit 04=1 means that the state attribute is ready, enabled, or stopping.

#### Bit 05, Control from Net

Bit 05=0 means that the drive is controlled from the standard inputs.

Bit 05=1 means that EIP has control (start, stop, reverse) of the drive.

#### Bit 06, Ref from Net

Bit 06=0 means that the reference comes from inputs to the drive.

Bit 06=1 means that the reference comes from EIP.

#### Bit 07, At Reference

Bit 07=0 means that the motor runs, but the present speed is different from the preset speed reference, meaning that the speed is ramped up/down during start/stop.

Bit 07=1 means the drive and reference speeds are equal.

#### Bits 8–15, State Attribute

NOTE: This only applies to instance 71.

These bits show the state attribute of the drive as indicated in following table.

**Table 11: State Attribute of the Drive**

|**Bit**|**Meaning**|
|---|---|
|8|Not used|
|9|Start up|
|10|Not ready|
|11|Ready|
|12|Enabled|
|13|Stopping|
|14|Fault stop|
|15|Faulted|

For more details of the actual output speed, see 4.6.2 <u>Bus Speed Reference Value under Instances 20/70 and 21/71.</u>

<span id="page-40"></span>

## 4.6 Reference Handling

### 4.6.1 Bus Speed Reference Value

In FC profile (parameter 8-10 Control Word Profile = [0] FC profile), the reference is scaled as a normalized relative value in percent. The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

Depending on the setting of parameter 3-00 Reference Range, the reference is scaled from -maximum to +maximum or from minimum to maximum.

![](_img/p0040-08.png){width=682px}

**Figure 18: Scaling of Reference Values**

The actual reference [Ref.%] in the drive depends on the settings in the following parameters:

- Parameter 1-23 Motor Frequency

- Parameter 1-25 Motor Nominal Speed

- Parameter 3-02 Minimum Reference

- Parameter 3-03 Maximum Reference

All references provided to the drive are added to the total reference value. When the fieldbus controls a reference only, ensure that all other reference inputs are 0.

Digital and analog input terminals cannot be used for reference signals. The default setting (0%) can be maintained for preset references in parameter 3-10 Preset Reference.

NOTE: If the bus speed reference is negative, and the control word contains a run reverse signal, the drive runs clockwise (- to - is +).

MAV is scaled in the same way as the reference.

<span id="page-41"></span>

### 4.6.2 Bus Speed Reference Value under Instances 20/70 and 21/71

![](_img/p0041-02.png){width=682px}

**Figure 19: Bus Speed Reference Value under Instances 20/70 and 21/71**

The speed reference value is sent to the drive in the form of a 16-bit word. The value is sent directly in RPM.

<span id="page-42"></span>
