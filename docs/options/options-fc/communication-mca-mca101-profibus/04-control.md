# 4 Control

## 4.1 PPO Types

The PROFIBUS profile for frequency converters specifies a number of communication objects (parameter process data objects, PPO). The PROFIBUS profile for frequency converters is suitable for data exchange between a process controller (for example PLC) and a frequency converter. All PPOs are defined for cyclic data transfer (DP-V0) for transferring process data (PCD) and parameters (PCA) from the master to the slave, and conversely.

### Pure process data objects

PPO types 3, 4, 6, 7, and 8 are pure process data objects for applications requiring no cyclic parameter access. The PLC sends out process control data, and the frequency converter then responds with a PPO of the same length, containing process status data.

Illustration 4.1 shows the available PPO types:

- PCD 1: The first 2 bytes of the process data area (PCD 1) comprise a fixed part present in all PPO types.

- PCD 2: The next 2 bytes are fixed for PCD write entries (see parameter 9-15 PCD Write Configuration [1]), but configurable for PCD read entries (see parameter 9-16 PCD Read Configuration [1]).

- PCD 3–10: In the remaining bytes, the process data can be parameterized with process signals, see parameter 9-23 Parameters for Signals.

The setting in parameter 9-16 PCD Read Configuration determines the signals for transmission (response) from the frequency converter to the master.

### Parameter channel and process data

PPO types 1, 2, and 5 consist of a parameter channel and process data. Use the parameter channel for reading and/or updating of parameters (successively). Alternatively, for better utilization of I/O and PLC capacity, access parameters via DP-V1. To access via DP-V1, select a pure process data object (PPO type 3, 4, 6, 7, or 8).

Select the PPO type in the master configuration. The selection is automatically recorded in the frequency converter. No manual setting of PPO types in the frequency converter is required. Read the current PPO type in parameter 9-22 Telegram Selection. The setting [1] Standard telegram 1 is equivalent to PPO type 3.

In addition, all PPO types can be set up as word-consistent or module-consistent. The process data area can be wordor module-consistent, whereas the parameter channel must always be module-consistent.

- Word-consistent data is transmitted as individual, independent words between the PLC and the frequency converter.

- Module-consistent data is transmitted as sets of interrelated words transferred simultaneously between the PLC and the frequency converter.

## 4 4

The setting in parameter 9-15 PCD Write Configuration determines the signals for transmission (request) from the master to the frequency converter.

<span id="page-16"></span>

**4 4**

![](_img/p0016-03.png){width=7px}

![](_img/p0016-04.png){width=625px}

**Illustration 4.1 Available PPO Types**

<span id="page-17"></span>

## 4.2 Process Data

Use the process data part of the PPO to control and monitor the frequency converter via the PROFIBUS.

### 4.2.3 Reference Handling

The reference handling is an advanced mechanism that sums up references from different sources, as shown in Illustration 4.2.

### 4.2.1 Process Control Data

Process control data (PCD) is the process data sent from the PLC to the frequency converter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Master/slave</strong></th><th></th><th></th><th></th></tr>
<tr><td>1</td><td>2</td><td>3</td><td>.......</td><td>10</td></tr>
<tr><td>CTW</td><td>MRV</td><td>PCD</td><td>.......</td><td>PCD</td></tr>
<tr><td></td><td></td><td colspan="3">PCD write</td></tr>
</table>
</div>

**Table 4.1 Process Control Data**

PCD 1 contains a 16-bit control word, and each bit controls a specific function of the frequency converter, see chapter 4.3 Control Profile.

For more information on reference handling, refer to the design guide of the relevant frequency converter.

![](_img/p0017-13.png){width=307px}

**Illustration 4.2 Reference**

PCD 2 contains a 16-bit speed setpoint in percentage format. See chapter 4.2.3 Reference Handling.

The settings in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration define the content of PCD 3 to PCD 10.

### 4.2.2 Process Status Data

