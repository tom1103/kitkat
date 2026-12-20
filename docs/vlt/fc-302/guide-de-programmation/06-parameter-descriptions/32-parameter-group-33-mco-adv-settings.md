# 6.32 Parameter Group 33- MCO Adv. Settings

## 6.32.1 33-0* Home Motion

### 33-00 Force HOME

|**Default value:**|[0] Home not forced|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Home not forced|||
|[1]|Home forced|||

### 33-01 Zero Point Offset from Home Pos.

|**Default value:**|0|**Parameter type:**|Range, -1073741824 -|
|---|---|---|---|
||||1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Use this parameter to set an offset of 0 (home position) compared to the position after homing.

### 33-02 Ramp for Home Motion

|**Default value:**|10|**Parameter type:**|Range, -1 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter defines the ramp time (in ms) from standstill to the value set in parameter 32-80 Maximum Allowed Velocity.

### 33-03 Velocity for Home Motion

|**Default value:**|10|**Parameter type:**|Range, -100 - 100|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter defines the velocity of homing. It must not exceed parameter 32-80 Maximum Allowed Velocity.

### 33-04 Behavior During HomeMotion

|**Default value:**|[0] Reverse and index|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0650-17.png){width=701px}

<span id="page-651"></span>

Define the behavior when the home switch is found: Reversing without index (0 pulse) search, or forwarding without index search.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Revers and index|||
|[1]|Revers no index|||
|[2]|Forward and index|||
|[3]|Forward no index|||
|6.32.2 33-1* S|ynchronization|||
|33-10 Sync Factor|Master|||
|**Default value:**|1|**Parameter type:**|Range, -1073741824 -<br>1073741823|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Int32|**Change during operation:**|True|
|33-11 Sync Factor|Slave|||
|**Default value:**|1|**Parameter type:**|Range, -1073741824 -<br>1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

33-12 Position Offset for Synchronization

|**Default value:**|0|**Parameter type:**|Range, -1073741824 -<br>1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|
|33-13 Accuracy W|indow for Position Sync.|||
|**Default value:**|1000|**Parameter type:**|Range, -1073741824 -<br>1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|
|33-14 Relative Sla|ve Velocity Limit|||
|**Default value:**|0%|**Parameter type:**|0 - 100%|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Default value:**|Uint8|**Change during operation:**|True|
|33-15 Marker Num|ber for Master|||
|**Default value:**|1|**Parameter type:**|Range, 1 - 10000|
|**Setup:**|2 setups|**Conversion index:**|0|

<span id="page-652"></span>

|**Data type:**|Uint16|**Change during operation:**|True|
|---|---|---|---|
|33-16 Marker Nu|mber for Slave|||
|**Default value:**|1|**Parameter type:**|Range, 1 - 10000|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|
|33-17 Master Mar<br>|ker Distance|||
|**Default value:**|4096|**Parameter type:**|Range, 0 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|
|33-18 Slave Mark|er Distance|||
|**Default value:**|4096|**Parameter type:**|Range, 0 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>33-19 Master Mar|Uint32<br>ker Type|**Change during operation:**|True|
|**Default value:**|[0] Encoder Z positive|**Parameter type:**|Option, Array [4]|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Encoder Z positive|||
|[1]|Encoder Z negative|||
|[2]|Ext. marker positive|||
|[3]|Ext. marker negative|||
|33-20 Slave Mark|er Type|||

|**Default value:**|[0] Encoder Z positive|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Encoder Z positive|||
|[1]|Encoder Z negative|||
|[2]|Ext. marker positive|||
|[3]|Ext. marker negative|||

<span id="page-653"></span>

### 33-21 Master Marker Tolerance Window

|**Default value:**|0|**Parameter type:**|Range, 0 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

### 33-22 Slave Marker Tolerance Window

|**Default value:**|0|**Parameter type:**|Range, 0 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

### 33-23 Start Behavior for Marker Sync

|**Default value:**|[0] Leading marker|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Leading marker|||
|[1]|Following marker|||
|[2]|Closest marker|||
|[3]|Master vel/ldg mrk|||
|[4]|Master vel/flw mrk|||
|[5]|Master vel/cls mrk|||
|[6]|Next 2 markers|||
|[7]|Start with poly5|||
|[1000]|Ldg mrk late offs|||
|[1001]|Flw mrk late offs|||
|[1002]|Cls mark late offs|||
|[1003]|Mv/ldg mrk/lt off|||
|[1004]|Mv/flw mrk/lt off|||
|[1005]|Mv/cls mrk/lt off|||
|[1006]|Next 2 mrk/lt off|||
|[1007]|Poly5/late offs|||
|[2000]|Camstart mast mrk|||

