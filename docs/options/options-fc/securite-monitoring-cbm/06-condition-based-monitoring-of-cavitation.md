# 6 Condition-based Monitoring of Cavitation

## 6.1 Introduction

### 6.1.1 Overview

This chapter describes how to use the software for testing the condition-based monitoring of the cavitation function. The chapter also provides information about the associated hardware and how to conduct measurements.

### 6.1.2 Functionalities

The software provides 2 functionalities:

- **Cavitation detection:**

This function provides detection of cavitation based on the CBM concept and infrastructure of using baseline, threshold, monitoring, and warning/alarm logic. Cavitation detection provides the following functions:

   - ¢ Estimates the level of cavitation or pump turbulence.

   - ¢ Provides warnings/alarms based on user-defined thresholds.

   - ¢ Provides status of the function in different stages of execution.

   - ¢ Can be accessed via LCP, PC tool VLT® Motion Control Tool MCT 10, digital I/Os, relay, and fieldbus communication.

- l

##### Cavitation control:

Cavitation control is an add-on functionality as an application, which provides active control of the pump speed to avoid cavitation. Cavitation control uses the information fed back by the cavitation detection function and adjusts the pump setpoint accordingly. Cavitation control provides the following functions:

- ¢ Adjusts the pump speed to avoid cavitation.

- ¢ Provides status of the function in different stages of execution.

- ¢ Can be accessed via LCP, PC tool VLT® Motion Control Tool MCT 10, and fieldbus communication.

### 6.1.3 Operating Conditions

The condition-based monitoring of cavitation operates under the following conditions:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>FC drive series</td><td>FC 102, FC 103, FC 202, FC 302</td></tr>
<tr><td>Control type</td><td>VVC+/Flux</td></tr>
<tr><td>Speed sensor</td><td>Open-loop speed/closed-loop speed</td></tr>
<tr><td>Motor type</td><td>Induction motors (asynchronous)<br>Permanent magnet motors</td></tr>
<tr><td>Speed range</td><td>Entire speed range (positive speed only in CBM)</td></tr>
<tr><td>Loading range</td><td>Entire loading range</td></tr>
<tr><td>Power size</td><td>All power sizes</td></tr>
<tr><td>Power flow</td><td>Motoring (positive speed only in CBM)</td></tr>
<tr><td>Dynamics</td><td>Steady state and soft dynamics</td></tr>
<tr><td>Torque characteristics</td><td>Constant torque, variable torque, AEO</td></tr>
</table>
</div>

<span id="page-44"></span>

### 6.1.4 Limitations

Monitoring can only detect cavitation with a proper baseline. Perform the baseline while the pump operates in normal healthy conditions, without the presence of cavitation or excessive turbulence.

## 6.2 Background Information

### 6.2.1 Generics of Cavitation

Cavitation happens when rapid changes of pressure in a liquid medium form vapor bubbles. These bubbles can collapse under high pressure, generating shock waves that create micropits in the pump impeller. This leads to accelerated wear-out and erosion of the rotating blades. Also, the collapse of bubbles generates extra noise, knocking, and vibration, which further reduces pump efficiency by distorting the flow pattern.

It is important to note that cavitation can also impact other system components in contact with high-velocity moving fluids, including piping systems, pump components, engine housing, cylinder sleeves, HEX components, and hydro-turbine components. With early detection of cavitation in the pump, along with fast remedial action, the lifespan of a whole system of components can be protected and expanded.

The local collapsing of cavitation bubbles can also alter the chemical property of the liquid, producing free radicals, oxidation, and degradation of chemical compounds. Although these effects are small, it still means a change in product quality.

### 6.2.2 Detection Method

Cavitation detection can be achieved using current signature analysis in the drive, thereby eliminating the need for external sensors. Cavitation produces turbulence, which creates audible noise and a distinctive signature in the motor current.