Process status data is the process data sent from the frequency converter and contains information about the current state.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Slave/master</strong></th><th></th><th></th><th></th></tr>
<tr><td>1</td><td>2</td><td>3</td><td>......</td><td>10</td></tr>
<tr><td>STW</td><td>MAV</td><td>PCD</td><td>......</td><td>PCD</td></tr>
<tr><td></td><td></td><td colspan="3">PCD read</td></tr>
</table>
</div>

**Table 4.2 Process Status Data**

PCD 1 contains a 16-bit status word, and each bit contains information regarding a possible state of the frequency converter.

The reference, or speed setpoint, is sent via PROFIBUS and is always transmitted to the frequency converter in percentage format as integers shown in hexadecimal (0– 4000 hex).

The reference (MRV) and feedback (MAV) are always scaled equally. The setting of parameter 3-00 Reference Range determines the scaling of the reference and feedback (MAV), see Illustration 4.3.

![](_img/p0017-24.png){width=262px}

**Illustration 4.3 Reference (MRV) and Feedback (MAV), Scaled**

PCD 2 contains per default the value of the current speed of the frequency converter in percentage format (see chapter 4.2.3 Reference Handling). PCD 2 can be configured to contain other process signals.

The settings in parameter 9-16 PCD Read Configuration define the content of PCD 3 to PCD 10.

**NOTICE**

**When parameter 3-00 Reference Range is set to [0] Min - Max, a negative reference is handled as 0%.**

The actual output of the frequency converter is limited by the speed limit parameters Motor Low/High Speed Limit [RPM/Hz] in parameter 4-11 Motor Speed Low Limit [RPM] to parameter 4-14 Motor Speed High Limit [Hz].

<span id="page-18"></span>

The final speed limit is set in parameter 4-19 Max Output Frequency.

- MRV is the process setpoint.

- MAV expresses the actual process feedback (range ±200%).

Table 4.3 lists the reference (MRV) and the feedback (MAV) formats.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>MRV/MAV</strong></th><th><strong>Integer in hex</strong></th><th><strong>Integer in decimal</strong></th></tr>
<tr><td>100%</td><td>4000</td><td>16384</td></tr>
<tr><td>75%</td><td>3000</td><td>12288</td></tr>
<tr><td>50%</td><td>2000</td><td>8192</td></tr>
<tr><td>25%</td><td>1000</td><td>4096</td></tr>
<tr><td>0%</td><td>0</td><td>0</td></tr>
<tr><td>-25%</td><td>F000</td><td>-4096</td></tr>
<tr><td>-50%</td><td>E000</td><td>-8192</td></tr>
<tr><td>-75%</td><td>D000</td><td>-12288</td></tr>
<tr><td>-100%</td><td>C000</td><td>-16384</td></tr>
</table>
</div>

**Table 4.3 Reference/Feedback (MRV/MAV) Format**

**NOTICE**

**Negative numbers are formed as complement of 2.**

**NOTICE**

**The data type for MRV and MAV is an N2 16-bit standardized value, expressing a range from -200% to +200% (8001 to 7FFF).**

### Example

The following settings determine the speed, as shown in Table 4.4:

- Parameter 1-00 Configuration Mode set to [0] Speed open loop.

- Parameter 3-00 Reference Range set to [0] Min-Max.

- Parameter 3-02 Minimum Reference set to 100 RPM.

- Parameter 3-03 Maximum Reference set to 3000 RPM.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>MRV/MAV</strong></th><th><strong>Actual speed [RPM]</strong></th></tr>
<tr><td>0%</td><td>0 hex</td><td>100</td></tr>
<tr><td>25%</td><td>1000 hex</td><td>825</td></tr>
<tr><td>50%</td><td>2000 hex</td><td>1550</td></tr>
<tr><td>75%</td><td>3000 hex</td><td>2275</td></tr>
<tr><td>100%</td><td>4000 hex</td><td>3000</td></tr>
</table>
</div>

**Table 4.4 Actual Speed for MRV/MAV**

