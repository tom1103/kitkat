# 8.10 Group 8 Device Settings

## 8.10.1 Device Settings Overview

This parameter group contains parameters for customizing and adapting the behavior of the drive and user interface design.

## 8.10.2 Group 8.1 Status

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

<span id="page-362"></span>

## 8.10.3 Group 8.2 Units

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

#### P 8.2.3 Speed Unit

Select the speed unit.

|**Default Value:**|1 (RPM)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2813|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Hz|Use Hz as speed unit.|
|1|RPM|Use RPM as speed unit.|

## 8.10.4 Group 8.3 Control Panel

#### S 8.3.1.1 Language

#### S 8.3.1.2 Brightness & Contrast

#### S 8.3.1.3 Time & Date Settings

General control panel date and time settings.

Set the system time zone, and select the date and time format to be shown on the control panel.

### 8.10.4.1 Group 8.3.2 Status Line

#### P 8.3.2.1 Status Line Left

Select the parameter for the left field in the status line.

|**Default Value:**|65001 (Actual Output Value)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4332|**Unit:**|–|

![](../_img/p0362-22.png){width=701px}

<span id="page-363"></span>

|**Data Type:**|UDINT|**Access Type:**<br>Read/Write|
|---|---|---|
|The following are the|selections for the parameter.||
|**Selection Number**|**Selection Name**|**Selection Description**|
|0|None|Nothing selected.|
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.|
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation<br>mode.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|

![](../_img/p0363-02.png){width=720px}

<span id="page-364"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

#### P 8.3.2.2 Status Line Right

Select the parameter for the right field in the status line.

|**Default Value:**|65002 (Actual Reference Value)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4331|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.|
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation|
|||mode.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|

![](../_img/p0364-07.png){width=701px}

<span id="page-365"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|

<span id="page-366"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

#### P 8.3.2.3 Status Line Center

Select the parameter for the center field in the status line.

|**Default Value:**|9008 (Motor Shaft Power)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4333|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.|
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation<br>mode.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|

![](../_img/p0366-07.png){width=701px}

<span id="page-367"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|

<span id="page-368"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

### 8.10.4.2 Group 8.3.3 Status Screen 1

#### P 8.3.3.1 Status Value 1.1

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
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|

<span id="page-369"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

#### P 8.3.3.2 Status Value 1.2

Select the parameter for status value 1.2.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|301|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

<span id="page-370"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|

<span id="page-371"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

#### P 8.3.3.3 Status Value 1.3

Select the parameter for status value 1.3.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|302|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|

![](../_img/p0371-07.png){width=720px}

<span id="page-372"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|

<span id="page-373"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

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
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|

![](../_img/p0373-07.png){width=720px}

<span id="page-374"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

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
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|

![](../_img/p0374-07.png){width=701px}

<span id="page-375"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|

![](../_img/p0375-02.png){width=720px}

<span id="page-376"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

### 8.10.4.3 Group 8.3.4 Status Screen 2

#### P 8.3.4.1 Status Value 2.1

Select the parameter for status value 2.1.

|**Default Value:**|9010 (Motor Shaft Speed)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|310|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|

![](../_img/p0376-08.png){width=701px}

<span id="page-377"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

P 8.3.4.2 Status Value 2.2

<span id="page-378"></span>

Select the parameter for status value 2.2.

|**Default Value:**|9009 (Motor Torque)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|311|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|

![](../_img/p0378-05.png){width=701px}

<span id="page-379"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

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
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|

![](../_img/p0379-07.png){width=720px}

<span id="page-380"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|

<span id="page-381"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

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
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|

<span id="page-382"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

#### P 8.3.4.5 Status Value 2.5

Select the parameter for status value 2.5.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|314|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

<span id="page-383"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|Nothing selected.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|
|881|Touch Probe 1 Recorded Position|Shows the recorded actual position at the latest touch probe 1<br>event.|
|882|Touch Probe 1 Counter|Shows the number of detected touch probe 1 events since the<br>counter was reset.|
|894|Touch Probe 2 Recorded Position|Shows the recorded actual position at the latest touch probe 2<br>event.|

<span id="page-384"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|895|Touch Probe 2 Counter|Shows the number of detected touch probe 2 events since the<br>counter was reset.|
|896|Touch Probe Distance|Shows the distance between the events at source B and source A.<br>The value is updated at the event of source B.|
|897|Distance Measurement Counter|Shows a continuous counter which is incremented with each<br>event of a distance calculation. The counter starts from 0 and<br>wraps around when exceeding 65535. The counter is reset to 0<br>when a source selection is set to Disabled.|
|9013|Superimposed Actual Distance|Shows the actual covered distance of an active superimposed<br>movement. The value is reset a every start of a superimposed<br>movement.|
|21091|Logic Running Mode|Select the running mode for Logic.|
|21094|Logic State|Shows the current active state in Logic.|
|21095|Logic Time In Current State|Shows the time that the current state in Logic has been active.|
|9015|Output Frequency|Shows the output frequency.|
|2009|Active Running Hours|Shows the total number of active running hours of the motor.|
|2002|Energy Consumption|Shows the energy consumed.|

## 8.10.5 Group 8.4 Date & Time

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

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|

<span id="page-385"></span>

|**Parameter Number:**|6233|**Unit:**|–|
|---|---|---|---|
|**Data Type:**<br>8.4.4 NTP Server 2|STRING|**Access Type:**|Read/Write|
|et the IPv4 address of<br>**Default Value:**|the requested NTP server 2.<br>–|**Parameter Type:**|Range (\* — \*)|
|**Parameter Number:**|6234|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

#### P 8.4.4 NTP Server 2

Set the IPv4 address of the requested NTP server 2.

#### P 8.4.5 RTC Battery Monitor

Disable the battery flat/low warning when the battery is not present. This monitor is automatically enabled when a battery is mounted. To apply the modified setting, power cycle the drive.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2812|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

## 8.10.6 Logic (Menu Index 8.5)

For more information on the MyDrive Insight Logic feature, see <u>[MyDrive Insight Logic Feature Application Guide.](https://assets.danfoss.com/documents/latest/516135/AB488939801871en-000301.pdf)</u>

### 8.10.6.1 Status (Menu Index 8.5.1)

#### P 8.5.1.1 Logic Speed Reference

Shows Logic speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|21110|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 8.5.1.2 Logic Torque Reference

Shows Logic torque reference.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|21111|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 8.5.1.4 Logic Position Reference

Shows Logic position reference.

<span id="page-386"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|21113|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

## 8.10.7 Group 8.6 Preconfigured Parameter Sets

With the preconfigured parameter sets function, a whole set of parameters can be set at once. The function makes it possible, for example, to set all relevant parameters for a motor to the motor manufacturer's specification for best performance. The parameters are set automatically when the relevant selection is selected for the preconfiguration parameter, in parameter group 8.6 Preconfigured Parameter Sets.

If the parameters were set unintentionally, or the settings must be reverted, they can be reset to the factory defaults.

#### P 8.6.1 OGD Selection

Selects a predefined parameter set for the different One Gear Drive motors. The drive is set up according to the specifications of the motor manufacturer to get the best performance.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|404|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

## 8.10.8 Group 8.7 Asset Management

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

<span id="page-387"></span>

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5890|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|
