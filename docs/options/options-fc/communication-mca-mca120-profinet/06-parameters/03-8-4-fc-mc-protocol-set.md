# 6.3 8-4* FC MC Protocol Set

## 8-46 BTM Transaction Status

|**Default value:**|[0] Off|**Parameter type:**<br>Readout|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Off||
|[1]|Transaction started||
|[2]|Commit transaction||
|[3]|Transaction timeout||
|[4]|Err. non-existing par.||
|[5]|Err. par. out of range||
|[6]|Transaction failed||
|[7]|SO config check||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[8]|SO config check done|NOTE:This option is only available in VLT® AutomationDrive FC 302.|

<span id="page-62"></span>

## 8-47 BTM Timeout

|**Default value:**|60 s|**Parameter type:**|Range,|1 - 360 s|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|False||

Select the BTM timeout after a BTM transaction has been started. Timeout is between each acyclic write of parameters.

## 8-48 BTM Maximum Errors

|**Default value:**|21|**Parameter type:**|Range, 0 - 21|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the maximum allowed number of bulk transfer mode errors before aborting. If it is set to maximum, there is no abort.

## 8-49 BTM Error Log

|**Defaul value:**|Size related|**Parameter type:**|Array [22]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

List of parameters that failed during bulk transfer mode. The value after the decimal break is the fault code (255 stands for no error).