### 4.2.5 Influence of the Digital Input Terminals on FC Control Mode

In parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select, set the influence of the digital input terminals on the control of the frequency converter.

**NOTICE**

**The setting of parameter 8-01 Control Site overrules the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select. The setting of terminal 37 coast stop (safe) overrules any other**

**parameter.**

Program each of the digital input signals to logic AND, logic OR, or to have no relation to the corresponding bit in the control word. In this way, the following signal sources initiate a specific control command, for example stop/ coast:

- Fieldbus only.

- Fieldbus AND digital input.

- Either fieldbus OR digital input terminal.

**NOTICE**

**To control the frequency converter via PROFIBUS, set parameter 8-50 Coasting Select to either [1] Bus or [2] Logic AND. Then set parameter 8-01 Control Site to [0] Digital and ctrl.word or [2] Controlword only.**

For more detailed information and examples of logical relationship options, see chapter 8 Troubleshooting.

## 4.3 Control Profile

- Control the frequency converter according to:

   - The PROFIdrive profile, see chapter 4.4 PROFIdrive Control Profile, or

   - The Danfoss FC control, see chapter 4.5 Danfoss FC Control Profile.

Select the control profile in parameter 8-10 Control Word Profile. The choice of profile affects the control word and status word only.

### 4.2.4 Process Control Operation

In process control operation, parameter 1-00 Configuration Mode is set to [3] Process.

Chapter 4.4 PROFIdrive Control Profile and chapter 4.5 Danfoss FC Control Profile provide a detailed description of control and status data.

The reference range in parameter 3-00 Reference Range is always [0] Min - Max.

<span id="page-19"></span>

## 4.4 PROFIdrive Control Profile

This section describes the functionality of the control word and status word in the PROFIdrive profile.

### 4.4.1 Control Word According to PROFIdrive Profile (CTW)

The control word is used to send commands from a master (for example a PC) to a slave.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>OFF 1</td><td>ON 1</td></tr>
<tr><td>01</td><td>OFF 2</td><td>ON 2</td></tr>
<tr><td>02</td><td>OFF 3</td><td>ON 3</td></tr>
<tr><td>03</td><td>Coasting</td><td>No coasting</td></tr>
<tr><td>04</td><td>Quick stop</td><td>Ramp</td></tr>
<tr><td>05</td><td>Hold frequency output</td><td>Use ramp</td></tr>
<tr><td>06</td><td>Ramp stop</td><td>Start</td></tr>
<tr><td>07</td><td>No function</td><td>Reset</td></tr>
<tr><td>08</td><td>Jog 1 OFF</td><td>Jog 1 ON</td></tr>
<tr><td>09</td><td>Jog 2 OFF</td><td>Jog 2 ON</td></tr>
<tr><td>10</td><td>Data invalid</td><td>Data valid</td></tr>
<tr><td>11</td><td>No function</td><td>Slow down</td></tr>
<tr><td>12</td><td>No function</td><td>Catch up</td></tr>
<tr><td>13</td><td>Parameter set-up</td><td>Selection lsb</td></tr>
<tr><td>14</td><td>Parameter set-up</td><td>Selection msb</td></tr>
<tr><td>15</td><td>No function</td><td>Reverse</td></tr>
</table>
</div>

### Refer to Illustration 4.4.

### Bit 03, coasting/no coasting

Bit 03=0 leads to a coast stop. When bit 03=1, if the other start conditions are fulfilled, the frequency converter can start.

**NOTICE**

**The selection in parameter 8-50 Coasting Select determines how bit 03 is linked with the corresponding function of the digital inputs.**

### Bit 04, quick stop/ramp

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time. When bit 04=0, a quick stop occurs. When bit 04=1, if the other start conditions are fulfilled, the frequency converter can start.

**NOTICE**

**The selection in parameter 8-51 Quick Stop Select determines how bit 04 is linked with the corresponding function of the digital inputs.**

### Bit 05, hold frequency output/use ramp