By analyzing the variation of the motor current, condition-based monitoring algorithms can identify the presence of cavitation. The algorithm compares the actual cavitation signature against user-defined threshold levels. If the values exceed the set thresholds for a predefined time, the event is flagged as cavitation.

## 6.3 Hardware Setup

### 6.3.1 MKII Control Card

Being part of CBM, the cavitation function requires an MKII control card (with a white USB connector). If the drive has another control card, either replace the control card or order a new drive, which is compatible with CBM.

## 6.4 Software Interface

### 6.4.1 Software Upgrade

The CBM cavitation function software can be installed as a software upgrade.

There are a few possible interfaces to use for the software upgrade:

- VLT® Motion Control Tool MCT 10 via USB connection: This is the preferred method as it provides a fast upgrade and visible LCP and LED info. If a communication option card is installed, it is recommended to remove it while the upgrade is running.

- VLT® Motion Control Tool MCT 10 via serial RS-485: This method is slower than via USB connection, however, it is more robust to EMI noise.

- Fieldbus communication: This method is convenient for larger plants.

### 6.4.2 PC Tool VLT® Motion Control Tool MCT 10

Cavitation features are supported in MCT 10 in a similar way as other CBM channels, via text parameters, and graphical GUI plug-in pages. MCT 10 must be at least version 6.10 to fully support the GUI plug-in for cavitation features.

<span id="page-45"></span>

### 6.4.3 Preliminary Settings

The following preliminary settings must be in place before launching the cavitation function:

- Update the drive clock to show the timestamp correctly. The timestamp is used when performing baseline, generating new sets of thresholds, and enabling or disabling the monitoring.

- For drives that have the Real-time Clock option card installed, the time is saved automatically. If the option card is not installed, the time must be updated manually after each power cycle. This update is done via the clock functions in the drive.

- A warning feature can be used to verify if the time is set after each power cycle. Set parameter 0-79 Clock Fault to [1] Enabled. It shows a warning on the LCP after each power cycle and stays on the screen until the drive clock is updated or synchronized.

## 6.5 Commissioning of CBM Cavitation

### 6.5.1 Practical Aspects in Cavitation Commissioning

#### Multiple liquids

In the Food & Beverage industry, it is common that the production process changes due to a change in production need. This means that the liquid being processed may change between

- different carbonated drinks

- still water

- beverages

- cleaning agents for sanitizing the installation.

With such change in production, consider the following:

- **Multiple baseline**

As turbulence depends on the viscosity of the liquid, the best practice is to have individual baselines separately for each group of liquids sharing the same characteristics. Sometimes, a new baseline is required when changes appear in the production line.

- **Threshold generation**

When generating thresholds for a new baseline, it is important to generate only for cavitation and not to generate for all. To generate threshold for cavitation, select [11] Gen. Now - Cavitation in parameter 45-45 Thresholds Generation. This selection can also be made in the GUI plugin by clicking _Generate only for Cavitation_ on the tab _Cavitation_ on the _Thresholds_ page.

Avoid generating thresholds for all monitorings as it also updates all other CBM variables, overwriting all existing data acquired at the last commissioning. For example, the data of a healthy stator winding fault would be overwritten, thus losing the degradation that occurred since commissioning.

- **Multiple datasets for thresholds**

When multiple fluids exist, a practical way of handling this is to store the thresholds in a PLC or PC and to update them to the drive via fieldbus communication protocols. Before the new production begins, the drive is updated with the corresponding thresholds that match the fluid to be used.

#### Consistent use of parameters

As the cavitation signature is calculated from the motor current, it is important that the drive parameters used during baseline are kept the same, also during monitoring. Changing the parameters later causes a risk of getting false-positive warnings of cavitation. Do not change the settings of the following parameters after baseline:

- Parameter 1-01 Motor Control Principle

- Parameter 1-00 Configuration Mode

- Parameter 1-03 Torque Characteristics

<span id="page-46"></span>

- Parameter 1-62 Slip Compensation

