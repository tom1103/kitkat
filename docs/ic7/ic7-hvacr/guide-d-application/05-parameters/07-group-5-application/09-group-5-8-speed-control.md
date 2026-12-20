# Group 5.8 Speed Control

## Speed Control Overview

Parameter group 5.8 Speed Controlcontains the settings and the readout values related to the speed controller.

## Group 5.8.1 Speed Control Status

### P 5.8.1.1 Motor Shaft Speed

Shows the shaft speed in RPM.

|**Default Value:**|NA|**Parameter Type:**|Range (-100000 — 100000)|
|---|---|---|---|
|**Parameter Number:**|9010|**Unit:**|rpm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.2 Motor Speed

Shows the actual motor speed.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9011|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.3 Output Frequency

Shows the output frequency.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9015|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.6 Speed Error

Shows the difference between speed reference after ramp and motor speed.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|4023|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.7 Speed Reference

Shows the speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|1718|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.1.8 Speed Reference Before Ramp

Shows the value of speed reference before the ramp generator.

|**Default Value:**<br>NA|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|
|**Parameter Number:**<br>6049|**Unit:**|Hz|

![](../../_img/p0175-23.png){width=720px}

<span id="page-176"></span>

|**Data Type:**<br>REAL<br>5.8.1.9 Speed Reference After Ramp<br>hows the value of the speed reference after the ramp generator.|**Access Type:**|Read Only|
|---|---|---|
|**Default Value:**<br>NA|**Parameter Type:**|Range (\* — \*)|
|**Parameter Number:**<br>6150|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|

### P 5.8.1.9 Speed Reference After Ramp

Shows the value of the speed reference after the ramp generator.

### P 5.8.1.10 Final Speed Reference

Shows the value of the speed reference before feeding it to the speed controller.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6151|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.11 Control Panel Speed Reference

Shows the value of the speed reference given from the control panel.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6153|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.12 Absolute Output Frequency Output

Select an output terminal for the output frequency scaled between 0 Hz and positive speed limits in Hz.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2300|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list of this parameter.

### P 5.8.1.13 Absolute Speed Reference Output

Select an output terminal for the absolute speed reference, scaled between 0 and positive speed limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2304|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list of this parameter.

<span id="page-177"></span>

### P 5.8.1.14 Output Frequency Output

Select an output terminal for the output frequency scaled between minimum speed limit and positive speed limits in Hz.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2308|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list of this parameter.

### P 5.8.1.17 Logic Speed Reference

Shows Logic speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|21110|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.8.3 Speed Limits and Monitor

### P 5.8.3.1 Maximum Speed Limit

Set the maximum speed in both positive and negative directions.

|**Default Value:**|50|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|1729|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 5.8.3.3 Minimum Speed Limit

Set the minimum speed for positive and negative direction.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>1722|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.8.3.4 High Speed Warning

Set the speed value which activates the high speed warning. Activated after 1 s.

|**Default Value:**|1000|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1200|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.3.5 High Speed Fault

Set the speed value which activates the high speed fault after a delay.

|**Default Value:**<br>1000|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>1201|**Unit:**|Hz|

![](../../_img/p0177-21.png){width=720px}

<span id="page-178"></span>

|**Data Type:**<br>5.8.3.6 High Speed<br>et the delay time afte|REAL<br>Fault Delay<br>r which a fault is issued if the s|**Access Type:**<br>peed set for high speed fault is exceeded.|Read/Write|
|---|---|---|---|
|**Default Value:**|10|**Parameter Type:**|Range (0 — 360)|
|**Parameter Number:**|1202|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.8.3.6 High Speed Fault Delay

Set the delay time after which a fault is issued if the speed set for high speed fault is exceeded.

### P 5.8.3.7 Start Speed Fault

Set the speed which must be reached within the delay time after start. Otherwise a fault is issued.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1203|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.3.8 Start Speed Fault Delay

Set the time after which a fault is the issued if start speed fault value is not reached.

|**Default Value:**|20|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|1204|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.8.3.9 Low Speed Monitor Limit

Set the speed value which activates the low speed fault after a delay.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1205|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.3.10 Low Speed Fault Delay

Set the delay after which a fault is issued if speed drops below the level set for low speed monitor limit.

|**Default Value:**|20|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|1206|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

<span id="page-179"></span>

## Group 5.8.4 Speed Reference

![](../../_img/p0179-02.png){width=682px}

**Figure 86: Reference Handling for Speed Control**

<span id="page-180"></span>

### P 5.8.4.1 Speed Reference 1 Input

Select the input terminal or a predefined fixed value for the speed reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|501|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.8.4.2 Speed Reference 2 Input

Select the input terminal or a predefined fixed value for the speed reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>502|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.8.4.3 Speed Reference 1 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

