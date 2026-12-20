# 8.7.18 Group 5.18 Touch Probe

## 8.7.18.1 Group 5.18.1 Touch Probe 1

### 8.7.18.1.1 Group 5.18.1.1 Touch Probe 1 Status

### P 5.18.1.1.1 Touch Probe 1 Event Detected

Shows that an event is detected for touch probe 1.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|879|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

### P 5.18.1.1.2 Touch Probe 1 Event Detected Output

Select a digital output to signal that an event is detected for touch probe 1.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>800|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

<span id="page-301"></span>

### P 5.18.1.1.3 Touch Probe 1 Active

Shows that monitoring of touch probe 1 is active.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|880|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

### P 5.18.1.1.4 Touch Probe 1 Active Output

Select a digital output to signal that monitoring of touch probe 1 is active.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|801|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.1.1.5 Touch Probe 1 Recorded Position

Shows the recorded actual position at the latest touch probe 1 event.

|**Default Value:**|NA|**Parameter Type:**|Range (-16777216 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|881|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.18.1.1.6 Touch Probe 1 Recorded Position Output

Select an analog output to represent the recorded actual position of the latest touch probe 1 event. The signal is scaled between Min. Position Limit and Max. Position Limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>802|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.1.1.7 Touch Probe 1 Counter

Shows the number of detected touch probe 1 events since the counter was reset.

|**Default Value:**<br>NA|**Parameter Type:**|Range (|0 — 65535)|
|---|---|---|---|
|**Parameter Number:**<br>882|**Unit:**|–||

![](../../_img/p0301-20.png){width=720px}

<span id="page-302"></span>

|**Data Type:**<br>UINT|**Access Type:**|Read Only|
|---|---|---|

### P 5.18.1.1.8 Touch Probe 1 Counter Output

Select an analog output to represent the number of detected touch probe 1 events. The signal is scaled between 0 and 65535.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>803|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### 8.7.18.1.2 Group 5.18.1.2 Configuration

### P 5.18.1.2.1 Touch Probe 1 Input

Select a digital input for connection of the touch probe 1 sensor.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>870|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.1.2.2 Touch Probe 1 Enable Input

Select a digital input for activating touch probe 1 monitoring.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|871|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.1.2.3 Touch Probe 1 Edge

Select the signal edge to trigger touch probe 1.

|**Default Value:**|0 (Rising)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|876|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-303"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Rising|Event is triggered at the rising edge of the signal.|
|1|Falling|Event is triggered at the falling edge of the signal.|
|2|Both|Event is triggered at the rising and falling edge of the signal.|

### P 5.18.1.2.4 Touch Probe 1 Reset Counter

Enable reset of touch probe 1 counter. Reset of the counter is also possible while the touch probe is active.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|877|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.18.1.2.5 Touch Probe 1 Mode

Select if touch probe 1 monitoring automatically ends after a single event was detected or if monitoring is continuous.

|**Default Value:**|1 (Continuous)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|878|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Single Shot|After the touch probe is enabled, only the first event of the touch<br>probe is captured.|
|1|Continuous|All events of the touch probe are captured while the touch probe<br>is enabled.|

### P 5.18.1.2.6 Touch Probe 1 Enable Position Window

Enable a position window defined by touch probe 1 first and last position for acceptance of events.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|872|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

<span id="page-304"></span>

### P 5.18.1.2.7 Touch Probe 1 First Position

Set the absolute start position of the window for touch probe 1 monitoring.

|**Default Value:**|0|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|873|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.18.1.2.8 Touch Probe 1 Last Position

Set the absolute end position of the window for touch probe 1 monitoring.

|**Default Value:**|0|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|874|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.18.1.2.9 Touch Probe 1 Time Limit

Set a timeout for detecting a touch probe 1 event. A fault is raised if time runs out before a touch probe 1 event is detected. 0 disables the time limit monitoring.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|875|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.18.2 Group 5.18.2 Touch Probe 2

### 8.7.18.2.1 Group 5.18.2.1 Touch Probe 2 Status

### P 5.18.2.1.1 Touch Probe 2 Event Detected

Shows that an event is detected for touch probe 2.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|892|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

### P 5.18.2.1.2 Touch Probe 2 Event Detected Output

Select a digital output to signal that an event is detected for touch probe 2.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>804|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

![](../../_img/p0304-20.png){width=701px}

<span id="page-305"></span>

### P 5.18.2.1.3 Touch Probe 2 Active

Shows that monitoring of touch probe 2 is active.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|893|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

### P 5.18.2.1.4 Touch Probe 2 Active Output

Select a digital output to signal that monitoring of touch probe 2 is active.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>805|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.2.1.5 Touch Probe 2 Recorded Position

Shows the recorded actual position at the latest touch probe 2 event.

|**Default Value:**|NA|**Parameter Type:**|Range (-16777216 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|894|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.18.2.1.6 Touch Probe 2 Recorded Position Output

Select an analog output to represent the recorded actual position of the latest touch probe 2 event. The signal is scaled between Min. Position Limit and Max. Position Limit.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|806|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.2.1.7 Touch Probe 2 Counter

Shows the number of detected touch probe 2 events since the counter was reset.

<span id="page-306"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|895|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 5.18.2.1.8 Touch Probe 2 Counter Output

Select an analog output to represent the number of detected touch probe 2 events. The signal is scaled between 0 and 65535.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|807|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### 8.7.18.2.2 Group 5.18.2.2 Configuration

### P 5.18.2.2.1 Touch Probe 2 Input

Select a digital input for connection of the touch probe 2 sensor.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>883|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.2.2.2 Touch Probe 2 Enable Input

Select a digital input for activating touch probe 2 monitoring.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>884|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.18.2.2.3 Touch Probe 2 Edge

Select the signal edge to trigger touch probe 2.

|**Default Value:**|0 (Rising)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|889|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-307"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Rising|Event is triggered at the rising edge of the signal.|
|1|Falling|Event is triggered at the falling edge of the signal.|
|2|Both|Event is triggered at the rising and falling edge of the signal.|

### P 5.18.2.2.4 Touch Probe 2 Reset Counter

Enable reset of touch probe 2 counter. Reset of the counter is also possible while the touch probe is active.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|890|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.18.2.2.5 Touch Probe 2 Mode

Select if touch probe 2 monitoring automatically ends after a single event was detected or if monitoring is continuous.

|**Default Value:**|1 (Continuous)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|891|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Single Shot|After the touch probe is enabled, only the first event of the touch<br>probe is captured.|
|1|Continuous|All events of the touch probe are captured while the touch probe<br>is enabled.|

### P 5.18.2.2.6 Touch Probe 2 Enable Position Window

Enable a position window defined by touch probe 2 first and last position for acceptance of events.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|885|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

<span id="page-308"></span>

### P 5.18.2.2.7 Touch Probe 2 First Position

Set the absolute start position of the window for touch probe 2 monitoring.

|**Default Value:**|0|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|886|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.18.2.2.8 Touch Probe 2 Last Position

Set the absolute end position of the window for touch probe 2 monitoring.

|**Default Value:**|0|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|887|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.18.2.2.9 Touch Probe 2 Time Limit

Set a timeout for detecting a touch probe 2 event. A fault is raised if time runs out before a touch probe 2 event is detected. 0 disables the time limit monitoring.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|888|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.18.3 Group 5.18.3 Distance Measurement

### 8.7.18.3.1 Group 5.18.3.1 Distance Measurement Status

### P 5.18.3.1.1 Touch Probe Distance

Shows the distance between the events at source B and source A. The value is updated at the event of source B.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|896|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.18.3.1.2 Touch Probe Distance Output

Select an analog output to represent the distance between the events at source B and source A. The signal is scaled between Min. Position Limit and Max. Position Limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>808|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see

#### <u>8.2.5 I/O Addressing.</u>

### P 5.18.3.1.3 Distance Measurement Counter

<span id="page-309"></span>

Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|897|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 5.18.3.1.4 Distance Measurement Counter Output

Select an analog output to represent the value of the result counter. The signal is scaled between 0 and 65535.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>809|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### 8.7.18.3.2 Group 5.18.3.2 Configuration

### P 5.18.3.2.1 Selection Source A

Select a digital input for source A for distance measurement.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|898|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|The feature is disabled.|
|1|Touch Probe 1|Use Touch Probe 1 as the source.|
|2|Touch Probe 2|Use Touch Probe 2 as the source.|

### P 5.18.3.2.2 Selection Source B

Select a digital input for source B for distance measurement.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|899|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|The feature is disabled.|
|1|Touch Probe 1|Use Touch Probe 1 as the source.|
|2|Touch Probe 2|Use Touch Probe 2 as the source.|

![](../../_img/p0309-18.png){width=720px}

<span id="page-310"></span>
