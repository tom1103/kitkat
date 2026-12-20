# 6.18 Parameter Group 17- Feedback

## 6.18.1 17-0* Encoder Interface

### 17-00 Encoders Connected

|**Default value:**|[0] One encoder|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

NOTE: This parameter is only available with VLT® Encoder Option MCB 102 version 4.00 or newer.

Select if 1 or 2 encoders are connected to MCB 102.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|One encoder|Only 1 encoder is connected. The encoder can be any of the<br>supported encoder types.|
|[1]|Two encoders|Two encoders are connected. The encoders must be 1 incremental<br>(TTL or SinCos) and 1 absolute (SSI or Endat) without incremental<br>channel.|

### 17-01 Standby Encoder

|**Default value:**<br>[0] None|**Parameter type:**<br>Option|
|---|---|

<span id="page-562"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|False|

Select the source for the standby encoder which will be used as feedback if the primary encoder fails.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None|No standby encoder.|
|[1]|Standby encoder to T32/33|Standby encoder connected to terminals 32 and 33.|
|[2]|Standby encoder to T27/29|NOTE:This option is only available in FC 302 with IMC software|
|||version 48.6X or newer.|
|||Standby encoder connected to terminals 27 and 29.|

## 6.18.2 17-1* Inc. Enc. Interface

NOTE: Do not use incremental encoders with PM motors. In a closed-loop control, consider absolute encoders or resolvers.

NOTE: These parameters cannot be adjusted while the motor is running.

This parameter group contains parameters for configuring the incremental interface of the VLT® Encoder Input MCB 102. Both the incremental and absolute interfaces are active at the same time.

### 17-10 Signal Type

|**Default value:**|[1] RS422 (5V TTL)|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Select this parameter if 1 or 2 encoders are connected to MCB 102.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[1]*|RS422 (5V TTL)||
|[2]|Sinosoidal 1Vpp||

### 17-11 Resolution (PPR)

|**Default value:**|1024|**Parameter type:**|Range, 10 - 16384|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Enter the number of pulses or periods per revolution (the incremental track).

<span id="page-563"></span>

## 6.18.3 17-2* Abs. Enc. Interface

This parameter group contains parameters for configuring the absolute interface of the VLT® Encoder Input MCB 102. Both the incremental and absolute interfaces are active at the same time.

### 17-20 Protocol Selection

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be changed while the motor is running.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None|Select[0] Noneif the feedback sensor is an incremental encoder<br>only.|
|[1]|HIPERFACE|Select[1] HIPERFACEif the encoder is absolute only.|
|[2]|EnDat||
|[4]|SSI||
|[8]|Z pulse|Select 0 pulse as "absolute" track when using incremental encoder<br>with 0 pulse.|

### 17-21 Resolution (Positions/Rev)

|**Default value:**|Size related|**Parameter type:**|Range, 4 - 1073741824|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Select the resolution of the absolute encoder, that is the number of counts per revolution. The value depends on setting in parameter 17-20 Protocol Selection.

### 17-22 Multiturn Revolutions

|**Default value:**|1|**Parameter type:**|Range, 1|- 16777216|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0||
|**Data type:**|Uint32|**Change during operation:**|False||

Select the number of multi-turn revolutions. Select value 1 for single-turn type encoders.

### 17-24 SSI Data Length

|**Default value:**|13|**Parameter type:**|Range, 1 - 32|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the number of bits for the SSI telegram. Select 13 bits for singleturn encoders and 25 bits for multiturn encoders.

<span id="page-564"></span>

### 17-25 Clock Rate

|**Default value:**|260 kHz|**Parameter type:**|Range, 100 - 260 kHz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index.**|3|
|**Data type:**|Uint16|**Change during operation:**|False|

Set the SSI clock rate. With long encoder cables, the clock rate must be reduced.

### 17-26 SSI Data Format

|**Default value:**|[0] Gray code|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|Gray code|||
|[1]|Binary code|Set the data format of the SSI d|ata.|

### 17-28 SSI Status Bits

|**Default value:**|0|**Parameter type:**|Range, 0 - 8|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the number of status/error bits for the SSI telegram.

### 17-34 HIPERFACE Baudrate

|**Default value:**|[4] 9600|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

Select the baud rate of the attached encoder. The parameter is only accessible when parameter 17-20 Protocol Selection is set to [1] HIPERFACE.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|600||
|[1]|1200||
|[2]|2400||
|[3]|4800||
|[4]*|9600||
|[5]|19200||
|[6]|38400||

![](../_img/p0564-14.png){width=701px}

<span id="page-565"></span>

