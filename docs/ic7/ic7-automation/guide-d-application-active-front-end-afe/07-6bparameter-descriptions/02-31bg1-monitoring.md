# 7.2 31BG1 Monitoring

<span id="page-81"></span>

![](../_img/p0081-02.png){width=92px}

## 7 Parameter Descriptions

## 7.1 How to Read Parameter Descriptions

The following chapters contain descriptions for all the parameters in the Active Front End application software. Each chapter represents a single subgroup within the menu structure.

First the group is described. After that all parameters all listed and description. If applicable, the parameter selections are listed in a table, containing further descriptions for each selection.

The following is an example of a parameter description:

**P1.2.3**<sup>**[1]**</sup> **Parameter Name**<sup>**[2]**</sup> **No. 1234**<sup>**[3]**</sup>

This is a parameter description.<sup>[4]</sup>

|**Number**|**Name**|**Description**|
|---|---|---|
|0<sup>[5}</sup>|Name of selection 1<sup>[6}</sup>|Description of selection 1.<sup>[7}</sup>|
|1|Name of selection 2|Description of selection 2.|

- [1]: The index number of the parameter, that is, the menu location.

- [2]: Name of the parameter.

- [3]: Unique identification number of the parameter.

- [4]: Description of the parameter.

- [5]: Selection number.

- [6]: Selection name.

- [7]: Description of the selection.

## 7.2 G1 Monitoring

This group contains readouts for monitoring the operation of the converter.

## 7.2.1 Basic Monitoring

This group contains readouts for monitoring the basic operation of the converter.

### P1.1.1 Grid Voltage

### No. 9040

Shows grid line-to-line voltage (RMS) at the point of common coupling. If the converter is equipped with a voltage measurement option OC7V0 the voltage is measured via the option board. Otherwise, the voltage is measured from drive output terminals.

### P1.1.2  Grid Frequency No. 9041

Shows the actual grid frequency. If the converter is equipped with a voltage measurement option OC7V0 the frequency is measured via the option board. Otherwise, the frequency is measured from drive output terminals.

### P1.1.3  DC-Link Voltage

### No. 9044

Shows the actual DC-link voltage.

### P1.1.4 Application Status Word 1 No. 6201

Shows the status of the Application Status Word 1. The meaning of the bits is described in the following table.

<span id="page-82"></span>

![](../_img/p0082-02.png){width=92px}

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Ready to Run|0: The unit is not ready to start modulation.<br>1: The unit is readyto start modulation.|
|1|Run|0: The unit is not running (modulating)<br>1: The unit is running (modulating)|
|2|Info|0: No info level event is active.<br>1: One or more info level events are active.|
|3|Warning|0: No warning level events are active.<br>1: One or more warninglevel events are active.|
|4|Fault|0: No fault level events are active.<br>1: One or more fault level events are active.|
|5|PC Control|0: The active control place is not PC.<br>1: The active controlplace is PC.|
|6|CP Control|0: The active control place is not the control panel.<br>1: The active controlplace is the controlpanel.|
|7|IO Control|0: The active control place is not I/O.<br>1: The active controlplace is I/O.|
|8|Fieldbus Control|0: The active control place is not fieldbus.<br>1: The active controlplace is fieldbus.|
|9|Reserved|--|
|10|Reserved|--|
|11|Run Enable|0: Run enable input is false.<br>1: Run enable input is true.|
|12|Start Active|0: Start command is not active.<br>1: Start command is active.|
|13|Quick Stop|0: Quick stop is not active.<br>1:Quick stopis active.|
|14…15|Reserved|--|

### P1.1.5 Application Status Word 2 No. 6202

Shows the status of the Application Status Word 2. The meaning of the bits is described in the following table.

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Toggled Info|0 (steady): No info level event is active.<br>1: One or more info level events are active.<br>If a new info level event becomes active when this bit is high, it is lowered for one<br>second before beingraised again.|
|1|Toggled warning|0 (steady): No warning level event is active.<br>1: One or more warning level events are active.<br>If a new warning level event becomes active when this bit is high, it is lowered for<br>one second before beingraised again.|
|2|Toggled Fault|0 (steady): No fault level event is active.<br>1: One or more fault level events are active.|

<span id="page-83"></span>

