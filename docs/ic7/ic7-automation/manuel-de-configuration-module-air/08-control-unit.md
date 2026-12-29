# 8 Control Unit

## 8.1 Modular Control Unit

The maximum input power of the internal 24 V DC power supply is 60 W.

**NOTICE**

##### EXTERNAL 24 V DC POWER SUPPLY OPTIONAL

- The power units of the air-cooled system modules provide a 24 V DC power supply for the control unit. But it is also possible to provide an external 24 V DC +15%/-10% power supply for the control unit.

**NOTICE**

##### CABLE INSULATION

l Insulation between 2 circuits must be designed according to the circuit that has the highest voltage.

**NOTICE**

##### SEPARATE 24 V WIRES FROM 115/240 V CABLES

The 24 V wires must be separated from the 115 V/240 V cables. If they are not separated, all wirings must be made with shielded 115 V/240 V cables.

**NOTICE**

##### SIGNAL CABLES

l It is recommended to use shielded/twisted pair signal cables.

**Table 22: Maximum Power Consumption of the Control Unit Components**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Component</strong></th><th><strong>Power consumption [W]</strong></th></tr>
<tr><td>Control unit, including control panel</td><td>6</td></tr>
<tr><td>Star coupler board</td><td>4</td></tr>
<tr><td>I/O and Relay Option, 250 mA at 24 Vout</td><td>8</td></tr>
<tr><td>Any other option board, 1 pcs</td><td>4</td></tr>
</table>
</div>

The system modules are controlled with the modular control unit. The control and I/O board circuits are DVC As circuits. The control unit and the system modules are connected via fiber optics. When 2 or more parallel system modules are used, a star coupler board is needed. The modular control unit provides an interface towards the customer's upper control system. The control unit includes 2 Ethernet ports for a fieldbus connection. Daisy chaining the fieldbus is supported for typical protocols, such as Modbus TCP and PROFINET RT. Additional functional extensions can be added to incorporate analog and digital inputs and outputs as well as other functionality such as temperature measurement or voltage measurement. A control panel is available for local control.

The modular control unit can be mounted nearby to or remotely from the power unit. The control unit consists of various boards installed on a mounting plate. The boards are connected to each other with option connectors. Several boards and mounting plates can be installed in parallel.

There are 3 different mechanical board types in the modular control unit:

- Control board

- Star coupler board

<span id="page-75"></span>

- Functional extensions, for example:

   - ¢ I/O and Relay Option OC7C1

   - ¢ Encoder/Resolver Option OC7M0

   - ¢ Temperature measurement option

   - ¢ Voltage measurement option

See more information on the option boards in the relevant installation guides and operating guides.

![](_img/p0075-07.png){width=682px}

**Figure 63: Example of the Modular Control Unit**

- 1 Mounting plate

- 3 Grounding plate extension

- 5 Control board

   - 2 Base grounding plate 4 I/O and Relay Option

   - 6 Option board

- 7 Option connector

## 8.2 Control Board

![](_img/p0075-16.png){width=375px}

**Figure 64: The Control Board**

<span id="page-76"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Status indicators (FAULT, WARN, READY)</td><td>B</td><td>Fieldbus indicators (ST, X1, X2) and Ethernet port indicators (X0)</td></tr>
<tr><td>1</td><td>Control panel connector (X9)</td><td>2</td><td>Fiber optic link to power unit (X80)</td></tr>
<tr><td>3</td><td>24 V DC supply (X62)</td><td>4</td><td>microSD card</td></tr>
<tr><td>5</td><td>RTC battery holder</td><td>6</td><td>Ethernet port (X0)</td></tr>
<tr><td>7</td><td>Ethernet port (X1)</td><td>8</td><td>Ethernet port (X2)</td></tr>
</table>
</div>

## 8.3 Definitions of the Indicator Lights on the Control Board