## 6.18.4 17-4* Fieldbus Reference 2

17-40 Fieldbus Sync. Delta

|**Default value:**|0|**Parameter type:**|Range, -2147483648 -|
|---|---|---|---|
||||2147483647|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available with software version 48.7X or newer.

Shows the fieldbus synchronizing master position change, which is master speed when transferred by PCD from fieldbus master.

17-41 Fieldbus Profile Velocity

|**Default value:**|0 pu/s|**Parameter type:**|Range, 0 - 2147483647 pu/s|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available with software version 48.8X or newer.

Velocity reference for the profile generator in positioning mode or when using Mode of operation and Profile positioning mode.

17-42 Fieldbus Velocity FF.

|**Default value:**|0 pu/s|**Parameter type:**|Range, -2147483648 -|
|---|---|---|---|
||||2147483647 pu/s|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

NOTE: This parameter is only available with software version 48.8X or newer.

Velocity feedforward when running in cyclic sync. position mode.

17-43 Fieldbus Acceleration FF.

|**Default value:**|0 pu/s<sup>2</sup>|**Parameter type:**|Range, -2147483648 -<br>|
|---|---|---|---|
||||2147483647 pu/s<sup>2</sup>|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Acceleration feedforward when running cyclic sync. position or cyclic sync. velocity mode.

<span id="page-566"></span>

### 17-44 Fieldbus Target Velocity

|**Default value:**|0 pu/s|**Parameter type:**|Range, -2147483648 -|
|---|---|---|---|
||||2147483647 pu/s|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available with software version 48.8X or newer.

Velocity reference when running cyclic sync. velocity mode.

## 6.18.5 17-5* Resolver Interface

This parameter group is used for setting parameters for the VLT® Resolver Input MCB 103. Usually, the resolver feedback is used as motor feedback from permanent magnet motors with parameter 1-01 Motor Control Principleset to [3] Flux w/motor feedback. Resolver parameters cannot be adjusted while the motor is running.

### 17-50 Poles

|**Default value:**|2|**Parameter type:**|Range, 2 - 64|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the pole number on the resolver. The value is stated in the datasheet for resolvers.

### 17-51 Input Voltage

|**Default value:**|7 V|**Parameter type:**|Range, 2 - 8 V|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the input voltage to the resolver. The voltage is stated as RMS value. The value is stated in the datasheet for resolvers.

### 17-52 Input Frequency

|**Default value:**|10 kHz|**Parameter type:**|Range, 2 - 15 kHz|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|2|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the input frequency to the resolver. The value is stated in the datasheet for resolvers.

### 17-53 Transformation Ratio

|**Default value:**|0.5|**Parameter type:**|Range, 0.1 - 1.1|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the transformation ratio for the resolver. The transformation ratio is:

![](../_img/p0566-19.png){width=701px}

<span id="page-567"></span>

The value is stated in the datasheet for resolvers.

### 17-56 Encoder Sim. Resolution

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the resolution and activate the encoder emulation function (generation of encoder signals from the measured position from a resolver). Use this function to transfer the speed or position information from 1 drive to another. To disable the function, select [0] Disabled.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|512||
|[2]|1024||
|[3]|2048||
|[4]|4096||
|[5]|Enable encoder sim. adv.|Set the encoder simulation resolution via parameter17-58|
|||Encoder Sim. Resolution Adv.|

### 17-58 Encoder Sim. Resolution Adv.

|**Default value:**|0|**Parameter type:**|Range, 0 - 16384|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Set the encoder simulation resolution as a continuous value in steps of 1. This parameter is only active when [5] Enable encoder sim. adv. is selected in parameter 17-56 Encoder Sim. Resolution.

### 17-59 Resolver Interface

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Activate the VLT® Resolver Input MCB 103 when the resolver parameters are selected. To avoid damage to resolvers, adjust parameter 17-50 Poles and parameter 17-53 Transformation Ratio before enabling this parameter.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

<span id="page-568"></span>

## 6.18.6 17-6* Monitoring and Application

NOTE: The following parameters are only available in FC 302:

- Parameter 17-67 Raw Inc. Quad Counter

- Parameter 17-68 Raw Abs. Pos. Low

- Parameter 17-69 Raw Abs. Pos. High

This parameter group is for selecting extra functions when VLT® Encoder Input MCB 102 or VLT® Resolver Input MCB 103 is fitted into option B slot as speed feedback. Monitoring and application parameters cannot be adjusted while the motor is running.

### 17-60 Feedback Direction

|**Default value:**|[0] Clockwise|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter cannot be adjusted while the motor is running.