- Parameter group 1-2* Motor Data

- Parameter group 1-3* Adv. Motor Data

- Parameter group 14-0* Inverter Switching

### 6.5.2 Introduction to Monitoring of Cavitation

There are 3 steps in monitoring cavitation:

**1.** Baseline

**2.** Threshold generation

**3.** Monitoring

Prerequisites before testing:

- Drive and motor are successfully commissioned.

- The pump operates in normal conditions within the proper operation point, following the operation area as specified in the pump and motor datasheet, for example, inlet pressure, pump speed, and motor current.

### 6.5.3 Baseline

During normal run, pumps exhibit a certain level of internal turbulence, depending on their operating point. They are designed to create a laminar flow of the liquid passing through impellers, which ensures a smooth operation with a minimum level of mechanical vibrations. Smooth operation is important for ensuring an extended lifetime of all mechanical parts, motor bearings, and sealings.

Cavitation baseline measures the level of pump turbulence over different speeds and maps it for later use during monitoring. It is important that the pump operates in normal, healthy conditions with sufficient inlet pressure to overcome the required net positive suction head (NPSH). The NPSH is a pump indicator that measures the minimum required head [meter] that avoids cavitation. The NPSH is available on the pump datasheet.

Based on practical observations, typical readings of parameter 45-89 Cavitation [%] are at values below 10–20%, although it varies with, for example, the pump type, impeller diameter, construction, materials, and power size.

If the readings in parameter 45-89 Cavitation [%] show much higher values, adjust the level of cavitation signature by setting a lower gain value in parameter 45-81 Signature Gain. Changing the gain can also be done if the readings are too low and not sensitive enough.

A typical characteristic of the cavitation signature over speed is a relatively flat curve. Any significant change in this curve is a sign of turbulence, which is associated with cavitation.

Execute the baseline before starting cavitation monitoring. The software does not allow any attempt to start directly with cavitation monitoring without any valid or successful baseline. In this case, index [6] Status in parameter 45-01 Status shows the code [13] Hold - sig. gain. modified.

For cavitation, use the same methods of launching baseline run and online baseline as described in chapter _4 Commissioning of Condition-based Monitoring_ .

Set the minimum-maximum speed range of the cavitation baseline in parameters 45-26 Min Speed and 45-27 Max Speed.

The duration of the baseline depends on the value set in parameter 45-82 Filter Time Constant. At the default value of 3 s, the pump must run at each speed point in steady state for a least 30 s. In this case, the baseline run must run for at least 10 minutes to cover all 20 speed points. If the baseline runs for a shorter time, it may lead to an incorrect baseline. Adjust the duration of the baseline run accordingly after changing the filter time constant.

The status of the baseline is shown in parameter 45-21 Status with more information in parameter 45-23 Baseline Result Info. A successful completion of the baseline shows [3] Baseline completed in parameter 45-21 Status. If the baseline ends with a failure, the status shows an error message describing the event that caused the failure.

<span id="page-47"></span>

### 6.5.4 Threshold Generation

Threshold generation for cavitation monitoring is the same as for monitoring stator, load, and sensors. The default threshold levels are given based on the expected behavior, but should be adjusted based on user experience.

Fine-tuning of the thresholds is sometimes needed once the monitoring process starts to account for:

- change of external factors, such as temperature, which changes the vapor pressure point.

- variation of loading conditions, although the algorithm compensates for it.

- particularities in pump operation, accounting for a large diversity worldwide.

There are 2 use cases for generating thresholds:

- **First-time commissioning:**

This case is the 1st installation of condition-based monitoring, where all functions (stator winding fault, load sensors, and cavitation) are commissioned at once. In this case, generate all thresholds by setting parameter 45-45 Thresholds Generation to either [1] Generate now or [2] Auto generate. This setting can also be done in the GUI plug-in by clicking _Generate for all_ on the _Cavitation_ tab on the _Thresholds_ page.

