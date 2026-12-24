# Group 8 Device Settings

## Device Settings Overview

This parameter group contains parameters for customizing and adapting the behavior of the drive and user interface design.

## Group 8.1 Status

#### P 8.1.1 Date & Time

Shows the current system time and date.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2799|**Unit:**|–|
|**Data Type:**|DATE_AND_TIME|**Access Type:**|Read/Write|

#### P 8.1.2 Active NTP Server

Shows the active network time protocol (NTP) server.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>6230|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read Only|

#### P 8.1.3 Last Time Received (NTP)

Shows the last time received from a network time protocol server.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6235|**Unit:**|–|
|**Data Type:**|DATE_AND_TIME|**Access Type:**|Read Only|

## Group 8.2 Units

#### P 8.2.2 Unit Selection

Select the unit system used.

|**Default Value:**|\*|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2801|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|SI (metric units)|International system of units.|
|1|USCS (United States customary units)|United States customary units.|

![](../_img/p0300-21.png){width=701px}

<span id="page-301"></span>

#### P 8.2.3 Speed Unit

Select the speed unit.

|**Default Value:**|0 (Hz)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2813|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Hz|Use Hz as the speed unit.|
|1|RPM|Use RPM as the speed unit.|

## Group 8.3 Control Panel

#### S 8.3.1.1 Language

![](../_img/p0301-08.png){width=682px}

**Figure 92: Language Menu**

#### S 8.3.1.2 Brightness & Contrast

![](../_img/p0301-11.png){width=682px}

**Figure 93: Brightness and Contrast Menu**

#### S 8.3.1.3 Time & Date Settings

General control panel date and time settings.

Set the system time zone, and select the date and time format to be shown on the control panel.

<span id="page-302"></span>

![](../_img/p0302-01.png){width=682px}

*Figure 94: Time and Date Menu*

Group 8.3.2 Status Line

#### P 8.3.2.1 Status Line Left

Select the parameter for the left field in the status line.

|**Default Value:**|65001 (Actual Output Value)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4332|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.|
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation<br>mode.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|

![](../_img/p0302-08.png){width=701px}

<span id="page-303"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.2.2 Status Line Right

Select the parameter for the right field in the status line.

<span id="page-304"></span>

|**Default Value:**|65002 (Actual Reference Value)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4331|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.|
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation<br>mode.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||

<span id="page-305"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.2.3 Status Line Center

Select the parameter for the center field in the status line.

|**Default Value:**|9008 (Motor Shaft Power)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4333|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**||
|---|---|---|---|
|0|None|Nothing selected.||
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.||
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation<br>mode.||
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.||
|9000|Motor Current|Shows the actual motor current.||

![](../_img/p0305-06.png){width=720px}

<span id="page-306"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|

<span id="page-307"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

### Group 8.3.3 Status Screen 1

P 8.3.3.1 Status Value 1.1

Select the parameter for status value 1.1.

|**Default Value:**|65001 (Actual Output Value)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|300|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.|
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation<br>mode.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|

![](../_img/p0307-08.png){width=720px}

<span id="page-308"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|

![](../_img/p0308-02.png){width=701px}

<span id="page-309"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.3.2 Status Value 1.2

Select the parameter for status value 1.2.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|301|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|

![](../_img/p0309-07.png){width=720px}

<span id="page-310"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.3.3 Status Value 1.3

Select the parameter for status value 1.3.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|302|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

<span id="page-311"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

![](../_img/p0311-02.png){width=720px}

<span id="page-312"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.3.4 Status Value 1.4

Select the parameter for status value 1.4.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|303|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|

<span id="page-313"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|

![](../_img/p0313-02.png){width=720px}

<span id="page-314"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.3.5 Status Value 1.5

Select the parameter for status value 1.5.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|304|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|

<span id="page-315"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

### Group 8.3.4 Status Screen 2

#### P 8.3.4.1 Status Value 2.1

Select the parameter for status value 2.1.

|**Default Value:**|9015 (Output Frequency)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|310|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|

![](../_img/p0315-08.png){width=720px}

<span id="page-316"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|

![](../_img/p0316-02.png){width=701px}

<span id="page-317"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.4.2 Status Value 2.2

Select the parameter for status value 2.2.

|**Default Value:**|9009 (Motor Torque)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|311|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|

