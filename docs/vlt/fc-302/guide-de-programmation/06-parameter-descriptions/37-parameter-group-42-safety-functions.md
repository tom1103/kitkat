# 6.37 Parameter Group 42- Safety Functions

## 6.37.1 Introduction to Safety Functions

The parameters in this parameter group are available when a safety option is installed in the drive. For information about the safetyrelated parameters, see the installation guides for the safety options:

- VLT® Safety Option MCB 150/151 Installation Guide

- VLT® Safety Option MCB 152 Installation Guide

## 6.37.2 42-0* Speed Performance

#### 42-00 Speed Deviation Timer

|**Default value:**|10 ms|**Parameter type:**|Range, 10 - 5000 ms|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|False|

Enter the time for which a speed deviation above 120 RPM between estimated and measured speed is allowed.

<span id="page-717"></span>

#### 42-01 Fast Ramp

|**Default value:**|[0] No|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|No|||
|[1]|Yes|||

## 6.37.3 42-1* Speed Monitoring

#### 42-10 Measured Speed Source

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]|None|||
|[1]|Safe option|||

#### 42-11 Encoder Resolution

|**Default value:**|1024|**Parameter type:**|Range, 1 - configuration<br>dependent|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Encoder or proximity switch resolution of the encoder connected to the MCB 150 TTL and MCB 151 HTL.

#### 42-12 Encoder Direction

|**Default value:**|[0] Clockwise|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|Clockwise|||
|[1]|Counterclockwise|||

#### 42-13 Gear Ratio

|**Default value:**|1|**Parameter type:**|Range, 0.0001 - 1000.0000|
|---|---|---|---|
|**Setup:**|1 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

![](../_img/p0717-13.png){width=720px}

<span id="page-718"></span>

NOTE: Only use this parameter when the drive is gear-mounted.

Set the ratio between motor speed and encoder speed.

#### 42-14 Feedback Type

|**Default value:**|[0] With direction info|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|With direction info|||
|[1]|Without direction info|||

#### 42-15 Feedback Filter

|**Default value:**|200 Hz|**Parameter type:**|Range, 0.01 - 200 Hz|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Frequency of the feedback filter. The default value is 200 Hz (off) if the encoder resolution is higher than 150 PPR. A filter value of 200 Hz is selected, meaning the filter is off. The use of filters depends on the given encoder resolution, gear ratio, and feedback type.

#### 42-16 Mounting Type

|**Default value:**|[0] Motor shaft mounted|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|Motor shaft mounted|||
|[1]|Application mounted|||
|[2]|Sensorless|||

#### 42-17 Tolerance Error

|**Default value:**|120 RPM|**Parameter type:**|Range, 1|- 600 RPM|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|False||

Enter the maximum allowed difference between the speed measured by the encoder and the speed estimated by the drive.

#### 42-18 Zero Speed Timer

|**Default value:**|8760 h|**Parameter type:**|Range,|0 - 10000 h|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|74||

![](../_img/p0718-15.png){width=701px}

<span id="page-719"></span>

|**Data type:**<br>Uint16|**Change during operation:**|False|
|---|---|---|

Time period where the option is allowed to be below 120 RPM when SLS is active before STO is activated.

#### 42-19 Zero Speed Limit

|**Default value:**|120 RPM|**Parameter type:**|Range, 1|- 600 RPM|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|False||

Enter the zero-speed limit. If SLS is active, and if the motor speed is lower than this limit, parameter 42-18 Zero Speed Timer is activated.

## 6.37.4 42-2* Safe Input

#### 42-20 Safe Function

|**Default value:**|–|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Enable any of the safety options or disable safety option for the digital safe inputs.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|STO||
|[1]|SS1-a||
|[2]|SS1-b||
|[3]|SLS-a||
|[4]|SLS-b||
|[5]|Disable||
|[8]|SO mon||

#### 42-21 Type

|**Default value:**|[0] NCNC|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|NCNC|||
|[1]|Antivalent|||
|[2]|NC|||
|[3]|NO|||