Change the detected encoder rotation direction without changing the wiring to the encoder.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Clockwise||
|[1]|Counter clockwise||

### 17-61 Feedback Signal Monitoring

|**Default value:**|[1] Warning|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Select which action the drive should take if a faulty encoder signal is detected. The encoder function in parameter 17-61 Feedback Signal Monitoring is an electrical check of the hardware circuit in the encoder system.

- **Option Name Description** [0] Disabled [1]* Warning [2] Trip [3] Jog [4] Freeze output [5] Max speed [6] Switch to open loop [7] Select setup 1 [8] Select setup 2 [9] Select setup 3

![](../_img/p0568-16.png){width=701px}

<span id="page-569"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[10]|Select setup 4||
|[11]|Stop & trip||
|[12]|Trip/warning||
|[13]|Trip/catch||

### 17-66 SSI Status

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows a readout of the SSI status/error bits on VLT® Encoder Input MCB 102.

### 17-67 Raw Inc. Quad Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the raw incremental counter value in quad counts (4 times pulse count) of an encoder connected to VLT® Encoder Input MCB 102. It can be an incremental encoder or the incremental part of a dual-channel absolute encoder. MCB 102 must be selected as feedback source in parameter 1-02 Flux Motor Feedback Source, parameter 7-00 Speed PID Feedback Source, or parameter 7-90 Position PI Feedback Source.

### 17-68 Raw Abs. Pos. Low

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

This parameter shows the least significant 32 bits of the position value read from an absolute encoder connected to VLT® Encoder Input MCB 102. MCB 102 must be selected as feedback source in parameter 1-02 Flux Motor Feedback Source, parameter 7-00 Speed PID Feedback Source, or parameter 7-90 Position PI Feedback Source.

17-69 Raw Abs. Pos. High

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

This parameter shows the most significant 32 bits of the position value read from an absolute encoder connected to VLT® Encoder Input MCB 102. MCB 102 must be selected as feedback source in parameter 1-02 Flux Motor Feedback Source, parameter 7-00 Speed PID Feedback Source, or parameter 7-90 Position PI Feedback Source.

## 6.18.7 17-7* Position Scaling

Parameters in this group define how the drive scales and handles the position values.

<span id="page-570"></span>

### 17-70 Position Unit

|**Default value:**|[0] pu|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Select the physical unit for showing the position values on the LCP.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|pu|Position unit.|
|[1]|m|Meters.|
|[2]|mm|Millimeters|
|[3]|inc|Increments.|
|[4]|°|Degrees.|
|[5]|rad|Radian.|
|[6]|%|Percent.|
|[7]|qc|Quad count, which is ¼ of an encoder pulse when using<br>quadrature encoder signal.|

### 17-71 Position Unit Scale

|**Default value:**|0|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|False|

Enter the scaling factor for the position values. The scaling function multiplies the readout values by 10<sup>x</sup> , where x is the value of this parameter. For example, if x = 2, the value 5 is shown as 500. The elements of the array are:

- Index 0 is the scaling factor for readout and settings of position values in parameters or in a fieldbus. Index 1 contains exceptions.

- Index 1 is the scaling factor for readout of position error (parameter 16-08 Position Error) and for the value of parameter 3-08 On Target Window.

### 17-72 Position Unit Numerator

|**Default value:**|1024|**Parameter type:**|Range, -2147483648 -|
|---|---|---|---|
||||2147483647|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

This parameter is the numerator in the equation which defines the relation between 1 motor revolution and physical movement of machine. Example: Consider a turn table application. The motor makes 10 revolutions when the table makes 1 revolution. The position unit is a degree. For this setup, enter the following values:

- Parameter 17-72 Position Unit Numerator = 360

- Parameter 17-73 Position Unit Denominator = 10

Set the physical unit for position values in parameter 17-70 Position Unit.

<span id="page-571"></span>

### 17-73 Position Unit Denominator

|**Default value:**|1|**Parameter type:**|Range, -2147483648 -|
|---|---|---|---|
||||2147483647|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

See parameter 17-72 Position Unit Numerator.

### 17-74 Position Offset

|**Default value:**|0|**Parameter type:**|Range, -2147483648 -|
|---|---|---|---|
||||2147483647|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

Enter the absolute encoder position offset. Use this parameter to adjust the 0 position of the encoder without physically moving the encoder. Set the physical unit for position values in parameter 17-70 Position Unit.

### 17-75 Position Recovery at Power-up

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available with software version 48.0X or newer.

Select the actual position after power-up when using open loop or incremental encoders.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|The actual position is 0 after power-up.|
|[1]|On|This drive stores the actual position at power-down and uses it as<br>the actual position when powered up.|