![](../_img/p0083-02.png){width=92px}

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|||If a new fault level event becomes active when this bit is high, it is lowered for one<br>second before beingraised again.|
|3|Ready to Start Pre-Charge|0 (steady): Pre-charging is not allowed.<br>1: Pre-chargingis allowed.|
|4|Ready to Close MCB|0 (steady): Closing the main circuit breaker is not allowed when DC Link pre-<br>charging is complete.<br>1: Closing the main circuit breaker is allowed when DC Link pre-charging is<br>complete.|
|5|Pre-Charge Detected|0 (steady): Pre-charging is not detected.<br>1: Pre-chargingis detected.|
|6|Pre-Charge Command|0 (steady): The pre-charging relay output command is not active.<br>1: Thepre-chargingrelayoutput command is active.|
|7|MCB Close Command|0 (steady): The main circuit breaker closing relay output command is not active.<br>1: The main circuit breaker closingrelayoutput command is active.|
|8|MCB Feedback|0 (steady): The main circuit breaker is open.<br>1: The main circuit breaker is closed.|
|9|Switch Off Request|0 (steady): Switch off interlock is not active.<br>1: Switch off interlock is active.|
|10|Pre-Charge Ready|0: The unit is not pre-charged.<br>1: The unit ispre-charged.|
|11…15|Reserved|--|

### P1.1.6 Fault Status Word 1 No. 6203

Shows the fault status word 1. The meaning of the bits is described in the following table.

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Over Current|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 8320.|
|1|DC Link Over Voltage|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 12816.|
|2|DC Link Under Voltage|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 12832.|
|3|Unit over temperature|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 17168.|
|4|Unit Under Temperature|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 17184.|
|5|Control card over temp|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 17406.|

<span id="page-84"></span>

![](../_img/p0084-01.png){width=92px}

#### Application Guide

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|6|Grid Phase|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 12592.|
|7|Reserved|--|
|8|Earth|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 9008.|
|9|Fan failure|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 28927.|
|10|Fieldbus issue|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 33024.|
|11|HMI control lost|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 30080.|
|12|Feedback failure|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 32767.|
|13|Thermistor|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 17025.|
|14|Auxiliary device|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 17151.|
|15|External temp meas|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 17024.|
|16|Overvoltage|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 12560.|
|17|Undervoltage|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: all events ingroupnumber 12576.|

### P1.1.7 Fault Status Word 2 No. 6204

Shows the Fault Status Word 2. The meaning of the bits is described in the following table.

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Reserved|--|
|1|Pre-Charge Failed|0: None of the listed fault level events are active.|
|||1: At least one of the listed fault level events is active.|
|||Event list: event number 5380.|

<span id="page-85"></span>

![](../_img/p0085-01.png){width=92px}

#### Application Guide

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|2|MCB Feedback Error|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5376.|
|3|Quick Stop Active|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5130.|
|4|Thermistor Over<br>Temperature|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: events number 5143,5144,5145.|
|5|MCB Trip|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5378.|
|6|External Event|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: events number 5123,5124.|
|7|Cooling Supervision Fault|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 1061.|
|8|Fieldbus Watchdog|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: event number 5120.|
|9|Line Synchronization Fault|0: None of the listed fault level events are active.<br>1: At least one of the listed fault level events is active.<br>Event list: events number 4160,4161,4166.|
|10|Not Applicable|Not used for AFE.|
|11…15|Reserved|--|

**P1.1.8 Warning Status Word 1 No. 6203** Shows the warning status word 1. The meaning of the bits is described in the following table.

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Over Current|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 8320.|
|1|DC Link Over Voltage|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 12816.|
|2|DC Link Under Voltage|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 12832.|
|3|Unit over temperature|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 17168.|

<span id="page-86"></span>

![](../_img/p0086-01.png){width=92px}

#### Application Guide

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|4|Unit Over Temperature|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 17184.|
|5|Control card over temp|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 17406.|
|6|Grid Phase|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 12592.|
|7|Reserved|--|
|8|Earth|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 9008.|
|9|Fan failure|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 28927.|
|10|Fieldbus issue|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 33024.|
|11|HMI control lost|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 30080.|
|12|Feedback failure|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 32767.|
|13|Thermistor|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 17025.|
|14|Auxiliary device|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 17151.|
|15|External temp meas|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 17024.|
|16|Overvoltage|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 12560.|
|17|Undervoltage|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: all events ingroupnumber 12576.|

**P1.1.9 Warning Status Word 2**

Shows the Warning Status Word 2. The meaning of the bits is described in the following table.

<span id="page-87"></span>

