# Group 1 Grid

## Grid Overview

This parameter group contains parameters for configuring and monitoring the energy source of the drive system. Typically, the energy source is the grid. The menu also allows configuring grid protection settings and viewing the condition of the grid.

## Group 1.1 Grid Status

#### P 1.1.1 Grid Frequency

Shows the actual grid frequency.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9041|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.2 Line-To-Line Voltage (RMS)

Shows the average line-to-line voltage (RMS).

|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|
|**Parameter Number:**<br>9040|**Unit:**|V|

![](../_img/p0098-19.png){width=701px}

<span id="page-99"></span>

|**Data Type:**|REAL|**Access Type:**|Read Only|
|---|---|---|---|
|1.1.3 L1-L2 Line Vo<br>hows the L1-L2 line v<br>**Default Value:**|ltage (RMS)<br>oltage (RMS).<br>NA|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**|9048|**Unit:**|V|
|**Data Type:**<br>1.1.4 L2-L3 Line Vo<br>hows the L2-L3 line v|REAL<br>ltage (RMS)<br>oltage (RMS).|**Access Type:**|Read Only|
|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**|9049|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.3 L1-L2 Line Voltage (RMS)

Shows the L1-L2 line voltage (RMS).

#### P 1.1.4 L2-L3 Line Voltage (RMS)

Shows the L2-L3 line voltage (RMS).

#### P 1.1.5 L3-L1 Line Voltage (RMS)

Shows the L3-L1 line voltage (RMS).

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9050|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.6 Grid Voltage Imbalance

Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9047|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.7 Total Harmonic Distortion Voltage (THDv)

Shows the total harmonic distortion of the grid voltage (THDv) in %.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9046|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.8 Grid Current

Shows the current at the point of common coupling.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9060|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-100"></span>

#### P 1.1.9 Grid Current %

Shows the current at the point of common coupling in % of grid nominal current. The grid nominal current is defined in Grid Settings.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|9061|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.10 Grid Active Current %

Shows the active current in % of grid nominal current.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|9062|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.11 Grid Reactive Current %

Shows the reactive current in % of grid nominal current.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|9063|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.12 Grid Active Power

Shows the active power at the point of grid connection.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9064|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.13 Grid Active Power %

Shows the grid active power in % of grid nominal power.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|9065|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.14 Grid Reactive Power

Shows the grid reactive power.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9051|**Unit:**|kVA|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 1.1.15 Grid Reactive Power %

Shows the grid reactive power in % of grid nominal power.

|**Default Value:**<br>NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|

<span id="page-101"></span>

|**Parameter Number:**<br>9052|**Unit:**|%|
|---|---|---|
|**Data Type:**<br>REAL<br>1.1.16 Grid Power Factor<br>hows the grid power factor.|**Access Type:**|Read Only|
|**Default Value:**<br>NA|**Parameter Type:**|Range (-1 — 1)|
|**Parameter Number:**<br>9053|**Unit:**|–|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|

P 1.1.16 Grid Power Factor

Shows the grid power factor.

### P 1.1.25 Phase 1 grid current (RMS)

Shows the grid current (RMS) of phase 1.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|9066|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.26 Phase 2 grid current (RMS)

Shows the grid current (RMS) of phase 2.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|9067|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.27 Phase 3 grid current (RMS)

Shows the grid current (RMS) of phase 3.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|9068|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.28 Total Harmonic Current (THC)

Shows the total harmonic current (THC) of the grid current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9069|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.29 Total Harmonic Distortion Current (THDi)

Shows the total harmonic distortion of the grid currents relative to the fundamental current. At partial load a higher percentage of distortion is expected.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9090|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../_img/p0101-19.png){width=720px}

<span id="page-102"></span>

## Group 1.2 Grid Settings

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

## Group 1.3 Grid Protection

### P 1.3.1 Invalid Frequency Response

Select the response after detecting an invalid grid frequency.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2337|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-103"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Fault|The drive issues a fault and stops.|
|2|Automatically derate|The drive continues operation with derated performance.|

### P 1.3.2 Missing Grid Phase Response

Select the response after detecting a missing grid phase.

|**Default Value:**|2 (Automatically derate)|**Parameter Type:**|Selection|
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

![](../_img/p0103-17.png){width=720px}

<span id="page-104"></span>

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
