# Step 5: iC7-HVACR Settings

## Run Permissive

Run permissive is a protection function that can trigger an external action upon a start, and it protects the motor from spinning until an additional condition is met. This feature can also be used for any actuated devices with a feedback signal. When run permissive is active, a message is shown on the status line on the control panel. The message indicates why the motor is not running.

A common use case is a fan application with a shutter, where run permissive helps ensure that a fan does not run against a closed shutter. Only upon feedback from the shutter - confirming that it is open - the drive is allowed to ramp up the speed. As an option, the drive can open and close the shutter using digital outputs or a relay. To control the shutter, run permissive must be enabled.

<span id="page-62"></span>

![](../../_img/p0062-01.png){width=682px}

**Figure 55: Run Permissive**

#### Prerequisites:

Digital input/output terminals are configured (see parameter group 9.5 Analog Inputs/Outputs).

Configuration steps:

1. Configure run permissive with the following parameters.

|**Index**|**Name**|**Default value**|**Impact**|
|---|---|---|---|
|5.2.11.1|Run Permissive En-|Disabled|Enables run permissive.|
||able|||
|5.2.11.2|Run Permissive In-|False|Run permissive digital input terminal selector, hosting the|
||put||feedback signal.|
|5.2.11.3|Run Permissive|None|Run permissive digital output terminal selector, controlling|
||Output||the actuator (optional).|

## Low Reference Monitor

The low reference monitor is an energy saving feature, which can prevent energizing the motor if the speed reference is 0 Hz or RPM. This feature detects if the drive is running at a speed lower than the specified limit. When a low reference is detected, the drive stops energizing the motor terminals.

There are several features that are affected by the low reference monitor. The following features deactivate the low reference monitor when they are active:

- No flow

- Power curve generation

- AMA

- Process controller auto tuning

<span id="page-63"></span>

- Jogging

- Reference freeze

- Fieldbus command reference freeze

- Motor rotation check

- Run permissive

![](../../_img/p0063-06.png){width=682px}

**Figure 56: Low Reference Monitor**

Configuration steps:

1. Configure the following parameter.

|**Index**|**Name**|**Impact**|
|---|---|---|
|5.8.4.20|Low Reference Limit|References below this limit are considered to be 0 and result in the drive|
|||coasting.|

## No-Flow Monitor

Spinning a pump while in a no-flow situation is a waste of energy and can damage the pump from excessive friction and heat. The drive uses 3 methods to detect a no-flow situation:

1. Boost detection.

2. Power detection.

3. Low-speed detection

One or more detection methods can be selected at the same time, and they run simultaneously to detect a no-flow situation. Power detection requires that a power curve is configured first.

#### Configuration steps:

1. Configure the following parameter.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.4.1|No-Flow Detection Mode|6062|Disabled|Select the methods of detecting a no-flow sit-<br>uation.|

<span id="page-64"></span>

## Boost Detection

The boost detection function requires the drive to operate in process closed-loop mode. This function boosts the setpoint for a short time, and the overpressure provokes a slowdown of the speed of the drive, which helps in determining if there is flow in the system or not. By requiring only the configuration of the aggressiveness and frequency of the setpoint boost, this function works independently of pump and drive characteristics.

#### Prerequisites:

- The system is configured in closed loop.

- Feedback, setpoint, and process controller PID are configured.

![](../../_img/p0064-06.png){width=682px}

**Figure 57: Boost Detection Method**

Configuration steps:

1. Configure the following parameters.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.4.3|No-Flow Speed Limit|6002|0.0 RPM/Hz|Set the minimum speed at which a no-flow<br>response is triggered. This value should<br>be the minimum pump speed. Also see<br>5.31.1.4.5 No-Flow Delay.|
|5.31.1.4.4|Detection Time|6003|60 s|Set the time that the speed must be stable<br>before a boost is issued. Reduce the value to<br>have more frequent boosts, or increase the<br>value to have less frequent boosts. More fre-<br>quent boosts mean more disturbances in the<br>pressure.|
|5.31.1.4.5|No-Flow Delay|6004|5 s|Set the time that the speed must stay below<br>5.21.1.4.3 No-Flow Speed Limitto trigger a<br>no-flow response.|

<span id="page-65"></span>

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.4.6|Setpoint Percent Boost Value|6007|5%|Set the level of boost that is applied to the<br>reference or setpoint. A value that is too low<br>does not trigger a sufficient slowdown in<br>speed. A value that is too high causes a no-<br>ticeable overpressure in the system.|
|5.31.1.4.7|No-Flow Boost Timeout|6020|60 s|Set the maximum time that a boost can last.<br>This setting is needed to handle cases where<br>conditions change while boosting, and the<br>conditions to end the boost cannot be met.|

## Power Curve

The power curve represents the borderline between having flow and not having flow, defined by speed and power. By looking at the power consumption, the system determines if the pump uses energy to physically move water. The pump curve is unique for each drive-motor-pump combination. To calculate the power curve, the drive requires speed and power input on 2 points while the flow in the system is blocked. The 2 points must be measured at 50% and 85% of maximum speed in the system. Obtaining these 2 points is a manual process.

![](../../_img/p0065-04.png){width=682px}

**Figure 58: Power Curve**

Configuration steps:

1. The power curve can be configured either manually or automatically.

   - Manual configuration:

Two speed and power points are required: A low point (~50% of nominal speed) and a high point (~85% of nominal speed). Obtain the 2 power readings by reading the power from MyDrive® Insight or from the control panel while the drive is running at the low and high speed points, respectively. While reading the power, the flow in the system must be blocked. Read the power from parameter 4.1.25 Motor Shaft Power Filtered. Program the speed points into parameters 5.31.1.3.5 Low Speed Point and 5.31.1.3.6 High Speed Point.

