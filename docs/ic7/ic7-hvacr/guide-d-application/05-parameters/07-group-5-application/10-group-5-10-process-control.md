# Group 5.10 Process Control

## Process Control Overview

The process controller enables maintaining process parameters such as temperature, pressure, and flow within a specified range or at a desired value. This is achieved by controlling the output frequency of the drive based on continuous measurement of the actual value of the process parameter (feedback) and the comparison of the process parameter with a setpoint.

The gray background of a parameter in the illustration denotes a read-only parameter.

<span id="page-190"></span>

![](../../_img/p0190-01.png){width=682px}

**Figure 88: Process Controller**

The embedded process controller features the following:

- Adjustable proportional gain, integral time, and derivative time

- Auto-tuning of the controller

- Bumpless operation

- 8 preset references

- 2 reference sources which can be combined

- Feedforward control

- Inverse control

- 2 feedback sources (analog inputs and fieldbus)

- Feedback calculations including sum, difference, average, minimum, and maximum

- Anti-windup

- Low-pass filtering of setpoint or feedback

- Status of the most important process parameters

Group 5.10.1 Process Control Status

P 5.10.1.1 On Reference

<span id="page-191"></span>

Indicates if the controlled process is operating on the current reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6074</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>Fixed value - False.</td></tr>
<tr><td>1</td><td>True</td><td>Fixed value - True.</td></tr>
</table>
</div>

### P 5.10.1.2 Process Controller Output

Shows the output speed of the process controller, used as the speed reference for the speed controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6075</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.3 Setpoint Value

Shows the actual value of the setpoint.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6092</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.4 Feedback Value

Shows the actual value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6090</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.6 Feedback 1 Value

Shows the actual value of feedback 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6080</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.7 Feedback 2 Value

Shows the actual value of feedback 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6085</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

![](../../_img/p0191-20.png){width=720px}

<span id="page-192"></span>

### P 5.10.1.8 Feedback 3 Value

Shows the actual value of feedback 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6104</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.9 Control Panel Process Reference

Shows the value of the process reference given from the control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6094</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.10 Process Controller Enabled

Indicates whether the process controller is active or not.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6053</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>Fixed value - False.</td></tr>
<tr><td>1</td><td>True</td><td>Fixed value - True.</td></tr>
</table>
</div>

### P 5.10.1.11 Active Multi Zone

Shows which zone in a multi zone setup is currently controlled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6386</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Multi-zone control inactive</td><td></td></tr>
<tr><td>1</td><td>Zone 1 active</td><td></td></tr>
<tr><td>2</td><td>Zone 2 active</td><td></td></tr>
<tr><td>3</td><td>Zone 3 active</td><td></td></tr>
</table>
</div>

### P 5.10.1.12 Final Reference Multi Zone 1

Shows the reference for zone 1 in a multi zone configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
</table>
</div>

<span id="page-193"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6387</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.1.13 Final Reference Multi Zone 2

Shows the reference for zone 2 in a multi zone configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6388</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.1.14 Final Reference Multi Zone 3

Shows the reference for zone 3 in a multi zone configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6389</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.1.15 Wet Bulb Temperature

Shows the calculated Wet Bulb Temperature.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6427</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.16 Dew Point

Dew Point calculated from temperature and humidity.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6431</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.17 Measured Temperature

Shows the temperature measured from the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-100000 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6428</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.18 Measured Relative Humidity

Shows the relative humidity measured from the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-100000 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6429</td><td><strong>Unit:</strong></td><td>RH%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

P 5.10.1.19 WBT Temperature Setpoint

<span id="page-194"></span>

Shows the Wet Bulb Temperature and Approach Setpoint.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-100000 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6430</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.10.1.20 Logic Process Reference

Shows Logic process reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21112</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.1.21 Process Controller On Reference Output

Select an output for indicating that the process controller is on reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6555</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.10.2 General Settings

### P 5.10.2.1 On Reference Tolerance

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 0.4)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6050</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.2.3 Process Unit

Unit of the process controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>31 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6628</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>31</td><td>Not Selected</td><td></td></tr>
<tr><td>0</td><td>mbar</td><td>Pressure in millibars.</td></tr>
<tr><td>1</td><td>bar</td><td>Pressure in bars.</td></tr>
<tr><td>2</td><td>Pa</td><td>Pressure in pascals.</td></tr>
<tr><td>3</td><td>kPa</td><td>Pressure in kilopascals.</td></tr>
<tr><td>4</td><td>l/s</td><td>Liters per second.</td></tr>
</table>
</div>

