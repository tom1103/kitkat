# Group 5.11 Jog

The jogging feature can temporarily override the reference settings of the drive and run it in speed control at a fixed speed. This way the drive can be made to respond to special situations, such as slow down when the service door is opened or run at maximum speed for cleaning purposes, for example.

<span id="page-207"></span>

Jogging has 2 channels. The channels can be used separately or simultaneously. When both channels are used, channel 2 has priority.

When the jogging feature is activated, the drive is automatically given a start command.

NOTE: Jogging has its own ramping time, which overrides the set speed ramp times.

### P 5.11.3 Jog Ramp Time

Set the ramp time for jog.

|**Default Value:**|\*|**Parameter Type:**|Range (0.01 — 3600)|
|---|---|---|---|
|**Parameter Number:**|1083|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.11.4 Jog Reference 1

Set speed reference 1 for jog.

|**Default Value:**|15|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1082|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.11.5 Jog Activate Input 1

Select the terminal for jog activation with reference 1.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1084|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.11.6 Jog Reference 2

Set speed reference 2 for jog.

|**Default Value:**|30|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1085|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.11.7 Jog Activate Input 2

Select the terminal for jog activation with reference 2.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1086|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.11.8 Jogging Active Output

Select the output terminal or status bit indicating that jogging is active.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1087|**Unit:**|–|

![](../../_img/p0207-22.png){width=720px}

<span id="page-208"></span>

|**Data Type:**<br>UINT|**Access Type:**|Read/Write|
|---|---|---|