To make the detection of no-flow easier, increase the 5.31.1.3.2 Correction Factor slightly.

|**Index**|**Name**|**Number**|**Default**<br>**value**|**Impact**|
|---|---|---|---|---|
|5.31.1.3.2|Correction Factor|6623|105%|Add a correction factor to the power curve.<br>An increased power curve makes detection<br>of no-flow easier.|
|5.31.1.3.3|Low Point Power|6620|0 kW|Define the power of the 1st speed/power<br>point.|

<span id="page-66"></span>

|**Index**|**Name**|**Number**|**Default**<br>**value**|**Impact**|
|---|---|---|---|---|
|5.31.1.3.4|High Point Power|6621|0 kW|Define the power of the 2nd speed/power<br>point.|
|5.31.1.3.5|Low Speed Point|6622|25 Hz|Define the speed of the 1st speed/power<br>point. This speed must be around 50% of the<br>nominal speed of the pump.|
|5.31.1.3.6|High Speed Point|6226|50 Hz|Define the speed of the 2nd speed/power<br>point. This speed must be around 85% of the<br>nominal speed of the pump.|

**–** Automatic configuration:

Alternatively, engage an automatic and guided process to acquire the power curve. The process is engaged with parameter 5.31.1.3.1 Guided Power Curve Generation.

The required steps are prompted by messages in MyDrive® Insight and the control panel, such as instructions to open and close the output valve to block or unblock the flow. The pump spins during this process.

The 2 speed/power points are automatically recorded in their respective parameters.

To make the detection of no-flow easier, increase the 5.31.1.3.2 Correction Factor slightly.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.3.1|Guided Power Curve Gen-|6077|Off|Enable a guided process to automatically|
||eration|||acquire the needed data for a power|
|||||curve.|
|5.31.1.3.2|Correction Factor|6623|105%|Add a correction factor to the power|
|||||curve. An increased power curve makes<br>detection of no-flow easier.|

## Power Detection

This feature works both in process closed loop and in open loop if an external controller controls the process. This principle requires a power curve.

#### Prerequisites:

A power curve must be configured, see <u>Power Curve.</u>

Configuration steps:

1. Apply a delay to the detection to determine how sensitive the detection must be. Configure the following parameter:

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.4.5|No-Flow Delay|6004|5 s|Set the time that the speed must stay below|
|||||5.21.1.4.3 No-Flow Speed Limitin order to<br>trigger a no-flow response.|

## Low-speed Detection

This feature works both in closed loop and in open loop process control, if an external controller controls the process. When overpressure provokes a slowdown in the speed of the drive, the 5.31.1.4.3 No-Flow Speed Limit is used in determining if there is flow in the system or not.

<span id="page-67"></span>

#### Configuration steps:

1. Configure the following parameters:

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.4.3|No-Flow Speed Limit|6002|0.0 RPM/Hz|Set the minimum speed at which a no-flow<br>response is triggered. This value should be<br>the minimum speed of the pump. See also<br>5.31.1.4.5 No-Flow Delay.|
|5.31.1.4.5|No-Flow Delay|6004|5 s|Set the time that the speed must stay below<br>5.31.1.4.3 No-Flow Speed Limitin order to<br>trigger a no-flow response.|

## No-flow Detection Consequences

This setting determines the response if a no-flow situation is detected. If no-flow is a desired situation, sleep mode is typically used. If it is not a desired situation, warnings or faults are used.

- Sleep mode: The drive enters an energy saving mode.

- Warning: The application keeps running but the drive issues a warning.

- Fault: The drive issues a fault and ramps to a stop.

#### Prerequisites:

A no-flow detection method is configured.

Configuration steps:

1. Configure the following parameter.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.4.2|No-Flow Response|6031|Sleep Mode|Select the response to a no-flow situation.|

## Sleep Mode

Sleep mode is a standby state of the drive, and is typically used together with no-flow detection. In sleep mode, the drive does not energize the motor. The drive is still in running state, but it enters an energy saving mode. The drive is still fulfilling its obligations, such as keeping the pressure within the programmed margins.

The condition for exiting sleep mode to normal running state is defined by the 5.31.1.6.4 Wake up Margin, when there is a drop in feedback in %. When the drive is operating in open loop, the exiting condition is defined by the 5.31.1.6.5 Wake up Reference.

To prevent systems from starting and stopping too frequently, a 5.31.1.6.2 Minimum Run Time and 5.31.1.6.3 Minimum Sleep Time can be configured.

#### Prerequisites:

The drive is configured to enter sleep mode as a consequence of no-flow detection.

Configuration steps:

1. These parameters are optional. Configure the required parameters.

<span id="page-68"></span>

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.6.2|Minimum Run Time|5041|5 s|Set the minimum time that must pass from a<br>wake-up until sleep mode can be triggered.|
|5.31.1.6.3|Minimum Sleep Time|5042|5 s|Set the minimum time that must pass from<br>entering sleep mode until a wake-up can be<br>triggered.|
|5.31.1.6.4|Wake up Margin|5043|10%|Set the deviation in feedback to the current<br>reference or setpoint that triggers a wake-up.|
|5.31.1.6.5|Wake up Reference|6199|0 Hz|Set the reference which triggers a wake-up.|

## Sleep Mode with Boost

Sleep mode with boost boosts the setpoint to create an overpressure just before entering sleep mode. The boost helps to extend the sleep time and reduce the number of wake-up occurrences. Boosting before going to sleep mode requires the drive to operate in closedloop process control.

#### Prerequisites:

