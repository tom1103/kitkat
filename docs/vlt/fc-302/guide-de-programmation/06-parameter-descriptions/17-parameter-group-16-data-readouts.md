# 6.17 Parameter Group 16- Data Readouts

## 6.17.1 16-0* General Status

### 16-00 Control Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

View the control word sent to the drive via the serial communication port in hex code.

### 16-01 Reference [Unit]

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View the present reference value applied on impulse or analog basis in the unit resulting from the configuration selected in parameter 1-00 Configuration Mode (Hz, Nm, or RPM).

### 16-02 Reference %

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the total reference. The total reference is the sum of digital, analog, preset, bus, and freeze references plus catch up and slow down.

### 16-03 Status Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

<span id="page-543"></span>

View the status word sent from the drive via the serial communication port in hex code.

### 16-05 Main Actual Value [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|False|

View the 2-byte word sent with the status word to the fieldbus master reporting the main actual value.

### 16-06 Actual Position

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

Shows the actual position in position units defined in parameter group 17-7* Position Scaling. The value is based on the encoder feedback in closed loop or on the angle calculated by the motor control in open loop. For information about configuring the readouts, see parameter group 17-7* Position Scaling.

### 16-07 Target Position

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

NOTE: This parameter is only valid with software version 48.0X or newer.

Shows the actual end target position for the active positioning command in position units. Position units are defined in parameter group 17-7* Position Scaling.

### 16-08 Position Error

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

NOTE: This parameter is only valid with software version 48.0X or newer.

Shows the actual position error in position units defined in parameter group 17-7* Position Scaling. Position error is the difference between the actual position and the commanded position. The position error is the input for the position PI controller.

### 16-09 Customer Readout

|**Default value:**|0 CustomReadoutUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

![](../_img/p0543-18.png){width=720px}

<span id="page-544"></span>

View the value of custom readout from parameter 0-30 Unit for Userdefined Readout to parameter 0-32 Custom Readout Max Value.

## 6.17.2 16-1* Motor Status

NOTE:

The following parameter is only available in FC 302:

l Parameter 16-24 Calibrated Stator Resistance

### 16-10 Power [kW]

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|1|
|**Data type:**|Int32|**Change during operation:**|False|

Shows motor power in kW. The value shown is calculated based on the actual motor voltage and motor current. The value is filtered, and therefore approximately 1.3 s may pass from when an input value changes to when the data readout values change. The resolution of readout value on fieldbus is in 10-W steps. The base unit is W.

### 16-11 Power [hp]

|**Default value:**|0 hp|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

Shows motor power in hp. The value shown is calculated based on the actual motor voltage and motor current. The value is filtered, and therefore approximately 1.3 ms may pass from when an input value changes to when the data readout values change.

### 16-12 Motor Voltage

|**Default value:**|0 V|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|False|

View the motor voltage as a calculated value used for controlling the motor.

### 16-13 Frequency

|**Default value:**|0 Hz|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|False|

View the motor frequency without resonance damping.

### 16-14 Motor Current

|**Default value:**|0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

![](../_img/p0544-20.png){width=701px}

<span id="page-545"></span>

View the motor current measured as an average value, IRMS. The value is filtered, and thus approximately 1.3 s may pass from when an input value changes to when the data readout values change.

### 16-15 Frequency [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|False|

View a 2-byte word reporting the actual motor frequency (without resonance damping) as a percentage (scale 0000–4000 hex) of parameter 4-19 Max Output Frequency. Set parameter 9-16 PCD Read Configuration index 1 to send it with the status word instead of the MAV.

### 16-16 Torque [Nm]

|**Default value:**|0 Nm|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the torque value with sign, applied to the motor shaft. Linearity is not exact between 160% motor current and torque in relation to the rated torque. Some motors supply more than 160% torque. Therefore, the minimum value and the maximum value depend on the maximum motor current and the motor used. The value is filtered, and thus approximately 30 ms may pass from when an input changes value to when the data readout values change. In flux control principle, this readout is compensated for in parameter 1-68 Motor Inertia for improved accuracy.

### 16-17 Speed [RPM]

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual motor RPM. In open-loop or closed-loop process control, the motor RPM is estimated. In speed closed-loop modes, the motor RPM is measured.

### 16-18 Motor Thermal

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

View the calculated thermal load on the motor. The cutout limit is 100%. The basis for calculation is the ETR function selected in parameter 1-90 Motor Thermal Protection.

