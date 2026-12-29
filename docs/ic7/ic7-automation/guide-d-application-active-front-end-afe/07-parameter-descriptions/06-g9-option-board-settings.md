# 7.6 G9 Option Board Settings

This group contains readouts and parameters for setting up input and output options such as digital and analog I/O, feedback signals, or thermal measurements. The associated parameters appear in this menu based on the options connected to the converter. The following is not a definitive set of all iC7 compatible options, but just a collection of the most common and relevant options for the Active Front End application.

## 7.6.1 I/O And Relay

This group and its subgroups appear only if an I/O And Relay OC7C1 option is included in the converter. This menu appears as many times as there are these options in the system. Each menu and its parameters have the suffix of their option slot.

### 7.6.1.1 I/O And Relay Status P9.3.1 Digital Input Bit Word No. 1614

Shows the bitwise status of each digital input of this card.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Digital Input T13</td><td>TRUE = Over 15 V DC is applied between X13 T13 and Digital Input GND.<br>FALSE = Less than 5 V DC is applied between X13 T13 and Digital Input GND.</td></tr>
<tr><td>1</td><td>Digital Input T14</td><td>TRUE = Over 15 V DC is applied between X13 T14 and Digital Input GND.<br>FALSE = Less than 5 V DC is applied between X13 T14 and Digital Input GND.</td></tr>
<tr><td>2</td><td>Digital Input T15</td><td>TRUE = Over 15 V DC is applied between X13 T15 and Digital Input GND.<br>FALSE = Less than 5 V DC is applied between X13 T15 and Digital Input GND.</td></tr>
<tr><td>3</td><td>Digital Input T16</td><td>TRUE = Over 15 V DC is applied between X13 T16 and Digital Input GND.<br>FALSE = Less than 5 V DC is applied between X13 T16 and Digital Input GND.</td></tr>
<tr><td>4</td><td>Digital Input T17</td><td>TRUE = Over 15 V DC is applied between X13 T17 and Digital Input GND.<br>FALSE = Less than 5 V DC is applied between X13 T17 and Digital Input GND.</td></tr>
<tr><td>5</td><td>Digital Input T18</td><td>TRUE = Over 15 V DC is applied between X13 T18 and Digital Input GND.<br>FALSE = Less than 5 V DC is applied between X13 T18 and Digital Input GND.</td></tr>
<tr><td>6–11</td><td>Reserved</td><td></td></tr>
<tr><td>12</td><td>Thermistor T71</td><td>TRUE = More than 4 kΩ is connected between X51 T71 and T72.<br>FALSE = Less than 4 kΩ is connected between X51 T71 and T72.</td></tr>
<tr><td>13–15</td><td>Reserved</td><td></td></tr>
</table>
</div>

<span id="page-143"></span>

![](../_img/p0143-02.png){width=92px}

## P9.3.2 Digital Output Bit Word

## No. 1615

Shows the bitwise status of each digital output of this card.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0–1</td><td>Reserved</td><td></td></tr>
<tr><td>2</td><td>Digital Output T21</td><td>TRUE = Connection between X13 T21 and I/O GND is active.<br>FALSE = Connection between X13 T21 and I/O GND is active.</td></tr>
<tr><td>3</td><td>Digital Output T22</td><td>TRUE = Connection between X13 T22 and I/O GND is active.<br>FALSE = Connection between X13 T22 and I/O GND is active.</td></tr>
<tr><td>4–11</td><td>Reserved</td><td></td></tr>
<tr><td>12</td><td>Relay T02</td><td>TRUE = Connection between X101 T01 (COM) and T02 (NO) is active.<br>FALSE = Connection between X101 T01 (COM) and T03 (NC) is active.</td></tr>
<tr><td>13</td><td>Relay T05</td><td>TRUE = Connection between X102 T04 (COM) and T05 (NO) is active.<br>FALSE = Connection between X102 T04 (COM) and T06 (NC) is active.</td></tr>
<tr><td>14</td><td>Relay T08</td><td>TRUE = Connection between X103 T04 (COM) and T08 (NO) is active.<br>FALSE = Connection between X103 T04 (COM) and T08 (NO) is inactive.</td></tr>
<tr><td>15</td><td>Reserved</td><td></td></tr>
</table>
</div>