### 33-24 Marker Number for Fault

|**Default value:**|10|**Parameter type:**|Range, 0 - 10000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0653-09.png){width=720px}

<span id="page-654"></span>

### 33-25 Marker Number for Ready

|**Default value:**|1|**Parameter type:**|Range, 0 - 10000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>3-26 Velocity Fil|Uint16<br>ter|**Change during operation:**|True|
|**Default value:**|0 us|**Parameter type:**|Range, -1073741824 -<br>1073741823 us|
|**Setup:**|2 setups|**Conversion index:**|-6|
|**Data type:**<br>3-27 Offset Filte|Int32<br>r Time|**Change during operation:**|True|
|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|
|3-28 Marker Filt<br>**Default value:**|er Configuration<br>[0] Marker Filter 1|**Parameter type:**|Option|
|**Setup:**|2 seutps|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Marker filter 1|||
|[1]|Marker filter 2|||
|[2]|Correction syncfact|||
|[4]|Correction time|||
|[16]|No marker dist. corr|||

33-26 Velocity Filter

33-27 Offset Filter Time

33-28 Marker Filter Configuration

### 33-29 Filter Time for Marker Filter

|**Default value:**|0 ms|**Parameter type:**|Range, -1073741824 -|
|---|---|---|---|
||||1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

### 33-30 Maximum Marker Correction

|**Default value:**|0|**Parameter type:**|Range, 0 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-655"></span>

### 33-31 Synchronization Type

|**Default value:**|[0] Standard|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Standard|||
|[1]|Look ahead|||

### 33-32 Feed Forward Velocity Adaptation

|**Default value:**|0|**Parameter type:**|Range, 0 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

### 33-33 Velocity Filter Window

|**Default value:**|0|**Parameter type:**|Range, 0 - 1073741823|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|
|3-34 Slave Marke<br>**Default value:**|r Filter Time<br>0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

### 33-34 Slave Marker Filter Time

## 6.32.3 33-4* Limit Handling

### 33-40 Behavior atEnd Limit Switch

|**Default value:**|[0] Call error handler|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Call error handler|||
|[1]|Controlled stop|||

### 33-41 Negative Software End Limit

|**Default value:**|-500000|**Parameter type:**|Range, -1073741824 -|
|---|---|---|---|
||||1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0655-13.png){width=720px}

<span id="page-656"></span>

This parameter is active only during positioning if parameter 33-42 Negative Software Limit Active is set to [1] Active. When parameter 34-50 Actual Position reaches below the negative software limit set in this parameter, a position control fault alarm is reported.

### 33-42 Positive Software End Limit

|**Default value:**|500000|**Parameter type:**|Range, -1073741824 -|
|---|---|---|---|
||||1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter is active only during positioning if parameter 33-42 Negative Software Limit Active is set to [1] Active. When parameter 34-50 Actual Position reaches below the negative software limit set in this parameter, a position control fault alarm is reported.

### 33-43 Negative Software End Limit Active

|**Default value:**|[0] Inactive|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Inactive|||
|[1]|Active|||

### 33-44 Positive Software End Limit Active

|**Default value:**|[0] Inactive|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

When this parameter is set to active, the drive continuously checks whether the target position is above the positive software limit. If the position is outside the limit, an error is issued and the drive control is switched off.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Inactive||
|[1]|Active||

### 33-45 Time in Target Window

|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 10 ms|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Uint8|**Change during operation:**|True|
|3-46 Target Win<br>**Default value:**|dow LimitValue<br>1|**Parameter type:**|Range, 1 - 10000|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

33-46 Target Window LimitValue

![](../_img/p0656-14.png){width=701px}

<span id="page-657"></span>

33-47 Size of Target Window

|**Default value:**|0|**Parameter type:**|Range, 0 - 10000|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Defines the size of the target window with user unit. A position is only viewed as reached when the actual position is within this window.

## 6.32.4 33-5* I/O Configuration

33-50 Terminal X57/1 Digital Input

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Default value:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||

33-51 Terminal X57/2 Digital Input

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||

