# Group 5.34 Auxiliary PID Controller

Group 5.34.1 Controller 1

Group 5.34.1.1 Auxiliary PID Ctrl. Status

### P 5.34.1.1.1 Auxiliary PID Controller Output

Shows the actual output of the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6182</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.1.1.2 Auxiliary PID Reference

Shows the auxiliary PID reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6180</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

<span id="page-234"></span>

### P 5.34.1.1.3 Auxiliary PID Feedback

Shows the auxiliary PID feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6179</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.1.1.4 On Reference

Indicates if the controlled process is operating on the current reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6187</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.1.1.5 Auxiliary PID On Reference Output

Select an output for indicating if the auxiliary process is operating on the current reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6557</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.1.2 General Settings

### P 5.34.1.2.1 Enable Auxiliary PID Controller

Enable the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6172</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.34.1.2.2 On Reference Tolerance

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6185</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.2.3 Analog Output Terminal

Select the output terminal for the auxiliary PID controller.

<span id="page-235"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6181</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.2.4 Controller Input Max.

Sets the maximum value used for normalization of Reference and Feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6183</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.2.5 Controller Input Min.

Sets the minimum value used for normalization of Reference and Feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6184</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.2.6 Auxiliary PID Controller Unit

Select the unit of the auxiliary PID controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>31 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6186</td><td><strong>Unit:</strong></td><td>–</td></tr>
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
<tr><td>5</td><td>l/min</td><td>Liters per minute.</td></tr>
<tr><td>6</td><td>l/h</td><td>Liters per hour.</td></tr>
<tr><td>7</td><td>m³/s</td><td>Cubic meters per second.</td></tr>
<tr><td>8</td><td>m³/min</td><td>Cubic meters per minute.</td></tr>
<tr><td>9</td><td>m³/h</td><td>Cubic meters per hour.</td></tr>
<tr><td>10</td><td>U.S. gallon/s (GPS)</td><td>U.S. gallons per second.</td></tr>
<tr><td>11</td><td>U.S. gallon/min (GPM)</td><td>U.S. gallons per minute.</td></tr>
<tr><td>12</td><td>U.S. gallon/h (GPH)</td><td>U.S. gallons per hour.</td></tr>
</table>
</div>

![](../../_img/p0235-13.png){width=720px}

<span id="page-236"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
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

### P 5.34.1.2.7 Auxiliary PID Controller Type

Select the type of the auxiliary PID controller. The selection affects the list of the available auxiliary PID controller units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6193</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

## Group 5.34.1.3 Reference

### P 5.34.1.3.1 Reference Source

<span id="page-237"></span>

Select the source of the reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Analog Reference Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6169</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Analog Reference Input</td><td>Use the reference from I/O.</td></tr>
<tr><td>1</td><td>Preset Reference</td><td>Set a preset as the reference.</td></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
</table>
</div>

### P 5.34.1.3.2 Preset Reference

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6170</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.3.3 Analog Input Reference

Select the input or a predefined fixed value for the setpoint.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6165</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.3.4 Analog Input Reference Max.

Set the maximum reference for the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6167</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.3.5 Analog Input Reference Min.

Set the minimum reference for the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6168</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.3.6 Reference Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter. Relevant if the reference signal fluctuates or is noisy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6171</td><td><strong>Unit:</strong></td><td>ms</td></tr>
</table>
</div>

![](../../_img/p0237-20.png){width=720px}

<span id="page-238"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.1.4 Feedback

### P 5.34.1.4.1 Feedback Type

Select the type of feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Analog Feedback Terminal)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6174</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Analog Feedback Terminal</td><td></td></tr>
<tr><td>1</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
</table>
</div>

### P 5.34.1.4.2 Analog Input Feedback

Select the input or a predefined fixed value for the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6173</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.4.3 Analog Input Feedback Max.

Set the maximum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6175</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.4.4 Analog Input Feedback Min.

Set the minimum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6176</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.4.5 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6178</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-239"></span>

## Group 5.34.1.5 PID

### P 5.34.1.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6190</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6192</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.5.3 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6188</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.5.4 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6189</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.1.5.5 PID Inverted

Inverts the output of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6191</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.2 Controller 2

## Group 5.34.2.1 Auxiliary PID Ctrl. Status