### 16-19 Thermistor Sensor Temperature

|**Default value:**|0 °C|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int16|**Change during operation:**|False|

Returning the actual temperature on KTY sensor built into the motor. See parameter group 1-9* Motor Temperature.

<span id="page-546"></span>

### 16-20 Motor Angle

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the current encoder/resolver angle offset relative to the index position. The value range of 0–65535 corresponds to 0–2xpi (radian).

### 16-21 Torque [%] High Res.

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

The value shown is the torque in percentage of nominal torque, with sign and 0.1% resolution, applied to the motor shaft.

### 16-22 Torque [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|False|

The value shown is the torque in percent of nominal torque, with sign, applied to the motor shaft.

### 16-23 Motor Shaft Power [kW]

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|1|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the mechanical power applied to the motor shaft. The base unit is in W.

### 16-24 Calibrated Stator Resistance

|**Default value:**|0.0000 Ohm|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the calibrated stator resistance.

### 16-25 Torque [Nm] High

|**Default value:**|0 Nm|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int32|**Change during operation:**|False|

View the torque value with sign, applied to the motor shaft. Some motors supply more than 160% torque. Therefore, the minimum value and the maximum value depend on the maximum motor current as well as the motor used. This specific readout has been adapted to be able to show higher values than the standard readout in parameter 16-16 Torque [Nm].

<span id="page-547"></span>

### 16-28 Angle Error

|**Default value:**|0°|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|False|

Readout of the deviation between sensorless rotor angle estimation by motor controller and real rotor angle based on encoder reading. The parameter is only activated if options in parameter 1-01 Motor Control Principle is set to [2] Flux Sensorless and parameter 1-10 Motor Construction is set to [1] PM, non salient SPM or [2] PM, salient IPM. The encoder source used for comparison must be selected in parameter 7-00 Speed PID Feedback Source. To obtain an accurate reading of parameter 16-28 Angle Error, the motor angle offset must be set in parameter 1-41 Motor Angle Offset. Rotor detection is configured in parameter 7-90 Position PI Feedback Source, which is activated using the setting in parameter 1-70 Start Mode in Flux with motor feedback. Parameter 7-90 Position PI Feedback Source must be set to [0] Motor feedb.P1-02. The encoder is then only used for comparison while position control is based on the estimated sensorless position. This enables the measurement of the accuracy of position control in sensorless mode.

## 6.17.3 16-3* Drive Status

NOTE:

The following parameter is only available in FC 302:

l Parameter 16-49 Current Fault Source

### 16-30 DC Link Voltage

|**Default value:**|0 V|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View a measured value. The value is filtered with a 30 ms time constant.

### 16-32 Brake Energy/s

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the brake power transmitted to an external brake resistor, stated as an instant value.

### 16-33 Brake Energy Average

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

### 16-34 Heatsink Temp.

|**Default value:**<br>0 °C|**Parameter type:**<br>Readout|
|---|---|

<span id="page-548"></span>

|**Setup:**|All setups|**Conversion index:**|100|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|False|

View the drive heat sink temperature. The cutout limit is 90 ±5 °C (194 ±9 °F), and the motor cuts back in at 60 ±5 °C (140 ±9 °F).

### 16-35 Inverter Thermal

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Conversion index:**|False|

View the percentage load on the inverter.

### 16-36 Inv. Nom. Current

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 10000 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|False|

View the inverter nominal current, which must match the nameplate data on the connected motor. The data is used for calculation of torque, motor overload protection, and so on.

### 16-37 Inv. Max. Current

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 10000 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|False|

View the inverter maximum current, which must match the nameplate data on the connected motor. The data is used for calculation of torque, motor overload protection, and so on.

### 16-38 SL Controller State

|**Default value:**|0|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

View the state of the event under execution by the SL controller.

### 16-39 Control Card Temp.

|**Default value:**|0 °C|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Uint8|**Change during operation:**|False|

View the temperature on the control card, stated in °C.

### 16-40 Logging Buffer Full

|**Default value:**|[0] No|**Parameter Type:**<br>Readout|
|---|---|---|

<span id="page-549"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|

View whether the logging buffer is full (see parameter group 15-1* Data Log Settings). The logging buffer is never full when parameter 15-13 Logging Mode is set to [0] Log always.

|**Index**|**Name**|
|---|---|
|[0]*|No|
|[1]|Yes|

