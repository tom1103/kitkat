# Group 5.34 Auxiliary PID Controller

Group 5.34.1 Controller 1

Group 5.34.1.1 Auxiliary PID Ctrl. Status

### P 5.34.1.1.1 Auxiliary PID Controller Output

Shows the actual output of the auxiliary PID controller.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6182|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.34.1.1.2 Auxiliary PID Reference

Shows the auxiliary PID reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6180|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-234"></span>

### P 5.34.1.1.3 Auxiliary PID Feedback

Shows the auxiliary PID feedback.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6179|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.34.1.1.4 On Reference

Indicates if the controlled process is operating on the current reference.

|**Default Value:**|NA|**Parameter Type:**|Range (False — True)|
|---|---|---|---|
|**Parameter Number:**|6187|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

### P 5.34.1.1.5 Auxiliary PID On Reference Output

Select an output for indicating if the auxiliary process is operating on the current reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6557|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.34.1.2 General Settings

### P 5.34.1.2.1 Enable Auxiliary PID Controller

Enable the auxiliary PID controller.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6172|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.34.1.2.2 On Reference Tolerance

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|6185|**Unit:**|PercentageFromFraction|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.2.3 Analog Output Terminal

Select the output terminal for the auxiliary PID controller.

<span id="page-235"></span>

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6181|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.1.2.4 Controller Input Max.

Sets the maximum value used for normalization of Reference and Feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6183|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.2.5 Controller Input Min.

Sets the minimum value used for normalization of Reference and Feedback.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6184|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.2.6 Auxiliary PID Controller Unit

Select the unit of the auxiliary PID controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

|**Default Value:**|31 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6186|**Unit:**|–|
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
|5|l/min|Liters per minute.|
|6|l/h|Liters per hour.|
|7|m³/s|Cubic meters per second.|
|8|m³/min|Cubic meters per minute.|
|9|m³/h|Cubic meters per hour.|
|10|U.S. gallon/s (GPS)|U.S. gallons per second.|
|11|U.S. gallon/min (GPM)|U.S. gallons per minute.|
|12|U.S. gallon/h (GPH)|U.S. gallons per hour.|

![](../../_img/p0235-13.png){width=720px}

<span id="page-236"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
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

### P 5.34.1.2.7 Auxiliary PID Controller Type

Select the type of the auxiliary PID controller. The selection affects the list of the available auxiliary PID controller units.

|**Default Value:**|0 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6193|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Selected||
|1|Pressure Control||
|2|Flow Control||
|3|Temperature Control||

## Group 5.34.1.3 Reference

### P 5.34.1.3.1 Reference Source

<span id="page-237"></span>

Select the source of the reference.