These options are not recommended if baseline/thresholds data already exists as it overwrites the existing values acquired at the last commissioning. For example, the data of a healthy stator winding fault is overwritten by new data of degraded winding. It is recommended to create a backup of initial threshold values to have them available if the need for a restore occurs.

- **Additional commissioning:**

In this use case, new data is added to an existing baseline/thresholds after the initial commissioning.

In this case, only generate the thresholds needed for the CBM function of interest. One example is new cavitation data for a new liquid. Another example is upgrading the software with the cavitation function where earlier baseline/thresholds exist. To generate thresholds as additional commissioning, set parameter 45-45 Thresholds Generation to [11] Gen. now cavitation. The setting can also be done in the GUI plug-in by clicking _Generate only for cavitation_ on the _Cavitation_ tab on the _Thresholds_ page

### 6.5.5 Monitoring

Enable and launch cavitation monitoring in the same way as for other CBM functions, such as stator, load, and sensors.

The cavitation function monitors all events that cause extra turbulence in the pump relative to data recorded during baseline. Examples of typical events causing extra turbulence are:

- cavitation due to low NPSH

- cavitation due to insufficient flow or recirculation

- air bubbles intake by swirls or vortex, or due to puncture in sealings or pipes

- presence of solids in the liquid

Long pipes and complex hydraulic systems occasionally exhibit resonances and pressure pulsation, which consequently lead to more vibration and turbulent operation of pumps, leading to possible detection of cavitation.

There are several fluctuations which affect cavitation detection:

- Speed fluctuation, meaning changes or variation in pump speed.

- Load fluctuation, meaning changes or variation in load current.

- Grid fluctuation, meaning variation of either grid voltage magnitude or frequency.

<span id="page-48"></span>

As these events may disturb the cavitation signature, a supervision algorithm monitors the fluctuations and raises an internal signal that puts the cavitation detection on hold. Putting the cavitation detection on hold avoids false-positive warnings at the expense of keeping the cavitation signature at standstill at the last known good value before the event. The events are reported in index [6] Cavitation in parameter 45-01 Status.

The thresholds used for supervising the fluctuations are set in parameter 45-83 Fluctuation Limits. Increasing the limits puts the cavitation detection on hold less often, but increases the risk of disturbing the cavitation signature, which leads to false warnings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>45-83.1</td><td>Speed Fluctuation Limits</td><td>The default value is 0.1</td></tr>
<tr><td>45-83.2</td><td>Load Fluctuation Limits</td><td>The default value is 1.5</td></tr>
<tr><td>45-83.3</td><td>Grid Fluctuation Limits</td><td>The default value is 3.0</td></tr>
</table>
</div>

Index [6] Cavitation in parameter 45-01 Status shows the status of the cavitation monitoring function. The status value shows different events that can interfere with monitoring and appropriate resolutions. To see status value information of various functions, refer to chapter _9 Parameter Descriptions_ .

### 6.5.6 How to Commission CBM Cavitation

Commission each pump separately, even pumps with identical nameplates. The reason is that even though the pumps look identical, they may differ in, for example, wear-and-tear, impeller characteristics, and location in the installation layout.

**1.** Ensure that the pump works within the correct operating area.

**2.** Check the readout of the cavitation signature to ensure that it is within an acceptable range. The range must not be too low to be undetectable and not higher than 20–30 to be out of scale. Adjust the gain if necessary.

**3.** Perform the baseline.

   - Baseline run, which is more analytical but may not always be possible due to restrictions on the production line.

   - Online baseline, which is more practical, but may not cover the entire speed range.

**4.** Generate thresholds.

   - **a.** Check if there are areas in the dataset with sudden increase in cavitation signature, which identify higher turbulence.

   - **b.** Investigate if the higher turbulence is a normal situation, or if there is an actual presence of cavitation.

