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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.2.11.1</td><td>Run Permissive En-able</td><td>Disabled</td><td>Enables run permissive.</td></tr>
<tr><td>5.2.11.2</td><td>Run Permissive In-put</td><td>False</td><td>Run permissive digital input terminal selector, hosting the feedback signal.</td></tr>
<tr><td>5.2.11.3</td><td>Run Permissive Output</td><td>None</td><td>Run permissive digital output terminal selector, controlling the actuator (optional).</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.8.4.20</td><td>Low Reference Limit</td><td>References below this limit are considered to be 0 and result in the drive coasting.</td></tr>
</table>
</div>

## No-Flow Monitor

Spinning a pump while in a no-flow situation is a waste of energy and can damage the pump from excessive friction and heat. The drive uses 3 methods to detect a no-flow situation:

1. Boost detection.

2. Power detection.

3. Low-speed detection

One or more detection methods can be selected at the same time, and they run simultaneously to detect a no-flow situation. Power detection requires that a power curve is configured first.

#### Configuration steps:

1. Configure the following parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.4.1</td><td>No-Flow Detection Mode</td><td>6062</td><td>Disabled</td><td>Select the methods of detecting a no-flow sit-uation.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.4.3</td><td>No-Flow Speed Limit</td><td>6002</td><td>0.0 RPM/Hz</td><td>Set the minimum speed at which a no-flow response is triggered. This value should<br>be the minimum pump speed. Also see 5.31.1.4.5 No-Flow Delay.</td></tr>
<tr><td>5.31.1.4.4</td><td>Detection Time</td><td>6003</td><td>60 s</td><td>Set the time that the speed must be stable before a boost is issued. Reduce the value to have more frequent boosts, or increase the value to have less frequent boosts. More fre-quent boosts mean more disturbances in the pressure.</td></tr>
<tr><td>5.31.1.4.5</td><td>No-Flow Delay</td><td>6004</td><td>5 s</td><td>Set the time that the speed must stay below 5.21.1.4.3 No-Flow Speed Limit to trigger a no-flow response.</td></tr>
</table>
</div>

<span id="page-65"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.4.6</td><td>Setpoint Percent Boost Value</td><td>6007</td><td>5%</td><td>Set the level of boost that is applied to the reference or setpoint. A value that is too low does not trigger a sufficient slowdown in speed. A value that is too high causes a no-ticeable overpressure in the system.</td></tr>
<tr><td>5.31.1.4.7</td><td>No-Flow Boost Timeout</td><td>6020</td><td>60 s</td><td>Set the maximum time that a boost can last. This setting is needed to handle cases where conditions change while boosting, and the conditions to end the boost cannot be met.</td></tr>
</table>
</div>

## Power Curve

The power curve represents the borderline between having flow and not having flow, defined by speed and power. By looking at the power consumption, the system determines if the pump uses energy to physically move water. The pump curve is unique for each drive-motor-pump combination. To calculate the power curve, the drive requires speed and power input on 2 points while the flow in the system is blocked. The 2 points must be measured at 50% and 85% of maximum speed in the system. Obtaining these 2 points is a manual process.

![](../../_img/p0065-04.png){width=682px}

**Figure 58: Power Curve**

Configuration steps:

1. The power curve can be configured either manually or automatically.

   - Manual configuration:

Two speed and power points are required: A low point (~50% of nominal speed) and a high point (~85% of nominal speed). Obtain the 2 power readings by reading the power from MyDrive® Insight or from the control panel while the drive is running at the low and high speed points, respectively. While reading the power, the flow in the system must be blocked. Read the power from parameter 4.1.25 Motor Shaft Power Filtered. Program the speed points into parameters 5.31.1.3.5 Low Speed Point and 5.31.1.3.6 High Speed Point.

To make the detection of no-flow easier, increase the 5.31.1.3.2 Correction Factor slightly.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.3.2</td><td>Correction Factor</td><td>6623</td><td>105%</td><td>Add a correction factor to the power curve. An increased power curve makes detection of no-flow easier.</td></tr>
<tr><td>5.31.1.3.3</td><td>Low Point Power</td><td>6620</td><td>0 kW</td><td>Define the power of the 1st speed/power point.</td></tr>
</table>
</div>

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.3.4</td><td>High Point Power</td><td>6621</td><td>0 kW</td><td>Define the power of the 2nd speed/power point.</td></tr>
<tr><td>5.31.1.3.5</td><td>Low Speed Point</td><td>6622</td><td>25 Hz</td><td>Define the speed of the 1st speed/power point. This speed must be around 50% of the nominal speed of the pump.</td></tr>
<tr><td>5.31.1.3.6</td><td>High Speed Point</td><td>6226</td><td>50 Hz</td><td>Define the speed of the 2nd speed/power point. This speed must be around 85% of the nominal speed of the pump.</td></tr>
</table>
</div>

