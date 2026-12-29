# 10 Troubleshooting

## 10.1 Status LEDs

**Table 22: Status LEDs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED</strong></th><th><strong>Color</strong></th><th><strong>Status</strong></th><th><strong>Meaning</strong></th></tr>
<tr><td rowspan="3">Ready</td><td rowspan="3">White</td><td>Off</td><td>Check if:<br>• The drive is powered off.<br>• The drive is not ready.</td></tr>
<tr><td>Blinking</td><td>The drive is starting up.</td></tr>
<tr><td>Steady</td><td>There are no active faults, and the drive is ready to operate.</td></tr>
<tr><td rowspan="2">Warning</td><td rowspan="2">Orange</td><td>Off</td><td>There is no warning.</td></tr>
<tr><td>Steady</td><td>The drive is not ready to run. Check if:<br>• Safety configuration is needed.<br>• STO active or STO acknowledge is needed.<br>• I/O Failure or I/O Failure acknowledge needed.<br>• STO response is configured as fault (with application).</td></tr>
<tr><td rowspan="2">Fault</td><td rowspan="2">Red</td><td>Off</td><td>There are no active faults and the drive is ready to operate.</td></tr>
<tr><td>Steady</td><td>The drive is in a faulty state. The fault condition may have been triggered due to 1 of the following reasons:<br>• Power unit and control connection failure<br>• Hardware or software errors in the drive</td></tr>
</table>
</div>

## 10.2 Instances of the STO Function and STO Feedback Output

**Table 23: Instances of STO Feedback for Systems with Modular Control**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th><strong>Feedback state</strong><sup>(1)</sup></th><th><strong>Additional information</strong></th></tr>
<tr><td>Standard function</td><td>De-energized</td><td>The motor is running and no safety function is active. STO feedback is de-energized.</td></tr>
<tr><td>STO state is reached</td><td>Energized</td><td>STO is requested, and a safe state is reached.<br>STO state is reached and connection to all power units is established. STO output is de-energized.</td></tr>
<tr><td>Configuration needed</td><td>De-energized</td><td>Safe inputs must have a validated configuration to en-sure that all power units have reached a safe input state. The connected power units are a part of the configura-tion, and without a validated configuration, the safe in-put cannot assume to have a connection to all power units established.</td></tr>
<tr><td>Software update</td><td>De-energized</td><td>During software update, the state of the safe output is not reliable. STO output is de-energized.</td></tr>
<tr><td>Bootloader and startup</td><td>De-energized</td><td>The bootloader does not communicate and does not know the state of the STO output on the power units.<br>At startup, the communication is not yet established and the safe input card does not know the state of the safe output on the power units.</td></tr>
</table>
</div>

![](_img/p0044-08.png){width=701px}

<span id="page-45"></span>

iC7 Series Functional Safety > Operating Guide > Troubleshooting

**Table 23: Instances of STO Feedback for Systems with Modular Control -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th><strong>Feedback state</strong><sup>(1)</sup></th><th><strong>Additional information</strong></th></tr>
<tr><td>Internal failure</td><td>De-energized</td><td>Indicates a severe issue, for example, in the STO circuitry. It cannot be assumed that the Safety I/O knows that all STO outputs are de-energized.</td></tr>
<tr><td>Internal fatal failure</td><td>De-energized</td><td>Triggered when a fatal internal issue has occurred, for example, a CPU or RAM fault. The operation cannot be guaranteed, and it cannot be assumed that the safe out-puts can be de-energized.</td></tr>
</table>
</div>

_1)_ Energized _: STO_FB+_ ⇨ _STO_FB- circuit closed = current flow = logical "0" with low side driver configuration._ De-energized _: STO_FB+_ ⇨ _STO_FB- circuit open = no current flow = logical "1" with low side driver configuration._

## 10.3 Safety Function Fault Recovery

A fault in a safety circuit can lead to safe state or fail-safe state activation. STO activation is determined by the event list in MyDrive® Insight and on the control panel.

With a fail-safe state, STO is activated, and a relevant fault code is shown. Reset the fault before performing normal operation.

1. Check the reason for the event in the MyDrive® Insight event log.

2. Refer to 10.4 <u>Event List</u> for instructions on how to repair the cause of the fault.

3. Reset the fault.

   - If the fault is configured to direct restart: By deactivating the Emergency Stop button, the motor becomes operational and runs within the original speed range.

   - If the drive stays in a non-operating state after removing the fault, check the event log in MyDrive® Insight.

   - If safe or non-safe acknowledgment is required, perform the acknowledgment via a configured channel by sending an acknowledgment signal via fieldbus, digital I/O, or the control panel.

The acknowledgment is configured in safety parameters.

If a failure in the safety system or a safety function prevents fault recovery, contact a local Danfoss representative. Provide the commissioning report of the safety parameter configuration. For more information, see the MyDrive® Insight documentation.

## 10.4 Event List

