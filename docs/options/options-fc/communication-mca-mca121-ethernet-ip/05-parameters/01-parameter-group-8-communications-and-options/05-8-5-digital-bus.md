# 5.1.5 8-5* Digital/Bus

NOTE: The parameters in this group are only active when parameter 8-01 Control Site is set to [0] Digital and control word.

## 8-50 Coasting Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the coasting function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the coasting function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the coasting|
|||function.|

![](../../_img/p0075-17.png){width=720px}

<span id="page-76"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the coasting function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers|
|||the coasting function.|

### 8-51 Quick Stop Select

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102 and VLT® AutomationDrive FC 301/FC 302, the default value is [3] Logic OR._

Select the control of the quick stop function via the terminals and/or via the bus.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input||
|[1]|Bus||
|[2]|Logic AND||
|[3]|Logic OR||
|[4]|Disabled|NOTE: This option is only available in FC 202.|
|||The quick stop function is disabled.|

### 8-52 DC Brake Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select control of the DC brake via the terminals (digital input) and/or via the fieldbus.

NOTE: When parameter 1-10 Motor Construction is set to [1] PM non-salient SPM, only selection [0] Digital input is available.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|Activate a start command via a digital input.|
|[1]|Bus|Activate a start command via a serial communication port or|
|||fieldbus option.|
|[2]|Logic AND|Activate a start command via the fieldbus/serial communication|
|||port and also via 1 of the digital inputs.|
|[3]|Logic OR|Activate a start command via the fieldbus/serial communication|
|||port or via 1 of the digital inputs.|

<span id="page-77"></span>

### 8-53 Start Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the start function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the start function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the start<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the start function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the start function.|

### 8-54 Reversing Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the reversing function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the reversing function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the reversing<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the reversing function.|
|[3]|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the reversing function.|

### 8-55 Set-up Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the setup selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the setup selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the setup|
|||selection.|

<span id="page-78"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the setup selection.||
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the setup selection.||

### 8-56 Preset Reference Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the preset reference selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the preset reference selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the preset<br>reference selection.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the preset reference selection.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the preset reference selection.|

### 8-57 PROFIdrive OFF2 Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only valid for VLT® AutomationDrive FC 301/FC 302

Select control of the drive OFF2 selection via the terminals (digital input) and/or via the fieldbus. This parameter is active only when parameter 8-01 Control Site is set to [0] Digital and ctrl. word and parameter 8-10 Control Word Profile is set to [1] PROFIdrive profile.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input||
|[1]|Bus||
|[2]|Logic AND||
|[3]*|Logic OR||

### 8-58 PROFIdrive OFF3 Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../../_img/p0078-12.png){width=701px}

<span id="page-79"></span>

#### NOTE: This parameter is only valid for VLT® AutomationDrive FC 302/FC 302.

Select control of the drive OFF3 selection via the terminals (digital input) and/or via the fieldbus. This parameter is active only when parameter 8-01 Control Site is set to [0] Digital and ctrl. word and parameter 8-10 Control Word Profile is set to [1] PROFIdrive profile.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input||
|[1]|Bus||
|[2]|Logic AND||
|[3]*|Logic OR||