### 16-42 Service Log Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Shows the number of service logs stored in the ServiceLog file. If the ServiceLog file is full, clear the logged data by selecting option [5] Clear service logs in parameter 14-22 Operation Mode. The logged data is deleted on the next power-up.

### 16-43 Timed Actions Status

|**Default value:**|[0] Timed actions auto|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

View the mode of time-based actions.

|**Index**|**Name**|
|---|---|
|[0]*|Timed actions auto|
|[1]|Timed actions disabled|
|[2]|Constant on action|
|[3]|Constant off actions|

### 16-44 Speed Error [RPM]

|**Default value:**|0.000 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|True|

Shows the difference between the speed reference and the actual speed.

### 16-45 Motor Phase U Current

|**Default value:**|0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation.**|True|

<span id="page-550"></span>

Shows the motor phase URMS current. Facilitates monitoring of imbalance in the motor currents, detection of weak motor cables or imbalance in the motor windings.

### 16-46 Motor Phase V Current

|**Default value:**|0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

Shows the motor phase VRMS current. Facilitates monitoring of imbalance in the motor currents, detection of weak motor cables or imbalance in the motor windings.

### 16-47 Motor Phase W Current

|**Default value:**|0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

Shows the motor phase WRMS current. Facilitates monitoring of imbalance in the motor currents, detection of weak motor cables or imbalance in the motor windings.

### 16-48 Speed Ref. After Ramp [RPM]

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|False|

This parameter specifies the reference given to the drive after the speed ramp.

### 16-49 Current Fault Source

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Value indicates source of current faults including short circuit, overcurrent, and imbalance of supply voltage (from left):

- 1–4 Inverter

- 5–8 Rectifier

- 0 No fault recorded

## 6.17.4 16-5* Ref. & Feedb.

### 16-50 External Reference

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the total reference, the sum of digital, analog, preset, fieldbus, and freeze references, plus catch up and slow down.

<span id="page-551"></span>

### 16-51 Pulse Reference

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the reference value from programmed digital inputs. The readout can also reflect the impulses from an incremental encoder.

### 16-52 Feedback[Unit]

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View the feedback unit resulting from the selection of unit and scaling in parameter 3-00 Reference Range, parameter 3-01 Reference/ Feedback Unit, parameter 3-02 Minimum Reference, and parameter 3-03 Maximum Reference.

### 16-53 Digi Pot Reference

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|False|

View the contribution of the digital potentiometer to the actual reference.

### 16-57 Feedback [RPM]

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|False|

Readout parameter where the actual motor RPM from the feedback source can be read in both closed loop and open loop. The feedback source is selected in parameter 7-00 Speed PID Feedback Source.

## 6.17.5 16-6* Inputs and Outputs

NOTE:

The following parameters are only available in FC 302:

- Parameter 16-67 Freq. Input #29 [Hz]

- Parameter 16-70 Pulse Output #29 [Hz]

### 16-60 Digital Input

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-552"></span>

View the signal states from the active digital inputs. Example: Input 18 corresponds to bit number 5, 0 = no signal, 1 = connected signal. Bit 6 works in the opposite way, on = 0, off = 1 (Safe Torque Off input).

**Table 54: Active Digital Inputs**

|**Bit**|**Input**|
|---|---|
|0|Digital input terminal 33.|
|1|Digital input terminal 32.|
|2|Digital input terminal 29.|
|3|Digital input terminal 27.|
|4|Digital input terminal 19.|
|5|Digital input terminal 18.|
|6|Digital input terminal 37.|
|7|Digital input VLT® General Purpose I/O MCB 101 terminal X30/4.|
|8|Digital input VLT® General Purpose I/O MCB 101 terminal X30/3.|
|9|Digital input VLT® General Purpose I/O MCB 101 terminal X30/2.|
|Bit 10–63|Reserved for future terminals.|

![](../_img/p0552-04.png){width=682px}

**Figure 94: Relay Settings**

### 16-61 Terminal 53 Switch Setting

|**Default value:**|[0] Current|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

View the setting of input terminal 53.

<span id="page-553"></span>

|**Index**|**Name**|
|---|---|
|[0]*|Current|
|[1]|Voltage|

### 16-62 Analog Input 53

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value at input 53.

### 16-63 Terminal 54 Switch Setting

|**Default value:**|[0] Current|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

View the setting of terminal 54.

|**Index**|**Name**|
|---|---|
|[0]*|Current|
|[1]|Voltage|