**–** Automatic configuration:

Alternatively, engage an automatic and guided process to acquire the power curve. The process is engaged with parameter 5.31.1.3.1 Guided Power Curve Generation.

The required steps are prompted by messages in MyDrive® Insight and the control panel, such as instructions to open and close the output valve to block or unblock the flow. The pump spins during this process.

The 2 speed/power points are automatically recorded in their respective parameters.

To make the detection of no-flow easier, increase the 5.31.1.3.2 Correction Factor slightly.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.3.1</td><td>Guided Power Curve Gen-eration</td><td>6077</td><td>Off</td><td>Enable a guided process to automatically acquire the needed data for a power curve.</td></tr>
<tr><td>5.31.1.3.2</td><td>Correction Factor</td><td>6623</td><td>105%</td><td>Add a correction factor to the power curve. An increased power curve makes detection of no-flow easier.</td></tr>
</table>
</div>

## Power Detection

This feature works both in process closed loop and in open loop if an external controller controls the process. This principle requires a power curve.

#### Prerequisites:

A power curve must be configured, see <u>Power Curve.</u>

Configuration steps:

1. Apply a delay to the detection to determine how sensitive the detection must be. Configure the following parameter:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.4.5</td><td>No-Flow Delay</td><td>6004</td><td>5 s</td><td>Set the time that the speed must stay below 5.21.1.4.3 No-Flow Speed Limit in order to trigger a no-flow response.</td></tr>
</table>
</div>

## Low-speed Detection

This feature works both in closed loop and in open loop process control, if an external controller controls the process. When overpressure provokes a slowdown in the speed of the drive, the 5.31.1.4.3 No-Flow Speed Limit is used in determining if there is flow in the system or not.

<span id="page-67"></span>

#### Configuration steps:

1. Configure the following parameters:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.4.3</td><td>No-Flow Speed Limit</td><td>6002</td><td>0.0 RPM/Hz</td><td>Set the minimum speed at which a no-flow response is triggered. This value should be the minimum speed of the pump. See also 5.31.1.4.5 No-Flow Delay.</td></tr>
<tr><td>5.31.1.4.5</td><td>No-Flow Delay</td><td>6004</td><td>5 s</td><td>Set the time that the speed must stay below 5.31.1.4.3 No-Flow Speed Limit in order to trigger a no-flow response.</td></tr>
</table>
</div>

## No-flow Detection Consequences

This setting determines the response if a no-flow situation is detected. If no-flow is a desired situation, sleep mode is typically used. If it is not a desired situation, warnings or faults are used.

- Sleep mode: The drive enters an energy saving mode.

- Warning: The application keeps running but the drive issues a warning.

- Fault: The drive issues a fault and ramps to a stop.

#### Prerequisites:

A no-flow detection method is configured.

Configuration steps:

1. Configure the following parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.4.2</td><td>No-Flow Response</td><td>6031</td><td>Sleep Mode</td><td>Select the response to a no-flow situation.</td></tr>
</table>
</div>

## Sleep Mode

Sleep mode is a standby state of the drive, and is typically used together with no-flow detection. In sleep mode, the drive does not energize the motor. The drive is still in running state, but it enters an energy saving mode. The drive is still fulfilling its obligations, such as keeping the pressure within the programmed margins.

The condition for exiting sleep mode to normal running state is defined by the 5.31.1.6.4 Wake up Margin, when there is a drop in feedback in %. When the drive is operating in open loop, the exiting condition is defined by the 5.31.1.6.5 Wake up Reference.

To prevent systems from starting and stopping too frequently, a 5.31.1.6.2 Minimum Run Time and 5.31.1.6.3 Minimum Sleep Time can be configured.

#### Prerequisites:

The drive is configured to enter sleep mode as a consequence of no-flow detection.

Configuration steps:

1. These parameters are optional. Configure the required parameters.

