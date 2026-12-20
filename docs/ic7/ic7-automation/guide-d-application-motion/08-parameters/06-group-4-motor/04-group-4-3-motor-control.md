# 8.6.4 Group 4.3 Motor Control

## 8.6.4.1 Compatibility of Motor Control Features for FVC+ and VVC+ Control in Motion

The following table outlines the compatibility of motor types and motor control related features with motor control principles.

**Table 90: Motor Control Features and Motor Types**

|**Motor type/Fe**|**ature**|**Induction**|**motors**|**Permanent**|**magnet motors**|**Synchrono**<br>**motors**|**us reluctance**|
|---|---|---|---|---|---|---|---|
|||**FVC+**|**VVC+**|**FVC+**|**VVC+**|**FVC+**|**VVC+**|
|Motor type|Induction mo-<br>tor (IM)|X|X|-|-|-|-|
||Surface per-<br>manent mag-<br>net motor<br>(SPM)|-|-|X|X|-|-|
||Interior perma-<br>nent magnet<br>motor (IPM)|-|-|X|X|-|-|
||Synchronous<br>reluctance mo-<br>tor (SRM)|-|-|-|-|X|-|

<span id="page-162"></span>

**Table 90: Motor Control Features and Motor Types -** (continued)

|**Motor type/Fea**|**ture**|**Induction**|**motors**|**Permanent**|**magnet motors**|**Synchronou**<br>**motors**|**s reluctance**|
|---|---|---|---|---|---|---|---|
|||**FVC+**|**VVC+**|**FVC+**|**VVC+**|**FVC+**|**VVC+**|
|Speed feed-<br>|Open loop|X|X|X|X|X|-|
|back|Closed loop<br>(with Encoder<br>Resolver)|X|X|X|-|X|-|
|Reference han-|Speed control|X|X|X|X|X|-|
|dling|Torque control|X|-|X|-|X|-|
||Position con-<br>trol|X|X|X|X|X|-|
||Linear ramp|X|X|X|X|X|-|
||S-ramp|X|X|X|X|X|-|
||Load drooping|X|X|X|X|X|-|
||Windowing in<br>torque control|X|-|X|-|X|-|
|Limit handling|Speed limit|X|X|X|X|X|-|
||Torque limit|X|X|X|X|X|-|
||Position limit|X|X|X|X|X|-|
||Current limit|X|X|X|X|X|-|
||Power limit|X|X|X|X|X|-|
||Overvoltage<br>control|X|X|X|X|X|-|
||Undervoltage<br>control|X|X|X|X|X|-|

<span id="page-163"></span>

**Table 90: Motor Control Features and Motor Types -** (continued)

|**Motor type/Fea**|**ture**|**Induction**|**motors**|**Permanent**|**magnet motors**|**Synchronou**<br>**motors**|**s reluctance**|
|---|---|---|---|---|---|---|---|
|||**FVC+**|**VVC+**|**FVC+**|**VVC+**|**FVC+**|**VVC+**|
|Auxiliary func-<br>|Flying start|X|X|X|X|-|-|
|tions|Automatic en-<br>ergy optimiza-<br>tion (AEO)|X|X|X|X|X|-|
||Power loss ac-<br>tion|X|X|X|X|X|-|
||AC brake (Flux<br>brake)|X|X|-|-|X|-|
||Start magneti-<br>zation|X|X|-|-|-|-|
||DC brake|X|X|X|X|X|-|
||DC-injection in<br>stop|X|X|X|X|X|-|
||Stop state<br>magnetization|X|X|-|-|-|-|
||Initial position<br>detection|-|-|X|X|X|-|
||Rotor parking|-|-|X|X|X|-|
|Commission-<br>|AMA standstill|X|X|X|X|X|-|
|ing functions|Inertia mea-<br>surement|X|-|X|-|X|-|
||Speed control<br>auto-tuning|X|-|X|-|X|-|
|Filters|Sine-wave fil-<br>ter|X|X|-|X|-|-|
||Advanced har-<br>monic filter|X|X|X|X|X|-|
|Process func-<br>tionality and<br>protections|Mechanical<br>brake control<br>in closed loop|X|-|X|-|X|-|
||Missing motor<br>phase|X|X|X|X|X|-|
||Motor thermal<br>protection|X|X|X|X|X|-|
||Electronic<br>thermal relay<br>(ETR)|X|X|X|X|X|-|