### 16-64 Analog Input 54

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Changes during operation:**|False|

View the actual value at input 54.

### 16-65 Analog Output 42 [mA]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|False|

View the actual value at output 42 in mA. The value shown reflects the selection in parameter 6-50 Terminal 42 Output.

### 16-66 Digital Output [bin]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|False|

View the binary value of all digital outputs.

<span id="page-554"></span>

### 16-67 Freq. Input #29 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual frequency rate on terminal 29.

### 16-68 Freq. Input #33 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value of the frequency applied at terminal 33 as an impulse input.

### 16-69 Pulse Output #27 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value of pulses applied to terminal 27 in digital output mode.

### 16-70 Pulse Output #29 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value of pulses at terminal 29 in digital output mode.

### 16-71 Relay Output [bin]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|False|

View the settings of all relays.

![](../_img/p0554-16.png){width=682px}

**Figure 95: Relay Settings**

<span id="page-555"></span>

### 16-72 Counter A

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

View the present value of counter A. Counters are useful as comparator operands, see parameter 13-10 Comparator Operand. Reset or change the value either via digital inputs (parameter group 5-1* Digital Inputs) or by using an SLC action (parameter 13-52 SL Controller Action).

### 16-73 Counter B

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

View the present value of counter B. Counters are useful as comparator operands, see parameter 13-10 Comparator Operand. Reset or change the value either via digital inputs (parameter group 5-1* Digital Inputs) or by using an SLC action (parameter 13-52 SL Controller Action).

### 16-74 Prec. Stop Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Returns the actual counter value of precise counter (parameter 1-84 Precise Stop Counter Value).

### 16-75 Analog In X30/11

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value at input X30/11 of VLT® General Purpose I/O MCB 101.

### 16-76 Analog In X30/12

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value at input X30/12 of VLT® General Purpose I/O MCB 101.

### 16-77 Analog Out X30/8 [mA]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|False|

![](../_img/p0555-18.png){width=720px}

<span id="page-556"></span>

View the actual value at input X30/8 in mA.

### 16-78 Analog Out X45/1 [mA]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|False|

Shows the actual output value at terminal X45/1. The value shown reflects the selection in parameter 6-70 Terminal X45/1 Output.

### 16-79 Analog Out X45/3 [mA]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|False|

Shows the actual output value at terminal X45/3. The value shown reflects the selection in parameter 6-80 Terminal X45/3 Output.

## 6.17.6 16-8* Fieldbus & FC Port

### 16-80 Fieldbus CTW 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

View the 2-byte control word (CTW) received from the bus-master. Interpretation of the CTW depends on the fieldbus option installed and the CTW profile selected in parameter 8-10 Control Word Profile. For more information, refer to the relevant fieldbus manual.

### 16-81 Fieldbus Sync. REF

|**Default value:**|0|**Parameter type:**|Range, -2147783648 -|
|---|---|---|---|
||||2147483647|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X.

Select an independent fieldbus synchronization reference which can be used when parameter 8-02 Control Word Source is set to [35] Option A fast.

### 16-82 Fieldbus REF 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|False|

View the 2-byte word sent with the control word form the bus-master to set the reference value. For more information, refer to the relevant fieldbus manual.

<span id="page-557"></span>

### 16-83 Fieldbus Pos. REF

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Range, -2147483648|
|---|---|---|---|
||||- 2147483647|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Shows the 32-bit position reference sent in PCD 2 and PCD 3. In parameters related to PCD 2 and PCD 3, select [1683] Fieldbus Pos REF for the fieldbus which is used by the drive. The value is in position units defined in parameter group 17-7* Position Scaling.

### 16-84 Comm. Option STW

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

Shows the status word of the extended fieldbus communication option. For more information, refer to the relevant fieldbus manual.

### 16-85 FC Port CTW 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

View the 2-byte control word (CTW) received from the fieldbus master. Interpretation of the control word depends on the fieldbus option installed and the control word profile selected in parameter 8-10 Control Word Profile.

### 16-86 FC Port REF 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|False|

View the 2-byte status word (STW) sent to the fieldbus master. Interpretation of the status word depends on the fieldbus option installed and the control word profile selected in parameter 8-10 Control Word Profile.

### 16-87 Bus Readout Alarm/Warning

|**Default value:**|0|**Parameter type:**|Readout, Array [3]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Alarm and warning numbers in hex as shown in the alarm log. The alarm number is the 1st that occurred after the last reset.