- ¢ The system is operating in closed loop.

- ¢ The no-flow detection method is Power Detection or Low Speed Detection.

- ¢ The drive is configured to enter sleep mode after a pressure reference boost, as a consequence of a no-flow situation. Configuration steps:

   1. Configure the required parameter.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.4.8|Sleep Mode With Boost|6635|Disabled|Boosts the setpoint to create an overpressure<br>before going into sleep mode.|

## Dry-run Monitor

The dry-run monitor detects if the pump runs dry on the suction side, meaning that air enters the pump. When a pump runs dry, the pump loses its ability to move water, and the pressure and flow drop. This feature is recommended in applications where there is a risk of a pump running dry. The dry-run monitor works both in closed loop and in open loop with an external controller, though pressure feedback and pressure control are needed.

The dry-run monitor relies on the power curve (see <u>Power Curve). In addition to the power curve actions, the drive speeds up in an</u> attempt to maintain pressure. If no-flow is detected when speed is at maximum, the drive reports it as a dry-run condition.

#### Prerequisites:

The power curve is configured.

Configuration steps:

1. Configure the following parameters.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.5.1|Dry-Run|6625|Disable|Enable or disable the monitor.|
|5.31.1.5.2|Dry-Run Response|6626|Warning|Set the desired response when the dry-run<br>conditions are met.|
|5.31.1.5.3|Dry-Run Delay|6627|5 s.|Set the time for which the physical dry-run<br>conditions must be present before the re-<br>sponse is triggered.|

<span id="page-69"></span>

## End-of-curve Monitor

When a pump is operating far outside the highest efficiency point of the pump (at the far right of the pump curve), there is a risk of cavitation followed by increased wear or damage to the pump.

The end-of-curve monitor looks for instances when the pump is running at maximum speed while still not being able to fulfill the setpoint or reference given. The monitoring tolerance can be programmed. The tolerance also enables the feature to monitor for pipe bursts that make the drive unable to fulfill the setpoint or reference. This monitor relies on pressure feedback, and so it works in process closed loop only.

![](../../_img/p0069-04.png){width=682px}

**Figure 59: End-of-curve Monitor**

**Prerequisites:**

- The system is configured in closed loop.

- Feedback, setpoint, and PID are configured.

Configuration steps:

1. Enable the end-of-curve monitor with the parameter 5.31.1.7.1 End of Curve. The remaining steps are optional.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.1.7.1|End of Curve|6109|Disabled|Enable or disable the monitor.|
|5.31.1.7.2|End of Curve Response|6107|Warning|Set the desired response when the end-of-<br>curve conditions are met.|
|5.31.1.7.3|End of Curve Delay|6099|10 s.|Set the time for which the physical conditions<br>of end-of-curve must be present before the<br>response is triggered.|
|5.31.1.7.4|End of Curve Tolerance|6108|2%|The tolerance is a deviation in % of the feed-<br>back, compared to the reference or setpoint.<br>The tolerance is used to determine if the drive<br>reaches the setpoint or not.|

## Signal Converter

This feature converts an input signal of a sensor of one type to another. The converted signal can then be used as an input to the process controller feedback signal, or as a readout. This feature has 3 configurable converters that can run at the same time.

These are the available conversion methods:

- Pressure to flow via K-factor. Used to convert air pressure to flow in fan applications.

- Pressure to temperature via refrigeration tables. Used to convert pressure to temperature in compressor applications.

<span id="page-70"></span>

The output of each converter is available as readouts in parameter 5.35.1 Signal Converter Status.

![](../../_img/p0070-02.png){width=682px}

**Figure 60: Signal Converter**

#### Prerequisites:

The input terminals are configured to fit the physical characteristics of the connected sensor. See the parameters in menu index 9 I/O, for example 4–20 mA.

Configuration steps:

1. Configure the following parameters for each signal converter.

|**Index**|**Name**|**Impact**|
|---|---|---|
|5.35.*.1|Signal * Input Terminal|Set the input for the signal conversion.|
|5.35.*.2|Signal Converter * Min. Scaling|Set the minimum scaling value of the connected sensor,<br>meaning the minimum value of the sensor.|
|5.35.*.3|Signal Converter Max. Scaling|Set the maximum scaling value of the connected sensor,<br>meaning the maximum value of the sensor.|
|5.35.*.4|Signal Converter * Method|Select the conversion method for the signal converter.|

## K-factor Pressure to Flow

The converter is used in fan applications to convert the measured differential pressure over a fan into an airflow using a K-factor. The K- factor is provided as a datasheet or product label value from the fan manufacturer. Fan manufacturers have different ways to calculate the K-factor, and since the signal converter supports a wide range of fan manufacturers, the calculation formula is programmable.

|**Number**|**Manufacturer**|**Formula de**<br>**facturer**|**pending on the manu-**|**Input unit**|**Formula unit**|
|---|---|---|---|---|---|
|1|Ebm-Pabst, Ziehl-Abbeg, Ziehl, Nico-<br>tra|||pa|m<sup>3</sup>/h|
|2|Ziehl-Abbeg|||pa|m<sup>3</sup>/h|
|3|Danfoss, Gebhardt, Rosenberg,<br>Comefri, Nicotra-Gebhardt|||pa|m<sup>3</sup>/h|
|4|Fläkt Woods|||pa|m<sup>3</sup>/s|
|5|NOVENCO|||pa|m<sup>3</sup>/s|
|6|Greenheck|||cfm (ft<sup>3</sup>/min)|in.w.g|

#### Prerequisites:

<span id="page-71"></span>

K-factor Pressure to Flow is selected as the conversion method in 1 of the available signal converters.

Configuration steps:

