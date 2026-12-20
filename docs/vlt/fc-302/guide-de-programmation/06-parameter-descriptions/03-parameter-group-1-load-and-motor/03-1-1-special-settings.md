# 6.3.3 1-1* Special Settings

NOTE:

The following parameter is only available in FC 302:

- Parameter 1-11 Motor Model

NOTE: The parameters within this parameter group cannot be adjusted while the motor is running.

### 1-10 Motor Construction

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../../_img/p0087-20.png){width=720px}

<span id="page-88"></span>

|**Data type:**<br>Uint8|**Change during operation:**|False|
|---|---|---|

Select the motor design type.

NOTE: FC 301 only allows the selection of induction motors.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Asynchron|Use for ASM/IM motors.|
|[1]|PM, non salient SPM|NOTE:This option is only available in FC 302.|
|||Use for SPM motors, surface-mounted magnet. PM motors are<br>divided into 2 groups, with either surface-mounted (SPM)/non-<br>salient magnets or interior-mounted (IPM)/ salient magnets.|
|[2]|PM, salient IPM|NOTE:This option is only available in FC 302.|
|||Use for IPM motors, interior-mounted magnet. PM motors are<br>divided into 2 groups, with either surface-mounted (SPM)/non-<br>salient magnets or interior-mounted (IPM)/ salient magnets.|
|[5]|SynRM|Use for SynRM, synchronous reluctance motors.|
|[6]|PMaSynRM|Use for PMaSynRM, Permanent Magnet assisted synchronous<br>reluctance motors.|
|1-11 Motor Model|||

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Automatically sets the factory values for the selected motor. If the default value [1] Std. Asynchron is used, determine settings manually according to the selection in parameter 1-10 Motor Construction.

NOTE: There are no models available for SynRM motors.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]|Std. asynchron|Default motor model when[0] Asynchronis selected in parameter<br>1-10 Motor Construction.|
|[2]|Std. PM, non salient|Selectable when[1] PM, non-salient SPMis selected in parameter<br>1-10 Motor Construction.|
|[3]|Std. PM salient||
|[10]|Danfoss OGD LA10|Selectable when[1] PM, non-salient SPMis selected in parameter<br>1-10 Motor Construction. Only available for T5 in 1.5–3.0 kW.<br>Settings are loaded automatically for this specific motor.|
|[11]|Danfoss OGD V210|Selectable when[1] PM, non-salient SPMis selected in parameter<br>1-10 Motor Construction. Only available for T5 in 0.75–3.0 kW.<br>Settings are loaded automatically for this specific motor.|

![](../../_img/p0088-09.png){width=701px}

<span id="page-89"></span>

### 1-14 Damping Gain

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 250%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

The damping gain stabilizes the PM machine to run smoothly and with stability. The value of damping gain controls the dynamic performance of the PM machine. High damping gain gives high dynamic performance and low damping gain gives low dynamic performance. The dynamic performance is related to the machine data and load type. If the damping gain is too high or low, the control becomes unstable.

### 1-15 Low Speed Filter Time Const.

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 20 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The time constant is used below 10% rated speed. Obtain quick control through a short dampening time constant. However, if this value is too short, the control becomes unstable.

### 1-16 High Speed Filter Time Const.

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 20 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The time constant is used above 10% rated speed. Obtain quick control through a short dampening time constant. However, if this value is too short, the control becomes unstable.

### 1-17 Voltage Filter Time Const.

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 2 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

Reduces the influence of high frequency ripple and system resonance in the calculation of supply voltage. Without this filter, the ripples in the currents can distort the calculated voltage and affect the stability of the system.

### 1-18 Min. Current at No Load

|**Default value:**|0%|**Parameter type:**|Range, 0 - 50%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Adjust this parameter to achieve a smoother motor operation.
