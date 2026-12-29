# 4 Parameters for Safety Functions

## 4.1 Overview

Functional safety configuration is done in MyDrive® Insight, in _Setup & Service_ > _Functional safety_ > _Safety configuration_ . Parameter changes require user authentication with appropriate access rights.

Parameters related to application software, for example, automatic/manual restart behavior after STO deactivation, are included in parameter group Functional Safety. Factory default values and other preset values are not valid for safety applications as such, and all parameter values must be checked to ensure that the configuration is suitable for the application. For more information on setting parameters, refer to application software documentation.

IMPORTANT: After initial startup and the modification of the configuration or functional safety parameters, a commissioning test must be performed to verify the functionality of individual safety functions. For more information, see <u>8.4 Commissioning Test for Safety Function STO</u> and 8.5 <u>Commissioning Test for Safety Function Safe Stop 1 Timecontrolled (SS1-t).</u>

The configuration of functional safety features must be done according to the safety system installation and wiring, and consists of the following steps:

1. General parameter configuration

2. Failure configuration

3. System module pairing

4. STO configuration

5. SS1-t configuration

6. Saving to device

7. Verifying parameters

8. Validating the configuration

9. Generating a commissioning report

IMPORTANT: The device does not support Parameterization in Run (PiR) for functional safety-related parameters. To ensure safety, these parameters can only be changed when the drive is stopped. Parameters that are not related to functional safety can be adjusted without stopping the drive.

## 4.2 General Functional Safety Parameters

**Table 4: General Functional Safety Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong><sup>(1)</sup></th><th><strong>Selections</strong></th><th><strong>Default value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Stable Signal Time (A)</td><td>1–5000 ms</td><td>10</td><td>The delay until a signal change to Low is detected stable.<br>This parameter specifies a delay in addition to the time specified for input signal interpretation in the drive.</td></tr>
<tr><td rowspan="2">Acknowledge Input for I/O Failures (B)</td><td>Not selected</td><td rowspan="2">Not selected</td><td rowspan="2">Specifies the safe digital input, which can be associated to the acknowledgment of the I/O fail-ures.</td></tr>
<tr><td>Safe Input (X33)</td></tr>
</table>
</div>

<span id="page-20"></span>

**Table 4: General Functional Safety Parameters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong><sup>(1)</sup></th><th><strong>Selections</strong></th><th><strong>Default value</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="2">Triggering Edge for I/O Failure Acknowledge (C)</td><td>Rising edge</td><td rowspan="2">Rising edge</td><td rowspan="2">Specifies the edge for the ac-knowledgment of the I/O fail-ures.</td></tr>
<tr><td>Falling edge</td></tr>
<tr><td rowspan="2">Restart Behavior for Release of I/O Failure (D)</td><td>Nonsafe Acknowledge required</td><td rowspan="2">Nonsafe Acknowledge required</td><td rowspan="2">Specifies the restart behavior for I/O failure.</td></tr>
<tr><td>Safe Acknowledge required</td></tr>
<tr><td rowspan="2">Acknowledge Input for Startup (E)</td><td>Not selected</td><td rowspan="2">Not selected</td><td rowspan="2">Specifies the safe digital input, which can be associated to the acknowledgment of the startup.</td></tr>
<tr><td>Safe Input (X33)</td></tr>
<tr><td rowspan="2">Triggering Edge for Startup Acknowledge (F)</td><td>Rising edge</td><td rowspan="2">Rising edge</td><td rowspan="2">Specifies the edge for the ac-knowledgment of the I/O fail-ures.</td></tr>
<tr><td>Falling edge</td></tr>
<tr><td rowspan="3">Manual Startup Acknowledge (G)</td><td>Direct restart</td><td rowspan="3">Direct restart</td><td rowspan="3">Specifies the restart behavior for startup acknowledge.</td></tr>
<tr><td>Nonsafe Acknowledge required</td></tr>
<tr><td>Safe Acknowledge required</td></tr>
</table>
</div>

_1) Parameters are identified with letters in the Safety configuration section in MyDrive® Insight. The letter is given in parentheses after the parameter name for each parameter in this table._

## 4.3 Failure Configuration

**Table 5: Failure Configuration Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong><sup>(1)</sup></th><th><strong>Selections</strong></th><th><strong>Default value</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="2">I/O Fault Mapping (A)</td><td>STO</td><td rowspan="2">STO</td><td rowspan="2">Mapping of fault instance to I/O.</td></tr>
<tr><td>First instance of SS1</td></tr>
</table>
</div>

_1) Parameters are identified with letters in the Safety configuration section in MyDrive® Insight. The letter is given in parentheses after the parameter name for each parameter in this table._

## 4.4 Safe Fieldbus

**Table 6: Safe Fieldbus Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong><sup>(1)</sup></th><th><strong>Selections</strong></th><th><strong>Default value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Safe Fieldbus Address (A)</td><td>1–65535</td><td>1</td><td>The address of the device in the safe fieldbus subsystem.</td></tr>
<tr><td>Safe Fieldbus Configuration (B)</td><td>FALSE/TRUE<br>(Checkbox Enabled not ticked/ticked).</td><td>FALSE<br>(Checkbox Enabled not ticked.)</td><td>Specifies if safe fieldbus is en-abled.</td></tr>
</table>
</div>

