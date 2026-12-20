# Group 7 Functional Safety

## Functional Safety Overview

**NOTICE**

Select and apply the components in the safety control system appropriately to achieve the required level of operational safety. Before integrating and using STO in an installation, carry out a thorough risk analysis on the installation to determine whether the STO functionality and safety levels are appropriate and sufficient.

<span id="page-290"></span>

This parameter group contains non-safety-related parameters. They are used to configure the behavior of the drive after a functional safety event (for example, STO). Refer to the _iC7-Aqua and HVACR Functional Safety Operating Guide_ for more information.

## Group 7.1 Status

#### P 7.1.1 Functional Safety Status Word

Shows the functional safety status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|4024|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

## Safe Torque Off (STO)

The Safe Torque Off (STO) function is a component in a safety control system. STO prevents the unit from generating the power required to rotate the motor. The iC7 drives are available with:

- Safe Torque Off (STO), as defined by EN IEC 61800-5-2.

- Stop category 0, as defined in EN 60204-1.

#### STO activation

The STO function is activated by removing the voltages at the STO inputs of the drive. By connecting the frequency converter to external safety devices providing a safe delay, an installation for a Safe Stop 1 can be obtained. External safety devices must fulfill the required Cat./PL or SIL when connected to STO inputs.

With default settings, the drive issues a fault, trips the unit, and coasts the motor to a stop when the STO function is activated. A manual restart is required to continue operation. Use the STO function to stop the drive when a safety function is required. In normal operating mode when STO is not required, use the standard stop function instead.

## Group 7.3 STO

#### P 7.3.1 Safe Torque Off Response

Select the response and the restart behavior of the drive when safe torque off (STO) is activated. In all cases the motor is coasted and an unintended restart is prevented during the STO request.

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

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>9911|**Unit:**|–|

![](../_img/p0290-22.png){width=701px}

<span id="page-291"></span>

##### Data Type:

Read/Write

## Terminating STO and Resuming Normal Operation

1. Reapply the 24 V DC supply to safe inputs.

2. Give a reset signal (via fieldbus, digital I/0, or the control panel).

Set the STO function to restart automatically by setting the value of parameter 7.3.1 Safe Torque Off Response from the default value Fault (Manual reset) to the value Warning (Automatic reset). Automatic reset means that STO is terminated and normal operation is resumed when the 24 V DC is applied to STO inputs. No reset signal is required.
