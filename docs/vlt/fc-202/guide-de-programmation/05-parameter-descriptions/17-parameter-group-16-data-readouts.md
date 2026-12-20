# 5.17 Parameter Group 16- Data Readouts

## 5.17.1 16-0* General Status

### 16-00 Control Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|True|

View the control word sent to the drive via the serial communication port in hex code.

### 16-01 Reference [Unit]

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0389-21.png){width=701px}

<span id="page-390"></span>

View the present reference value applied on impulse or analog basis in the unit resulting from the configuration selected in parameter 1-00 Configuration Mode (Hz, Nm, or RPM).

### 16-02 Reference %

|**Default value:**|0%|**Parameter type:**|Range, -200 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|True|

View the total reference. The total reference is the sum of digital, analog, preset, bus, and freeze references plus catch up and slow down.

### 16-03 Status Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|True|

View the status word sent from the drive via the serial communication port in hex code.

### 16-05 Main Actual Value [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

View the 2-byte word sent with the status word to the fieldbus master reporting the main actual value.

### 16-09 Custom Readout

|**Default value:**|0 CustomReadoutUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

View the value of custom readout from parameter 0-30 Unit for Userdefined Readout to parameter 0-32 Custom Readout Max Value.

## 5.17.2 16-1* Motor Status

### 16-10 Power [kW]

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|1|
|**Data type:**|Int32|**Change during operation:**|True|

Shows motor power in kW. The value shown is calculated based on the actual motor voltage and motor current. The value is filtered, and therefore approximately 1.3 s may pass from when an input value changes to when the data readout values change. The resolution of a readout value on fieldbus is in 10 W steps. The base unit is in W.

### 16-11 Power [hp]

|**Default value:**|0 hp|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0390-20.png){width=701px}

<span id="page-391"></span>

Shows motor power in hp. The value shown is calculated based on the actual motor voltage and motor current. The value is filtered, and therefore approximately 1.3 ms may pass from when an input value changes to when the data readout values change.

### 16-12 Motor Voltage

|**Default value:**|0 V|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

View the motor voltage as a calculated value used for controlling the motor.

### 16-13 Frequency

|**Default value:**|0 Hz|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

View the motor frequency without resonance damping.

### 16-14 Motor Current

|**Default value:**|0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

View the motor current measured as an average value, IRMS. The value is filtered, and therefore approximately 1.3 s may pass from when an input value changes to when the data readout values change.

### 16-15 Frequency [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

View a 2-byte word reporting the actual motor frequency (without resonance damping) as a percentage (scale 0000–4000 hex) of parameter 4-19 Max Output Frequency. Set parameter 9-16 PCD Read Configuration index 1 to send it with the status word instead of the MAV.

### 16-16 Torque [Nm]

|**Default value:**|0 Nm|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int32|**Change during operation:**|True|

View the torque value with sign, applied to the motor shaft. Linearity is not exact between 160% motor current and torque in relation to the rated torque. Some motors supply more than 160% torque. Therefore, the minimum value and the maximum value depend on the maximum motor current and the motor used. The value is filtered, and therefore approximately 30 ms may pass from when an input changes value to when the data readout values change. In flux control principle, this readout is compensated for in parameter 1-68 Motor Inertia for improved accuracy.

<span id="page-392"></span>

### 16-17 Speed [RPM]

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|True|

View the actual motor RPM. In open-loop or closed-loop process control, the motor RPM is estimated. In speed closed-loop modes, the motor RPM is measured.

### 16-18 Motor Thermal

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

View the calculated thermal load on the motor. The cutout limit is 100%. The basis for calculation is the ETR function selected in parameter 1-90 Motor Thermal Protection.

### 16-19 Thermistor Sensor Temperature

|**Default value:**|0 °C|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int16|**Change during operation:**|True|

Returning the actual temperature on KTY sensor built into the motor. See parameter group 1-9* Motor Temperature.

### 16-20 Motor Angle

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the current encoder/resolver angle offset relative to the index position. The value range of 0–65535 corresponds to 0–2xpi (radian).