**5.** Enable monitoring.

   - **a.** Fine-tune the thresholds if the detection is too sensitive, being too close to the thresholds.

   - **b.** If necessary, fine-tune the fluctuation limits to address the issues that create the speed/load/grid fluctuations.

### 6.5.7 Fieldbus Communication - Cavitation

The following parameters can be read via a fieldbus by setting bits 2–19 to 1 of the following options:

- Parameter 12-22.2 Process Data Config Read:

- Parameter 12-22.3 Process Data Config Read:

The fieldbus can also be used to control the drive from a remote-control system. See the warning and alarm codes in <u>7.2.9 Alarm and Warning Words - CBM SWF.</u>

### 6.5.8 Alarm and Warning Words - CBM Cavitation

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Number, parameter 18-67 Alarm Word 4, and parameter 18-68 Warning Word 4. The alarm and warning numbers are shown in the LCP and saved in the drive logs.

<span id="page-49"></span>

**Table 18: Alarm and Warnings Register**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarm or warning overview</strong></th><th><strong>Alarm number Parameter 18-55</strong></th><th><strong>Warning number Parameter 18-56</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Alarm</td><td>517</td><td>–</td><td>0x2</td><td>–</td><td>Cavitation Alarm</td></tr>
<tr><td>Warning S2</td><td>–</td><td>507</td><td>–</td><td>0x200</td><td>Cavitation Warning S2</td></tr>
<tr><td>Warning S1</td><td>–</td><td>517</td><td>–</td><td>0x100</td><td>Cavitation Warning S1</td></tr>
<tr><td>Cavitation Thld at Max/Min</td><td>–</td><td>527</td><td>–</td><td>–</td><td>Cavitation thresh-olds at maxi-mum/minimum</td></tr>
</table>
</div>

<u>Table 19</u> shows the alarm and warning conversion. The conversion for bit, hexadecimal, and decimal are listed for parameter 18-67 Alarm Word 4 and parameter 18-68 Warning Word 4.

**Table 19: Alarm and Warning Conversion Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hexadecimal</strong></th><th><strong>Decimal</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th></tr>
<tr><td>2</td><td>0x2</td><td>2</td><td>0x2</td><td>–</td></tr>
<tr><td>9</td><td>0x100</td><td>256</td><td>–</td><td>0x100</td></tr>
<tr><td>10</td><td>0x2020</td><td>512</td><td>–</td><td>0x200</td></tr>
<tr><td>9,10</td><td>0x300</td><td>768</td><td>–</td><td>0x300</td></tr>
</table>
</div>

## 6.6 Cavitation Control

### 6.6.1 Description

Cavitation control reduces the cavitation level by lowering the pump speed. The pump changes its operating point, which may affect production output, but avoids all the negative side effects of cavitation.

Cavitation control receives internal feedback from the CBM cavitation detection function. Once this feature is enabled via parameter 48-00 Function, the cavitation control checks if there is any CBM warning of cavitation. When cavitation is detected, it starts regulating the speed.

The pump speed is changed with the value defined in parameter 48-02 Step Change in Speed. The speed decreases with this step size as long as a cavitation warning is present. After the cavitation warning disappears, the speed increases towards the actual speed reference. The first increasing steps are of gradual increase in magnitude, eventually reaching the defined value. The reason is to allow a smooth return and avoid overshoots when transitioning from the decreasing to increasing speed.

The change in speed is done periodically at the discrete time step defined in parameter 48-03 Step Time. The value must be equal to or greater than any of the CBM timers defined in parameter 46-12.6 Warning S1 Time or parameter 46-11.6 Warning S2 Time. This ensures a proper update rate of the feedback signal for the speed control process of cavitation control.

Parameter 48-04 Return to Reference configures what happens after cavitation disappears. When the parameter is set to [1] Yes, the speed increases towards the actual speed reference.

