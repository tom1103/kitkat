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

|||e30bi317.10|
|---|---|---|

Some of the duration options and corresponding baseline run values are specified in :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Online baseline</strong></th><th><strong>Baseline run</strong></th></tr>
<tr><td>2 Hours</td><td>1 Minute</td></tr>
<tr><td>4 Hours</td><td>2 Minutes</td></tr>
<tr><td>8 Hours</td><td>4 Minutes</td></tr>
<tr><td>1 Day</td><td>10 Minutes</td></tr>
<tr><td>2 Days</td><td>30 Minutes</td></tr>
<tr><td>5 Days</td><td>1 Hour</td></tr>
<tr><td>1 Week</td><td>2 Hours</td></tr>
<tr><td>2 Weeks</td><td></td></tr>
<tr><td>1 Month</td><td></td></tr>
<tr><td>2 Months</td><td></td></tr>
<tr><td>4 Months</td><td></td></tr>
<tr><td>6 Months</td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Name</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Parameter 45-00.0</td><td>Function (Stator Winding Monitoring)</td><td>Select [1] Warning to configure a warning for stator winding monitoring.</td></tr>
<tr><td>Parameter 45-00.1</td><td>Function (Load Envelope)</td><td>Select [1] Warning to configure a warning for load envelope.</td></tr>
<tr><td>Parameter 45-00.2</td><td>Function (Sensor 1)</td><td>Select [1] Warning to configure a warning for vibration monitoring.</td></tr>
<tr><td>Parameter 45-00.3</td><td>Function (Sensor 2)</td><td>Select [0] Off to disable warnings or alarms for vibration sensor 2.</td></tr>
<tr><td>Parameter 45-00.4</td><td>Function (Sensor 3)</td><td>Select [0] Off to disable warnings or alarms for sensor 3.</td></tr>
<tr><td>Parameter 45-00.5</td><td>Function (Sensor 4)</td><td>Select [0] Off to disable warnings or alarms for sensor 4.</td></tr>
<tr><td>Parameter 45-00.6</td><td>Cavitation</td><td>Select [1] Warning to configure a warning for cavitation monitoring.</td></tr>
<tr><td>Parameter 45-24</td><td>Duration</td><td>Select [36] 1 week. Base this selection on the application.</td></tr>
<tr><td>Parameter 45-25</td><td>Online Speed Band</td><td>Select 5. This selection is application specific.</td></tr>
<tr><td>Parameter 45-26</td><td>Minimum Speed</td><td>Configure the same value as specified in parameter 4-11 Motor Speed Low Limit [RPM]</td></tr>
<tr><td>Parameter 45-27</td><td>Maximum Speed</td><td>Configure the same value as specified in parameter 4-13 Motor Speed High Limit [RPM]</td></tr>
<tr><td>Parameter 45-20</td><td>Type</td><td>Select [2] Online Baseline.</td></tr>
</table>
</div>

**Result:**

- Parameter 45-21 Status shows the baseline status.

- Parameter 45-22 Progress shows the baseline progress.

### 4.3.2 Step 2: Threshold Configuration for Stator Winding Monitoring

To configure warnings, set parameter 45-00.0 to [1] Warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-30.0</td><td>Baseline Statistics</td><td>Set [3] Mean +/-3 Standard Deviation</td></tr>
<tr><td>Parameter 45-31.0</td><td>Warning mode</td><td>[1] Offset</td></tr>
<tr><td>Parameter 45-34.0</td><td>Warning S2</td><td>• For motor sizes &lt;22 kW, specify 4.00.<br>• For motor sizes &gt;22 kW, specify 2.00</td></tr>
<tr><td>Parameter 45-35.0</td><td>Warning S1</td><td>• For motor sizes &lt;22 kW, specify 2.00.<br>• For motor sizes &gt;22 kW, specify 1.00</td></tr>
</table>
</div>

