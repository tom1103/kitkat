# 3 iC7 Functional Safety

## 3.1 Functional Safety Options

Functional safety option +BEF2 includes Safe Torque Off (STO) and Safe Stop 1 time-controlled (SS1-t) safety functions. Drives with +BEF2 also include an advanced safety unit, which enables configuring functional safety parameters using MyDrive® Insight.

## 3.2 Functional Safety System Description

An additional advanced safety unit is used to implement safety functions in accordance with the standard EN IEC 61800-5-2 in iC7 system modules with +BEF2.

The advanced safety unit handles the safe I/O and the monitoring of active safety functions. The advanced safety unit does not handle the controls of the drive. The drive can be controlled, for example, with the drive application, or the external process control system.

The advanced safety unit can be controlled with the digital I/Os and over safe fieldbus, where applicable.

<u>Figure 1 and Figure 2 describe the system architecture of drives with the functional safety units. Gray areas in the illustration indicate that</u> the component is related to functional safety. Dotted lines indicate internal black-channel communication and solid lines indicate optical fiber connections.

![](_img/p0012-09.png){width=548px}

![](_img/p0012-10.png){width=9px}

**Figure 1: iC7 Functional Safety System Architecture with a Single Power Unit and Safety Fieldbus**

<span id="page-13"></span>

![](_img/p0013-01.png){width=634px}

![](_img/p0013-02.png){width=8px}

**Figure 2: iC7 Functional Safety System Architecture with Parallel Power Units and Safety Fieldbus**

## 3.3 System Modules with Different Safety Functions

### 3.3.1 Overview

System modules with STO and SS1-t (+BEF2) provide the following safety functions:

- Safe Torque Off (STO).

- Safe Stop 1 time-controlled (SS1-t): the motor decelerates within a specified deceleration time. STO is activated at the end of a deceleration time.

Both safety functions are designed and approved suitable for the requirements of:

- Category 3 in EN ISO 13849-1

- Performance Level "e" in EN ISO 13849-1

- SIL 3 in IEC 61508, EN 61800-5-2, and UL 61800-5-2

The system modules are fitted with a dual-channel, galvanically isolated input, and an STO feedback signal for diagnostic purposes.

A safety function is active if 1 or both of the safety inputs are not connected to a +24 V signal. The drive is not able to go to the RUN state. For more information, see Table 23.

All control inputs and outputs are galvanically isolated from supply voltage (PELV) and other high-voltage terminals, unless otherwise specified.

### 3.3.2 Safe Torque Off (STO)

**NOTICE**

- Select and apply the components in the safety control system appropriately to achieve the required level of operational safety. Before integrating and using STO in an installation, carry out a thorough risk analysis on the installation to determine whether the STO functionality and safety levels are appropriate and sufficient.

The Safe Torque Off (STO) function is a component in a safety control system. STO prevents the unit from generating the power required to rotate the motor. If not otherwise stated or configured, STO is defined as a safe state.

<span id="page-14"></span>

The iC7 drives are available with:

- Safe Torque Off (STO), as defined by EN IEC 61800-5-2:2017

- Stop category 0, as defined in EN IEC 60204-1:2018.

The STO function is available for iC7 drives with functional safety plus code +BEF2. Specific hardware revisions are listed in the appendix of the functional safety certificate.

### 3.3.3 STO Activation

The STO function is activated by 1 of the following reasons:

- An external request.

- A violation of another safety function.

- A fault detected by the internal diagnostics.

The Safe Stop 1 (SS1-t) function activates the STO function when an application-specific time delay has passed (time monitoring).

Use the STO function to stop the drive in a situation where a safety function is required. In normal operating mode when STO is not required, use the standard stop function instead.

### 3.3.4 Configuring Restart and Acknowledgment Behavior

Safety functions can be set up to require an acknowledgment to safety-related events. These events include the power-up of the device, or the disengagement of a safety function.

The configuration options are:

- Direct restart: Transitioning to the operational state does not require any action.

- Nonsafe Acknowledge required: Acknowledgment through a selected non-safe input is required.

- Safe Acknowledge required: Acknowledgment through a selected safe input or safe fieldbus is required.

IMPORTANT: If the problem persists and the device stays in error mode, contact Danfoss.

**NOTICE**

The default prevention of unintended restart after STO deactivation does not fulfill a SIL 2 or SIL 3 requirement. This applies when configuring manual restart using the parameter 7.3.1 Safe Torque Off Response.

- If an unintended restart is critical to the installation, this has to be controlled by the use of STO, both after STO activation and at normal startup scenarios, for example, after normal power cycle.

- If STO acknowledgment is part of the safety function, the manual startup acknowledgment must be set by a general functional safety parameter. See <u>4.2 General Functional Safety Parameters for more information on parameter Manual startup</u> acknowledge.

<span id="page-15"></span>

**CAUTION**

The default restart behavior is set to manual (parameter 7.3.1 Safe Torque Off Response = Fault).

- As the drive always initiates in a safe state, acknowledgment of the release of the STO is required also after the device is powered up.