### 17-76 Position Axis Mode

|**Default value:**|[0] Linear axis|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Select the axis type for position counting.

<span id="page-572"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Linear axis|The motion is within a position range defined by parameter3-06<br>Minimum Positionand parameter3-07 Maximum Position.|
|[1]|Rotary 0 - Max|Continuous motion, where the position changes between 0 and<br>parameter3-07 Maximum Position. When passing the maximum<br>position, the reading restarts from 0.|
|[2]|Rotary min - max|NOTE:This option is available only with software version 48.20<br>and newer.|
|||Continuous motion, where the position changes between<br>parameter3-06 Minimum Positionand parameter3-07 Maximum<br>Position. When passing the maximum position, the reading<br>restarts from the minimum position.|
|7-77 Position Fe<br>**Default value:**|edback Mode<br>[0] Relative|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>False|

### 17-77 Position Feedback Mode

NOTE: This parameter is only available with software version 48.20.

Select the mode for handling absolute encoders. Select [0] Relative if the application requires tracking the position when the position value exceeds the measuring range of the encoder, for example, when using single-turn encoders for linear motion. Select [1] Absolute if the position values are always within the measuring range of the encoder, for example, when using a laser distance-measuring device.

<span id="page-573"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Relative|The actual position is set to the absolute position read from the<br>encoder at power-up, and then the drive uses only the position<br>changes for calculating the actual position. In this mode, the<br>actual position values are between -2147483648 and 2147483647<br>even when the values exceed the measuring range of the<br>encoder. To save and use the absolute position values outside the<br>measuring range of the encoder after power-down, set parameter<br>17-75 Position Recovery at Power-upto[1] On. The position value<br>is accurate if the encoder does not move by more than half of the<br>encoder measuring range when the drive is powered down.|
|[1]|Absolute|The drive uses the absolute position from the encoder as actual<br>position continuously. In this mode, the actual position values<br>are between 0 and the maximum position of the encoder. The<br>maximum position is determined by the number of bits, for<br>example, the SSI encoder has 25 bits and its maximum value is<br>2<sup>25</sup>= 33554432. Set parameter3-07 Maximum Positionto the<br>maximum value of the encoder scaled according to parameter<br>7-94 Position PI Feedback Scale Numerator, parameter7-95|
|||Position PI Feedback Scale Denominator, parameter17-72<br>Position Unit Numerator, and parameter17-73 Position Unit|
|||Denominator. If the position exceeds the measuring range of the<br>encoder, the absolute position reference is lost. For example, use<br>this option if there is a laser distance-measuring device and there<br>is a risk that some external objects may occasionally interfere with<br>the laser beam. In this case, the absolute positioning will work|
|||correctly when the external disturbance disappears.|

### 17-78 Active Position Counter

|**Default value:**|[0] Counter 0|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

The drive has 4 individual position counters. Only the selected counter is updated. Allows tracking position of up to 4 motors controlled by 1 drive, 1 motor at a time. The active counter can be selected by this parameter in the same setup or by setup change when selecting between motors.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Counter 0|||
|[1]|Counter 1|||
|[2]|Counter 2|||
|[3]<br>7-79 Fieldbus Po|Counter 3<br>s. Vel. Accel. Ref. Type|||
|**Default value:**|[0] DINT|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|

### 17-79 Fieldbus Pos. Vel. Accel. Ref. Type

<span id="page-574"></span>

|**Data type:**|Uint8<br>**Change during operation:**<br>False|
|---|---|
|When parameter <br>tandard 32-bit si<br>**Option**|8-02 Control Word Sourceis set to[35] Option A fast, the fieldbus position, velocity, and acc<br>gned integer, DINT, or a IEEE 754-2008 32-bit floating point, REAL.<br>**Name**<br>**Description**|
|[0]*|DINT<br>Standard 32-bit signed integer.|
|[1]|REAL<br>IEEE 754-2008 32-bit floating point.|

When parameter 8-02 Control Word Source is set to [35] Option A fast, the fieldbus position, velocity, and acceleration can be sent as a standard 32-bit signed integer, DINT, or a IEEE 754-2008 32-bit floating point, REAL.

## 6.18.8 17-8* Position Homing

This parameter group contains parameters for configuring the homing function. The homing function creates a reference in the physical machine.

### 17-80 Homing Function

