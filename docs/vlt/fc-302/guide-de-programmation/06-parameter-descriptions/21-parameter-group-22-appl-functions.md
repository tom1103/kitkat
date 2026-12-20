# 6.21 Parameter Group 22- Appl. Functions

## 6.21.1 22-0* Miscellaneous

### 22-00 External Interlock Delay

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the delay time for the external interlock command.

### 22-03 Start Command Delay

|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 100 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is suited for lift applications and can be set to suppress contact bounce or delay the start command. Start will only be activated when the signal has been stable for the time set in this parameter. The function is active on digital input, FC port, and fieldbus options.
