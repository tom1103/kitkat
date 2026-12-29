# 7.3.7 Control Places

The AFE application features four different control places for determining how basic converter commands and references are interfaced. These control places are the MyDrive® Insight (PC control), Local Control (via control panel), Fieldbus Control, and I/O Control.

<span id="page-110"></span>

![](../../_img/p0110-02.png){width=92px}

## Selection:

There are two methods for selecting which control place is active, or in other words in command of the converter. The first is a simple parameter selection, while the second is a set of signals that can be used to force or request for a specific control place to be in command.

## Commands:

A control place is a source for basic control commands (start, stop, reset, and so on). When operating for instance in I/O control, the converter cannot be started from the local or fieldbus control places. Control places do not dictate all possible commands. Specific features such as Quick Stop can be used regardless of the control place and must be configured separately.

## 7.3.7.1 Control Place Settings

This group contains general control place settings that mainly have to do with control place selection. The following figure presents the control place selection chain diagram. The default method for selecting the control place is by using the parameter **No. 114 Control Place Selection** . It can be used to select the active control place between Local, Fieldbus, and I/O control.

![](../../_img/p0110-09.png){width=627px}

Figure 50: Control place selection chain diagram.

The second option for control place selection is to use control place forcing signals, which overrides the selection made with the parameter, and can be used to swap between different control places, for example via external push buttons or switches. The forcing signals for Fieldbus and I/O control can be mapped to digital inputs or fieldbus, and the Local control forcing is activated with the REM/LOC button of the control panel.

<span id="page-111"></span>

![](../../_img/p0111-02.png){width=92px}

The priority order for the forceable control places is configured with parameter **No. 4732** . The priority order affects the final control place selection if two or more control places are forced on simultaneously. For example: if Fieldbus is selected for highest priority with Index-0, and I/O for the next highest priority with index-1, and both control places are forced on simultaneously, fieldbus is selected as the active control place. After Fieldbus forcing is removed, the control place falls to I/O because it has higher priority than the parameter selection.

The only control place which can take over the control from any other control place regardless of forcing inputs is the MyDrive® Insight. Control is overtaken by requesting it via the tool itself. By default, the converter uses the following control place priority order: MyDrive® Insight > Local Control > I/O > Fieldbus > Parameter Selection

Forcing can be further configured with parameter **No. 1972** which defines whether each forcing signal is treated as a state sensitive or toggled signal.

Parameter **No. 4800** can be used to define how the converter behaves when an active control place releases control. The options are to either release control immediately or only if another control place requests control.

When a control place is changed, the converter either stops or continues operating (modulation) based on the settings defined with parameters **No. 108, No. 5112** , and **No. 5111** , respectively for each control place.

## P2.7.1.1 Control Place Selection No. 114

Select the active control place.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>PC control</td><td></td></tr>
<tr><td>1</td><td>Local control</td><td></td></tr>
<tr><td>2</td><td>Fieldbus control</td><td></td></tr>
<tr><td>3</td><td>I/O control</td><td></td></tr>
</table>
</div>

## P2.7.1.2 Force FB Control Input No. 4511 Select an input terminal for forcing the control place to Fieldbus.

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

## P2.7.1.3 Force I/O Control Input Select an input terminal for forcing the control place to I/O.

<span id="page-112"></span>

![](../../_img/p0112-01.png){width=92px}

## Application Guide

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

**P2.7.1.4 Control Place Forcing Mode No. 1972** Select whether each control place forcing signal is treated as a state sensitive or a toggled signal. With toggling enabled, the forcing is activated by the first rising edge, and deactivated by the second rising edge of the forcing signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th colspan="2"><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>FB: State</td><td>I/O: State</td><td></td></tr>
<tr><td>1</td><td>FB: Toggle</td><td>I/O: State</td><td></td></tr>
<tr><td>2</td><td>FB: State</td><td>I/O: Toggle</td><td></td></tr>
<tr><td>3</td><td>FB: Toggle</td><td>I/O: Toggle</td><td></td></tr>
</table>
</div>

**P2.7.1.5 Control Place Independent Reset No. 109** Enable faults to be reset from all control places. The reset command goes through regardless of whether it was given from the active control place or not.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Reset goes through only from the active control place.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Reset goes through from all control places regardless of whether it was given from the active control place or not.</td></tr>
</table>
</div>