When bit 05=0, the present output frequency is maintained, even if the reference value is modified. When bit 05=1, the frequency converter can perform its regulating function again according to the respective reference value.

### Bit 06, ramp stop/start

**Table 4.5 Control Word Bits**

### Explanation of the control bits Bit 00, OFF 1/ON 1

Normal ramp stops using the ramp times of the actual selected ramp.

Bit 00=0 stops and activates the output relay 1 or 2 if the output frequency is 0 Hz, and if [31] Relay 123 is selected in parameter 5-40 Function Relay.

When bit 0=1, the frequency converter is in state 1, Switching on inhibited. Refer to Illustration 4.4.

Normal ramp stop using the ramp times of the actual ramp selected. In addition, if [31] Relay 123 is selected in parameter 5-40 Function Relay, and if the output frequency is 0 Hz, this bit activates output relay 01 or 04. Bit 06=0 stops the frequency converter. When bit 06=1, if the other start conditions are fulfilled, the frequency converter can start.

**NOTICE**

**The selection in parameter 8-53 Start Select determines how bit 06 is linked with the corresponding function of the digital inputs.**

### Bit 01, OFF 2/ON 2

Coast stop.

Bit 01=0 coast stops and activates the output relay 1 or 2 if the output frequency is 0 Hz, and if [31] Relay 123 is selected in parameter 5-40 Function Relay. When bit 01=1, the frequency converter is in state 1, Switching on inhibited. Refer to Illustration 4.4.

### Bit 02, OFF 3/ON 3

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time.

Bit 02=0 quick stops and activates the output relay 1 or 2 if the output frequency is 0 Hz, and if [31] Relay 123 is selected in parameter 5-40 Function Relay. When bit 02=1, the frequency converter is in state 1, Switching on inhibited.

### Bit 07, no function/reset

Reset after switching off. Acknowledges event in fault buffer.

When bit 07=0, no reset occurs.

When there is a slope change of bit 07 to 1, a reset occurs after switching off.

### Bit 08, jog 1 OFF/ON

Activation of the pre-programmed speed in parameter 8-90 Bus Jog 1 Speed. JOG 1 is only possible if bit 04=0 and bits 00–03=1.

### Bit 09, jog 2 OFF/ON

Activation of the pre-programmed speed in parameter 8-91 Bus Jog 2 Speed. JOG 2 is only possible if bit 04=0 and bits 00–03=1.

<span id="page-20"></span>

### Bit 10, data invalid/valid

Tells the frequency converter whether to use or ignore the control word.

Bit 10=0 ignores the control word, making it possible to turn off the control word when updating/reading parameters.

Bit 10=1 uses the control word. This function is relevant, because the control word is always contained in the telegram, regardless of which type of telegram is used.

### Bit 11, no function/slow down

Used to reduce the speed reference value by the amount given in parameter 3-12 Catch up/slow Down Value. When bit 11=0, no modification of the reference value occurs.

When bit 11=1, the reference value is reduced.

### Bit 12, no function/catch up

Used to increase the speed reference value by the amount given in parameter 3-12 Catch up/slow Down Value. When bit 12=0, no modification of the reference value occurs.

When bit 12=1, the reference value is increased. If both slowing down and accelerating are activated (bits 11 and 12=1), slowing down has priority, and the speed reference value is reduced.

### Bits 13/14, set-up selection

Bits 13 and 14 are used to select between the 4 parameter set-ups according to Table 4.6.

The function is only possible if [9] Multi Set-up has been selected in parameter 0-10 Active Set-up. The selection in parameter 8-55 Set-up Select determines how bits 13 and 14 are linked with the corresponding function of the digital inputs. Changing set-up while running is only possible if the set-ups have been linked in parameter 0-12 This Set-up Linked to.

### 4.4.2 Status Word According to PROFIdrive Profile (STW)