<span id="page-33"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 46-11.0</td><td>Warning S2 time</td><td>Specify 10.00</td></tr>
<tr><td>Parameter 46-12.0</td><td>Warning S1 time</td><td>Specify 10.00</td></tr>
<tr><td>Parameter 45-60</td><td>Active Threshold</td><td>Specify 0.05</td></tr>
<tr><td>Parameter 45-61</td><td>Load Mode</td><td>For constant torque, specify [0] Absolute. For variable torque, specify [1] Offset.</td></tr>
<tr><td>Parameter 46-62</td><td>Load Threshold</td><td>For constant torque, specify 160. For variable torque, specify 2.</td></tr>
</table>
</div>

To configure alarms, set parameter 45-0.0 to [2] Alarm & Warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-32.0</td><td>Alarm Mode</td><td>Set [1] Offset.</td></tr>
<tr><td>Parameter 45-33.0</td><td>Alarm High</td><td>• For motor sizes &lt;22 kW, specify 6.00.<br>• For motor sizes 22 kW – &lt;90 kW, specify 4.00.<br>• For motor sizes ≥90 kW, specify 3.00.</td></tr>
<tr><td>Parameter 46-10.0</td><td>Alarm time</td><td>Specify 10.00</td></tr>
</table>
</div>

### 4.3.3 Step 3: Threshold Configuration for Load Envelope

To configure warnings, set parameter 45-00.1 Function to [1] Warning. Following are the recommended settings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-30.1</td><td>Baseline Statistics</td><td>Set [3] Mean +/-3 Standard Deviation</td></tr>
<tr><td>Parameter 45-31.1</td><td>Warning mode</td><td>[1] Offset</td></tr>
<tr><td>Parameter 45-34.1</td><td>Warning S2 High</td><td>Specify 30. The value in this parameter is based on the application.</td></tr>
<tr><td>Parameter 45-35.1</td><td>Warning S1 High</td><td>Specify 20. The value in this parameter is based on the application.</td></tr>
<tr><td>Parameter 45-36.1</td><td>Warning S1 Low</td><td>Specify 20. The value in this parameter is based on the application.</td></tr>
<tr><td>Parameter 45-37.1</td><td>Warning S2 Low</td><td>Specify 30. The value in this parameter is based on the application.</td></tr>
<tr><td>Parameter 46-11.1</td><td>Warning S2 Time</td><td>Specify 10.00.</td></tr>
<tr><td>Parameter 46-12.1</td><td>Warning S1 Time</td><td>Specify 10.00.</td></tr>
<tr><td>Parameter 46-13.1</td><td>Interpolation Type</td><td>Specify [0] Linear.</td></tr>
</table>
</div>

To configure alarm, set parameter 45-00.1 Function to [2] Alarm & Warnings. Following are the recommended settings. When alarms are raised, the system operation is stopped.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-00.1</td><td>Function (Load Envelope)</td><td>Set [2] Alarm &amp; Warning</td></tr>
<tr><td>Parameter 45-32.1</td><td>Alarm mode</td><td>[1] Offset</td></tr>
<tr><td>Parameter 45-33.1</td><td>Alarm high</td><td>Specify 60.</td></tr>
</table>
</div>

![](_img/p0033-09.png){width=701px}

<span id="page-34"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-38.1</td><td>Alarm low</td><td>Specify 60.</td></tr>
<tr><td>Parameter 46-10.1</td><td>Alarm time</td><td>Specify 10.00.</td></tr>
</table>
</div>

### 4.3.4 Step 4: Vibration Threshold Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-30.2</td><td>Baseline Statistics</td><td>Set [3] Mean+/- Standard Deviation</td></tr>
<tr><td>Parameter 45-31.2</td><td>Warning mode</td><td>[1] Offset</td></tr>
<tr><td>Parameter 45-34.2</td><td>Warning S2 High</td><td>Specify 1.52.</td></tr>
<tr><td>Parameter 45-35.2</td><td>Warning S1 High</td><td>Specify 1.12.</td></tr>
<tr><td>Parameter 46-11.2</td><td>Warning S2 time</td><td>Specify 10.00.</td></tr>
<tr><td>Parameter 46-12.2</td><td>Warning S1 time</td><td>Specify 10.00.</td></tr>
<tr><td>Parameter 46-13.2</td><td>Interpolation Type</td><td>Set [1] Linear.</td></tr>
</table>
</div>