![](../_img/p0087-02.png){width=92px}

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Reserved|--|
|1|Pre-Charge Failed|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5380.|
|2|MCB Feedback Error|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5376.|
|3|Quick Stop Active|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5130.|
|4|Thermistor Over<br>Temperature|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: events number 5143,5144,5145.|
|5|MCB Trip|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5378.|
|6|External Event|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: events number 5123,5124.|
|7|Cooling Supervision Fault|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 1061.|
|8|Fieldbus Watchdog|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: event number 5120.|
|9|Line Synchronization Fault|0: None of the listed warning level events are active.<br>1: At least one of the listed warning level events is active.<br>Event list: events number 4160,4161,4166.|
|10<br>11…15|Not Applicable<br>Reserved|Not used for AFE.<br>--|

### P1.1.10 Last Fault Number No. 1610

Shows the number of the most recent active fault.

### P1.1.11 Last Warning Number No. 1609

Shows the number of the most recent active warning.

### P1.1.12 Grid Ctrl. Status Word

### No. 6540

Shows the current state of Grid Control Status Word. The meaning of the bits is described in the following table.

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Ready|0: Converter is not ready (one of the bits of Grid Ctrl. ReadyStatus word is not true,|

<span id="page-88"></span>

![](../_img/p0088-02.png){width=92px}

|**Bit No.**|**Name**|**Description**<br>or McbClosed is false).<br>1: Converter is ready.|
|---|---|---|
|1|Running|0: Converter is not running.<br>1: Converter is running.|
|2|Reserved|--|
|3|Fault Active|0: No faults are active.<br>1: One or more faults are active.|
|4|Reserved|--|
|5|Reserved|--|
|6|DC-Link Pre-Charge Ready|0: DC-link pre-charge is not ready.<br>1: DC-linkpre-charge is ready.|
|7|LCL-Filter Pre-Charge Ready|0: LCL-filter pre-charge is not ready.<br>1: LCL-filterpre-charge is ready.|
|8…15|Reserved|--|

### P1.1.13 Grid Ctrl. Ready Status Word No. 5096

Shows the current state of Grid Control Ready Status Word. The meaning of the bits is described in the following table.

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Run Enabled|0: Run Enable is missing.<br>1: Run Enable is active.|
|1|Fault Active Inverse|0: One or more faults are active.<br>1: No active faults.|
|2|Pre-Charged|0: Pre-charge is not completed.<br>1: Pre-charge is completed.|
|3|DC-Link Voltage Supervision|0: DC-link voltage is not within the undervoltage and overvoltage fault limits.<br>1: DC-link voltage is within the undervoltage and overvoltage fault limits.|
|4|Power Unit Ready|0: Power unit is not ready.<br>1: Power unit is ready.|
|5|Successful Phase Sync.|0: Error in grid voltage phase-locked loop.<br>1: No error ingrid voltagephase-locked loop.|
|6|Frequency Supervision|0: Grid frequency is not within the instantaneous trip limits.<br>1: Grid frequencyis within the instantaneous triplimits.|
|7|Grid Voltage Supervision|0: Grid voltage is not within the instantaneous stop limits.<br>1: Grid voltage is within the instantaneous stoplimits.|
|8|Correct Voltage<br>Measurement<br>Option Wiring|0: The phase orders of the converter terminal voltage and the voltage measurement<br>option are different.<br>1: The phase orders of the converter terminal voltage and the voltage measurement<br>option are the same.|
|9|Valid LCL Filter Values|0: LCL-filter data is not correct.<br>1: LCL-filter data is correct.|
|10|Valid Control Configuration|0: DC-link under & over-voltage limits are very close to each other.<br>1: DC-link under & over-voltage limits are wide enough for operation.|

<span id="page-89"></span>

![](../_img/p0089-01.png){width=92px}

#### Application Guide

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|11|Reserved|--|
|12|Reserved|--|
|13|EV Measurement Ready|0: External voltage measurement is not ready for closed-loop control|
|||1: External voltage measurement is readyfor closed-loopcontrol|
|14–15|Reserved|--|

### P1.1.14 Application Ready Status Word No. 6525 Shows the status of the application regarding the ability to start modulating.

|**Bit No.**|**Name**|**Description**|
|---|---|---|
|0|Switch On Enabled|0: The “Switch On Enabled” signal (parameter**No. 4728**) is inactive.<br>1: The “Switch On Enabled” signal(parameter**No. 4728**)is active.|
|1|Main Circuit Breaker Close<br>Enabled|0: The “Main Circuit Breaker Close Enable” (parameter**No. 6557**) signal is inactive.<br>1: The “Main Circuit Breaker Close Enable”(parameter**No. 6557**)signal is active.|
|2|Main Circuit Breaker Ready|0: Main Circuit Breaker is either open, or the LCL Filter is not energized if the MCB<br>Closing Mode (parameter**No. 6559**) is set to be based on it<br>1: Main Circuit Breaker is closed, or the LCL Filter is energized if the MCB Closing<br>Mode(parameter**No. 6559**)is set to be based on it.|
|3|Quick Stop|0: The “Quick Stop” signal (parameter**No. 212**) is active.<br>1: The “Quick Stop” signal(parameter**No. 212**)is inactive.|
|4–15|Reserved|--|