**P2.7.1.6 Control Place Release Mode No. 4800** Select the action after the control place is released from the forced control places, as well as from control panel or PC control. When set to "Change After Release" the control place is changed after releasing to other forced place highest in priority order, or in case no forced places are used, to the place defined with parameter “Control Place Selection”. When set to "Retain After Release" the control place is not changed after releasing, but only after the control place is changed by forcing or with parameter “Control Place Selection”.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Retain After Release</td><td>When the forcing of the currently active control place is released, a new forcing command is required from another control place, for the active control place to change.</td></tr>
<tr><td>1</td><td>Change After Release</td><td>When the forcing of the currently active control place is released, the control place is changed immediately.</td></tr>
</table>
</div>

<span id="page-113"></span>

![](../../_img/p0113-02.png){width=92px}

## P2.7.1.7 Control Place Forcing Priority No. 4732

Set the control place priority when using control place forcing inputs. The parameter is an array where the priority is specified in decreasing order of the array members (Index 0–2). Therefore, in case multiple control places are requested simultaneously, the selection made with Index 0 prevails on the selection made with Index 1, and so on. If a control place is not assigned any priority, its forcing signal is disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Highest priority control place</td><td>Select the control place with the highest priority from the following list:<br>• Local control<br>• Fieldbus<br>• I/O</td></tr>
<tr><td>1</td><td>2nd highest priority control place</td><td>Select the control place with the second-highest priority from the following list:<br>• Local control<br>• Fieldbus<br>• I/O</td></tr>
<tr><td>2</td><td>Lowest priority control place</td><td>Select the control place with the lowest priority from the following list:<br>• Local control<br>• Fieldbus<br>• I/O</td></tr>
</table>
</div>

## 7.3.7.2 Local Control

Local control, also known as panel control, can be selected by the **Control Place Selection (No. 114)** parameter or by overriding control by pressing the [REM/LOC] button on the control panel. When control is released from the control panel, the control place is determined by the **Control Place Selection** parameter or forcing signals. The converter offers a protection feature for monitoring the connection between the converter and the control panel (parameter **No. 5420** ). If the connection is lost while the control panel is in control of the converter, the converter force-releases control to the next control place in line. If local control has not been given any priority with parameter **No. 4732** , the change to local control with the [REM/LOC] button is disabled.

**P2.7.2.1 Local Control Mode No. 107** Select restrictions of local control by the control panel. Use this parameter to influence the amount of control anyone accessing the control panel can have on the operation of the converter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Allow Local Control</td><td>Local Control can become the active control place.<br>Local control can both start and stop the converter.</td></tr>
<tr><td>1</td><td>Deny Local Start</td><td>Local Control can become the active control place.<br>Local control cannot start the converter, but it can stop it.</td></tr>
<tr><td>2</td><td>Deny Local Control</td><td>Local Control cannot become the active control place.</td></tr>
</table>
</div>

<span id="page-114"></span>

![](../../_img/p0114-02.png){width=92px}

## P2.7.2.2 Continue Operation in Local Control No. 108

Select whether the start request is retained when the converter is running, and the control place is changed to local control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>The drive stops when the active control place is changed.</td></tr>
<tr><td>1</td><td>Enabled</td><td>The drive continues operating through the control place transition.</td></tr>
</table>
</div>

## 7.3.7.3 I/O Control

The I/O control place is designed to give basic commands (start, stop, reset, and so on) to the converter via a set of digital input signals.

## P2.7.3.1 I/O Start Input No. 200 Set the input source for starting the unit when the active control place is I/O Control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>8201</td><td>Logic Start</td><td>Logic Start virtual output from the Logic Feature is used as an input.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

## P2.7.3.2 I/O Stop Input No. 201

Set the input source for stopping the unit when the active control place is I/O Control. The functionality is inverted so stop is activated when the input becomes low.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>8202</td><td>Logic Stop</td><td>Logic Stop virtual output from the Logic Feature is used as an input.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

<span id="page-115"></span>

![](../../_img/p0115-02.png){width=92px}

## P2.7.3.3 I/O Reset Input No. 203

