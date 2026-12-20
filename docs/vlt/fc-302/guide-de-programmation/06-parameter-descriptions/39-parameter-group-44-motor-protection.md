# 6.39 Parameter Group 44- Motor Protection

## 6.39.1 44-2* Check Motor

NOTE: This parameter group is only available in FC 302.

This parameter group contains parameters for configuration and readout for the "check for correct motor" functionality enabled in parameter 1-47 Torque Calibration by selecting either [5] 1st start check motor or [6] Every st. check motor.

#### 44-20 Max Cable Resistance

|**Default value:**|0.0 Ohm|**Parameter type:**|Range, 0.0 - 100.0000 Ohm|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the resistance to be used as an offset for the Rs maximum value used in parameter 1-47 Torque Calibration, options [5] 1st start check motor and [6] Every st. check motor.

#### 44-27 Estimated D-axis Inductance (Ld)

|**Default value:**|0.000 mH|**Parameter type:**|Range, 0.000 - 1000000.000|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-6|
|**Data type:**|Uint32|**Change during operation:**|True|

When [5] 1st start check motor or [6] Every st. check motor is selected in parameter 1-47 Torque Characteristics, the last estimated Ld is shown.

#### 44-29 Estimated Back EMF at 1000 RPM

|**Default value:**|0 V|**Parameter type:**|Range, 0 - 65000 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

When [5] 1st start check motor or [6] Every st. check motor is selected in parameter 1-47 Torque Characteristics, the last estimated Back EMF at 1000 RPM is shown.