![](../../_img/p0194-18.png){width=701px}

<span id="page-195"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>5</td><td>l/min</td><td>Liters per minute.</td></tr>
<tr><td>6</td><td>l/h</td><td>Liters per hour.</td></tr>
<tr><td>7</td><td>m³/s</td><td>Cubic meters per second.</td></tr>
<tr><td>8</td><td>m³/min</td><td>Cubic meters per minute.</td></tr>
<tr><td>9</td><td>m³/h</td><td>Cubic meters per hour.</td></tr>
<tr><td>10</td><td>U.S. gallon/s (GPS)</td><td>U.S. gallons per second.</td></tr>
<tr><td>11</td><td>U.S. gallon/min (GPM)</td><td>U.S. gallons per minute.</td></tr>
<tr><td>12</td><td>U.S. gallon/h (GPH)</td><td>U.S. gallons per hour.</td></tr>
<tr><td>13</td><td>in³/s</td><td>Cubic inches per second.</td></tr>
<tr><td>14</td><td>in³/min</td><td>Cubic inches per minute.</td></tr>
<tr><td>15</td><td>in³/h</td><td>Cubic inches per hour.</td></tr>
<tr><td>16</td><td>ft³/s</td><td>Cubic feet per second.</td></tr>
<tr><td>17</td><td>ft³/min</td><td>Cubic feet per minute.</td></tr>
<tr><td>18</td><td>ft³/h</td><td>Cubic feet per hour.</td></tr>
<tr><td>19</td><td>m WG</td><td>Meter water gauge.</td></tr>
<tr><td>20</td><td>mm Hg</td><td>Millimeters of mercury.</td></tr>
<tr><td>21</td><td>°C</td><td>Degrees Celcius.</td></tr>
<tr><td>22</td><td>°F</td><td>Degrees Fahrenheit.</td></tr>
<tr><td>23</td><td>kg/s</td><td>Kilograms per second.</td></tr>
<tr><td>24</td><td>kg/min</td><td>Kilograms per minute.</td></tr>
<tr><td>25</td><td>kg/h</td><td>Kilograms per hour.</td></tr>
<tr><td>26</td><td>t/min</td><td>Tons per minute.</td></tr>
<tr><td>27</td><td>t/h</td><td>Tons per hour.</td></tr>
<tr><td>28</td><td>m/s</td><td>Meters per second.</td></tr>
<tr><td>29</td><td>m/min</td><td>Meters per minute.</td></tr>
<tr><td>30</td><td>m/h</td><td>Meters per hour.</td></tr>
<tr><td>32</td><td>psi</td><td>lb/in².</td></tr>
<tr><td>33</td><td>in WG</td><td>Inches of water.</td></tr>
<tr><td>34</td><td>in Hg</td><td>Inches of mercury.</td></tr>
<tr><td>35</td><td>ft WG</td><td>Feet of water.</td></tr>
</table>
</div>

### P 5.10.2.4 Process Input Max. Limit

Set the limit for the maximum value of the reference. This parameter is also used for internal controller normalization.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6013</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-196"></span>

### P 5.10.2.5 Process Input Min. Limit

Set the limit for the minimum value of the reference. This parameter is also used for internal controller normalization.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6014</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.2.6 Process Type

Select the type of the process which adapts the list of the available process units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3133</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Not Selected</td><td></td></tr>
<tr><td>1</td><td>Pressure Control</td><td></td></tr>
<tr><td>2</td><td>Flow Control</td><td></td></tr>
<tr><td>3</td><td>Temperature Control</td><td></td></tr>
</table>
</div>

## Group 5.10.3 Process Reference

### P 5.10.3.3 Process Reference 1 Input

Select the input terminal or a predefined fixed value for the process reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6025</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.4 Process Reference 2 Input

Select the input terminal or a predefined fixed value for the the process reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6026</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.5 Process Reference 1 Min.

Set the minimum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6047</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.6 Process Reference 1 Max.

<span id="page-197"></span>

Set the maximum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6048</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.7 Process Reference 2 Min.

Set the minimum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6033</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.8 Process Reference 2 Max.