_1) Parameters are identified with letters in the Safety configuration section in MyDrive® Insight. The letter is given in parentheses after the parameter name for each parameter in this table._

## 4.5 Pairing Control Units and Power Units

###### Prerequisites:

Control units and power units must be paired to make the system fully functional. Pairing the units establishes safe internal communication between the units. The pairing may need to be done before starting parameterization. By default, the pairing of the units for new drives is done at the factory.

<span id="page-21"></span>

**NOTICE**

A factory reset also resets the pairing.

- After performing a factory reset, the control units and power units must be paired again to make the system fully functional.

The pairing is done in MyDrive® Insight.

   1. In MyDrive® Insight, navigate to _Setup & Service_ > _Functional safety_ > _Safety configuration_ > _System module pairing_ .

   2. Select _Pair all_ to pair a single unit or multiple units.

-ÜThe pairing view shows the control units and power units connected to a system module.

## 4.6 Safe Torque Off (STO)

The Safe Torque Off (STO) safety function allows the drive output to be disabled so that the drive cannot generate torque to the motor shaft.

STO corresponds to an uncontrolled stop in accordance with stop category 0 of IEC 60204-1. The events that can activate the STO function are:

- An external request.

- A violation of another safety function.

- A fault detected by the internal diagnostics.

**NOTICE**

The drive always initiates in a safe state, which is cleared automatically after the startup is completed.

- When parameter Restart Behavior for Release of STO is configured to require an acknowledgment, acknowledgment is required also when the device is powered up, and not only when a safety function has been disengaged.

**Table 7: STO Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong><sup>(1)</sup></th><th><strong>Selections</strong></th><th><strong>Default value</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="3">Activation Configuration (A)</td><td>De-energized (Function always on)</td><td rowspan="3">Safe Input (X33)</td><td rowspan="3">Specifies the safe digital input, which can be associated to the activation of the safety function.</td></tr>
<tr><td>Safe Input (X33)</td></tr>
<tr><td>Energized (Function always off)</td></tr>
<tr><td rowspan="3">Restart Behavior for Release of STO(B)</td><td>Direct restart</td><td rowspan="3">Direct restart</td><td rowspan="3">Specifies the restart behavior for STO.</td></tr>
<tr><td>Nonsafe Acknowledge required</td></tr>
<tr><td>Safe Acknowledge required</td></tr>
<tr><td rowspan="2">Digital Input Assignment for STO Restart Acknowledge (C)</td><td>Not selected</td><td rowspan="2">Not selected</td><td rowspan="2">Specifies the safe digital input, which can be associated to the STO restart acknowledgment.</td></tr>
<tr><td>Safe Input (X33)</td></tr>
<tr><td rowspan="2">Triggering Edge for STO Restart Acknowledge (D)</td><td>Rising edge</td><td rowspan="2">Rising edge</td><td rowspan="2">Specifies the change on the safe digital input, which is associ-ated to the STO restart acknowl-edgment.</td></tr>
<tr><td>Falling edge</td></tr>
</table>
</div>

_1) Parameters are identified with letters in the Safety configuration section in MyDrive® Insight. The letter is given in parentheses after the parameter name for each parameter in this table._

<span id="page-22"></span>

## 4.7 Safe Stop 1 Time-controlled (SS1-t)

Safe Stop 1 time-controlled (SS1-t) safety function triggers the deceleration to 0 speed in a controlled manner and activates the Safe Torque Off (STO) safety function after a specified time.

The features of the safety function are:

- The safety function Safe Stop 1 corresponds to a category 1 stop (controlled braking) in accordance with EN IEC 60204-1.

- The motor becomes torque-free and removes hazardous movements.

The SS1-t function operates with the time monitoring mode and activates the STO function when an application-specific time delay has passed.

It is possible to configure 2 separate SS1 function instances with individual parameter sets.

**NOTICE**

- Remember to configure parameters 7.4.1 Safe Stop 1 Response and 7.4.3 Safe Deceleration Ramp in parameter group 7.4 SS1 SS2.

- With the default settings for parameters in group 7.4 SS1 SS2, STO is activated after the timer Maximum time is expired without any ramping down of the motor when activating the SS1 function.

Parameters are identified with letters in the _Safety configuration_ section in MyDrive® Insight. The letter is given in parentheses after the parameter name for each parameter in <u>Table 8.</u>

