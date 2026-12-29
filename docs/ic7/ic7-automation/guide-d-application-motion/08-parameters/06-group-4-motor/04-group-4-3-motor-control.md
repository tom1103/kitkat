# 8.6.4 Group 4.3 Motor Control

## 8.6.4.1 Compatibility of Motor Control Features for FVC+ and VVC+ Control in Motion

The following table outlines the compatibility of motor types and motor control related features with motor control principles.

**Table 90: Motor Control Features and Motor Types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Motor type/Feature</strong></th><th colspan="2"><strong>Induction motors</strong></th><th colspan="2"><strong>Permanent magnet motors</strong></th><th colspan="2"><strong>Synchronous reluctance motors</strong></th></tr>
<tr><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td></tr>
<tr><td rowspan="4">Motor type</td><td>Induction mo-tor (IM)</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>Surface per-manent mag-net motor (SPM)</td><td>-</td><td>-</td><td>X</td><td>X</td><td>-</td><td>-</td></tr>
<tr><td>Interior perma-nent magnet motor (IPM)</td><td>-</td><td>-</td><td>X</td><td>X</td><td>-</td><td>-</td></tr>
<tr><td>Synchronous reluctance mo-tor (SRM)</td><td>-</td><td>-</td><td>-</td><td>-</td><td>X</td><td>-</td></tr>
</table>
</div>

<span id="page-162"></span>

**Table 90: Motor Control Features and Motor Types -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Motor type/Feature</strong></th><th colspan="2"><strong>Induction motors</strong></th><th colspan="2"><strong>Permanent magnet motors</strong></th><th colspan="2"><strong>Synchronous reluctance motors</strong></th></tr>
<tr><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td></tr>
<tr><td rowspan="2">Speed feed-back</td><td>Open loop</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Closed loop (with Encoder Resolver)</td><td>X</td><td>X</td><td>X</td><td>-</td><td>X</td><td>-</td></tr>
<tr><td rowspan="7">Reference han-dling</td><td>Speed control</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Torque control</td><td>X</td><td>-</td><td>X</td><td>-</td><td>X</td><td>-</td></tr>
<tr><td>Position con-trol</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Linear ramp</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>S-ramp</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Load drooping</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Windowing in torque control</td><td>X</td><td>-</td><td>X</td><td>-</td><td>X</td><td>-</td></tr>
<tr><td rowspan="7">Limit handling</td><td>Speed limit</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Torque limit</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Position limit</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Current limit</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Power limit</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Overvoltage control</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Undervoltage control</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
</table>
</div>

<span id="page-163"></span>

**Table 90: Motor Control Features and Motor Types -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Motor type/Feature</strong></th><th colspan="2"><strong>Induction motors</strong></th><th colspan="2"><strong>Permanent magnet motors</strong></th><th colspan="2"><strong>Synchronous reluctance motors</strong></th></tr>
<tr><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td><td><strong>FVC+</strong></td><td><strong>VVC+</strong></td></tr>
<tr><td rowspan="10">Auxiliary func-tions</td><td>Flying start</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td><td>-</td></tr>
<tr><td>Automatic en-ergy optimiza-tion (AEO)</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Power loss ac-tion</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>AC brake (Flux brake)</td><td>X</td><td>X</td><td>-</td><td>-</td><td>X</td><td>-</td></tr>
<tr><td>Start magneti-zation</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>DC brake</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>DC-injection in stop</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Stop state magnetization</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>Initial position detection</td><td>-</td><td>-</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Rotor parking</td><td>-</td><td>-</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td rowspan="3">Commission-ing functions</td><td>AMA standstill</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Inertia mea-surement</td><td>X</td><td>-</td><td>X</td><td>-</td><td>X</td><td>-</td></tr>
<tr><td>Speed control auto-tuning</td><td>X</td><td>-</td><td>X</td><td>-</td><td>X</td><td>-</td></tr>
<tr><td rowspan="2">Filters</td><td>Sine-wave fil-ter</td><td>X</td><td>X</td><td>-</td><td>X</td><td>-</td><td>-</td></tr>
<tr><td>Advanced har-monic filter</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td rowspan="4">Process func-tionality and protections</td><td>Mechanical brake control in closed loop</td><td>X</td><td>-</td><td>X</td><td>-</td><td>X</td><td>-</td></tr>
<tr><td>Missing motor phase</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Motor thermal protection</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
<tr><td>Electronic thermal relay (ETR)</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td><td>-</td></tr>
</table>
</div>

