# 6.4 8-5* Digital/Bus

## 8-50 Coasting Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the coasting function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the coasting function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the coasting<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the coasting function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the coasting function.|

## 8-51 Quick Stop Select

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

<span id="page-63"></span>

|**Data type:**<br>Uint8|**Change during operation:**<br>True|
|---|---|

_1) For VLT® HVAC Drive FC 102 and VLT® AutomationDrive FC 301/FC 302, the default value is [3] Logic OR._

Select the control of the quick stop function via the terminals and/or via the bus.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input||
|[1]|Bus||
|[2]|Logic AND||
|[3]|Logic OR||
|[4]|Disabled|NOTE:This option is only available in FC 202.|
|||The quick stop function is disabled.|

## 8-52 DC Brake Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select control of the DC brake via the terminals (digital input) and/or via the fieldbus.

NOTE: When parameter 1-10 Motor Construction is set to [1] PM non-salient SPM, only selection [0] Digital input is available.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|Activate a start command via a digital input.|
|[1]|Bus|Activate a start command via a serial communication port or<br>fieldbus option.|
|[2]|Logic AND|Activate a start command via the fieldbus/serial communication<br>port and also via 1 of the digital inputs.|
|[3]|Logic OR|Activate a start command via the fieldbus/serial communication<br>port or via 1 of the digital inputs.|

## 8-53 Start Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the start function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the start function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the start<br>function.|

![](../_img/p0063-14.png){width=720px}

<span id="page-64"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the start function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the start function.|
|-54 Reversing Se<br>**Default value:**|lect<br>–|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

## 8-54 Reversing Select

Select the trigger for the reversing function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the reversing function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the reversing<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the reversing function.|
|[3]|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the reversing function.|

## 8-55 Set-up Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the setup selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the setup selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the setup<br>selection.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the setup selection.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the setup selection.|

## 8-56 Preset Reference Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-65"></span>

Select the trigger for the preset reference selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the preset reference selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the preset<br>reference selection.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the preset reference selection.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the preset reference selection.|