<span id="page-68"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.6.2</td><td>Minimum Run Time</td><td>5041</td><td>5 s</td><td>Set the minimum time that must pass from a wake-up until sleep mode can be triggered.</td></tr>
<tr><td>5.31.1.6.3</td><td>Minimum Sleep Time</td><td>5042</td><td>5 s</td><td>Set the minimum time that must pass from entering sleep mode until a wake-up can be triggered.</td></tr>
<tr><td>5.31.1.6.4</td><td>Wake up Margin</td><td>5043</td><td>10%</td><td>Set the deviation in feedback to the current reference or setpoint that triggers a wake-up.</td></tr>
<tr><td>5.31.1.6.5</td><td>Wake up Reference</td><td>6199</td><td>0 Hz</td><td>Set the reference which triggers a wake-up.</td></tr>
</table>
</div>

## Sleep Mode with Boost

Sleep mode with boost boosts the setpoint to create an overpressure just before entering sleep mode. The boost helps to extend the sleep time and reduce the number of wake-up occurrences. Boosting before going to sleep mode requires the drive to operate in closedloop process control.

#### Prerequisites:

- ¢ The system is operating in closed loop.

- ¢ The no-flow detection method is Power Detection or Low Speed Detection.

- ¢ The drive is configured to enter sleep mode after a pressure reference boost, as a consequence of a no-flow situation. Configuration steps:

   1. Configure the required parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.4.8</td><td>Sleep Mode With Boost</td><td>6635</td><td>Disabled</td><td>Boosts the setpoint to create an overpressure before going into sleep mode.</td></tr>
</table>
</div>

## Dry-run Monitor

The dry-run monitor detects if the pump runs dry on the suction side, meaning that air enters the pump. When a pump runs dry, the pump loses its ability to move water, and the pressure and flow drop. This feature is recommended in applications where there is a risk of a pump running dry. The dry-run monitor works both in closed loop and in open loop with an external controller, though pressure feedback and pressure control are needed.

The dry-run monitor relies on the power curve (see <u>Power Curve). In addition to the power curve actions, the drive speeds up in an</u> attempt to maintain pressure. If no-flow is detected when speed is at maximum, the drive reports it as a dry-run condition.

#### Prerequisites:

The power curve is configured.

Configuration steps:

1. Configure the following parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.5.1</td><td>Dry-Run</td><td>6625</td><td>Disable</td><td>Enable or disable the monitor.</td></tr>
<tr><td>5.31.1.5.2</td><td>Dry-Run Response</td><td>6626</td><td>Warning</td><td>Set the desired response when the dry-run conditions are met.</td></tr>
<tr><td>5.31.1.5.3</td><td>Dry-Run Delay</td><td>6627</td><td>5 s.</td><td>Set the time for which the physical dry-run conditions must be present before the re-sponse is triggered.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.1.7.1</td><td>End of Curve</td><td>6109</td><td>Disabled</td><td>Enable or disable the monitor.</td></tr>
<tr><td>5.31.1.7.2</td><td>End of Curve Response</td><td>6107</td><td>Warning</td><td>Set the desired response when the end-of-curve conditions are met.</td></tr>
<tr><td>5.31.1.7.3</td><td>End of Curve Delay</td><td>6099</td><td>10 s.</td><td>Set the time for which the physical conditions of end-of-curve must be present before the response is triggered.</td></tr>
<tr><td>5.31.1.7.4</td><td>End of Curve Tolerance</td><td>6108</td><td>2%</td><td>The tolerance is a deviation in % of the feed-back, compared to the reference or setpoint. The tolerance is used to determine if the drive reaches the setpoint or not.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.35.*.1</td><td>Signal * Input Terminal</td><td>Set the input for the signal conversion.</td></tr>
<tr><td>5.35.*.2</td><td>Signal Converter * Min. Scaling</td><td>Set the minimum scaling value of the connected sensor, meaning the minimum value of the sensor.</td></tr>
<tr><td>5.35.*.3</td><td>Signal Converter Max. Scaling</td><td>Set the maximum scaling value of the connected sensor, meaning the maximum value of the sensor.</td></tr>
<tr><td>5.35.*.4</td><td>Signal Converter * Method</td><td>Select the conversion method for the signal converter.</td></tr>
</table>
</div>

## K-factor Pressure to Flow