8.6.4.2 Group 4.3.1 General Settings

P 4.3.1.1 Motor Control Principle

<span id="page-164"></span>

Select the motor control principle.

|**Default Value:**|1 (VVC+ Control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2503|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|U/f Control|Selects U/f control as motor control.|
|1|VVC+ Control|Selects Voltage Vector Control (VVC+) as motor control.|
|2|FVC+ Control|Selects Flux Vector Control (FVC+) as motor control.|

### P 4.3.1.2 Breakaway Current Boost

Enables the breakaway current boost, which temporarily allows a higher starting current.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2930|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 4.3.1.5 Motor Feedback Mode

Select the feedback mode.

|**Default Value:**|0 (Open loop)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2502|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Open loop|The motor is operated without feedback. The motor control<br>estimates the actual speed.|
|1|Closed loop with Feedback Device 1|The motor is operated with feedback, providing speed and<br>position feedback for motor control from feedback device 1.|
|2|Closed loop with Feedback Device 2|The motor is operated with feedback, providing speed and<br>position feedback for motor control from feedback device 2.|
|3|Closed loop with Basic I/O Feedback|The motor is operated with feedback, providing speed and<br>position feedback for motor control from basic I/O feedback.|

### P 4.3.1.6 Motor Feedback Test Mode

<span id="page-165"></span>

Select the motor feedback test mode.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|421|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|Motor feedback test is not enabled.|
|1|Enable Motor Feedback Test|The next start command initiates a test of the motor feedback<br>signal.|

### P 4.3.1.9 Maximum Motor Voltage

Set the maximum output voltage applied to the motor. This can be used to avoid a field-weakening operation when running at speeds above the nominal motor speed, when the drive is supplied with a voltage higher than the nominal motor voltage.

|**Default Value:**|400|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|5433|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.1.10 Motor Voltage Limitation Mode

Motor voltage limitation mode selection. The limitation is performed based on the DC-link voltage.

|**Default Value:**|0 (Average DC-link voltage)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4620|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Average DC-link voltage|Motor voltage is limited based on the average DC-link voltage.|
|1|Minimum DC-link voltage|Motor voltage is limited based on the minimum DC-link voltage.|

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

|**Default Value:**<br>8|**Parameter Type:**|Range (0 — \*)|
|---|---|---|
|**Parameter Number:**<br>2600|**Unit:**|V|

![](../../_img/p0166-21.png){width=701px}

<span id="page-167"></span>

|**Data Type:**<br>REAL|**Access Type:**|Read/Write|
|---|---|---|
|4.3.2.2 Voltage Point 1<br>et the U/f curve voltage point 1.<br>**Default Value:**<br>80|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**<br>2601|**Unit:**|V|
|**Data Type:**<br>REAL<br>4.3.2.3 Voltage Point 2<br>et the U/f curve voltage point 2.|**Access Type:**|Read/Write|
|**Default Value:**<br>160|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**<br>2602|**Unit:**|V|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 4.3.2.2 Voltage Point 1

Set the U/f curve voltage point 1.

### P 4.3.2.3 Voltage Point 2

Set the U/f curve voltage point 2.

### P 4.3.2.4 Voltage Point 3

Set the U/f curve voltage point 3.

|**Default Value:**|240|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2603|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.2.5 Voltage Point 4

Set the U/f curve voltage point 4.

|**Default Value:**|320|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2604|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.2.6 Voltage Point 5

Set the U/f curve voltage point 5.

|**Default Value:**|400|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2605|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.2.7 Frequency Point 0

Set the U/f curve frequency point 0.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|
|**Parameter Number:**<br>2610|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

P 4.3.2.8 Frequency Point 1

<span id="page-168"></span>

Set the U/f curve frequency point 1.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2611|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.2.9 Frequency Point 2

Set the U/f curve frequency point 2.

|**Default Value:**|20|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2612|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.2.10 Frequency Point 3

Set the U/f curve frequency point 3.

|**Default Value:**|30|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2613|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.2.11 Frequency Point 4

Set the U/f curve frequency point 4.

|**Default Value:**|40|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2614|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.2.12 Frequency Point 5

Set the U/f curve frequency point 5.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2615|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.6.4.5 Group 4.3.3 FVC+ Settings

### P 4.3.3.1 Continuous Rs Estimation

Enables Rs estimation while running, to compensate for changing operating conditions.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|428|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

<span id="page-169"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 4.3.3.2 Current Controller Kp

Set the scaling of the current controller nominal proportional gain.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|8021|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.3 Current Controller Ti

Set the scaling of the current controller nominal integral time.

|**Default Value:**|100|**Parameter Type:**|Range (0.1 — 100000)|
|---|---|---|---|
|**Parameter Number:**|8022|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.5 Low-speed Mode

Select the motor control mode used at low speeds.

|**Default Value:**|0 (Selected motor control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2816|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Selected motor control|Uses the selected motor control at low speed.|
|1|Forced current mode (I/f Control)|Selects robust I/f current control at low speed.|
|2|HF injection|Adds HF injection to improve speed estimation performance at|
|||low speed.|
|3|Low speed minimum current|Ensures a minimum current in FVC+ speed mode at low speed.|
|4|Saliency Tracking|Adds saliency tracking at low speed.|

### P 4.3.3.6 I/f Control Current Reference

Set the I/f control current reference in % of nominal motor current.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|2817|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.7 I/f Control Speed Threshold

Set the speed below which the I/f control is used.

<span id="page-170"></span>

|**Default Value:**|10|**Parameter Type:**|Range (1 — \*)|
|---|---|---|---|
|**Parameter Number:**|2818|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.8 I/f Control Slip Compensation

Set the slip compensation in % of the nominal motor slip. This is only active in forced current mode (I/f Control).

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2885|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.9 Low Speed Minimum Current

Set the low-speed minimum current reference in % of nominal motor current.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2837|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.11 Minimum Current Speed Threshold

Set the speed below which the minimum current control is used.

|**Default Value:**|10|**Parameter Type:**|Range (1 — \*)|
|---|---|---|---|
|**Parameter Number:**|2838|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.12 Relative HF Injection Voltage Gain

Set the voltage gain for HF injection relative to the recommended voltage.

|**Default Value:**|100|**Parameter Type:**|Range (5 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2821|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.13 Relative HF Inject Bandwidth

Set the bandwidth for HF injection relative to the recommended bandwidth.

|**Default Value:**|100|**Parameter Type:**|Range (1 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2826|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.14 HF Injection Angle Comp. Gain

Set the HF injection angle error compensation gain in degrees per nominal load torque.

|**Default Value:**|–|**Parameter Type:**|Range (-35 — 35)|
|---|---|---|---|
|**Parameter Number:**|2822|**Unit:**|°|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0170-20.png){width=701px}

<span id="page-171"></span>

### P 4.3.3.15 HF Injection Angle Comp. Offset

Set the HF injection angle error compensation offset in degrees.

|**Default Value:**|–|**Parameter Type:**|Range (-25 — 25)|
|---|---|---|---|
|**Parameter Number:**|2824|**Unit:**|°|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.16 HF Injection Frequency

Set the HF injection frequency. Setting 0 is equal to automatic setting of injection frequency.

|**Default Value:**|–|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2823|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.18 IdIq Reference Ratio

Set the synchronous motor Id/Iq current reference ratio in %. It is used instead of the default MTPA, if it is set to be different from 0.

|**Default Value:**<br>–|**Parameter Type:**|Range (-100 — 100)|
|---|---|---|
|**Parameter Number:**<br>1219|**Unit:**|%|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 4.3.3.19 Encoder Slip Adjustment

Enables the encoder slip correction function for permanent magnet motors in closed loop FVC+ control.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4602|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 4.3.3.20 Torque Estimation Bandwidth

Set scaling factor for torque estimation correction bandwidth. 100% = default tuning, 0% = disable. Applies only to permanent magnet motors.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4612|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.21 Stall Prevention

Enables the stall prevention function that activates when the motor is operated in the field weakening area.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|

<span id="page-172"></span>

|**Parameter Number:**|4625|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 4.3.3.22 Stall Prevention Adjustment Gain

Set the stall prevention adjustment gain. The stall prevention adjustment gain improves stability and avoids stalling when operating at high speed.

|**Default Value:**|100|**Parameter Type:**|Range (50 — 150)|
|---|---|---|---|
|**Parameter Number:**|4626|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.3.23 Motor Voltage Reserve FVC+

Set the voltage reserve for FVC+ control. To ensure stable motor control, the maximum motor voltage must be lower than the available DC-link voltage by this margin. Adjusting this value can improve shaft performance for applications running in field weakening mode. Modify the value with caution, as it can affect stability.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|4629|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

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

|**Saliency ratio (Lq/Ld)**|**Drive response**|
|---|---|
|SR ≤ 1.1|Motor start prevented.|
|1.1 < SR < 1.5|Warning issued in the event log. Tracking capabilities are possibly reduced.|

## 8.6.4.8 Group 4.3.4 VVC+ & U/f Settings

### P 4.3.4.1 Slip Compensation

Set the slip compensation in % of nominal motor slip.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2804|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.2 Slip Compensation Tc

Set the slip compensation time constant.

|**Default Value:**|50.00|**Parameter Type:**|Range (0.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|2805|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.3 High-speed Load Comp.

<span id="page-174"></span>

Set the high-speed load compensation in % of the motor voltage drop.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2803|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

The parameters 4.3.4.3 High-speed Load Comp. and 4.3.4.4 Low Speed Load Comp. are used to set the % value to compensate voltage in relation to load when the motor is running at high/low speed, and obtain the optimum U/f characteristics. The motor size determines the frequency range within which the parameters are active, as shown in the illustration.

![](../../_img/p0174-04.png){width=682px}

**Figure 116: Changeover from Low Speed Load Compensation to High Speed Load Compensation**

### P 4.3.4.4 Low-speed Load Comp.

Set the low-speed load compensation in % of the motor voltage drop.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2802|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.5 Res. Damp. Gain

Set the resonance damping gain in % of nominal slip for induction motors, and 0.1 times the nominal frequency for permanent magnet motors.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2806|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.6 Res. Damp. High Pass Tc

Set the resonance damping high-pass time constant.

|**Default Value:**|50.00|**Parameter Type:**|Range (0.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|2807|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.7 Res. Damp Low Pass Tc

Set the resonance damping low-pass time constant.

<span id="page-175"></span>

|**Default Value:**|1.00|**Parameter Type:**|Range (0.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|2808|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.9 Res. Damp. High Pass Tc (SM)

Set time constant of resonance damping for VVC+ control of synchronous motors (SM).

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|2819|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.10 Motor Model Tc (SM)

Set the time constant of the internal model used for VVC+ control of synchronous motors (SM). A lower value improves the dynamic control performance. A higher value improves the noise reduction.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|2820|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.11 Low Speed Minimum Current

Set the low-speed minimum current reference in % of nominal motor current.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2837|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.12 Nominal Magnetization Speed

Set the minimum speed for nominal motor magnetization. Used by constant torque (CT).

|**Default Value:**|0.5|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2844|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.13 Zero Speed Magnetization

Set the % of motor magnetization at 0 speed used by constant torque (CT). The selection of a low value reduces energy loss in the motor, but also reduces load capacity.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2845|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 4.3.4.14 Current Limiter Kp

Set the proportional gain of the current limit controller.

|**Default Value:**<br>100|**Parameter Type:**|Range (0 — 500)|
|---|---|---|
|**Parameter Number:**<br>3193|**Unit:**|%|

<span id="page-176"></span>

|**Data Type:**<br>4.3.4.15 Current Li<br>et the integration tim|REAL<br>miter Ti<br>e of the current limit contro|**Access Type:**<br>ller. The value is scaled to % of the nominal setting.|Read/Write|
|---|---|---|---|
|**Default Value:**|100|**Parameter Type:**|Range (0 — 500)|
|**Parameter Number:**|3194|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.15 Current Limiter Ti

Set the integration time of the current limit controller. The value is scaled to % of the nominal setting.

#### P 4.3.4.16 Motor Voltage Reserve

Reduces the maximum output voltage to the motor in VVC+ and U/F control modes. This setting is only active at operating speeds where the drive is already supplying the full motor voltage. Normally, the drive operates with the maximum available voltage at high speeds. However, this can in rare cases cause motor instability or high current ripple. In such cases increasing this value can improve stability.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|3203|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