## P9.3.3 T31 Analog Output Value

## No. 1613

Shows the actual value of the terminal.

**P9.3.4 T33 Analog Input Value** Shows the actual value of the terminal.

**No. 1611**

**P9.3.5 T34 Analog Input Value** Shows the actual value of the terminal.

**No. 1612**

### 7.6.1.2 Digital Inputs/Outputs

**7.6.1.2.1 Input T13 P9.4.1.1 T13 Terminal Mode**

## No. 2015

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital Input</td><td></td></tr>
</table>
</div>

## P9.4.1.2 T13 Signal Inversion No. 2291 Select whether the signal of the terminal is inverted.

## No. 2291

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td></td></tr>
<tr><td>1</td><td>Digital Inverted</td><td></td></tr>
</table>
</div>

**P9.4.1.3 T13 Standard Debounce Filtering Time** Set the standard debounce filtering time for the terminal.

## No. 2024

<span id="page-144"></span>

![](../_img/p0144-02.png){width=92px}

#### 7.6.1.2.2 Input T14 P9.4.2.1 T14 Terminal Mode

## No. 2016

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital Input</td><td></td></tr>
</table>
</div>

## P9.4.2.2 T14 Signal Inversion No. 2292

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td></td></tr>
<tr><td>1</td><td>Digital Inverted</td><td></td></tr>
</table>
</div>

## P9.4.2.3 T14 Standard Debounce Filtering Time Set the standard debounce filtering time for the terminal.

**7.6.1.2.3 Input T15 P9.4.3.1 T15 Terminal Mode** Select the mode for the terminal.

## No. 2022

## No. 2029

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital Input</td><td></td></tr>
</table>
</div>

## P9.4.3.2 T15 Signal Inversion No. 2295

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td></td></tr>
<tr><td>1</td><td>Digital Inverted</td><td></td></tr>
</table>
</div>

**P9.4.3.3 T15 Standard Debounce Filtering Time** Set the standard debounce filtering time for the terminal.

**No. 2297**

#### 7.6.1.2.4 Input T16

**P9.4.4.1 T16 Terminal Mode** Select the mode for the terminal.

## No. 2298

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital Input</td><td></td></tr>
</table>
</div>

<span id="page-145"></span>

![](../_img/p0145-02.png){width=92px}

## P9.4.4.2 T16 Signal Inversion No. 2296 Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td></td></tr>
<tr><td>1</td><td>Digital Inverted</td><td></td></tr>
</table>
</div>

## P9.4.4.3 T16 Standard Debounce Filtering Time Set the standard debounce filtering time for the terminal.

#### 7.6.1.2.5 Input T17 P9.4.5.1 T17 Terminal Mode

**No. 2017**

**No. 2260**

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital Input</td><td></td></tr>
</table>
</div>

**P9.4.5.2 T17 Signal Inversion No. 2293** Select whether the signal of the terminal is inverted.

## No. 2293

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td></td></tr>
<tr><td>1</td><td>Digital Inverted</td><td></td></tr>
</table>
</div>

**P9.4.5.3 T17 Standard Debounce Filtering Time** Set the standard debounce filtering time for the terminal.

**7.6.1.2.6 Input T18 P9.4.6.1 T18 Terminal Mode** Select the mode for the terminal.

**No. 2018**

**No. 2034**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital Input</td><td></td></tr>
</table>
</div>

**P9.4.6.2 T18 Signal Inversion No. 2294** Select whether the signal of the terminal is inverted.

## No. 2294

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td></td></tr>
<tr><td>1</td><td>Digital Inverted</td><td></td></tr>
</table>
</div>