The status word is used to notify a master (for example a PC) about the status of a slave.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>01</td><td>Drive not ready</td><td>Drive ready</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td></tr>
<tr><td>04</td><td>OFF 2</td><td>ON 2</td></tr>
<tr><td>05</td><td>OFF 3</td><td>ON 3</td></tr>
<tr><td>06</td><td>Start possible</td><td>Start not possible</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td></tr>
<tr><td>08</td><td>Speed ≠ reference</td><td>Speed = reference</td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of frequency limit</td><td>Frequency limit ok</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td></tr>
<tr><td>12</td><td>Drive OK</td><td>Stopped, auto start</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td></tr>
<tr><td>15</td><td>Timer OK</td><td>Timer exceeded</td></tr>
</table>
</div>

**Table 4.7 Status Word Bits**

### Explanation of the status bits

### Bit 00, control not ready/ready

When bit 00=0, bit 00, 01, or 02 of the control word is 0 (OFF 1, OFF 2, or OFF 3) - or the frequency converter is switched off (tripped).

When bit 00=1, the frequency converter control is ready, but power is not necessarily supplied to the unit (in the event of 24 V external supply of the control system).

### Bit 01, VLT not ready/ready

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Set-up</strong></th><th><strong>Bit 13</strong></th><th><strong>Bit 14</strong></th></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>1</td><td>0</td></tr>
<tr><td>3</td><td>0</td><td>1</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 4.6 Parameter Set-ups**

### Bit 15, no function/reverse

Bit 15=0 causes no reversing. Bit 15=1 causes reversing.

**NOTICE**

**In the factory setting, reversing is set to [0] Digital in parameter 8-54 Reversing Select.**

Same significance as bit 00, however, power is supplied to the unit. The frequency converter is ready when it receives the necessary start signals.

### Bit 02, coasting/enable

When bit 02=0, bit 00, 01, or 02 of the control word is 0 (OFF 1, OFF 2, or OFF 3 or coasting) - or the frequency converter is switched off (trip).

When bit 02=1, bit 00, 01, or 02 of the control word is 1, and the frequency converter has not tripped.

### Bit 03, no error/trip

When bit 03=0, no error condition exists in the frequency converter.

When bit 03=1, the frequency converter has tripped and requires a reset signal before it can start.

### Bit 04, ON 2/OFF 2

**NOTICE**

**Bit 15 causes reversing only when Ser. communication, Logic or, or Logic and is selected.**

When bit 01 of the control word is 0, bit 04=0. When bit 01 of the control word is 1, bit 04=1.

### Bit 05, ON 3/OFF 3

When bit 02 of the control word is 0, bit 05=0. When bit 02 of the control word is 1, bit 05=1.

<span id="page-21"></span>

### Bit 06, start possible/start not possible

If [1] PROFIdrive has been selected in parameter 8-10 Control Word Profile, bit 06 is 1 after a switch-off acknowledgement, after activation of OFF2 or OFF3, and after switching on the mains voltage. To reset Start not possible, set bit 00 of the control word to 0, and bits 01, 02, and 10 to 1.

### Bit 15, timer OK/timer exceeded

When bit 15=0, the timers for the motor thermal protection and thermal frequency converter protection have not exceeded 100%. When bit 15=1, a timer has exceeded 100%.

### Bit 07, no warning/warning

Bit 07=0 means that there are no warnings. Bit 07=1 means that a warning has occurred.

### Bit 08, speed≠reference/speed=reference

When bit 08=0, the current speed of the motor deviates from the set speed reference value. The deviation may occur, for example, when the speed is being changed during start/stop through ramp up/down. When bit 08=1, the current speed of the motor corresponds to the set speed reference value.

### Bit 09, local operation/bus control

Bit 09=0 indicates that the frequency converter has been stopped with [Stop] on the LCP, or that [0] Linked to hand or [2] Local has been selected in parameter 3-13 Reference Site.

When bit 09=1, the frequency converter can be controlled through the serial interface.

### Bit 10, out of frequency limit/frequency limit OK

When bit 10=0, the output frequency is outside the limits set in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High. When bit 10=1, the output frequency is within the indicated limits.

### Bit 11, no operation/operation

