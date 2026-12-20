# 8.7.11 Group 5.11 Jog

### P 5.11.3 Jog Ramp Time

Set the ramp time for jog.

|**Default Value:**<br>10|**Parameter Type:**|Range (0.01 — 3600)|
|---|---|---|
|**Parameter Number:**<br>1083|**Unit:**|s|
|**Data Type:**<br>REAL<br>5.11.4 Jog Reference 1<br>et speed reference 1 for jog.|**Access Type:**|Read/Write|
|**Default Value:**<br>15|**Parameter Type:**|Range (-1000 — 1000)|

### P 5.11.4 Jog Reference 1

Set speed reference 1 for jog.

![](../../_img/p0263-19.png){width=720px}

<span id="page-264"></span>

|**Parameter Number:**|1082|**Unit:**|Hz|
|---|---|---|---|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.11.5 Jog Activate Input 1

Select the terminal for jog activation with reference 1.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1084|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.11.6 Jog Reference 2

Set speed reference 2 for jog.

|**Default Value:**|-15|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1085|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.11.7 Jog Activate Input 2

Select the terminal for jog activation with reference 2.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1086|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.11.8 Jogging Active Output

Select the output terminal or status bit indicating that jogging is active.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1087|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-265"></span>