1. Locate the K-factor of the fan from the datasheet or product label, and configure the following parameters.

|**Index**|**Name**|**Number**|**Impact**|
|---|---|---|---|
|5.35.5.1|Fan K-factor|6715|Specify the K-factor value to use for pressure to flow<br>conversions.|
|5.35.5.2|Fan K-factor Manufacturer|6719|Set the K-factor from the fan manufacturer<br>datasheet.|
|5.35.5.3|Air Density|6716|Set air density for pressure to flow conversions.|
|5.35.5.4|Signal Unit|6717|Specify the unit of the signal provided to the conver-<br>sion.|
|5.35.5.5|Flow Unit|6718|Specify the output unit of the flow conversion.|

Status signals are available for the control panel and Fieldbus readouts in the signal converter, see parameter group 5.13.

## Refrigeration Tables

Converting pressure to temperature is recommended rather than measuring the temperature directly. The signal converter offers a method to do the conversion using the characteristics of the used refrigerant. The signal converter database contains many predefined refrigerants. In addition, the signal converter can use custom refrigerants, represented in the following equation. A1, A2, and A3 are constants of the custom refrigeration.

#### Prerequisites:

Pressure to Temperature via Refrigerant Table is selected as a conversion method in one of the available signal converters.

Configuration steps:

1. Locate the refrigerant type of the compressor system and configure the following parameters.

|**Index**|**Name**|**Number**|**Impact**|
|---|---|---|---|
|5.35.6.1|Refrigerant|6351|Select the type of refrigerant, input desired values,<br>or selectCustom.|
|5.35.6.2|Temperature Unit|6350|Select the unit of temperature.|
|5.35.6.3|Signal Unit|6320|Specify the unit of the signal provided to the conver-<br>sion.|

2.

- If a custom refrigerant is desired, set 5.35.6.1 Refrigerant to Custom and also configure these parameters.

|**Index**|**Name**|**Number**|**Impact**|
|---|---|---|---|
|5.35.6.4|Refrigerant Const. A1|6352|Define a custom refrigeration constant.|
|5.35.6.5|Refrigerant Const. A2|6353|Define a custom refrigeration constant.|

## Valve Fault Detection

Valve fault detection monitors whether a valve actuator follows the commanded position. The drive continuously compares the selected setpoint signal and the selected feedback signal. When the deviation between these 2 signals exceeds the configured threshold, the drive registers a valve fault.

<span id="page-72"></span>

The feature requires analog feedback from the valve and only functions when both a setpoint signal and a feedback signal are configured.

The following are the main benefits of valve fault detection:

- It provides a clear indication of actuator, linkage, or signal problems during operation.

- It enables maintenance personnel to respond based on logged fault events.

- It supports a configurable drive reaction to the fault. The reactions are warning or controlled stop.

- It can show the detection status through a configurable digital output or fieldbus for alarm integration.

Select what the drive does when it confirms a valve fault with parameter 5.38.2 Valve Fault Response. There are 2 options:

- Warning: the drive keeps running and records a warning. Select this when keeping the process running matters more than reacting immediately, and maintenance follows up from the event history log.

- Fault, Ramp down to stop: the drive ramps the motor down to a stop, enters the fault state, and adds an entry to the event history log. Select this when running against a stuck valve could damage the process or equipment.

The drive shows the current state in parameter 5.38.6 Valve Fault Status and can route it to a digital output through 5.38.7 Valve Fault Output — for example, onto a fieldbus status word bit so a controller or building management system can read it.

#### Prerequisites:

- The drive controls the valve position on the selected analog output terminal, wired to the command input of the valve actuator.

- The valve position feedback is wired to the selected analog input terminal and scaled to the travel range of the valve.

- The selected analog output (setpoint) and analog input (feedback) terminals are free and correctly assigned in the drive configuration.

Configuration steps:

1. Configure the following parameters.

|**Index**|**Name**|**Number**|**Default Value**|**Impact**|
|---|---|---|---|---|
|5.38.1|Enable Valve Fault Detection|6640|Disabled|Start or stop valve monitoring.|
|5.38.2|Valve Fault Response|6647|Warning|Select the response level when a valve fault is<br>detected.|
|5.38.3|Detection Threshold|6641|5%|Set the threshold for detecting a valve fault.|
|5.38.4|Feedback Terminal|6643|-|Select the analog input terminal used for the<br>valve position feedback signal.|
|5.38.5|Setpoint Terminal|6644|-|Select the analog output terminal used for<br>the valve setpoint signal.|
|5.38.7|Valve Fault Output|6646|-|Select an output for indicating that a valve<br>fault is detected.|

#### Application example: HVAC chilled water loop, warning only

In this setup, maintaining system operation is more important than stopping the drive immediately, and maintenance personnel are notified through the event log or external alarm.

Configure the following parameters:

|**Index**|**Name**|**Number**|**Value**|**Impact**|
|---|---|---|---|---|
|5.38.1|Enable Valve Fault Detection|6640|Enabled|Start valve monitoring.|
|5.38.2|Valve Fault Response|6647|Warning|Drive keeps running after detection of a fault.|

<span id="page-73"></span>

|**Index**|**Name**|**Number**|**Value**|**Impact**|
|---|---|---|---|---|
|5.38.3|Detection Threshold|6641|5%|Set the allowed mismatch range.|
|5.38.4|Feedback Terminal|6643|Selected ana-|Reads the actual valve position.|
||||log input||
|5.38.5|Setpoint Terminal|6644|Selected ana-|Sends the desired valve position.|
||||log output||
|5.38.7|Valve Fault Output|6646|STW1 Bit 15|Reports the fault on fieldbus status word bit 15.|