Select the input source for the reset command for when the converter operates in I/O control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>No input is selected. A virtual value of FALSE is applied.</td></tr>
<tr><td>1</td><td>True</td><td>No input is selected. A virtual value of TRUE is applied.</td></tr>
<tr><td>8205</td><td>Logic Reset</td><td>Logic Reset virtual output from the Logic Feature is used as an input.</td></tr>
<tr><td>*</td><td>Fieldbus control word digital input bits</td><td>Fieldbus CTW digital input bits 12–15.</td></tr>
<tr><td>*</td><td>Logic Digital I/O virtual terminals</td><td>Virtual digital outputs from the Logic Feature function blocks are presented as input options.</td></tr>
<tr><td>*</td><td>Available digital input terminals</td><td>A dynamically generated selection of available digital input terminals is presented as an option. The specific set depends on the type and number of I/O options installed in the system.</td></tr>
</table>
</div>

**P2.7.3.4 I/O Start Mode No. 213** Select whether start commands for I/O control are state, rising-edge, or pulse sensitive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>State High Start</td><td>A start is requested based on the high state of the signal. When the start signal is removed, the converter stops modulation.<br>In case the start signal is high when a fault is cleared, or a separate stop signal (quick stop, for example) is removed, the converter starts running immediately.<br>If the converter is stopped from the control panel, a new start signal is needed.<br>Any active stop signal blocks the start.</td></tr>
<tr><td>1</td><td>Rising Edge Start</td><td>A start is requested based on the combination of the rising-edge and the high-state of the signal.<br>When the start signal is removed, the converter stops modulation.<br>The converter does not start running in case the start signal is high when a fault is cleared, or a separate stop signal (quick stop, for example) is removed.<br>Any active stop signal blocks the start.</td></tr>
<tr><td>2</td><td>High Pulse Start</td><td>A start is requested based on the rising edge of the signal. The converter is stopped with a rising edge of a separate stop signal.<br>The converter does not start running in case the start signal is high when a fault is cleared, or a separate stop signal (quick stop, for example) is removed.<br>Any active stop signal blocks the start.</td></tr>
</table>
</div>

<span id="page-116"></span>

![](../../_img/p0116-02.png){width=92px}

## P2.7.3.5 Continue Operation in I/O Control No. 5111

Select whether the start request is retained when the converter is running and the control place is changed to I/O, while using edge-sensitive start modes. Any active stop command or auxiliary function such as quick stop may still prohibit continuing operation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>The converter stops when the active control place is changed.</td></tr>
<tr><td>1</td><td>Enabled</td><td>The converter continues operating through the control place transition.</td></tr>
</table>
</div>

## 7.3.7.4 Fieldbus Control

The converter can be controlled through a fieldbus master. When fieldbus is selected as the active control place, the converter monitors active fieldbus connections for control commands.

## P2.7.4.1 Continue Operation in Fieldbus Control No. 5112

Select whether the start request is retained when the converter is running and the control place is changed to fieldbus. Any active stop command or auxiliary function such as quick stop may still prohibit continuing operation. Note also that continuation is possible only if the start is requested from fieldbus before the control place is changed to it.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>The converter stops when the active control place is changed.</td></tr>
<tr><td>1</td><td>Enabled</td><td>The drive continues operating through the control place transition.</td></tr>
</table>
</div>

## P2.7.4.2 Fieldbus Start Mode No. 5114 Select whether start commands for Fieldbus Control are state or rising-edge sensitive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>State High Start</td><td>A start is requested based on the high state of the signal. When the start signal is removed, the converter stops modulation.<br>In case the start signal is high when a fault is cleared, or a separate stop signal (quick stop, for example) is removed, the converter starts running immediately.<br>If the converter is stopped from the control panel, a new start signal is needed.<br>Any active stop signal blocks the start.</td></tr>
<tr><td>1</td><td>Rising Edge Start</td><td>A start is requested based on the combination of the rising-edge and the high-state of the signal.<br>When the start signal is removed the converter stops modulation.<br>The converter does not start running in case the start signal is high when a fault is cleared, or a separate stop signal (quick stop, for example) is removed.<br>Any active stop signal blocks the start.</td></tr>
</table>
</div>

<span id="page-117"></span>

![](../../_img/p0117-02.png){width=92px}
