# 4 Commissioning of Condition-based Monitoring

## 4.1 Commissioning Overview

This chapter describes the commissioning of condition-based monitoring from baseline creation to monitoring the system. Before performing any commissioning steps, the prerequisites are that the drive is installed, and the license code for condition-based monitoring is activated in the drive.

Danfoss Drives recommends using the VLT® Motion Control Tool MCT 10 condition-based monitoring plug-in for commissioning of condition-based monitoring. It is also possible to perform the commissioning using the LCP. The following sections in this chapter contain the following:

- Commissioning using MCT 10 condition-based monitoring plug-in.

- Commissioning using LCP.

- Threshold configuration guidelines.

Based on the MCT 10 version and activated license code, the plug-in is shown.

![](_img/p0026-09.png){width=683px}

**Figure 10: Condition-based Monitoring Plug-in**

Tips to consider for a successful baseline.

- During the time specified for the online baseline to be completed, the quality of the recorded value is evaluated.

- If the online baseline has recorded values within each of the 20 speed intervals, the baseline is successful.

- If auto generation of threshold is interrupted and the values are not recorded correctly, make a final evaluation of the baseline data and threshold values.

- A quality counter defines the numbers of recorded data which is needed to successfully auto generate threshold values. To avoid wrong information during monitoring, speed intervals that do not reach quality levels are automatically set to minimum and maximum threshold values.

## 4.2 Commissioning with MCT 10 Condition-based Monitoring Plug-in

**Prerequisites:**

- Ensure that the latest version of VLT® Motion Control Tool MCT 10 is installed.

- Ensure that the computer is connected to a powered-on AC drive that has an activated license code.

**NOTE:** The red highlights in the figure correspond to Danfoss recommended selections, and the blue highlights in the figure correspond to application values. These values can vary based on the application.

<span id="page-27"></span>

**NOTE:** It is recommended to perform a short baseline run to ensure that the baseline generation is working as expected, such as correct recording of sensor signals when online baseline starts.

Perform the following steps to set up condition-based monitoring in the drive.

**Procedure** :

**1.** Select _Online Baseline_ .

![](_img/p0027-05.png){width=198px}

**2.** Select minimum and maximum speed range using the slider or specify values in the textboxes.

The recommendation is to configure a speed window which relates to motor limitations. The motor speed is configured in parameter 4-11 Motor Speed Low Limit [RPM] and parameter 4-13 Motor Speed High Limit [RPM].

**NOTE:** For advanced baseline settings, the minimum speed can be set as 30% of nominal speed as failures in low speed measurement ranges are difficult to detect.

**3.** Specify the duration to capture baseline in the _Duration_ field.

It is recommended to specify at least _1 Week_ or more in the _Duration_ field.

<span id="page-28"></span>

|e30bi317.10|
|---|
|ome of the duration options and corresponding baseline run values are spec<br>**Online baseline**<br>**Baseline run**|
|2 Hours<br>1 Minute|
|4 Hours<br>2 Minutes|
|8 Hours<br>4 Minutes|
|1 Day<br>10 Minutes|
|2 Days<br>30 Minutes|
|5 Days<br>1 Hour|
|1 Week<br>2 Hours|
|2 Weeks|
|1 Month|
|2 Months|
|4 Months|
|6 Months|

Some of the duration options and corresponding baseline run values are specified in :

**4.** Specify the speed band in the _Speed step band, %_ field.

**NOTE:** Do not set the speed band to 0%. 0% is for niche applications.

![](_img/p0028-05.png){width=355px}

**5.** Configure vibration sensor information in the _Sensor source_ and _Sensor unit_ fields.

By default, no value is selected in the fields. If vibration sensors are not configured, press _Next_ .

**6.** Configure the minimum and maximum reference values in _AI53 minimum input_ , _AI53 maximum input_ , _AI54 minimum input_ , and _AI54 maximum input_ . Press _Next_ .

The recommended minimum and maximum values are 0 and 100, respectively, providing a reference of 0–100%.

<span id="page-29"></span>

![](_img/p0029-01.png){width=638px}

Make sure to provide the correct scaling either 0–20 mA or 4–20 mA. See _Sensor Configuration_ (optional).