## 7.2.2 Control Mode and Reference Monitoring

### P1.2.1 Reactive Current Ref. No. 2875

Reactive current reference in % of grid nominal current.

### P1.2.2 DC-link Voltage Ref. % Actual No. 6543

Shows the actual DC-link voltage reference in % of the grid nominal voltage (peak amplitude).

## 7.2.3 Limit Monitoring

### P1.3.1 Current Limit (Actl.) No. 2882

Grid total output current limit in % of the grid nominal current.

### P1.3.2 Neg. Active Current Limit (Actl.) No. 2878

Shows the active current limit in negative direction in % of the grid nominal current. See parameter **No. 2947** for sign convention to be used for positive current direction.

### P1.3.3 Pos. Active Current Limit (Actl.) No. 2880

Shows the active current limit in positive direction in % of the grid nominal current. See parameter **No. 2947** for sign convention to be used for positive current direction.

### P1.3.4 Neg. Active Power Limit (Actl.) No. 2879

Shows the active power limit in negative direction in % of the grid nominal power. See parameter **No. 2947** for sign convention to be used for positive power direction.

<span id="page-90"></span>

![](../_img/p0090-02.png){width=92px}

### P1.3.5 Pos. Active Power Limit (Actl.) No. 2881

Shows the active power limit in positive direction in % of the grid nominal power. See parameter **No. 2947** for sign convention to be used for positive power direction.

## 7.2.4 Start and Stop Monitoring

### P1.4.1 Pre-Charge Active

### No. 6561

Shows when pre-charge is active.

**P1.4.2 Pre-Charge Ready** Shows when the pre-charge is ready.

**No. 6562**

**P1.4.3 MCB Close Active** Shows main circuit breaker close request.

### No. 171

**P1.4.4 MCB Feedback No. 172**

Show Main circuit breaker close feedback.

## 7.2.5 Control Place Monitoring

### P1.5.1 Active Control Place No. 113

Shows the control place that controls the converter. The indication numbers are presented in the following table.

|**Number**|**Name**|**Description**|
|---|---|---|
|0|PC control|PC(MyDrive® Insight)is the active controlplace commandingthe converter.|
|1|Local control|Local(controlpanel)is the active controlplace commandingthe converter.|
|2|Fieldbus control|Fieldbus is the active controlplace commandingthe converter.|
|3|I/O control|I/O is the active controlplace commandingthe converter.|

### P1.5.2 FB Forcing Requested No. 116

Shows the status of the fieldbus control place forcing request.

|**Number**|**Name**|**Description**|
|---|---|---|
|0|Inactive|FB forcingis not requested.|
|1|Active|FB forcingis requested.|

**P1.5.3 I/O Forcing Requested No. 117** Shows the status of the I/O-control place forcing request.

|**Number**|**Name**|**Description**|
|---|---|---|
|0|Inactive|I/O forcingis not requested.|
|1|Active|I/O forcingis requested.|

### P1.5.4 Local Control Forcing Requested No. 124

Shows the status of the local control place forcing request (made from control panel REM/LOC button).

<span id="page-91"></span>

![](../_img/p0091-02.png){width=92px}

|**Number**|**Name**|**Description**|
|---|---|---|
|0|Inactive|Local(panel)control forcingis not requested.|
|1|Active|Local(panel)control forcingis requested.|

## 7.2.6 Converter Output Monitoring

### P1.6.1 Converter Output Current

### No. 9000

Shows the converter output current.

### P1.6.2 Converter Output Current % No. 9001

Shows the converter output current in % of grid nominal current.

**P1.6.3 Converter Output Voltage** Shows the converter output voltage.

### No. 9005

## 7.2.7 Grid Monitoring

### P1.7.1 Grid Frequency

### No. 9041

Shows the actual grid frequency. If the converter is equipped with a voltage measurement option OC7V0, the frequency is measured via the option board. Otherwise, the frequency is measured from drive output terminals.

### P1.7.2 Grid Voltage No. 9040

Shows grid line-to-line voltage (RMS) at the point of common coupling. If the converter is equipped with a voltage measurement option OC7V0, the voltage is measured via the option board. Otherwise, the voltage is measured from drive output terminals.