**P9.4.6.3 T18 Standard Debounce Filtering Time** Set the standard debounce filtering time for the terminal.

<span id="page-146"></span>

![](../_img/p0146-02.png){width=92px}

#### 7.6.1.2.7 Output T21 P9.4.7.1 T21 Terminal Mode No. 4015

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>1</td><td>Digital Output</td><td></td></tr>
</table>
</div>

## P9.4.7.2 T21 Digital Output Type Select the operating logic for the digital output.

## No. 4013

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Tri-state</td><td></td></tr>
<tr><td>1</td><td>Open collector sink (NPN)</td><td></td></tr>
<tr><td>2</td><td>Open collector source (PNP)</td><td></td></tr>
<tr><td>3</td><td>Push pull</td><td></td></tr>
</table>
</div>

#### 7.6.1.2.8 Output T22

## P9.4.8.1 T22 Terminal Mode No. 4016 Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>1</td><td>Digital Output</td><td></td></tr>
</table>
</div>

## P9.4.8.2 T22 Digital Output Type Select the operating logic for the digital output.

## No. 4014

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Tri-state</td><td></td></tr>
<tr><td>1</td><td>Open collector sink (NPN)</td><td></td></tr>
<tr><td>2</td><td>Open collector source (PNP)</td><td></td></tr>
<tr><td>3</td><td>Push pull</td><td></td></tr>
</table>
</div>

### 7.6.1.3 Analog Inputs/Outputs

#### 7.6.1.3.1 Output T31

## P9.5.1.1 T31 Terminal Mode Select the mode for the terminal.

**No. 2019**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>5</td><td>Analog Output</td><td></td></tr>
</table>
</div>

<span id="page-147"></span>

![](../_img/p0147-02.png){width=92px}

## P9.5.1.2 T31 Terminal Type No. 2284

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Voltage</td><td></td></tr>
<tr><td>2</td><td>Current</td><td></td></tr>
</table>
</div>

**P9.5.1.3 T31 Minimum Value No. 2283** Set the voltage or current representing 0% of the signal.

## P9.5.1.4 T31 Maximum Value No. 2282

Set the voltage or current representing 100% of the signal.

**7.6.1.3.2 Input T33** P9.5.2.1 T33 Terminal Mode Select the mode for the terminal.

No. 2020

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>6</td><td>Analog Input</td><td></td></tr>
</table>
</div>

## P9.5.2.2 T33 Terminal Type No. 2273 Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Voltage</td><td></td></tr>
<tr><td>2</td><td>Current</td><td></td></tr>
</table>
</div>

**P9.5.2.3 T33 Minimum Value No. 2272** Set the voltage or current representing 0% of the signal.

**P9.5.2.4 T33 Maximum Value No. 2271** Set the voltage or current representing 100% of the signal.

**P9.5.2.5 T33 Filter Time No. 2270**

Set the filter time for the terminal.

**P9.5.2.6 T33 Live Zero Threshold Value No. 2274**

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter **No. 4555 Live Zero Response** .

## P9.5.2.7 T33 Live Zero Timeout Value No. 2275

Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter **No. 4555 Live Zero Response** .

<span id="page-148"></span>

![](../_img/p0148-02.png){width=92px}

#### 7.6.1.3.3 Input T34

**P9.5.3.1 T34 Terminal Mode** Select the mode for the terminal.

## No. 2021

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>6</td><td>Analog Input</td><td></td></tr>
</table>
</div>

## P9.5.3.2 T34 Terminal Type No. 2279 Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Voltage</td><td></td></tr>
<tr><td>2</td><td>Current</td><td></td></tr>
</table>
</div>

**P9.5.3.3 T34 Minimum Value No. 2278** Set the voltage or current representing 0% of the signal.

**P9.5.3.4 T34 Maximum Value No. 2277**

Set the voltage or current representing 100% of the signal.

## P9.5.3.5 T34 Filter Time No. 2276

Set the filter time for the terminal.

**P9.5.3.6 T34 Live Zero Threshold Value No. 2280**

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter **No. 4555 Live Zero Response** .

