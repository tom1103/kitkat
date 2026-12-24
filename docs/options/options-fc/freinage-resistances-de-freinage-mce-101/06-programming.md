# 6 Programming

## 6.1 Parameters for iC2-Micro

##### P 3.1.1 Brake Energy

|**Default value:**|0|**Parameter type:**|Range (0.000–10000.000)|
|---|---|---|---|
|**Parameter number:**|1633|**Unit:**|kW|
|**Data type:**|uint32|**Access type:**|Read|

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average basis for the most recent 120 s.

##### P 3.2.1 Enable Brake Chopper

|**Default value:**|0 [Disable]|**Parameter type:**|Selection|
|---|---|---|---|
|**Parameter number:**|215|**Unit:**|–|
|**Data type:**|enum|**Access type:**|Read/Write|

Select method for dissipation of excess brake energy.

|**Selection number**|**Selection name**|
|---|---|
|0|Disable|
|1|Enable|

##### P 3.2.2 Brake Chopper Voltage Reduce

|**Default value:**|Size Related|**Parameter type:**|Range (Size Related)|
|---|---|---|---|
|**Parameter number:**|214|**Unit:**|V|
|**Data type:**|uint16|**Access type:**|Read/Write|

This parameter can reduce the DC voltage where the brake resistor is active. It is only valid for T4 units.

##### P 3.3.2 Brake Resistor Value

|**Default value:**|Size Related|**Parameter type:**|Range (Size Related)|
|---|---|---|---|
|**Parameter number:**|211|**Unit:**|Ω|
|**Data type:**|uint16|**Access type:**|Read/Write|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor. P 3.3.2 Brake Resistor Value is only active in frequency converters with an integral dynamic brake. Use this parameter for values without decimals.

##### P 3.3.3 Brake Resistor Power Limit

|**Default value:**|Size Related|**Parameter type:**|Range (0.001–2000)|
|---|---|---|---|
|**Parameter number:**|212|**Unit:**|kW|
|**Data type:**|uint32|**Access type:**|Read/Write|

<span id="page-35"></span>

Set the monitoring limit of the brake power transmitted to the resistor. This parameter is only active in drives with an integral dynamic brake.

To calculate the value of the P 3.3.3 Brake Resistor Power Limit, the following formula can be used.

The following are the elements of the formula:

- Pbr, avg is the average power dissipated in the brake resistor.

- Rbr is the resistance of the brake resistor.

- tbr is the active braking time within the 120 s period Tbr.

- Ubr is the DC voltage where the brake resistor is active.

For T4 units, the DC voltage is 770 V, which can be reduced by P 3.2.2 Brake Chopper Voltage Reduce .

IMPORTANT:

If Rbr is not known or if Tbr is different from 120 s, the practical approach is to run the brake application, readout P 3.1.1 Brake Energy, and then enter this value + 20% in P 3.3.3 Brake Resistor Power Limit.

Selection of a low value reduces energy loss in the motor but can also reduce resistance to sudden load changes. P 4.4.1.3 Torque Characteristic must be set to AEO.

## 6.2 Parameters for iC7-Automation

###### IMPORTANT:

Enabling the brake chopper switches off the overvoltage controller. Set parameter 2.3.2.1 Overvoltage Control to [0] Disabled when using a brake resistor.

###### IMPORTANT:

When a brake resistor test is running, it is not possible to start the drive before the test has finished.

##### P 3.1.1 Brake Power

|**Default Value:**|NA|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|2933|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

Shows the power dissipated in the brake resistor.

##### P 3.1.2 Average Brake Power

|**Default Value:**|NA|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|2934|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

Shows the average power dissipated in the brake resistor, calculated over 120 s.

<span id="page-36"></span>

##### P 3.2.1 Brake Chopper

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2935|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Select the brake chopper operation mode. If enabled, the OVC controller is no longer active.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|1|Enabled in Run and Coast|Enables the brake chopper both while running and at coast.|
|2|Enabled in Run Only|Enables the brake chopper while running.|

##### P 3.2.2 Brake Chopper Voltage Reduce

|**Default Value:**|–|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2938|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

Lower the activation level of the brake chopper. If set to 0, the value will be the highest one possible for the drive.

##### P 3.3.1 Brake Resistor Test

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|430|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

Enables the brake resistor test. The drive conducts a test of brake resistor presence while the drive is coasted. Starting of the drive is prohibited until the test is completed.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Enable brake chopper test run|Executes a test of the brake chopper and brake resistor to check if<br>they are operational.|

##### P 3.3.2 Brake Resistor Resistance