8.6.4.2 Group 4.3.1 General Settings

P 4.3.1.1 Motor Control Principle

<span id="page-164"></span>

Select the motor control principle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (VVC+ Control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2503</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>U/f Control</td><td>Selects U/f control as motor control.</td></tr>
<tr><td>1</td><td>VVC+ Control</td><td>Selects Voltage Vector Control (VVC+) as motor control.</td></tr>
<tr><td>2</td><td>FVC+ Control</td><td>Selects Flux Vector Control (FVC+) as motor control.</td></tr>
</table>
</div>

### P 4.3.1.2 Breakaway Current Boost

Enables the breakaway current boost, which temporarily allows a higher starting current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2930</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 4.3.1.5 Motor Feedback Mode

Select the feedback mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Open loop)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2502</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Open loop</td><td>The motor is operated without feedback. The motor control estimates the actual speed.</td></tr>
<tr><td>1</td><td>Closed loop with Feedback Device 1</td><td>The motor is operated with feedback, providing speed and position feedback for motor control from feedback device 1.</td></tr>
<tr><td>2</td><td>Closed loop with Feedback Device 2</td><td>The motor is operated with feedback, providing speed and position feedback for motor control from feedback device 2.</td></tr>
<tr><td>3</td><td>Closed loop with Basic I/O Feedback</td><td>The motor is operated with feedback, providing speed and position feedback for motor control from basic I/O feedback.</td></tr>
</table>
</div>

### P 4.3.1.6 Motor Feedback Test Mode

<span id="page-165"></span>

Select the motor feedback test mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>421</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Motor feedback test is not enabled.</td></tr>
<tr><td>1</td><td>Enable Motor Feedback Test</td><td>The next start command initiates a test of the motor feedback signal.</td></tr>
</table>
</div>

### P 4.3.1.9 Maximum Motor Voltage

Set the maximum output voltage applied to the motor. This can be used to avoid a field-weakening operation when running at speeds above the nominal motor speed, when the drive is supplied with a voltage higher than the nominal motor voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>400</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5433</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.1.10 Motor Voltage Limitation Mode

Motor voltage limitation mode selection. The limitation is performed based on the DC-link voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Average DC-link voltage)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4620</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Average DC-link voltage</td><td>Motor voltage is limited based on the average DC-link voltage.</td></tr>
<tr><td>1</td><td>Minimum DC-link voltage</td><td>Motor voltage is limited based on the minimum DC-link voltage.</td></tr>
</table>
</div>

## 8.6.4.3 Running a Motor Feedback Test

The Motor Feedback Test optimizes closed-loop motor operation. During the test, the motor is rotated in open loop and feedback data is gathered. The feedback data is then utilized in closed-loop operation.

The Motor Feedback Test is executed during commissioning.

1. Set parameter 4.3.1.6 Motor Feedback Test Mode to Enable Motor Feedback Test.

<span id="page-166"></span>

![](../../_img/p0166-01.png){width=265px}

**Figure 113: Motor Feedback Test Mode in MyDrive® Insight**

      - The warning Feedback Test Active (5600) is issued, and normal start is suppressed until the test is executed.

   2. Give the start command.

      -  The motor accelerates to 60 RPM and runs for 1 s. The test samples the feedback signal. The motor stops after 1 s and the drive reports the test result. Parameter 4.3.1.6 Motor Feedback Test Mode is set to Off.