### 16-22 Torque [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

The value shown is the torque in percent of nominal torque, with sign, applied to the motor shaft.

### 16-23 Motor Shaft Power [kW]

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|1|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the mechanical power applied to the motor shaft. The base unit is in W.

<span id="page-393"></span>

### 16-24 Calibrated Stator Resistance

|**Default value:**|0.0000 Ohm|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the calibrated stator resistance.

### 16-26 Power Filtered [kW]

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

Shows the calibrated stator resistance.

### 16-27 Power Filtered [hp]

|**Default value:**|0 hp|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

Shows the calibrated stator resistance.

## 5.17.3 16-3* Drive Status

### 16-30 DC Link Voltage

|**Default value:**|0 V|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View a measured value. The value is filtered with a 30 ms time constant.

### 16-31 System Temp.

|**Default value:**|0 °C|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the highest internal system temperature. In the smaller enclosure sizes (A–C), the system temperature matches the control card temperature measurement in parameter 16-39 Control Card Temp. In the larger enclosure sizes (D–F), the system temperature is the highest temperature measured on hardware components with temperature sensors, for example, the power card(s).

### 16-32 Brake Energy/s

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

View the brake power transmitted to an external brake resistor, stated as an instant value.

<span id="page-394"></span>

### 16-33 Brake Energy Average

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

### 16-34 Heat Sink Temp.

|**Default value:**|0 °C|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Uint8|**Change during operation:**|True|

View the drive heat sink temperature. The cutout limit is 90 ±5 °C (194 ±9 °F), and the motor cuts back in at 60 ±5 °C (140 ±9 °F).

### 16-35 Inverter Thermal

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Conversion index:**|True|

View the percentage load on the inverter.

### 16-36 Inv. Nom. Current

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 10000 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

View the inverter nominal current, which must match the nameplate data on the connected motor. The data is used for calculation of torque, motor overload protection, and so on.

### 16-37 Inv. Max. Current

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 10000 A|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

View the inverter maximum current, which must match the nameplate data on the connected motor. The data is used for calculation of torque, motor overload protection, and so on.

### 16-38 SL Controller State

|**Default value:**|0|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

View the state of the event under execution by the SL controller.

<span id="page-395"></span>

### 16-39 Control Card Temp.

|**Default value:**|0 °C|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Uint8|**Change during operation:**|True|

View the temperature on the control card, stated in °C.

### 16-40 Logging Buffer Full

|**Default value:**|[0] No|**Parameter Type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

View whether the logging buffer is full (see parameter group 15-1* Data Log Settings). The logging buffer is never full when parameter 15-13 Logging Mode is set to [0] Log always.

|**Index**|**Name**|
|---|---|
|[0]*|No|
|[1]|Yes|

![](../_img/p0395-08.png){width=532px}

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

![](../_img/p0395-16.png){width=532px}

### 16-44 Speed Error [RPM]

|**Default value:**|0.000 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0395-19.png){width=701px}

<span id="page-396"></span>

Shows the difference between the speed reference and the actual speed.

### 16-45 Motor Phase U Current

|**Default value:**|0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation.**|True|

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

<span id="page-397"></span>

## 5.17.4 16-5* Ref. & Feedb.

### 16-50 External Reference

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|True|

View the total reference, the sum of digital, analog, preset, fieldbus, and freeze references, plus catch up and slow down.

### 16-52 Feedback[Unit]

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

View value of resulting feedback value after processing of feedback 1-3 in parameter 3-00 Reference Range, parameter 16-54 Feedback 1 [Unit], parameter 16-55 Feedback 2 [Unit], and parameter 16-56 Feedback 3 [Unit] in the feedback manager. See parameter group 20-0* Feedback. The value is limited by settings in parameter 3-02 Minimum Reference and parameter 3-03 Maximum Reference. Units are set in parameter 20-12 Reference/Feedback Unit.

### 16-53 Digi Pot Reference

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

View the contribution of the digital potentiometer to the actual reference.