|**Default value:**|[0] No homing|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select the homing function. The homing function creates a position reference in the physical machine. The selected homing function can be activated with a digital input or a fieldbus bit. Homing is not required when using absolute encoders. All homing functions except [2] Home Sync Function require a start homing signal.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No homing|No homing function. The actual position is 0 after power-up,<br>independent of the physical machine position.|
|[1]|Home position|Actual position is set to the value of parameter17-82 Home<br>Position, index 0.|
|[2]|Home sync function|Homing position is synchronized with the homing sensor<br>according to the setting in parameter17-81 Home Sync Function.<br>Manual homing is done with 1 of the 3 homing-on-sensor<br>functions,[9] Direction with sensor,[10] Forward with sensor, or<br>[11] Reverse with sensor. The direction follows the selection in<br>parameter17-81 Home Sync Function. When home sync in both<br>directions is selected, the direction follows the reversing signal.|
|[3]|Analog input 53|Use the value of analog input 53 as the actual position. The value<br>is scaled according to parameter3-06 Minimum Positionand<br>parameter3-07 Maximum Position.|
|[4]|Analog input 54|Same as[3] Analog input 53, but for analog input 54.|
|[5]|Home latch function|Only latching of the actual position every time the home sensor<br>is detected without executing any homing function. The result is<br>updated in parameter18-25 latched Actual Pos.|

<span id="page-575"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[9]|Direction with sensor|Perform a search for the homing sensor in the direction defined<br>by the forward/reverse signal on a digital input or fieldbus, using<br>the settings in parameter17-83 Homing Speedand parameter<br>17-84 Homing Torque Limit. When the drive detects the homing<br>sensor input (configured in parameter group5-1* Digital Inputs),<br>it sets the actual position to the value of parameter17-82 Home<br>Position, index 0. The drive then switches to the positioning mode<br>with a target defined in parameter17-82 Home Position, index 0 +<br>index 1. If reversing is required for going to the target position, set<br>parameter4-10 Motor Speed Directionto[2] Both directions.|
|[10]|Forward with sensor|Perform a search for the homing sensor in forward direction using<br>the settings in parameter17-83 Homing Speedand parameter<br>17-84 Homing Torque Limit. When the drive detects the homing<br>sensor input (configured in parameter group5-1* Digital Inputs),<br>it sets the actual position to the value of parameter17-82 Home<br>Position, index 0. The drive thparameter en switches to the<br>positioning mode with a target defined in17-82 Home Position,<br>index 0 + index 1. If reversing is required for going to the target<br>position, set parameter4-10 Motor Speed Directionto[2] Both<br>directions.|
|[11]|Reverse with sensor|Same as[10] Forward with sensor, but with the search in the<br>reverse direction. Set parameter4-10 Motor Speed Directionto[1]<br>Counter clockwiseor[2] Both directions.|
|[12]|Forward torque limit|With this option selected, the drive does the following:<br>l<br>Runs forward with the set homing speed (parameter17-83<br>Homing Speed).<br>l<br>When the torque reaches the limit set in parameter17-84<br>Homing Torque Limit, and the speed is lower than the value in<br>parameter3-05 On Reference Window, the actual position is<br>set to the value of parameter17-82 Home Position, index 0.<br>l<br>The drive positions to the target defined in parameter17-82<br>Home Position, index 0 + index 1.<br>Only available in flux closed loop. See also parameter17-85<br>Homing Timeout.|
|[13]|Reverse torque limit|Same as[12] Forward Torque Limitbut in reverse direction. Set<br>parameter4-10 Motor Speed Directionto[1] Counter clockwiseor<br>[2] Both directions. Only available in flux closed loop.|
|[14]|Direction with Z pulse|Same as[9] Direction with Sensorbut with encoder zero pulse as<br>home sensor.|
|[15]|Forward with Z pulse|Same as[10] Forward with Sensorbut with encoder zero pulse as<br>home sensor.|
|[16]|Reverse with Z pulse|Same as[11] Reverse with Sensorbut with encoder zero pulse as<br>home sensor.|
|[17]|Direction with S & Z|Same as[9] Direction with Sensorbut moving to encoder zero<br>pulse after finding the home sensor.|
|[18]|Forward with S & Z|Same as[10] Forward with Sensorbut moving to encoder zero<br>pulse after finding the home sensor.|

![](../_img/p0575-02.png){width=720px}