**Table 23: Definitions of the Indicator Lights on the Control Board**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indicator name</strong></th><th><strong>Function (color)</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Fault</td><td>On (red)</td><td>Fault active</td></tr>
<tr><td>Warn</td><td>On (yellow)</td><td>Warning active</td></tr>
<tr><td rowspan="2">Ready</td><td>On (white)</td><td>Ready for operation</td></tr>
<tr><td>Blinking 1 Hz (white)</td><td>Power on, not ready</td></tr>
<tr><td>Fault+Warn+Ready</td><td>Blinking (red + yellow + white)</td><td>Winking from an external application. Can be used for identifying where the external application is wirelessly connected to.</td></tr>
<tr><td rowspan="3">X0 link activity</td><td>Off</td><td>No link</td></tr>
<tr><td>On (green)</td><td>Link OK, no data</td></tr>
<tr><td>Blinking (green)</td><td>Link OK, data communication</td></tr>
<tr><td rowspan="2">X0 link speed</td><td>Off</td><td>No link or 10 Mbps link</td></tr>
<tr><td>On (orange)</td><td>100 Mbps link</td></tr>
</table>
</div>

For the description of the fieldbus indicators (ST, X1, X2), see the relevant application guide.

## 8.4 Control Board Connections

**Table 24: Control Board Connections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Connector type</strong></th></tr>
<tr><td>X1</td><td>Ethernet port (used for fieldbus)</td><td>RJ45</td></tr>
<tr><td>X2</td><td>Ethernet port (used for fieldbus)</td><td>RJ45</td></tr>
<tr><td>X0</td><td>Ethernet port (used for the PC tool)</td><td>RJ45</td></tr>
<tr><td>Micro SD</td><td>microSD card</td><td>Micro SD</td></tr>
<tr><td>X62</td><td>24 V DC supply</td><td>2 x 3 spring force connector 0.2–1.5 mm<sup>2</sup></td></tr>
<tr><td>X33 for inverter module</td><td>STO terminal</td><td>1 x 10 spring force connector 0.2–1.5 mm<sup>2</sup></td></tr>
<tr><td>Option bus</td><td>Option bus (internal connection)</td><td>Custom</td></tr>
<tr><td>X80</td><td>Fiber optic link to power unit or star coupler board</td><td>LC-duplex</td></tr>
<tr><td>X9</td><td>Control panel terminal</td><td>iX Industrial</td></tr>
<tr><td>RTC battery</td><td>RTC battery</td><td>Battery type:<br>• Panasonic BR1632A (3 V +125 °C)<br>• Jauch Quartz CR1632 (246335) (3 V, +85 °C)<br>• Renata Batteries CR1632 (3 V, +85 °C)</td></tr>
</table>
</div>

<span id="page-77"></span>

![](_img/p0077-01.png){width=682px}

**Figure 65: Control Board Terminal Block and Terminal Numbering**

**Table 25: STO Terminal Signals (X33) for the Inverter Module**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>41A<sup>(1)(1)</sup></td><td>24 V</td><td>+ 24 V DC Output</td></tr>
<tr><td>41B<sup>(1)</sup></td><td>24 V</td><td>+ 24 V DC Output</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ Safe Input Channel A</td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ Safe Input Channel B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ STO Feedback</td></tr>
<tr><td>45A<sup>(1)</sup></td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>45B<sup>(1)</sup></td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>46</td><td>S.INA-</td><td>- Safe Input Channel A</td></tr>
<tr><td>47</td><td>S.INB-</td><td>- Safe Input Channel B</td></tr>
<tr><td>48</td><td>S.FB-</td><td>- STO Feedback</td></tr>
</table>
</div>

_1) Terminals 41A, 41B, 45A, and 45B have double pins to make connections easier._

**Table 26: 24 V DC Supply Signals (X62)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>101</td><td>+24 V input</td><td>Internal +24 V DC, 60 W control supply</td></tr>
<tr><td>102</td><td>GND</td><td>Power supply ground</td></tr>
<tr><td>61</td><td>+24 V external input</td><td>External +24 V DC control supply, maximum 10 A.<br>Must be fuse-protected.<br>Possible to daisy chain for multiple controllers.</td></tr>
<tr><td>62</td><td>GND</td><td>Power supply ground</td></tr>
</table>
</div>

<span id="page-78"></span>

**Table 26: 24 V DC Supply Signals (X62) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>63</td><td>+24 V output</td><td>+24 V DC output for daisy chain, only available when the +24 V DC external input control supply is used.</td></tr>
<tr><td>64</td><td>GND</td><td>Power supply ground</td></tr>
</table>
</div>

For the circuit diagrams of the control unit, see 10.3.13 <u>Wiring Diagrams of the +24 V Supply for the Control Unit.</u>

## 8.5 Star Coupler Board

System modules for high current ratings consist of multiple power units that are connected via a star coupler board to 1 control unit.