Result: When the mismatch between setpoint and feedback persists for longer than the configured threshold, the drive records a valve fault warning and continues running. Status word bit 15 turns on so the controller or building management system is notified, and maintenance can investigate the fault based on the event history log.

## Auxiliary PID

## Configuring an Auxiliary PID

The drive offers 3 auxiliary PIDs. The PIDs can be configured to control external actuators, like valves or dampers. For example, in an air handling unit, an auxiliary PID could control the inflow of hot water into a radiator, and a temperature sensor could send feedback on the water or air temperature back to the PID.

A reference can be set through a fieldbus, a preset value, or via an analog input available in the drive, including options. Feedback can be provided through any analog input in the drive, including options, or alternatively via a fieldbus. A PID can be configured and tuned to match the responses of the system. The speed of the external actuator can limit the response time of the system.

![](../../_img/p0073-07.png){width=684px}

*Figure 61: Auxiliary PID Configuration*

**Figure 62: Possible PID References**

<span id="page-74"></span>

|**Index**|**Name**|**Impact**|
|---|---|---|
|5.34.x.2.4|Controller Input Max.|Set the maximum value used to normalize the controller ref-<br>erence and feedback signals.|
|5.34.x.2.5|Controller Input Min.|Set the minimum value used to normalize the controller ref-<br>erence and feedback signals.|
|5.34.x.2.6|Auxiliary PID Controller Unit|Specify the unit used for the auxiliary PID controller reference<br>and feedback values. Changing this parameter does not auto-<br>matically convert existing values.|
|5.34.x.2.7|Auxiliary PID Controller Type|Select the Auxiliary PID controller type. This selection deter-<br>mines the list of available units for the auxiliary PID controller.|
|5.34.x.3.1|Reference Source|Select the source of the reference.|
|5.34.x.3.2|Preset Reference|Set the value of the preset reference.|
|5.34.x.3.3|Analog Input Reference|Select the input or a predefined fixed value for the setpoint.|
|5.34.x.3.4|Analog Input Reference Max.|Set the maximum reference for the analog input. This para-<br>meter defines the upper limit of the scaling of the auxiliary<br>PID analog input reference.|
|5.34.x.3.5|Analog Input Reference Min.|Set the minimum reference for the analog input. This para-<br>meter defines the lower limit of the scaling of the auxiliary<br>PID analog input reference.|
|5.34.x.3.6|Reference Lowpass Filter Tc|Set the time constant of the reference filter. Setting it to 0 dis-<br>ables the filter. This parameter is useful if there are unstable<br>or fluctuating signals.|

2. Follow the following diagram to decide the type of the feedback and configure the parameters accordingly.

|Pulse inputs<br>Analog inputs|Analog input<br>feedback|Disabled<br>Analog feedback terminal<br>Fieldbus feedback|Feedback<br>type|Feedback<br>filter|AuxiliaryFeedback|e30bm020.11|
|---|---|---|---|---|---|---|

**Figure 63: Possible Feedback Routes**

|**Index**|**Name**|**Impact**|
|---|---|---|
|5.34.x.4.1|Feedback Type|Select the type of feedback.|
|5.34.x.4.2|Analog Input Feedback|Select the input or a predefined fixed value for the feedback.|
|5.34.x.4.3|Analog Input Feedback Max.|Set the maximum scaling value of the feedback. The setting<br>must match the characteristics of the attached sensor.|
|5.34.x.4.4|Analog Input Feedback Min.|Set the minimum scaling value of the feedback. The setting<br>must match the characteristics of the attached sensor.|
|5.34.x.4.6|Feedback Filter Tc|Set the time constant of the feedback filter.|

3. Configure the following parameters to tune the individual contribution of P, I, and D.

<span id="page-75"></span>

|**Index**|**Name**|**Impact**|
|---|---|---|
|5.34.x.5.1|Proportional Gain|Set the proportional gain of the PID controller.|
|5.34.x.5.2|Integral Time|Set the integral time of the PID controller (in seconds).|
|5.34.x.5.3|Derivative Time|Set the derivative time of the PID controller (in seconds). The<br>differentiator provides gain only when the error changes.<br>When set to 0, the derivative part is disabled.|
|5.34.x.5.4|Derivative Gain|Set a limit for the differentiator gain. Limiting the gain en-<br>sures a constant differentiator gain for fast changes.|
|5.34.x.5.5|PID Inverted|Invert the output of the PID controller (boolean).|

## PID Auto-tuning

The auxiliary PID controller can be auto-tuned by the system. When auto-tuning is started successfully, a progress bar appears. Press [ _OK_ ] to hide the progress bar. The auto-tuning continues to run in the background and sends a response when it is finished. The auto-tuning reference must match a realistic reference that the system runs at in normal operating conditions. When the auto-tuning is finished, it is disabled automatically.

#### Prerequisites:

The feedback signal must be configured and the auxiliary PID controller must be enabled.

Configuration steps:

1. Configure the following parameters.

|**Index**|**Name**|**Number**|**Impact**|
|---|---|---|---|
|5.34.4.1|Auxiliary PID Controller Auto Tun-<br>ing|6194|Enable the auto-tuning procedure of the selected<br>Auxiliary PID Controller.|
|5.34.4.2|Auto Tuning Reference|6195|Set the reference point where the auto-tuning is ex-<br>ecuted. Values are entered in process units.|
|5.34.4.3|Closed Loop Type|6196|Select the time constant "tau" of the system.<br>Set this parameter like this:<br>l<br><10 s. - FAST PRESSURE<br>l<br>10–30 s. - SLOW PRESSURE<br>l<br>30–600 s. - FAST TEMPERATURE<br>l<br>>600 s. - SLOW TEMPERATURE|