|**Default Value:**|5|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2936|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Set the resistance value of the brake resistor.

##### P 3.3.3 Brake Resistor Power Limit

|**Default Value:**|1|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2937|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](_img/p0036-17.png){width=701px}

<span id="page-37"></span>

Set the power limit for resistor braking.

## 6.3 Parameters for VLT® HVAC Drive FC 102

##### 2-02 DC Braking Time

|**Default value:**|10 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

##### 2-03 DC Brake Cut In Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-04 DC Brake Cut In Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

###### IMPORTANT:

Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-10 Brake Function

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-38"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|No brake resistor installed.|
|[1]|Resistor brake|A brake resistor is incorporated in the system for dissipation of<br>surplus brake energy as heat. Connecting a brake resistor allows<br>a higher DC-link voltage during braking (generating operation).<br>The resistor brake function is only active in drives with an integral<br>dynamic brake.|
|[2]|AC brake|Improves braking without using a brake resistor. This parameter<br>controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function.<br>Increasing the electrical losses in the motor allows the OVC<br>function to increase the braking torque without exceeding the<br>overvoltage limit.|
|||IMPORTANT:<br>The AC brake is not as efficient as dynamic braking with resistor. AC<br>brake is for VVC+ mode in both open and closed loop.|

##### 2-11 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 5.00 - 65535.00 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

##### 2-12 Brake Power Limit (kW)

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 2000.000 kW|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

<span id="page-39"></span>

###### IMPORTANT:

If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-13 Brake Power Monitoring

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is only active in drives with a brake. This parameter enables monitoring of the power to the brake resistor. The power is calculated based on the resistance (parameter 2-11 Brake Resistor (ohm)), the DC-link voltage, and the resistor duty time. If power monitoring is set to [0] Off or [1] Warning, the brake function remains active, even if the monitoring limit is exceeded. This may lead to thermal overload of the resistor. It is also possible to generate a warning via a relay/digital output. The measuring accuracy of the power monitoring depends on the accuracy of the resistance of the resistor (better than ±20%).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|No brake power monitoring required.|
|[1]|Warning 120s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[2]|Trip 120s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[3]|Warning & Trip 120s|Activates both of the above, including warning and alarm.|
|[4]|Warning 30s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[5]|Trip 30s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[6]|Warning & trip 30s|Activates both of the above, including warning and alarm.|
|[7]|Warning 60s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[8]|Trip 60s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[9]|Warning & trip 60s|Activates both of the above, including warning and alarm.|

<span id="page-40"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[10]|Warning 300s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[11]|Trip 300s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[12]|Warning & trip 300s|Activates both of the above, including warning and alarm.|
|[13]|Warning 600s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[14]|Trip 600s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[15]|Warning & trip 600s|Activates both of the above, including warning and alarm.|

##### 2-15 Brake Check

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

###### IMPORTANT:

The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

###### IMPORTANT:

<span id="page-41"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Monitors brake resistor and brake IGBT for a short circuit during<br>operation. If a short circuit occurs,_Warning 25, Brake resistor short-_<br>_circuited_appears.|
|[1]|Warning|Monitors brake resistor and brake IGBT for a short circuit and runs<br>a test for brake resistor disconnection during power-up.|
|[2]|Trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive cuts<br>out while showing an alarm (trip lock).|
|[3]|Stop and trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>ramps down to coast and then trips. A trip lock alarm is shown (for<br>example, warnings 25, 27, or 28).|
|[4]|AC brake|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>performs a controlled ramp-down.|

##### 2-16 AC Brake Max. Current

|**Default value:**|100%|**Parameter type:**|Range, 0 - 1000.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

###### IMPORTANT:

Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

##### 2-17 Overvoltage Control

|**Default value:**|[2] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|No OVC required.|
|[2]*|Enabled|Activates OVC.|

##### 16-32 Brake Energy/s

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

![](_img/p0041-13.png){width=720px}

<span id="page-42"></span>

View the brake power transmitted to an external brake resistor, stated as an instant value.

##### 16-33 Brake Energy Average

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

## 6.4 Parameters for VLT® AQUA Drive FC 202

##### 2-02 DC Braking Time

|**Default value:**|10 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

##### 2-03 DC Brake Cut In Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-04 DC Brake Cut In Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

###### IMPORTANT:

Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient

