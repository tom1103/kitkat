# 5.3.11 1-9* Motor Temperature

### 1-90 Motor Thermal Protection

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Motor thermal protection can be implemented using a range of techniques:

- Via a PTC sensor in the motor windings connected to 1 of the analog or digital inputs (parameter 1-93 Thermistor Resource). See <u>5.3.11.1.1 PTC Thermistor Connection.</u>

- Via calculation (ETR = Electronic Thermal Relay) of the thermal load, based on the actual load and time. The calculated thermal load is compared with the rated motor current I M,N and the rated motor frequency f M,N. See 5.3.11.1.2 <u>ETR</u> and 5.3.11.1.3 <u>ATEX ETR.</u>

- Via a mechanical thermal switch (Klixon type). See 5.3.11.1.4 <u>Klixon.</u>

For the North American market: The ETR functions provide class 20 motor overload protection in accordance with NEC.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No protection|Continuously overloaded motor when no warning or trip of the<br>drive is required.|
|[1]|Thermistor warning|Activates a warning when the connected thermistor in the motor<br>reacts if there is a motor overtemperature.|
|[2]|Thermistor trip|Stops (trips) the drive when connected thermistor in the motor<br>reacts if there is a motor overtemperature.|
|[3]|ETR warning 1|Calculates the load when setup 1 is active and activates a warning<br>on the display when the motor is overloaded. Program a warning<br>signal via 1 of the digital outputs.|
|[4]|ETR trip 1|Calculates the load when setup 1 is active and stops (trips) the<br>drive when the motor is overloaded. Program a warning signal<br>via 1 of the digital outputs. The signal appears in the event of a<br>warning and if the drive trips (thermal warning).|
|[5]|ETR warning 2|Same as[3] ETR warning 1, but for setup 2.|
|[6]|ETR trip 2|Same as[4] ETR trip 1but for setup 2.|
|[7]|ETR warning 3|Same as[3] ETR warning 1but for setup 3.|
|[8]|ETR trip 3|Same as[4] ETR trip 1but for setup 3.|
|[9]|ETR warning 4|Same as[3] ETR warning 1but for setup 4.|
|[10]|ETR trip 4|Same as[4] ETR trip 1but for setup 4.|
|[20]|ATEX ETR|Activates the thermal monitoring function for Ex-e motors for<br>ATEX. Enables parameter1-94 ATEX ETR cur.lim. speed reduction,<br>parameter1-98 ATEX ETR interpol. points freq., and parameter<br>1-99 ATEX ETR interpol points current.|
|[21]|Advanced ETR||
|**1-91 Motor Exter**|**nal Fan**||
|**Default value:**|[0] No|**Parameter type:**<br>Option|

<span id="page-110"></span>

|**Setup:**|All setups|**Conversion index:**<br>–||
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**<br>True||
|**Option**|**Name**|**Description**||
|[0]*|No|No external fan is required, that is the mo<br>speed.|tor is derated at low|
|[1]|Yes|Applies an external motor fan (external v<br>derating of the motor is required at low s<br>in the illustration below (fout= 1 x fM,N) is|entilation), so no<br>peed. The upper curve<br>followed if the motor|
|||current is lower than nominal motor curr|ent (see parameter1-24|
|||Motor Current). If the motor current exce<br>operation time still decreases as if no fan|eds nominal current, the<br>was installed.|
|||t [s]|052.13|
|||2000|e75za|
|||1000<br>||
|||600||
|||500||
|||400<br>300||
|||100<br>60<br>200|fOUT = 2 x fM,N(parameter 1-23)<br>fOUT = 1 x fM,N|
|||50|fOUT = 0.2 x f M,N|
|||40||
|||30||
|||20|IM|
|||1.2<br>1.0<br>1.4<br>10<br>1.8<br>1.6<br>2.0|IM,N(parameter 1-24)|

**Figure 38: ETR Profile**

### 1-93 Thermistor Resource

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**NOTE:**Th|is parameter cannot be adjuste|d while the motor is running.||

**NOTE:** Set digital input to [0] PNP - Active at 24 V in parameter 5-00 Digital I/O Mode. **NOTE:** When using VLT® PTC Thermistor Card MCB 112 always always select [0] None.

Select the input to which the thermistor (PTC sensor) should be connected. An analog input option [1] Analog Input 53 or [2] Analog Input 54 cannot be selected if the analog input is already in use as a reference source (selected in parameter 3-15 Reference Resource 1, parameter 3-16 Reference Resource 2, or parameter 3-17 Reference Resource 3).

<span id="page-111"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|None|||
|[1]|Analog input 53|||
|[2]|Analog input 54|||
|[3]|Digital input 18|||
|[4]|Digital input 19|||
|[5]|Digital input 32|||
|[6]<br>**-94 ATEX ETR Cu**|Digital input 33<br>**r. Lim. Speed Reduction**|||
|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|**Setup:**|2 setups|**Conversion index:**|-1|
|**Data type:**<br>nly visible if param<br>**-95 Thermistor**|Uint16<br>eter1-90 Motor Thermal Protectionis s<br>**Sensor Type**|**Change during operation:**<br>et to[20] ATEX ETR.|True|
|**Default value:**|[0] KTY Sensor 1|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 1-94 ATEX ETR Cur. Lim. Speed Reduction