## Wet Bulb Temperature Reference and Dew Point

The wet bulb temperature reference is a function to help control the performance of a cooling tower application, ensuring optimal cooling and efficiency. The performance of the cooling tower is controlled by feedback and a reference:

- The feedback is the temperature of the coolant on the output side of the cooling tower.

- The reference is dynamic, and must be set from the wet bulb temperature reference, taking into account the outside weather (temperature and humidity), and an approach setpoint (an offset).

The drive receives data on temperature and humidity from an external weather station using analog or pulse inputs.

When the temperature and humidity settings are configured, the drive also calculates the dew point and shows it in the readout parameter 5.10.1.16 Dew Point.

<span id="page-76"></span>

###### Prerequisites:

- The drive is programmed in closed loop.

- Feedback from the coolant is configured.

Configuration steps:

1. Configure the humidity and temperature sensor: source and scaling.

|**Index**|**Name**|**Default value**|**Impact**|
|---|---|---|---|
|5.10.9.1|Relative Humidity<br>Analog Input|Off|The terminal of the humidity sensor.|
|5.10.9.2|Relative Humidity<br>Max. Scaling|100.0|The maximum scaling value of the humidity sensor at the<br>maximum input value.|
|5.10.9.3|Relative Humidity<br>Min. Scaling|0.0|The minimum scaling value of the humidity sensor at the<br>minimum input value.|
|5.10.9.4|Temperature Ana-<br>log Input|Off|The terminal of the humidity sensor.|
|5.10.9.5|Temperature Input<br>Max. Scaling|10.0|The maximum scaling value of the temperature measure-<br>ment.|
|5.10.9.6|Temperature Input<br>Min. Scaling|0.0|The minimum scaling value of the temperature measure-<br>ment.|
|5.10.9.7|Approach Setpoint|0.0|An offset to the calculated wet bulb temperature, computing<br>the final web bulb temperature reference.|

NOTE: Configure the physical properties of the analog inputs with parameter group 9.5 Analog Inputs/Outputs.

2. Configure the resulting wet bulb temperature reference as a reference input in the process reference. Assign it to the correct control place. For example, if advanced control is used, configure the following parameter:

|**Index**|**Name**|**Impact**|
|---|---|---|
|5.5.6.2.6|Adv. Process Reference<br>Source|Assign the wet bulb temperature reference to the advanced control place.|

#### Multi-pump Control

#### Multi-Pump Control Overview

Multi-pump control enables the efficient operation of pump systems with variable demand. The drive acts as a master controller in a multi-pump system, maintaining constant pressure while optimizing flow. The system consists of the following:

- One variable-speed pump (VSP), controlled by the frequency output of the drive

- 1–5 fixed-speed pumps (FSPs), controlled by relay or digital output terminals connected to contactors or soft starters

The system maintains constant pressure at the setpoint by first adjusting the VSP speed via the process controller. When the VSP reaches its operational limits, FSPs are staged or destaged to meet the demand while minimizing pressure surges and maintaining comfort.

Multi-pump control requires pressure feedback and only works in a closed loop system.

The main benefits of multi-pump control are:

- It maintains constant pressure with changing flow demands.

- It optimizes energy consumption.

<span id="page-77"></span>

- It equalizes wear across all pumps through intelligent prioritization.

- It minimizes pressure surges and dips in the system.

When the multi-pump control feature is active, a multi-pump control status readout screen is visible in the control panel. For more information, see <u>Multi-Pump Control Status.</u>

##### Staging control

The drive monitors pressure feedback continuously. When pressure drops below the setpoint minus the staging bandwidth for a configured delay time, an additional fixed-speed pump starts. When pressure rises above the setpoint plus the staging bandwidth, a fixed-speed pump stops.

Two staging modes are available:

- **Normal Mode:** Provides optimal pressure stability by monitoring feedback settling before resuming automatic control.

![](../../_img/p0077-08.png){width=661px}

The VSP ramps down, the 1st FSP starts, feedback is monitored, the 2nd FSP starts, and process control resumes after stabilization.

- **Rapid Staging Mode:** Offers a faster response by immediately resuming automatic control after the pump switch.

![](../../_img/p0077-11.png){width=661px}

The VSP ramps down, the FSP starts, and process control resumes immediately at the threshold speed.

The drive pre-adjusts the variable-speed pump speed during transitions to minimize pressure disturbances.

During startup, the drive does not stage pumps until the variable-speed pump reaches 90% of maximum speed. This prevents overstaging during initial system pressurization.

When a stop command is issued, fixed-speed pumps destage sequentially with stabilization delays between each, then the variablespeed pump ramps down. This provides a controlled shutdown with minimal pressure disturbance. A coast command stops all pumps immediately for emergency situations.

Pump prioritization and load distribution

<span id="page-78"></span>

The drive tracks running hours for each fixed-speed pump. When staging, the pump with the least running hours starts first. When destaging, the pump with the most running hours stops first. This automatic rotation equalizes wear across all pumps and extends the system lifetime.

##### Fixed-speed pump interlock

It is possible to take a fixed-speed pump out of service for maintenance by interlocking the pump. When a running pump is interlocked, it is destaged immediately.

##### Soft starters

When using soft starters, it is possible to configure a delay between the staging of the soft starter and when the drive ramps down. <u>Figure 64 shows the soft starter ramping up and the lead pump ramping down. Figure 65</u> shows the soft starter ramping down and the lead pump ramping up.

To enable the soft starter delay, configure parameter 5.31.2.2.3 Motor Start Type to Softstarter.

![](../../_img/p0078-07.png){width=682px}

