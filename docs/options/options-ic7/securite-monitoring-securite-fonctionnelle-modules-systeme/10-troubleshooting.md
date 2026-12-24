# 10 Troubleshooting

## 10.1 Status LEDs

**Table 22: Status LEDs**

|**LED**|**Color**|**Status**|**Meaning**|
|---|---|---|---|
|Ready|White|Off|Check if:<br>l<br>The drive is powered off.<br>l<br>The drive is not ready.|
|||Blinking|The drive is starting up.|
|||Steady|There are no active faults, and the drive is ready to operate.|
|Warning|Orange|Off|There is no warning.|
|||Steady|The drive is not ready to run. Check if:<br>l<br>Safety configuration is needed.<br>l<br>STO active or STO acknowledge is needed.<br>l<br>I/O Failure or I/O Failure acknowledge needed.<br>l<br>STO response is configured as fault (with application).|
|Fault|Red|Off|There are no active faults and the drive is ready to operate.|
|||Steady|The drive is in a faulty state. The fault condition may have been<br>triggered due to 1 of the following reasons:<br>l<br>Power unit and control connection failure<br>l<br>Hardware or software errors in the drive|

## 10.2 Instances of the STO Function and STO Feedback Output

**Table 23: Instances of STO Feedback for Systems with Modular Control**

|**State**|**Feedback state**<sup>(1)</sup>|**Additional information**|
|---|---|---|
|Standard function|De-energized|The motor is running and no safety function is active.<br>STO feedback is de-energized.|
|STO state is reached|Energized|STO is requested, and a safe state is reached.<br>STO state is reached and connection to all power units is<br>established. STO output is de-energized.|
|Configuration needed|De-energized|Safe inputs must have a validated configuration to en-<br>sure that all power units have reached a safe input state.<br>The connected power units are a part of the configura-<br>tion, and without a validated configuration, the safe in-<br>put cannot assume to have a connection to all power<br>units established.|
|Software update|De-energized|During software update, the state of the safe output is<br>not reliable. STO output is de-energized.|
|Bootloader and startup|De-energized|The bootloader does not communicate and does not<br>know the state of the STO output on the power units.<br>At startup, the communication is not yet established and<br>the safe input card does not know the state of the safe<br>output on the power units.|

![](_img/p0044-08.png){width=701px}

<span id="page-45"></span>

iC7 Series Functional Safety > Operating Guide > Troubleshooting

**Table 23: Instances of STO Feedback for Systems with Modular Control -** (continued)

|**State**|**Feedback state**<sup>(1)</sup>|**Additional information**|
|---|---|---|
|Internal failure|De-energized|Indicates a severe issue, for example, in the STO circuitry.<br>It cannot be assumed that the Safety I/O knows that all<br>STO outputs are de-energized.|
|Internal fatal failure|De-energized|Triggered when a fatal internal issue has occurred, for<br>example, a CPU or RAM fault. The operation cannot be<br>guaranteed, and it cannot be assumed that the safe out-<br>puts can be de-energized.|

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

|**Number**|**Name**|**Cause**|**Solution**|
|---|---|---|---|
|4608|Internal failure|An internal failure was detected in the<br>safety system.|Restart the system.<br>If the problem persists, contact Danfoss<br>customer support.|
|4609|I/O failure detected|An I/O failure was detected in the safety<br>system. See event details for more informa-<br>tion.|Check the safety I/O circuit connections. If<br>an external test pulse is used, ensure that<br>the timing is within specification.<br>See3.3.5<br>Safety Input Properties<br>.|
|4611|SS1|Safe Stop 1, instance 1 has been activated.|If SS1 is activated unintentionally, check the<br>following:<br>l<br>input cabling<br>l<br>external activation<br>l<br>external test pulse timing<br>l<br>relevant safety parameters|
|4612|SS1|Safe Stop 1, instance 2 has been activated.|If SS1 is activated unintentionally, check the<br>following:<br>l<br>input cabling<br>l<br>external activation<br>l<br>external test pulse timing<br>l<br>relevant safety parameters|
|4613|Warning detected|Detected a non-critical failure. The opera-<br>tion can continue.|Check event logs and messages in the user<br>interface for additional information.|
|4614|Startup acknowledgment<br>needed|Startup acknowledgment is needed.|Depending on the configuration, the ac-<br>knowledgment can be given via:<br>l<br>Safe input<br>l<br>MyDrive® Insight<br>l<br>Fieldbus interface<br>l<br>Control panel|
|4615|Configuration mismatch|The detected safety system differs from the<br>commissioned system.|The detected safety system differs from the<br>commissioned system. If a power unit is re-<br>placed, recommission the system.|
|4616|No valid safety parameters<br>available|The safety parameters are invalid or not<br>present in the device.|Check the safety configuration in MyDrive®<br>Insight. Make sure that all configuration<br>steps are successfully verified and vali-<br>dated.<br>Recommissioning of the safe module is re-<br>quired.|
|4633|Software update on safety<br>module|Advanced safety unit is in a software up-<br>date state.|The device stays in a safe state until the<br>software update is successfully finished.|
|4634|Factory reset|Factory reset action triggered by the user.|After the factory reset has been performed,<br>the safety configuration must be recreated.|

<span id="page-47"></span>

**Table 25: Group 0x61FF -** (continued)

|**Number**|**Name**|**Cause**|**Solution**|
|---|---|---|---|
|4635|Safety configuration<br>changed|Safety parametrization action triggered by<br>the user.|The safety configuration has been<br>changed. Ensure that the configuration is<br>correct before continuing.<br>Major safety configuration changes may re-<br>quire a system restart.|
|4636|I/O failure acknowledgment<br>needed|Due to the configuration, I/O acknowledge<br>is needed.|If enabled, the safety function may require<br>an acknowledgment to continue operation<br>after a signal failure has been cleared.|
|4637|STO acknowledgment<br>needed|Due to the configuration, STO acknowl-<br>edge is needed.|If enabled, the safety function may require<br>an acknowledgment to continue operation<br>after an STO condition has been cleared.|
|4650|Parameter dependency<br>checks failed|Check of the safety parameters failed.|Ensure that the safety configuration is valid.<br>The possible errors may be related to:<br>l<br>input signal mapping<br>l<br>output signal mapping<br>l<br>timing parameters|
|4651|Parameter range check|The value of a parameter is out of the al-<br>lowed range. The variable ID is provided as<br>detail.|Make sure that the value of the given vari-<br>able is set in the allowed range.|
|4652|Parameterization step failed|An attempt to change safety parameters<br>failed.|Check if there is any detailed information in<br>MyDrive® Insight.<br>Make sure that the requested safety para-<br>meter change is valid.<br>Check that the drive system does not have<br>any unrelated special conditions, such as<br>software update or drive commissioning,<br>active.<br>Try restarting the drive system.<br>If the problem persists, contact Danfoss<br>customer support.|
|4730|Information|Additional information from the advanced<br>safety unit. See details.|The safety module has raised an indication<br>that needs to be informed to the user. Fur-<br>ther details can be found via the MyDrive®<br>Insight event details.|

<span id="page-48"></span>