-  The outcome of the test can be:

   - Success: The drive issues Info 5601: Feedback Test Successful and a pop-up dialog with the same message.

   - Feedback signal was negative running whereas motor was positive: The drive issues Fault 5604: Motor Feedback Inversed.

   - Feedback signal was 0 or very low: The drive issues Fault 5605: No Motor Feedback.

   - Feedback signal was faster than expected: The drive issues Fault 5603: Feedback Resolution/Poles Low.

   - Feedback signal was slower than expected: The drive issues Fault 5602: Feedback Resolution/Poles High.

   - Feedback signal was inconsistent: Drive issues Fault 5606: Feedback Unstable.

## 8.6.4.4 Group 4.3.2 U/f Settings

The parameters are used to set the U/f motor control curve manually. Make sure that the parameter Motor Control Principle is set to U/f.

![](../../_img/p0166-16.png){width=682px}

**Figure 114: U/f Settings**

### P 4.3.2.1 Voltage Point 0

Set the U/f curve voltage point 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>8</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2600</td><td><strong>Unit:</strong></td><td>V</td></tr>
</table>
</div>

![](../../_img/p0166-21.png){width=701px}

<span id="page-167"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.2 Voltage Point 1

Set the U/f curve voltage point 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>80</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2601</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.3 Voltage Point 2

Set the U/f curve voltage point 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>160</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2602</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.4 Voltage Point 3

Set the U/f curve voltage point 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>240</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2603</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.5 Voltage Point 4

Set the U/f curve voltage point 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>240</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2603</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.6 Voltage Point 5

Set the U/f curve voltage point 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>400</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2605</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.7 Frequency Point 0

Set the U/f curve frequency point 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2610</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 4.3.2.8 Frequency Point 1

<span id="page-168"></span>

Set the U/f curve frequency point 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2611</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.9 Frequency Point 2

Set the U/f curve frequency point 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2612</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.10 Frequency Point 3

Set the U/f curve frequency point 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>30</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2613</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.11 Frequency Point 4

Set the U/f curve frequency point 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2614</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.2.12 Frequency Point 5

Set the U/f curve frequency point 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2615</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.6.4.5 Group 4.3.3 FVC+ Settings

### P 4.3.3.1 Continuous Rs Estimation

Enables Rs estimation while running, to compensate for changing operating conditions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>428</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-169"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 4.3.3.2 Current Controller Kp

Set the scaling of the current controller nominal proportional gain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8021</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.3 Current Controller Ti

Set the scaling of the current controller nominal integral time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0.1 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8022</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.5 Low-speed Mode

Select the motor control mode used at low speeds.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Selected motor control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2816</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Selected motor control</td><td>Uses the selected motor control at low speed.</td></tr>
<tr><td>1</td><td>Forced current mode (I/f Control)</td><td>Selects robust I/f current control at low speed.</td></tr>
<tr><td>2</td><td>HF injection</td><td>Adds HF injection to improve speed estimation performance at low speed.</td></tr>
<tr><td>3</td><td>Low speed minimum current</td><td>Ensures a minimum current in FVC+ speed mode at low speed.</td></tr>
<tr><td>4</td><td>Saliency Tracking</td><td>Adds saliency tracking at low speed.</td></tr>
</table>
</div>

### P 4.3.3.6 I/f Control Current Reference

Set the I/f control current reference in % of nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2817</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.7 I/f Control Speed Threshold

Set the speed below which the I/f control is used.