The converter is used in fan applications to convert the measured differential pressure over a fan into an airflow using a K-factor. The K- factor is provided as a datasheet or product label value from the fan manufacturer. Fan manufacturers have different ways to calculate the K-factor, and since the signal converter supports a wide range of fan manufacturers, the calculation formula is programmable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Manufacturer</strong></th><th><strong>Formula depending on the manu-facturer</strong></th><th><strong>Input unit</strong></th><th><strong>Formula unit</strong></th></tr>
<tr><td>1</td><td>Ebm-Pabst, Ziehl-Abbeg, Ziehl, Nico-tra</td><td></td><td>pa</td><td>m<sup>3</sup>/h</td></tr>
<tr><td>2</td><td>Ziehl-Abbeg</td><td></td><td>pa</td><td>m<sup>3</sup>/h</td></tr>
<tr><td>3</td><td>Danfoss, Gebhardt, Rosenberg, Comefri, Nicotra-Gebhardt</td><td></td><td>pa</td><td>m<sup>3</sup>/h</td></tr>
<tr><td>4</td><td>Fläkt Woods</td><td></td><td>pa</td><td>m<sup>3</sup>/s</td></tr>
<tr><td>5</td><td>NOVENCO</td><td></td><td>pa</td><td>m<sup>3</sup>/s</td></tr>
<tr><td>6</td><td>Greenheck</td><td></td><td>cfm (ft<sup>3</sup>/min)</td><td>in.w.g</td></tr>
</table>
</div>

#### Prerequisites:

<span id="page-71"></span>

K-factor Pressure to Flow is selected as the conversion method in 1 of the available signal converters.

Configuration steps:

1. Locate the K-factor of the fan from the datasheet or product label, and configure the following parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.35.5.1</td><td>Fan K-factor</td><td>6715</td><td>Specify the K-factor value to use for pressure to flow conversions.</td></tr>
<tr><td>5.35.5.2</td><td>Fan K-factor Manufacturer</td><td>6719</td><td>Set the K-factor from the fan manufacturer datasheet.</td></tr>
<tr><td>5.35.5.3</td><td>Air Density</td><td>6716</td><td>Set air density for pressure to flow conversions.</td></tr>
<tr><td>5.35.5.4</td><td>Signal Unit</td><td>6717</td><td>Specify the unit of the signal provided to the conver-sion.</td></tr>
<tr><td>5.35.5.5</td><td>Flow Unit</td><td>6718</td><td>Specify the output unit of the flow conversion.</td></tr>
</table>
</div>

Status signals are available for the control panel and Fieldbus readouts in the signal converter, see parameter group 5.13.

## Refrigeration Tables

Converting pressure to temperature is recommended rather than measuring the temperature directly. The signal converter offers a method to do the conversion using the characteristics of the used refrigerant. The signal converter database contains many predefined refrigerants. In addition, the signal converter can use custom refrigerants, represented in the following equation. A1, A2, and A3 are constants of the custom refrigeration.

#### Prerequisites:

Pressure to Temperature via Refrigerant Table is selected as a conversion method in one of the available signal converters.

Configuration steps:

1. Locate the refrigerant type of the compressor system and configure the following parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.35.6.1</td><td>Refrigerant</td><td>6351</td><td>Select the type of refrigerant, input desired values, or select Custom.</td></tr>
<tr><td>5.35.6.2</td><td>Temperature Unit</td><td>6350</td><td>Select the unit of temperature.</td></tr>
<tr><td>5.35.6.3</td><td>Signal Unit</td><td>6320</td><td>Specify the unit of the signal provided to the conver-sion.</td></tr>
</table>
</div>

2.

- If a custom refrigerant is desired, set 5.35.6.1 Refrigerant to Custom and also configure these parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.35.6.4</td><td>Refrigerant Const. A1</td><td>6352</td><td>Define a custom refrigeration constant.</td></tr>
<tr><td>5.35.6.5</td><td>Refrigerant Const. A2</td><td>6353</td><td>Define a custom refrigeration constant.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default Value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.38.1</td><td>Enable Valve Fault Detection</td><td>6640</td><td>Disabled</td><td>Start or stop valve monitoring.</td></tr>
<tr><td>5.38.2</td><td>Valve Fault Response</td><td>6647</td><td>Warning</td><td>Select the response level when a valve fault is detected.</td></tr>
<tr><td>5.38.3</td><td>Detection Threshold</td><td>6641</td><td>5%</td><td>Set the threshold for detecting a valve fault.</td></tr>
<tr><td>5.38.4</td><td>Feedback Terminal</td><td>6643</td><td>-</td><td>Select the analog input terminal used for the valve position feedback signal.</td></tr>
<tr><td>5.38.5</td><td>Setpoint Terminal</td><td>6644</td><td>-</td><td>Select the analog output terminal used for the valve setpoint signal.</td></tr>
<tr><td>5.38.7</td><td>Valve Fault Output</td><td>6646</td><td>-</td><td>Select an output for indicating that a valve fault is detected.</td></tr>
</table>
</div>