*Figure 64: Soft Starter Ramping Up*

**Figure 65: Soft Starter Ramping Down**

##### Feature interaction

Multi-pump control coordinates with other pump protection features:

- **No-Flow Detection:** No-flow detection is disabled when fixed-speed pumps are running, because they alter flow characteristics. Staging is blocked during boost operations.

- **End-of-Curve:** The end-of-curve feature only activates when all configured fixed-speed pumps are running, as the variable-speed pump can only reach its true limit at maximum system capacity.

- **Power Curve Generation:** Power curve generation cannot run while fixed-speed pumps operate. All pumps must be stopped before initiating power curve generation.

- **Auto-tuning:** Staging is disabled during tuning processes to ensure accurate measurements.

<span id="page-79"></span>

#### Configuring Multi-Pump Control

###### Prerequisites:

- The parameter 5.4.2.16 Operation Mode must be set to Multi-Pump Control

- The process controller must be configured

###### Configuration steps:

1. Configure the following parameters.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.2.2.1|Maximum Number Of Fixed-<br>Speed Pumps|5325|5|Set the number of available pumps (1–5).|
|5.31.2.3.1–<br>5.31.2.3.5|Fixed Speed Pump 1–5 Termi-<br>nal|5320–5324|-|Assign each fixed-speed pump to a digital<br>output terminal.|
|5.31.2.3.6–<br>5.31.2.3.10|Fixed-Speed Pump 1–5 Inter-<br>lock|5335–5339|-|Select the input for locking and unlocking<br>each fixed-speed pump.<br>Locking a pump takes it out of service and<br>destages it immediately. Lock a pump during<br>maintenance.|
|5.31.2.4.2|Staging Bandwidth|5326|0.2|Configure the pressure deviation threshold.|
|5.31.2.4.4|Staging Delay|5327|15|Configure the time delay before staging a<br>fixed-speed pump.|
|5.31.2.4.5|Destaging Delay|5328|15|Configure the time delay before destaging a<br>fixed-speed pump.|
|5.31.2.4.9|Override Stabilization Time|5330|10|Configure the system stabilization period.|
|5.31.2.4.1|Staging Mode|5334|0|Select normal or rapid staging.|
|5.31.2.4.6|Staging Threshold|5333|0.9|Set the speed at which a fixed-speed pump is<br>staged.|
|5.31.2.4.7|Destaging Threshold|5332|0.5|Set the speed at which a fixed-speed pump is<br>destaged.|
|5.31.2.2.3|Motor Start Type|5363|0 (Direct On<br>Line)|Select the correct motor start type depending<br>on whether a soft starter is used or not.|

2. If necessary, configure the following optional parameters.

|**Index**|**Name**|**Number**|**Default value**|**Impact**|
|---|---|---|---|---|
|5.31.2.4.3|Fault Staging Bandwidth|5355|0.4|Optional: Configure the behavior of the drive<br>in fault conditions.|
|5.31.2.2.2|General Fault Response|5356|0 (Turn Off<br>Variable-Spee<br>d Pump)|Optional: Define the fault handling strategy.|

#### Multi-Pump Control Status

When multi-pump control is active, an additional status readout screen for multi-pump control is shown on the control panel between _Status Screen 1_ and _Status Screen 2_ . If the parameter 5.4.2.16 Operation Mode is set to something other than Multi-Pump Control, the multi-pump status screen is not visible.

<span id="page-80"></span>

There are 6 status parameters shown on the screen:

- Multi-Pump Control: Shows the status of the multi-pump controller. The status can be:

   - ¢ Off

   - ¢ Running

   - ¢ Staging

   - ¢ Destaging

   - ¢ Stopping

   - ¢ Running with fault

- Fixed-Speed Pump 1–5: Shows the status of the fixed-speed pumps 1–5. The status can be:

   - ¢ Running

   - ¢ Locked

   - ¢ Not configured

   - ¢ Off

#### Fire Mode

#### Introduction to Fire Mode

Fire mode is a function that forces the drive to keep running when a fire or similar emergency is detected. It overrides faults, stop commands, and interlocks so that critical equipment — such as smoke extraction fans, stairwell pressurization fans, or fire pumps — continue to operate regardless of drive conditions.

A common use case is a smoke extraction fan in a building. When the fire alarm panel gives a signal, fire mode forces the fan to run at a set speed. The drive suppresses any faults that would normally stop the motor. Only when the fire panel confirms that the situation is cleared does the drive return to normal operation. As an option, the drive can signal the activation to a building management system (BMS) or alarm panel using a digital output.

With the parameter Fault Suppression (5.37.2.2), fire mode can be set to override only non-drive-critical faults or all faults. If the parameter is set to Non Drive Critical Only, the drive suppresses minor faults but still trips on serious hardware faults. All Faults forces the drive to keep running no matter what, but if a drive-critical fault occurs during the event, the drive is permanently marked and the warranty is voided.

Fire mode can run in 2 modes:

- Speed Control: The drive runs at a fixed speed, analog-controlled speed, or fieldbus-controlled speed. Most installations use a single preset speed (for example, 45 Hz for an extraction fan).

- Process Control: The drive regulates a process value (for example, pressure or temperature) using a feedback sensor. This mode is used for applications like stairwell pressurization where maintaining a setpoint matters more than running at a fixed speed.

The speed reference, process setpoint, and feedback configuration are all separate from normal operation. Fire mode has its own dedicated settings in parameter groups G5.37.3-G5.37.5.

If the reference signal is lost during fire mode because of sensor failure or fieldbus dropout, for example, the drive can switch to a safe fallback speed or hold the last known speed.

