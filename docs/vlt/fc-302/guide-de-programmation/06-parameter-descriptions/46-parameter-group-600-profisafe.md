# 6.46 Parameter Group 600- PROFIsafe

### 600-00 Velocity Reference Value

|**Default value:**|1500.000 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

The velocity reference sets the speed value for 100% for N2/N4 normalized speed signals.

### 600-22 PROFIdrive/safe Tel. Selected

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

### 600-44 Fault Message Counter

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the number of safety fault buffer changes.

### 600-47 Fault Number

|**Default value:**|0|**Parameter type:**|Array [64]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the internal fault number for a fault in the safety fault buffer.

### 600-52 Fault Situation Counter

|**Default value:**|0|**Parameter type:**|Range, 0 - 1000|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Number of fault situations that have occurred since the last reset in the safety fault buffer.
