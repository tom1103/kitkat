# 4 Control

## 4.1 DeviceNet Process Control Modes

### 4.1.1 Polling

This section describes 2 of 3 possible process control modes:

- Polling.

- Change of state (COS).

The 3rd FC control mode uses the acyclic mode explicit messaging via the standard DeviceNet control supervisory object class 29H. The control supervisory object is described in chapter 5.3 DeviceNet Object Classes.

Table 4.1 is a classic master/slave connection and the standard DeviceNet operating mode. The master controls the data exchange by sending cyclic poll-requests to the connected slave, and the slave answers by sending a pollresponse to the master. The master can control and monitor the frequency converter by polling the DeviceNet or Danfoss objects (I/O instances).

![](_img/p0011-11.png){width=285px}

**Table 4.1 Standard DeviceNet Operation Mode - Polled I/O**

### 4.1.2 Change of State, COS

COS is an event-controlled operating mode used to minimize network traffic. Messages are transmitted only if a defined state or value has changed. The condition for triggering a COS message is determined by the insertion of COS-filters (parameter 10-20 COS Filter 1 to parameter 10-23 COS Filter 4), for each bit in the different PCD words. The filter acts like a logical AND function: If a bit in the filter is set to 1, the COS function triggers after a change to the corresponding bit for the PCD word.

![](_img/p0011-15.png){width=643px}

**Illustration 4.1 Different PCDs and the Corresponding Filter Parameters**

Parameter 10-20 COS Filter 1 to parameter 10-23 COS Filter 4 can be used to filter out undesired events for COS. If a filter bit is set to 0, the corresponding I/O instance bit is unable to produce a COS message. By default, all bits in the COS filters are set to 0.

To signal that the connection has not been interrupted, or the device is not powered off, a heartbeat message is transmitted within a specified time interval (heartbeat interval). This interval is defined in attribute heartbeat time of the connection object, class code 0x05.

To prevent the device from producing heavy network traffic if a value changes frequently, the production inhibit time (an attribute of the connection object) is defined. This parameter defines the minimum time between 2 COS messages.

<span id="page-12"></span>

The attribute expected package rate defines the maximum time between 2 COS messages even when the value is unchanged. In the event of COS connection, the explicit package rate is identical with the heartbeat interval mentioned above. This timer is used both as transmission trigger and inactivity watchdog, depending on whether the connection is producer or consumer.

## 4.2 I/O Assembly Instances

I/O assembly instances are several defined process control objects with defined content comprising control and status information. Illustration 4.2 shows the I/O assembly instance options for controlling and monitoring the frequency converter.

![](_img/p0012-06.png){width=643px}

**Illustration 4.2 I/O Assembly Instance Options**

## 4.3 Process Data

Process data comprises the control and status data in the I/O assembly instances.

The CTW, MRV, STW, and MAV have defined formats and functions, depending on the I/O instance selected. PCD 3 and PCD 4 are freely configurable, for instance 101/151 via parameter 10-11 Process Data Config Write and parameter 10-12 Process Data Config Read.

All PCDs are freely configurable for instance 102/152.

DeviceNet provides a flexible way to customize the number of process data (I/O words) and the functionality of each word. To activate the user definable process data, select the I/O instance 101/151 in parameter 10-10 Process Data Type Selection. This changes the I/O size to 4 words in the input and output area. This selection uses the Danfoss-specific profile for the control word and status word as well as for the main reference value/main actual value.

The first 2 words are fixed on the DeviceNet, whereas PCD 3 and PCD 4 are user configurable. The number of PCDs active in a system is fixed to 2 words.

**NOTICE**

**To select [1] Instance 101/151 in parameter 10-10 Process Data Type Selection, set parameter 8-10 Control Word Profile to [0] FC profile.**

To enable use of PCD data from the DeviceNet, configure the contents of each single PCD word in parameter 10-11 Process Data Config Write and parameter 10-12 Process Data Config Read. Changes to parameter 10-11 Process Data Config Write and parameter 10-12 Process Data Config Read are effected immediately in the PCD data.

<span id="page-13"></span>

![](_img/p0013-03.png){width=636px}

*Illustration 4.3 Process Data*

