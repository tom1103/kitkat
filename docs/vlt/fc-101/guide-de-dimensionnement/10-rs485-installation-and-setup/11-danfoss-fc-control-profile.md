# 10.11 Danfoss FC Control Profile

## 10.11.1 Control Word According to FC Profile (8-10 Protocol = FC Profile)

Master-follower CTW Speed ref. Bit no.: 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0

**Figure 115: Control Word According to FC Profile**

**Table 76: Control Word According to FC Profile**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value=0</strong></th><th><strong>Bit value=1</strong></th></tr>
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
<tr><td>11</td><td>Relay 01 open</td><td>Relay 01 active</td></tr>
<tr><td>12</td><td>Relay 02 open</td><td>Relay 02 active</td></tr>
<tr><td>13</td><td>Parameter setup</td><td>Selection lsb</td></tr>
<tr><td>15</td><td>No function</td><td>Reverse</td></tr>
</table>
</div>

#### Explanation of the control bits

##### Bits 00/01

Bits 00 and 01 are used to select among the 4 reference values, which are preprogrammed in parameter 3-10 Preset Reference according to the following table.

**Table 77: Control Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Programmed reference value</strong></th><th><strong>Parameter</strong></th><th><strong>Bit 01</strong></th><th><strong>Bit 00</strong></th></tr>
<tr><td>1</td><td>Parameter 3-10 Preset Reference[0]</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>Parameter 3-10 Preset Reference[1]</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>Parameter 3-10 Preset Reference[2]</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>Parameter 3-10 Preset Reference[3]</td><td>1</td><td>1</td></tr>
</table>
</div>

**NOTICE**

In parameter 8-56 Preset Reference Select, define how bit 00/01 gates with the corresponding function on the digital inputs.

<span id="page-129"></span>

##### Bit 02, DC brake

Bit 02 = 0: Leads to DC brake and stop. Set braking current and duration in parameter 2-01 DC Brake Current and parameter 2-02 DC Braking Time.

Bit 02 = 1: Leads to ramping.

##### Bit 03, Coasting

Bit 03 = 0: The drive immediately releases the motor (the output transistors are shut off), and it coasts to a standstill.

Bit 03 = 1: If the other starting conditions are met, the drive starts the motor.

In parameter 8-50 Coasting Select, define how bit 03 gates with the corresponding function on a digital input.

##### Bit 04, Quick stop

Bit 04 = 0: Makes the motor speed ramp down to stop (set in parameter 3-81 Quick Stop Ramp Time).

##### Bit 05, Hold output frequency

Bit 05 = 0: The present output frequency (in Hz) freezes. Change the frozen output frequency only with the digital inputs programmed to [21] Speed up and [22] Speed down (parameter 5-10 Terminal 18 Digital Input to parameter 5-13 Terminal 29 Digital Input).

**NOTICE**

If freeze output is active, the drive can only be stopped in 1 of the following ways:

- Bit 03 coast stop.

- Bit 02 DC brake

- Digital input programmed to [5] DC brake inverse, [2] Coast inverse, or [3] Coast and reset inv (parameter 5-10 Terminal 18 Digital Input to parameter 5-13 Terminal 29 Digital Input).

##### Bit 06, Ramp stop/start

Bit 06 = 0: Causes a stop and makes the motor speed ramp down to stop via the selected ramp-down parameter.

Bit 06 = 1: If the other starting conditions are met, bit 06 allows the drive to start the motor.

In parameter 8-53 Start Select, define how bit 06 ramp stop/start gates with the corresponding function on a digital input.

##### Bit 07, Reset

Bit 07 = 0: No reset.

Bit 07 = 1: Resets a trip. Reset is activated on the leading signal edge, that is, when changing from logic 0 to logic 1.

##### Bit 08, Jog

Bit 08 = 1: Parameter 3-11 Jog Speed [Hz] determines the output frequency.

##### Bit 09, Selection of ramp 1/2

Bit 09 = 0: Ramp 1 is active (parameter 3-41 Ramp 1 Ramp Up Time to parameter 3-42 Ramp 1 Ramp Down Time).

Bit 09 = 1: Ramp 2 is active (parameter 3-51 Ramp 2 Ramp Up Time to parameter 3-52 Ramp 2 Ramp Down Time).

##### Bit 10, Data not valid/Data valid

Tell the drive whether to use or ignore the control word.

Bit 10 = 0: The control word is ignored.

<span id="page-130"></span>

Bit 10 = 1: The control word is used. This function is relevant because the telegram always contains the control word, regardless of the telegram type. If the control word is not needed when updating or reading parameter, turn it off.

##### Bit 11, Relay 01

Bit 11 = 0: Relay not activated.

Bit 11 = 1: Relay 01 activated if [36] Control word bit 11 is selected in parameter 5-40 Function Relay.

##### Bit 12, Relay 02

Bit 12 = 0: Relay 02 is not activated.

Bit 12 = 1: Relay 02 is activated if [37] Control word bit 12 is selected in parameter 5-40 Function Relay.

##### Bit 13, Setup selection

Use bit 13 to select from the 2 menu setups according to the following table.

**Table 78: Menu Setups**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Setup</strong></th><th><strong>Bit 13</strong></th></tr>
<tr><td>1</td><td>0</td></tr>
<tr><td>2</td><td>1</td></tr>
</table>
</div>

