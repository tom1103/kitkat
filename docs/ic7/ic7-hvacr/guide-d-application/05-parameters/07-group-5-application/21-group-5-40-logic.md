# Group 5.40 Logic

## Group 5.40.1 Logic Status

### P 5.40.1.1 Logic Running Mode

Select the running mode for Logic.

|**Default Value:**|2 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|21091|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Running|Logic is in execution mode.|
|1|Programming|Logic is in programming mode.|
|2|Disabled|Logic is disabled.|

### P 5.40.1.2 Logic State

Shows the current active state in Logic.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|21094|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No State|No state active.|
|1|State 1|State 1 active.|
|2|State 2|State 2 active.|
|3|State 3|State 3 active.|

<span id="page-277"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|4|State 4|State 4 active.|
|5|State 5|State 5 active.|

### P 5.40.1.3 Logic Time In Current State

Shows the time that the current state in Logic has been active.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 36000000)|
|---|---|---|---|
|**Parameter Number:**|21095|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.1.10 Logic Speed Reference

Shows Logic speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|21110|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.1.12 Logic Process Reference

Shows Logic process reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|21112|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.40.2 User Parameters

### P 5.40.2.1 Logic User Parameter 1

User parameter providing user configurability for Logic. The value is retained across power cycles.

|**Default Value:**|0|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|380|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.2 Logic User Parameter 2

User parameter providing user configurability for Logic. The value is retained across power cycles.

|**Default Value:**|0|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|381|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.3 Logic User Parameter 3

User parameter providing user configurability for Logic. The value is retained across power cycles.

|**Default Value:**<br>0|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|
|**Parameter Number:**<br>382|**Unit:**|–|

![](../../_img/p0277-21.png){width=720px}

<span id="page-278"></span>

|**Data Type:**<br>5.40.2.4 Logic User<br>ser parameter provid|REAL<br>**Access Type:**<br>Parameter 4<br>ing user configurability for Logic. The value is retained across power cycles.|Read/Write|
|---|---|---|
|**Default Value:**|0<br>**Parameter Type:**|Range (-30000000 — 30000000)|
|**Parameter Number:**|383<br>**Unit:**|–|
|**Data Type:**|REAL<br>**Access Type:**|Read/Write|

### P 5.40.2.4 Logic User Parameter 4

User parameter providing user configurability for Logic. The value is retained across power cycles.

### P 5.40.2.5 Logic User Parameter 5

User parameter providing user configurability for Logic. The value is retained across power cycles.

|**Default Value:**|0|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|384|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.6 Logic User Parameter 6

User parameter providing user configurability for Logic. The value is retained across power cycles.

|**Default Value:**|0|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|385|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.7 Logic User Parameter 7

User parameter providing user configurability for Logic. The value is retained across power cycles.

|**Default Value:**|0|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|386|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.8 Logic User Parameter 8

User parameter providing user configurability for Logic. The value is retained across power cycles.

|**Default Value:**|0|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|387|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.10 Logic Process Input 1

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

|**Default Value:**|NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|360|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.11 Logic Process Input 2

<span id="page-279"></span>

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

|**Default Value:**|NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|361|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.12 Logic Process Input 3

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

|**Default Value:**|NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|362|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.13 Logic Process Input 4

User parameter providing input to Logic from Fieldbus. The value is not retained across power cycles.

|**Default Value:**|NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|363|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.20 Logic Process Output 1

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

|**Default Value:**|NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|370|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.21 Logic Process Output 2

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

|**Default Value:**|NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|371|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.22 Logic Process Output 3

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

|**Default Value:**|NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|---|
|**Parameter Number:**|372|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.40.2.23 Logic Process Output 4

User parameter providing output from Logic to Fieldbus. The value is not retained across power cycles.

|**Default Value:**<br>NA|**Parameter Type:**|Range (-30000000 — 30000000)|
|---|---|---|
|**Parameter Number:**<br>373|**Unit:**|–|

![](../../_img/p0279-21.png){width=720px}

<span id="page-280"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|