When bit 11=0, the motor does not turn. When bit 11=1, the frequency converter has a start signal, or the output frequency is higher than 0 Hz.

### Bit 12, drive OK/stopped, auto start

When bit 12=0, there is no temporary overload of the inverter.

When bit 12=1, the frequency converter has stopped due to overload. However, the frequency converter has not switched off (tripped) and starts again after the overload has ended.

### Bit 13, voltage OK/voltage exceeded

When bit 13=0, the voltage limits of the frequency converter are not exceeded. When bit 13=1, the direct voltage in the DC link of the frequency converter is too low or too high.

### Bit 14, torque OK/torque exceeded

When bit 14=0, the motor torque is below the limit selected in parameter 4-16 Torque Limit Motor Mode and parameter 4-17 Torque Limit Generator Mode. When bit 14=1, the limit selected in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode is exceeded.

<span id="page-22"></span>

### 4.4.3 PROFIdrive State Transition Diagram

In the PROFIdrive control profile, the control bits:

- 0–3 perform the basic start-up/power-down functions.

- 4–15 perform application-oriented control.

Illustration 4.4 shows the basic state transition diagram, where control bits 0–3 control the transitions, and the corresponding status bit indicates the actual state. The black bullets indicate the priority of the control signals, where fewer bullets indicate lower priority, and more bullets indicate higher priority.

![](_img/p0022-09.png){width=563px}

**Illustration 4.4 PROFIdrive State Transition Diagram**

<span id="page-23"></span>

## 4.5 Danfoss FC Control Profile

### 4.5.1 Control Word According to FC Profile (CTW)

To select Danfoss FC protocol in the control word, set parameter 8-10 Control Word Profile to [0] Frequency converter profile. Use the control word to send commands from a master (PLC or PC) to a slave (frequency converter).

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
<tr><td>11</td><td>No function</td><td>Relay 01 active</td></tr>
<tr><td>12</td><td>No function</td><td>Relay 04 active</td></tr>
<tr><td>13</td><td>Parameter set-up</td><td>Selection lsb</td></tr>
<tr><td>14</td><td>Parameter set-up</td><td>Selection msb</td></tr>
<tr><td>15</td><td>No function</td><td>Reverse</td></tr>
</table>
</div>

**Table 4.8 Bit Values for FC Control Word**

### Explanation of the control bits Bits 00/01 reference value

Use bits 00 and 01 to select between the 4 reference values, which are pre-programmed in parameter 3-10 Preset Reference according to Table 4.9.

**NOTICE**

**In parameter 8-56 Preset Reference Select, a selection is made to define how bit 00/01 gates with the corresponding function on the digital inputs.**

![](_img/p0023-12.png){width=313px}

**Table 4.9 Programmed Reference Values for Bits**

### Bit 02, DC brake

Bit 02=0 leads to DC braking and stop. Braking current and duration are set in parameter 2-01 DC Brake Current and parameter 2-02 DC Braking Time. Bit 02=1 leads to ramping.

### Bit 03, coasting

Bit 03=0 causes the frequency converter immediately to coast the motor to a standstill. Bit 03=1 enables the frequency converter to start the motor if the other starting conditions have been fulfilled.

**NOTICE**

**In parameter 8-50 Coasting Select, a selection is made to define how bit 03 gates with the corresponding function on a digital input.**

### Bit 04, quick stop

Bit 04=0 quick stops the frequency converter and ramps the motor speed down to stop via parameter 3-81 Quick Stop Ramp Time.

Bit 04=1 makes the frequency converter ramp the motor speed down to stop via parameter 3-42 Ramp 1 Ramp Down Time or parameter 3-52 Ramp 2 Ramp Down Time.

### Bit 05, hold output frequency

Bit 05=0 freezes the present output frequency (in Hz). The frozen output frequency can only be changed with the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to [21] Speed up and [22] Speed down. Bit 05=1 uses ramp.

<span id="page-24"></span>

**NOTICE**

