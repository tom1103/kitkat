# 5.3.11 1-9* Motor Temperature

### 1-90 Motor Thermal Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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
|**1-91 Motor External Fan**|||
|**Default value:**|[0] No|**Parameter type:**<br>Option|

<span id="page-110"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No</td><td>No external fan is required, that is the motor is derated at low speed.</td></tr>
<tr><td>[1]</td><td>Yes</td><td>Applies an external motor fan (external ventilation), so no derating of the motor is required at low speed. The upper curve in the illustration below (fout = 1 x fM,N) is followed if the motor current is lower than nominal motor current (see parameter 1-24 Motor Current). If the motor current exceeds nominal current, the operation time still decreases as if no fan was installed.<br>2000 t [s] e75za052.13 1000<br>600<br>500<br>400<br>300<br>200<br>fOUT = 2 x f M,N (parameter 1-23) 100<br>60 fOUT = 1 x f M,N<br>50 fOUT = 0.2 x f M,N<br>40<br>30<br>20 IM<br>10<br>1.0 1.2 1.4 1.6 1.8 2.0 IM,N (parameter 1-24) <strong>Figure 38: ETR Profile</strong></td></tr>
</table>
</div>

**Figure 38: ETR Profile**

### 1-93 Thermistor Resource

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|NOTE:This parameter cannot be adjusted while the motor is running.||||

**NOTE:** Set digital input to [0] PNP - Active at 24 V in parameter 5-00 Digital I/O Mode. **NOTE:** When using VLT® PTC Thermistor Card MCB 112 always always select [0] None.

Select the input to which the thermistor (PTC sensor) should be connected. An analog input option [1] Analog Input 53 or [2] Analog Input 54 cannot be selected if the analog input is already in use as a reference source (selected in parameter 3-15 Reference Resource 1, parameter 3-16 Reference Resource 2, or parameter 3-17 Reference Resource 3).

<span id="page-111"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Digital input 18</td><td></td></tr>
<tr><td>[4]</td><td>Digital input 19</td><td></td></tr>
<tr><td>[5]</td><td>Digital input 32</td><td></td></tr>
<tr><td>[6]</td><td>Digital input 33</td><td></td></tr>
</table>
</div>

### 1-94 ATEX ETR Cur. Lim. Speed Reduction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Only visible if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR.

### 1-95 Thermistor Sensor Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] KTY Sensor 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0111-05.png){width=362px}

Select the used type of thermistor sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>KTY sensor 1</td><td>1 kΩ at 100 °C (212 °F).</td></tr>
<tr><td>[1]</td><td>KTY sensor 2</td><td>1 kΩ at 25 °C (77 °F).</td></tr>
<tr><td>[2]</td><td>KTY sensor 3</td><td>2 kΩ at 25 °C (77 °F).</td></tr>
<tr><td>[3]</td><td>Pt1000</td><td>1 kΩ at 0 °C (32 °F).</td></tr>
<tr><td>[4]</td><td>Ni1000 (6178 ppm/K)</td><td>1 kΩ at 0 °C (32 °F).</td></tr>
<tr><td>[5]</td><td>Ni1000-LG (TC5)</td><td>Examples:<br>• Siemens LG-Ni1000<br>• Tasseron RTD Ni1000-TC5 1000 Ohm</td></tr>
</table>
</div>

### 1-96 Thermistor Sensor Resource

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select analog input terminal 54 to be used for connection of KTY/Pt1000/Ni1000 thermistor sensor. Terminal 54 cannot be selected as thermistor source if otherwise used as reference (see parameter 3-15 Reference Resource 1 to parameter 3-17 Reference Resource 3).

**NOTE:** Connection of thermistor sensor between terminals 54 and 55 (GND).

<span id="page-112"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0]* None</td><td></td><td></td></tr>
<tr><td>[2] Analog input 54</td><td></td><td></td></tr>
<tr><td><strong>1-97 Thermistor Threshold Level</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 80 °C</td><td><strong>Parameter type:</strong></td><td>Range, -40...220 °C</td></tr>
<tr><td><strong>Setup:</strong> 1 setup</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong> Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the thermistor sensor threshold level for motor thermal protection.

### 1-98 ATEX ETR Interpol. Points Freq.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Input digital/analog</strong></th><th><strong>Supply voltage</strong></th><th><strong>Threshold cutout values</strong></th></tr>
<tr><td>Digital</td><td>10 V</td><td>&lt;800 Ω⇨2.7 kΩ</td></tr>
<tr><td>Analog</td><td>10 V</td><td>&lt;3.0 kΩ⇨3.0 kΩ</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>Parameter 1-90 Motor Thermal Protection</td><td>[20] ATEX ETR</td></tr>
<tr><td>Parameter 1-94 ATEX ETR cur.lim. speed reduction</td><td>20%</td></tr>
<tr><td>Parameter 1-98 ATEX ETR interpol. points freq.</td><td>Motor nameplate.</td></tr>
<tr><td>Parameter 1-99 ATEX ETR interpol points current</td><td></td></tr>
<tr><td>Parameter 1-23 Motor Frequency</td><td>Enter the same value as for parameter 4-19 Max Output Frequency.</td></tr>
<tr><td>Parameter 4-19 Max Output Frequency</td><td>Motor nameplate, possibly reduced for long motor cables, sine-wave filter, or reduced supply voltage.</td></tr>
<tr><td>Parameter 4-18 Current Limit</td><td>Forced to 150% by 1-90 [20]</td></tr>
<tr><td>Parameter 5-15 Terminal 33 Digital Input</td><td>[80] PTC Card 1</td></tr>
<tr><td>Parameter 5-19 Terminal 37 Safe Stop</td><td>[4] PTC 1 Alarm</td></tr>
<tr><td>Parameter 14-01 Switching Frequency</td><td>Check that the default value fulfills the requirement from the mo-tor nameplate. If not, use a sine-wave filter.</td></tr>
<tr><td>Parameter 14-26 Trip Delay at Inverter Fault</td><td>0</td></tr>
</table>
</div>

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
