# 8.9 Group 7 Functional Safety

## 8.9.1 Functional Safety Overview

**NOTICE**

Select and apply the components in the safety control system appropriately to achieve the required level of operational safety. Before integrating and using STO in an installation, carry out a thorough risk analysis on the installation to determine whether the STO functionality and safety levels are appropriate and sufficient.

This parameter group contains non-safety-related parameters. They are used to configure the behavior of the drive after a functional safety event (for example, STO). Refer to the _Functional Safety Operating Guide_ for more information.

## 8.9.2 Group 7.1 Status

#### P 7.1.1 Functional Safety Status Word

Shows the functional safety status word.

<span id="page-359"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|4024|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

## 8.9.3 Group 7.2 Basic Settings

#### P 7.2.1 Startup Acknowledge Input

Select the input for acknowledging a safe startup.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9922|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 7.2.2 I/O Failure Acknowledge Input

Select the input for acknowledging a safe I/O failure.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9921|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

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

|**Default Value:**|14 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9910|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|15|Warning|The drive issues a warning.|
|14|Fault|The drive issues a fault and coasts the motor.|

#### P 7.3.2 Safe Torque Off Output

Select an output for signaling the activation of Safe Torque Off.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9911|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 7.3.3 Safe Torque Off Acknowledge Input

Select the input for acknowledging Safe Torque Off.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9920|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## 8.9.6 Terminating STO and Resuming Normal Operation

1. Reapply the 24 V DC supply to safe inputs.

2. Give a reset signal (via fieldbus, digital I/0, or the control panel).

Set the STO function to restart automatically by setting the value of parameter 7.3.1 Safe Torque Off Response from the default value Fault (Manual reset) to the value Warning (Automatic reset). Automatic reset means that STO is terminated and normal operation is resumed when the 24 V DC is applied to STO inputs. No reset signal is required.

## 8.9.7 Group 7.4 SS1

#### P 7.4.1 Safe Stop 1 Response

Select the response if there is a Safe Stop 1 event (Only available with safety module).

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9901|**Unit:**|–|

![](../_img/p0360-20.png){width=701px}

<span id="page-361"></span>

|**Data Type:**<br>UINT|**Access Type:**|Read/Write|
|---|---|---|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The drive detects that Safe Stop is activated, but relies on external<br>action to stop. If no action is taken, a fault is generated.|
|1|Stop with Safe Ramp|The drive detects that Safe Stop is activated and ramps down<br>using the configured ramp. If unsuccessful, a fault is generated.|

#### P 7.4.3 Safe Deceleration Ramp

Set Deceleration Ramp if there is a Safe Stop event (Only available with safety module).

|**Default Value:**|0|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|9900|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