## P9.5.3.7 T34 Live Zero Timeout Value No. 2281

Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter **No. 4555 Live Zero Response** .

## 7.6.2 Temperature Measurement

This group and its subgroups appear only if a Temperature Measurement OC7T0 option is included in the converter. This menu appears as many times as there are these options in the system. Each menu and its parameters have the suffix of their option slot.

### 7.6.2.1 Temperature Measurement Status

## P9.3.2 T4 Temperature Value No. 4040

Shows the measured temperature of the terminal.

**P9.3.3 T8 Temperature Value No. 4041** Shows the measured temperature of the terminal.

**P9.3.4 T12 Temperature Value No. 4042** Shows the measured temperature of the terminal.

<span id="page-149"></span>

![](../_img/p0149-02.png){width=92px}

## P9.3.5 T16 Temperature Value

## No. 4043

Shows the measured temperature of the terminal.

## P9.3.6 T20 Temperature Value

## No. 4044

Shows the measured temperature of the terminal.

### 7.6.2.2 Temperature inputs

#### 7.6.2.2.1 Input T4 P9.4.1.1 T4 Terminal Mode

## No. 4045

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td></td></tr>
</table>
</div>

## P9.4.1.2 T4 Connection Type No. 4046 Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>2</td><td>2-wire</td><td></td></tr>
<tr><td>3</td><td>3-wire</td><td></td></tr>
<tr><td>4</td><td>4-wire</td><td></td></tr>
</table>
</div>

## P9.4.1.3 T4 Temperature Sensor Type No. 4047 Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>1</td><td>Pt100</td><td></td></tr>
<tr><td>2</td><td>2xPt100</td><td></td></tr>
<tr><td>3</td><td>3xPt100</td><td></td></tr>
<tr><td>4</td><td>Pt1000</td><td></td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td></td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td></td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td></td></tr>
<tr><td>8</td><td>KTY84-151</td><td></td></tr>
<tr><td>9</td><td>KTY84-152</td><td></td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td></td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td></td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td></td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td></td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td></td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td></td></tr>
</table>
</div>

<span id="page-150"></span>