The function is only possible when [9] Multi set-ups is selected in parameter 0-10 Active Set-up.

To define how bit 13 gates with the corresponding function on the digital inputs, use parameter 8-55 Set-up Select.

##### Bit 15 Reverse

Bit 15 = 0: No reversing.

Bit 15 = 1: Reversing. In the default setting, reversing is set to digital in parameter 8-54 Reversing Select. Bit 15 causes reversing only when serial communication [2] Logic OR or [3] Logic AND is selected.

## 10.11.2 Status Word According to FC Profile (STW)

Set parameter 8-30 Protocol to [0] FC.

Follower-master STW Output freq. Bit no.: 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0

**Figure 116: Status Word**

**Table 79: Status Word According to FC Profile**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value=0</strong></th><th><strong>Bit value=1</strong></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>01</td><td>Drive not ready</td><td>Drive ready</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td></tr>
<tr><td>04</td><td>No error</td><td>Error (no trip)</td></tr>
<tr><td>05</td><td>Reserved</td><td>–</td></tr>
<tr><td>06</td><td>No error</td><td>Trip lock</td></tr>
</table>
</div>

<span id="page-131"></span>

**Table 79: Status Word According to FC Profile - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value=0</strong></th><th><strong>Bit value=1</strong></th></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td></tr>
<tr><td>08</td><td>Speed≠reference</td><td>Speed=reference</td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of frequency limit</td><td>Frequency limit OK</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td></tr>
<tr><td>12</td><td>Drive OK</td><td>Stopped, auto start</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td></tr>
<tr><td>15</td><td>Timer OK</td><td>Timer exceeded</td></tr>
</table>
</div>

#### Explanation of the status bits

##### Bit 00, Control not ready/ready

Bit 00=0: The drive trips.

Bit 00=1: The drive controls are ready but the power component does not necessarily receive any supply (if there is 24 V external supply to controls).

##### Bit 01, Drive ready

Bit 01=0: The drive is not ready.

Bit 01=1: The drive is ready for operation, but the coasting command is active via the digital inputs or via serial communication.

##### Bit 02, Coast stop

Bit 02=0: The drive releases the motor.

Bit 02=1: The drive starts the motor with a start command.

##### Bit 03, No error/trip

Bit 03=0: The drive is not in fault mode.

Bit 03=1: The drive trips. To re-establish operation, press _[Reset]_ .

##### Bit 04, No error/error (no trip)

Bit 04=0: The drive is not in fault mode.

Bit 04=1: The drive shows an error but does not trip.

##### Bit 05, Not used

Bit 05 is not used in the status word.

##### Bit 06, No error/triplock

Bit 06=0: The drive is not in fault mode.

Bit 06=1: The drive is tripped and locked.

##### Bit 07, No warning/warning

Bit 07=0: There are no warnings.

<span id="page-132"></span>

Bit 07=1: A warning has occurred.

##### Bit 08, Speed reference/speed=reference

Bit 08=0: The motor runs, but the present speed is different from the preset speed reference. It might happen when the speed ramps up/ down during start/stop.

Bit 08=1: The motor speed matches the preset speed reference.

##### Bit 09, Local operation/bus control

Bit 09=0: _[Off/Reset]_ is activated on the control unit or _[2] Local_ in parameter 3-13 Reference Site is selected. It is not possible to control the drive via serial communication.

Bit 09=1: It is possible to control the drive via the fieldbus/serial communication.

##### Bit 10, Out of frequency limit

Bit 10=0: The output frequency has reached the value in parameter 4-12 Motor Speed Low Limit [Hz] or parameter 4-14 Motor Speed High Limit [Hz].

Bit 10=1: The output frequency is within the defined limits.

##### Bit 11, No operation/in operation

Bit 11=0: The motor is not running.

Bit 11=1: The drive has a start signal without coast.

##### Bit 12, Drive OK/stopped, auto start

Bit 12=0: There is no temporary overtemperature on the drive.

Bit 12=1: The drive stops because of overtemperature, but the unit does not trip and resumes operation once the overtemperature normalizes.

##### Bit 13, Voltage OK/limit exceeded

Bit 13=0: There are no voltage warnings.

Bit 13=1: The DC voltage in the drive’s DC link is too low or too high.

##### Bit 14, Torque OK/limit exceeded

Bit 14=0: The motor current is lower than the current limit selected in parameter 4-18 Current Limit.

Bit 14=1: The current limit in parameter 4-18 Current Limit is exceeded.

##### Bit 15, Timer OK/limit exceeded

Bit 15=0: The timers for motor thermal protection and thermal protection are not exceeded 100%.

Bit 15=1: 1 of the timers exceeds 100%.

## 10.11.3 Bus Speed Reference Value

Speed reference value is transmitted to the drive in a relative value in %. The value is transmitted in the form of a 16-bit word. The integer value 16384 (4000 hex) corresponds to 100%. Negative figures are formatted using 2’s complement. The actual output frequency (MAV) is scaled in the same way as the bus reference.

<span id="page-133"></span>

![](../_img/p0133-00.png){width=682px}

![](../_img/p0133-01.png){width=684px}

*Figure 117: Actual Output Frequency (MAV)*

*Figure 118: Reference and MAV*

<span id="page-134"></span>