**Table 24: Group 0x54FE**

|**Number**|**Name**|**Cause**|**Solution**|
|---|---|---|---|
|4628|STO activated.|Safe Torque Off has been activated.|If STO is activated unintentionally, check<br>the following:<br>l<br>input cabling<br>l<br>external activation<br>l<br>external test pulse timing<br>l<br>relevant safety parameters|

<span id="page-46"></span>

**Table 25: Group 0x61FF**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>4608</td><td>Internal failure</td><td>An internal failure was detected in the safety system.</td><td>Restart the system.<br>If the problem persists, contact Danfoss customer support.</td></tr>
<tr><td>4609</td><td>I/O failure detected</td><td>An I/O failure was detected in the safety system. See event details for more informa-tion.</td><td>Check the safety I/O circuit connections. If an external test pulse is used, ensure that the timing is within specification.<br>See 3.3.5 Safety Input Properties.</td></tr>
<tr><td>4611</td><td>SS1</td><td>Safe Stop 1, instance 1 has been activated.</td><td>If SS1 is activated unintentionally, check the following:<br>• input cabling<br>• external activation<br>• external test pulse timing<br>• relevant safety parameters</td></tr>
<tr><td>4612</td><td>SS1</td><td>Safe Stop 1, instance 2 has been activated.</td><td>If SS1 is activated unintentionally, check the following:<br>• input cabling<br>• external activation<br>• external test pulse timing<br>• relevant safety parameters</td></tr>
<tr><td>4613</td><td>Warning detected</td><td>Detected a non-critical failure. The opera-tion can continue.</td><td>Check event logs and messages in the user interface for additional information.</td></tr>
<tr><td>4614</td><td>Startup acknowledgment needed</td><td>Startup acknowledgment is needed.</td><td>Depending on the configuration, the ac-knowledgment can be given via:<br>• Safe input<br>• MyDrive® Insight<br>• Fieldbus interface<br>• Control panel</td></tr>
<tr><td>4615</td><td>Configuration mismatch</td><td>The detected safety system differs from the commissioned system.</td><td>The detected safety system differs from the commissioned system. If a power unit is re-placed, recommission the system.</td></tr>
<tr><td>4616</td><td>No valid safety parameters available</td><td>The safety parameters are invalid or not present in the device.</td><td>Check the safety configuration in MyDrive® Insight. Make sure that all configuration steps are successfully verified and vali-dated.<br>Recommissioning of the safe module is re-quired.</td></tr>
<tr><td>4633</td><td>Software update on safety module</td><td>Advanced safety unit is in a software up-date state.</td><td>The device stays in a safe state until the software update is successfully finished.</td></tr>
<tr><td>4634</td><td>Factory reset</td><td>Factory reset action triggered by the user.</td><td>After the factory reset has been performed, the safety configuration must be recreated.</td></tr>
</table>
</div>

<span id="page-47"></span>

**Table 25: Group 0x61FF -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Cause</strong></th><th><strong>Solution</strong></th></tr>
<tr><td>4635</td><td>Safety configuration changed</td><td>Safety parametrization action triggered by the user.</td><td>The safety configuration has been changed. Ensure that the configuration is correct before continuing.<br>Major safety configuration changes may re-quire a system restart.</td></tr>
<tr><td>4636</td><td>I/O failure acknowledgment needed</td><td>Due to the configuration, I/O acknowledge is needed.</td><td>If enabled, the safety function may require an acknowledgment to continue operation after a signal failure has been cleared.</td></tr>
<tr><td>4637</td><td>STO acknowledgment needed</td><td>Due to the configuration, STO acknowl-edge is needed.</td><td>If enabled, the safety function may require an acknowledgment to continue operation after an STO condition has been cleared.</td></tr>
<tr><td>4650</td><td>Parameter dependency checks failed</td><td>Check of the safety parameters failed.</td><td>Ensure that the safety configuration is valid. The possible errors may be related to:<br>• input signal mapping<br>• output signal mapping<br>• timing parameters</td></tr>
<tr><td>4651</td><td>Parameter range check</td><td>The value of a parameter is out of the al-lowed range. The variable ID is provided as detail.</td><td>Make sure that the value of the given vari-able is set in the allowed range.</td></tr>
<tr><td>4652</td><td>Parameterization step failed</td><td>An attempt to change safety parameters failed.</td><td>Check if there is any detailed information in MyDrive® Insight.<br>Make sure that the requested safety para-meter change is valid.<br>Check that the drive system does not have any unrelated special conditions, such as software update or drive commissioning, active.<br>Try restarting the drive system.<br>If the problem persists, contact Danfoss customer support.</td></tr>
<tr><td>4730</td><td>Information</td><td>Additional information from the advanced safety unit. See details.</td><td>The safety module has raised an indication that needs to be informed to the user. Fur-ther details can be found via the MyDrive® Insight event details.</td></tr>
</table>
</div>

<span id="page-48"></span>
