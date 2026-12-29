# 7.3.6 Start and Stop Settings

## 7.3.6.1 Start Settings

This group contains parameters for start related settings. For general information about starting the unit, refer to section 2.2 Start and Stop Sequence.

## P2.6.1.1 Start Delay No. 4718

<span id="page-104"></span>

![](../../_img/p0104-02.png){width=92px}

Set a delay to start the converter. This delay is applied after all “Ready to Run” conditions have been met (check parameter **No. 6525** ).

## P2.6.1.2 Run Enable Input No. 103

Select a digital input for enabling the converter to run. This signal must be active for the converter to be in the ready state. If the signal is deactivated while the converter is running, the converter stops modulating immediately.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.6.1.3 Switch On Enable Input No. 4728** Select a digital input to allow the converter to perform DC-link pre-charging, close the main circuit breaker and to enter running state. All previously mentioned actions are prevented or interrupted if this signal becomes low.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.6.2.2 Quick Stop Input 2 No. 5104** Select a second input terminal for quick stop. The functionality is inverted so quick stop is activated when the input becomes low.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.6.2.3 Quick Stop Response No. 4587** Select the response to a quick stop event. The converter stops regardless of the event setting.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>Quick stop does not trigger an event.<br>A quick stop command can still be given to stop the converter.</td></tr>
<tr><td>1</td><td>Info</td><td>The converter issues an info event and stops modulation.</td></tr>
<tr><td>3</td><td>Warning</td><td>The converter issues a warning event and stops modulation.</td></tr>
<tr><td>10</td><td>Fault</td><td>The converter issues a fault event and stops modulation.</td></tr>
<tr><td>11</td><td>Fault, Open MCB</td><td>The converter issues a fault event, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

## 7.3.6.3 Pre Charge

This group contains parameters for pre-charge related settings. For general information about precharging the unit, refer to section 2.2 Start and Stop Sequence.

|**P2.6.3.1**<br>**Pre-Charge Request Output**|**No. 6563**|
|---|---|
|Set pre-charge command digital output.||

<span id="page-106"></span>

![](../../_img/p0106-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output is selected.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital inputs to the Logic Feature function blocks are presented as output options.</td></tr>
<tr><td>*</td><td>Available digital output and relay terminals</td><td>A dynamically generated selection of available digital output and relay terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.6.3.2 Pre-Charge Ready Level**

## No. 6566

Set the DC-link voltage level in % of nominal voltage above which the pre-charge becomes ready.

## P2.6.3.3 Pre Charge Request Inp. Set the digital input for the pre charge request.

## No. 6567

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.6.3.4 Pre-charge Allowed Output Set the digital output terminal for pre-charge allowed.

## No. 6569

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output is selected.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital inputs to the Logic Feature function blocks are presented as output options.</td></tr>
<tr><td>*</td><td>Available digital output and relay terminals</td><td>A dynamically generated selection of available digital output and relay terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output is selected.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital inputs to the Logic Feature function blocks are presented as output options.</td></tr>
<tr><td>*</td><td>Available digital output and relay terminals</td><td>A dynamically generated selection of available digital output and relay terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.6.4.2 MCB Feedback Close Input No. 6552 Set the digital input for main circuit breaker closed-status feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.6.4.3 MCB Feedback Open Input No. 6553 Set the digital input for main circuit breaker open-status feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.6.4.4 MCB Tripped Input No. 6554 Set the digital input for main circuit breaker tripped feedback.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

<span id="page-108"></span>

![](../../_img/p0108-02.png){width=92px}

## P2.6.4.5 MCB Close Pulse Output No. 6555

Set the digital output for main circuit breaker closing pulse command.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output is selected.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital inputs to the Logic Feature function blocks are presented as output options.</td></tr>
<tr><td>*</td><td>Available digital output and relay terminals</td><td>A dynamically generated selection of available digital output and relay terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.6.4.6 MCB Open Pulse Output No. 6556

Set the digital output for main circuit breaker opening pulse command.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output is selected.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital inputs to the Logic Feature function blocks are presented as output options.</td></tr>
<tr><td>*</td><td>Available digital output and relay terminals</td><td>A dynamically generated selection of available digital output and relay terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.6.4.7 MCB Close Enable Input

## No. 6557

Set the digital input for main circuit breaker closing enable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.6.4.8 MCB Feedback Fault Delay**

## No. 6558

Delay in seconds after which the main circuit feedback fault becomes active when the feedback is missing.

<span id="page-109"></span>

![](../../_img/p0109-02.png){width=92px}

## P2.6.4.9 MCB Closing Mode No. 6559

Set the main circuit breaker closing mode configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>DC-link Pre-Charge Ready</td><td>MCB close command is given after the DC link pre-charge is ready.</td></tr>
<tr><td>1</td><td>Start Command</td><td>MCB close command is given after the DC link pre-charge is ready and start command is given.</td></tr>
<tr><td>2</td><td>DC-link Pre-Charge Ready or Start Command</td><td>In normal operation the MCB close command is given after both the DC link is pre-charged and a start command is active. When recovering from a fault, the MCB is immediately closed if the DC-link voltage is still above the pre-charge level.</td></tr>
<tr><td>3</td><td>LCL Filter Energized</td><td>MCB close command is given after the DC link pre-charge is ready, start command is given, and the LCL filter has been energized.</td></tr>
</table>
</div>

## P2.6.4.10 MCB Opening Mode No. 6560 Set the main circuit breaker opening mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>DC Voltage Level</td><td>MCB open command is sent if the DC-link voltage is below the <strong>Pre-Charge Ready Level (No. 6566)</strong>.</td></tr>
<tr><td>1</td><td>Stop Command or DC Voltage Level</td><td>MCB open command is sent if the stop command is given or the DC-link voltage is below the <strong>Pre-Charge Ready Level (No. 6566)</strong>.</td></tr>
<tr><td>2</td><td>Fault Active or DC Voltage Level</td><td>MCB open command is sent if a fault is active or the DC-link voltage is below the <strong>Pre-Charge Ready Level (No. 6566)</strong>.</td></tr>
<tr><td>3</td><td>Fault Active or Stop Command or DC Voltage Level</td><td>MCB open command is sent if a fault is active, a stop command is given, or the DC-link voltage is below the <strong>Pre-Charge Ready Level (No. 6566)</strong>.</td></tr>
</table>
</div>

## 7.3.6.5 LCL-Filter Energization

This group contains parameters for LCL-Filter energization-related settings. For general information about pre-charging the unit, refer to section 2.2 Start and Stop Sequence.

## P2.6.5.1 Filter Voltage Ramp Time No. 5161

Set the ramp time (from 0 V to nominal grid voltage) for the filter voltage. The ramping is performed during LCL-filter energization when it is controlled by the converter.

## P2.6.5.2 Max. Filter Energization Time No. 5162

Set maximum allowed time for filter energization. If this is exceeded a filter pre-charge timeout fault is declared and the main circuit breaker is opened.