#### 42-22 Discrepancy Time

|**Default value:**<br>10 ms|**Parameter type:**<br>Array [2]|
|---|---|

<span id="page-720"></span>

|**Setup:**|All setups|**Conversion index:**|-3|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|False|

An adjustable filter time prevents faults caused by temporary discrepancy.

#### 42-23 Stable Signal Time

|**Default value:**|10 ms|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|False|

An adjustable signal filter in the safety option suppresses temporary signal changes using test pulse pattern.

#### 42-24 Restart Behaviour

|**Default value:**|[0] Manual|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|Manual|||
|[1]|Automatic|||

## 6.37.5 42-3* General

#### 42-30 External Failure Reaction

|**Default value:**|[0] STO|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|STO|||
|[1]|SS1-a|||
|[2]|SS1-b|||

42-31 Reset Source

|**Default value:**|[0] Drive reset|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

<span id="page-721"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Drive reset||
|[1]|Drive safe reset||
|[2]|Safe option DI2_A||

#### 42-33 Parameter Set Name

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 8|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[8]|**Change during operation:**|False|

Name of the safe parameter set. It is recommended to enter text with characters to avoid bad customization data error.

#### 42-35 S-CRC Value

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the S-CRC value of all safety parameters. This parameter is the unique identifier of the safety configuration.

#### 42-36 Level 1 Password

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 8|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[8]|**Change during operation:**|False|

Enter the level 1 password. This password protects the safety configuration set.

#### 42-37 Level 1 Password Buffer

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 8|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[8]|**Change during operation:**|False|

Customization via bus. Write the level 1 password that protects the safety configuration set.

## 6.37.6 42-4* SS1

#### 42-40 Type

|**Default value:**|[0] Delay|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Use this parameter to select the type of SS1 safety function.

<span id="page-722"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Delay|||
|[1]|Ramp (slope)|||
|[2]<br>2-41 Ramp Profile|Ramp (time)|||
|**Default value:**|[0] Linear|**Parameter type:**|Option, Array [2]|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|Linear|||
|[2]|S-ramp const time|||

#### 42-41 Ramp Profile

#### 42-42 Delay Time

|**Default value:**|1 s|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Configure the time during which STO must be activated.

#### 42-43 Delta T

|**Default value:**|2%|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

T subtracts from the time in parameter 42-42 Delay Time to get the motor to stop before the timer expires.

#### 42-44 Deceleration Rate

|**Default value:**|1500/s|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Deceleration rate for the SS1 slope-based ramp type.

#### 42-45 Delta V

|**Default value:**|120 RPM|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|False|

Tolerance between calculated and actual speed that the safety option allows.

<span id="page-723"></span>

#### 42-46 Zero Speed

|**Default value:**|10 RPM|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|False|

When this speed is reached, the safety option activates the STO.

#### 42-47 Ramp Time

|**Default value:**|1 s|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

The time it takes to ramp down to 0 RPM.

#### 42-48 S-ramp Ratio at Decel. Start

|**Default value:**|50%|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

The proportion of the total ramp-down time (parameter 42-42 Delay Time) where the deceleration torque increases. The larger the percentage value, the greater the jerk compensation achieved, and thus the lower the torque jerks in the application.

#### 42-49 S-ramp Ratio at Decel. End

|**Default value:**|50%|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

The proportion of the total ramp-down time (parameter 42-42 Delay Time) where the deceleration torque decreases. The larger the percentage value, the greater the jerk compensation achieved, and thus the lower the torque jerks in the application.

## 6.37.7 42-5* SLS

#### 42-50 Cut Off Speed

|**Default value:**|270 RPM|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|False|

Speed at which the fail-safe reaction gets activated. This should be the value of parameter 42-51 Speed Limits plus a tolerance.

#### 42-51 Speed Limit

|**Default value:**|150 RPM|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|False|

![](../_img/p0723-19.png){width=720px}

<span id="page-724"></span>

Maximum speed allowed when the SLS function is active.