**7.** Select an option to set the method of baseline configuration. Click _Next_ .

##### NOTE:

- ¢ The duration to finish online baseline execution can be within a period of 2 hours, 6 months, or 1 week.

- ¢ Creating a baseline before configuring monitoring settings requires an additional on-site visit to configure the threshold settings.

![](_img/p0029-07.png){width=638px}

**8.** To configure stator thresholds, configure settings in the _Stator_ tab.

**9.** Select the Danfoss recommended options (highlight in red).

**10.** Specify application values in the _Alarm_ and _Warnings_ fields (highlight in blue).

**NOTE:** The values in the figure do not imply specific application values. Ensure to enter values which suit the application. Following are the recommended application specific values for monitoring motor stator winding. See 4.4.1 <u>Application-specific Input for Monitoring Motor Stator Winding.</u>

![](_img/p0029-12.png){width=638px}

**11.** To configure load envelope threshold settings, click the _Load_ tab.

<span id="page-30"></span>

**12.** Select the Danfoss recommended options (highlight in red).

**13.** Specify the application-specific values in the _Alarms_ and _Warnings_ fields (highlight in blue).

**NOTE:** The values in the figure do not imply specific application values. Ensure to enter values which suit the application.

![](_img/p0030-04.png){width=639px}

**14.** To configure vibration monitoring threshold configurations, click the _Vibration 1_ tab.

**15.** Select Danfoss recommended options (highlight in red).

**16.** Specify application-specific values in the _Alarm_ and _Warnings_ fields (highlight in blue).

![](_img/p0030-08.png){width=639px}

**17.** Click _Create Baseline_ .

<span id="page-31"></span>

![](_img/p0031-01.png){width=638px}

**18.** To modify the duration during baseline creation, select the required timeline from the _Duration_ field.

![](_img/p0031-03.png){width=638px}

**19.** To stop the baseline creation, click _Stop Baseline Creation_ .

<span id="page-32"></span>

## 4.3 Recommended Parameter Setup using LCP or MCT 10

### 4.3.1 Step 1: Baseline Configuration

|**ID**|**Name**|**Value**|
|---|---|---|
|Parameter45-00.0|Function (Stator Winding Monitoring)|Select[1] Warningto configure a warning<br>for stator winding monitoring.|
|Parameter45-00.1|Function (Load Envelope)|Select[1] Warningto configure a warning<br>for load envelope.|
|Parameter45-00.2|Function (Sensor 1)|Select[1] Warningto configure a warning<br>for vibration monitoring.|
|Parameter45-00.3|Function (Sensor 2)|Select[0] Offto disable warnings or alarms<br>for vibration sensor 2.|
|Parameter45-00.4|Function (Sensor 3)|Select[0] Offto disable warnings or alarms<br>for sensor 3.|
|Parameter45-00.5|Function (Sensor 4)|Select[0] Offto disable warnings or alarms<br>for sensor 4.|
|Parameter45-00.6|Cavitation|Select[1] Warningto configure a warning<br>for cavitation monitoring.|
|Parameter45-24|Duration|Select[36] 1 week. Base this selection on<br>the application.|
|Parameter45-25|Online Speed Band|Select_5_. This selection is application<br>specific.|
|Parameter45-26|Minimum Speed|Configure the same value as specified in<br>parameter4-11 Motor Speed Low Limit<br>[RPM]|
|Parameter45-27|Maximum Speed|Configure the same value as specified in<br>parameter4-13 Motor Speed High Limit<br>[RPM]|
|Parameter45-20|Type|Select[2] Online Baseline.|

**Result:**

- Parameter 45-21 Status shows the baseline status.

- Parameter 45-22 Progress shows the baseline progress.

### 4.3.2 Step 2: Threshold Configuration for Stator Winding Monitoring

To configure warnings, set parameter 45-00.0 to [1] Warning.

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-30.0|Baseline Statistics|Set[3] Mean +/-3 Standard Deviation|
|Parameter45-31.0|Warning mode|[1] Offset|
|Parameter45-34.0|Warning S2|l<br>For motor sizes <22 kW, specify 4.00.|
|||l<br>For motor sizes >22 kW, specify 2.00|
|Parameter45-35.0|Warning S1|l<br>For motor sizes <22 kW, specify 2.00.<br>l<br>For motor sizes >22 kW, specify 1.00|