Set the maximum process reference for the input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6029</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.9 Preset Process Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Preset 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6032</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Bit Selection</td><td>Use digital inputs to select the preset reference number.</td></tr>
<tr><td>1</td><td>Preset 1</td><td>Use preset 1.</td></tr>
<tr><td>2</td><td>Preset 2</td><td>Use preset 2.</td></tr>
<tr><td>3</td><td>Preset 3</td><td>Use preset 3.</td></tr>
<tr><td>4</td><td>Preset 4</td><td>Use preset 4.</td></tr>
<tr><td>5</td><td>Preset 5</td><td>Use preset 5.</td></tr>
<tr><td>6</td><td>Preset 6</td><td>Use preset 6.</td></tr>
<tr><td>7</td><td>Preset 7</td><td>Use preset 7.</td></tr>
<tr><td>8</td><td>Preset 8</td><td>Use preset 8.</td></tr>
</table>
</div>

### P 5.10.3.10 Preset Process Ref. Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6034</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0197-17.png){width=720px}

<span id="page-198"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.11 Preset Process Ref. Bit 1 Input

Select the digital input used as bit 1 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6035</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.12 Preset Process Ref. Bit 2 Input

Select the digital input used as bit 2 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6036</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.13 Preset Process Ref. 1

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6037</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.14 Preset Process Ref. 2

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6038</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.15 Preset Process Ref. 3

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6039</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.16 Preset Process Ref. 4

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6040</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.10.3.17 Preset Process Ref. 5

<span id="page-199"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6041</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.18 Preset Process Ref. 6

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6042</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.19 Preset Process Ref. 7

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>7</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6043</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.20 Preset Process Ref. 8

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>8</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6044</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.23 Process Ref. Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6083</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.24 Process Controller Start Speed

Set the start speed of the process controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6056</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.3.26 Fieldbus Process Reference Scale

Set the fieldbus reference scale equal to 100% reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6030</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
</table>
</div>

![](../../_img/p0199-21.png){width=720px}

<span id="page-200"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.10.4 Feedback P 5.10.4.1 Feedback Mode

Select the function to combine feedback 1 and feedback 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Feedback 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6106</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Feedback 1</td><td>Use value from feedback source 1 only.</td></tr>
<tr><td>1</td><td>Feedback 2</td><td>Use value from feedback source 2 only.</td></tr>
<tr><td>2</td><td>Feedback 3</td><td></td></tr>
<tr><td>3</td><td>Sum (All Active Feedbacks)</td><td></td></tr>
<tr><td>4</td><td>Difference (Feedback 1 - Feedback 2)</td><td></td></tr>
<tr><td>5</td><td>Minimum (All active feedbacks)</td><td></td></tr>
<tr><td>6</td><td>Maximum (All active feedbacks)</td><td></td></tr>
<tr><td>7</td><td>Average (All active feedbacks)</td><td></td></tr>
<tr><td>8</td><td>Multi Zone Minimum</td><td>In this mode the references in a multi zone configuration are handled as minimum. If one feedback is below its reference, that zone will be actively controlled.</td></tr>
<tr><td>9</td><td>Multi Zone Maximum</td><td>In this mode the references in a multi zone configuration are handled as maximum. If one feedback is above its reference, that zone will be actively controlled.</td></tr>
</table>
</div>

### P 5.10.4.2 Feedback 1 Type

Select the type of feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Analog Feedback Terminal)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6021</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Feedback disabled</td><td></td></tr>
<tr><td>1</td><td>Analog Feedback Terminal</td><td>Use feedback value from the analog input.</td></tr>
<tr><td>2</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
<tr><td>3</td><td>Converted Signal 1</td><td>Readout from Signal Converter 1.</td></tr>
<tr><td>4</td><td>Converted Signal 2</td><td>Readout from Signal Converter 2.</td></tr>
<tr><td>5</td><td>Converted Signal 3</td><td>Readout from Signal Converter 3.</td></tr>
</table>
</div>

![](../../_img/p0200-11.png){width=701px}

<span id="page-201"></span>

### P 5.10.4.3 Feedback 1 Maximum Scaling

Set the maximum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6015</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.4.4 Feedback 1 Minimum Scaling

Set the minimum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6016</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.4.5 Analog Input Feedback 1

Select the input or a predefined fixed value for the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6027</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.4.7 Feedback 2 Type