SPM.

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-10 Brake Function

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-43"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|No brake resistor installed.|
|[1]|Resistor brake|A brake resistor is incorporated in the system for dissipation of<br>surplus brake energy as heat. Connecting a brake resistor allows<br>a higher DC-link voltage during braking (generating operation).<br>The resistor brake function is only active in drives with an integral<br>dynamic brake.|
|[2]|AC brake|Improves braking without using a brake resistor. This parameter<br>controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function.<br>Increasing the electrical losses in the motor allows the OVC<br>function to increase the braking torque without exceeding the<br>overvoltage limit.|
|||IMPORTANT:<br>The AC brake is not as efficient as dynamic braking with resistor. AC<br>brake is for VVC+ mode in both open and closed loop.|

##### 2-11 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 5 - 65535 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

##### 2-12 Brake Power Limit (kW)

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 2000.000 kW|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

<span id="page-44"></span>

###### IMPORTANT:

If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-13 Brake Power Monitoring

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is only active in drives with a brake. This parameter enables monitoring of the power to the brake resistor. The power is calculated based on the resistance (parameter 2-11 Brake Resistor (ohm)), the DC-link voltage, and the resistor duty time. If power monitoring is set to [0] Off or [1] Warning, the brake function remains active, even if the monitoring limit is exceeded. This may lead to thermal overload of the resistor. It is also possible to generate a warning via a relay/digital output. The measuring accuracy of the power monitoring depends on the accuracy of the resistance of the resistor (better than ±20%).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|No brake power monitoring required.|
|[1]|Warning 120s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[2]|Trip 120s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[3]|Warning & Trip 120s|Activates both of the above, including warning and alarm.|
|[4]|Warning 30s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[5]|Trip 30s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[6]|Warning & trip 30s|Activates both of the above, including warning and alarm.|
|[7]|Warning 60s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[8]|Trip 60s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[9]|Warning & trip 60s|Activates both of the above, including warning and alarm.|

<span id="page-45"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[10]|Warning 300s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[11]|Trip 300s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[12]|Warning & trip 300s|Activates both of the above, including warning and alarm.|
|[13]|Warning 600s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[14]|Trip 600s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[15]|Warning & trip 600s|Activates both of the above, including warning and alarm.|

##### 2-15 Brake Check

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

###### IMPORTANT:

The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

###### IMPORTANT:

<span id="page-46"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Monitors brake resistor and brake IGBT for a short circuit during<br>operation. If a short circuit occurs,_Warning 25, Brake resistor short-_<br>_circuited_appears.|
|[1]|Warning|Monitors brake resistor and brake IGBT for a short circuit and runs<br>a test for brake resistor disconnection during power-up.|
|[2]|Trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive cuts<br>out while showing an alarm (trip lock).|
|[3]|Stop and trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>ramps down to coast and then trips. A trip lock alarm is shown (for<br>example, warnings 25, 27, or 28).|
|[4]|AC brake|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>performs a controlled ramp-down.|

##### 2-16 AC Brake Max. Current

|**Default value:**|100%|**Parameter type:**|Range, 0 - 1000.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

###### IMPORTANT:

Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

##### 2-17 Overvoltage Control

|**Default value:**|[2] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|No OVC required.|
|[2]*|Enabled|Activates OVC.|

##### 16-32 Brake Energy/s

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

![](_img/p0046-13.png){width=701px}

<span id="page-47"></span>

View the brake power transmitted to an external brake resistor, stated as an instant value.

##### 16-33 Brake Energy Average

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

##### 30-81 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 5 - 65535.00 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake.

## 6.5 Parameters for VLT® AutomationDrive FC 301/FC 302 and VLT® Decentral Drive FCD 302

##### 2-02 DC Braking Time

|**Default value:**|10 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the duration of the DC brake current set in parameter 2-01 DC Brake Current, once activated.

##### 2-03 DC Brake Cut In Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-04 DC Brake Cut In Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Parameter 2-04 DC Brake Cut In Speed [Hz] is not effective when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

<span id="page-48"></span>

Set the DC brake cut-in speed for activation of the DC brake current set in parameter 2-01 DC Brake Current, upon a stop command.

##### 2-10 Brake Function

|**Default value:**|–|**Parameter type**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Off|No brake resistor installed.|
|[1]|Resistor brake|A brake resistor is incorporated in the system for dissipation of<br>surplus brake energy as heat. Connecting a brake resistor allows<br>a higher DC-link voltage during braking (generating operation).<br>The resistor brake function is only active in drives with an integral<br>dynamic brake.|
|[2]|AC brake|Improves braking without using a brake resistor. This parameter<br>controls an overmagnetization of the motor when running with<br>a generatoric load. This function can improve the OVC function.<br>Increasing the electrical losses in the motor allows the OVC<br>function to increase the braking torque without exceeding the<br>overvoltage limit.|
|||IMPORTANT:<br>The AC brake is not as efficient as dynamic braking with resistor. AC<br>brake is for VVC+ mode in both open and closed loop.|
|[3]|Forced AC brake|This option applies AC brake current at ramp down as defined in<br>parameter2-16 AC Brake Max. Current.|