#### Application example: HVAC chilled water loop, warning only

In this setup, maintaining system operation is more important than stopping the drive immediately, and maintenance personnel are notified through the event log or external alarm.

Configure the following parameters:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.38.1</td><td>Enable Valve Fault Detection</td><td>6640</td><td>Enabled</td><td>Start valve monitoring.</td></tr>
<tr><td>5.38.2</td><td>Valve Fault Response</td><td>6647</td><td>Warning</td><td>Drive keeps running after detection of a fault.</td></tr>
</table>
</div>

<span id="page-73"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.38.3</td><td>Detection Threshold</td><td>6641</td><td>5%</td><td>Set the allowed mismatch range.</td></tr>
<tr><td>5.38.4</td><td>Feedback Terminal</td><td>6643</td><td>Selected ana-log input</td><td>Reads the actual valve position.</td></tr>
<tr><td>5.38.5</td><td>Setpoint Terminal</td><td>6644</td><td>Selected ana-log output</td><td>Sends the desired valve position.</td></tr>
<tr><td>5.38.7</td><td>Valve Fault Output</td><td>6646</td><td>STW1 Bit 15</td><td>Reports the fault on fieldbus status word bit 15.</td></tr>
</table>
</div>

Result: When the mismatch between setpoint and feedback persists for longer than the configured threshold, the drive records a valve fault warning and continues running. Status word bit 15 turns on so the controller or building management system is notified, and maintenance can investigate the fault based on the event history log.

## Auxiliary PID

## Configuring an Auxiliary PID

The drive offers 3 auxiliary PIDs. The PIDs can be configured to control external actuators, like valves or dampers. For example, in an air handling unit, an auxiliary PID could control the inflow of hot water into a radiator, and a temperature sensor could send feedback on the water or air temperature back to the PID.

A reference can be set through a fieldbus, a preset value, or via an analog input available in the drive, including options. Feedback can be provided through any analog input in the drive, including options, or alternatively via a fieldbus. A PID can be configured and tuned to match the responses of the system. The speed of the external actuator can limit the response time of the system.

![](../../_img/p0073-07.png){width=684px}

*Figure 61: Auxiliary PID Configuration*

**Figure 62: Possible PID References**

<span id="page-74"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.34.x.2.4</td><td>Controller Input Max.</td><td>Set the maximum value used to normalize the controller ref-erence and feedback signals.</td></tr>
<tr><td>5.34.x.2.5</td><td>Controller Input Min.</td><td>Set the minimum value used to normalize the controller ref-erence and feedback signals.</td></tr>
<tr><td>5.34.x.2.6</td><td>Auxiliary PID Controller Unit</td><td>Specify the unit used for the auxiliary PID controller reference and feedback values. Changing this parameter does not auto-matically convert existing values.</td></tr>
<tr><td>5.34.x.2.7</td><td>Auxiliary PID Controller Type</td><td>Select the Auxiliary PID controller type. This selection deter-mines the list of available units for the auxiliary PID controller.</td></tr>
<tr><td>5.34.x.3.1</td><td>Reference Source</td><td>Select the source of the reference.</td></tr>
<tr><td>5.34.x.3.2</td><td>Preset Reference</td><td>Set the value of the preset reference.</td></tr>
<tr><td>5.34.x.3.3</td><td>Analog Input Reference</td><td>Select the input or a predefined fixed value for the setpoint.</td></tr>
<tr><td>5.34.x.3.4</td><td>Analog Input Reference Max.</td><td>Set the maximum reference for the analog input. This para-meter defines the upper limit of the scaling of the auxiliary PID analog input reference.</td></tr>
<tr><td>5.34.x.3.5</td><td>Analog Input Reference Min.</td><td>Set the minimum reference for the analog input. This para-meter defines the lower limit of the scaling of the auxiliary PID analog input reference.</td></tr>
<tr><td>5.34.x.3.6</td><td>Reference Lowpass Filter Tc</td><td>Set the time constant of the reference filter. Setting it to 0 dis-ables the filter. This parameter is useful if there are unstable or fluctuating signals.</td></tr>
</table>
</div>