- 4.4 ODVA Control Profile

#### Explanation of the bits:

#### Bit 0, Run Fwd

### 4.4.1 Control Word under Instances 20/70 and 21/71

Set parameter 8-10 Control Word Profile to ODVA and select the instance in parameter 10-10 Process Data Type Selection.

![](_img/p0013-09.png){width=307px}

**Illustration 4.4 The Control Word in Instances 20 and 21**

Bit 0 = 0: The frequency converter has a stop command. Bit 0 = 1: Leads to a start command, and the frequency converter runs the motor clockwise.

#### Bit 1, Run Rev

Bit 1 = 0: Leads to a stop of the motor. Bit 1 = 1: Leads to a start reverse of the motor, and the frequency converter runs the motor counterclockwise.

#### Bit 2, Fault Reset

Bit 2 = 0: There is no reset of a trip. Bit 2 = 1: A trip is reset.

#### Bit 3, No function

Bit 3: No function.

#### Bit 4, No function

**NOTICE**

**The bits 00 and 02 in instance 20 are identical with bits 00 and 02 in the more extensive instance 21.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th colspan="2"><strong>Instance 20</strong></th><th colspan="2"><strong>Instance 21</strong></th></tr>
<tr><td><strong>Bit = 0</strong></td><td><strong>Bit = 1</strong></td><td><strong>Bit = 0</strong></td><td><strong>Bit = 1</strong></td></tr>
<tr><td>00</td><td>Stop</td><td>Run Fwd</td><td>Stop</td><td>Run Fwd</td></tr>
<tr><td>01</td><td>–</td><td>–</td><td>Stop</td><td>Run Rev</td></tr>
<tr><td>02</td><td>No function</td><td>Fault reset</td><td>No function</td><td>Fault reset</td></tr>
<tr><td>03</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>04</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>05</td><td>–</td><td>–</td><td>–</td><td>Net Ctrl</td></tr>
<tr><td>06</td><td>–</td><td>–</td><td>–</td><td>Net Ref</td></tr>
<tr><td>07–15</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

Bit 4: No function.

#### Bit 5, Net Control

Bit 5 = 0: The frequency converter is controlled via the standard inputs.

Bit 5 = 1: The DeviceNet controls the frequency converter.

**NOTICE**

**Changes affect parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.**

#### Bit 6, Net Reference

Bit 6 = 0: Reference is from the standard inputs. Bit 6 = 1: Reference is from DeviceNet.

**Table 4.2 Bits in Instances 20 and 21**

<span id="page-14"></span>

**NOTICE**

**Changes affect parameter 3-15 Reference Resource 1 to parameter 3-17 Reference Resource 3.**

For the speed reference, see chapter 4.4.3 Bus Speed Reference Value under Instances 20/70 and 21/71.

#### Bit 3, Running 2

Bit 3 = 0: The frequency converter is not in the running reverse state, or run 2 is not set.

Bit 3 = 1: The frequency converter state attribute is enabled or stopping, or fault-stop and bit 0 (run 2) of the control word are set at the same time.

#### Bit 4, Ready

### 4.4.2 Status Word under Instances 20/70 and 21/71

Bit 4 = 0: The state attribute is in another state.

Bit 4 = 1: The state attribute is ready, enabled, or stopping.

#### Bit 5, Control from net

![](_img/p0014-14.png){width=307px}

**Illustration 4.5 Status Word in Instances 70 and 71**

Bit 5 = 0: The frequency converter is controlled from the standard inputs.

Bit 5 = 1: The DeviceNet has control (start, stop, reverse) of the frequency converter.

#### Bit 6, Ref from net

Bit 6 = 0: The reference comes from inputs to the frequency converter.

Bit 6 = 1: The reference comes from the DeviceNet.

**NOTICE**

