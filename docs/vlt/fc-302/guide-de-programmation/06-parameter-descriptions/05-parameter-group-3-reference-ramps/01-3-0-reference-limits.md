# 6.5.1 3-0* Reference Limits

### 3-00 Reference Range

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the range of the reference signal and the feedback signal. Signal values can be positive only, or positive and negative. The minimum limit may have a negative value, unless [1] Speed closed loop control or [3] Process is selected in parameter 1-00 Configuration Mode.

<span id="page-140"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Min - Max|Select the range of the reference signal and the feedback signal.<br>Signal values can be positive only, or positive and negative.<br>The minimum limit may have a negative value, unless[1] Speed<br>closed loop controlor[3] Processis selected in parameter1-00<br>Configuration Mode.|
|[1]|-Max - +Max|For both positive and negative values (both directions, relative to<br>parameter4-10 Motor Speed Direction).|

### 3-01 Reference/Feedback Unit

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the unit to be used in process PID control references and feedbacks. Parameter 1-00 Configuration Mode must be either [3] Process or [8] Extended PID Control.

- **Option Name Description** [0] None [1] % [2] RPM [3] Hz [4] Nm [5] PPM [10] l/min [12] Pulse/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m

![](../../_img/p0140-06.png){width=701px}

<span id="page-141"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|ft/s||
|[141]|ft/min||
|[145]|ft||
|[150]|lb ft||
|[160]|°F||
|[170]|psi||
|[171]|lb/in<sup>3</sup>||
|[172]|in WG||
|[173]|ft WG||
|[180]|HP||

### 3-02 Minimum Reference

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||ReferenceFeedbackUnit - par.|
||||3-03 Maximum Reference|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

<span id="page-142"></span>

Enter the minimum reference. The minimum reference is the lowest value obtainable by summing all references. Minimum reference is active only when parameter 3-00 Reference Range is set to [0] Min.- Max. The minimum reference unit matches:

- The configuration of parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-01 Reference/ Feedback Unit.

If option [10] Synchronization is selected in parameter 1-00 Configuration Mode, this parameter defines the maximum speed deviation when performing the position offset defined in parameter 3-26 Master Offset. Also see parameter 3-28 Master Offset Speed Ref.

### 3-03 Maximum Reference

|**Default value:**|Size related|**Parameter type:**|Range, 0.000 - 999999.999|
|---|---|---|---|
||||Reference FeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the maximum reference. The maximum reference is the highest value obtainable by summing all references. The maximum reference unit matches:

- The configuration selected in parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-00 Reference Range.

If [9] Positioning is selected in parameter 1-00 Configuration Mode, this parameter defines the default speed for positioning.

### 3-04 Reference Function

|**Default value:**|[0] Sum|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Sum|Sums both external and preset reference sources.|
|[1]|External/Preset|Use either the preset or the external reference source. Shift<br>between external and preset via a command or a digital input.|

### 3-05 On Reference Window

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 999999.999|
|---|---|---|---|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the tolerance window for on-reference or on-target status. Depending on the option selected in parameter 1-00 Configuration Mode, this parameter defines the following:

- Speed mode: Speed window for on-reference status.

- Torque mode: Torque window for on-reference status.

- Position mode: Speed window for on-target status. See also parameter 3-08 On Target Window.

NOTE: Parameter 3-08 On Target Window is only available in FC 302 with IMC software version 48.0X and newer.

<span id="page-143"></span>

### 3-06 Minimum Position

|**Default value:**|-100000 AbsolutePositionUnit|**Parameter type:**|Range, -2147483648|
|---|---|---|---|
||||- 2147483647|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X and newer.

Enter the minimum position. This parameter defines the position range in linear axis mode (parameter 17-76 Position Axis Mode) and in the position limit function (parameter 4-73 Position Limit Function).

### 3-07 Maximum Position

|**Default value:**|100000 AbsolutePositionUnit|**Parameter type:**|Range, -2147483648|
|---|---|---|---|
||||- 2147483647|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Enter the maximum position. This parameter defines the position range in linear axis mode (parameter 17-76 Position Axis Mode). Position range limits:

- Linear: Parameter 3-06 Minimum Position to parameter 3-07 Maximum Position.

- Rotary: 0–parameter 3-07 Maximum Position.

The position limit function uses this parameter (parameter 4-73 Position Limit Function).

### 3-08 On Target Window

|**Default value:**|5 AbsolutePositionUnit|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

The drive considers the positioning completed and sends the on target signal when the actual position is within parameter 3-08 On Target Window for the duration of parameter 3-09 On Target Time and the actual speed is less than parameter 3-05 On Reference Window.

### 3-09 On Target Time

|**Default value:**|1 ms|**Parameter type:**|Range,|0 - 60000 ms|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3||

![](../../_img/p0143-18.png){width=720px}

<span id="page-144"></span>

|**Data type:**<br>Uint16|**Change during operation:**<br>True|
|---|---|

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Enter the time for evaluating the on-target window, see also parameter 3-08 On Target Window.
