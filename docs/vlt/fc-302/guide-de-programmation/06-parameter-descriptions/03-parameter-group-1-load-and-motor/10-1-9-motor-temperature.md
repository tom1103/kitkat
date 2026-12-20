# 6.3.10 1-9* Motor Temperature

NOTE:

The following parameters are only available in FC 302:

- Parameter 1-94 ATEX ETR Cur.Lim.Speed Reduction

- Parameter 1-95 Thermistor Sensor Type

- Parameter 1-96 Thermistor Sensor Resource

- Parameter 1-98 ATEX ETR Interpol. Points Freq.

- Parameter 1-99 ATEX ETR Interpol. Points Current

### 1-90 Motor Thermal Protection

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: If [20] ATEX ETR is selected, set parameter 4-18 Current Limit to 150%.

Motor thermal protection can be implemented using a range of techniques:

- Via a PTC sensor in the motor windings connected to 1 of the analog or digital inputs (parameter 1-93 Thermistor Resource). See the _chapter PTC Thermistor Connection_ .

- Via a KTY sensor in the motor winding connected to an analog input (parameter 1-96 Thermistor Sensor Resource). See the _chapter KTY Sensor Connection_ .

- Via calculation (ETR = Electronic Thermal Relay) of the thermal load, based on the actual load and time. The calculated thermal load is compared with the rated motor current IM,N and the rated motor frequency fM,N. See the _chapter ETR_ .

- Via a mechanical thermal switch (Klixon type). See the _chapter Klixon_ .

For the North American market: The ETR functions provide class 20 motor overload protection in accordance with NEC.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No protection|Continuously overloaded motor when no warning or trip of the<br>drive is required.|
|[1]|Thermistor warning|Activates a warning when the connected thermistor or KTY sensor<br>in the motor reacts in the event of motor overtemperature.|
|[2]|Thermistor trip|Stops (trips) the drive when connected thermistor or KTY sensor<br>in the motor reacts in the event of motor overtemperature. The<br>thermistor cutout value must be more than 3  Ω. Integrate a<br>thermistor (PTC sensor) in the motor for winding protection.|
|[3]|ETR warning 1|Calculates the load when setup 1 is active and activates a warning<br>on the display when the motor is overloaded. Program a warning<br>signal via 1 of the digital outputs.|

<span id="page-120"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[4]|ETR trip 1|Calculates the load when set-up 1 is active and stops (trips) the<br>drive when the motor is overloaded. Program a warning signal<br>via 1 of the digital outputs. The signal appears in the event of a<br>warning and if the drive trips (thermal warning).||
|[5]|ETR warning 2|Same as [3] ETR warning 1 , but for setup 2.||
|[6]|ETR trip 2|Same as [4] ETR trip 1 , but for setup 2.||
|[7]|ETR warning 3|Same as [3] ETR warning 1 , but for setup 3.||
|[8]|ETR trip 3|Same as [4] ETR trip 1 , but for setup 3.||
|[9]|ETR warning 4|Same as [3] ETR warning 1 , but for setup 4.||
|[10]|ETR trip 4|Same as [4] ETR trip 1 , but for setup 4.||
|[20]|ATEX ETR|Activates the thermal monitoring function for Ex-e motors for<br>ATEX. Enables parameter 1-94 ATEX ETR cur.lim. speed reduction ,<br>parameter 1-98 ATEX ETR interpol. points freq. , and parameter<br>1-99 ATEX ETR interpol points current .||
|[21]|Advanced ETR|||

### 1-91 Motor External Fan

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|No|No external fan is required, that is the motor is derated at low<br>speed.||
|[1]|Yes|Applies an external motor fan (external ventilation), so no<br>derating of the motor is required at low speed. The upper curve<br>in the illustration below (f out = 1 x f M,N ) is followed if the motor<br>current is lower than nominal motor current (see parameter 1-24<br>Motor Current ). If the motor current exceeds nominal current, the<br>operation time still decreases as if no fan was installed.||

<span id="page-121"></span>

![](../../_img/p0121-01.png){width=682px}

**Figure 40: ETR Profile**

### 1-93 Thermistor Resource

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Set digital input to [0] PNP - Active at 24 V in parameter 5-00 Digital I/O Mode.

NOTE: When using VLT® PTC Thermistor Card MCB 112 always select [0] None.