When parameter 45-00.1 Function is set to [2] Alarm & Warnings, following are the recommended settings. When alarms are raised, the system operation is stopped.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-00.2</td><td>Function (Load Envelope)</td><td>Set [2] Alarm &amp; Warning</td></tr>
<tr><td>Parameter 45-32.2</td><td>Alarm mode</td><td>[1] Offset</td></tr>
<tr><td>Parameter 45-33.2</td><td>Alarm high</td><td>Specify 60.</td></tr>
<tr><td>Parameter 45-38.2</td><td>Alarm low</td><td>Specify 0.</td></tr>
<tr><td>Parameter 46-10.2</td><td>Alarm time</td><td>Specify 10.00.</td></tr>
</table>
</div>

### 4.3.5 Step 5: Cavitation Threshold Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-30.6</td><td>Baseline Statistics</td><td>Set [3] Mean+/- Standard Deviation</td></tr>
<tr><td>Parameter 45-31.6</td><td>Warning mode</td><td>[1] Offset</td></tr>
<tr><td>Parameter 45-34.6</td><td>Warning S2 High</td><td>Specify 4, adjusted based on the application.</td></tr>
<tr><td>Parameter 45-35.6</td><td>Warning S1 High</td><td>Specify 2, adjusted based on the application.</td></tr>
<tr><td>Parameter 46-11.6</td><td>Warning S2 time</td><td>Specify 10, adjusted based on the application.</td></tr>
<tr><td>Parameter 46-12.6</td><td>Warning S1 time</td><td>Specify 10, adjusted based on the application.</td></tr>
<tr><td>Parameter 46-13.6</td><td>Interpolation Type</td><td>Set [1] Linear.</td></tr>
</table>
</div>

When parameter 45-00.1 Functionis set to [2] Alarm & Warnings, following are the recommended settings. When alarms are raised, the system operation is stopped.

<span id="page-35"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Parameter name</strong></th><th><strong>Description and setting</strong></th></tr>
<tr><td>Parameter 45-00.6</td><td>Function (Load Envelope)</td><td>Set [2] Alarm &amp; Warning</td></tr>
<tr><td>Parameter 45-32.6</td><td>Alarm mode</td><td>[1] Offset</td></tr>
<tr><td>Parameter 45-33.6</td><td>Alarm high</td><td>Specify 20, adjusted based on the application.</td></tr>
<tr><td>Parameter 46-10.6</td><td>Alarm time</td><td>Specify 10, adjusted based on the application.</td></tr>
</table>
</div>

## 4.4 Threshold Configuration Guidelines

### 4.4.1 Application-specific Input for Monitoring Motor Stator Winding

**Table 9: Recommended Configurations for Monitoring Motor Stator Winding**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Alarm or Warning</strong></th><th><strong>Motor Size &lt; 22 kW</strong></th><th><strong>Motor Size 22 kW to &lt;90 kW</strong></th><th><strong>Motor Size 90 kW to &lt;355 kW</strong></th><th><strong>Motor Size 355 kW and higher</strong></th></tr>
<tr><td>45-33.0 Alarm High</td><td>Alarm<sup>(1)(1)</sup></td><td>6.00</td><td>4.00</td><td>3.00</td><td>3.00</td></tr>
<tr><td>45-34.0 Warning S2 High</td><td>Warning 2</td><td>4.00</td><td>2.00</td><td>2.00</td><td>2.00</td></tr>
<tr><td>45-35.0 Warning S1 High</td><td>Warning 1</td><td>2.00</td><td>1.00</td><td>1.00</td><td>1.00</td></tr>
</table>
</div>