**The bits 00 and 02 in instance 70 are identical with bits 00 and 02 in the more extensive instance 71.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th colspan="2"><strong>Instance 70</strong></th><th colspan="2"><strong>Instance 71</strong></th></tr>
<tr><td><strong>Bit = 0</strong></td><td><strong>Bit = 1</strong></td><td><strong>Bit = 0</strong></td><td><strong>Bit = 1</strong></td></tr>
<tr><td>00</td><td>–</td><td>Fault</td><td>–</td><td>Fault</td></tr>
<tr><td>01</td><td>–</td><td>–</td><td>–</td><td>Warning</td></tr>
<tr><td>02</td><td>–</td><td>Running 1 Fwd</td><td>–</td><td>Running 1 Fwd</td></tr>
<tr><td>03</td><td>–</td><td>–</td><td>–</td><td>Running 2 Rev.</td></tr>
<tr><td>04</td><td>–</td><td>–</td><td>–</td><td>Ready</td></tr>
<tr><td>05</td><td>–</td><td>–</td><td>–</td><td>Control from Net</td></tr>
<tr><td>06</td><td>–</td><td>–</td><td>–</td><td>Reference from Net</td></tr>
<tr><td>07</td><td>–</td><td>–</td><td>–</td><td>At reference</td></tr>
<tr><td>08–15</td><td>–</td><td>–</td><td colspan="2">State attribute</td></tr>
</table>
</div>

**Table 4.3 Bits in Instances 70 and 71**

#### Explanation of the bits:

#### Bit 0, Fault

Bit 0 = 0: There is no fault in the frequency converter. Bit 0 = 1: There is a fault in the frequency converter.

#### Bit 1, Warning

Bit 0 = 0: There is no unusual situation.

#### Bit 7, At reference

Bit 7 = 0: The motor is running, but the present speed is different from the preset speed reference, for example, the speed is being ramped up/down during start/stop. Bit 7 = 1: The frequency converter and reference speeds are equal.

#### Bit 8–15, State attribute

(Instance 71 only)

Represents the state attribute of the frequency converter, as indicated in Table 4.4.

|**Bit number**|**Meaning**|
|---|---|
|8|(Vendor specific)|
|9|Start up|
|10|Not ready|
|11|Ready|
|12|Enabled|
|13|Stopping|
|14|Fault stop|
|15|Faulted|

**Table 4.4 State Attribute (Instance 71)**

For more details of the actual output speed, see chapter 4.4.4 Actual Output Speed under Instances 20/70 and 21/71.

### 4.4.3 Bus Speed Reference Value under Instances 20/70 and 21/71

Bit 0 = 1: An abnormal condition has arisen.

#### Bit 2, Running 1

Bit 2 = 0: The frequency converter is not in the running forward state, or run 1 is not set.

Bit 2 = 1: The frequency converter state attribute is enabled or stopping, or that fault-stop and bit 0 (run 1) of the control word are set at the same time.

The speed reference value is transmitted to the frequency converter as a 16-bit word. The value is transmitted as a whole number. Negative figures are formatted by 2’s complement.

<span id="page-15"></span>

![](_img/p0015-03.png){width=307px}

## 4.5 FC Control Profile

### 4.5.1 Control Word under Instances 100/150, 101/151, and 102/152

**Illustration 4.6 Speed Reference Value**

The bus speed reference has the following format: Parameter 3-00 Reference Range = 0 [refMIN to refMAX] 0 (0000 hex) [RPM] to + 32767 (7FFF hex) [RPM] Parameter 3-00 Reference Range = 1 [-refMAX to +refMAX] -32767 (8001 hex ) to +32767 [RPM] (7FFF hex)

The actual reference [Ref. %] in the frequency converter depends on the settings in the following parameters: Parameter 1-23 Motor Frequency Parameter 1-25 Motor Nominal Speed Parameter 3-03 Maximum Reference

**NOTICE**

**When the bus speed reference is negative, and the control word contains a run reverse signal, the frequency converter runs clockwise (- - is +).**

#### Example:

Parameter 1-25 Motor Nominal Speed = 1420 RPM Parameter 1-23 Motor Frequency = 50 Hz Parameter 3-03 Maximum Reference = 1420 RPM

To run the motor at 25%, the reference transmitted must be: (1420x0.25) = 355 = 16.3 hex 163 hex ⇒ 25% ⇒ Fout = 12.5 Hz

### 4.4.4 Actual Output Speed under Instances 20/70 and 21/71

![](_img/p0015-15.png){width=307px}

**Illustration 4.7 Actual Output Speed Value**