<span id="page-170"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (1 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2818</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.8 I/f Control Slip Compensation

Set the slip compensation in % of the nominal motor slip. This is only active in forced current mode (I/f Control).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2885</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.9 Low Speed Minimum Current

Set the low-speed minimum current reference in % of nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2837</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.11 Minimum Current Speed Threshold

Set the speed below which the minimum current control is used.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (1 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2838</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.12 Relative HF Injection Voltage Gain

Set the voltage gain for HF injection relative to the recommended voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (5 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2821</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.13 Relative HF Inject Bandwidth

Set the bandwidth for HF injection relative to the recommended bandwidth.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2826</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.14 HF Injection Angle Comp. Gain

Set the HF injection angle error compensation gain in degrees per nominal load torque.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-35 — 35)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2822</td><td><strong>Unit:</strong></td><td>°</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0170-20.png){width=701px}

<span id="page-171"></span>

### P 4.3.3.15 HF Injection Angle Comp. Offset

Set the HF injection angle error compensation offset in degrees.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-25 — 25)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2824</td><td><strong>Unit:</strong></td><td>°</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.16 HF Injection Frequency

Set the HF injection frequency. Setting 0 is equal to automatic setting of injection frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2823</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.18 IdIq Reference Ratio

Set the synchronous motor Id/Iq current reference ratio in %. It is used instead of the default MTPA, if it is set to be different from 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-100 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1219</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.19 Encoder Slip Adjustment

Enables the encoder slip correction function for permanent magnet motors in closed loop FVC+ control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4602</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 4.3.3.20 Torque Estimation Bandwidth

Set scaling factor for torque estimation correction bandwidth. 100% = default tuning, 0% = disable. Applies only to permanent magnet motors.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4612</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.21 Stall Prevention

Enables the stall prevention function that activates when the motor is operated in the field weakening area.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-172"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4625</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 4.3.3.22 Stall Prevention Adjustment Gain

Set the stall prevention adjustment gain. The stall prevention adjustment gain improves stability and avoids stalling when operating at high speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (50 — 150)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4626</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.3.23 Motor Voltage Reserve FVC+

Set the voltage reserve for FVC+ control. To ensure stable motor control, the maximum motor voltage must be lower than the available DC-link voltage by this margin. Adjusting this value can improve shaft performance for applications running in field weakening mode. Modify the value with caution, as it can affect stability.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4629</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.6.4.6 High Frequency Voltage Injection

For salient-pole synchronous motors under FVC+, High Frequency Voltage Injection (HFVI) is an encoder/resolver alternative for rotor position detection at low speeds. If the motor has sufficient saliency (typically larger than 1.1), HFVI allows applications to run open loop with performance like closed loop.

In a salient-pole motor, the magnetic material of the rotor is not rotationally symmetric, as opposed to a non-salient pole motor where it is. That means that the magnetic path through different diameters of the rotor varies. This variation results in different values of Lq and Ld inductances, which can be used to determine the orientation of the rotor. The saliency ratio (SR) is the ratio between Lq and Ld.

### HFVI parameters

The setup parameters are all located under 4.3.3 FVC+ Settings. HFVI is enabled by setting 4.3.3.5 Low-speed Mode (1 in the following picture) to HF injection.

![](../../_img/p0172-15.png){width=682px}

**Figure 115: HFVI parameters**

<span id="page-173"></span>

The basic settings are done with the following 3 parameters:

- 4.3.3.10 HF Inject Voltage Gain % (2): Set the magnitude of the injected voltage as a percentage of the recommended injected voltage.

- 4.3.3.11 HF Inject Bandwidth % (3): Set the bandwidth of the position estimation as a percentage of the recommended bandwidth.

- 4.3.3.14 HF Inject Frequency (6): This is an optional parameter to force the injection frequency to a specific value. If set to 0, the recommended injection frequency is used.

The recommended injected voltage and frequency are calculated based on motor data.

To ensure sufficient saliency levels under all load conditions, more advanced settings can be set with these 3 parameters:

- 4.3.3.12 HF Inject Angle Comp Gain (4): Load-dependent offset to the estimated rotor angle.

- 4.3.3.13 HF Inject Angle Comp Offset (5): Offset to the estimated rotor angle.

- 4.3.3.15 IdIq Reference Ratio Pct (7): Disables the existing magnetization current controlling scheme, like MTPA, and introduces a magnetization current as a percentage of the torque current. This parameter can be used to force the motor to run with elevated magnetization current levels, if it is required to ensure sufficient saliency levels.