Select the type of feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Feedback disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6022</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Feedback disabled</td><td></td></tr>
<tr><td>1</td><td>Analog Feedback Terminal</td><td>Use feedback value from the analog input.</td></tr>
<tr><td>2</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
<tr><td>3</td><td>Converted Signal 1</td><td>Readout from Signal Converter 1.</td></tr>
<tr><td>4</td><td>Converted Signal 2</td><td>Readout from Signal Converter 2.</td></tr>
<tr><td>5</td><td>Converted Signal 3</td><td>Readout from Signal Converter 3.</td></tr>
</table>
</div>

### P 5.10.4.8 Feedback 2 Maximum Scaling

Set the maximum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6017</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-202"></span>

### P 5.10.4.9 Feedback 2 Minimum Scaling

Set the minimum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6018</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.4.10 Analog Input Feedback 2

Set the input for the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6028</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.4.12 Feedback 3 Type

Select the type of feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Feedback disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6105</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Feedback disabled</td><td></td></tr>
<tr><td>1</td><td>Analog Feedback Terminal</td><td>Use feedback value from the analog input.</td></tr>
<tr><td>2</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
<tr><td>3</td><td>Converted Signal 1</td><td>Readout from Signal Converter 1.</td></tr>
<tr><td>4</td><td>Converted Signal 2</td><td>Readout from Signal Converter 2.</td></tr>
<tr><td>5</td><td>Converted Signal 3</td><td>Readout from Signal Converter 3.</td></tr>
</table>
</div>

### P 5.10.4.13 Feedback 3 Maximum Scaling

Set the maximum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6102</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.4.14 Feedback 3 Minimum Scaling

Set the minimum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6103</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-203"></span>

### P 5.10.4.15 Analog Input Feedback 3

Set the input for the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6100</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.4.17 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6084</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.10.5 PID Controller

### P 5.10.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6065</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6058</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.5.4 Anti-windup

Enable Anti-windup, which ceases the regulation of an error when the minimum or maximum speed is reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6061</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.10.5.5 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

<span id="page-204"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6068</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.5.6 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6069</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.5.7 PID Inverted

Inverts the output of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6066</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

## Group 5.10.7 Auto Tuning

### P 5.10.7.1 Process Controller Auto Tuning

Enables the auto tuning procedure of the process controller. Requires start signal and returns to false after completion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6901</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.10.7.2 Auto Tuning Reference

Set the reference point where the auto tuning is executed. Values are entered in process units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6902</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0204-19.png){width=701px}

<span id="page-205"></span>

### P 5.10.7.3 Closed Loop Type

Selects the time constant "tau" of your system. It should be set up like this: <10s - FAST PRESSURE, 10-30s - SLOW PRESSURE, 30-600s - FAST TEMPERATURE, >600s - SLOW TEMPERATURE.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10 (Fast Pressure)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7000</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>10</td><td>Fast Pressure</td><td></td></tr>
<tr><td>30</td><td>Slow Pressure</td><td></td></tr>
<tr><td>600</td><td>Fast Temperature</td><td></td></tr>
<tr><td>1800</td><td>Slow Temperature</td><td></td></tr>
</table>
</div>

## Group 5.10.8 Multi Zone

### P 5.10.8.1 Multi Zone Reference 1

Set the reference for zone 1 in a multi zone configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6383</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.8.2 Multi Zone Reference 2

Set the reference for zone 2 in a multi zone configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6384</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.8.3 Multi Zone Reference 3

Set the reference for zone 3 in a multi zone configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6385</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.10.9 Wet Bulb Temperature

### P 5.10.9.1 Relative Humidity Analog Input

Set the analog input terminal for the relative humidity measurement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6420</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0205-20.png){width=720px}

<span id="page-206"></span>

### P 5.10.9.2 Relative Humidity Max. Scaling

Set the maximum scaling value of the analog signal. The value should match the maximum output value of the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6423</td><td><strong>Unit:</strong></td><td>RH%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.9.3 Relative Humidity Min. Scaling

Set the minimum scaling value of the analog signal. The value should match the minimum output value of the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6424</td><td><strong>Unit:</strong></td><td>RH%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.9.4 Temperature Analog Input

Set the analog input terminal for the temperature measurement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6421</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.9.5 Temperature Input Max. Scaling

Set the maximum scaling value of the analog signal. The value should match the maximum output value of the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6425</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.9.6 Temperature Input Min. Scaling

Set the minimum scaling value of the analog signal. The value should match the minimum output value of the sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6426</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.10.9.7 Approach Setpoint

Set the approach setpoint, which is added to the Wet Bulb Temperature calculation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-100000 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6422</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