With the star coupler board, it is possible to connect up to 8 power units depending on voltage range and product type.

It is recommended to use an external 24 V power supply connected to the top of the star coupler board. The 24 V supply from the control board is supervised, so it is cut if consumption is exceeded due to external short circuits. The fiber connection is always needed between the control board and star coupler board.

The star coupler board can be installed next to the control unit. The star coupler board can also be installed near the power units to make the cabling from the star coupler board to the power units easier. See <u>Figure 69.</u>

![](_img/p0078-09.png){width=682px}

**Figure 66: Terminal and Indicator Light Locations on the 4-port Star Coupler Board**

<span id="page-79"></span>

![](_img/p0079-01.png){width=682px}

**Figure 67: Terminal and Indicator Light Locations on the 8-port Star Coupler Board**

- 1 Board configuration status indicator

- 3 Power unit connection status indicators

- 5 +24 V power supply (X65)

- 7 Control link status indicator

- 9 Ethernet link activity indicator

- 2 +24 V power status indicator

- 4 Fiber connection to the power unit (X301–X316)

- 6 Fiber connection to the control board (X90)

- 8 Ethernet speed indicator

- 10 Ethernet port (X7)

![](_img/p0079-13.png){width=682px}

**Figure 68: Control Connection**

![](_img/p0079-15.png){width=696px}

<span id="page-80"></span>

![](_img/p0080-01.png){width=682px}

**Figure 69: Example Control Connection with a Star Coupler Board: 3 Power Units in Parallel**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Control board</td><td>2</td><td>Star coupler board</td></tr>
<tr><td>3</td><td>3 power units</td><td></td><td></td></tr>
</table>
</div>

## 8.6 Definitions of the Indicator Lights on the Star Coupler Board

**Table 27: Definitions of the Indicator Lights on the Star Coupler Board**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indicator name</strong></th><th><strong>Function (color)</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="4">Configuration status</td><td>Off</td><td>During booting, until the software configuration is executed.</td></tr>
<tr><td>Blinking 10 Hz (green)</td><td>Software updating.</td></tr>
<tr><td>On (green)</td><td>Board configuration succeeded and all port communication works as intended.</td></tr>
<tr><td>On (red)</td><td>Board configuration failed or any port communication failed on startup or during run.</td></tr>
<tr><td>24 V power status</td><td>On (white)</td><td>Star coupler board is powered.<sup>(1)</sup></td></tr>
<tr><td rowspan="2">Power unit link status (X301– X316)</td><td>Off</td><td>No link established.</td></tr>
<tr><td>On (green)</td><td>Link established.</td></tr>
<tr><td rowspan="2">Control link status</td><td>Off</td><td>No link established.</td></tr>
<tr><td>On (green)</td><td>Link established.</td></tr>
<tr><td rowspan="2">Ethernet speed</td><td>Off</td><td>No link or 10 Mbps link</td></tr>
<tr><td>On (orange)</td><td>100 Mbps link</td></tr>
<tr><td rowspan="3">Ethernet link activity</td><td>Off</td><td>No link</td></tr>
<tr><td>On (green)</td><td>Link OK, no data</td></tr>
<tr><td>Blinking (green)</td><td>Link OK, data communication</td></tr>
</table>
</div>

_1) If there is no software on the star coupler board or the software cannot be executed, the indicator light does not turn on._

<span id="page-81"></span>

## 8.7 Star Coupler Board Connections

**Table 28: Star Coupler Board Connections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Connector type</strong></th></tr>
<tr><td>X7</td><td>Ethernet port</td><td>RJ45</td></tr>
<tr><td>X65</td><td>24 V DC supply</td><td>2 x spring force connector 2.5 mm<sup>2</sup></td></tr>
<tr><td>X90</td><td>Fiber optic link to control board</td><td>LC-duplex</td></tr>
<tr><td>X301–X316</td><td>Fiber optic link to power unit</td><td>LC-duplex</td></tr>
</table>
</div>

**Table 29: 24 V DC Supply Signals (X65)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61</td><td>+24 V external input</td><td>External +24 V DC star coupler supply, maximum 10 A. Must be fuse-protected.</td></tr>
<tr><td>62</td><td>GND</td><td>Power supply ground</td></tr>
</table>
</div>

## 8.8 I/O and Relay Option (OC7C1) Connections

![](_img/p0081-07.png){width=682px}

**Figure 70: I/O and Relay Option Terminal Block and Terminal Numbering**