Only visible if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR.

### 1-95 Thermistor Sensor Type

![](../../_img/p0111-05.png){width=362px}

Select the used type of thermistor sensor.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|KTY sensor 1|1 kΩ at 100 °C (212 °F).|
|[1]|KTY sensor 2|1 kΩ at 25 °C (77 °F).|
|[2]|KTY sensor 3|2 kΩ at 25 °C (77 °F).|
|[3]|Pt1000|1 kΩ at 0 °C (32 °F).|
|[4]|Ni1000 (6178 ppm/K)|1 kΩ at 0 °C (32 °F).|
|[5]|Ni1000-LG (TC5)|Examples:|
|||l<br>Siemens LG-Ni1000|
|||l<br>Tasseron RTD Ni1000-TC5 1000 Ohm|

### 1-96 Thermistor Sensor Resource

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select analog input terminal 54 to be used for connection of KTY/Pt1000/Ni1000 thermistor sensor. Terminal 54 cannot be selected as thermistor source if otherwise used as reference (see parameter 3-15 Reference Resource 1 to parameter 3-17 Reference Resource 3).

**NOTE:** Connection of thermistor sensor between terminals 54 and 55 (GND).

<span id="page-112"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|None|||
|[2]|Analog input 54|||
|**1-97 Thermistor T**|**hreshold Level**|||
|**Default value:**|80 °C|**Parameter type:**|Range, -40...220 °C|
|**Setup:**|1 setup|**Conversion index:**|100|
|**Data type:**|Int16|**Change during operation:**|True|

Select the thermistor sensor threshold level for motor thermal protection.

### 1-98 ATEX ETR Interpol. Points Freq.

|**Default value:**|Size related|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Only visible if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR.

Enter the 4 frequency points [Hz] from the motor nameplate into this array.

**NOTE:** All frequency/current limit points from the motor nameplate or motor datasheet must be programmed.

![](../../_img/p0112-08.png){width=703px}

*Figure 39: Example of ATEX ETR Thermal Limitation Curve*

Definition of the thermal limitation curve. For example, see parameter 1-98 ATEX ETR Interpol. Points Freq.

<span id="page-113"></span>

## 5.3.11.1 Connections Related to Motor Temperature Control

### 5.3.11.1.1 PTC Thermistor Connection

![](../../_img/p0113-03.png){width=682px}

**Figure 40: PTC Profile**

Using a digital input and 10 V as supply: Example: The drive trips when the motor temperature is too high. Parameter setup:

- Set parameter 1-90 Motor Thermal Protectionto [2] Thermistor Trip.

- Set parameter 1-93 Thermistor Source to [6] Digital Input.

![](../../_img/p0113-08.png){width=682px}

**Figure 41: PTC Thermistor Connection - Digital Input**

Using an analog input and 10 V as supply: Example: The drive trips when the motor temperature is too high.

Parameter setup:

- Set parameter 1-90 Motor Thermal Protectionto [2] Thermistor Trip.

- Set parameter 1-93 Thermistor Source to [2] Analog Input 54.

<span id="page-114"></span>

![](../../_img/p0114-01.png){width=683px}

**Figure 42: PTC Thermistor Connection - Analog Input**

**Table 18: Threshold Cutout Values**

|**Input digital/analog**|**Supply voltage**|**Threshold cutout values**|
|---|---|---|
|Digital|10 V|<800 Ω⇨2.7 kΩ|
|Analog|10 V|<3.0 kΩ⇨3.0 kΩ|

**NOTE:** Check that the selected supply voltage follows the specification of the used thermistor element.

### 5.3.11.1.2 ETR

The calculations estimate the need for a lower load at lower speed due to less cooling from the fan incorporated in the motor.

![](../../_img/p0114-08.png){width=683px}

**Figure 43: ETR Profile**

### 5.3.11.1.3 ATEX ETR

The VLT® PTC Thermistor Card MCB 112 offers ATEX-approved monitoring of motor temperature. Alternatively, an external ATEXapproved PTC protection device can be used.

**NOTE:** Only use ATEX Ex-e-approved motors for this function. See motor nameplate, approval certificate, datasheet, or contact motor supplier.

<span id="page-115"></span>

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

**NOTE:** Compare the minimum switching frequency requirement stated by the motor manufacturer to the minimum switching frequency of the drive, the default value in parameter 14-01 Switching Frequency. If the drive does not meet this requirement, use a sine-wave filter.

### 5.3.11.1.4 Klixon

The Klixon type thermal circuit breaker uses a KLIXON® metal dish. At a predetermined overload, the heat caused by the current through the disc causes a trip.

Using a digital input and 24 V as supply:

Example: The drive trips when the motor temperature is too high.

Parameter setup:

- Set parameter 1-90 Motor Thermal Protection to [2] Thermistor Trip.

- Set parameter 1-93 Thermistor Source to [6] Digital Input.

![](../../_img/p0115-12.png){width=682px}

**Figure 44: Thermistor Connection**

<span id="page-116"></span>