**Table 8: SS1 Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Selections</strong></th><th><strong>Default value</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="4"><strong>SS1 Instance 1</strong></td></tr>
<tr><td rowspan="3">Activation Configuration (A)</td><td>De-energized (Function always on)</td><td rowspan="3">Energized (Function always on)</td><td rowspan="3">Specifies the safe digital input, which can be associated to the activation of the safety function.</td></tr>
<tr><td>Safe Input (X33)</td></tr>
<tr><td>Energized (Function always off)</td></tr>
<tr><td>Maximum Time (B)</td><td>2–3600000 ms</td><td>2 ms</td><td>The maximum time of the stop procedure.</td></tr>
<tr><td>Delay before Monitoring (C)<sup>(1)(1)</sup></td><td>1–60000 ms</td><td>1 ms</td><td>The time to ignore the decelera-tion after the activation of SS1.</td></tr>
<tr><td>Delay to Detect Limited State (D)<sup>(1)</sup></td><td>1–60000 ms</td><td>1 ms</td><td>The time the speed has to be within the limits before activat-ing the final state (early activa-tion).</td></tr>
<tr><td>Deceleration Limit (E)<sup>(1)</sup></td><td>1/500 Revolutions / (s*s)</td><td>0</td><td>The limit for the deceleration. a_SS1 = 0 means "No decelera-tion monitoring".</td></tr>
<tr><td>Limit for the Speed (F)<sup>(1)</sup></td><td>2^-16 Revolutions/s</td><td>1</td><td>The limit within the speed is ac-cepted as 0.</td></tr>
<tr><td colspan="4"><strong>SS1 Instance 2</strong></td></tr>
<tr><td rowspan="3">Activation Configuration (A)</td><td>De-energized (Function always on)</td><td rowspan="3">Energized (Function always off)</td><td rowspan="3">Specifies the safe digital input, which can be associated to the activation of the safety function.</td></tr>
<tr><td>Safe Input (X33)</td></tr>
<tr><td>Energized (Function always off)</td></tr>
</table>
</div>

<span id="page-23"></span>

**Table 8: SS1 Parameters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Selections</strong></th><th><strong>Default value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Maximum Time (B)</td><td>2–3600000 ms</td><td>2 ms</td><td>The maximum time of the stop procedure.</td></tr>
<tr><td>Delay before Monitoring (C)<sup>(1)</sup></td><td>1–60000 ms</td><td>1 ms</td><td>The time to ignore the decelera-tion after the activation of SS1.</td></tr>
<tr><td>Delay to Detect Limited State (D)<sup>(1)</sup></td><td>1–60000 ms</td><td>1 ms</td><td>The time the speed has to be within the limits before activat-ing the final state (early activa-tion).</td></tr>
<tr><td>Deceleration Limit (E)<sup>(1)</sup></td><td>1/500 Revolutions / (s*s)</td><td>0</td><td>The limit for the deceleration. a_SS1 = 0 means "No decelera-tion monitoring".</td></tr>
<tr><td>Limit for the Speed (F)<sup>(1)</sup></td><td>2^-16 Revolutions/s</td><td>1</td><td>The limit within the speed is ac-cepted as 0.</td></tr>
</table>
</div>

_1) Parameters C–F cannot be configured for SS1-t._

**CAUTION**

The SS1 delay function does not monitor the stopping of the drive. The time relevant for safety allows the drive to stop before Safe Torque Off is activated, and ensures that the system is stopped before Safe Torque Off is activated.

If a fault occurs, the drive does not come to a stop. It coasts after the time delay regardless of the speed of the drive.

Using SS1 delay may result in the motor still spinning when Safe Torque Off is activated.

l The risk analysis for the machine must indicate that this behavior can be tolerated.

- An interlock may be required.

## 4.8 Saving to Device

After configuring the safety parameters for the application, save them to the device.

1. In MyDrive® Insight, navigate to _Setup & Service_ > _Functional safety_ > _Safety configuration_ > _Save to device_ .

2. Click _Accept_ .

   -ÜThe parameters are verified and the status is updated from Ready to Verify.

## 4.9 Validating and Generating a Commissioning Report

A commissioning report can be generated using MyDrive® Insight. The commissioning report describes the values set for the safetyrelated parameters in the drive.

1. In MyDrive® Insight, go to _Device_ > _Setup & Service_ > _Functional safety_ > _Validate report_ .

2. Go to _Device_ > _Setup & Service_ > _Functional safety_ > _Commissioning Report_ to see the commissioning report.

   - Ü After commissioning all safety functions, click the download icon on the upper right corner to download the report as a PDF file. It is recommended to save a copy of the commissioning report to an external location.

3. Store the acceptance test reports in the logbook of the machine.

<span id="page-24"></span>

The report must include:

   - ¢ A description of the safety application.

   - ¢ A description and revisions of safety components that are used in the safety application.

   - ¢ A list of all safety functions that are used in the safety application.

   - ¢ A list of all safety-related parameters and their values. Listing parameters and values not related to safety is also recommended.

   - ¢ Documentation of startup activities, with references to failure reports and resolution of the failures.

   - ¢ The test results for each safety function, all safety parameter values including the CRC value of the safety configuration, dates of the tests, and confirmation by the test personnel.

4. Validate the commissioning report.

   - a. Check that the hardware and configuration information is correct and that the software versions of safety-related components and subsystems are correct.

   - b. Check that the information of the commissioned module matches the information in the commissioning plan and commissioning report.

IMPORTANT: After each change or maintenance to the system, new acceptance test reports must be stored in the logbook of the machine.

<span id="page-25"></span>