### P1.7.3 Grid Voltage Imbalance No. 9047

Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.

### P1.7.4 Grid Current No. 9060

Shows the current at the point of common coupling.

### P1.7.5 Grid Current % No. 9061

Shows the current at the point of common coupling in % of grid nominal current. The grid nominal current is defined in Grid Settings.

### P1.7.6 Grid Active Current % No. 9062

Shows the active current in % of grid nominal current.

**P1.7.7 Grid Reactive Current % No. 9063** Shows the reactive current in % of grid nominal current.

**P1.7.8 Grid Active Power No. 9064**

Shows grid active power.

### P1.7.9 Grid Active Power % No. 9065 Shows grid active power in % of grid nominal power.

<span id="page-92"></span>

![](../_img/p0092-01.png){width=92px}

#### Application Guide

**P1.7.10 Grid Reactive Power % No. 9052** Shows grid reactive power in % of grid nominal power.

**P1.7.11 L1-L2 Line Voltage (RMS) No. 9048** Shows the L3-L1 line voltage (RMS). **P1.7.12 L2-L3 Line Voltage (RMS) No. 9049** Shows the L3-L1 line voltage (RMS).

**P1.7.13 L3-L1 Line Voltage (RMS) No. 9050** Shows the L3-L1 line voltage (RMS).

**7.2.8 DC-Link Monitoring P1.8.1 DC-link Voltage No. 9044**

Shows the actual DC-link voltage.

**P1.8.2 DC-link Voltage % No. 6542**

Shows the actual DC-link voltage in % of the grid nominal voltage rectified value.

## 7.2.9 Converter Control Monitoring

### P1.9.1 Actual Switching Frequency No. 2923

Shows the actual switching frequency. The actual switching frequency of the converter can be varied by some of the internal overriding functions (for example derating). This value shows the actual switching frequency after the override functions.

### P1.9.2 Modulation Index No. 5101

Shows the modulation index, which is the ratio between the peak value of the phase-to-phase voltage fundamental wave and the DC-link voltage.

### P1.9.3 Control Unit Temperature No. 2952

Shows the temperature of the control unit.

## 7.2.10 Protection Monitoring

### 7.2.10.1 Measured Temp. Protection Status

This group contains the readout values for the temperature values measured by the temperature sensors, which are connected to the Temperature Measurement option board OC7T0.

**P1.10.1.1 Protection 1 Temp. No. 5200**

Shows the temperature measured for the temperature protection.

**P1.10.1.2 Protection 2 Temp. No. 5201** Shows the temperature measured for the temperature protection. **P1.10.1.3 Protection 3 Temp. No. 5202** Shows the temperature measured for the temperature protection.

### P1.10.1.4 Protection 4 Temp. No. 5203

<span id="page-93"></span>

![](../_img/p0093-02.png){width=92px}

Shows the temperature measured for the temperature protection.

**P1.10.1.5 Protection 5 Temp. No. 5204** Shows the temperature measured for the temperature protection.

### P1.10.1.6 Protection 6 Temp. No. 5205

Shows the temperature measured for the temperature protection.

**P1.10.1.7 Protection 7 Temp. No. 5273** Shows the temperature measured for the temperature protection.

**P1.10.1.8 Protection 8 Temp. No. 5274** Shows the temperature measured for the temperature protection.

**P1.10.1.9 Protection 9 Temp. No. 5275** Shows the temperature measured for the temperature protection.

### P1.10.1.10 Protection 10 Temp. No. 5276

Shows the temperature measured for the temperature protection.

## 7.2.11 Power Unit Monitoring

**P1.11.1 Power Capacity**

### No. 2836

Shows the power capacity of the converter as a percentage. The value is derived from the number of active power units compared to the nominal power unit count of the converter.

**P1.11.2 Unit Nominal Voltage No. 2830**

Shows the nominal voltage setting as a result of the setting of parameter **Unit Voltage Class (No. 2832)** .

**P1.11.3 Unit Nominal Current**

**No. 2831**

Shows the nominal current of the unit.

**P1.11.4 Heat Sink Temperature**

### No. 2950

Shows the temperature of the power unit heat sink.

### P1.11.5 Active Power Unit Mask No. 249

Bit mask that represents which of the power units are active.

|**NOTICE**|
|---|

|This parameter is only visible in drives with star coupler board units.|
|---|

**7.2.12 Cooling Fan Monitoring P1.12.1 Main Fan Speed No. 2931** Shows the speed of the main cooling fan.

**P1.12.2 Internal Fan Speed No. 2926**