![](../_img/p0150-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>16</td><td>KTY81/82-221</td><td></td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td></td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td></td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td></td></tr>
</table>
</div>

## P9.4.1.4 T4 Offset

## No. 4048

Set the offset of the temperature measured.

#### 7.6.2.2.2 Input T8

## P9.4.2.1 T8 Terminal Mode

## No. 4049

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td></td></tr>
</table>
</div>

## P9.4.2.2 T8 Connection Type No. 4050 Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>2</td><td>2-wire</td><td></td></tr>
<tr><td>3</td><td>3-wire</td><td></td></tr>
<tr><td>4</td><td>4-wire</td><td></td></tr>
</table>
</div>

**P9.4.2.3 T8 Temperature Sensor Type No. 4051** Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>1</td><td>Pt100</td><td></td></tr>
<tr><td>2</td><td>2xPt100</td><td></td></tr>
<tr><td>3</td><td>3xPt100</td><td></td></tr>
<tr><td>4</td><td>Pt1000</td><td></td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td></td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td></td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td></td></tr>
<tr><td>8</td><td>KTY84-151</td><td></td></tr>
<tr><td>9</td><td>KTY84-152</td><td></td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td></td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td></td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td></td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td></td></tr>
</table>
</div>

<span id="page-151"></span>

![](../_img/p0151-01.png){width=92px}

#### Application Guide

![](../_img/p0151-03.png){width=660px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>14</td><td>KTY81/82-152</td><td></td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td></td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td></td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td></td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td></td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td></td></tr>
</table>
</div>

### P9.4.2.4 T8 Offset No. 4052 Set the offset of the temperature measured.

#### 7.6.2.2.3 Input T12

**P9.4.3.1 T12 Terminal Mode**

### No. 4053

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td></td></tr>
</table>
</div>

### P9.4.3.2 T12 Connection Type Select the connection type for the sensor.

### No. 4054

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>2</td><td>2-wire</td><td></td></tr>
<tr><td>3</td><td>3-wire</td><td></td></tr>
<tr><td>4</td><td>4-wire</td><td></td></tr>
</table>
</div>

<span id="page-152"></span>

![](../_img/p0152-02.png){width=92px}

### P9.4.3.3 T12 Temperature Sensor Type No. 4055 Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>1</td><td>Pt100</td><td></td></tr>
<tr><td>2</td><td>2xPt100</td><td></td></tr>
<tr><td>3</td><td>3xPt100</td><td></td></tr>
<tr><td>4</td><td>Pt1000</td><td></td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td></td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td></td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td></td></tr>
<tr><td>8</td><td>KTY84-151</td><td></td></tr>
<tr><td>9</td><td>KTY84-152</td><td></td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td></td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td></td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td></td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td></td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td></td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td></td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td></td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td></td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td></td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td></td></tr>
</table>
</div>

### P9.4.3.4 T12 Offset No. 4056

Set the offset of the temperature measured.

#### 7.6.2.2.4 Input T16

### P9.4.4.1 T16 Terminal Mode

### No. 2298

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td></td></tr>
</table>
</div>

### P9.4.4.2 T16 Connection Type No. 4058 Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>2</td><td>2-wire</td><td></td></tr>
<tr><td>3</td><td>3-wire</td><td></td></tr>
<tr><td>4</td><td>4-wire</td><td></td></tr>
</table>
</div>

<span id="page-153"></span>

![](../_img/p0153-02.png){width=92px}

### P9.4.4.3 T16 Temperature Sensor Type No. 4059 Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>1</td><td>Pt100</td><td></td></tr>
<tr><td>2</td><td>2xPt100</td><td></td></tr>
<tr><td>3</td><td>3xPt100</td><td></td></tr>
<tr><td>4</td><td>Pt1000</td><td></td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td></td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td></td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td></td></tr>
<tr><td>8</td><td>KTY84-151</td><td></td></tr>
<tr><td>9</td><td>KTY84-152</td><td></td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td></td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td></td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td></td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td></td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td></td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td></td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td></td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td></td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td></td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td></td></tr>
</table>
</div>

### P9.4.4.4 T16 Offset No. 4060

Set the offset of the temperature measured.

#### 7.6.2.2.5 Input T20

### P9.4.5.1 T20 Terminal Mode

### No. 4017

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>7</td><td>Temperature input</td><td></td></tr>
</table>
</div>

### P9.4.5.2 T20 Connection Type No. 4062 Select the connection type for the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>2</td><td>2-wire</td><td></td></tr>
<tr><td>3</td><td>3-wire</td><td></td></tr>
<tr><td>4</td><td>4-wire</td><td></td></tr>
</table>
</div>

<span id="page-154"></span>

![](../_img/p0154-02.png){width=92px}

### P9.4.5.3 T20 Temperature Sensor Type No. 4063 Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td></td></tr>
<tr><td>1</td><td>Pt100</td><td></td></tr>
<tr><td>2</td><td>2xPt100</td><td></td></tr>
<tr><td>3</td><td>3xPt100</td><td></td></tr>
<tr><td>4</td><td>Pt1000</td><td></td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td></td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td></td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td></td></tr>
<tr><td>8</td><td>KTY84-151</td><td></td></tr>
<tr><td>9</td><td>KTY84-152</td><td></td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td></td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td></td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td></td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td></td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td></td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td></td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td></td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td></td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td></td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td></td></tr>
</table>
</div>

### P9.4.5.4 T20 Offset No. 4064

Set the offset of the temperature measured.

## 7.6.3 Voltage Measurement

This group and its subgroups appear only if a Voltage Measurement OC7V0 option is included in the converter. This menu appears as many times as there are these options in the system. Each menu and its parameters have the suffix of their option slot.

### 7.6.3.1 Voltage Measurement Status

### P9.3.1 X52 Voltage No. 4086

Shows the voltage vector length in the external voltage measurement board channel X52.

### P9.3.2 X52 Frequency No. 4087

Shows the frequency in the external voltage measurement board channel X52.

### P9.3.3 X52 Phase Diff. No. 4088

Shows the phase difference between external voltage measurement board channel X52 phase and the control's coordinate system.

### P9.3.4 X52 Voltage L1

### No. 4082

<span id="page-155"></span>

![](../_img/p0155-02.png){width=92px}

Shows the voltage of pin L1 of connector X52 of the external voltage measurement board.

### P9.3.5 X52 Voltage L3 No. 4083

Shows the voltage of pin L3 of connector X52 of the external voltage measurement board.

### P9.3.6 X53 Voltage No. 4089

Shows the voltage vector length in the external voltage measurement board channel X53.

### P9.3.7 X53 Frequency

### No. 4090

Shows the frequency in the external voltage measurement board channel X53.

### P9.3.8 X53 Phase Diff.

### No. 4091

Shows the phase difference between external voltage measurement board channel X53 phase and control's coordinate system.

### P9.3.9 X53 Voltage L1 No. 4084

Shows the voltage of pin L1 of connector X53 of the external voltage measurement board.

### P9.3.10

**X53 Voltage L3**

### No. 4085

Shows the voltage of pin L3 of connector X53 of the external voltage measurement board.

### 7.6.3.2 Voltage Input X52

### P9.4.1 X52 Terminal Mode No. 4099

Select operation mode of terminals on connector X52.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>Connector X52 does not measure anything.</td></tr>
<tr><td>1</td><td>AC Voltage</td><td>Connector X52 is configured to measure AC voltage.</td></tr>
<tr><td>2</td><td>DC Voltage</td><td>Connector X52 is configured to measure DC voltage.</td></tr>
</table>
</div>

### P9.4.2 X52 Terminal Voltage Range No. 4100

Set the terminal voltage range for voltage measurement option connector X52.

### P9.4.3 X52 Meas. Transformer Grid-Side Voltage No. 4101

Set the grid-side winding nominal voltage of measurement transformer connected to voltage measurement option X52.

### P9.4.4 X52 Meas. Transformer Converter-Side Voltage

### No. 4102

Set the converter-side winding nominal voltage of measurement transformer connected to voltage measurement option X52.

### P9.4.5 X52 Meas. Transformer Phase Shift No. 4103

Set the phase shift of converter-side voltage to grid-side voltage of measurement transformer connected to voltage measurement option X52. Positive values (counterclockwise) phase-lead. Negative values (clockwise) phase-lag.

<span id="page-156"></span>

![](../_img/p0156-02.png){width=92px}

### 7.6.3.3 Voltage Input X53

### P9.5.1 X53 Terminal Mode No. 4104

Select the operation mode of terminals on connector X53.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>Connector X53 does not measure anything.</td></tr>
<tr><td>1</td><td>AC Voltage</td><td>Connector X53 is configured to measure AC voltage.</td></tr>
<tr><td>2</td><td>DC Voltage</td><td>Connector X53 is configured to measure DC voltage.</td></tr>
</table>
</div>

### P9.5.2 X53 Terminal Voltage Range

### No. 4105

Set the terminal voltage range for voltage measurement option connector X53.

### P9.5.3 X53 Meas. Transformer Grid-Side Voltage No. 4106

Set the grid-side winding nominal voltage of measurement transformer connected to voltage measurement option X53.

### P9.5.4 X53 Meas. Transformer Converter-Side Voltage No. 4107

Set the converter-side winding nominal voltage of measurement transformer connected to voltage measurement option X53.

### P9.5.5 X53 Meas. Transformer Phase Shift No. 4108

Set the phase shift of converter-side voltage to grid-side voltage of measurement transformer connected to voltage measurement option X53. Positive values (counterclockwise) phase-lead. Negative values (clockwise) phase-lag.