### P 5.34.2.1.1 Auxiliary PID Controller Output

Shows the actual output of the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
</table>
</div>

<span id="page-240"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6270</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.2.1.2 Auxiliary PID Reference

Shows the auxiliary PID reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6268</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.2.1.3 Auxiliary PID Feedback

Shows the auxiliary PID feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6267</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.2.1.4 On Reference

Indicates if the controlled process is operating on the current reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6275</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.2.1.5 Auxiliary PID On Reference Output

Select an output for indicating if the auxiliary process is operating on the current reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6282</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.2.2 General Settings

### P 5.34.2.2.1 Enable Auxiliary PID Controller

Enable the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6261</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

P 5.34.2.2.2 On Reference Tolerance

<span id="page-241"></span>

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6273</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.2.3 Analog Output Terminal

Select the output terminal for the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6269</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.2.4 Controller Input Max.

Sets the maximum value used for normalization of Reference and Feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6271</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.2.5 Controller Input Min.

Sets the minimum value used for normalization of Reference and Feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6272</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.2.6 Auxiliary PID Controller Unit

Select the unit of the auxiliary PID controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>31 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6274</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

![](../../_img/p0241-17.png){width=720px}

<span id="page-242"></span>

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

### P 5.34.2.2.7 Auxiliary PID Controller Type

Select the type of the auxiliary PID controller. The selection affects the list of the available auxiliary PID controller units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6281</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-243"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Not Selected</td><td></td></tr>
<tr><td>1</td><td>Pressure Control</td><td></td></tr>
<tr><td>2</td><td>Flow Control</td><td></td></tr>
<tr><td>3</td><td>Temperature Control</td><td></td></tr>
</table>
</div>

## Group 5.34.2.3 Reference

### P 5.34.2.3.1 Reference Source

Select the source of the reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Analog Reference Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6258</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Analog Reference Input</td><td>Use the reference from I/O.</td></tr>
<tr><td>1</td><td>Preset Reference</td><td>Set a preset as the reference.</td></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
</table>
</div>

### P 5.34.2.3.2 Preset Reference

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6259</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.3.3 Analog Input Reference

Select the input or a predefined fixed value for the setpoint.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6255</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.3.4 Analog Input Reference Max.

Set the maximum reference for the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6256</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.34.2.3.5 Analog Input Reference Min.

<span id="page-244"></span>

Set the minimum reference for the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6257</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.3.6 Reference Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter. Relevant if the reference signal fluctuates or is noisy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6260</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.2.4 Feedback

P 5.34.2.4.1 Feedback Type

Select the type of feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Analog Feedback Terminal)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6263</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Analog Feedback Terminal</td><td></td></tr>
<tr><td>1</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
</table>
</div>

### P 5.34.2.4.2 Analog Input Feedback

Select the input or a predefined fixed value for the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6262</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.4.3 Analog Input Feedback Max.

Set the maximum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6264</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.4.4 Analog Input Feedback Min.

Set the minimum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6265</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0244-21.png){width=701px}

<span id="page-245"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.4.5 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6266</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.2.5 PID

### P 5.34.2.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6278</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6280</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.5.3 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6276</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.5.4 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6277</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.2.5.5 PID Inverted

Inverts the output of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6279</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0245-20.png){width=720px}

<span id="page-246"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.3 Controller 3

## Group 5.34.3.1 Auxiliary PID Ctrl. Status

### P 5.34.3.1.1 Auxiliary PID Controller Output

Shows the actual output of the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6300</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.3.1.2 Auxiliary PID Reference

Shows the auxiliary PID reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6298</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.3.1.3 Auxiliary PID Feedback

Shows the auxiliary PID feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6297</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.3.1.4 On Reference

Indicates if the controlled process is operating on the current reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6305</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.34.3.1.5 Auxiliary PID On Reference Output

Select an output for indicating if the auxiliary process is operating on the current reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6322</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.3.2 General Settings

### P 5.34.3.2.1 Enable Auxiliary PID Controller

Enable the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6291</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-247"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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

### P 5.34.3.2.2 On Reference Tolerance

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.01</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6303</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.2.3 Analog Output Terminal

Select the output terminal for the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6299</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.2.4 Controller Input Max.