##### 2-11 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake. Use this parameter for values without decimals. For a selection with 2 decimals, use parameter 30-81 Brake Resistor (ohm).

##### 2-12 Brake Power Limit (kW)

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 2000.000 kW|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-49"></span>

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and thereby specifies when a warning/alarm is to be given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used. Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active braking time within the 120 s period, Tbr. Ubr is the DC voltage where the brake resistor is active. This depends on the unit as follows:

- T2 units: 390 V

- T4 units: 778 V

- T5 units: 810 V

- T6 units: 943 V/1099 V for D–F enclosures

- T7 units: 1099 V

###### IMPORTANT:

If Rbr is not known, or if Tbr is different from 120 s, the practical approach is to run the brake application, read parameter 16-33 Brake Energy Average and then enter this + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-13 Brake Power Monitoring

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is only active in drives with a brake. This parameter enables monitoring of the power to the brake resistor. The power is calculated based on the resistance (parameter 2-11 Brake Resistor (ohm)), the DC-link voltage, and the resistor duty time. If power monitoring is set to [0] Off or [1] Warning, the brake function remains active, even if the monitoring limit is exceeded. This may lead to thermal overload of the resistor. It is also possible to generate a warning via a relay/digital output. The measuring accuracy of the power monitoring depends on the accuracy of the resistance of the resistor (better than ±20%).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|No brake power monitoring required.|
|[1]|Warning 120s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[2]|Trip 120s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[3]|Warning & Trip 120s|Activates both of the above, including warning and alarm.|
|[4]|Warning 30s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[5]|Trip 30s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|

![](_img/p0049-13.png){width=720px}

<span id="page-50"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[6]|Warning & trip 30s|Activates both of the above, including warning and alarm.|
|[7]|Warning 60s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[8]|Trip 60s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[9]|Warning & trip 60s|Activates both of the above, including warning and alarm.|
|[10]|Warning 300s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[11]|Trip 300s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[12]|Warning & trip 300s|Activates both of the above, including warning and alarm.|
|[13]|Warning 600s|Activates a warning on the display when the power transmitted<br>during the duty time exceeds 100% of the monitoring limit<br>(parameter2-12 Brake Power Limit (kW)). The warning disappears<br>when the transmitted power drops below 80% of the monitoring<br>limit.|
|[14]|Trip 600s|Trips the drive and shows an alarm when the calculated power<br>exceeds 100% of the monitoring limit.|
|[15]|Warning & trip 600s|Activates both of the above, including warning and alarm.|
|2-15 Brake Check|||
|**Default value:**|[0] Off|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

Parameter 2-15 Brake Check is only active in drives with an integral dynamic brake. Select type of test and monitoring function to check the connection to the brake resistor, or whether a brake resistor is present, and then show a warning or an alarm in the event of a fault.

###### IMPORTANT:

The brake resistor disconnection function is tested during power-up. However, the brake IGBT test is performed when there is no braking. A warning or trip disconnects the brake function.

The testing sequence is as follows:

- 1: The DC-link ripple amplitude is measured for 300 ms without braking.

- 2: The DC-link ripple amplitude is measured for 300 ms with the brake turned on.

   - ¢ If the DC-link ripple amplitude while braking is lower than the DC-link ripple amplitude before braking +1%: _Brake check has failed by returning a warning or alarm_ .

   - ¢ If the DC-link ripple amplitude while braking is higher than the DC-link ripple amplitude before braking +1%: _Brake check is OK_ .

<span id="page-51"></span>

###### IMPORTANT:

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Monitors brake resistor and brake IGBT for a short circuit during<br>operation. If a short circuit occurs,_Warning 25 Brake resistor short-_<br>_circuited_appears.|
|[1]|Warning|Monitors brake resistor and brake IGBT for a short circuit and runs<br>a test for brake resistor disconnection during power-up.|
|[2]|Trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive cuts<br>out while showing an alarm (trip lock).|
|[3]|Stop and trip|Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>ramps down to coast and then trips. A trip lock alarm is shown (for<br>example, warnings 25, 27, or 28).|
|[4]|AC brake|IMPORTANT:<br>This option is only available in FC 302.<br>Monitors for a short circuit or disconnection of the brake resistor,<br>or a short circuit of the brake IGBT. If a fault occurs, the drive<br>performs a controlled ramp-down.|
|[5]|Trip lock||

