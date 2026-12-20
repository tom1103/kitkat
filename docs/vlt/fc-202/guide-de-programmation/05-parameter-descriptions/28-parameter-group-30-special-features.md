# 5.28 Parameter Group 30- Special Features

## 5.28.1 30-2* Adv. Start Adjust

### 30-20 High Starting Torque Time [s]

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Define for how long the increased high starting torque current defined in parameter 30-21 High Starting Torque Current should be applied.

### 30-21 High Starting Torque Current [%]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 200.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the high starting current that should be applied for the time specified in parameter 30-20 High Starting Torque Time. The increased current will improve the starting torque and starting performance in demanding applications. The high starting torque current is valid for VVC+ and flux in speed open loop. The parameter can be used with the following motors:

- SPM

- IPM

- SynRM

- PMaSynRM

### 30-22 Locked Rotor Protection

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Available for PM motors only, in flux sensorless mode and VVC+ open-loop mode.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|On|Protects the motor from the locked rotor condition. The control<br>algorithm detects a possible locked rotor condition in the motor|
|||and trips the drive to protect the motor.|

### 30-23 Locked Rotor Detection Time [s]

|**Default value:**|0.10 s|**Parameter type:**|Range, 0.05 - 1 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint8|**Change during operation:**|True|

Time period for detecting the locked rotor condition. A low parameter value leads to faster detection.

<span id="page-593"></span>

### 30-24 Locked Rotor Detection Speed Error [%]

|**Default value:**|25%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

Detects locked rotor condition for SPMSM at high speed.

## 5.28.2 30-5* Unit Configuration

### 30-50 Heat Sink Fan Mode

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select how the heat sink fan responds to operating conditions. Use parameter 14-52 Fan Control to control the minimum fan speed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Simple profile|The simple profile is a passive fan control based on the current<br>temperature state of the drive. This option represents the classic<br>operating behavior of fans.|
|[1]|Reduced acoustics||
|[2]|Standard||
|[3]|Cooler operation||

## 5.28.3 30-8* Compatibility (I)

### 30-81 Brake Resistor (ohm)

|**Default value:**|Size related|**Parameter type:**|Range, 5 - 65535.00 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the brake resistor value in Ω. This value is used for monitoring the power to the brake resistor in parameter 2-13 Brake Power Monitoring. This parameter is only active in drives with an integral dynamic brake.

### 30-85 Motor Frequency

|**Default value:**|Size related|**Parameter type:**|Range, 5.0 - 1000.0 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|False|

**NOTE:** Changing this parameter affects the settings of other parameters.

Enter the motor frequency from the motor nameplate data.