<span id="page-576"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[19]|Reverse with S & Z|Same as[11] Reverse with Sensorbut moving to encoder zero<br>pulse after finding the home sensor.|
|[20]|Fwd. II with sensor|When on the correct side of the home sensor, performs a search<br>for home sensor in forward direction using the settings in<br>parameter17-83 Homing Speed, and then reverses with 10% of<br>Homing Speed when home sensor is detected. The falling edge of<br>home sensor signal is set to the value defined in parameter17-82<br>Home Position, index 0. When on the wrong side of the home<br>sensor, the positive end limit switch is reached without detecting<br>the home sensor, the drive reverses until home sensor is passed.<br>After the home sensor is detected, the search for home sensor is<br>performed in forward direction, as described.|
|[21]|Rev. II with sensor|When on the correct side of the home sensor, perparameter<br>forms a search for home sensor in the reverse direction using<br>the settings in17-83 Homing Speed, and then moves forward<br>with 10% of Homing Speed when home sensor is detected. The<br>falling edge of home sensor signal is set to the value defined in<br>parameter17-82 Home Position, index 0. When on the wrong<br>side of the home sensor, a negative end limit switch is reached<br>without detecting the home sensor, the drive operates in forward<br>direction until home sensor is passed. After the home sensor is<br>detected, the search for home sensor is performed in reverse, as<br>described.|
|[22]|Home sync II function|NOTE:This option is only available in IMC software version 48.93<br>and newer.<br>The function is the same as in[2] Home sync function, but the<br>manual homing differs. Manual homing is done with 1 of the 2<br>homing II-on-sensor functions,[20] Fwd. II with sensoror[21]<br>Rev. II with sensorwhere the direction follows the selection in<br>parameter17-81 Home Sync. Function. When home sync in both<br>directions is selected, the direction follows the reversing signal.|
|[23]|Fwd. only with sensor|NOTE:This option is only available in IMC software version 48.96<br>or newer.<br>For rotary mode only running in 1 direction. Perform home sensor<br>search in forward direction with set homing speed. When home<br>sensor is found, movement continues in the same direction with<br>10% of homing speed. At the same time, the actual position is<br>set to the home position at the falling edge of the home sensor.<br>Moving back can be avoided by setting a home offset.|
|[24]|Rev. only with sensor|NOTE:This option is only available in IMC software version 48.96<br>or newer.|
|||This works as in[23] Fwd. only with sensor, but in reverse<br>direction.|

<span id="page-577"></span>

### 17-81 Home Sync Function

|**Default value:**|[0] 1st time after power|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select the trigger for the homing synchronization function. Only active when [2] Home Sync Function is selected in parameter 17-80 Homing Function. The homing synchronization function sets the actual position to the value of parameter 17-82 Home Position:

- Index 0 if the homing sensor is approached in the forward direction.

- Index 1 if the homing sensor is approached in the reverse direction.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|1st time after power|After power-up, the 1st detection of the homing sensor triggers<br>the function.|
|[1]|1st t. aft.pow. forward|After power-up, the 1st detection of the homing sensor in the<br>forward direction triggers the function.|
|[2]|1st t. aft.pow. reverse|After power-up, the 1st detection of the homing sensor in the<br>reverse direction triggers the function.|
|[3]|1st time after start|After start, the 1st detection of the homing sensor triggers the<br>function.|
|[4]|1st t. aft.str. forward|After start, the 1st detection of the homing sensor in the forward<br>direction triggers the function.|
|[5]|1st t. aft.str. reverse|After start, the 1st detection of the homing sensor in the reverse<br>direction triggers the function.|
|[6]|Every time|Every detection of the homing sensor triggers the function.|
|[7]|Every time forward|Every detection of the homing sensor in the forward direction<br>triggers the function.|
|[8]|Every time reverse|Every detection of the homing sensor in the reverse direction<br>triggers the function.|

### 17-82 Home Position

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Set the homing position in position units defined in parameter group 17-7* Position Scaling. This is an array parameter with 2 elements. Indices in this parameter have a different meaning in the following situations:

- If parameter 17-80 Homing Function is set to options [10]–[13], index 0 of this parameter defines the actual home position and index 1 is used as the homing offset, which defines where to stop.

<span id="page-578"></span>

- If parameter 17-80 Homing Function is set to [2] Home Sync Function, and parameter 17-81 Home Sync Function is set to [0] 1st time after power, [3] 1st time after start, or [6] Every time, then indices have the following meaning:

   - ¢ Index 0 is the homing position when the homing sensor is approached in the forward direction.

   - ¢ Index 1 is the homing position when the homing sensor is approached in the reverse direction.

### 17-83 Homing Speed

|**Default value:**|150 RPM|**Parameter type:**|Range,m -32000 - 32000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int16|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Enter the speed for the homing functions (parameter 17-80 Homing Function, options [10]–[13]).

### 17-84 Homing Torque Limit

|**Default value:**|160%|**Parameter type:**|Range, 0 - 500%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Enter the torque limit for the homing functions (parameter 17-80 Homing Function, options [10]–[13]).

### 17-85 Homing Timeout

