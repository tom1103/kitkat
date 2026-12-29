# 6.3.10 1-9* Motor Temperature

NOTE:

The following parameters are only available in FC 302:

- Parameter 1-94 ATEX ETR Cur.Lim.Speed Reduction

- Parameter 1-95 Thermistor Sensor Type

- Parameter 1-96 Thermistor Sensor Resource

- Parameter 1-98 ATEX ETR Interpol. Points Freq.

- Parameter 1-99 ATEX ETR Interpol. Points Current

### 1-90 Motor Thermal Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: If [20] ATEX ETR is selected, set parameter 4-18 Current Limit to 150%.

Motor thermal protection can be implemented using a range of techniques:

- Via a PTC sensor in the motor windings connected to 1 of the analog or digital inputs (parameter 1-93 Thermistor Resource). See the _chapter PTC Thermistor Connection_ .

- Via a KTY sensor in the motor winding connected to an analog input (parameter 1-96 Thermistor Sensor Resource). See the _chapter KTY Sensor Connection_ .

- Via calculation (ETR = Electronic Thermal Relay) of the thermal load, based on the actual load and time. The calculated thermal load is compared with the rated motor current IM,N and the rated motor frequency fM,N. See the _chapter ETR_ .

- Via a mechanical thermal switch (Klixon type). See the _chapter Klixon_ .

For the North American market: The ETR functions provide class 20 motor overload protection in accordance with NEC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No protection</td><td>Continuously overloaded motor when no warning or trip of the drive is required.</td></tr>
<tr><td>[1]</td><td>Thermistor warning</td><td>Activates a warning when the connected thermistor or KTY sensor in the motor reacts in the event of motor overtemperature.</td></tr>
<tr><td>[2]</td><td>Thermistor trip</td><td>Stops (trips) the drive when connected thermistor or KTY sensor in the motor reacts in the event of motor overtemperature. The thermistor cutout value must be more than 3 Ω. Integrate a thermistor (PTC sensor) in the motor for winding protection.</td></tr>
<tr><td>[3]</td><td>ETR warning 1</td><td>Calculates the load when setup 1 is active and activates a warning on the display when the motor is overloaded. Program a warning signal via 1 of the digital outputs.</td></tr>
</table>
</div>

<span id="page-120"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>ETR trip 1</td><td>Calculates the load when set-up 1 is active and stops (trips) the drive when the motor is overloaded. Program a warning signal via 1 of the digital outputs. The signal appears in the event of a warning and if the drive trips (thermal warning).</td></tr>
<tr><td>[5]</td><td>ETR warning 2</td><td>Same as [3] ETR warning 1, but for setup 2.</td></tr>
<tr><td>[6]</td><td>ETR trip 2</td><td>Same as [4] ETR trip 1, but for setup 2.</td></tr>
<tr><td>[7]</td><td>ETR warning 3</td><td>Same as [3] ETR warning 1, but for setup 3.</td></tr>
<tr><td>[8]</td><td>ETR trip 3</td><td>Same as [4] ETR trip 1, but for setup 3.</td></tr>
<tr><td>[9]</td><td>ETR warning 4</td><td>Same as [3] ETR warning 1, but for setup 4.</td></tr>
<tr><td>[10]</td><td>ETR trip 4</td><td>Same as [4] ETR trip 1, but for setup 4.</td></tr>
<tr><td>[20]</td><td>ATEX ETR</td><td>Activates the thermal monitoring function for Ex-e motors for ATEX. Enables parameter 1-94 ATEX ETR cur.lim. speed reduction, parameter 1-98 ATEX ETR interpol. points freq., and parameter 1-99 ATEX ETR interpol points current.</td></tr>
<tr><td>[21]</td><td>Advanced ETR</td><td></td></tr>
</table>
</div>

### 1-91 Motor External Fan

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No</td><td>No external fan is required, that is the motor is derated at low speed.</td></tr>
<tr><td>[1]</td><td>Yes</td><td>Applies an external motor fan (external ventilation), so no derating of the motor is required at low speed. The upper curve in the illustration below (fout = 1 x fM,N) is followed if the motor current is lower than nominal motor current (see parameter 1-24 Motor Current). If the motor current exceeds nominal current, the operation time still decreases as if no fan was installed.</td></tr>
</table>
</div>

<span id="page-121"></span>

![](../../_img/p0121-01.png){width=682px}

**Figure 40: ETR Profile**

### 1-93 Thermistor Resource

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Set digital input to [0] PNP - Active at 24 V in parameter 5-00 Digital I/O Mode.

NOTE: When using VLT® PTC Thermistor Card MCB 112 always select [0] None.

Select the input to which the thermistor (PTC sensor) should be connected. An analog input option [1] Analog Input 53 or [2] Analog Input 54 cannot be selected if the analog input is already in use as a reference source (selected in parameter 3-15 Reference Resource 1, parameter 3-16 Reference Resource 2, or parameter 3-17 Reference Resource 3).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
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
</table>
</div>

<span id="page-122"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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

NOTE: Connection of thermistor sensor between terminals 54 and 55 (GND).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
</table>
</div>

### 1-97 Thermistor Threshold Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>80 °C</td><td><strong>Parameter type:</strong></td><td>Range, -40...220 °C</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the thermistor sensor threshold level for motor thermal protection.

<span id="page-123"></span>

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

NOTE: All frequency/current limit points from the motor nameplate or motor datasheet must be programmed.

![](../../_img/p0123-06.png){width=682px}

**Figure 41: Example of ATEX ETR Thermal Limitation Curve**

### 1-99 ATEX ETR Interpol. Points Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Definition of the thermal limitation curve. For example, see parameter 1-98 ATEX ETR Interpol. Points Freq.

Interpolation points

x-axis: fm [Hz] y-axis: Im/Im,nx 100 [%]

**Table 17: Interpolation Points**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong> 1-98 ATEX ETR Interpol. Points Freq.</th><th><strong>Parameter</strong> 1-99 ATEX ETR Interpol. Points Current</th></tr>
<tr><td>[0]=5 Hz</td><td>[0]=40%</td></tr>
<tr><td>[1]=15 Hz</td><td>[1]=80%</td></tr>
<tr><td>[2]=25 Hz</td><td>[2]=100%</td></tr>
<tr><td>[3]=50 Hz</td><td>[3]=100%</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Input digital/analog</strong></th><th><strong>Supply voltage</strong></th><th><strong>Threshold cutout values</strong></th></tr>
<tr><td>Digital</td><td>10 V</td><td>&lt;800 Ω⇨2.7 kΩ</td></tr>
<tr><td>Analog</td><td>10 V</td><td>&lt;3.0 kΩ⇨3.0 kΩ</td></tr>
</table>
</div>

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