<span id="page-33"></span>

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter46-11.0|Warning S2 time|Specify 10.00|
|Parameter46-12.0|Warning S1 time|Specify 10.00|
|Parameter45-60|Active Threshold|Specify 0.05|
|Parameter45-61|Load Mode|For constant torque, specify[0] Absolute.<br>For variable torque, specify[1] Offset.|
|Parameter46-62|Load Threshold|For constant torque, specify 160. For<br>variable torque, specify 2.|

To configure alarms, set parameter 45-0.0 to [2] Alarm & Warning.

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-32.0|Alarm Mode|Set[1] Offset.|
|Parameter45-33.0|Alarm High|l<br>For motor sizes <22 kW, specify 6.00.|
|||l<br>For motor sizes 22 kW – <90 kW, specify|
|||4.00.|
|||l<br>For motor sizes ≥90 kW, specify 3.00.|
|Parameter46-10.0|Alarm time|Specify 10.00|

### 4.3.3 Step 3: Threshold Configuration for Load Envelope

To configure warnings, set parameter 45-00.1 Function to [1] Warning. Following are the recommended settings.

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-30.1|Baseline Statistics|Set[3] Mean +/-3 Standard Deviation|
|Parameter45-31.1|Warning mode|[1] Offset|
|Parameter45-34.1|Warning S2 High|Specify 30. The value in this parameter is<br>based on the application.|
|Parameter45-35.1|Warning S1 High|Specify 20. The value in this parameter is<br>based on the application.|
|Parameter45-36.1|Warning S1 Low|Specify 20. The value in this parameter is<br>based on the application.|
|Parameter45-37.1|Warning S2 Low|Specify 30. The value in this parameter is<br>based on the application.|
|Parameter46-11.1|Warning S2 Time|Specify 10.00.|
|Parameter46-12.1|Warning S1 Time|Specify 10.00.|
|Parameter46-13.1|Interpolation Type|Specify[0] Linear.|

To configure alarm, set parameter 45-00.1 Function to [2] Alarm & Warnings. Following are the recommended settings. When alarms are raised, the system operation is stopped.

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-00.1|Function (Load Envelope)|Set[2] Alarm & Warning|
|Parameter45-32.1|Alarm mode|[1] Offset|
|Parameter45-33.1|Alarm high|Specify 60.|

![](_img/p0033-09.png){width=701px}

<span id="page-34"></span>

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-38.1|Alarm low|Specify 60.|
|Parameter46-10.1|Alarm time|Specify 10.00.|

### 4.3.4 Step 4: Vibration Threshold Configuration

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-30.2|Baseline Statistics|Set[3] Mean+/- Standard Deviation|
|Parameter45-31.2|Warning mode|[1] Offset|
|Parameter45-34.2|Warning S2 High|Specify 1.52.|
|Parameter45-35.2|Warning S1 High|Specify 1.12.|
|Parameter46-11.2|Warning S2 time|Specify 10.00.|
|Parameter46-12.2|Warning S1 time|Specify 10.00.|
|Parameter46-13.2|Interpolation Type|Set[1] Linear.|

When parameter 45-00.1 Function is set to [2] Alarm & Warnings, following are the recommended settings. When alarms are raised, the system operation is stopped.

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-00.2|Function (Load Envelope)|Set[2] Alarm & Warning|
|Parameter45-32.2|Alarm mode|[1] Offset|
|Parameter45-33.2|Alarm high|Specify 60.|
|Parameter45-38.2|Alarm low|Specify 0.|
|Parameter46-10.2|Alarm time|Specify 10.00.|

### 4.3.5 Step 5: Cavitation Threshold Configuration

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-30.6|Baseline Statistics|Set[3] Mean+/- Standard Deviation|
|Parameter45-31.6|Warning mode|[1] Offset|
|Parameter45-34.6|Warning S2 High|Specify 4, adjusted based on the<br>application.|
|Parameter45-35.6|Warning S1 High|Specify 2, adjusted based on the<br>application.|
|Parameter46-11.6|Warning S2 time|Specify 10, adjusted based on the<br>application.|
|Parameter46-12.6|Warning S1 time|Specify 10, adjusted based on the<br>application.|
|Parameter46-13.6|Interpolation Type|Set[1] Linear.|

