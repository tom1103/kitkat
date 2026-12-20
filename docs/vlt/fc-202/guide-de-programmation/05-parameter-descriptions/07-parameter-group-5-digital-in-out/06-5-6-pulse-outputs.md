# 5.7.6 5-6* Pulse Outputs

Parameters for configuring the scaling and output functions of pulse outputs. The pulse outputs are designated to terminal 27 or 29. Select terminal 27 output in parameter 5-01 Terminal 27 Mode and terminal 29 in parameter 5-02 Terminal 29 Mode.

<span id="page-180"></span>

![](../../_img/p0180-01.png){width=683px}

**Figure 61: Pulse Output**

## 5-60 Terminal 27 Pulse Output Variable

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No operation|Select the display output for te|rminal 27.|
|[45]|Bus ctrl.|||
|[48]|Bus ctrl., timeout|||
|[51]|MCO controlled|||
|[100]|Output freq. 0–100|||
|[101]|Reference min–max|||
|[102]|Feedback ±200%|||
|[103]|Motor cur. 0–IMAX|||
|[104]|Torque 0–Tlim|||
|[105]|Torque 0–Tnom|||
|[106]|Power 0–Pnom|||
|[107]|Speed 0–HighLim|||
|[108]|Torque ±160%|||
|[109]|Out frq 0–FMAX|||
|[113]|Ext. closed loop 1|||
|[114]|Ext. closed loop 2|||
|[115]|Ext. closed loop 3|||
|[116]|Cascade reference|||

![](../../_img/p0180-05.png){width=362px}

## 5-62 Pulse Output Max Freq #27

|**Default value:**|5000 Hz|**Parameter type:**|Range,|0 - 32000 Hz|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0||

<span id="page-181"></span>

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.

## 5-63 Terminal 29 Pulse Output Variable

|**Default value:**|[0] No operation|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|No operation|Select the display output for terminal 27.|
|[45]|Bus ctrl.|Control the digital outputs via bus. The state of the output is set<br>in parameter5-90 Digital & Relay Bus Control. The output state is<br>retained if a bus timeout occurs.|
|[48]|Bus ctrl., timeout||
|[51]|MCO controlled||
|[100]|Output freq. 0–100||
|[101]|Reference min–max||
|[102]|Feedback ±200%||
|[103]|Motor cur. 0–IMAX||
|[104]|Torque 0–Tlim||
|[105]|Torque 0–Tnom||
|[106]|Power 0–Pnom||
|[107]|Speed 0–HighLim||
|[108]|Torque ±160%||
|[109]|Out frq 0–FMAX||
|[113]|Ext. closed loop 1||
|[114]|Ext. closed loop 2||
|[115]|Ext. closed loop 3||
|[116]|Cascade reference||

## 5-65 Pulse Output Max Freq #29

|**Default value:**|5000 Hz|**Parameter type:**|Range, 0 - 32000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.

## 5-66 Terminal X30/6 Pulse Output Variable

|**Default value:**|[0] No operation|**Parameter type:**<br>Option|
|---|---|---|

<span id="page-182"></span>

|**Setup:**|All setups|**Conversion index:**<br>–|
|---|---|---|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|No operation|Select the display output for terminal 27.|
|[45]|Bus ctrl.|Control the digital outputs via bus. The state of the output is set<br>in parameter5-90 Digital & Relay Bus Control. The output state is<br>retained if a bus timeout occurs.|
|[48]|Bus ctrl., timeout||
|[51]|MCO controlled||
|[100]|Output freq. 0–100||
|[101]|Reference min–max||
|[102]|Feedback ±200%||
|[103]|Motor cur. 0–IMAX||
|[104]|Torque 0–Tlim||
|[105]|Torque 0–Tnom||
|[106]|Power 0–Pnom||
|[107]|Speed 0–HighLim||
|[108]|Torque ±160%||
|[109]|Out frq. 0–FMAX||
|[113]|Ext. closed loop 1||
|[114]|Ext. closed loop 2||
|[115]|Ext. closed loop 3||
|[116]|Cascade reference||

## 5-68 Pulse Output Max Freq #30/6

|**Default value:**|5000 Hz|**Parameter type:**|Range, 0 - 32000 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the maximum frequency for terminal 27 corresponding to the output variable selected in parameter 5-60 Terminal 27 Pulse Output Variable.