The value of the actual speed of the motor, is transmitted in the form of a 16-bit word.

The value is transmitted as a whole number (negative figures are formed with 2's complement).

-32767 (8000 hex) [RPM] to +32767 [RPM] (7FFF hex) [RPM]

To select FC protocol in the control word, set parameter 8-10 Control Word Profile to [0] FC profile. The control word is used to send commands from a master (PLC or PC) to a slave (frequency converter).

![](_img/p0015-21.png){width=307px}

**Illustration 4.8 Control Words in Instances 100, 101, and 102**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value = 0</strong></th><th><strong>Bit value = 1</strong></th></tr>
<tr><td>00</td><td>Reference value</td><td>External selection lsb</td></tr>
<tr><td>01</td><td>Reference value</td><td>External selection msb</td></tr>
<tr><td>02</td><td>DC brake</td><td>Ramp</td></tr>
<tr><td>03</td><td>Coasting</td><td>No coasting</td></tr>
<tr><td>04</td><td>Quick stop</td><td>Ramp</td></tr>
<tr><td>05</td><td>Hold output frequency</td><td>Use ramp</td></tr>
<tr><td>06</td><td>Ramp stop</td><td>Start</td></tr>
<tr><td>07</td><td>No function</td><td>Reset</td></tr>
<tr><td>08</td><td>No function</td><td>Jog</td></tr>
<tr><td>09</td><td>Ramp 1</td><td>Ramp 2</td></tr>
<tr><td>10</td><td>Data invalid</td><td>Data valid</td></tr>
<tr><td>11</td><td>No function</td><td>Relay 01 active</td></tr>
<tr><td>12</td><td>No function</td><td>Relay 04 active</td></tr>
<tr><td>13</td><td>Parameter set-up</td><td>Selection lsb</td></tr>
<tr><td>14</td><td>Parameter set-up</td><td>Selection msb</td></tr>
<tr><td>15</td><td>No function</td><td>Reverse</td></tr>
</table>
</div>

**Table 4.5 Bits in Instances 100, 101, and 102**

#### Explanation of the control bits: Bits 00/01

Bits 00 and 01: Select between the 4 reference values, which are pre-programmed in parameter 3-10 Preset Reference according to Table 4.6.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Programmed reference value</strong></th><th><strong>Parameter</strong></th><th><strong>Bit 01</strong></th><th><strong>Bit 00</strong></th></tr>
<tr><td>1</td><td>3-10 [0]</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>3-10 [1]</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>3-10 [2]</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>3-10 [3]</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 4.6 Reference Values**

<span id="page-16"></span>

**NOTICE**

**In parameter 8-56 Preset Reference Select, a selection is made to define how bit 00/01 gates with the corresponding function on the digital inputs.**

#### Bit 02, DC brake

Bit 02 = 0: Leads to DC braking and stop. Braking current and duration are set in parameter 2-01 DC Brake Current and parameter 2-02 DC Braking Time. Bit 02 = 1: Leads to ramping.

#### Bit 03, Coasting

Bit 03 = 0: Causes the frequency converter to immediately release the motor (the output transistors are disabled), and coasts to a standstill.

Bit 03 = 1: Enables the frequency converter to start the motor if the other starting conditions are fulfilled.

**NOTICE**

**In parameter 8-50 Coasting Select, a selection is made to define how bit 03 gates with the corresponding function on a digital input.**

#### Bit 04, Quick stop

Bit 04 = 0: Causes a stop, in which the motor speed is ramped down to stop via parameter 3-81 Quick Stop Ramp Time.

#### Bit 05, Hold output frequency

Bit 05 = 0: Causes the present output frequency (in Hz) to freeze. The frozen output frequency can then be changed only with the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to speed up and speed down.

**NOTICE**

**If hold output is active, only the following can stop the frequency converter:**

- **Bit 03 coasting stop.**

- **Bit 02 DC braking.**

- **Digital input (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to DC braking, coasting stop, or reset and coasting stop.**

#### Bit 06, Ramp stop/start

Bit 06 = 0: Causes a stop, in which the motor speed is ramped down to stop via the selected ramp down parameter.

Bit 06 = 1: Allows the frequency converter to start the motor, if the other starting conditions are fulfilled.

**NOTICE**

**In parameter 8-53 Start Select, a selection is made to define how bit 06 ramp stop/start gates with the corresponding function on a digital input.**

#### Bit 07, Reset

Bit 07 = 0: Does not cause a reset.

Bit 07 = 1: Resets a trip. Reset is activated on the leading edge of the signal, that is, when changing from logic 0 to logic 1.

#### Bit 08, Jog

Bit 08 = 1: The frequency converter ramps up/ramps down according to the setting in parameter 3-19 Jog Speed [RPM].

#### Bit 09, Selection of ramp 1/2

Bit 09 = 0: Ramp 1 is active (parameter 3-40 Ramp 1 Type to parameter 3-47 Ramp 1 S-ramp Ratio at Decel. Start). Bit 09 = 1: Ramp 2 is active (parameter 3-50 Ramp 2 Type to parameter 3-57 Ramp 2 S-ramp Ratio at Decel. Start).

#### Bit 10, Data not valid/Data valid

Tells the frequency converter whether to use or to ignore the control word.

Bit 10 = 0: Ignores the control word.

Bit 10 = 1: Uses the control word to be used. This function is relevant, because the control word is always contained in the telegram, regardless of the type of telegram. It is possible to turn off the control word if you do not wish to use it with updating or reading parameters.

#### Bit 11, Relay 01

Bit 11 = 0: Relay not activated. Bit 11 = 1: Relay 01 activated, provided [36] control word bit 11 is selected in parameter 5-40 Function Relay.

#### Bit 12, Relay 04

Bit 12 = 0: Relay 04 is not activated. Bit 12 = 1: Relay 04 is activated, provided [37] control word bit 12 is selected in parameter 5-40 Function Relay.

#### Bit 13/14, Selection of set-up

Bits 13 and 14 are used to select from the 4 menu set-ups according to Table 4.7.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Set-up</strong></th><th><strong>Bit 14</strong></th><th><strong>Bit 13</strong></th></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 4.7 Menu Set-up**

The function is only possible when [9] Multi Set-up is selected in parameter 0-10 Active Set-up.

**NOTICE**

**In parameter 8-55 Set-up Select, a selection is made to define how bits 13/14 gate with the corresponding function on the digital inputs.**

#### Bit 15 Reverse

Bit 15 = 0: No reversing. Bit 15 = 1: Reversing.

<span id="page-17"></span>

- 4.5.2 Status Word under Instances 100/150, 101/151, and 102/152

![](_img/p0017-04.png){width=307px}

**Illustration 4.9 Status Words in Instances 150/151/152**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = 0</strong></th><th><strong>Bit = 1</strong></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>01</td><td>Drive not ready</td><td>Drive ready</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td></tr>
<tr><td>04</td><td>No error</td><td>Error (no trip)</td></tr>
<tr><td>05</td><td>Reserved</td><td>–</td></tr>
<tr><td>06</td><td>No error</td><td>Trip lock</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td></tr>
<tr><td>08</td><td>Speed reference</td><td>Speed = reference</td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of frequency limit</td><td>Frequency limit ok</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td></tr>
<tr><td>12</td><td>Drive ok</td><td>Stopped, auto start</td></tr>
<tr><td>13</td><td>Voltage ok</td><td>Voltage exceeded</td></tr>
<tr><td>14</td><td>Torque ok</td><td>Torque exceeded</td></tr>
<tr><td>15</td><td>Timer ok</td><td>Timer exceeded</td></tr>
</table>
</div>

#### Bit 07, No warning/warning

Bit 07 = 0: There are no warnings. Bit 07 = 1: A warning has occurred.

#### Bit 08, Speed reference/speed = reference

Bit 08 = 0: The motor is running, but the present speed is different from the preset speed reference. For example, it could be the case while the speed is being ramped up/ down during start/stop.

Bit 08 = 1: The present motor speed matches the preset speed reference.

#### Bit 09, Local operation/bus control

Bit 09 = 0: [STOP/RESET] is activated on the control unit, or [2] Local in parameter 3-13 Reference Site is selected. It is not possible to control the frequency converter via serial communication.

Bit 09 = 1: It is possible to control the frequency converter via the fieldbus/serial communication.

#### Bit 10, Out of frequency limit

Bit 10 = 0: The output frequency has reached the value in parameter 4-52 Warning Speed Low or parameter 4-53 Warning Speed High. Bit 10 = 1: The output frequency is within the defined limits.

#### Bit 11, No operation/in operation

Bit 11 = 0: The motor does not run. Bit 11 = 1: The frequency converter has a start signal, or the output frequency is greater than 0 Hz.

#### Bit 12, Drive OK/stopped, auto start

**Table 4.8 Status Bits**

#### Explanation of the status bits: Bit 00, Control not ready/ready

Bit 00 = 0: The frequency converter has tripped. Bit 00 = 1: The frequency converter controls are ready, but the power component is not necessarily receiving any power supply (if there is 24 V external supply to controls).

#### Bit 01, Drive ready

Bit 01 = 1: The frequency converter is ready for operation.

#### Bit 02, Coasting stop

Bit 02 = 0: The frequency converter has released the motor. Bit 02 = 1: The frequency converter can start the motor when a start command is given.

#### Bit 03, No error/trip

Bit 03 = 0: The frequency converter is not in fault mode. Bit 03 = 1: The frequency converter is tripped, and a reset signal is required to re-establish operation.

#### Bit 04, No error/error (no trip)

Bit 04 = 0: The frequency converter is not in fault mode. Bit 04 = 1: There is a frequency converter error but no trip.

Bit 12 = 0: There is no temporary overtemperature on the inverter.

Bit 12 = 1: The inverter has stopped because of overtemperature, but the unit has not tripped and resumes operation once the overtemperature stops.

#### Bit 13, Voltage OK/limit exceeded

Bit 13 = 0: There are no voltage warnings. Bit 13 = 1: The DC voltage in the frequency converters DC link is too low or too high.

#### Bit 14, Torque OK/limit exceeded

Bit 14 = 0: The motor current is lower than the torque limit selected in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.

Bit 14 = 1: The torque limits in parameter 4-16 Torque Limit Motor Mode and parameter 4-17 Torque Limit Generator Mode are exceeded.

#### Bit 15, Timer OK/limit exceeded

Bit 15 = 0: The timers for motor thermal protection and frequency converter thermal protection, respectively, have not exceeded 100%.

Bit 15 = 1: One of the timers has exceeded 100%.

#### Bit 05, Not used

Bit 05: Not used in the status word.

#### Bit 06, No error/trip lock

Bit 06 = 0: The frequency converter is not in fault mode. Bit 06 = 1: The frequency converter is tripped and locked.

<span id="page-18"></span>

### 4.5.3 Bus Reference Value under Instances 100/150 and 101/151

The frequency reference value is transmitted to the frequency converter in the form of a 16-bit word. The value is transmitted as a whole number (-32767 to +32767). Negative figures are formatted by 2’s complement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Master ⇒ slave</td><td>16 bit</td></tr>
<tr><td>CTW</td><td>Speed reference RPM</td></tr>
</table>
</div>

**Table 4.9 Speed Reference Value**

The bus reference has the following format: 100% = 4000 hex

Parameter 3-00 Reference Range = 0 [refMIN ⇒ refMAX] 0 ⇒ 16384 (4000 hex) ~ 0 ⇒ 100%

Parameter 3-00 Reference Range = 1 [- refMAX ⇒ + refMAX] -16384 (C000 hex) ⇒ +16384 (4000 hex) ~ -100% ⇒ +100%

### 4.5.4 Actual Output Frequency under Instances 100/150 and 101/151

The value of the actual output frequency of the frequency converter is transmitted in the form of a 16-bit word. The value is transmitted as a whole number (-32767 to +32767). Negative figures are formed by 2’s complement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Slave ⇒ master</td><td>16 bit</td></tr>
<tr><td>STW</td><td>Actual reference RPM</td></tr>
</table>
</div>

**Table 4.10 Actual Output Frequency**

The actual output frequency has the following format:

-32767 to +32767. -16384 (C000 hex) corresponds to -100%, and 16384 (4000 hex) corresponds to 100%.

<span id="page-19"></span>