|**Default Value:**|0 (Analog Reference Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6169|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Analog Reference Input|Use the reference from I/O.|
|1|Preset Reference|Set a preset as the reference.|
|2|Fieldbus Reference|Use reference from the fieldbus.|

### P 5.34.1.3.2 Preset Reference

Set the value of the preset reference.

|**Default Value:**|1|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6170|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.3.3 Analog Input Reference

Select the input or a predefined fixed value for the setpoint.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6165|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.1.3.4 Analog Input Reference Max.

Set the maximum reference for the analog input.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6167|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.3.5 Analog Input Reference Min.

Set the minimum reference for the analog input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6168|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.3.6 Reference Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter. Relevant if the reference signal fluctuates or is noisy.

|**Default Value:**<br>–|**Parameter Type:**|Range (0.00 — 30000.00)|
|---|---|---|
|**Parameter Number:**<br>6171|**Unit:**|ms|

![](../../_img/p0237-20.png){width=720px}

<span id="page-238"></span>

|**Data Type:**<br>REAL<br>Group 5.34.1.4 Feedback<br>5.34.1.4.1 Feedback Type|**Access Type:**|Read/Write|
|---|---|---|
|elect the type of feedback.<br>**Default Value:**<br>0 (Analog Feedback Terminal)|**Parameter Type:**|Selection|
|**Parameter Number:**<br>6174|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

## Group 5.34.1.4 Feedback

### P 5.34.1.4.1 Feedback Type

Select the type of feedback.

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Analog Feedback Terminal||
|1|Fieldbus Feedback|Use feedback value from the fieldbus.|

### P 5.34.1.4.2 Analog Input Feedback

Select the input or a predefined fixed value for the feedback.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6173|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.1.4.3 Analog Input Feedback Max.

Set the maximum scaling value of the feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6175|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.4.4 Analog Input Feedback Min.

Set the minimum scaling value of the feedback.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6176|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.4.5 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

|**Default Value:**|100.00|**Parameter Type:**|Range (0.00 — 30000.00)|
|---|---|---|---|
|**Parameter Number:**|6178|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-239"></span>

## Group 5.34.1.5 PID

### P 5.34.1.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6190|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6192|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.5.3 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6188|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.5.4 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

|**Default Value:**|5|**Parameter Type:**|Range (1 — 100)|
|---|---|---|---|
|**Parameter Number:**|6189|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.1.5.5 PID Inverted

Inverts the output of the PID controller.

|**Default Value:**|False|**Parameter Type:**|Range (False — True)|
|---|---|---|---|
|**Parameter Number:**|6191|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

## Group 5.34.2 Controller 2

## Group 5.34.2.1 Auxiliary PID Ctrl. Status

### P 5.34.2.1.1 Auxiliary PID Controller Output

Shows the actual output of the auxiliary PID controller.

|**Default Value:**<br>NA<br>**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|

<span id="page-240"></span>

|**Parameter Number:**<br>6270|**Unit:**|%|
|---|---|---|
|**Data Type:**<br>REAL<br>5.34.2.1.2 Auxiliary PID Reference<br>hows the auxiliary PID reference.|**Access Type:**|Read Only|
|**Default Value:**<br>NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|**Parameter Number:**<br>6268|**Unit:**|–|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|

### P 5.34.2.1.2 Auxiliary PID Reference

Shows the auxiliary PID reference.

### P 5.34.2.1.3 Auxiliary PID Feedback

Shows the auxiliary PID feedback.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6267|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.34.2.1.4 On Reference

Indicates if the controlled process is operating on the current reference.

|**Default Value:**|NA|**Parameter Type:**|Range (False — True)|
|---|---|---|---|
|**Parameter Number:**|6275|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

### P 5.34.2.1.5 Auxiliary PID On Reference Output

Select an output for indicating if the auxiliary process is operating on the current reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6282|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.34.2.2 General Settings

### P 5.34.2.2.1 Enable Auxiliary PID Controller

Enable the auxiliary PID controller.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6261|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

P 5.34.2.2.2 On Reference Tolerance

<span id="page-241"></span>

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|6273|**Unit:**|PercentageFromFraction|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.2.3 Analog Output Terminal

Select the output terminal for the auxiliary PID controller.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6269|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.2.2.4 Controller Input Max.

Sets the maximum value used for normalization of Reference and Feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6271|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.2.5 Controller Input Min.

Sets the minimum value used for normalization of Reference and Feedback.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6272|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.2.6 Auxiliary PID Controller Unit

Select the unit of the auxiliary PID controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

|**Default Value:**|31 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6274|**Unit:**|–|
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

![](../../_img/p0241-17.png){width=720px}

<span id="page-242"></span>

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

### P 5.34.2.2.7 Auxiliary PID Controller Type

Select the type of the auxiliary PID controller. The selection affects the list of the available auxiliary PID controller units.

|**Default Value:**|0 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6281|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-243"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Selected||
|1|Pressure Control||
|2|Flow Control||
|3|Temperature Control||

## Group 5.34.2.3 Reference

### P 5.34.2.3.1 Reference Source

Select the source of the reference.

|**Default Value:**|0 (Analog Reference Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6258|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Analog Reference Input|Use the reference from I/O.|
|1|Preset Reference|Set a preset as the reference.|
|2|Fieldbus Reference|Use reference from the fieldbus.|

### P 5.34.2.3.2 Preset Reference

Set the value of the preset reference.

|**Default Value:**|1|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6259|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.3.3 Analog Input Reference

Select the input or a predefined fixed value for the setpoint.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6255|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.2.3.4 Analog Input Reference Max.

Set the maximum reference for the analog input.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6256|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.34.2.3.5 Analog Input Reference Min.

<span id="page-244"></span>

Set the minimum reference for the analog input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6257|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.3.6 Reference Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter. Relevant if the reference signal fluctuates or is noisy.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 30000.00)|
|---|---|---|---|
|**Parameter Number:**|6260|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.34.2.4 Feedback

P 5.34.2.4.1 Feedback Type

Select the type of feedback.

|**Default Value:**|0 (Analog Feedback Terminal)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6263|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Analog Feedback Terminal||
|1|Fieldbus Feedback|Use feedback value from the fieldbus.|

### P 5.34.2.4.2 Analog Input Feedback

Select the input or a predefined fixed value for the feedback.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6262|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.2.4.3 Analog Input Feedback Max.

Set the maximum scaling value of the feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6264|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.4.4 Analog Input Feedback Min.

Set the minimum scaling value of the feedback.

|**Default Value:**<br>–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|
|**Parameter Number:**<br>6265|**Unit:**|–|

![](../../_img/p0244-21.png){width=701px}

<span id="page-245"></span>

|**Data Type:**<br>5.34.2.4.5 Feedbac<br>et the time constant o|REAL<br>k Filter Tc<br>f the feedback filter. Relevan|**Access Type:**<br>t if the feedback signal is fluctuates or is noisy.|Read/Write|
|---|---|---|---|
|**Default Value:**|100.00|**Parameter Type:**|Range (0.00 — 30000.00)|
|**Parameter Number:**|6266|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.4.5 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

## Group 5.34.2.5 PID

### P 5.34.2.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6278|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6280|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.5.3 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>6276|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.34.2.5.4 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

|**Default Value:**|5|**Parameter Type:**|Range (1 — 100)|
|---|---|---|---|
|**Parameter Number:**|6277|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.2.5.5 PID Inverted

Inverts the output of the PID controller.

|**Default Value:**<br>False|**Parameter Type:**|Range (False — True)|
|---|---|---|
|**Parameter Number:**<br>6279|**Unit:**|–|

![](../../_img/p0245-20.png){width=720px}

<span id="page-246"></span>

|**Data Type:**<br>BOOL<br>**Access Type:**|Read/Write|
|---|---|

## Group 5.34.3 Controller 3

## Group 5.34.3.1 Auxiliary PID Ctrl. Status

### P 5.34.3.1.1 Auxiliary PID Controller Output

Shows the actual output of the auxiliary PID controller.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6300|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.34.3.1.2 Auxiliary PID Reference

Shows the auxiliary PID reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6298|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.34.3.1.3 Auxiliary PID Feedback

Shows the auxiliary PID feedback.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6297|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.34.3.1.4 On Reference

Indicates if the controlled process is operating on the current reference.

|**Default Value:**|NA|**Parameter Type:**|Range (False — True)|
|---|---|---|---|
|**Parameter Number:**|6305|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

### P 5.34.3.1.5 Auxiliary PID On Reference Output

Select an output for indicating if the auxiliary process is operating on the current reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6322|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.34.3.2 General Settings

### P 5.34.3.2.1 Enable Auxiliary PID Controller

Enable the auxiliary PID controller.

|**Default Value:**<br>False|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6291|**Unit:**|–|

<span id="page-247"></span>

|**Data Type:**<br>he following are the|BOOL<br>selections for the parameter.|**Access Type:**|Read/Write|
|---|---|---|---|
|**Selection Number**|**Selection Name**|**Selection Description**||
|0|Disabled|Disables the function.||
|1|Enabled|Enables the function.||

The following are the selections for the parameter.

### P 5.34.3.2.2 On Reference Tolerance

Set the tolerance of the On Reference indicator. When the control error (the difference between the reference and the feedback) is less than the defined percentage of the reference, the On Reference flag is True.

|**Default Value:**|0.01|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|6303|**Unit:**|PercentageFromFraction|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.2.3 Analog Output Terminal

Select the output terminal for the auxiliary PID controller.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6299|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.3.2.4 Controller Input Max.

Sets the maximum value used for normalization of Reference and Feedback.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6301|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.2.5 Controller Input Min.

Sets the minimum value used for normalization of Reference and Feedback.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6302|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.2.6 Auxiliary PID Controller Unit

Select the unit of the auxiliary PID controller references and feedbacks (no automatic conversion is done when changing the value of this parameter).

|**Default Value:**|31 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6304|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

<span id="page-248"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|31|Not Selected||
|0|mbar|Pressure in millibars.|
|1|bar|Pressure in bars.|
|2|Pa|Pressure in pascals.|
|3|kPa|Pressure in kilopascals.|
|4|l/s|Liters per second.|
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

<span id="page-249"></span>

### P 5.34.3.2.7 Auxiliary PID Controller Type

Select the type of the auxiliary PID controller. The selection affects the list of the available auxiliary PID controller units.

|**Default Value:**|0 (Not Selected)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6321|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Selected||
|1|Pressure Control||
|2|Flow Control||
|3|Temperature Control||

## Group 5.34.3.3 Reference

### P 5.34.3.3.1 Reference Source

Select the source of the reference.

|**Default Value:**|0 (Analog Reference Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6288|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Analog Reference Input|Use the reference from I/O.|
|1|Preset Reference|Set a preset as the reference.|
|2|Fieldbus Reference|Use reference from the fieldbus.|

### P 5.34.3.3.2 Preset Reference

Set the value of the preset reference.

|**Default Value:**|1|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6289|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.3.3 Analog Input Reference

Select the input or a predefined fixed value for the setpoint.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6285|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

P 5.34.3.3.4 Analog Input Reference Max.

<span id="page-250"></span>

Set the maximum reference for the analog input.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6286|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.3.5 Analog Input Reference Min.

Set the minimum reference for the analog input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6287|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.3.6 Reference Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter. Relevant if the reference signal fluctuates or is noisy.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 30000.00)|
|---|---|---|---|
|**Parameter Number:**|6290|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.34.3.4 Feedback

### P 5.34.3.4.1 Feedback Type

Select the type of feedback.

|**Default Value:**|0 (Analog Feedback Terminal)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6293|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Analog Feedback Terminal||
|1|Fieldbus Feedback|Use feedback value from the fieldbus.|

### P 5.34.3.4.2 Analog Input Feedback

Select the input or a predefined fixed value for the feedback.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6292|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.34.3.4.3 Analog Input Feedback Max.

Set the maximum scaling value of the feedback.

|**Default Value:**<br>10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|
|**Parameter Number:**<br>6294|**Unit:**|–|

![](../../_img/p0250-21.png){width=701px}

<span id="page-251"></span>

|**Data Type:**<br>5.34.3.4.4 Analog I<br>et the minimum scali|REAL<br>nput Feedback Min.<br>ng value of the feedback.|**Access Type:**|Read/Write|
|---|---|---|---|
|**Default Value:**|–|**Parameter Type:**|Range (-1000000 — 1000000)|
|**Parameter Number:**|6295|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.4.4 Analog Input Feedback Min.

Set the minimum scaling value of the feedback.

### P 5.34.3.4.5 Feedback Filter Tc

Set the time constant of the feedback filter. Relevant if the feedback signal is fluctuates or is noisy.

|**Default Value:**|100.00|**Parameter Type:**|Range (0.00 — 30000.00)|
|---|---|---|---|
|**Parameter Number:**|6296|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.34.3.5 PID

### P 5.34.3.5.1 Proportional Gain

Set the propoportional gain of the PID controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6308|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.5.2 Integral Time

Set the integral time of the PID controller. Values above 10000 deactivate the I part of the controller.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6320|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.5.3 Derivative Time

Set the derivative time of the PID controller. The differentiator does not react to a constant error, but provides a gain only when the error changes. The shorter the PID differentiation time, the stronger the gain from the differentiator. When set to 0 the derivative part is disabled.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|6306|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.3.5.4 Derivative Gain

Set a limit for the differentiator gain. If there is no limit, the differentiator gain increases when there are fast changes. To obtain a pure differentiator gain at slow changes and a constant differentiator gain where fast changes occur, limit the differentiator gain.

|**Default Value:**<br>5|**Parameter Type:**|Range (1 — 100)|
|---|---|---|
|**Parameter Number:**<br>6307|**Unit:**|–|

![](../../_img/p0251-20.png){width=720px}

<span id="page-252"></span>

|**Data Type:**<br>REAL<br>5.34.3.5.5 PID Inverted<br>nverts the output of the PID controller.|**Access Type:**|Read/Write|
|---|---|---|
|**Default Value:**<br>False|**Parameter Type:**|Range (False — True)|
|**Parameter Number:**<br>6309|**Unit:**|–|
|**Data Type:**<br>BOOL|**Access Type:**|Read/Write|

### P 5.34.3.5.5 PID Inverted

Inverts the output of the PID controller.

## Group 5.34.4 Auto Tuning

### P 5.34.6.1 Auxiliary PID Controller Auto Tuning

Enable the auto tuning procedure of the auxiliary PID controller.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6194|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Controller 1|Enables the function for auxiliary PID controller 1.|
|2|Controller 2|Enables the function for auxiliary PID controller 2.|
|3|Controller 3|Enables the function for auxiliary PID controller 3.|

### P 5.34.6.2 Auto Tuning Reference

Set the reference point where the auto tuning is executed. Values are entered in process units.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6195|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.34.6.3 Closed Loop Type

Selects the time constant "tau" of your system. It should be set up like this: <10s - FAST PRESSURE, 10-30s - SLOW PRESSURE, 30-600s - FAST TEMPERATURE, >600s - SLOW TEMPERATURE.

|**Default Value:**|10 (Fast Pressure)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6196|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|10|Fast Pressure||
|30|Slow Pressure||

![](../../_img/p0252-18.png){width=701px}

<span id="page-253"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|600|Fast Temperature||
|1800|Slow Temperature||
