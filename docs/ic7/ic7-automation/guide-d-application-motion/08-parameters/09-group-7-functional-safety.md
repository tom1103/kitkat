# 8.9 Group 7 Functional Safety

## 8.9.1 Functional Safety Overview

**NOTICE**

Select and apply the components in the safety control system appropriately to achieve the required level of operational safety. Before integrating and using STO in an installation, carry out a thorough risk analysis on the installation to determine whether the STO functionality and safety levels are appropriate and sufficient.

This parameter group contains non-safety-related parameters. They are used to configure the behavior of the drive after a functional safety event (for example, STO). Refer to the _Functional Safety Operating Guide_ for more information.

## 8.9.2 Group 7.1 Status

#### P 7.1.1 Functional Safety Status Word

Shows the functional safety status word.

<span id="page-359"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4024</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## 8.9.3 Group 7.2 Basic Settings

#### P 7.2.1 Startup Acknowledge Input

Select the input for acknowledging a safe startup.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9922</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 7.2.2 I/O Failure Acknowledge Input

Select the input for acknowledging a safe I/O failure.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9921</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## 8.9.4 Safe Torque Off (STO)

The Safe Torque Off (STO) function is a component in a safety control system. STO prevents the unit from generating the power required to rotate the motor. The iC7 drives are available with:

- Safe Torque Off (STO), as defined by EN IEC 61800-5-2.

- Stop category 0, as defined in EN 60204-1.

#### STO activation

The STO function is activated by removing the voltages at the STO inputs of the drive. By connecting the frequency converter to external safety devices providing a safe delay, an installation for a Safe Stop 1 can be obtained. External safety devices must fulfill the required Cat./PL or SIL when connected to STO inputs.

With default settings, the drive issues a fault, trips the unit, and coasts the motor to a stop when the STO function is activated. A manual restart is required to continue operation. Use the STO function to stop the drive when a safety function is required. In normal operating mode when STO is not required, use the standard stop function instead.

## 8.9.5 Group 7.3 STO

#### P 7.3.1 Safe Torque Off Response

Select the response and the restart behavior of the drive when safe torque off (STO) is activated. In all cases the motor is coasted and an unintended restart is prevented during the STO request.

<span id="page-360"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>14 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9910</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>15</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>14</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 7.3.2 Safe Torque Off Output

Select an output for signaling the activation of Safe Torque Off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9911</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 7.3.3 Safe Torque Off Acknowledge Input

Select the input for acknowledging Safe Torque Off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9920</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## 8.9.6 Terminating STO and Resuming Normal Operation

1. Reapply the 24 V DC supply to safe inputs.

2. Give a reset signal (via fieldbus, digital I/0, or the control panel).

Set the STO function to restart automatically by setting the value of parameter 7.3.1 Safe Torque Off Response from the default value Fault (Manual reset) to the value Warning (Automatic reset). Automatic reset means that STO is terminated and normal operation is resumed when the 24 V DC is applied to STO inputs. No reset signal is required.

## 8.9.7 Group 7.4 SS1

#### P 7.4.1 Safe Stop 1 Response

Select the response if there is a Safe Stop 1 event (Only available with safety module).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No response)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9901</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0360-20.png){width=701px}

<span id="page-361"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No response</td><td>The drive detects that Safe Stop is activated, but relies on external action to stop. If no action is taken, a fault is generated.</td></tr>
<tr><td>1</td><td>Stop with Safe Ramp</td><td>The drive detects that Safe Stop is activated and ramps down using the configured ramp. If unsuccessful, a fault is generated.</td></tr>
</table>
</div>

#### P 7.4.3 Safe Deceleration Ramp

Set Deceleration Ramp if there is a Safe Stop event (Only available with safety module).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9900</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