|**Default Value:**|50|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1724|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.4 Speed Reference 1 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1725|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.5 Speed Reference 2 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

|**Default Value:**|50|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1726|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.6 Speed Reference 2 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

|**Default Value:**|–|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1727|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.7 Preset Speed Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

|**Default Value:**<br>1 (Preset 1)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-181"></span>

|**Parameter Number:**|702|**Unit:**|–|
|---|---|---|---|
|**Data Type:**<br>he following are the s|UINT<br>elections for the parameter.|**Access Type:**|Read/Write|
|**Selection Number**|**Selection Name**|**Selection Description**||
|0|Bit Selection|Use digital inputs to select t|he preset reference number.|
|1|Preset 1|Use preset 1.||
|2|Preset 2|Use preset 2.||
|3|Preset 3|Use preset 3.||
|4|Preset 4|Use preset 4.||
|5|Preset 5|Use preset 5.||
|6|Preset 6|Use preset 6.||
|7|Preset 7|Use preset 7.||
|8|Preset 8|Use preset 8.||

The following are the selections for the parameter.

### P 5.8.4.8 Preset Speed 1

Set the value of the preset reference.

|**Default Value:**|0|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|703|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.9 Preset Speed 2

Set the value of the preset reference.

|**Default Value:**|20|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|704|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.10 Preset Speed 3

Set the value of the preset reference.

|**Default Value:**|30|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|705|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.11 Preset Speed 4

Set the value of the preset reference.

|**Default Value:**|40|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|706|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-182"></span>

### P 5.8.4.12 Preset Speed 5

|**Default Value:**|50|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|707|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.13 Preset Speed 6

Set the value of the preset reference.

|**Default Value:**|60|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|708|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.14 Preset Speed 7

Set the value of the preset reference.

|**Default Value:**|70|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|709|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.15 Preset Speed 8

Set the value of the preset reference.

|**Default Value:**|80|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|710|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.16 Preset Speed Reference Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>711|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.8.4.17 Preset Speed Reference Bit 1 Input

Select the digital input used as bit 1 for addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>712|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.8.4.18 Preset Speed Reference Bit 2 Input

Select the digital input used as bit 2 for addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-183"></span>

|**Parameter Number:**<br>713|**Unit:**|–|
|---|---|---|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.8.4.19 Fieldbus Speed Reference Scale

Set the fieldbus reference scale equal to 100% reference.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1723|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.20 Low Reference Limit

Reference below this limit is considered to be 0 and coasts the drive.

|**Default Value:**|0.5|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|5044|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.4.21 Speed Ref. Filter Tc

Set the time constant of the reference filter. Set to 0 disables the filter.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>1719|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## Group 5.8.5 Reference Freeze

This feature makes it possible to freeze the active reference by a digital input to the actual output speed and to increase/decrease the reference by using 2 other digital inputs. Additionally, independent ramp times, delays, and speed steps can be configured.

When enabling the freeze reference feature, the reference is frozen to the actual output. If this reference is outside of the allowed speed range, the frozen reference is set to the closest speed limit. After starting up or after cycling the power of the drive, the reference for the freeze feature is set to either the last freeze reference or to the minimum speed of the drive. See parameter 5.8.5.7 Freeze Initialization.

When reaching the upper or lower speed limits of the drive, the freeze reference is not further increased or decreased in the limited direction. If the drive is configured for both rotation directions and a minimum speed has been defined, the reference bypasses the area between the positive and the negative minimum speed while Freeze Up or Freeze Down are used.

<span id="page-184"></span>

![](../../_img/p0184-01.png){width=682px}

**Figure 87: Reference Freeze Example**

![](../../_img/p0184-03.png){width=696px}

### P 5.8.5.1 Freeze Input

Select the digital input for freezing the reference. Freezing is used to control the speed reference with 2 digital inputs, 1 increasing the reference and the other decreasing the reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1000|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.8.5.2 Freeze Up Input

Select the digital input for increasing the reference while reference freezing is activated.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1001|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.8.5.3 Freeze Down Input

Select the digital input for decreasing the reference while reference freezing is activated.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1002|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.8.5.4 Freeze Ramp Time

Set the ramp time for increasing/decreasing the reference while reference freeze is active.

|**Default Value:**<br>10|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|
|**Parameter Number:**<br>1003|**Unit:**|s|

<span id="page-185"></span>

|**Data Type:**<br>REAL<br>5.8.5.5 Freeze Ramp Delay<br>et the delay before ramping the reference while r|**Access Type:**<br>eference freeze is active.|Read/Write|
|---|---|---|
|**Default Value:**<br>4|**Parameter Type:**|Range (0 — 3600)|
|**Parameter Number:**<br>1004|**Unit:**|s|
|**Data Type:**<br>UDINT|**Access Type:**|Read/Write|