2. Follow the following diagram to decide the type of the feedback and configure the parameters accordingly.

|Pulse inputs<br>Analog inputs|Analog input<br>feedback|Disabled<br>Analog feedback terminal<br>Fieldbus feedback|Feedback<br>type|Feedback<br>filter|AuxiliaryFeedback|e30bm020.11|
|---|---|---|---|---|---|---|

**Figure 63: Possible Feedback Routes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.34.x.4.1</td><td>Feedback Type</td><td>Select the type of feedback.</td></tr>
<tr><td>5.34.x.4.2</td><td>Analog Input Feedback</td><td>Select the input or a predefined fixed value for the feedback.</td></tr>
<tr><td>5.34.x.4.3</td><td>Analog Input Feedback Max.</td><td>Set the maximum scaling value of the feedback. The setting must match the characteristics of the attached sensor.</td></tr>
<tr><td>5.34.x.4.4</td><td>Analog Input Feedback Min.</td><td>Set the minimum scaling value of the feedback. The setting must match the characteristics of the attached sensor.</td></tr>
<tr><td>5.34.x.4.6</td><td>Feedback Filter Tc</td><td>Set the time constant of the feedback filter.</td></tr>
</table>
</div>

3. Configure the following parameters to tune the individual contribution of P, I, and D.

<span id="page-75"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.34.x.5.1</td><td>Proportional Gain</td><td>Set the proportional gain of the PID controller.</td></tr>
<tr><td>5.34.x.5.2</td><td>Integral Time</td><td>Set the integral time of the PID controller (in seconds).</td></tr>
<tr><td>5.34.x.5.3</td><td>Derivative Time</td><td>Set the derivative time of the PID controller (in seconds). The differentiator provides gain only when the error changes. When set to 0, the derivative part is disabled.</td></tr>
<tr><td>5.34.x.5.4</td><td>Derivative Gain</td><td>Set a limit for the differentiator gain. Limiting the gain en-sures a constant differentiator gain for fast changes.</td></tr>
<tr><td>5.34.x.5.5</td><td>PID Inverted</td><td>Invert the output of the PID controller (boolean).</td></tr>
</table>
</div>

## PID Auto-tuning

The auxiliary PID controller can be auto-tuned by the system. When auto-tuning is started successfully, a progress bar appears. Press [ _OK_ ] to hide the progress bar. The auto-tuning continues to run in the background and sends a response when it is finished. The auto-tuning reference must match a realistic reference that the system runs at in normal operating conditions. When the auto-tuning is finished, it is disabled automatically.

#### Prerequisites:

The feedback signal must be configured and the auxiliary PID controller must be enabled.

Configuration steps:

1. Configure the following parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.34.4.1</td><td>Auxiliary PID Controller Auto Tun-ing</td><td>6194</td><td>Enable the auto-tuning procedure of the selected Auxiliary PID Controller.</td></tr>
<tr><td>5.34.4.2</td><td>Auto Tuning Reference</td><td>6195</td><td>Set the reference point where the auto-tuning is ex-ecuted. Values are entered in process units.</td></tr>
<tr><td>5.34.4.3</td><td>Closed Loop Type</td><td>6196</td><td>Select the time constant "tau" of the system.<br>Set this parameter like this:<br>• &lt;10 s. - FAST PRESSURE<br>• 10–30 s. - SLOW PRESSURE<br>• 30–600 s. - FAST TEMPERATURE<br>• &gt;600 s. - SLOW TEMPERATURE</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.10.9.1</td><td>Relative Humidity Analog Input</td><td>Off</td><td>The terminal of the humidity sensor.</td></tr>
<tr><td>5.10.9.2</td><td>Relative Humidity Max. Scaling</td><td>100.0</td><td>The maximum scaling value of the humidity sensor at the maximum input value.</td></tr>
<tr><td>5.10.9.3</td><td>Relative Humidity Min. Scaling</td><td>0.0</td><td>The minimum scaling value of the humidity sensor at the minimum input value.</td></tr>
<tr><td>5.10.9.4</td><td>Temperature Ana-log Input</td><td>Off</td><td>The terminal of the humidity sensor.</td></tr>
<tr><td>5.10.9.5</td><td>Temperature Input Max. Scaling</td><td>10.0</td><td>The maximum scaling value of the temperature measure-ment.</td></tr>
<tr><td>5.10.9.6</td><td>Temperature Input Min. Scaling</td><td>0.0</td><td>The minimum scaling value of the temperature measure-ment.</td></tr>
<tr><td>5.10.9.7</td><td>Approach Setpoint</td><td>0.0</td><td>An offset to the calculated wet bulb temperature, computing the final web bulb temperature reference.</td></tr>
</table>
</div>

