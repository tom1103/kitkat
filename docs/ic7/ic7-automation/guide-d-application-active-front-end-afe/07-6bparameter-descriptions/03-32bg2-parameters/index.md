# 7.3 32BG2 Parameters

<span id="page-94"></span>

![](../../_img/p0094-02.png){width=92px}

Shows the speed of the internal cooling fan.

## 7.2.13 Fieldbus Process Data Monitoring

### P1.13.1 Fieldbus Control Word No. 1335

Shows the fieldbus control word process data signal value. See 2.3.1 Fieldbus Control Word and Bit Description for further information.

### P1.13.2 FB Status Word No. 1307

Shows the fieldbus status word process data signal value. See 2.3.2 Fieldbus Status Word and Bit Description for further information.

### P1.13.3 FB DC-link Voltage Ref. No. 6533

Shows the incoming fieldbus process data DC-link voltage reference in % of the grid nominal voltage (peak amplitude).

## 7.2.14 Logic Monitoring

### P1.14.1 Logic Speed Reference

### No. 21110

Shows Logic dc-link voltage reference.

### P1.14.2 Logic State No. 21094 Shows the current active state in Logic.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No State|No state active.|
|1|State 1|State 1 active.|
|2|State 2|State 2 active.|
|3|State 3|State 3 active.|
|4|State 4|State 4 active.|
|5|State 5|State 5 active.|

### P1.14.3 Time in current state No. 21095

Shows the time that the current state in Logic has been active.

### P1.14.4 Logic Running Mode No. 21091

Shows the current running mode for Logic.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Running|Logic is in execution mode|
|1|Programming|Logic is inprogrammingmode.|
|2|Disabled|Logic is disabled. Change to Programming mode to edit the<br>configuration.|

## 7.3 G2 Parameters

This group houses most of the converter settings.

```{toctree}
:maxdepth: 1

01-110bbasic-parameters
02-111bcontrol-mode-and-references
03-112blimits
04-113bdigital-and-analog-inputs
05-114bdigital-and-analog-outputs
06-115bstart-and-stop-settings
07-116bcontrol-places
08-117bconverter-control
09-118bprotections-and-responses
10-119blogic-settings
```