These 3 parameters require detailed information about the motor flux at various operating conditions.

## 8.6.4.7 Commissioning HFVI

A typical HFVI commissioning workflow is:

1. Set 4.3.1.1 Motor Control Principle to FVC+.

2. Enter the product label data to 4.2.4 Permanent Magnet Motor and set 4.2.1.1 Motor Type.

3. Run full AMA: Set 4.2.1.3 AMA Mode to Motor Data and start the drive.

4. Enable HVFI by setting 4.3.3.5 Low-speed Mode to HF injection.

While HVFI is enabled, the saliency ratio is validated.

**Table 91: Saliency ratios**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Saliency ratio (Lq/Ld)</strong></th><th><strong>Drive response</strong></th></tr>
<tr><td>SR ≤ 1.1</td><td>Motor start prevented.</td></tr>
<tr><td>1.1 &lt; SR &lt; 1.5</td><td>Warning issued in the event log. Tracking capabilities are possibly reduced.</td></tr>
</table>
</div>

## 8.6.4.8 Group 4.3.4 VVC+ & U/f Settings

### P 4.3.4.1 Slip Compensation

Set the slip compensation in % of nominal motor slip.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2804</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.2 Slip Compensation Tc

Set the slip compensation time constant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2805</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.3 High-speed Load Comp.

<span id="page-174"></span>

Set the high-speed load compensation in % of the motor voltage drop.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2803</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The parameters 4.3.4.3 High-speed Load Comp. and 4.3.4.4 Low Speed Load Comp. are used to set the % value to compensate voltage in relation to load when the motor is running at high/low speed, and obtain the optimum U/f characteristics. The motor size determines the frequency range within which the parameters are active, as shown in the illustration.

![](../../_img/p0174-04.png){width=682px}

**Figure 116: Changeover from Low Speed Load Compensation to High Speed Load Compensation**

### P 4.3.4.4 Low-speed Load Comp.

Set the low-speed load compensation in % of the motor voltage drop.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2802</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.5 Res. Damp. Gain

Set the resonance damping gain in % of nominal slip for induction motors, and 0.1 times the nominal frequency for permanent magnet motors.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2806</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.6 Res. Damp. High Pass Tc

Set the resonance damping high-pass time constant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2807</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.7 Res. Damp Low Pass Tc

Set the resonance damping low-pass time constant.

<span id="page-175"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 100000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2808</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.9 Res. Damp. High Pass Tc (SM)

Set time constant of resonance damping for VVC+ control of synchronous motors (SM).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2819</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.10 Motor Model Tc (SM)

Set the time constant of the internal model used for VVC+ control of synchronous motors (SM). A lower value improves the dynamic control performance. A higher value improves the noise reduction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2820</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.11 Low Speed Minimum Current

Set the low-speed minimum current reference in % of nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2837</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.12 Nominal Magnetization Speed

Set the minimum speed for nominal motor magnetization. Used by constant torque (CT).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2844</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.13 Zero Speed Magnetization

Set the % of motor magnetization at 0 speed used by constant torque (CT). The selection of a low value reduces energy loss in the motor, but also reduces load capacity.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2845</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 4.3.4.14 Current Limiter Kp

Set the proportional gain of the current limit controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3193</td><td><strong>Unit:</strong></td><td>%</td></tr>
</table>
</div>

<span id="page-176"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.15 Current Limiter Ti

Set the integration time of the current limit controller. The value is scaled to % of the nominal setting.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3194</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 4.3.4.16 Motor Voltage Reserve

Reduces the maximum output voltage to the motor in VVC+ and U/F control modes. This setting is only active at operating speeds where the drive is already supplying the full motor voltage. Normally, the drive operates with the maximum available voltage at high speeds. However, this can in rare cases cause motor instability or high current ripple. In such cases increasing this value can improve stability.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3203</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