NOTE: Configure the physical properties of the analog inputs with parameter group 9.5 Analog Inputs/Outputs.

2. Configure the resulting wet bulb temperature reference as a reference input in the process reference. Assign it to the correct control place. For example, if advanced control is used, configure the following parameter:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.5.6.2.6</td><td>Adv. Process Reference Source</td><td>Assign the wet bulb temperature reference to the advanced control place.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.2.2.1</td><td>Maximum Number Of Fixed-Speed Pumps</td><td>5325</td><td>5</td><td>Set the number of available pumps (1–5).</td></tr>
<tr><td>5.31.2.3.1– 5.31.2.3.5</td><td>Fixed Speed Pump 1–5 Termi-nal</td><td>5320–5324</td><td>-</td><td>Assign each fixed-speed pump to a digital output terminal.</td></tr>
<tr><td>5.31.2.3.6– 5.31.2.3.10</td><td>Fixed-Speed Pump 1–5 Inter-lock</td><td>5335–5339</td><td>-</td><td>Select the input for locking and unlocking each fixed-speed pump.<br>Locking a pump takes it out of service and destages it immediately. Lock a pump during maintenance.</td></tr>
<tr><td>5.31.2.4.2</td><td>Staging Bandwidth</td><td>5326</td><td>0.2</td><td>Configure the pressure deviation threshold.</td></tr>
<tr><td>5.31.2.4.4</td><td>Staging Delay</td><td>5327</td><td>15</td><td>Configure the time delay before staging a fixed-speed pump.</td></tr>
<tr><td>5.31.2.4.5</td><td>Destaging Delay</td><td>5328</td><td>15</td><td>Configure the time delay before destaging a fixed-speed pump.</td></tr>
<tr><td>5.31.2.4.9</td><td>Override Stabilization Time</td><td>5330</td><td>10</td><td>Configure the system stabilization period.</td></tr>
<tr><td>5.31.2.4.1</td><td>Staging Mode</td><td>5334</td><td>0</td><td>Select normal or rapid staging.</td></tr>
<tr><td>5.31.2.4.6</td><td>Staging Threshold</td><td>5333</td><td>0.9</td><td>Set the speed at which a fixed-speed pump is staged.</td></tr>
<tr><td>5.31.2.4.7</td><td>Destaging Threshold</td><td>5332</td><td>0.5</td><td>Set the speed at which a fixed-speed pump is destaged.</td></tr>
<tr><td>5.31.2.2.3</td><td>Motor Start Type</td><td>5363</td><td>0 (Direct On Line)</td><td>Select the correct motor start type depending on whether a soft starter is used or not.</td></tr>
</table>
</div>

2. If necessary, configure the following optional parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Default value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.31.2.4.3</td><td>Fault Staging Bandwidth</td><td>5355</td><td>0.4</td><td>Optional: Configure the behavior of the drive in fault conditions.</td></tr>
<tr><td>5.31.2.2.2</td><td>General Fault Response</td><td>5356</td><td>0 (Turn Off Variable-Spee d Pump)</td><td>Optional: Define the fault handling strategy.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.37.2.1</td><td>Enable Fire Mode</td><td>6811</td><td>Enabled</td><td>Enable fire mode.</td></tr>
<tr><td>5.37.2.4</td><td>Activation Input 1</td><td>6813</td><td>DI3</td><td>The fire alarm panel signal.</td></tr>
<tr><td>5.37.2.12</td><td>Operation Mode</td><td>4577</td><td>Speed Control</td><td>Run at a fixed speed.</td></tr>
<tr><td>5.37.3.1</td><td>Reference Source</td><td>6852</td><td>Preset Reference</td><td>Use a preset speed value.</td></tr>
<tr><td>5.37.3.9</td><td>Preset Speed 1</td><td>6834</td><td>45 Hz</td><td>Extraction fan speed.</td></tr>
<tr><td>5.37.2.7</td><td>Direction Limit</td><td>6857</td><td>Positive</td><td>Only allow forward rotation.</td></tr>
<tr><td>5.37.2.10</td><td>Ramp Accel. Time</td><td>6121</td><td>5 s</td><td>Time to reach 45 Hz.</td></tr>
<tr><td>5.37.2.2</td><td>Fault Suppression</td><td>4635</td><td>All Faults</td><td>Suppress all faults during a fire.</td></tr>
<tr><td>5.37.1.2</td><td>Fire Mode Active Output</td><td>6809</td><td>DO2</td><td>Signal to BMS</td></tr>
</table>
</div>

