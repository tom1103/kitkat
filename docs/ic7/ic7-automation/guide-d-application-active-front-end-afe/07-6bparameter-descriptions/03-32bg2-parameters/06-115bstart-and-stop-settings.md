# 7.3.6 115BStart and Stop Settings

<span id="page-103"></span>

![](../../_img/p0103-02.png){width=92px}

## P2.5.2.1 Output Current Output No. 2453

Select an analog output for the output current %. Scaling:

- -200% = Terminal Minimum Value

- 200% = Terminal Maximum Value

## P2.5.2.2 Absolute Active Power Output No. 2456

Select an analog output for the grid active power %. Scaling:

- 0% = Terminal Minimum Value

- 100% = Terminal Maximum Value

**P2.5.2.3 Active Power Output No. 2455**

Select an analog output for the grid active power (kW). Define the scaling with parameters **No. 2458** and **No. 2459** .

**P2.5.2.4 Active Power Output Max. No. 2458**

Set the maximum active power value for analog output scaling maximum.

**P2.5.2.5 Active Power Output Min. No. 2459**

Set the minimum active power value for analog output scaling minimum.

## P2.5.2.6 DC-link Voltage Output No. 2454

Select an analog output for the DC-link voltage %. Define the scaling with parameters **No. 2460** and **No. 2461** .

**P2.5.2.7 DC-link Voltage Output Max. No. 2460**

Set the maximum DC-link voltage value for analog output scaling maximum.

**P2.5.2.8 DC-link Voltage Output Min. No. 2461**

Set the minimum DC-link voltage value for analog output scaling minimum.

**P2.5.2.9 Main Fan Speed Output No. 2462**

Select an analog output for the main fan speed signal. Define the scaling with parameters **No. 2463** and **No. 2464** .

**P2.5.2.10 Main Fan Speed Output Max. No. 2463**

Set the maximum main fan speed value for analog output scaling maximum.

**P2.5.2.11 Main Fan Speed Output Min. No. 2464**

Set the minimum main fan speed value for analog output scaling minimum.

## 7.3.6 Start and Stop Settings

## 7.3.6.1 Start Settings

This group contains parameters for start related settings. For general information about starting the unit, refer to section 2.2 Start and Stop Sequence.

## P2.6.1.1 Start Delay No. 4718

<span id="page-104"></span>

![](../../_img/p0104-02.png){width=92px}

Set a delay to start the converter. This delay is applied after all “Ready to Run” conditions have been met (check parameter **No. 6525** ).

## P2.6.1.2 Run Enable Input No. 103

Select a digital input for enabling the converter to run. This signal must be active for the converter to be in the ready state. If the signal is deactivated while the converter is running, the converter stops modulating immediately.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

**P2.6.1.3 Switch On Enable Input No. 4728** Select a digital input to allow the converter to perform DC-link pre-charging, close the main circuit breaker and to enter running state. All previously mentioned actions are prevented or interrupted if this signal becomes low.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

## 7.3.6.2 Quick Stop

The quick stop function can be used as a special stop method in exceptional situations, for instance in emergencies. With parameters **No. 212** and **No. 5104** , two inverted inputs can be selected for activating this function. Besides these inputs, a quick stop command can be given via fieldbus control word bit 2.

Quick stop can also be configured to trigger an event, the type of which can be configured with parameter **No. 4587** . The quick stop command is a separate function from the quick stop event.

**NOTICE**

Once activated, quick stop blocks starting until all active start commands are removed. In other words, a new start command is always required after a quick stop.

<u>Quick stop is not a Functional Safety feature.</u>

<span id="page-105"></span>

![](../../_img/p0105-02.png){width=92px}

## P2.6.2.1 Quick Stop Input No. 212

Select an input terminal for quick stop. The functionality is inverted so quick stop is activated when the input becomes low.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

**P2.6.2.2 Quick Stop Input 2 No. 5104** Select a second input terminal for quick stop. The functionality is inverted so quick stop is activated when the input becomes low.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

**P2.6.2.3 Quick Stop Response No. 4587** Select the response to a quick stop event. The converter stops regardless of the event setting.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|No response|Quick stop does not trigger an event.|
|||Aquick stopcommand can still begiven to stopthe converter.|
|1|Info|The converter issues an info event and stops modulation.|
|3|Warning|The converter issues a warningevent and stops modulation.|
|10|Fault|The converter issues a fault event and stops modulation.|
|11|Fault, Open MCB|The converter issues a fault event, stops modulation, and<br>opens the main circuit breaker.|

