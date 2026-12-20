# 5.7.1 5-0* Digital I/O Mode

Parameters for configuring the input and output using NPN and PNP.

## 5-00 Digital I/O Mode

|**Default value:**|[0] PNP - Active at 24V|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

**NOTE:** Perform a power cycle to activate the parameter once it has been changed.

Digital inputs and programmed digital outputs are preprogrammable for operation either in PNP or NPN systems.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|PNP - Active at 24V|Action on positive directional pulses (0). PNP systems are pulled<br>down to GND.|
|[1]|NPN - Active at 0V|Action on negative directional pulses (1). NPN systems are pulled<br>up to +24 V, internally in the drive.|

## 5-01 Terminal 27 Mode

|**Default value:**<br>[0] Input|**Parameter type:**|Option|
|---|---|---|

<span id="page-142"></span>

|**Setup:**|All setups|**Converison index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Input|Defines terminal 27 as a digital|input.|
|[1]|Output|Defines terminal 27 as a digital|output.|
|**5-02 Terminal 29**|**Mode**|||
|**Default value:**|[0] Input|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Input|Defines terminal 29 as a digital|input.|
|[1]|Output|Defines terminal 29 as a digital|output.|