![](../_img/p0657-09.png){width=720px}

<span id="page-658"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Home switch nc||
|[3]|Neg. end switch no||
|[4]|Neg. end switch nc||
|[5]|Posi. end switch no||
|[6]|Posi. end switch nc||
|[7]|Error clear no||
|[8]|Error clear nc||
|[9]|Break prog. exe no||
|[10]|Break prog. exe nc||
|[11]|Cont. prog. exe no||
|[12]|Cont. prog. exe nc||
|[13]|Start prog. exe no||
|[14]|Start prog. exe nc||
|[15]|Program select||

### 33-52 Terminal X57/3 Digital Input

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||

![](../_img/p0658-04.png){width=701px}

<span id="page-659"></span>

### 33-53 Terminal X57/4 Digital Input

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||

### 33-54 Terminal X57/5 Digital Input

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||

![](../_img/p0659-05.png){width=720px}

<span id="page-660"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||
|3-55 Terminal X5<br>**Default value:**|7/6 Digital Input<br>[0] No function|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||

### 33-55 Terminal X57/6 Digital Input

### 33-56 Terminal X57/7 Digital Input

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-661"></span>

|**Option**<br>**Name**|**Description**|
|---|---|
|[0]*<br>No function||
|[1]<br>Home switch no||
|[2]<br>Home switch nc||
|[3]<br>Neg. end switch no||
|[4]<br>Neg. end switch nc||
|[5]<br>Posi. end switch no||
|[6]<br>Posi. end switch nc||
|[7]<br>Error clear no||
|[8]<br>Error clear nc||
|[9]<br>Break prog. exe no||
|[10]<br>Break prog. exe nc||
|[11]<br>Cont. prog. exe no||
|[12]<br>Cont. prog. exe nc||
|[13]<br>Start prog. exe no||
|[14]<br>Start prog. exe nc||
|[15]<br>Program select||
|33-57 Terminal X57/8 Digital Input||

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||

![](../_img/p0661-03.png){width=720px}

<span id="page-662"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[14]|Start prog. exe nc|||
|[15]|Program select|||
|33-58 Terminal X5<br>**Default value:**|7/9 Digital Input<br>[0] No function|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||
|33-59 Terminal X5|7/10 Digital Input|||

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Changing during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||

![](../_img/p0662-03.png){width=701px}

<span id="page-663"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[5]|Posi. end switch no||
|[6]|Posi. end switch nc||
|[7]|Error clear no||
|[8]|Error clear nc||
|[9]|Break prog. exe no||
|[10]|Break prog. exe nc||
|[11]|Cont. prog. exe no||
|[12]|Cont. prog. exe nc||
|[13]|Start prog. exe no||
|[14]|Start prog. exe nc||
|[15]|Program select||

### 33-60 Terminal X59/1 and X59/2 Mode

|**Default value:**|[1] Output|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]|Input|||
|[1]*|Output|||

### 33-61 Terminal X59/1 Digital Input

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||

![](../_img/p0663-06.png){width=720px}

<span id="page-664"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||
|33-62 Terminal X|59/2 Digital Input|||
|**Default value:**|[0] No function|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Home switch no|||
|[2]|Home switch nc|||
|[3]|Neg. end switch no|||
|[4]|Neg. end switch nc|||
|[5]|Posi. end switch no|||
|[6]|Posi. end switch nc|||
|[7]|Error clear no|||
|[8]|Error clear nc|||
|[9]|Break prog. exe no|||
|[10]|Break prog. exe nc|||
|[11]|Cont. prog. exe no|||
|[12]|Cont. prog. exe nc|||
|[13]|Start prog. exe no|||
|[14]|Start prog. exe nc|||
|[15]|Program select|||
|33-63 Terminal X|59/1 Digital Output|||

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-665"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Moving no||
|[2]|Moving nc||
|[3]|Error no||
|[4]|Error nc||
|[5]|Brake control no||
|[6]|Brake control nc||

### 33-64 Terminal X59/2 Digital Output

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Moving no|||
|[2]|Moving nc|||
|[3]|Error no|||
|[4]|Error nc|||
|[5]|Brake control no|||
|[6]|Brake control nc|||

### 33-65 Terminal X59/3 Digital Output

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Moving no|||
|[2]|Moving nc|||
|[3]|Error no|||
|[4]|Error nc|||
|[5]|Brake control no|||
|[6]|Brake control nc|||

