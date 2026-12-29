# 8.7.12 Group 5.12 Mechanical Brake Control

## 8.7.12.1 Mechanical Brake Control Overview

The feature controls opening and closing of the mechanical brake and ensures the smooth transition of load between drive and mechanical brake. The mechanical brake holds the load when the drive is not running. The mechanical brake can be closed or released by controlling the torque, speed, and position. The feature supports the following load types:

- **Unidirectional load:** Typically used in scenarios when the load moves in the same direction such as in conveyors, winches, crane applications.

- **Bidirectional load:** Typically used in scenarios when the direction of the load is not known during startup, such as in elevator applications.

The mechanical brake control supports the following functions:

- 2 channels for mechanical braking feedback to offer further protection against unintended behavior resulting from broken cable.

- Monitoring of mechanical braking feedback throughout the complete cycle. Monitoring helps to protect the mechanical brake, especially if more drives are connected to the same shaft.

- No ramp-up until feedback confirms that mechanical brake is open.

- Improved load control at stop. If the value of the delay is too low, a warning is issued and the torque is not allowed to ramp down.

- The transition when motor takes over the load from the brake can be configured. Parameter Release Bandwidth can be increased to minimize the movement.

To achieve smooth transition, change the setting from speed control to position control during the changeover.

#### Starting with mechanical brake

- The motor must be primed by gradually applying a holding torque against the brake so that the torque step is minimized when the brake is released.

- When the configured torque is applied and priming time has passed, the brake is released. The torque and priming time is set via parameters 5.12.2.2 Brake Priming Torque and 5.12.2.4 Brake Priming Time. After priming, the brake is released.

- There is a physical delay between the electrical release of the brake and the physical release of the brake. This is referred to as brake release time and is set via the parameter 5.12.2.6 Brake Release Time. When this happens, the load is shifted from the mechanical brake to the motor instantaneously.

#### Stopping with mechanical brake

- When stopping, the mechanical brake control monitors the motor speed and ramps down to 0 speed to close the brake.

- When closing speed is reached, the brake is activated, and the motor is held at 0 speed while the brake physically closes.

- When the brake is closed, torque is ramped down to 0, gradually shifting the load from motor to brake.

The following images represent the different functions of mechanical brake control.

<span id="page-266"></span>

![](../../_img/p0266-01.png){width=682px}

*Figure 132: Mechanical Brake Control without Hovering*

**Figure 133: Mechanical Brake Control with Hovering**

The following features are part of mechanical brake control:

- **Control:** Control brake via digital output and relay.

- **Optimization:** Automatically adapts to motor construction and control principle.

- **Feedback:** Supports digital brake feedback for open and closed loop, which provides faster control and monitoring.

- User configuration of mechanical brake control via parameters.

   - ¢ Digital inputs for brake feedback

   - ¢ Timeouts for release and close when using brake feedback

   - ¢ Digital output/relay for the mechanical brake

   - ¢ Timing and direction of applied torque for engaging or disengaging the mechanical brake

   - ¢ Mechanical brake release and close time

<span id="page-267"></span>

- ¢ Hover delay

- ¢ Brake close speed

- ¢ Priming timeout

NOTE: Mechanical brake control requires operation in FVC+.

## 8.7.12.2 Group 5.12.1 Mechanical Brake Control Status

### P 5.12.1.1 Mechanical Brake Status Word

Shows the mechanical brake status word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3016</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 98: Status Word Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit Num-ber</strong></th><th><strong>Bit Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Enabled</td><td>Mechanical brake is enabled by a parameter.</td></tr>
<tr><td>1</td><td>Start</td><td>A start signal is provided to mechanical brake control.</td></tr>
<tr><td>2</td><td>Brake open feedback signal</td><td>Brake feedback is enabled and brake open is active.</td></tr>
<tr><td>3</td><td>Brake close feedback</td><td>Brake feedback is enabled and brake closed is active.</td></tr>
<tr><td>4–8</td><td>N/A</td><td></td></tr>
<tr><td>9</td><td>Brake slip error</td><td>A higher slip than the defined limit has been detected in the mechanical brake.</td></tr>
<tr><td>10</td><td>Brake feedback state error</td><td>Brake feedback is in the wrong state.</td></tr>
<tr><td>11</td><td>Priming</td><td>The required release torque could not be generated.</td></tr>
<tr><td>12</td><td>Brake release timeout</td><td>Feedback is enabled but brake open feedback was not provided during brake release time.</td></tr>
<tr><td>13</td><td>Brake close timeout</td><td>Feedback is enabled but brake close feedback was not provided during brake close time.</td></tr>
<tr><td>14</td><td>BrakeCtrl active</td><td>Brake control is either in progress of opening or closing brake.</td></tr>
<tr><td>15</td><td>Brake open</td><td>Brake control has activated digital output.</td></tr>
</table>
</div>

### P 5.12.1.2 Mechanical Brake State

Shows the state of the mechanical brake controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 32767)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3017</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>INT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.12.1.3 Brake Release Time Detected

Shows the time from brake release until load change is detected, where motor takes over the load from mechanical brake.

<span id="page-268"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3041</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## 8.7.12.3 Mechanical Brake Slip Control

Mechanical brake slip control detects if the motor shaft moves while the mechanical brake is applied and reacts with a configurable response. The feature is used, for example, for controlling brake slip in crane and hoist applications.

Mechanical brake slip control can only be used in a closed loop with the FVC+ control principle and encoder configuration.

Mechanical brake slip control is configured with the brake settings parameters 5.12.2.21 Brake Slip Detection Response and 5.12.2.22 Brake Slip Limit.