<span id="page-558"></span>

|**Index**|**Description**|
|---|---|
|[0]|The high byte contains the alarm, the low byte contains the warning.|
|[1]|Warning number only|
|[2]|Alarm number only|

### 16-88 Fieldbus Torque FF

|**Default value:**|0|**Parameter type:**|Range, -200 - 200|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

parameter A PCD write reference parameter. This parameter allows the PLC to adjust the Torque FF over the fieldbus continuously as a percentage of motor nominal torque, see parameter 1-26 Motor Cont. Rated Torque.

### 16-89 Configurable Alarm/Warning Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This alarm/warning word is configured in parameter 8-17 Configurable Alarm and Warningword to match the actual requirements.

## 6.17.7 16-9* Diagnosis Readouts

Use the parameters to show alarm, warning, and extended status words.

### 16-90 Alarm Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Show the alarm word sent via the serial communication port in hex code.

### 16-91 Alarm Word 2

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the alarm word sent via the serial communication port in hex code.

### 16-92 Warning Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the warning word sent via the serial communication port in hex code.

<span id="page-559"></span>

### 16-93 Warning Word 2

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Show the warning word sent via the serial communication port in hex code.

### 16-94 Ext. Status Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Returns the extended warning word sent via the serial communication port in hex code.

### 16-95 Ext. Status Word 2

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Returns the extended warning word sent via the serial communication port in hex code.

### 16-96 Maintenance Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Readout of the preventive maintenance word. The bits reflect the status for the programmed preventive maintenance events in parameter group 23-1* Maintenance. 13 bits show combinations of all the possible items:

- Bit 0: Motor bearings

- Bit 1: Pump bearings

- Bit 2: Fan bearings

- Bit 3: Valve

- Bit 4: Pressure transmitter

- Bit 5: Flow transmitter

- Bit 6: Temperature transmitter

- Bit 7: Pump seals

- Bit 8: Fan belt

- Bit 9: Filter

- Bit 10: Drive cooling fan

- Bit 11: Drive system health check

- Bit 12: Warranty

- Bit 13: Maintenance text 0

<span id="page-560"></span>

- Bit 14: Maintenance text 1

- Bit 15: Maintenance text 2

- Bit 16: Maintenance text 3

- Bit 17: Maintenance text 4

The following table details the display of the maintenance word.

**Table 55: Maintenance Word**

|**Position 4**⇒|**Valve**|**Fan bearings**|**Pump bearings**|**Motor bearings**|
|---|---|---|---|---|
|**Position 3**⇒|**Pump seals**|**Temperature transmit-**<br>**ter**|**Flow transmitter**|**Pressure transmitter**|
|**Position 2**⇒|**Drive system health**<br>**check**|**Drive cooling fan**|**Filter**|**Fan belt**|
|**Position 1**⇒|**–**|**–**|**–**|**Warranty**|
|0hex|–|–|–|–|
|1hex|–|–|–|+|
|2hex|–|–|+|–|
|3hex|–|–|+|+|
|4hex|–|+|–|–|
|5hex|–|+|–|+|
|6hex|–|+|+|–|
|7hex|–|+|+|+|
|8hex|+|–|–|–|
|9hex|+|–|–|+|
|Ahex|+|–|+|–|
|Bhex|+|–|+|+|
|Chex|+|+|–|–|
|Dhex|+|+|–|+|
|Ehex|+|+|+|–|
|Fhex|+|+|+|+|
|**xample:**The preven<br>Position|tive maintenace word shows 04<br>1|0Ahex:<br>2|3|4|
|Hex value|0|4|0|A|

**Example:** The preventive maintenace word shows 040Ahex:

- The 1st digit 0 indicates that no items from the 4th row require maintenance.

- The 2nd digit 4 refers to the 3rd row indicating that the drive cooling fan requires maintenance.

- The 3rd digit 0 indicates that no items for the 2nd row require maintenance.

- The 4th digit A refers to the top row indicating that the valve and the pump bearings require maintenance.

### 16-97 Alarm Word 3

|**Default value:**<br>0|**Parameter type:**<br>Readout|
|---|---|

<span id="page-561"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the alarm word sent via the serial communication port in hex code.

### 16-98 Warning Word 3

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the warning word sent via the serial communication port in hex code.

### 16-99 Ext. Status Word 3

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the extended status word 3 as a hexadecimal value.