When parameter 45-00.1 Functionis set to [2] Alarm & Warnings, following are the recommended settings. When alarms are raised, the system operation is stopped.

<span id="page-35"></span>

|**Parameter number**|**Parameter name**|**Description and setting**|
|---|---|---|
|Parameter45-00.6|Function (Load Envelope)|Set[2] Alarm & Warning|
|Parameter45-32.6|Alarm mode|[1] Offset|
|Parameter45-33.6|Alarm high|Specify 20, adjusted based on the<br>application.|
|Parameter46-10.6|Alarm time|Specify 10, adjusted based on the<br>application.|

## 4.4 Threshold Configuration Guidelines

### 4.4.1 Application-specific Input for Monitoring Motor Stator Winding

**Table 9: Recommended Configurations for Monitoring Motor Stator Winding**

|**Parameter**|**Alarm or Warning**|**Motor Size < 22 kW**|**Motor Size 22 kW to**<br>**<90 kW**|**Motor Size 90 kW to**<br>**<355 kW**|**Motor Size 355 kW**<br>**and higher**|
|---|---|---|---|---|---|
|45-33.0 Alarm High|Alarm<sup>(1)(1)</sup>|6.00|4.00|3.00|3.00|
|45-34.0 Warning S2|Warning 2|4.00|2.00|2.00|2.00|
|High||||||
|45-35.0 Warning S1|Warning 1|2.00|1.00|1.00|1.00|
|High||||||

_1) By default, the setting should be disabled, as it stops system operation when the event occurs._

### 4.4.2 Application-specific Input for Vibration Monitoring

The following are the recommendation configurations for vibration monitoring.

**Table 10: Recommendation for Vibration Monitoring**

|**Zone**|**Part 3 (Ind**|**ustrial Mach**|**ines >15 kW**|**)**|**Part 7 (Pum**|**ps)**|||**Part 1 (R**|**est)**|
|---|---|---|---|---|---|---|---|---|---|---|
||**Rigid**||**Flexible**||**Category 1**|**(critical)**|**Category 2**<br>**cal)**|**(less criti-**|**Small/**<br>**Rigid**|**Large/**<br>**Flexible**|
||**<300 kW**|**>300 kW**|**<300 kW**|**>300 kW**|**<200 kW**|**>200 kW**|**<200 kW**|**>200 kW**|||
|Zone C<br>limit (mm/<br>s)|4.5|7.1|7.1|11|6.6|7.6|8.5|9.5|4.5|14.7|
|Zone B<br>limit (mm/<br>s)|2.8|4.5|4.5|7.1|4.0|5.0|5.1|6.1|1.8|9.3|
|Zone A<br>limit (mm/<br>s)|1.4|2.3|2.3|3.5|2.5|3.5|3.2|4.2|0.71|4.5|

<span id="page-36"></span>

**Table 10: Recommendation for Vibration Monitoring - (continued)**

|**Zone**|**Part 3 (Ind**|**ustrial Mach**|**ines >15 kW**|**)**|**Part 7 (Pu**|**mps)**|||**Part 1 (R**|**est)**|
|---|---|---|---|---|---|---|---|---|---|---|
||**Rigid**||**Flexible**||**Category 1**|**(critical)**|**Category 2**<br>**cal)**|**(less criti-**|**Small/**<br>**Rigid**|**Large/**<br>**Flexible**|
||**<300 kW**|**>300 kW**|**<300 kW**|**>300 kW**|**<200 kW**|**>200 kW**|**<200 kW**|**>200 kW**|||
|Vibration|0.7|1.125|1.125|1.775|1.0|1.25|1.275|1.525|0.45|2.325|
|Warning<br>Offset<br>(mm/2)|||||||||||
|Off-set %<br>for level 1<br>Example<sup>(1)(1)</sup>|2.8|4.5|4.5|7.1|4.0|5.0|5.1|6.1|1.8|9.3|

_1) Sensor range 25 mm/s._

<span id="page-37"></span>