### P 5.8.5.5 Freeze Ramp Delay

Set the delay before ramping the reference while reference freeze is active.

### P 5.8.5.6 Freeze Step Delta

Set the reference step for increasing/decreasing the reference while reference freeze is active.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1005|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.5.7 Freeze Initialization

Enable freeze initialization. If enabled, freeze reference is initialized to the minimum speed after start-up or a start signal is applied. If disabled, the latest value is used.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1006|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.8.5.8 Freeze Ramp/Step Mode

Select how to increase or decrease the reference while reference freeze is active.

|**Default Value:**|0 (Step and Ramp)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1007|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Step and Ramp|Step increment and ramp thereafter.|
|1|Ramp|Ramp increment.|
|2|Step|Step increment.|

<span id="page-186"></span>

## Group 5.8.6 Speed Ramps

## Speed Ramps Overview

Ramps are used for reaching the desired speed reference in a controlled manner. The parameters in the Speed Ramps parameter group are used to select the ramp type and to adjust their shapes.

Ramps 1–4 can be configured as linear ramps. A linear ramp provides the motor a constant acceleration.

The following diagram illustrates how the ramp parameters are used for adjusting the ramp profiles.

![](../../_img/p0186-06.png){width=696px}

*Figure 88: Speed Ramps*

## Group 5.8.6.1 Speed Ramp Settings

### P 5.8.6.1.1 Ramp Selector

Select the speed ramp.

|**Default Value:**|0 (Ramp 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1100|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|4|Bit Selection|Use digital inputs to select ramp.|
|0|Ramp 1|Use ramp 1.|
|1|Ramp 2|Use ramp 2.|
|2|Ramp 3|Use ramp 3.|
|3|Ramp 4|Use ramp 4.|

### P 5.8.6.1.2 Ramp Selection Bit 0 Input

Select the digital input used as bit 0 addressing the speed ramp.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1130|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

![](../../_img/p0186-16.png){width=701px}

<span id="page-187"></span>

### P 5.8.6.1.3 Ramp Selection Bit 1 Input

Select the digital input used as bit 1 addressing the speed ramp.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1131|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

## Group 5.8.6.2 Ramp 1

### P 5.8.6.2.2 Ramp 1 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1101|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.6.2.3 Ramp 1 Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1105|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.8.6.3 Ramp 2

### P 5.8.6.3.2 Ramp 2 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1106|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.6.3.3 Ramp 2 Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1102|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.8.6.4 Ramp 3

### P 5.8.6.4.2 Ramp 3 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1103|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-188"></span>

### P 5.8.6.4.3 Ramp 3 Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1107|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.8.6.5 Ramp 4

### P 5.8.6.5.2 Ramp 4 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1104|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.6.5.3 Ramp 4 Decel. Time

Set the deceleration time from nominal motor speed to 0.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1108|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.8.6.7 Pump Ramps

### P 5.8.6.7.1 Initial Ramp Time

Set the initial ramp time. The initial ramp is active from start until the minimum motor speed limit is reached.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1460|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.8.6.7.2 Final Ramp Time

Set the final ramp time. The final ramp is active while stopping from the check valve speed limit until stopped.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1461|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.8.6.7.3 Check Valve Ramp Time

While stopping, the check valve ramp is active from the minimum speed limit until the check valve speed limit.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|
|**Parameter Number:**<br>1462|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.8.6.7.4 Check Valve Speed Limit

<span id="page-189"></span>

The speed at which the check valve ramp is deactivated and final ramp is activated.

|**Default Value:**|–|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|1463|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.8.8 Speed Bypass

Some systems call for some output frequencies to be avoided due to, for example, mechanical resonance problems. With the parameters of this group, a definition of the bandwidth around each of these parameters can be provided.

These parameters allow the setting of up to 4 speed bands that are avoided.

### P 5.8.8.1 Band 1, Low Limit

Set the bypass hysteresis speed band, low limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4520|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.8.2 Band 1, High Limit

Set the bypass hysteresis speed band, high limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4521|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.8.3 Band 2, Low Limit

Set the bypass hysteresis speed band, low limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4522|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.8.4 Band 2, High Limit

Set the bypass hysteresis speed band, high limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4523|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.8.5 Band 3, Low Limit

Set the bypass hysteresis speed band, low limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4524|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.8.8.6 Band 3, High Limit

<span id="page-190"></span>

Set the bypass hysteresis speed band, high limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4525|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.8.7 Band 4, Low Limit

Set the bypass hysteresis speed band, low limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4526|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.8.8 Band 4, High Limit

Set the bypass hysteresis speed band, high limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4527|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