**Table 30: I/O and Relay Option (OC7C1) Signals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Connector type</strong></th></tr>
<tr><td>X13</td><td>I/O terminal</td><td>2 x 11 spring-force connector 0.2–1.5 mm<sup>2</sup></td></tr>
<tr><td>X51</td><td>Thermistor input</td><td>1 x 2 spring-force connector 0.25–2.5 mm<sup>2</sup></td></tr>
<tr><td>X101</td><td>Relay 1</td><td>1 x 3 spring-force connector 0.25–2.5 mm<sup>2</sup></td></tr>
<tr><td>X102</td><td>Relay 2</td><td>1 x 3 spring-force connector 0.25–2.5 mm<sup>2</sup></td></tr>
<tr><td>X103</td><td>Relay 3</td><td>1 x 2 spring-force connector 0.25–2.5 mm<sup>2</sup></td></tr>
</table>
</div>

<span id="page-82"></span>

**Table 31: I/O Terminal Signals (X13)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>11</td><td>+24 Vout</td><td rowspan="2">Control voltage output.<br>24 V DC (-15...+20%)<br>Maximum current 200 mA<br>Short-circuit protected</td></tr>
<tr><td>12</td><td>+24 Vout</td></tr>
<tr><td>13</td><td>DI 1</td><td rowspan="6">Configurable digital input, galvanically isolated.<br>24 V DC, 0 &lt; 5 V, 1 &gt; 15 V.<br>Input load 7.5 mA constant current + 10 kΩ resistive load, maximum pulse frequency 100 kHz.</td></tr>
<tr><td>14</td><td>DI 2</td></tr>
<tr><td>15</td><td>DI 3</td></tr>
<tr><td>16</td><td>DI 4</td></tr>
<tr><td>17</td><td>DI 5</td></tr>
<tr><td>18</td><td>DI 6</td></tr>
<tr><td>19</td><td>DGND</td><td rowspan="2">Digital input ground, not isolated by default.<br>When using the internal +24 Vout supply, connect the external jump wire between DGND and GND. When using the external +24 V DC supply, remove the external jump wire between DGND and GND.</td></tr>
<tr><td>20</td><td>DGND</td></tr>
<tr><td>21</td><td>DO 1</td><td rowspan="2">Configurable digital output.<sup>(1)</sup><br>Push-pull 24 V/50 mA<br>Open collector (NPN/PNP) 48 V/50 mA<br>Short-circuit protected</td></tr>
<tr><td>22</td><td>DO 2</td></tr>
<tr><td>23</td><td>GND</td><td rowspan="2">I/O ground.<br>Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog outputs.</td></tr>
<tr><td>24</td><td>GND</td></tr>
<tr><td>31</td><td>AO 1</td><td>Configurable analog output.<br>Voltage mode:<br>• 0...10 V<br>• RL ≥ 1 kΩ<br>• Accuracy ≤ ± 0.5% of full scale<br>• Short-circuit protected<br>Current mode:<br>• 0...20 mA<br>• RL ≤ 600 Ω<br>• Accuracy ≤ ± 0.5% of full scale<br>• Short-circuit protected</td></tr>
<tr><td>32</td><td>+10 V ref.</td><td>10 V (0...+3%), maximum current 10 mA</td></tr>
</table>
</div>

<span id="page-83"></span>

**Table 31: I/O Terminal Signals (X13) -** (continued)

|**Terminal**|**Function**|**Description**|
|---|---|---|
|33|AI 1|Configurable analog input.|
|34|AI 2|Voltage mode:<br>l<br>0 ± 10 V|
|||l<br>Single-ended|
|||l<br>Ri~ 10 kΩ|
|||l<br>Accuracy ± 0.5% of full scale|
|||Current mode:|
|||l<br>0 ± 20 mA<br>l<br>Differential|
|||l<br>Ri~ 200Ω|
|||l<br>Accuracy ± 0.5% of full scale|
|35|GND|I/O ground.|
|36|GND|Ground for digital outputs, +10 V Ref, +24 Vout, analog inputs, and analog outputs.|
|37|GND||
|38|GND||

_1) Digital outputs are not recommended for main circuit breaker control, use relay outputs instead._

**Table 32: Thermistor Input Signals (X51)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>71</td><td>TI+</td><td rowspan="2">Thermistor input, galvanically isolated. Rtrip = 4 kΩ</td></tr>
<tr><td>72</td><td>TI-</td></tr>
</table>
</div>