<span id="page-318"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|

<span id="page-319"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.4.3 Status Value 2.3

Select the parameter for status value 2.3.

|**Default Value:**|9008 (Motor Shaft Power)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|312|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|

<span id="page-320"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.4.4 Status Value 2.4

Select the parameter for status value 2.4.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|313|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|

![](../_img/p0320-07.png){width=701px}

<span id="page-321"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|

<span id="page-322"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

#### P 8.3.4.5 Status Value 2.5

Select the parameter for status value 2.5.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|314|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Electrical Speed|Shows the motor shaft speed in electrical domain.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|9042|Motor Shaft Power Filtered|Shows the filtered power at the motor shaft with a filter time of 1<br>second.|
|6075|Process Controller Output|Shows the output speed of the process controller, used as the<br>speed reference for the speed controller.|
|6090|Process Controller Feedback|Shows the process controller feedback.|
|1718|Speed Reference|Shows the speed reference.|
|6092|Process Controller Setpoint|Readout of the process controller setpoint.|

<span id="page-323"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|6179|Auxiliary PID Feedback|Shows the auxiliary PID feedback.|
|6180|Auxiliary PID Reference|Shows the auxiliary PID reference.|
|6700|Signal Converter 1||
|6701|Signal Converter 2||
|6702|Signal Converter 3||
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|
|6547|Drive Thermal Load|Shows the estimated thermal load of the inverter.|
|5889|Asset Location|Specify the location of the drive to help identify it.|
|5890|Contact|Specify the contacts for this asset. Can be a name together with<br>information on how to contact this person.|
|5891|Asset ID|Assign a unique ID to the drive to help identify it in a larger<br>network.|
|5892|Asset Name|Define a name for this specific asset. If this is empty, the<br>application name is used.|
|5362|MPC Status|Shows the status of the Multi Pump Controller.|
|5331|Number of Fixed-Speed Pumps Running|Shows the number of fixed-speed pumps that are running.|
|6427|Wet Bulb Temperature|Shows the calculated Wet Bulb Temperature.|
|6431|Dew Point|Dew Point calculated from temperature and humidity.|
|6267|Auxiliary PID 2 Feedback|Shows the auxiliary PID 2 feedback.|
|6268|Auxiliary PID 2 Reference|Shows the auxiliary PID 2 reference.|

<span id="page-324"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6297|Auxiliary PID 3 Feedback|Shows the auxiliary PID 3 feedback.|
|6298|Auxiliary PID 3 Reference|Shows the auxiliary PID 3 reference.|

## Group 8.4 Date & Time

#### P 8.4.1 Time Mode

Select the time mode. Auto enables NTP.

|**Default Value:**|1 (Auto (NTP))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6232|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Manual|Disables NTP.|
|1|Auto (NTP)||

#### P 8.4.2 Date and Time

Set the actual time and date. The format is YYYY-MM-DD and HH:MM:SS.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2800|**Unit:**|–|
|**Data Type:**|DATE_AND_TIME|**Access Type:**|Read/Write|

#### P 8.4.3 NTP Server 1

Set the IPv4 address of the requested NTP server 1.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6233|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

#### P 8.4.4 NTP Server 2

Set the IPv4 address of the requested NTP server 2.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>6234|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read/Write|

#### P 8.4.5 RTC Battery Monitor

Disable the battery flat/low warning when the battery is not present. This monitor is automatically enabled when a battery is mounted. To apply the modified setting, power cycle the drive.

|**Default Value:**<br>False|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2812|**Unit:**|–|

![](../_img/p0324-20.png){width=701px}

<span id="page-325"></span>

|**Data Type:**<br>BOOL<br>**Access Type:**|Read/Write|
|---|---|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|1|Enabled|Enables the function.|

## Group 8.7 Asset Management

#### P 8.7.1 Asset Name

Define a name for this specific asset. If this is empty, the application name is used.

|**Default Value:**|\*|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5892|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

#### P 8.7.2 Asset Location

Specify the location of the drive to help identify it.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5889|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

#### P 8.7.3 Asset ID

Assign a unique ID to the drive to help identify it in a larger network.

|**Default Value:**|\*|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5891|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

#### P 8.7.4 Contact

Specify the contacts for this asset. Can be a name together with information on how to contact this person.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>5890|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read/Write|
