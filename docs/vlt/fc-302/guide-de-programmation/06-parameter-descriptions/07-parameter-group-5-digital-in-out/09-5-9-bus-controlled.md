# 6.7.9 5-9* Bus-controlled

NOTE: The following parameters are only available in FC 302.

This parameter group contains parameters for selecting digital and relay outputs via a fieldbus setting.

## 5-90 Digital & Relay Bus Control

|**Default value:**|0|**Parameter type:**|Range, 0 - 0xFFFFFFFF|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter holds the state of the digital outputs and relays that is controlled by bus. A logical 1 indicates that the output is high or active. A logical 0 indicates that the output is low or inactive.

**Table 38: Bus-controlled Digital Outputs and Relays**

|**Bit**|**Output/Relay**|
|---|---|
|0|Digital output terminal 27|
|1|Digital output terminal 29|
|2|Digital output terminal X30/6|
|3|Digital output terminal X30/7|
|4|Relay 1 output terminal|
|5|Relay 2 output terminal|
|6|Option B relay 1 output terminal|
|7|Option B relay 2 output terminal|
|8|Option B relay 3 output terminal|
|9-15|Reserved for future terminals|
|16|Option C relay 1 output terminal|
|17|Option C relay 2 output terminal|
|18|Option C relay 3 output terminal|
|19|Option C relay 4 output terminal|
|20|Option C relay 5 output terminal|
|21|Option C relay 6 output terminal|
|22|Option C relay 7 output terminal|

<span id="page-270"></span>

**Table 38: Bus-controlled Digital Outputs and Relays -** (continued)

|**Bit**|**Output/Relay**|
|---|---|
|23|Option C relay 8 output terminal|
|21–31|Reserved for future terminals|

## 5-93 Pulse Out #27 Bus Control

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

Set the output frequency transferred to output terminal 27 when the terminal is configured as [45] Bus Controlled in parameter 5-60 Terminal 27 Pulse Output Variable.

## 5-94 Pulse Out #27 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the output frequency transferred to output terminal 27 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-60 Terminal 27 Pulse Output Variable and a timeout is detected.

## 5-95 Pulse Out #29 Bus Control

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

Set the output frequency transferred to output terminal 29 when the terminal is configured as [45] Bus Controlled in parameter 5-63 Terminal 29 Pulse Output Variable.

## 5-96 Pulse Out #29 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the output frequency transferred to output terminal 29 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-63 Terminal 29 Pulse Output Variable and a timeout is detected.

## 5-97 Pulse Out #30/6 Bus Control

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

<span id="page-271"></span>

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [45] Bus ctrl. in parameter 5-66 Terminal X30/6 Pulse Output Variable.

## 5-98 Pulse Out #30/6 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Changing during operation:**|True|

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-66 Terminal X30/6 Pulse Output Variable and a timeout is detected.