**Table 33: Relay 1 Signals (X101)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|1|COM|Configurable relay output.|
|2|NO|Switching capacity:|
|3|NC|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
|||l<br>125 V DC/0.4 A|
|||Minimum switching load: 5 V/10 mA|

**Table 34: Relay 2 Signals (X102)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|4|COM|Configurable relay output.|
|5|NO|Switching capacity:|
|6|NC|l<br>24 V DC/8 A<br>l<br>250 V AC/8 A|
|||l<br>125 V DC/0.4 A<br>Minimum switching load: 5 V/10 mA|

<span id="page-84"></span>

**Table 35: Relay 3 Signals (X103)**

|**Terminal**|**Function**|**Description**|
|---|---|---|
|7|COM|Configurable relay output.|
|8|NO|Switching capacity:|
|||l<br>24 V DC/8 A|
|||l<br>250 V AC/8 A|
|||l<br>125 V DC/0.4 A|
|||Minimum switching load: 5 V/10 mA|

## 8.9 I/O and Relay Option Interface

### 8.9.1 Analog Inputs

The I/O and Relay Option has 2 analog inputs that can be configured with the software to voltage input or current input. Table 36 shows the specification for the analog inputs.

The analog inputs are protected in overvoltage conditions.

**Table 36: Analog Input Types, Values, and Tolerances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Measuring range: voltage mode</td><td>-10...+10 V</td></tr>
<tr><td>Measuring range: current mode</td><td>-20...+20 mA</td></tr>
<tr><td rowspan="2">Input impedance</td><td>Voltage mode ≈ 10 kΩ</td></tr>
<tr><td>Current mode ≈ 200 Ω</td></tr>
<tr><td>Accuracy</td><td>0.5% of full scale</td></tr>
<tr><td>Reaction time</td><td>0...90% step: &lt; 1 ms</td></tr>
<tr><td>Number of inputs</td><td>2</td></tr>
<tr><td>Overvoltage limit</td><td>+15/-15 V</td></tr>
<tr><td>Overcurrent limit</td><td>+32/-32 mA</td></tr>
<tr><td>Electrical fast transient (EFT)</td><td>2 kV</td></tr>
</table>
</div>

### 8.9.2 Analog Outputs

The I/O and Relay Option has 1 analog output that can be configured with the software to voltage output or current output. Table 37 shows the specification for the analog output.

The analog output is protected in overvoltage conditions.

**Table 37: Analog Output Types and Values**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Output voltage range</td><td>0...10 V</td></tr>
<tr><td>Output current range</td><td>0...20 mA</td></tr>
<tr><td>Accuracy</td><td>0.5% of full scale</td></tr>
<tr><td>Reaction time</td><td>0...90% step: &lt;1 ms</td></tr>
<tr><td>Electrical fast transient (EFT)</td><td>2 kV</td></tr>
</table>
</div>

<span id="page-85"></span>

![](_img/p0085-01.png){width=682px}

**Figure 71: Allowed Load Resistance of Analog Output in Current Mode**

![](_img/p0085-03.png){width=696px}

### 8.9.3 Digital Inputs

The I/O and Relay Option has 6 digital inputs. By default, the digital inputs are not isolated, because there is an external wire between the connector pins 19 (DGND) and 23 (GND). The digital inputs can be functionally isolated from the PCB ground of the I/O and Relay Option by removing the wire. The digital inputs are polarity free.

Digital inputs are overvoltage protected.

**Table 38: Digital Inputs Logic Levels and Other Requirements**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Recommended operation voltage</td><td>0...24 V +20%/-10%</td></tr>
<tr><td>Overvoltage limit</td><td>33 V</td></tr>
<tr><td>Logic level</td><td>0 = VTL ≤ 5 V<br>1 = VTH ≥ 15 V</td></tr>
<tr><td>Input load</td><td>7.5 mA constant current and 10 kΩ resistive load</td></tr>
<tr><td>Reaction time</td><td>&lt; 5 µs</td></tr>
<tr><td>Maximum frequency</td><td>100 kHz</td></tr>
<tr><td>Electrical fast transient (EFT)</td><td>2 kV</td></tr>
</table>
</div>

### 8.9.4 Digital Outputs

The I/O and Relay Option has 2 digital outputs. The digital outputs are the push-pull type. The digital outputs can also be used as the open collector type.