##### 2-16 AC Brake Max. Current

|**Default value:**|100%|**Parameter type:**|Range, 0 - 1000.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the maximum allowed current when using AC braking to avoid overheating of motor windings.

###### IMPORTANT:

Parameter 2-16 AC brake Max. Current has no effect when parameter 1-10 Motor Construction = [1] PM, non salient SPM.

##### 2-17 Over-voltage Control

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC-link caused by generative power from the load.

<span id="page-52"></span>

###### IMPORTANT:

Do not enable OVC in hoisting applications.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|No OVC required.|
|[1]|Enabled (not at stop)|Activates OVC except when using a stop signal to stop the drive.|
|[2]|Enabled|Activates OVC.|

##### 2-18 Brake Check Condition

|**Default value:**|[0] At power up|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|At power up|Brake check at power-up.||
|[1]|After coast situations|Brake check is performed after|coast situations.|

##### 16-32 Brake Energy/s

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the brake power transmitted to an external brake resistor, stated as an instant value.

##### 16-33 Brake Energy Average

|**Default value:**|0 kW|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the brake power transmitted to an external brake resistor. The mean power is calculated on an average level based on the selected time period within parameter 2-13 Brake Power Monitoring.

##### 30-81 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 65535.00 ohm|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake.

<span id="page-53"></span>

## 6.6 Parameters for VLT® AutomationDrive FC 360

##### 2-10 Brake Function

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select method for dissipation of excess brake energy.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|No brake resistor is installed.|
|[1]|Resistor brake|A brake resistor is incorporated in the system for dissipating<br>surplus brake energy as heat. Connecting a brake resistor allows<br>a higher DC-link voltage during braking (generating operation).<br>The brake resistor function is only active in drives with an integral<br>dynamic brake.|
|[2]|AC brake|IMPORTANT:|
|||The AC brake is not as efficient as dynamic braking with resistor. AC<br>brake is for VVC+ and flux mode in both open and closed loop.|
|||Improves braking without using a brake resistor. This parameter<br>controls an overmagnetization of the motor when running<br>with a generatoric load. This function can improve the OVC<br>function. Increasing the electrical losses in the motor allows the<br>OVC function to increase braking torque without exceeding the<br>voltage limit.|

##### 2-11 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range (0.0–6200.0 Ohm)|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|False|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor. Parameter 2-11 Brake Resistor (ohm) is only active in drives with an integral dynamic brake. Use this parameter for values without decimals.

##### 2-12 Brake Power Limit (kW)

|**Default value:**|Size related|**Parameter type:**|Range (0.001–2000.000 kW)|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

Parameter 2-12 Brake Power Limit (kW) is the expected average power dissipated in the brake resistor over a period of 120 s. It is used as the monitoring limit for parameter 16-33 Brake Energy Average and specifies when a warning/alarm is given. To calculate parameter 2-12 Brake Power Limit (kW), the following formula can be used.

<span id="page-54"></span>

Pbr,avg is the average power dissipated in the brake resistor. Rbr is the resistance of the brake resistor. tbr is the active breaking time within the 120 s period Tbr. Ubr is the DC voltage where the brake resistor is active. For T4 units, the DC voltage is 770 V, which can be reduced by parameter 2-14 Brake Voltage Reduce.

###### IMPORTANT:

If Rbr is not known or if Tbr is different from 120 s, the practical approach is to run the brake application, read out parameter 16-33 Brake Energy Average, and then enter this value + 20% in parameter 2-12 Brake Power Limit (kW).

##### 2-16 AC Brake, Max Current

|**Default value:**|100%|**Parameter type:**|Range (0–160%)|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the maximum allowed current when using AC brake to avoid overheating of motor windings.

IMPORTANT:

Parameter 2-16 AC Brake, Max Current is only available for induction motors.

##### 2-17 Overvoltage Control

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Overvoltage control (OVC) reduces the risk of the drive tripping due to an overvoltage on the DC link caused by generative power from the load.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|No OVC required.|
|[1]|Enabled (not at stop)|Activate OVC except when using a stop signal to stop the drive.|
|[2]|Enabled|Activate OVC.|

|**CAUTION**|
|---|

PERSONAL INJURY AND EQUIPMENT DAMAGE Enabling OVC in hoisting applications may lead to personal injuries and equipment damage. l DO NOT enable OVC in hoisting applications.

<span id="page-55"></span>