|**Default value:**|60.0 s|**Parameter type:**|Range, -0.1 - 6000.0 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Enter the timeout for the homing functions (parameter 17-80 Homing Function, options [10]–[13]). If the drive does not detect the homing sensor or does not reach the torque limit within the timeout time, it aborts the homing process and trips.

### 17-86 Homing Flag Behavior

|**Default value:**|[0] Clear at power-up|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X and newer.

Select when the Homing OK signal is cleared.

<span id="page-579"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Clear at power-up|_Homing Ok_is cleared at power-up and a new homing is needed<br>for subsequent positioning operations. The option is a typical<br>selection when using an incremental encoder and the position<br>tracking is lost at power-down only.|
|[1]|Clear at coast|_Homing Ok_is cleared at every motor coast and a new homing is<br>needed. The option is a typical selection for sensorless control as<br>position tracking is lost when the motor is coasted.|
|[2]|Clear at coast running|_Homing Ok_is cleared at motor coast only while motor is running<br>and a new homing is needed. The option is a typical selection for<br>sensorless control with a mechanical brake holding the position at<br>stand still.|
|[3]|Clear at homing only|_Homing Ok_is only cleared at new start of the selected homing<br>function. The option is a typical selection for absolute encoders.<br>After completing the selected homing function, parameter17-74<br>Position Offsetis automatically set to the offset calculated by:<br>Parameter17-74 Position Offset= (Parameter17-82.0 Home<br>Position) - (Position value read from encoder). Start a new homing<br>to recalculate parameter17-74 Position Offset, for example, after<br>replacing the encoder.|
|[4]|Clear at coast running or homing|NOTE:This option is only available in IMC software version 48.98<br>or newer.<br>Combines[2] Clear at coast runningand[3] Clear at homing only.<br>Homing OK is cleared when coasting while running and when<br>starting a new homing. This is a typical selection for sensorless<br>control with mechanical holding brake and using parameter17-75<br>Position Recovery at Power-upto store the actual position at<br>power-down.|

### 17-87 Homing Activation

|**Default value:**|[0] Manual|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X.

Activation manner of drive homing and master homing. Master homing can be activated by a _Set Master Home_ signal or the _Start Homing_ signal by selecting options [2] Manual and Master and [3] Auto and Master.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Manual|Activates homing function selected in parameter17-80 Homing<br>Functionusing the_Start Homing_signal.|
|[1]|Auto|Homing function selected in parameter17-80 Homing Function<br>is activated automatically when the_Homing OK_signal is low and<br>start signal is applied.|

![](../_img/p0579-07.png){width=720px}

<span id="page-580"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Manual and master|Activates homing function selected in parameter17-80 Homing<br>Functionand sets the actual master position as defined in<br>parameter17-88 Master Home Position, using_Start Homing_signal.|
|[3]<br>7-88 Master Ho|Auto and master<br>me Position|Homing function selected in parameter17-80 Homing Function<br>is activated automatically when the_Homing OK_signal is low and<br>start signal is applied. The actual master position is set as defined<br>in parameter17-88 Master Home Position.|
|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**<br>Range, -2147483648<br>- 2147483647|
|||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**<br>0|
|**Data type:**|Int32|**Change during operation:**<br>True|

### 17-88 Master Home Position

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X.

Set the master home position in position units which are used by master homing function.

## 6.18.9 17-9* Position Configuration

### 17-90 Absolute Position Mode

|**Default value:**|[0] Standard|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select the behavior when executing consecutive absolute positioning commands.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Standard|When the drive receives a new absolute positioning command<br>while the previous command is still in progress, it executes the<br>new positioning command immediately without completing the<br>previous positioning.|
|[1]|Buffered|When the drive receives a new absolute positioning command<br>while the previous positioning command is still in progress, it<br>completes the previous command and then executes the new<br>positioning command. Only 1 positioning command can be<br>buffered at a time.|

### 17-91 Relative Position Mode

|**Default value:**<br>[0] Target position|**Parameter type:**<br>Option|
|---|---|

<span id="page-581"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X.

Select which reference to use for relative positioning commands.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Target position|The drive uses the latest target position as reference for the new<br>positioning command. The drive executes the new positioning<br>command immediately without completing the previous<br>positioning. The new target is calculated with the formula: New<br>target = previous target + position reference.|
|[1]|Buffered target pos.|The drive uses the latest target position as reference for the new<br>positioning command. The drive executes the new positioning<br>command when it completes the previous command. Only 1<br>positioning command can be buffered at a time.|
|[2]|Commanded position|The drive uses the commanded position as reference for the new<br>positioning command. The drive executes the new positioning<br>command immediately without completing the previous<br>positioning. The new target is calculated with the formula: New<br>target = commanded position + position reference.|
|[3]|Actual position|The drive uses the actual position as reference for the new<br>positioning command. The drive executes the new positioning<br>command immediately without completing the previous<br>positioning. The new target is calculated with the formula: New<br>target = actual position + position reference.|