When the fire alarm signal is removed, the drive returns to normal operation. A new start command is required before the motor runs again. If the warranty was voided during the event, a warning is shown on the control panel.

**CAUTION**

##### RISK OF VOIDED WARRANTY

If Fault Suppression (5.37.2.2) is set to All Faults and a drive-critical fault occurs during fire mode, the drive is permanently marked and the warranty is voided. This is visible in MyDrive® Insight and on the control panel.

<span id="page-81"></span>

#### Configuring Fire Mode

Configuring a Smoke Extraction Fan (Fixed Speed)

###### Prerequisites:

- DI3 is wired to the fire alarm panel output.

- DO2 is available for signaling to BMS.

A smoke extraction fan must run at 45 Hz whenever the fire alarm panel gives a signal on DI3.

1. Configure fire mode for the smoke extraction fan:

**Table 14: Smoke Extraction Fan Parameters**

|**Index**|**Name**|**Number**|**Value**|**Impact**|
|---|---|---|---|---|
|5.37.2.1|Enable Fire Mode|6811|Enabled|Enable fire mode.|
|5.37.2.4|Activation Input 1|6813|DI3|The fire alarm panel signal.|
|5.37.2.12|Operation Mode|4577|Speed Control|Run at a fixed speed.|
|5.37.3.1|Reference Source|6852|Preset Reference|Use a preset speed value.|
|5.37.3.9|Preset Speed 1|6834|45 Hz|Extraction fan speed.|
|5.37.2.7|Direction Limit|6857|Positive|Only allow forward rotation.|
|5.37.2.10|Ramp Accel. Time|6121|5 s|Time to reach 45 Hz.|
|5.37.2.2|Fault Suppression|4635|All Faults|Suppress all faults during a fire.|
|5.37.1.2|Fire Mode Active Output|6809|DO2|Signal to BMS|

-  When DI3 goes high, the fan ramps to 45 Hz in 5 s and suppresses all faults. When DI3 goes low, the fan stops and a new start command is required.

Configuring Stairwell Pressurization (Process Control)

###### Prerequisites:

- DI5 is wired to the fire alarm panel.

- Fieldbus Control Word (CTW) bit 12 is configured for Building Management System (BMS) confirmation.

- A pressure sensor (0–100 Pa) is wired to AI1.

A pressurization fan must maintain 50 Pa in the stairwell during a fire. A pressure sensor on AI1 measures the actual pressure. Both the fire panel (DI5) and the BMS (fieldbus CTW bit 12) must confirm the emergency before fire mode activates.

1. Configure fire mode for pressure regulation:

**Table 15: Pressure Regulation Parameters**

|**Index**|**Name**|**Number**|**Value**|**Impact**|
|---|---|---|---|---|
|5.37.2.1|Enable Fire Mode|6811|Enabled|Enable fire mode.|
|5.37.2.4|Activation Input 1|6813|DI5|The fire alarm panel signal.|
|5.37.2.5|Activation Input 2|6814|CTW bit 12|BMS confirmation.|
|5.37.2.6|Activation Logic|6816|AND|Both signals are required.|
|5.37.2.12|Operation Mode|4677|Process Control|Regulate pressure.|
|5.37.4.1|Reference Source|6827|Preset Reference|Use a preset setpoint.|
|5.37.4.11|Preset Process Ref. 1|6819|50|Target: 50 Pa.|

<span id="page-82"></span>

**Table 15: Pressure Regulation Parameters -** (continued)

|**Index**|**Name**|**Number**|**Value**|**Impact**|
|---|---|---|---|---|
|5.37.5.1|Feedback Mode|6871|FB1|Use 1 feedback sensor.|
|5.37.5.2|Feedback 1 Type|6872|Analog Input|Pressure sensor.|
|5.37.5.3|Feedback 1 Maximum<br>Scaling|6873|100|Sensor maximum value in Pa.|
|5.37.5.4|Feedback 1 Minimum<br>Scaling|6874|0|Sensor minimum value in Pa.|
|5.37.2.13|Reference Loss Response|5125|Fixed Speed|Fallback if the sensor fails.|
|5.37.2.14|Ref. Loss Response Fixed<br>Speed Reference|5124|40 Hz|Fallback speed.|
|5.37.2.10|Ramp Accel. Time|6121|3 s|Response time.|
|5.37.2.2|Fault Suppression|4635|All Faults|Suppress all faults.|

-  When both DI5 and CTW bit 12 are active, the drive regulates pressure in the stairwell to 50 Pa. If the pressure sensor fails, the drive switches to 40 Hz as a safe fallback.

#### Motor Connection Monitor While Stopped

This function monitors whether the motor is connected to the drive, even when the drive is stopped and in Drive Ready state.

The function is useful in applications where the motor is not running for long periods of time, but it is critical that the connection to the motor remains intact. This function is relevant in Fire Mode, or if there is a disconnect switch between the drive and motor.

The connection check takes less than 1 s, and in can be set to happen at a defined interval. If the monitor detects a disconnected motor, it issues a notification, and the response of the drive can be programmed.

NOTE: The monitor responds if 1 or more phases of the motor are disconnected.

NOTE: The motor terminals will be energized when using this function, even if the drive is stopped and in Drive Ready state.

###### Prerequisites:

The motor is configured. See <u>Step 3: Motor Settings.</u>

Configuration steps:

1. Configure the following parameters:

|**Index**|**Name**|**Impact**|
|---|---|---|
|4.6.2.1|Motor Check Detection|Enable the monitor.|
|4.6.2.2|Motor Check Interval|Set the checking interval.|
|4.6.2.3|Motor Check Response|Select the response of the drive to a disconnected motor:<br>warning or fault.|