Select the input to which the thermistor (PTC sensor) should be connected. An analog input option [1] Analog Input 53 or [2] Analog Input 54 cannot be selected if the analog input is already in use as a reference source (selected in parameter 3-15 Reference Resource 1, parameter 3-16 Reference Resource 2, or parameter 3-17 Reference Resource 3).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[1]|Analog input 53||
|[2]|Analog input 54||
|[3]|Digital input 18||
|[4]|Digital input 19||
|[5]|Digital input 32||
|[6]|Digital input 33||

### 1-94 ATEX ETR Cur. Lim. Speed Reduction

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-1|

<span id="page-122"></span>

|**Data type:**<br>Uint16|**Change during operation:**<br>True|
|---|---|

Only visible if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR.

### 1-95 Thermistor Sensor Type

|**Default value:**|[0] KTY Sensor 1|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the used type of thermistor sensor.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|KTY sensor 1|1 kΩ at 100 °C (212 °F).|
|[1]|KTY sensor 2|1 kΩ at 25 °C (77 °F).|
|[2]|KTY sensor 3|2 kΩ at 25 °C (77 °F).|
|[3]|Pt1000|1 kΩ at 0 °C (32 °F).|
|[4]|Ni1000 (6178 ppm/K)|1 kΩ at 0 °C (32 °F).|
|[5]|Ni1000-LG (TC5)|Examples:|
|||l<br>Siemens LG-Ni1000<br>l<br>Tasseron RTD Ni1000-TC5 1000 Ohm|

### 1-96 Thermistor Sensor Resource

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select analog input terminal 54 to be used for connection of KTY/Pt1000/Ni1000 thermistor sensor. Terminal 54 cannot be selected as thermistor source if otherwise used as reference (see parameter 3-15 Reference Resource 1 to parameter 3-17 Reference Resource 3).

NOTE: Connection of thermistor sensor between terminals 54 and 55 (GND).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[2]|Analog input 54||

### 1-97 Thermistor Threshold Level

|**Default value:**|80 °C|**Parameter type:**|Range, -40...220 °C|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|100|
|**Data type:**|Int16|**Change during operation:**|True|

Select the thermistor sensor threshold level for motor thermal protection.

<span id="page-123"></span>

### 1-98 ATEX ETR Interpol. Points Freq.

|**Default value:**|Size related|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Only visible if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR.

Enter the 4 frequency points [Hz] from the motor nameplate into this array.

NOTE: All frequency/current limit points from the motor nameplate or motor datasheet must be programmed.

![](../../_img/p0123-06.png){width=682px}

**Figure 41: Example of ATEX ETR Thermal Limitation Curve**

### 1-99 ATEX ETR Interpol. Points Current

|**Default value:**|Size related|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Definition of the thermal limitation curve. For example, see parameter 1-98 ATEX ETR Interpol. Points Freq.

Interpolation points

x-axis: fm [Hz] y-axis: Im/Im,nx 100 [%]

**Table 17: Interpolation Points**

|**Parameter**1-98 ATEX ETR Interpol. Points Freq.|**Parameter**1-99 ATEX ETR Interpol. Points Current|
|---|---|
|[0]=5 Hz|[0]=40%|
|[1]=15 Hz|[1]=80%|
|[2]=25 Hz|[2]=100%|
|[3]=50 Hz|[3]=100%|

<span id="page-124"></span>

Use the 4 current points [A] from the motor nameplate. Calculate the values as a percentage of nominal motor current, Im/Im,n x 100 [%], and enter the values into the array. All operating points underneath the curve are allowed continuously. Above the line, however, these points are only allowed for a limited time calculated as a function of the overload. When machine current is greater than 1.5 times the rated current, shutdown is immediate.

NOTE: All frequency/current limit points from the motor nameplate of motor datasheet must be programmed.

## 6.3.10.1 Connections Related to Motor Temperature Control

### 6.3.10.1.1 PTC Thermistor Connection

![](../../_img/p0124-05.png){width=682px}

**Figure 42: PTC Profile**

Using a digital input and 10 V as supply: Example: The drive trips when the motor temperature is too high. Parameter setup:

- Set parameter 1-90 Motor Thermal Protectionto [2] Thermistor Trip.

![](../../_img/p0124-09.png){width=682px}

**Figure 43: PTC Thermistor Connection - Digital Input**

Using an analog input and 10 V as supply: Example: The drive trips when the motor temperature is too high.

<span id="page-125"></span>

Parameter setup:

- Set parameter 1-90 Motor Thermal Protectionto [2] Thermistor Trip.

- Set parameter 1-93 Thermistor Source to [2] Analog Input 54.

![](../../_img/p0125-04.png){width=682px}

**Figure 44: PTC Thermistor Connection - Analog Input**