The digital outputs are short-circuit protected.

<span id="page-86"></span>

**Table 39: Digital Output Voltage and Current**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Output voltage</td><td>0 = max 2 V<br>1 = min 20 V</td></tr>
<tr><td>Rated current</td><td>±50 mA</td></tr>
<tr><td>Overcurrent limit</td><td>±80 mA</td></tr>
<tr><td>Maximum voltage when used as open collector output</td><td>48 V</td></tr>
<tr><td>Maximum frequency</td><td>100 kHz</td></tr>
<tr><td>Electrical fast transient (EFT)</td><td>2 kV</td></tr>
</table>
</div>

_1) Control unit power supply 24 V +20%/-10% and I_ load _max 50 mA_

### 8.9.5 Relay Outputs

The I/O and Relay Option has 3 relay outputs. Relay 1 and Relay 2 have NO and NC contacts [1 form C (CO)]. Relay 3 has only an NO contact [1 form A (NO)]. The relay output interface is reinforced for system voltages ≤ 300 V. The lifetime for relays is 100.000 cycles.

**Table 40: Relay Output Values**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Rated voltage</td><td>250 V AC</td></tr>
<tr><td>Maximum switching voltage</td><td>400 V AC</td></tr>
<tr><td>Rated current</td><td>8 A</td></tr>
<tr><td>Breaking capacity maximum</td><td>2000 VA</td></tr>
<tr><td>Operate time maximum</td><td>9 ms</td></tr>
<tr><td>Release time maximum</td><td>5 ms</td></tr>
<tr><td>DC breaking capacity</td><td>See Figure 72.</td></tr>
</table>
</div>

![](_img/p0086-08.png){width=682px}

**Figure 72: Maximum DC Load Breaking Capacity**

B DC voltage C DC current

### 8.9.6 Analog Reference Voltage Output

The I/O and Relay Option contains 1 analog reference voltage output.

<span id="page-87"></span>

iC7 Series Air-cooled System Modules > Design Guide > Control Unit

**Table 41: Analog Reference Voltage Output Values**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Nominal voltage</td><td>10 V</td></tr>
<tr><td>Accuracy</td><td>-3...+3% of nominal voltage</td></tr>
<tr><td>Maximum output current</td><td>10 mA</td></tr>
<tr><td>Short-circuit current</td><td>13 mA</td></tr>
<tr><td>Electrical fast transient (EFT)</td><td>2 kV</td></tr>
</table>
</div>

### 8.9.7 24 V DC Voltage Output

The I/O and Relay Option contains 1 voltage output of 24 V DC.

**Table 42: 24 V DC Voltage Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Nominal voltage</td><td>24 V</td></tr>
<tr><td>Accuracy</td><td>-15...+20%</td></tr>
<tr><td>Maximum output current</td><td>200 mA</td></tr>
<tr><td>Short-circuit current</td><td>250 mA</td></tr>
<tr><td>Electrical fast transient (EFT)</td><td>2 kV</td></tr>
</table>
</div>

### 8.9.8 Thermistor Input

The I/O and Relay Option contains 1 thermistor input. Thermistor input has basic isolation for system voltages ≤ 600 V and reinforced isolation for system voltages ≤ 300 V (OVC III 3000 m). For system voltage of 600 V, supplementary insulation is necessary at the motor end.

**Table 43: Thermistor Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Electrical fast transient (EFT)</td><td>2 kV</td></tr>
<tr><td>Sensor</td><td>Rtrip 4.0 kΩ (PTC)</td></tr>
</table>
</div>

## 8.10 Assembling the Control Unit Mounting Plates

Use these instructions to assemble the mounting plate of the modular control unit. All the parts can be found in the accessories bag.

1. Assemble the mounting plate as shown in the illustration.

   - a. Attach the base grounding plate into the mounting plate.

   - b. Align the cable clamps in the holes in a wave-like form and attach with screws.

   - c. Attach the grounding plate extension onto the base grounding plate with 2 screws.

   - d. Attach the cable clamps with screws.

<span id="page-88"></span>

![](_img/p0088-01.png){width=638px}

**Figure 73: Assembling the Mounting Plate**

## 8.11 Attaching the Control Unit Mounting Plates

Use these instructions to attach 2 or several mounting plates to each other, and to install mounting plates to the cabinet. All the parts can be found in the accessories bag.