## 8.7.12.4 Group 5.12.2 Brake Settings

### P 5.12.2.1 Brake Output

Select the output terminal for controlling the mechanical brake.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3007</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.12.2.1 Brake Output

0 Indicates that the mechanical brake is disabled. Use the value 10105 to set a digital output where 1 refers to the control board, 01 refers to the option, and 05 refers to the terminal number.

Additional selections appear based on the hardware of the options connected to the drive and the available fieldbuses.

### P 5.12.2.2 Brake Priming Torque

Set the torque to be build up against the mechanical brake during priming before releasing the brake.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3012</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.2 Brake Priming Torque

The value is set as percent of nominal torque. The value defines the torque applied against the closed mechanical brake before release. The torque/load on a crane is positive and is 10– 160%. To obtain the best starting point, set the parameter to approximately 70%. The torque/load on a lift can be both positive and negative and between -160% and +160%. To obtain the best starting point, set the parameter to 0%. The higher the torque error, the more movement during load takeover.

### P 5.12.2.3 Brake Priming Direction

Select the direction of the applied torque during priming before releasing the brake.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Clockwise)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3001</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0268-22.png){width=701px}

<span id="page-269"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Clockwise</td><td>Holding torque is applied in clockwise direction prior to opening the brake.</td></tr>
<tr><td>1</td><td>Counter clockwise</td><td>Holding torque is applied in counter clockwise direction prior to opening the brake.</td></tr>
<tr><td>2</td><td>Reference Direction</td><td>Holding torque is applied in same direction as the reference prior to opening the brake.</td></tr>
</table>
</div>

### P 5.12.2.4 Brake Priming Ramp

Set the priming torque ramp up time. The value refers to the time it takes to ramp up to 100% of torque against the mechanical brake.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 5)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3000</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.4 Brake Priming Time

The value in the parameter defines the duration of the torque ramp up in clockwise direction.

### P 5.12.2.5 Brake Priming Timeout

Set the time after which a warning is generated if priming cannot be finalized.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (2 — 10)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3006</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.6 Brake Release Time

Set the time it takes for the mechanical brake to open and to release the load.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0.1 — 30)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3003</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.6 Brake Release Time

The value of the parameter defines the time taken for the mechanical brake to open. The configuration of the parameter acts as a timeout when brake feedback is activated.

### P 5.12.2.7 Brake Open Input

Select the input terminal for an open indication signal from the mechanical brake.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3010</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-270"></span>

### P 5.12.2.8 Brake Hover Time

Set the hover time. Hover time is the duration where the drive holds the load before the mechanical brake closes to allow an instant restart.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 60)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3013</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.8 Brake Hover Time

Defines the time at 0 speed. The value of the parameter defines the time interval from the moment when the motor is stopped until the brake closes. To adjust the transition of the load to the mechanical brake, set both Brake Close Time and Hover Time parameters. This parameter is a part of the stop function.

### P 5.12.2.9 Brake Closing Speed

Set the speed at which the brake gets active (control terminal goes low).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 25)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3002</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.10 Brake Close Time

Set the time it takes for the mechanical brake to close and to hold the load.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0.1 — 30)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3004</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.10 Brake Close Time

Defines the delay from the electrical closing of the brake to when the brake physically closes. When closing, the load is transferred from the motor to the mechanical brake during the disengaging process. Enter the brake close time of the coast after ramp-down time. The shaft is held at 0 speed with full holding torque. Ensure that the mechanical brake has locked the load before the motor enters coast mode. To adjust the transition of the load to the mechanical brake, set parameters 5.12.2.10 Brake Close Time and 5.12.2.8 Brake Hover Time. Setting the brake delay parameters does not affect the torque. The drive does not register that the mechanical brake is holding the load. After setting parameter 5.12.2.10 Brake Close Time, the torque drops to 0 after a few minutes. The sudden torque change causes movement and noise.

### P 5.12.2.11 Brake Closed Input

Select the input terminal for a closed signal from the mechanical brake.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3011</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.12 Brake Disengaging Ramp

<span id="page-271"></span>

Set the ramp down time for the torque after the brake is closed. The value refers to the time it takes to ramp down from 100% of torque.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 5)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3005</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.12 Brake Disengaging Time

The value of this parameter defines the torque ramp down time to gradually transition the load from the motor to the brake. After the mechanical brake is closed, the motor still provides a holding torque. During the disengage, the holding torque is ramped to zero, gradually transferring the load to the mechanical brake.

### P 5.12.2.13 Brake Release Bandwidth

Set the release control bandwidth.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3015</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.15 Brake Close Immediately On Fault

Enables immediate brake closure in case of a fault. Some faults will ramp to zero - if not set brake will wait for speed to be low enough.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3040</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.12.2.20 Brake Feedback Error Time

Set the monitoring time for the brake feedback error. The error is triggered if brake open or close feedback(s) differ from the command signal for the set time. The monitoring is started when the brake open or close command is sent or the feedback signal(s) change status.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 30)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3043</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.12.2.21 Brake Slip Detection Response

Select the response to a detected brake slip.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3031</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-272"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>The feature is disabled.</td></tr>
<tr><td>1</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>2</td><td>Catch Mode</td><td>Catch Mode holds the load in place when a brake slip error is detected.</td></tr>
</table>
</div>

### P 5.12.2.22 Brake Slip Limit

Set the angle for maximum allowed brake slip.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>60</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3030</td><td><strong>Unit:</strong></td><td>°</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