### 33-66 Terminal X59/4 Digital Output

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|

![](../_img/p0665-08.png){width=720px}

<span id="page-666"></span>

|**Data type:**|Uint8|**Change during operation:**|True|
|---|---|---|---|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Moving no|||
|[2]|Moving nc|||
|[3]|Error no|||
|[4]|Error nc|||
|[5]|Brake control no|||
|[6]|Brake control nc|||

### 33-67 Terminal X59/5 Digital Output

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Moving no|||
|[2]|Moving nc|||
|[3]|Error no|||
|[4]|Error nc|||
|[5]|Brake control no|||
|[6]|Brake control nc|||

### 33-68 Terminal X59/6 Digital Output

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Coinversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Moving no|||
|[2]|Moving nc|||
|[3]|Error no|||
|[4]|Error nc|||
|[5]|Brake control no|||
|[6]|Brake control nc|||

<span id="page-667"></span>

### 33-69 Terminal X59/7 Digital Output

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Moving no|||
|[2]|Moving nc|||
|[3]|Error no|||
|[4]|Error nc|||
|[5]|Brake control no|||
|[6]|Brake control nc|||

### 33-70 Terminal X59/8 Digital Output

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No function|||
|[1]|Moving no|||
|[2]|Moving nc|||
|[3]|Error no|||
|[4]|Error nc|||
|[5]|Brake control no|||
|[6]|Brake control nc|||

## 6.32.5 33-8* Global Parameters

### 33-80 Activated Program Number

|**Default value:**|-1|**Parameter type:**|Range, -1 - 127|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|True|
|3-81 Power-up S<br>**Default value:**|tate<br>[1] Motor on|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 33-81 Power-up State

![](../_img/p0667-09.png){width=720px}

<span id="page-668"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Motor off|||
|[1]*|Motor on|||
|33-82 Drive Statu|s Monitoring|||
|**Default value:**|[1] On|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Off|||
|[1]*|On|||
|33-83 Behavior af|terError|||
|**Default value:**|[0] Coast|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Coast|||
|[1]|Coast and brake|||
|[2]|Controlled stop|||
|[3]|Contr.stop + brake|||
|[5]|Only errorhandler|||

### 33-84 Behavior afterEsc.

|**Default value:**|[0] Controlled stop|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Controlled stop|||
|[1]|Contr. stop + outp=0|||
|[2]|Contr. stop + outp=1|||

### 33-85 MCO Supplied by External 24VDC

|**Default value:**|[0] No|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0668-06.png){width=701px}

<span id="page-669"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|No|||
|[1]<br>3-86 Terminal at|Yes<br>Alarm|||
|**Default value:**|[0] Relay 1|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Relay 1|||
|[1]|Relay 2|||
|[2]|Terminal 27 digital output|||
|[3]|Terminal 29 digital output|||

### 33-86 Terminal at Alarm

### 33-87 Terminal State at Alarm

|**Default value:**|[0] Do nothing|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Do nothing|||
|[1]|High|||
|[2]|Low|||

### 33-88 Status Word at Alarm

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

## 6.32.6 33-9* MCO Port Settings

### 33-90 X62 MCO CAN node ID

|**Default value:**|127|**Parameter type:**|Range, 0 - 127|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

### 33-91 X62 MCO CAN Baud Rate

|**Default value:**|[20] 125 Kbps|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|

![](../_img/p0669-12.png){width=720px}

<span id="page-670"></span>

|**Data type:**|Uint8|**Change during operation:**|True|
|---|---|---|---|
|**Option**|**Name**|**Description**||
|[16]|10 Kbps|||
|[17]|20 Kbps|||
|[18]|50 Kbps|||
|[19]|100 Kbps|||
|[20]*|125 Kbps|||
|[21]|250 Kbps|||
|[22]|500 Kbps|||
|[24]|1000 Kbps|||

### 33-94 X60 MCO RS485 Serial Termination

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Off|||
|[1]|On|||

### 33-95 X60 MCO RS485 Serial Baud Rate

|**Default value:**|[2} 9600 Baud|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|2400 Baud|||
|[1]|4800 Baud|||
|[2]*|9600 Baud|||
|[3]|19200 Baud|||
|[4]|38400 Baud|||
|[5]|57600 Baud|||
|[6]|76800 Baud|||
|[7]|115200 Baud|||

<span id="page-671"></span>
