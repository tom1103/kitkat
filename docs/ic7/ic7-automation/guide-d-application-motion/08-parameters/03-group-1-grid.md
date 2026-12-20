# 8.3 Group 1 Grid

## 8.3.1 Grid Overview

This parameter group contains parameters for configuring and monitoring the energy source of the drive system. Typically, the energy source is the grid. The menu also lets the user configure grid protection settings and view the condition of the grid.

## 8.3.2 Group 1.1 Grid Status

### P 1.1.1 Grid Frequency

Shows the actual grid frequency.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9041|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.2 Line-To-Line Voltage (RMS)

Shows the average line-to-line voltage (RMS).

|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|
|**Parameter Number:**<br>9040|**Unit:**|V|

<span id="page-125"></span>

|**Data Type:**<br>REAL<br>1.1.3 L1-L2 Line Voltage (RMS)<br>hows the L1-L2 line voltage (RMS).|**Access Type:**|Read Only|
|---|---|---|
|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**<br>9048|**Unit:**|V|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|

### P 1.1.3 L1-L2 Line Voltage (RMS)

Shows the L1-L2 line voltage (RMS).

### P 1.1.4 L2-L3 Line Voltage (RMS)

Shows the L2-L3 line voltage (RMS).

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9049|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.5 L3-L1 Line Voltage (RMS)

Shows the L3-L1 line voltage (RMS).

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9050|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.6 Grid Voltage Imbalance

Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9047|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.7 Total Harmonic Distortion Voltage (THDv)

Shows the total harmonic distortion of the grid voltage (THDv) in %.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9046|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.12 Grid Active Power

Shows the active power at the point of grid connection.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9064|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-126"></span>

## 8.3.3 Group 1.2 Grid Settings

### P 1.2.1 Grid Type

Select the grid type of the supply system. If set to "As grid type", the selection affects the setting of "1.2.2 RFI filter" and "2.2.1.7 HF DC-link Filter Mode".

|**Default Value:**|0 (TN)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2942|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|TN|Drive connected to a TN grid.|
|1|TT|Drive connected to a TT grid.|
|2|IT|Drive connected to a IT grid.|
|3|HRG|Drive connected to a High Resistance Grid (HRG).|
|4|Grounded Delta|Drive is connected to a grounded delta grid.|

### P 1.2.2 RFI Filter Mode

Select the Radio Frequency Interference (RFI) filter mode.

|**Default Value:**|\*|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2943|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Filter inactive|The filter is inactive.|
|1|Filter active|The filter is active.|
|2|Filter matches grid type selection|The filter is set according to the selected grid type.|

## 8.3.4 Group 1.3 Grid Protection

### P 1.3.1 Invalid Frequency Response

Select the response after detecting an invalid grid frequency.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2337|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-127"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Fault|The drive issues a fault and stops.|
|2|Automatically derate|The drive continues operation with derated performance.|

### P 1.3.2 Missing Grid Phase Response

Select the response after detecting a missing grid phase.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2338|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Fault|The drive issues a fault and stops.|
|2|Automatically derate|The drive continues operation with derated performance.|
|3|Warning|The drive issues a warning.|

### P 1.3.3 Undervoltage Protection

Enables the undervoltage protection. The drive trips when the grid voltage is 20% below the selected voltage class level. The voltage class is defined with parameter "2.2.1.1 Unit Voltage Class".

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2344|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 1.3.9 Grid Voltage Imbalance Response

Select the mode of grid imbalance protection.

|**Default Value:**|1 (Fault or Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9056|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|Disables the protection.|
|1|Fault or Warning|Issues a warning or fault if a grid voltage imbalance is detected.|
|2|Automatically derate|The drive continues operation with derated performance.|

![](../_img/p0127-17.png){width=720px}

<span id="page-128"></span>

### P 1.3.10 Grid Spike Response

Select the response to grid voltage spike monitoring. If large spikes occur, the response protects the drive.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2342|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