### 16-54 Feedback 1 [Unit]

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

View the value of feedback 1, see parameter group 20-0* Feedback. The value is limited by the settings in parameter 20-13 Minimum Reference/Feedb. and parameter 20-14 Maximum Reference/Feedb. Units are as set in parameter 20-12 Reference/Feedback Unit.

### 16-55 Feedback 2 [Unit]

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

View the value of feedback 2, see parameter group 20-0* Feedback. The value is limited by the settings in parameter 20-13 Minimum Reference/Feedb. and parameter 20-14 Maximum Reference/Feedb. Units are as set in parameter 20-12 Reference/Feedback Unit.

### 16-56 Feedback 3 [Unit]

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0397-19.png){width=701px}

<span id="page-398"></span>

View the value of feedback 3, see parameter group 20-0* Feedback. The value is limited by the settings in parameter 20-13 Minimum Reference/Feedb. and parameter 20-14 Maximum Reference/Feedb. Units are as set in parameter 20-12 Reference/Feedback Unit.

### 16-58 PID Output [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|True|

This parameter returns the drive closed-loop PID controller output value in %.

### 16-59 Adjusted Setpoint

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter shows the actual operating setpoint after it has been modified by flow compensation.

## 5.17.5 16-6* Inputs and Outputs

### 16-60 Digital Input

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the signal states from the active digital inputs. Example: Input 18 corresponds to bit number 5, 0 = no signal, 1 = connected signal. Bit 6 works in the opposite way, 0 = on, 1 = off (Safe Torque Off input).

**Table 45: Active Digital Inputs**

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

<span id="page-399"></span>

![](../_img/p0399-01.png){width=682px}

**Figure 92: Relay Settings**

### 16-61 Terminal 53 Switch Setting

|**Default value:**|[0] Current|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

View the setting of input terminal 53.

|**Index**|**Name**|
|---|---|
|[0]*|Current|
|[1]|Voltage|

![](../_img/p0399-07.png){width=532px}

### 16-62 Analog Input 53

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

View the actual value at input 53.

### 16-63 Terminal 54 Switch Setting

|**Default value:**|[0] Current|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0399-13.png){width=701px}

<span id="page-400"></span>

View the setting of terminal 54.

|**Index**||**Name**|||
|---|---|---|---|---|
|[0]*||Current|||
|[1]<br>**6-64 Analog Inp**|**ut 54**|Voltage|||
|**Default value:**|0||**Parameter type:**|Readout|
|**Setup:**|All setups||**Conversion index:**|-3|
|**Data type:**|Int32||**Changes during operation:**|True|

### 16-64 Analog Input 54

View the actual value at input 54.

### 16-65 Analog Output 42 [mA]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

View the actual value at output 42 in mA. The value shown reflects the selection in parameter 6-50 Terminal 42 Output.

### 16-66 Digital Output [bin]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

View the binary value of all digital outputs.

### 16-67 Freq. Input #29 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

View the actual frequency rate on terminal 29.

### 16-68 Freq. Input #33 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

View the actual value of the frequency applied at terminal 33 as an impulse input.

### 16-69 Pulse Output #27 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0400-19.png){width=701px}

<span id="page-401"></span>

View the actual value of pulses applied to terminal 27 in digital output mode.

### 16-70 Pulse Output #29 [Hz]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

View the actual value of pulses at terminal 29 in digital output mode.

### 16-71 Relay Output [bin]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the settings of all relays.

![](../_img/p0401-08.png){width=682px}

**Figure 93: Relay Settings**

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

### 16-75 Analog In X30/11

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|

![](../_img/p0401-18.png){width=701px}

<span id="page-402"></span>

|**Data type:**<br>iew the actual valu<br>**6-76 Analog In**|Int32<br>**Change during operation:**<br>e at input X30/11 of VLT® General Purpose I/O MCB 101.<br>**X30/12**|True|
|---|---|---|
|**Default value:**|0<br>**Parameter type:**|Readout|
|**Setup:**|All setups<br>**Conversion index:**|-3|
|**Data type:**|Int32<br>**Change during operation:**|True|