-  When DI3 goes high, the fan ramps to 45 Hz in 5 s and suppresses all faults. When DI3 goes low, the fan stops and a new start command is required.

Configuring Stairwell Pressurization (Process Control)

###### Prerequisites:

- DI5 is wired to the fire alarm panel.

- Fieldbus Control Word (CTW) bit 12 is configured for Building Management System (BMS) confirmation.

- A pressure sensor (0–100 Pa) is wired to AI1.

A pressurization fan must maintain 50 Pa in the stairwell during a fire. A pressure sensor on AI1 measures the actual pressure. Both the fire panel (DI5) and the BMS (fieldbus CTW bit 12) must confirm the emergency before fire mode activates.

1. Configure fire mode for pressure regulation:

**Table 15: Pressure Regulation Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.37.2.1</td><td>Enable Fire Mode</td><td>6811</td><td>Enabled</td><td>Enable fire mode.</td></tr>
<tr><td>5.37.2.4</td><td>Activation Input 1</td><td>6813</td><td>DI5</td><td>The fire alarm panel signal.</td></tr>
<tr><td>5.37.2.5</td><td>Activation Input 2</td><td>6814</td><td>CTW bit 12</td><td>BMS confirmation.</td></tr>
<tr><td>5.37.2.6</td><td>Activation Logic</td><td>6816</td><td>AND</td><td>Both signals are required.</td></tr>
<tr><td>5.37.2.12</td><td>Operation Mode</td><td>4677</td><td>Process Control</td><td>Regulate pressure.</td></tr>
<tr><td>5.37.4.1</td><td>Reference Source</td><td>6827</td><td>Preset Reference</td><td>Use a preset setpoint.</td></tr>
<tr><td>5.37.4.11</td><td>Preset Process Ref. 1</td><td>6819</td><td>50</td><td>Target: 50 Pa.</td></tr>
</table>
</div>

<span id="page-82"></span>

**Table 15: Pressure Regulation Parameters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Number</strong></th><th><strong>Value</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>5.37.5.1</td><td>Feedback Mode</td><td>6871</td><td>FB1</td><td>Use 1 feedback sensor.</td></tr>
<tr><td>5.37.5.2</td><td>Feedback 1 Type</td><td>6872</td><td>Analog Input</td><td>Pressure sensor.</td></tr>
<tr><td>5.37.5.3</td><td>Feedback 1 Maximum Scaling</td><td>6873</td><td>100</td><td>Sensor maximum value in Pa.</td></tr>
<tr><td>5.37.5.4</td><td>Feedback 1 Minimum Scaling</td><td>6874</td><td>0</td><td>Sensor minimum value in Pa.</td></tr>
<tr><td>5.37.2.13</td><td>Reference Loss Response</td><td>5125</td><td>Fixed Speed</td><td>Fallback if the sensor fails.</td></tr>
<tr><td>5.37.2.14</td><td>Ref. Loss Response Fixed Speed Reference</td><td>5124</td><td>40 Hz</td><td>Fallback speed.</td></tr>
<tr><td>5.37.2.10</td><td>Ramp Accel. Time</td><td>6121</td><td>3 s</td><td>Response time.</td></tr>
<tr><td>5.37.2.2</td><td>Fault Suppression</td><td>4635</td><td>All Faults</td><td>Suppress all faults.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Impact</strong></th></tr>
<tr><td>4.6.2.1</td><td>Motor Check Detection</td><td>Enable the monitor.</td></tr>
<tr><td>4.6.2.2</td><td>Motor Check Interval</td><td>Set the checking interval.</td></tr>
<tr><td>4.6.2.3</td><td>Motor Check Response</td><td>Select the response of the drive to a disconnected motor: warning or fault.</td></tr>
</table>
</div>