### 17-92 Position Control Selection

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

This parameter allows to select the position control mode without using a digital input signal or a fieldbus bit.

<span id="page-582"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|Use a digital input signal or a fieldbus bit to activate the enable-<br>reference mode and the relative position mode.|
|[1]|Relative position|This option selects the relative position mode permanently. All<br>positioning commands are considered to be relative. Toggling<br>option[113] Enable Referenceon a digital input or the enable<br>reference fieldbus bit triggers relative positioning.|
|[2]|Enable reference|This option selects the enable-reference mode permanently. Any<br>new position reference triggers an absolute positioning command<br>with the selected position reference as target. This option cannot<br>be used with relative positioning.|
|7-93 Master Offs<br>**Default value:**|et Selection<br>[0] Absolute enabled|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>False|

### 17-93 Master Offset Selection

NOTE: This parameter is only available in FC 302 with IMC software version 48.1X.

Select the behavior of the master offset in synchronization mode.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Absolute enabled|The drive adds the master offset (parameter3-26 Master Offset)<br>to the position at synchronization start. The offset command is<br>executed at every new synchronization start.|
|[1]|Absolute|The drive adds the master offset (parameter3-26 Master Offset)<br>to the position at synchronization start. The offset command is<br>executed with every enable master offset signal.|
|[2]|Relative|The drive adds the master offset (parameter3-26 Master Offset)<br>to the actual synchronization position with every enable master<br>offset signal.|
|[3]|Selection|The master offset (parameter3-26 Master Offset) is relative or<br>absolute depending on the relative position signal on a digital<br>input or the fieldbus bit.|
|[4]|Relative home sensor|The master offset (parameter3-26 Master Offset) is relative to the<br>home sensor signal. The offset command is executed with the<br>next home sensor signal when the enable master offset signal is<br>active.|
|[5]|Relative touch sensor|The master offset (parameter3-26 Master Offset) is relative to the<br>touch sensor signal. The offset command is executed with the<br>next touch sensor signal when the enable master offset signal is<br>active.|

### 17-94 Rotary Absolute Direction

|**Default value:**|[0] Shortest|**Parameter type:**<br>Option|
|---|---|---|

<span id="page-583"></span>

|**Setup:**|All setups|**Converison index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X.

Select the rotation direction for the absolute position mode when parameter 17-76 Position Axis Mode is set to [1] Rotary Axis. To use this parameter, set parameter 4-10 Motor Speed Direction to [2] Both directions.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Shortest|The drive selects the rotation direction that provides the shortest<br>route to the target position.|
|[1]|Forward|Move to the target position in the forward direction.|
|[2]|Reverse|Move to the target position in the reverse direction.|
|[3]|Direction|The forward/reverse signal on a digital input or fieldbus|
|||determines the rotation direction.|

### 17-95 Offset Execution Distance

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.9X.

With the dynamic offset feature, it is possible to distribute execution of relative master offset and marker correction while synchronizing over a specific distance instead of using Ramp 1 (parameter group 3-4* Ramp 1) and parameter 3-28 Master Offset Speed Ref. With this feature, an offset execution profile is calculated based on:

- Offset execution distance

- Parameter 4-24 Max Speed

- Actual master speed

- Parameter 7-99 Min Ramp Time

The offset execution distance can be related to the distance traveled by the master or the follower, selected in parameter 17-96 Execution Distance Relation. The execution distance relation is automatically extended if required due to speed/ramp limitation. This situation can be signaled in the fieldbus status word by selecting [22] Execution distance extended in parameter 8-13 Configurable Status Word STW.

### 17-96 Execution Distance Relation

|**Default value:**|[0] Master related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-584"></span>

Select whether the value set in parameter 17-95 Offset Execution Distance is related to the distance traveled by the master or by the follower.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Master related|Offset execution is distributed over the offset execution distance<br>traveled by the master.|
|[1]|Follower related|Offset execution is distributed over the offset execution distance<br>traveled by the follower.|

17-97 Number of CAM Cycles

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.96 and newer.

Set the number of CAM cycles which is executed by the Activate CAM cycles signal on a digital input or fieldbus control word bit.

### 17-98 CAM Cycles Start Delay

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.96 and newer.

Set a delay in absolute position units for the Activate CAM cycles signal.