View the actual value at input X30/11 of VLT® General Purpose I/O MCB 101.

### 16-76 Analog In X30/12

View the actual value at input X30/12 of VLT® General Purpose I/O MCB 101.

### 16-77 Analog Out X30/8 [mA]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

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

## 5.17.6 16-8* Fieldbus & FC Port

Parameters for reporting the bus references and control words.

### 16-80 Fieldbus CTW 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|True|

View the 2-byte control word (CTW) received from the bus-master. Interpretation of the CTW depends on the fieldbus option installed and the CTW profile selected in parameter 8-10 Control Word Profile. For more information, refer to the relevant fieldbus manual.

### 16-82 Fieldbus REF 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0402-21.png){width=701px}

<span id="page-403"></span>

#### Data type: N2 Change during operation: True

View the 2-byte word sent with the control word form the bus-master to set the reference value. For more information, refer to the relevant fieldbus manual.

### 16-84 Comm. Option STW

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|True|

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

|**Index**|**Description**|
|---|---|
|[0]|The high byte contains the alarm, the low byte contains the warning.|
|[1]|Warning number only|
|[2]|Alarm number only|

### 16-89 Configurable Alarm/Warning Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This alarm/warning word is configured in parameter 8-17 Configurable Alarm and Warningword to match the actual requirements.

<span id="page-404"></span>

## 5.17.7 16-9* Diagnosis Readouts

**NOTE:** When using VLT® Motion Control Tool MCT 10, the readout parameters can only be read online, that is as the actual status. This means that the status is not stored in the MCT 10 setup software file.

### 16-90 Alarm Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Show the alarm word sent via the serial communication port in hex code.

### 16-91 Alarm Word 2

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the alarm word sent via the serial communication port in hex code.

### 16-92 Warning Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the warning word sent via the serial communication port in hex code.

### 16-93 Warning Word 2

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Show the warning word sent via the serial communication port in hex code.

### 16-94 Ext. Status Word

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Returns the extended warning word sent via the serial communication port in hex code.

### 16-95 Ext. Status Word 2

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

![](../_img/p0404-20.png){width=701px}

<span id="page-405"></span>

Returns the extended warning word sent via the serial communication port in hex code.

### 16-96 Maintenance Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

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

- Bit 14: Maintenance text 1

- Bit 15: Maintenance text 2

- Bit 16: Maintenance text 3

- Bit 17: Maintenance text 4

The following table details the display of the maintenance word.

**Table 46: Maintenance Word**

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

<span id="page-406"></span>

**Table 46: Maintenance Word - (continued)**

|**Position 4**⇒|**Valve**|**Fan bearings**|**Pump bearings**|**Motor bearings**|
|---|---|---|---|---|
|**Position 3**⇒|**Pump seals**|**Temperature transmit-**<br>**ter**|**Flow transmitter**|**Pressure transmitter**|
|**Position 2**⇒|**Drive system health**<br>**check**|**Drive cooling fan**|**Filter**|**Fan belt**|
|**Position 1**⇒|**–**|**–**|**–**|**Warranty**|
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
|**xample:**The preven<br>Position|tive maintenance word shows<br>1|040Ahex:<br>2|3|4|
|Hex value|0|4|0|A|

**Example:** The preventive maintenance word shows 040Ahex:

- The 1st digit 0 indicates that no items from the 4th row require maintenance.

- The 2nd digit 4 refers to the 3rd row indicating that the drive cooling fan requires maintenance.

- The 3rd digit 0 indicates that no items for the 2nd row require maintenance.

- The 4th digit A refers to the top row indicating that the valve and the pump bearings require maintenance.

### 16-97 Alarm Word 3

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the alarm word sent via the serial communication port in hex code.

### 16-98 Warning Word 3

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the warning word sent via the serial communication port in hex code.

<span id="page-407"></span>

### 16-99 Ext. Status Word 3

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the extended status word sent via the serial communication port in hex code.
