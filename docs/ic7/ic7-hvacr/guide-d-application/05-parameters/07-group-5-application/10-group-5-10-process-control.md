# Group 5.10 Process Control

## Process Control Overview

The process controller enables maintaining process parameters such as temperature, pressure, and flow within a specified range or at a desired value. This is achieved by controlling the output frequency of the drive based on continuous measurement of the actual value of the process parameter (feedback) and the comparison of the process parameter with a setpoint.

The gray background of a parameter in the illustration denotes a read-only parameter.

<span id="page-191"></span>

![](../../_img/p0191-01.png){width=682px}

![](../../_img/p0191-02.png){width=135px}

*Figure 89: Process Controller*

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

Group 5.10.1 Process Control Status P 5.10.1.1 On Reference

<span id="page-192"></span>

Indicates if the controlled process is operating on the current reference.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6074|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

### P 5.10.1.2 Process Controller Output

Shows the output speed of the process controller, used as the speed reference for the speed controller.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6075|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.3 Setpoint Value

Shows the actual value of the setpoint.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6092|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.4 Feedback Value

Shows the actual value of the feedback.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6090|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.6 Feedback 1 Value

Shows the actual value of feedback 1.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6080|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.7 Feedback 2 Value

Shows the actual value of feedback 2.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6085|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../../_img/p0192-20.png){width=701px}

<span id="page-193"></span>

### P 5.10.1.8 Feedback 3 Value

Shows the actual value of feedback 3.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6104|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.9 Control Panel Process Reference

Shows the value of the process reference given from the control panel.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6094|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.10 Process Controller Enabled

Indicates whether the process controller is active or not.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6053|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

### P 5.10.1.11 Active Multi Zone

Shows which zone in a multi zone setup is currently controlled.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6386|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Multi-zone control inactive||
|1|Zone 1 active||
|2|Zone 2 active||
|3|Zone 3 active||

### P 5.10.1.12 Final Reference Multi Zone 1

Shows the reference for zone 1 in a multi zone configuration.

|**Default Value:**<br>NA<br>**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|

<span id="page-194"></span>

|**Parameter Number:**<br>6387|**Unit:**|CustomProcessUnit|
|---|---|---|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.10.1.13 Final Reference Multi Zone 2

Shows the reference for zone 2 in a multi zone configuration.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6388|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.1.14 Final Reference Multi Zone 3

Shows the reference for zone 3 in a multi zone configuration.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6389|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.1.15 Wet Bulb Temperature

Shows the calculated Wet Bulb Temperature.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6427|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.16 Dew Point

Dew Point calculated from temperature and humidity.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6431|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.17 Measured Temperature

Shows the temperature measured from the analog input.