- This can be prevented by selecting automatic restart, which clears the safe state after the startup is completed (parameter 7.3.1 Safe Torque Off Response = Warning). Before switching to Automatic, ensure that the requirements of EN ISO 12100:2011 paragraph 6.3.3.2.5 are fulfilled. Alternatively, set the manual startup acknowledgment by using a general functional safety parameter. See 4.2 <u>General Functional Safety Parameters</u> for more information.

1. Remove the STO request.

Dependent on the configuration, this can be done by reapplying 24 V DC supply to the safe inputs or by removing the STO request via the safe fieldbus.

2. Give a reset signal via fieldbus, digital I/O, or the control panel.

Set the STO function to Warning by setting the value of parameter 7.3.1 Safe Torque Off Response from the default value Fault (manual reset) to Warning (automatic reset). Warning means that STO is terminated and normal operation is resumed, when the 24 V DC is applied to safe inputs. No reset signal is required.

### 3.3.5 Safety Input Properties

For flexible adaptation to the safety system, the safe inputs contain the following properties:

- **Galvanic isolation of terminals** : The functional safety I/O terminal blocks on the control board have separate, galvanically isolated inputs to allow, for example, interchanging of the polarities of the safe input terminals as shown in <u>Figure 11 and Figure 13.</u>

- **Test pulse filtering** : Several control modules test their safe outputs using Test Pulse Pattern (on/off tests) to identify faults due to either short- or cross-circuiting. When interconnecting the safe input of the drive with a safe output of the control module, the drive responds to the test signals. A signal change during a test pulse pattern is configured with parameter Stable Signal Time (range 1– 5000 ms). Test pulses of the length configured in parameter Stable Signal Time are ignored on the safe input lines. It is also possible to filter short pulses, which could lead to safety functions being activated incorrectly.

See <u>4.2 General Functional Safety Parameters for more information on parameter Stable Signal Time.</u>

**NOTICE**

- The stable signal time extends the safety function response time. The safety function is activated after the response time has expired.

l If the signal to the safety input is not stable, the drive responds with a fault.

<span id="page-16"></span>

![](_img/p0016-01.png){width=661px}

**Figure 3: Test Pulse Filtering**

- **Asynchronous input tolerance** : The input signals at the safe input terminals are not always synchronous. If the discrepancy between the 2 signals is longer than 500 ms, the drive indicates an I/O failure as described in Table 23. This feature does not delay the activation of the safety function.

![](_img/p0016-04.png){width=661px}

**Figure 4: Discrepancy Time**

### 3.3.6 STO Feedback

STO feedback is a single-channel feedback signal which can be used for status information. It can help to achieve better safety capability on system level, for example, in retrofit cases, where diagnostic feedback to the safety system is required.

**CAUTION**

The feedback signal is not designed to be a part of the safety function, and it does not have a Safety Integrity Level.

<span id="page-17"></span>

**Table 3: Instances of STO Feedback for Systems with Modular Control**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th><strong>Feedback state</strong><sup>(1)</sup></th><th><strong>Additional information</strong></th></tr>
<tr><td>Standard function</td><td>De-energized</td><td>The motor is running and no safety function is active. STO feedback is de-energized.</td></tr>
<tr><td>STO state is reached</td><td>Energized</td><td>STO is requested, and a safe state is reached.<br>STO state is reached and connection to all power units is established. STO output is de-energized.</td></tr>
<tr><td>Configuration needed</td><td>De-energized</td><td>Safe inputs must have a validated configuration to en-sure that all power units have reached a safe input state. The connected power units are a part of the configura-tion, and without a validated configuration, the safe in-put cannot assume to have a connection to all power units established.</td></tr>
<tr><td>Software update</td><td>De-energized</td><td>During software update, the state of the safe output is not reliable. STO output is de-energized.</td></tr>
<tr><td>Bootloader and startup</td><td>De-energized</td><td>The bootloader does not communicate and does not know the state of the STO output on the power units.<br>At startup, the communication is not yet established and the safe input card does not know the state of the safe output on the power units.</td></tr>
<tr><td>Internal failure</td><td>De-energized</td><td>Indicates a severe issue, for example, in the STO circuitry. It cannot be assumed that the Safety I/O knows that all STO outputs are de-energized.</td></tr>
<tr><td>Internal fatal failure</td><td>De-energized</td><td>Triggered when a fatal internal issue has occurred, for example, a CPU or RAM fault. The operation cannot be guaranteed, and it cannot be assumed that the safe out-puts can be de-energized.</td></tr>
</table>
</div>

_1)_ Energized _: STO_FB+_ ⇨ _STO_FB- circuit closed = current flow = logical "0" with low side driver configuration._ De-energized _: STO_FB+_ ⇨ _STO_FB- circuit open = no current flow = logical "1" with low side driver configuration._

![](_img/p0017-04.png){width=682px}

**Figure 5: STO Feedback Example with an External Safety Device for System Modules**

<span id="page-18"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>External safety device</td><td>B</td><td>Supply</td></tr>
</table>
</div>

It can also be used as a digital output for providing a status signal. In this case, the load could be a digital input of a PLC.

STO and STO feedback are activated when 1 or both safe input channels are de-energized.

In the example in <u>Figure 6, the STO feedback works similarly to a contactor.</u>

![](_img/p0018-05.png){width=682px}

**Figure 6: STO Feedback Example, STO Feedback as Contactor**

A External safety device

<span id="page-19"></span>