**Table 18: Threshold Cutout Values**

|**Input digital/analog**|**Supply voltage**|**Threshold cutout values**|
|---|---|---|
|Digital|10 V|<800 Ω⇨2.7 kΩ|
|Analog|10 V|<3.0 kΩ⇨3.0 kΩ|

NOTE: Check that the selected supply voltage follows the specification of the used thermistor element.

### 6.3.10.1.2 KTY Sensor Connection

NOTE: KTY sensor connection is only available in FC 302.

KTY sensors are used especially in permanent magnet servo motors (PM motors) for dynamic adjusting of motor parameters such as stator resistance (parameter 1-30 Stator Resistance (Rs)) for PM motors and also rotor resistance (parameter 1-31 Rotor Resistance (Rr)) for induction motors, depending on winding temperature. The calculation is:

Rs = Rs20 °Cx(1+αcuxΔT) where αcu=0.00393.

KTY sensors can be used for motor overload protection (parameter 1-97 KTY Threshold Level). FC 302 can handle 3 types of KTY sensors defined in parameter 1-95 KTY Sensor Type. The actual sensor temperature can be read out from parameter 16-19 KTY Sensor Temperature.

<span id="page-126"></span>

![](../../_img/p0126-01.png){width=682px}

**Figure 45: KTY Type Selection**

KTY Sensor 1: 1 kΩ at 100 °C (212 °F), for example, Philips KTY 84-1.

KTY Sensor 2: 1 kΩ at 25 °C (77 °F), for example, Philips KTY 83-1.

KTY Sensor 3: 2 kΩ at 25 °C (77 °F), for example, Philips KTY-10.

NOTE: If the temperature of the motor is used through a thermistor or KTY sensor, the PELV is not complied with if there are short circuits between motor windings and the sensor. To comply with PELV, put extra isolation on the sensor.

### 6.3.10.1.3 ETR

The calculations estimate the need for a lower load at lower speed due to less cooling from the fan incorporated in the motor.

![](../../_img/p0126-09.png){width=682px}

**Figure 46: ETR Profile**

### 6.3.10.1.4 ATEX ETR

The VLT® PTC Thermistor Card MCB 112 offers ATEX-approved monitoring of motor temperature. Alternatively, an external ATEXapproved PTC protection device can be used.

<span id="page-127"></span>

NOTE: Only use ATEX Ex-e-approved motors for this function. See motor nameplate, approval certificate, datasheet, or contact motor supplier.

When controlling an Ex-e motor with increased safety, it is important to ensure certain limitations. The parameters that must be programmed are presented in <u>Table 19.</u>

**Table 19: Parameters**

|**Function**|**Setting**|
|---|---|
|Parameter1-90 Motor Thermal Protection|[20] ATEX ETR|
|Parameter1-94 ATEX ETR cur.lim. speed reduction|20%|
|Parameter1-98 ATEX ETR interpol. points freq.|Motor nameplate.|
|Parameter1-99 ATEX ETR interpol points current||
|Parameter1-23 Motor Frequency|Enter the same value as for parameter4-19 Max Output<br>Frequency.|
|Parameter4-19 Max Output Frequency|Motor nameplate, possibly reduced for long motor cables, sine-<br>wave filter, or reduced supply voltage.|
|Parameter4-18 Current Limit|Forced to 150% by 1-90 [20]|
|Parameter5-15 Terminal 33 Digital Input|[80] PTC Card 1|
|Parameter5-19 Terminal 37 Safe Stop|[4] PTC 1 Alarm|
|Parameter14-01 Switching Frequency|Check that the default value fulfills the requirement from the mo-<br>tor nameplate. If not, use a sine-wave filter.|
|Parameter14-26 Trip Delay at Inverter Fault|0|

NOTE: Compare the minimum switching frequency requirement stated by the motor manufacturer to the minimum switching frequency of the drive, the default value in parameter 14-01 Switching Frequency. If the drive does not meet this requirement, use a sine-wave filter.

### 6.3.10.1.5 Klixon

The Klixon type thermal circuit breaker uses a KLIXON® metal dish. At a predetermined overload, the heat caused by the current through the disc causes a trip.

Using a digital input and 24 V as supply:

Example: The drive trips when the motor temperature is too high.

Parameter setup:

- Set parameter 1-90 Motor Thermal Protection to [2] Thermistor Trip.

- Set parameter 1-93 Thermistor Source to [6] Digital Input.

<span id="page-128"></span>

![](../../_img/p0128-01.png){width=682px}

**Figure 47: Thermistor Connection**