|**Default Value:**|NA|**Parameter Type:**|Range (-100000 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6428|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.18 Measured Relative Humidity

Shows the relative humidity measured from the analog input.

|**Default Value:**|NA|**Parameter Type:**|Range (-100000 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6429|**Unit:**|RH%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.19 WBT Temperature Setpoint

<span id="page-195"></span>

Shows the Wet Bulb Temperature and Approach Setpoint.

|**Default Value:**|NA|**Parameter Type:**|Range (-100000 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6430|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.10.1.20 Logic Process Reference

Shows Logic process reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|21112|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.1.21 Process Controller On Reference Output

Select an output for indicating that the process controller is on reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6555|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.10.2 General Settings

### P 5.10.2.1 On Reference Tolerance

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 0.4)|
|---|---|---|---|
|**Parameter Number:**|6050|**Unit:**|PercentageFromFraction|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.2.3 Process Unit

Unit of the process controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

|**Default Value:**|31 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6628|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|31|Not Selected||
|0|mbar|Pressure in millibars.|
|1|bar|Pressure in bars.|
|2|Pa|Pressure in pascals.|
|3|kPa|Pressure in kilopascals.|
|4|l/s|Liters per second.|

![](../../_img/p0195-18.png){width=720px}

<span id="page-196"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|5|l/min|Liters per minute.|
|6|l/h|Liters per hour.|
|7|m³/s|Cubic meters per second.|
|8|m³/min|Cubic meters per minute.|
|9|m³/h|Cubic meters per hour.|
|10|U.S. gallon/s (GPS)|U.S. gallons per second.|
|11|U.S. gallon/min (GPM)|U.S. gallons per minute.|
|12|U.S. gallon/h (GPH)|U.S. gallons per hour.|
|13|in³/s|Cubic inches per second.|
|14|in³/min|Cubic inches per minute.|
|15|in³/h|Cubic inches per hour.|
|16|ft³/s|Cubic feet per second.|
|17|ft³/min|Cubic feet per minute.|
|18|ft³/h|Cubic feet per hour.|
|19|m WG|Meter water gauge.|
|20|mm Hg|Millimeters of mercury.|
|21|°C|Degrees Celcius.|
|22|°F|Degrees Fahrenheit.|
|23|kg/s|Kilograms per second.|
|24|kg/min|Kilograms per minute.|
|25|kg/h|Kilograms per hour.|
|26|t/min|Tons per minute.|
|27|t/h|Tons per hour.|
|28|m/s|Meters per second.|
|29|m/min|Meters per minute.|
|30|m/h|Meters per hour.|
|32|psi|lb/in².|
|33|in WG|Inches of water.|
|34|in Hg|Inches of mercury.|
|35|ft WG|Feet of water.|

### P 5.10.2.4 Process Input Max. Limit

Set the limit for the maximum value of the reference. This parameter is also used for internal controller normalization.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6013|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-197"></span>

### P 5.10.2.5 Process Input Min. Limit

Set the limit for the minimum value of the reference. This parameter is also used for internal controller normalization.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6014|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.2.6 Process Type

Select the type of the process which adapts the list of the available process units.

|**Default Value:**|0 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3133|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Selected||
|1|Pressure Control||
|2|Flow Control||
|3|Temperature Control||

## Group 5.10.3 Process Reference

### P 5.10.3.3 Process Reference 1 Input

Select the input terminal or a predefined fixed value for the process reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6025|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.10.3.4 Process Reference 2 Input

Select the input terminal or a predefined fixed value for the the process reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6026|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.10.3.5 Process Reference 1 Min.

Set the minimum process reference for the input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6047|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.6 Process Reference 1 Max.

<span id="page-198"></span>

Set the maximum process reference for the input.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6048|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.7 Process Reference 2 Min.

Set the minimum process reference for the input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6033|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.8 Process Reference 2 Max.

Set the maximum process reference for the input.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6029|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.9 Preset Process Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

|**Default Value:**|1 (Preset 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6032|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Bit Selection|Use digital inputs to select the preset reference number.|
|1|Preset 1|Use preset 1.|
|2|Preset 2|Use preset 2.|
|3|Preset 3|Use preset 3.|
|4|Preset 4|Use preset 4.|
|5|Preset 5|Use preset 5.|
|6|Preset 6|Use preset 6.|
|7|Preset 7|Use preset 7.|
|8|Preset 8|Use preset 8.|

### P 5.10.3.10 Preset Process Ref. Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6034|**Unit:**|–|

![](../../_img/p0198-17.png){width=701px}

<span id="page-199"></span>

|**Data Type:**<br>UINT<br>5.10.3.11 Preset Process Ref. Bit 1 Input<br>elect the digital input used as bit 1 addressing the preset reference.|**Access Type:**|Read/Write|
|---|---|---|
|**Default Value:**<br>–|**Parameter Type:**|Selection|
|**Parameter Number:**<br>6035|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.10.3.11 Preset Process Ref. Bit 1 Input

Select the digital input used as bit 1 addressing the preset reference.

### P 5.10.3.12 Preset Process Ref. Bit 2 Input

Select the digital input used as bit 2 addressing the preset reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6036|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.10.3.13 Preset Process Ref. 1

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6037|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.14 Preset Process Ref. 2

Set the value of the preset reference.

|**Default Value:**|2|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6038|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.15 Preset Process Ref. 3

Set the value of the preset reference.

|**Default Value:**|3|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6039|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.16 Preset Process Ref. 4

Set the value of the preset reference.

|**Default Value:**|4|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6040|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.10.3.17 Preset Process Ref. 5

<span id="page-200"></span>

|**Default Value:**|5|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6041|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.18 Preset Process Ref. 6

Set the value of the preset reference.

|**Default Value:**|6|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6042|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.19 Preset Process Ref. 7

Set the value of the preset reference.

|**Default Value:**|7|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6043|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.20 Preset Process Ref. 8

Set the value of the preset reference.

|**Default Value:**|8|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6044|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.23 Process Ref. Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 30000.00)|
|---|---|---|---|
|**Parameter Number:**|6083|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.24 Process Controller Start Speed

Set the start speed of the process controller.

|**Default Value:**|–|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6056|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.3.26 Fieldbus Process Reference Scale

Set the fieldbus reference scale equal to 100% reference.

|**Default Value:**<br>10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|
|**Parameter Number:**<br>6030|**Unit:**|CustomProcessUnit|

![](../../_img/p0200-21.png){width=701px}

<span id="page-201"></span>

|**Data Type:**|REAL|**Access Type:**<br>Read/Write|
|---|---|---|
|Group 5.10.4 Feed<br>5.10.4.1 Feedback<br>elect the function to<br>**Default Value:**|back<br>Mode<br>combine feedback 1 and feedback 2.<br>0 (Feedback 1)|**Parameter Type:**<br>Selection|
|**Parameter Number:**|6106|**Unit:**<br>–|
|**Data Type:**|UINT|**Access Type:**<br>Read/Write|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**|
|0|Feedback 1|Use value from feedback source 1 only.|
|1|Feedback 2|Use value from feedback source 2 only.|
|2|Feedback 3||
|3|Sum (All Active Feedbacks)||
|4|Difference (Feedback 1 - Feedback 2)||
|5|Minimum (All active feedbacks)||
|6|Maximum (All active feedbacks)||
|7|Average (All active feedbacks)||
|8|Multi Zone Minimum|In this mode the references in a multi zone configuration are<br>handled as minimum. If one feedback is below its reference, that<br>zone will be actively controlled.|
|9<br>5.10.4.2 Feedback<br>elect the type of feed|Multi Zone Maximum<br>1 Type<br>back.|In this mode the references in a multi zone configuration are<br>handled as maximum. If one feedback is above its reference, that<br>zone will be actively controlled.|
|**Default Value:**|1 (Analog Feedback Terminal)|**Parameter Type:**<br>Selection|
|**Parameter Number:**|6021|**Unit:**<br>–|
|**Data Type:**|UINT|**Access Type:**<br>Read/Write|

## Group 5.10.4 Feedback P 5.10.4.1 Feedback Mode

Select the function to combine feedback 1 and feedback 2.

The following are the selections for the parameter.

### P 5.10.4.2 Feedback 1 Type

Select the type of feedback.

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Feedback disabled||
|1|Analog Feedback Terminal|Use feedback value from the analog input.|
|2|Fieldbus Feedback|Use feedback value from the fieldbus.|
|3|Converted Signal 1|Readout from Signal Converter 1.|
|4|Converted Signal 2|Readout from Signal Converter 2.|
|5|Converted Signal 3|Readout from Signal Converter 3.|

![](../../_img/p0201-09.png){width=720px}

<span id="page-202"></span>

### P 5.10.4.3 Feedback 1 Maximum Scaling

Set the maximum scaling value of the feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6015|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.4.4 Feedback 1 Minimum Scaling

Set the minimum scaling value of the feedback.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6016|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.4.5 Analog Input Feedback 1

Select the input or a predefined fixed value for the feedback.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6027|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.10.4.7 Feedback 2 Type

Select the type of feedback.

|**Default Value:**|0 (Feedback disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6022|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Feedback disabled||
|1|Analog Feedback Terminal|Use feedback value from the analog input.|
|2|Fieldbus Feedback|Use feedback value from the fieldbus.|
|3|Converted Signal 1|Readout from Signal Converter 1.|
|4|Converted Signal 2|Readout from Signal Converter 2.|
|5|Converted Signal 3|Readout from Signal Converter 3.|

### P 5.10.4.8 Feedback 2 Maximum Scaling

Set the maximum scaling value of the feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6017|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-203"></span>

### P 5.10.4.9 Feedback 2 Minimum Scaling

Set the minimum scaling value of the feedback.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6018|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.4.10 Analog Input Feedback 2

Set the input for the feedback.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6028|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.10.4.12 Feedback 3 Type

Select the type of feedback.

|**Default Value:**|0 (Feedback disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6105|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Feedback disabled||
|1|Analog Feedback Terminal|Use feedback value from the analog input.|
|2|Fieldbus Feedback|Use feedback value from the fieldbus.|
|3|Converted Signal 1|Readout from Signal Converter 1.|
|4|Converted Signal 2|Readout from Signal Converter 2.|
|5|Converted Signal 3|Readout from Signal Converter 3.|

### P 5.10.4.13 Feedback 3 Maximum Scaling

Set the maximum scaling value of the feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6102|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.4.14 Feedback 3 Minimum Scaling

Set the minimum scaling value of the feedback.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6103|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-204"></span>

### P 5.10.4.15 Analog Input Feedback 3

Set the input for the feedback.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6100|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.10.4.17 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

|**Default Value:**|100.00|**Parameter Type:**|Range (0.00 — 30000.00)|
|---|---|---|---|
|**Parameter Number:**|6084|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.10.5 PID Controller

### P 5.10.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6065|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6058|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.5.4 Anti-windup

Enable Anti-windup, which ceases the regulation of an error when the minimum or maximum speed is reached.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6061|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.10.5.5 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

<span id="page-205"></span>

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6068|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.5.6 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

|**Default Value:**|1|**Parameter Type:**|Range (1 — 100)|
|---|---|---|---|
|**Parameter Number:**|6069|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.5.7 PID Inverted

Inverts the output of the PID controller.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6066|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

## Group 5.10.7 Auto Tuning

### P 5.10.7.1 Process Controller Auto Tuning

Enables the auto tuning procedure of the process controller. Requires start signal and returns to false after completion.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6901|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.10.7.2 Auto Tuning Reference

Set the reference point where the auto tuning is executed. Values are entered in process units.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6902|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0205-19.png){width=720px}

<span id="page-206"></span>

### P 5.10.7.3 Closed Loop Type

Selects the time constant "tau" of your system. It should be set up like this: <10s - FAST PRESSURE, 10-30s - SLOW PRESSURE, 30-600s - FAST TEMPERATURE, >600s - SLOW TEMPERATURE.

|**Default Value:**|10 (Fast Pressure)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7000|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|10|Fast Pressure||
|30|Slow Pressure||
|600|Fast Temperature||
|1800|Slow Temperature||

## Group 5.10.8 Multi Zone

### P 5.10.8.1 Multi Zone Reference 1

Set the reference for zone 1 in a multi zone configuration.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6383|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.8.2 Multi Zone Reference 2

Set the reference for zone 2 in a multi zone configuration.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6384|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.8.3 Multi Zone Reference 3

Set the reference for zone 3 in a multi zone configuration.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6385|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.10.9 Wet Bulb Temperature

### P 5.10.9.1 Relative Humidity Analog Input

Set the analog input terminal for the relative humidity measurement.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6420|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

![](../../_img/p0206-20.png){width=701px}

<span id="page-207"></span>

### P 5.10.9.2 Relative Humidity Max. Scaling

Set the maximum scaling value of the analog signal. The value should match the maximum output value of the sensor.

|**Default Value:**|100|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6423|**Unit:**|RH%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.9.3 Relative Humidity Min. Scaling

Set the minimum scaling value of the analog signal. The value should match the minimum output value of the sensor.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6424|**Unit:**|RH%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.9.4 Temperature Analog Input

Set the analog input terminal for the temperature measurement.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6421|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.10.9.5 Temperature Input Max. Scaling

Set the maximum scaling value of the analog signal. The value should match the maximum output value of the sensor.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6425|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.9.6 Temperature Input Min. Scaling

Set the minimum scaling value of the analog signal. The value should match the minimum output value of the sensor.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6426|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.10.9.7 Approach Setpoint

Set the approach setpoint, which is added to the Wet Bulb Temperature calculation.

|**Default Value:**|0|**Parameter Type:**|Range (-100000 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6422|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
