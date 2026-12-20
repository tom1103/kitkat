# 5.7.8 5-9* Bus-controlled

This parameter group selects digital and relay outputs via a fieldbus setting.

## 5-90 Digital & Relay Bus Control

|**Default value:**|0|**Parameter type:**|Range, 0 - 0xFFFFFFFF|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-184"></span>

This parameter holds the state of the digital outputs and relays that is controlled by bus. A logical 1 indicates that the output is high or active. A logical 0 indicates that the output is low or inactive.

## 5-92 Application Bus Control

|**Default value:**|0|**Parameter type:**|Range, 0 - 0xFFFFFFFF|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Use this parameter for writing control words from BacNetIP to sleep, external interlock, and latched pump derag requests.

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

![](../../_img/p0184-19.png){width=701px}

<span id="page-185"></span>

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [45] Bus ctrl. in parameter 5-66 Terminal X30/6 Pulse Output Variable.

## 5-98 Pulse Out #30/6 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Changing during operation:**|True|

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-66 Terminal X30/6 Pulse Output Variable and a timeout is detected.