## 7.3.6.3 Pre Charge

This group contains parameters for pre-charge related settings. For general information about precharging the unit, refer to section 2.2 Start and Stop Sequence.

|**P2.6.3.1**<br>**Pre-Charge Request Output**|**No. 6563**|
|---|---|
|Set pre-charge command digital output.||

<span id="page-106"></span>

![](../../_img/p0106-01.png){width=92px}

## Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None|No output is selected.|
|*|Logic Digital I/O virtual terminals|Virtual digital inputs to the Logic Feature function blocks are<br>presented as output options.|
|*|Available digital output and relay terminals|A dynamically generated selection of available digital output<br>and relay terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

**P2.6.3.2 Pre-Charge Ready Level**

## No. 6566

Set the DC-link voltage level in % of nominal voltage above which the pre-charge becomes ready.

## P2.6.3.3 Pre Charge Request Inp. Set the digital input for the pre charge request.

## No. 6567

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

## P2.6.3.4 Pre-charge Allowed Output Set the digital output terminal for pre-charge allowed.

## No. 6569

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None|No output is selected.|
|*|Logic Digital I/O virtual terminals|Virtual digital inputs to the Logic Feature function blocks are<br>presented as output options.|
|*|Available digital output and relay terminals|A dynamically generated selection of available digital output<br>and relay terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

**P2.6.3.5 Pre-Charge Allowed Level**

## No. 5510

Set the level (DC Voltage in % of the nominal dc voltage) below which pre-charge is allowed.

## 7.3.6.4 Main Circuit Breaker

The main circuit breaker control makes it possible to open, close, and monitor the main circuit breaker installed between the converter and the grid.

**P2.6.4.1 MCB Close Output**

## No. 6551

Set the digital output for main circuit breaker closing command.

<span id="page-107"></span>

![](../../_img/p0107-01.png){width=92px}

## Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None|No output is selected.|
|*|Logic Digital I/O virtual terminals|Virtual digital inputs to the Logic Feature function blocks are<br>presented as output options.|
|*|Available digital output and relay terminals|A dynamically generated selection of available digital output<br>and relay terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

## P2.6.4.2 MCB Feedback Close Input No. 6552 Set the digital input for main circuit breaker closed-status feedback.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

## P2.6.4.3 MCB Feedback Open Input No. 6553 Set the digital input for main circuit breaker open-status feedback.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

## P2.6.4.4 MCB Tripped Input No. 6554 Set the digital input for main circuit breaker tripped feedback.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

<span id="page-108"></span>

![](../../_img/p0108-02.png){width=92px}

## P2.6.4.5 MCB Close Pulse Output No. 6555

Set the digital output for main circuit breaker closing pulse command.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None|No output is selected.|
|*|Logic Digital I/O virtual terminals|Virtual digital inputs to the Logic Feature function blocks are<br>presented as output options.|
|*|Available digital output and relay terminals|A dynamically generated selection of available digital output<br>and relay terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

## P2.6.4.6 MCB Open Pulse Output No. 6556

Set the digital output for main circuit breaker opening pulse command.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|None|No output is selected.|
|*|Logic Digital I/O virtual terminals|Virtual digital inputs to the Logic Feature function blocks are<br>presented as output options.|
|*|Available digital output and relay terminals|A dynamically generated selection of available digital output<br>and relay terminals is presented as an option. The specific set<br>depends on the type and number of I/O options installed in<br>the system.|

## P2.6.4.7 MCB Close Enable Input

## No. 6557

Set the digital input for main circuit breaker closing enable.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|False|No input is selected. A virtual value of FALSE is applied.|
|1|True|No input is selected. A virtual value of TRUE is applied.|
|*|Fieldbus control word digital input bits|Fieldbus CTW digital input bits 12–15.|
|*|Logic Digital I/O virtual terminals|Virtual digital outputs from the Logic Feature function blocks<br>arepresented as input options.|
|*|Available digital input terminals|A dynamically generated selection of available digital input<br>terminals is presented as an option. The specific set depends<br>on the type and number of I/O options installed in the system.|

**P2.6.4.8 MCB Feedback Fault Delay**

## No. 6558

Delay in seconds after which the main circuit feedback fault becomes active when the feedback is missing.