When set to [0] No, the speed remains at the last value that avoided the cavitation. Further occurrence of cavitation reduces the speed even further and stays again at the last value avoiding cavitation. This selection is useful when the intention is to avoid cavitation for the moment, but investigate the reasons later when allowed. A later investigation may consist of servicing the hydraulic system, filters, valves, pipes, and so on.

<span id="page-50"></span>

The cavitation control decreases the speed but is limited to a lower limit as defined in parameters 48-05 Minimum Speed [RPM] and 48-06 Minimum Speed [Hz]. Setting these parameters correctly is important for the correct operation of the cavitation control. Its value must not be lower than any of the values set in:

- parameter 4-11 Motor Speed Low Limit [RPM]

- parameter 3-02 Minimum Reference

- parameter 45-26 CBM Baseline Min Speed

Failure to configure cavitation control properly may cause irregular behavior of the pump control.

Each time the cavitation control takes control of the speed, the LCP shows an appropriate message to inform about the control: _Hand On Cavit Ctrl ref_ for local reference or _Auto On Cavit Ctrl ref_ for remote reference.

This information is also available in parameter 48-01 Stauts, which can be read via fieldbus.

### 6.6.2 Practical Aspects in Cavitation Control

#### Autonomy and integration

Cavitation control is a useful alternative to standalone or lower-complexity pump applications where the pump is not integrated with plant controllers, PLCs, or remote-control systems. It acts as a local controller in the drive having the control autonomy to avoid cavitation.

Examples are applications with standalone pumps used for agriculture, or pumps in remote areas lacking the necessary communication infrastructure.

![](_img/p0050-12.png){width=683px}

**Figure 11: Application of Cavitation Control as a Standalone Autonomous Function in the Drive**

Cavitation control can also be integrated with a process controller if the controller allows the drive to regulate the pump speed, which means changing the process output. The process controller can take control of the drive at any time by the following handshake, as illustrated in <u>Figure 12:</u>

- The process controller can overwrite parameter 48-00 Function to disable at any time via remote fieldbus command, thus disabling cavitation control and its action. The speed returns to the actual speed reference. This allows the process controller to take over control of the pump system. It can also enable cavitation control via the same parameter when needed.

- The process controller is informed about the status of the cavitation control by continuously polling parameter 48-01 Status. For more information on cavitation parameters, refer to 9.4.1 <u>48-0* Cavitation Control.</u>

The process controller maintains the controllability of the entire system all the time by enabling/disabling the cavitation control when needed.

<span id="page-51"></span>

![](_img/p0051-01.png){width=682px}

**Figure 12: Integration of Cavitation Control with Process Controller**

##### Limited data points in baseline

Cavitation control can only regulate the pump speed within the speed intervals that have valid thresholds. A particular case may appear with online baseline when the pump runs at only a few speeds. The speeds are not necessarily close neighbors, thus leaving gaps in the baseline speed data points.

<u>Figure 13 shows an example where the pump ran at only 2 speed areas during online baseline namely 2600–3000 RPM, and 3200–</u> 3500 RPM. The other intervals are not covered, therefore the thresholds generation automatically sets the intervals at a maximum limit of 100. The CBM monitoring only reports cavitation warnings inside the 2 speed regions, which means that cavitation control only works in these 2 isolated areas. The interval 3000–3200 RPM represents a gap which the cavitation control cannot pass over.

![](_img/p0051-06.png){width=682px}

**Figure 13: Result of Online Baseline with Pump Working Inside 2 Speed Areas**

A workaround for the issue with gaps between speed regions is to set the thresholds for the missing speeds manually. Setting the thresholds manually creates a continuously larger speed interval with well-defined values for thresholds. The larger speed interval allows cavitation control to act on the entire speed range from 2600–3500 RPM. <u>Figure 14</u> shows the result of using manually set thresholds.

<span id="page-52"></span>

![](_img/p0052-02.png){width=683px}

**Figure 14: Result After Manually Set Thresholds for Cavitation Control**

<span id="page-53"></span>
