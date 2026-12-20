# 6.7.1 5-0* Digital I/O Mode

NOTE:

The following parameter is only available in FC 302:

l Parameter 5-02 Terminal 29 Mode

<span id="page-198"></span>

This parameter group contains parameters for configuring the input and output using NPN and PNP.

## 5-00 Digital I/O Mode

|**Default value:**|[0] PNP|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: Perform a power cycle to activate the parameter once it has been changed.

Digital inputs and programmed digital outputs are preprogrammable for operation either in PNP or NPN systems.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|PNP|Action on positive directional pulses (↕). PNP systems are pulled<br>down to GND.|
|[1]|NPN|Action on negative directional pulses (↕). NPN systems are pulled|
|||up to +24 V, internally in the drive.|

## 5-01 Terminal 27 Mode

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Converison index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Input|Defines terminal 27 as a digital input.|
|[1]|Output|Defines terminal 27 as a digital output.|

## 5-02 Terminal 29 Mode

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Input|Defines terminal 29 as a digital input.|
|[1]|Output|Defines terminal 29 as a digital output.|