**If freeze output is active, stop the frequency converter with**

- **Bit 03 coast stop.**

### Bit 13/14, selection of set-up

Use bits 13 and 14 to select from the 4 menu set-ups according to Table 4.10:

The function is only possible when [9] Multi Set-ups is selected in parameter 0-10 Active Set-up.

- **Bit 02 DC brake.**

- **Digital input (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to DC braking, coasting stop, or reset and coasting stop.**

### Bit 06, ramp stop/start

Bit 06=0 stops the frequency converter and the motor speed ramps down to stop via the selected ramp-down parameter.

Bit 06=1 allows the frequency converter to start the motor if the other starting conditions have been fulfilled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Set-up</strong></th><th><strong>Bit 14</strong></th><th><strong>Bit 13</strong></th></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 4.10 Set-up selection**

**NOTICE**

**In parameter 8-55 Set-up Select, define how bit 13/14 gates with the corresponding function on the digital inputs.**

**NOTICE**

**In parameter 8-53 Start Select, define how bit 06 ramp stop/start gates with the corresponding function on a digital input.**

### Bit 07, reset

Bit 07=0 does not cause a reset. Bit 07=1 resets a trip. Reset is activated on the signal’s leading edge, that is, when changing from logic 0 to logic 1.

### Bit 08, jog

### Bit 15 reverse

Bit 15=0 means no reversing. Bit 15=1 means reversing.

### 4.5.2 Status Word According to FC Profile (STW)

The status word is used to inform the master (for example a PC) of the operating mode of the slave (frequency converter).

Bit 08=0, no function.

Bit 08=1, parameter 3-19 Jog Speed [RPM] determines the output frequency.

Refer to chapter 7 Application Examples for an example of a status word telegram using PPO type 3.

### Bit 09, selection of ramp 1/2

Bit 09=0, ramp 1 is active (parameter 3-40 Ramp 1 Type to parameter 3-47 Ramp 1 S-ramp Ratio at Decel. Start). Bit 09=1, ramp 2 is active (parameter 3-50 Ramp 2 Type to parameter 3-57 Ramp 2 S-ramp Ratio at Decel. Start).

### Bit 10, data not valid/data valid

Tells the frequency converter to use or ignore the control word.

Bit 10=0 ignores the control word. Bit 10=1 uses the control word. This function is relevant, because the control word is always contained in the telegram, regardless of which type of telegram is used. Thus, it is possible to turn off the control word, if it is not needed when updating or reading parameters.

### Bit 11, relay 01

Bit 11=0, relay 01 is not activated. Bit 11=1, relay 01 is activated, provided control word bit 11 is selected in parameter 5-40 Function Relay.

### Bit 12, relay 04

Bit 12=0, relay 04 is not activated. Bit 12=1, relay 04 is activated, provided [37] Control word bit 12 is selected in parameter 5-40 Function Relay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>01</td><td>Frequency converter not ready</td><td>Frequency converter ready</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td></tr>
<tr><td>04</td><td>No error</td><td>Error (no trip)</td></tr>
<tr><td>05</td><td>Reserved</td><td>–</td></tr>
<tr><td>06</td><td>No error</td><td>Trip lock</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td></tr>
<tr><td>08</td><td>Speed reference</td><td>Speed=reference</td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of frequency limit</td><td>Frequency limit ok</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td></tr>
<tr><td>12</td><td>Frequency converter OK</td><td>Stopped, auto start</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td></tr>
<tr><td>15</td><td>Timer OK</td><td>Timer exceeded</td></tr>
</table>
</div>

**Table 4.11 Definition of Status Bits**

<span id="page-25"></span>

### Explanation of the status bits Bit 00, control not ready/ready

Bit 00=0, the frequency converter has tripped. Bit 00=1, the frequency converter controls are ready, but the power component is not necessarily receiving any power (in case of 24 V external supply to controls).

### Bit 01, frequency converter ready

Bit 01=0, the frequency converter is not ready for operation.

Bit 01=1, the frequency converter is ready for operation, but there is an active coasting command via the digital inputs or via serial communication.

### Bit 02, coasting stop

Bit 02=0, the frequency converter has released the motor. Bit 02=1, the frequency converter can start the motor when a start command is given.

### Bit 03, no error/trip

Bit 03=0, the frequency converter is not in fault mode. Bit 03=1, the frequency converter is tripped, and a reset signal is required to re-establish operation.

### Bit 04, no error/error (no trip)

Bit 04=0, the frequency converter is not in fault mode. Bit 04=1, there is a frequency converter error but no trip.

### Bit 05, not used

Bit 05 is not used in the status word.

### Bit 12, frequency converter OK/stopped, auto start

Bit 12=0, there is no temporary overtemperature in the frequency converter.

Bit 12=1, the frequency converter has stopped because of overtemperature, but it has not tripped and resumes operation once the overtemperature stops.

### Bit 13, voltage OK/limit exceeded

Bit 13=0, there are no voltage warnings. Bit 13=1, the DC voltage in the frequency converter’s DC **4 4** link is too low or too high.

### Bit 14, torque OK/limit exceeded

Bit 14=0, the motor current is lower than the torque limit selected in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode. Bit 14=1, the torque limits in parameter 4-16 Torque Limit Motor Mode and parameter 4-17 Torque Limit Generator Mode are exceeded.

### Bit 15, timer OK/limit exceeded

Bit 15=0, the timers for motor thermal protection and frequency converter thermal protection have not exceeded 100%.

Bit 15=1, 1 of the timers has exceeded 100%.

## 4.6 Synchronize and Freeze

The control commands sync/unsync and freeze/unfreeze are broadcast functions.

### Bit 06, no error/triplock

Bit 06=0, the frequency converter is not in fault mode. Bit 06=1, the frequency converter is tripped and locked.

Use sync/unsync to synchronize control commands and/or speed reference to all the connected frequency converters.

### Bit 07, no warning/warning

Bit 07=0, there are no warnings. Bit 07=1, a warning has occurred.

### Bit 08, speed reference/speed = reference

Bit 08=0, the motor runs, but the present speed is different from the preset speed reference. It could, for example, be the case while the speed ramps up/down during start/stop. Bit 08=1, the present motor speed matches the preset speed reference.

Use freeze/unfreeze to freeze the status feedback in the slaves to obtain synchronized feedback from all connected slaves.

The synchronize and freeze commands affect only process data (the PCD part of the PPO).

### 4.6.1 Sync/Unsync

### Bit 09, local operation/bus control

Bit 09=0, [Stop/Reset] is pressed on the LCP, or [2] Local is selected in parameter 3-13 Reference Site. It is not possible to control the frequency converter via serial communication.

Bit 09=1, it is possible to control the frequency converter via the fieldbus/serial communication.

### Bit 10, out of frequency limit

Bit 10=0, the output frequency has reached the value in parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-13 Motor Speed High Limit [RPM]. Bit 10=1, the output frequency is within the defined limits.

To obtain simultaneous reactions such as synchronized start, stop, or speed change in several slaves, use sync/ unsync.

A sync command freezes the relevant control word and speed reference. Incoming process data are stored, but not used, until a new sync command or an unsync command is received.

An unsync command stops the synchronization mechanism and enables normal DP data exchange.

### Bit 11, no operation/in operation

Bit 11=0, the motor does not run. Bit 11=1, the frequency converter has a start signal or the output frequency is higher than 0 Hz.

<span id="page-26"></span>

### 4.6.2 Freeze/Unfreeze

Freeze/unfreeze can be used for simultaneous reading of process data, for example output current, from several slaves.

A freeze command freezes the actual values and upon request the slave sends back the value that was present when the freeze command was received.

At the receipt of an unfreeze command, the values once again are continuously updated and the slave returns a present value, for example a value generated by current conditions.

The values are updated when a new freeze or unfreeze command is received.

<span id="page-27"></span>