1. Install the mounting plates to each other by fitting the sides together.

![](_img/p0088-06.png){width=652px}

*Figure 74: Attaching Mounting Plates to Each Other*

<span id="page-89"></span>

2. Attach the mounting plates onto the cabinet with screws by the 4 mounting holes in the corners of the mounting plates.

The screws are not included in the delivery. Use an M4/M5 screw.

## 8.12 Installing the Control Unit

Install the control unit to the selected location. Use the 4 mounting holes in the corners of the mounting plate.

## 8.13 Installing Boards to the Modular Control Unit

**CAUTION**

##### DAMAGE TO OPTION BOARDS

Do not install, remove, or replace option boards on the drive or converter when the power is on. Doing this can damage the boards.

l Switch off the drive or converter before installing, removing, or replacing option boards.

IMPORTANT: It is recommended to install Option Extender OC7F2 in the 2nd slot on the right of the control unit.

1. Remove the screw that is pre-attached to the fixing point at the top of the mounting plate and keep it.

2. Slide the lower edge of the board to the mounting plate fixing point.

![](_img/p0089-13.png){width=342px}

![](_img/p0089-14.png){width=438px}

**Figure 75: Installing a Board to the Modular Control Unit Mounting Plate**

<span id="page-90"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Option connector</td><td>2</td><td>Option terminal cover</td></tr>
<tr><td>3</td><td>Option board</td><td>4</td><td>Fixing point at the top</td></tr>
<tr><td>5</td><td>Fixing point at the middle</td><td>6</td><td>Fixing point at the bottom</td></tr>
</table>
</div>

3. Use the screw to attach the board to the fixing point at the top.

4. Attach an option connector to the installed board and the board next to it.

5. Attach option terminal covers to the empty terminals.

## 8.14 Connecting the Fieldbus Cable and the Fiber Cables

1. Connect the PLC to the Ethernet port X1 or X2 in the control board with a fieldbus cable.

2. Connect the terminal X80 in the control board to the terminal X90 in the star coupler board with a fiber cable.

3. Connect the terminals X301–X316 in the star coupler board to the power units with fiber cables.

![](_img/p0090-09.png){width=638px}

**Figure 76: Connecting the Fieldbus Cable and the Fiber Cables**

![](_img/p0090-11.png){width=652px}

## 8.15 Installing the Control Cables into the Control Terminals

1. Install the control cables into the control terminals.

See the pin numbering of the I/O and Relay Option in 8.8 <u>I/O and Relay Option (OC7C1) Connections.</u>

<span id="page-91"></span>

![](_img/p0091-01.png){width=638px}

**Figure 77: Example of Installing the Control Cables**

   - 1 Control cable 2 Cable clamp 3 Grounding plates

2. Strip the control cables. Attach the control cables to the cable clamps on the suitable grounding plate.

The lower part of the cable clamp fixes the cable to the plate and provides strain relief. The upper part provides ~360° grounding for the cable shield.

![](_img/p0091-06.png){width=652px}

*Figure 78: Stripping the Cable and Using the Grounding Plates*

## 8.16 Control Panel Mounting Kits and Cables

Control panels can also be mounted apart from the drives, for example, on a wall or panel, allowing remote control and monitoring of the drives. The protection rating of the mounting kits is IP55/UL Type 21.

The control panel requires a dedicated cable. The maximum supported length of the control panel cable is 10 m (33 ft). There are 2 types of mounting kits:

<span id="page-92"></span>

![](_img/p0092-01.png){width=129px}

![](_img/p0092-02.png){width=682px}

**Figure 79: Control Panel Mounted in Flush Mounting Kit (Left) and Surface Mounting Kit (Right)**

The available mounting kits and cable options are listed in <u>4.10 Options. For detailed information about installing mounting kits, refer to [iC7 Series Control Panel Mounting Kits Installation Guide (danfoss.com).](https://assets.danfoss.com/documents/latest/407807/AN458833916975en-000301.pdf)</u>

## 8.17 Fiber Cable Requirements

The required fiber cable type is LC duplex cable assembly 0.5NA SI‐POF.

The installation temperature of the fiber cable is -40...+85 °C (-40...+185 °F). The minimum bending radius is 25 mm (1.0 in).

![](_img/p0092-08.png){width=681px}

**Figure 80: Bending Radius of the Fiber Cables**

![](_img/p0092-10.png){width=696px}

<span id="page-93"></span>