Sets the maximum value used for normalization of Reference and Feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6301</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.2.5 Controller Input Min.

Sets the minimum value used for normalization of Reference and Feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6302</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.2.6 Auxiliary PID Controller Unit

Select the unit of the auxiliary PID controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>31 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6304</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-248"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>31</td><td>Not Selected</td><td></td></tr>
<tr><td>0</td><td>mbar</td><td>Pressure in millibars.</td></tr>
<tr><td>1</td><td>bar</td><td>Pressure in bars.</td></tr>
<tr><td>2</td><td>Pa</td><td>Pressure in pascals.</td></tr>
<tr><td>3</td><td>kPa</td><td>Pressure in kilopascals.</td></tr>
<tr><td>4</td><td>l/s</td><td>Liters per second.</td></tr>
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

<span id="page-249"></span>

### P 5.34.3.2.7 Auxiliary PID Controller Type

Select the type of the auxiliary PID controller. The selection affects the list of the available auxiliary PID controller units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Not Selected)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6321</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

## Group 5.34.3.3 Reference

### P 5.34.3.3.1 Reference Source

Select the source of the reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Analog Reference Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6288</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Analog Reference Input</td><td>Use the reference from I/O.</td></tr>
<tr><td>1</td><td>Preset Reference</td><td>Set a preset as the reference.</td></tr>
<tr><td>2</td><td>Fieldbus Reference</td><td>Use reference from the fieldbus.</td></tr>
</table>
</div>

### P 5.34.3.3.2 Preset Reference

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6289</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.3.3 Analog Input Reference

Select the input or a predefined fixed value for the setpoint.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6285</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.34.3.3.4 Analog Input Reference Max.

<span id="page-250"></span>

Set the maximum reference for the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6286</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.3.5 Analog Input Reference Min.

Set the minimum reference for the analog input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6287</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.3.6 Reference Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter. Relevant if the reference signal fluctuates or is noisy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6290</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.3.4 Feedback

### P 5.34.3.4.1 Feedback Type

Select the type of feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Analog Feedback Terminal)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6293</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Analog Feedback Terminal</td><td></td></tr>
<tr><td>1</td><td>Fieldbus Feedback</td><td>Use feedback value from the fieldbus.</td></tr>
</table>
</div>

### P 5.34.3.4.2 Analog Input Feedback

Select the input or a predefined fixed value for the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6292</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.4.3 Analog Input Feedback Max.

Set the maximum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6294</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0250-21.png){width=701px}

<span id="page-251"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.4.4 Analog Input Feedback Min.

Set the minimum scaling value of the feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6295</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.4.5 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 30000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6296</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.3.5 PID

### P 5.34.3.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6308</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6320</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.5.3 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6306</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.5.4 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6307</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0251-20.png){width=720px}

<span id="page-252"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.3.5.5 PID Inverted

Inverts the output of the PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6309</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.34.4 Auto Tuning

### P 5.34.6.1 Auxiliary PID Controller Auto Tuning

Enable the auto tuning procedure of the auxiliary PID controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6194</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Controller 1</td><td>Enables the function for auxiliary PID controller 1.</td></tr>
<tr><td>2</td><td>Controller 2</td><td>Enables the function for auxiliary PID controller 2.</td></tr>
<tr><td>3</td><td>Controller 3</td><td>Enables the function for auxiliary PID controller 3.</td></tr>
</table>
</div>

### P 5.34.6.2 Auto Tuning Reference

Set the reference point where the auto tuning is executed. Values are entered in process units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6195</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.34.6.3 Closed Loop Type

Selects the time constant "tau" of your system. It should be set up like this: <10s - FAST PRESSURE, 10-30s - SLOW PRESSURE, 30-600s - FAST TEMPERATURE, >600s - SLOW TEMPERATURE.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10 (Fast Pressure)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6196</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>10</td><td>Fast Pressure</td><td></td></tr>
<tr><td>30</td><td>Slow Pressure</td><td></td></tr>
</table>
</div>

![](../../_img/p0252-18.png){width=701px}

<span id="page-253"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>600</td><td>Fast Temperature</td><td></td></tr>
<tr><td>1800</td><td>Slow Temperature</td><td></td></tr>
</table>
</div>