_1) By default, the setting should be disabled, as it stops system operation when the event occurs._

### 4.4.2 Application-specific Input for Vibration Monitoring

The following are the recommendation configurations for vibration monitoring.

**Table 10: Recommendation for Vibration Monitoring**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Zone</strong></th><th colspan="4"><strong>Part 3 (Industrial Machines &gt;15 kW)</strong></th><th colspan="4"><strong>Part 7 (Pumps)</strong></th><th colspan="2"><strong>Part 1 (Rest)</strong></th></tr>
<tr><td></td><td colspan="2"><strong>Rigid</strong></td><td colspan="2"><strong>Flexible</strong></td><td colspan="2"><strong>Category 1 (critical)</strong></td><td colspan="2"><strong>Category 2 (less criti-cal)</strong></td><td><strong>Small/Rigid</strong></td><td><strong>Large/Flexible</strong></td></tr>
<tr><td></td><td><strong>&lt;300 kW</strong></td><td><strong>&gt;300 kW</strong></td><td><strong>&lt;300 kW</strong></td><td><strong>&gt;300 kW</strong></td><td><strong>&lt;200 kW</strong></td><td><strong>&gt;200 kW</strong></td><td><strong>&lt;200 kW</strong></td><td><strong>&gt;200 kW</strong></td><td></td><td></td></tr>
<tr><td>Zone C limit (mm/s)</td><td>4.5</td><td>7.1</td><td>7.1</td><td>11</td><td>6.6</td><td>7.6</td><td>8.5</td><td>9.5</td><td>4.5</td><td>14.7</td></tr>
<tr><td>Zone B limit (mm/s)</td><td>2.8</td><td>4.5</td><td>4.5</td><td>7.1</td><td>4.0</td><td>5.0</td><td>5.1</td><td>6.1</td><td>1.8</td><td>9.3</td></tr>
<tr><td>Zone A limit (mm/s)</td><td>1.4</td><td>2.3</td><td>2.3</td><td>3.5</td><td>2.5</td><td>3.5</td><td>3.2</td><td>4.2</td><td>0.71</td><td>4.5</td></tr>
</table>
</div>

<span id="page-36"></span>

**Table 10: Recommendation for Vibration Monitoring - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Zone</strong></th><th colspan="4"><strong>Part 3 (Industrial Machines &gt;15 kW)</strong></th><th colspan="4"><strong>Part 7 (Pumps)</strong></th><th colspan="2"><strong>Part 1 (Rest)</strong></th></tr>
<tr><td></td><td colspan="2"><strong>Rigid</strong></td><td colspan="2"><strong>Flexible</strong></td><td colspan="2"><strong>Category 1 (critical)</strong></td><td colspan="2"><strong>Category 2 (less criti-cal)</strong></td><td><strong>Small/Rigid</strong></td><td><strong>Large/Flexible</strong></td></tr>
<tr><td></td><td><strong>&lt;300 kW</strong></td><td><strong>&gt;300 kW</strong></td><td><strong>&lt;300 kW</strong></td><td><strong>&gt;300 kW</strong></td><td><strong>&lt;200 kW</strong></td><td><strong>&gt;200 kW</strong></td><td><strong>&lt;200 kW</strong></td><td><strong>&gt;200 kW</strong></td><td></td><td></td></tr>
<tr><td>Vibration Warning Offset (mm/2)</td><td>0.7</td><td>1.125</td><td>1.125</td><td>1.775</td><td>1.0</td><td>1.25</td><td>1.275</td><td>1.525</td><td>0.45</td><td>2.325</td></tr>
<tr><td>Off-set % for level 1 Example<sup>(1)(1)</sup></td><td>2.8</td><td>4.5</td><td>4.5</td><td>7.1</td><td>4.0</td><td>5.0</td><td>5.1</td><td>6.1</td><td>1.8</td><td>9.3</td></tr>
</table>
</div>

_1) Sensor range 25 mm/s._

<span id="page-37"></span>