#### 42-52 Fail Safe Reaction

|**Default value:**|[0] STO|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|STO|||
|[1]|SS1-a|||
|[2]<br>2-53 Start Ramp|SS1-b|||
|**Default value:**|[0] No|**Parameter type:**|Option, Array [2]|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|No|||
|[1]|Yes|||

#### 42-53 Start Ramp

#### 42-54 Ramp Down Time

|**Default value:**|1 s|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Ramp-down time for the start ramp.

## 6.37.8 42-6* Safe Fieldbus

#### 42-60 Telegram Selection

|**Default value:**|[0] None<br>**Parameter type:**|Option|
|---|---|---|
|**Setup:**|1 setup<br>**Conversion index:**|–|
|**Data type:**<br>elect the fieldbus t|Uint8<br>**Change during operation:**<br>ype and a telegram configuration for the VLT® Safety Option MCB 15x.|False|
|**Option**|**Name**<br>**Description**||
|[0]*|None||
|[1]|PROFIsafe Std. Tel. 30||

Select the fieldbus type and a telegram configuration for the VLT® Safety Option MCB 15x.

<span id="page-725"></span>

#### 42-61 Destination Address

|**Default value:**|1|**Parameter type:**|Range, 1|- 65535|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|||
|**Data type:**|Uint16|**Change during operation:**|False||

Enter the safe destination address within the safe network.

## 6.37.9 42-7* SMS

#### 42-70 Activation

|**Default value:**|[0] Inactive|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|Inactive|||
|[1]|Active|||

#### 42-71 Cut Off Speed

|**Default value:**|1500 RPM|**Parameter type:**|Range, 120 - 20000 RPM|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|False|

Maximum allowed speed.

## 6.37.10 42-8* Status

#### 42-80 Safe Option Status

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the safety option status word as a hexadecimal value.

#### 42-81 Safe Option Status 2

|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the safety option status word 2 as a hexadecimal value. For example, it contains DI1, DI2, and blank initial state status.

#### 42-82 Safe Control Word

|**Default value:**<br>0|**Parameter type:**<br>Readout|
|---|---|

<span id="page-726"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**<br>iew the safe contr<br>2-83 Safe Status|Uint32<br>ol word as a hexadecimal value.<br>Word|**Change during operation:**|True|
|**Default value:**|0|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

View the safe control word as a hexadecimal value.

#### 42-83 Safe Status Word

View the safe status word as a hexadecimal value.

#### 42-85 Active Safe Func.

|**Default value:**|[10] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|UInt8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|STO|||
|[1]|SS1-a|||
|[2]|SS1-b|||
|[3]|SLS-a|||
|[4]|SLS-b|||
|[8]|SO Mon|||
|[10]*|None|||

#### 42-86 Safe Option Info

|**Default value:**|0|**Parameter type:**|Range, 0 - 25|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Shows information about the safety option. Can be used on the LCP.

#### 42-87 Time Until Manual Test

|**Default value:**|8761 h|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**||
|**Data type:**|Uint16|**Change during operation:**|True|

View the remaining time in hours until the yearly test must be done.

- [0] indicates PUST warning.

- [1] indicates speed suspension warning.

- [2] indicates DI1 offline test required.

<span id="page-727"></span>

- [3] indicates DI2 offline test required.

#### 42-88 Supported Customization File Version

|**Default value:**|Size related|**Parameter type:**|Array [3]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the maximum supported configuration file version (CfgFileVers).

- [0] - the maximum version supported by the safe system (drive with the safety option).

- [1] - the maximum version supported by the safety option.

- [2] - the maximum version supported by the control card.

#### 42-89 Customization File Version

|**Default value:**|Size related|**Parameter type:**|Range, 0.00 - 99.99|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Stores the customization file version.

## 6.37.11 42-9* Special

#### 42-90 Restart the Safe Option

|**Default value:**|[0] No|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Select [1] Yes to restart the VLT® Safety Option MCB 15x without power cycling the drive.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No||
|[1]|Yes||
