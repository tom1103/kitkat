# 2 Introduction to Condition-based Monitoring

## 2.1 System Requirements and Compatibility

To enable condition-based monitoring and have the monitoring functioning efficiently, verify the following software compatibility and system requirements.

**NOTE:** Be sure to download the latest version of the condition-based monitoring software to make sure that the new updates are included. Also, ensure to update VLT® Motion Control Tool MCT 10 and the condition-based monitoring plugin for efficient commissioning and monitoring.

##### VLT® products and software compatibility for condition-based monitoring

**Table 3: Compatible Products and Software Versions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>VLT® product</strong></th><th><strong>Minimum software version</strong></th></tr>
<tr><td>VLT® HVAC Drive FC 102</td><td>6.01</td></tr>
<tr><td>VLT® Refrigeration Drive FC 103</td><td>2.X0</td></tr>
<tr><td>VLT® AQUA Drive FC 202</td><td>3.80</td></tr>
<tr><td>VLT® AutomationDrive FC 302</td><td>8.X0</td></tr>
<tr><td>VLT® Motion Control Tool MCT 10</td><td>5.21</td></tr>
</table>
</div>

##### Control card compatibility for condition-based monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Control card version</strong></th><th><strong>Compatibility</strong></th><th><strong>Identification of control card version</strong></th><th><strong>Production Identification</strong></th></tr>
<tr><td>MKII</td><td>Yes</td><td>White USB</td><td>CW18 Y2018 or later</td></tr>
<tr><td>MKI</td><td>No</td><td>Black USB</td><td>CW17 Y 2018 or earlier</td></tr>
<tr><td>MI</td><td>No</td><td>Black USB</td><td>N/A</td></tr>
</table>
</div>

MKII control card is required to enable the license code functions.

Contact a local Danfoss sales partner to determine the possibility of upgrading a VLT® product with a new control card to activate the license code function.

##### Stator winding monitoring compatibilities

**Table 4: Control Mode for Stator Winding Monitoring Function**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Control mode</strong></th><th><strong>Compatibility</strong></th></tr>
<tr><td>VVC+</td><td>Yes</td></tr>
<tr><td>U/f</td><td>No</td></tr>
<tr><td>Flux</td><td>Yes</td></tr>
</table>
</div>

**Table 5: Motor Types for Stator Winding Monitoring Function**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Motor type</strong></th><th><strong>Compatibility</strong></th></tr>
<tr><td>Induction</td><td>Yes</td></tr>
<tr><td>PM, non-salient SPM</td><td>Yes</td></tr>
<tr><td>PM, salient IPM</td><td>Yes</td></tr>
</table>
</div>

<span id="page-13"></span>

**Table 5: Motor Types for Stator Winding Monitoring Function - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Motor type</strong></th><th><strong>Compatibility</strong></th></tr>
<tr><td>SynRM</td><td>No</td></tr>
<tr><td>PMaSynRM</td><td>No</td></tr>
</table>
</div>

##### Filters for stator winding monitoring function

**Table 6: Compatible Filters for Stator Winding Function**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Filter name</strong></th><th><strong>Compatibility</strong></th><th><strong>Description</strong></th></tr>
<tr><td>VLT® dU/dt Filter MCC 102</td><td>Yes</td><td rowspan="3">Baseline must be run with the filter.<br>If the filter is installed later, make sure that a new baseline is generated.</td></tr>
<tr><td>VLT® Sine-Wave Filter MCC 101</td><td>Yes</td></tr>
<tr><td>VLT® All-Mode Filter MCC 201</td><td>Yes</td></tr>
</table>
</div>

##### Sensor configurations and additional analog inputs

Condition-based monitoring uses external sensors to obtain data. These external sensors are connected to the AC drive via analog inputs (AI).

The feature supports 4 sensor inputs and the basic hardware only includes 2 AIs. Request an options module to obtain the full value of condition-based sensor monitoring.

To facilitate the addition of more sensors, or when embedded analog inputs are used, configure the following options to extend the analog inputs.

**Table 7: Options and Analog Input Configurations**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option type</strong></th><th><strong>Number of AI</strong></th><th><strong>Name of AI on the board</strong></th></tr>
<tr><td>VLT® General Purpose I/O MCB 101</td><td>2</td><td>30/11, 30/12</td></tr>
<tr><td>VLT® Analog I/O MCB109</td><td>3</td><td>42/1, 42/3, 42/5</td></tr>
<tr><td>VLT® Sensor Input MCB 114</td><td>1</td><td>48/2</td></tr>
<tr><td>VLT® Programmable I/O MCB 115</td><td>3</td><td>X49/7+8, X49/9+10, X49/11+12</td></tr>
</table>
</div>

##### Fieldbus support in condition-based monitoring

**Table 8: Fieldbus and Product Compatibility for Condition-based Monitoring**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option name</strong></th><th><strong>Status of condition-based monitoring sup-port</strong></th><th><strong>Slot</strong></th><th><strong>FC 102</strong></th><th><strong>FC 103</strong></th><th><strong>FC 202</strong></th><th><strong>FC 302</strong></th><th><strong>FCD 302</strong></th></tr>
<tr><td>Modbus RTU</td><td>Yes</td><td>RS-485</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>BACnet MS/TP</td><td>Yes</td><td>RS-485</td><td>x</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Metasys N2</td><td>Yes</td><td>RS-485</td><td>x</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>VLT® PROFIBUS DP MCA 101</td><td>Yes, with basic PCD value exchange.</td><td>A</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>VLT® De-viceNet MCA 104</td><td>Yes, with basic PCD value exchange.</td><td>A</td><td>x</td><td>–</td><td>x</td><td>x</td><td>–</td></tr>
<tr><td>VLT® CANopen MCA 105</td><td>Yes, with basic PCD value exchange.</td><td>A</td><td>–</td><td>–</td><td>–</td><td>x</td><td>–</td></tr>
</table>
</div>

<span id="page-14"></span>

**Table 8: Fieldbus and Product Compatibility for Condition-based Monitoring - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option name</strong></th><th><strong>Status of condition-based monitoring sup-port</strong></th><th><strong>Slot</strong></th><th><strong>FC 102</strong></th><th><strong>FC 103</strong></th><th><strong>FC 202</strong></th><th><strong>FC 302</strong></th><th><strong>FCD 302</strong></th></tr>
<tr><td>AK-LonWorks MCA 107 for ADAP-Kool</td><td>No</td><td>A</td><td>–</td><td>x</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>LonWorks MCA 108</td><td>No</td><td>A</td><td>x</td><td>x</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>VLT® BACnet MCA 109</td><td>No</td><td>A</td><td>x</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>VLT® PROFINET MCA 120</td><td>Yes, with basic PCD value exchange.</td><td>A</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>VLT® EtherNet/IP MCA 121</td><td>Yes</td><td>A</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>VLT® Modbus TCP MCA 122</td><td>Yes</td><td>A</td><td>x</td><td>–</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>VLT® POWER-LINK MCA 123</td><td>No</td><td>A</td><td>–</td><td>–</td><td>–</td><td>x</td><td>x</td></tr>
<tr><td>VLT® EtherCAT MCA 124</td><td>Yes</td><td>A</td><td>–</td><td>–</td><td>–</td><td>x</td><td>x</td></tr>
<tr><td>VLT® BACnet/IP MCA 125</td><td>Yes</td><td>A</td><td>x</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

In the preceding table:

- x indicates that the VLT® product supports the fieldbus protocol.

- - indicates that the VLT® product does not support the fieldbus protocol.

For more information on fieldbus integration with condition-based monitoring, see _Fieldbus Integration for Condition-based Monitoring_ .

For more information on the slots, see the VLT® product design guide.

## 2.2 Overview of Condition-based Monitoring

Condition-based monitoring in Danfoss VLT® drives enables continuous checking of the condition and performance of the application to detect potential mechanical, motor, or application failures before an actual failure occurs. Furthermore, it enables planning of service and maintenance when needed.

Benefits of installing the condition-based monitoring firmware:

- Reduces unexpected downtime.

- Eliminates unexpected halts in production.

- Optimizes maintenance.

- Reduces the spare part stock inventory.

- Optimizes production processes.

<span id="page-15"></span>

##### Condition-based monitoring functions

There are 5 functions in condition-based monitoring. All the functions can be enabled at the same time for monitoring functions performed by the drive.

- **Motor stator winding monitoring:** For this type of monitoring capability, an additional equipment is not required. The motor current signature (inter-turn short circuit or unbalance in motor winding) is detected in the drive. Damage caused by motor stator winding isolation occurs over a period. When more winding turns are impacted, the overcurrent protection is activated due to extensive heating and stops the motor

- **Load envelope:** For this type of monitoring capability, an additional equipment is not required. Mechanical load of an application is monitored by comparing the current load curve with the expected load curve based on data gathered during commissioning. During monitoring, overload and underload deviations, which occur in applications, are detected.

- **Sensor monitoring:** For this type of monitoring capability, install sensors. Sensors improve the monitoring quality by including the relation to the speed of the machine/application. Although any type of sensor can be selected, vibration sensors are typically used to monitor unbalanced misalignments, looseness, or resonance problems via RMS sensors, or bearing problems via peak-peak sensors.

- **Cavitation monitoring:** For this type of monitoring capability, an additional equipment is not required. Cavitation produces turbulence, which creates a distinctive signature in the motor current. The algorithm compares the actual cavitation signature against user-defined threshold levels. If the values exceed the set thresholds for a predefined time, the event is flagged as cavitation. For more details on cavitation, refer to chapter _6 Condition-based Monitoring of Cavitation_ .

- **Sine-wave filter monitoring:** For this type of monitoring capability, an additional equipment is not needed. The advanced control generates a specific excitation and reads the resulting signature from the current and voltage signals. By using this method, the drive determines changes in capacitance by comparing the present value to a baseline value recorded during the initial operational life, and triggers warnings based on user-defined thresholds. For more details on sine-wave filter monitoring, refer to chapter _7 Condition-based Monitoring of Sine-wave Filters_ .

**NOTE:** The ISO 10816 standard provides guidance for evaluating vibration severity for machines operating within 10– 200 Hz of frequency range. The standard shall be complied with before commissioning of vibration monitoring functions.

## 2.3 Condition-based Monitoring Workflow

### 2.3.1 Commissioning Condition-based Monitoring

Before starting the commissioning of condition-based monitoring, ensure that the system is configured (installed and commissioned) for normal operation of the drive.

Next, generate the baseline operation of the application. The drive records the baseline to understand how the application operates in the different monitoring functions and speed ranges.

After the baseline recording, the drive generates the thresholds levels for future monitoring of the selected functions. If the thresholds are already known by the installers, these levels can be programmed directly into the drive. This excludes the stator winding which needs a baseline to operate correctly. The installers define the baseline recording period. Depending on the complexity of the application, it can take from 2 h to 6 months.

<u>Figure 2</u> depicts the 2 ways to commission condition-based monitoring in a drive.

<span id="page-16"></span>

![](_img/p0016-01.png){width=683px}

**Figure 2: Condition-based Monitoring Workflow Overview**

### 2.3.2 Step 1: Baseline Configuration

When commissioning a drive for condition-based monitoring, first configure the baseline, which is essential for the commissioning. A baseline signature is required to determine any deterioration in the stator winding, load operating point, or vibration/sensor level of the application. A baseline is recorded for each of the CBM functions, regardless of enabling the function.

There are 3 ways to generate a baseline:

- **Baseline Run:** The drive takes control of the motor speed as defined and measures the recorded signal values. This baseline generation is only applicable for applications operating from minimum to maximum speed, independent of the connected elements in the application. Depending on the load conditions, it is not always possible to execute the baseline run, for example, when the load does not allow it.

- **Online Baseline:** In this method, the baseline is created by the operation of the application. The signal values, which the drive uses, and the condition-based monitoring records, form the baseline. The operation of the application defines the operation speeds and is successful to collect values for all speed intervals. The baseline information is collected independently of the operating mode (manual or automatic) and stops when reaching the defined window, or at user-interruption.

As illustrated in the graph below, a baseline is split into 20 speed intervals, where each of the application data are recorded. Starting with the user-defined minimum and ending with the maximum speed. 20 speed points define each time a new speed interval starts and end with the maximum speed.

![](_img/p0016-09.png){width=683px}

**Figure 3: Baseline Curve with Speed Points**

### 2.3.3 Step 2: Sensor Configuration

Vibration monitoring requires installation of an external vibration transmitter. The sensor is connected via an analog input using, for example, terminal 53 or terminal 54. When using these terminals, make sure to scale correctly. For AI53 S201 to ON = mA and for AI54 switch S202 to ON = mA.

Condition-based monitoring allows including any sensor type which can provide an analog input for monitoring, where speed variation also plays a role in the monitoring. Currently, it is possible to use vibration, flow, and pressure as signal types in conditionbased monitoring. Typically, vibration sensors are installed in most applications where condition-based monitoring is introduced, and therefore, this guide focuses more on vibration sensors.

Make sure to configure the correct scaling by using the parameters in parameter group 6-1* Analog Input 1.

<span id="page-17"></span>

For example, when terminal AI53 is used, configure the following:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID and name</strong></th><th><strong>Example values</strong></th></tr>
<tr><td>Parameter 6-12 Terminal 53 Low Current</td><td>4 mA</td></tr>
<tr><td>Parameter 6-13 High Current</td><td>20 mA</td></tr>
</table>
</div>

If these terminals are in use for other equipment, it is possible to extend the analog input with extension options. For information on extension options, see the selection guide.

### 2.3.4 Step 3: Threshold Generation

##### Defining or setting the threshold values

Thresholds for warnings and alarms are typically created on the recorded baseline values because condition-based monitoring should provide early information on changes over time to secure maximum uptime. To ensure a correct and stable operation, the selection of threshold values is evaluated against the collected baseline values, as the baseline may indicate an unstable operation of the application. Such unstable operation may cause warnings shortly after enabling condition-based monitoring.

**NOTE:** Thresholds are also generated manually based on earlier conclusions or standards in vibration applications. **Stator winding monitoring** is considered as a special scenario because of the following reasons:

- AMA must be performed before starting a baseline recording.

- The condition-based monitoring default threshold generation and selection of parameters must not be changed.

All other selections of threshold values depend on the application. Therefore, user-knowledge is needed for setting up the CBM monitoring correctly.

There are 4 methods of threshold generation.

- **Absolute:** This method is the most common method when the equipment values are already known. The threshold has a fixed value irrespective of the measured baseline value. For example, when the operator knows the absolute limit for the equipment, an absolute value is set for the alarm threshold. If vibration monitoring occurs, the limit values described in standards such as ISO 10816/20816 can be used for the alarm threshold as an absolute value. Absolute values also mean manual configuration of the thresholds values when the values are directly entered into the thresholds parameters.

- **Offset:** This method of setting threshold values requires understanding of the application and baseline values. The threshold depends on the baseline value to which a user-defined offset is considered in the threshold configuration. Setting a very low or high value leading to false positives is a risk when using this method. False settings can cause irresponsive monitoring, even if faults occur.

- **Factor:** This method is easier to use compared to offset because it does not require in-depth application knowledge. The threshold depends on the baseline value which is multiplied by a factor. For example, the threshold value may be 150% of the baseline. Setting a very high threshold is a risk when using this method of threshold calculation.

- **Manual configuration:** In this method, baseline values are configured manually into the drive. This method is relevant when the baseline values are defined based on previous experience, and the values are configured in the drive.

**NOTE:** For new installations, ISO 20816 recommends a wear-in period before taking a baseline measurement.

### 2.3.5 Step 4: Alarms and Warnings

In condition-based monitoring, it is possible to define activation stages for warnings and alarms for each feature. The interpretation of faults and warning color codes are as follows:

<span id="page-18"></span>

**Green:** Condition-based monitoring did not observe operation conditions where actual values have crossed defined thresholds levels. There are no alarms or warnings.

**Yellow:** First indication of warning-stage 1 is visible, and Stage 1 warning is also shown as _Stage 1 Warning (S1)_ . The Stage 1 warning is a notification to plan for maintenance operations. In this stage, condition-based monitoring operations continue.

**Orange:** Clear indication of warning-stage 2 is visible and is also shown as _Stage 2 Warning (S2)_ . The Stage 2 warning is a notification to act as soon as possible before the warning becomes critical.

**Red:** A critical fault has occurred and stopped the drive. Condition-based monitoring still continues.

![](_img/p0018-05.png){width=683px}

**Figure 4: Alarm and Warning Stages**

For more information, see _Appendix_ .

## 2.4 Ordering Condition-based Monitoring in Drives

### 2.4.1 Activation of Condition-based Monitoring

Condition-based monitoring can be activated at the factory when a new drive is ordered. It is also possible to activate condition-based monitoring on existing VLT® products using a license code.

When a license code is activated, it can be seen in the parameters in parameter groups 45-** Condition-based Monitoring, 46-** CBM Adv. Thresholds, 47-** CBM Baseline Data, and 48-** CBM Applications. These parameters are visible in the LCP, in VLT® Motion Control Tool MCT 10, or in the fieldbus when the license code is activated. For further information on specific license codes for each VLT® product, refer to the product-specific selection guide.

##### Identifying license code information

Use parameter group 15-** Drive Information to identify license code information.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number and name</strong></th><th><strong>License enabled at the factory</strong></th><th><strong>License activated by customer (retrofit)</strong></th></tr>
<tr><td>Parameter 15-44 Ordered Typecode String</td><td>LX1X</td><td>SXXX</td></tr>
<tr><td>Parameter 15-45 Actual Typecode String</td><td>LX1X</td><td>LX1X</td></tr>
<tr><td>Parameter 50-00 License Installed</td><td>CBM</td><td>CBM</td></tr>
</table>
</div>

### 2.4.2 Ordering Condition-based Monitoring License from Factory

For the license code to be activated at the factory, the information has to be entered during product selection in the configurator.

##### Procedure

**1.** Go to the configurator in <u>[Danfoss Product Store.](https://store.danfoss.com/en/Drives/Drives-Configurators/c/CFH_17055575)</u>

**2.** Click the symbol corresponding to _Software Release_ to open software release selections.

<span id="page-19"></span>

![](_img/p0019-01.png){width=395px}

**3.** Select _LX1X Condition Based Monitoring CBM_ .

### 2.4.3 Ordering Condition-based Monitoring of Sine-wave Filter Capacitors

Provide a license to enable CBM of sine-wave filter capacitors. This license differs from the standard CBM license, LX1X. Licenses can be installed either as standalone or over an existing license. The result is cumulative. For example, installing LX2X over an existing LX1X license enables both features.

Enter the license code in parameter 50-01 License.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>License code</strong></th><th><strong>Code number</strong></th><th><strong>License name</strong></th><th><strong>CBM standard</strong></th><th><strong>CBM sine-wave filter</strong></th></tr>
<tr><td>LX2X</td><td>130S0013 (≤7.5 kW) 130S0014 (11–90 kW) 130S0015 (&gt;90 kW)</td><td>VLT Sinewave Filter Monitoring</td><td>–</td><td>✓</td></tr>
<tr><td>LX3X</td><td>130S0017 (≤7.5 kW) 130S0018 (11–90 kW) 130S0019 (&gt;90 kW)</td><td>VLT Condition Based Monitoring and Sinewave Filter Monitoring</td><td>✓</td><td>✓</td></tr>
</table>
</div>

### 2.4.4 License for Condition-based Monitoring of Cavitation

The cavitation function is part of the CBM standard package which requires a license. The standard package also contains functions such as:

- Stator winding

- Load

- Sensors

Both licenses LX1X and LX3X enable the cavitation function. The CBM license can be installed either as a standalone or over an existing license. The result is cumulative.

Enter the license code in parameter 50-01 License.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>License code</strong></th><th><strong>Code number</strong></th><th><strong>License name</strong></th><th><strong>CBM standard</strong></th><th><strong>CBM cavitation</strong></th><th><strong>CBM sine-wave filter</strong></th></tr>
<tr><td>LX1X</td><td>130S0001 (≤7.5 kW) 130S0002 (11–<br>90 kW)<br>130S0003 (&gt;90 kW)</td><td>VLT Condition Based Monitoring, stator winding, vibration, load envelope, and cavitation</td><td>✓</td><td>✓</td><td>–</td></tr>
<tr><td>LX11</td><td>130S0005 (≤7.5 kW) 130S0007 (11–<br>90 kW)<br>130R0008 (&gt;90 kW)</td><td>VLT Condition Based Monitoring and Cascade Control for FC 202</td><td>✓</td><td>✓</td><td>–</td></tr>
</table>
</div>

<span id="page-20"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>License code</strong></th><th><strong>Code number</strong></th><th><strong>License name</strong></th><th><strong>CBM standard</strong></th><th><strong>CBM cavitation</strong></th><th><strong>CBM sine-wave filter</strong></th></tr>
<tr><td>LX12</td><td>130S0001 (≤7.5 kW) 130S0002 (11–<br>90 kW)<br>130S0003 (&gt;90 kW)</td><td>VLT Condition Based Monitoring, stator winding, vibration, load envelope, and cavitation for VLT® AutomationDrive FC 302 with IMC.</td><td>✓</td><td>✓</td><td>–</td></tr>
<tr><td>LX3X</td><td>130S0017 (≤7.5 kW) 130S0018 (11–<br>90 kW)<br>130S0019 (&gt;90 kW)</td><td>VLT Condition Based Monitoring and Sine-wave Filter Monitoring</td><td>✓</td><td>✓</td><td>✓</td></tr>
</table>
</div>

### 2.4.5 Activating Condition-based Monitoring in Existing VLT® Drive Using MCT 10

For retrofit, licenses can be ordered from the regional sales office. See <u>Table 3.</u>

**NOTE:** License codes are unique to a single drive. The license code cannot be used on multiple drives.

The license code contains 16 alphanumeric characters in the format (XXXX-XXXX-XXXX-XXXX).

**Procedure** After receiving the license code, perform the following steps:

**1.** Go to parameter group 50-** License.

**2.** Stop polling. Press the button as shown in the figure.

**Figure 5: Stop Polling**

**3.** Go to parameter 50-01 License Code using the LCP or VLT® Motion Control Tool MCT 10.

<span id="page-21"></span>

**4.** Enter the license code in parameter 50-01 License Code, instead of 0000-0000-0000-0000.

![](_img/p0021-02.png){width=638px}

After entering the license code using the LCP, parameter 50-01 License Code shows the following information.

- When the license is accepted by the drive, the LCP shows a confirmation. Restart the drive and MCT 10 to activate the features.  The parameter groups 45-** Condition-based Monitoring, 46 CBM Adv. Thresholds, 47-** CBM Baseline Data, and 48** CBM Applications are now available in LCP and in MCT 10.

When the license is accepted by the drive, the LCP shows a confirmation.

**5.** Restart the drive and MCT 10 to activate the features.

### 2.4.6 Enabling Condition-based Monitoring Features

This recommendation considers enabling condition-based monitoring with a single sensor installed on the drive.

**NOTE:** Danfoss recommends using VLT® Motion Control Tool MCT 10 with condition-based monitoring plug-in to easily enable condition-based monitoring. The control panel is preferred for minor adjustments or fine-tuning of the parameters.

<span id="page-22"></span>

**NOTICE**

Make sure to configure parameter 45-00 Function to generate [1] Warnings or [2] Warnings & Alarms, for proper functioning of condition-based monitoring features.

- The recommendation is to set [1] Warnings in parameter 45-00 Function. Setting [2] Warnings & Alarms in the parameter can cause the AC drive to trip as alarms stop the drive.

##### Procedure

**1.** Go to parameter group 45 -** Condition-based Monitoring.

**2.** Set the values to raise warnings for condition-based monitoring features, as described in the table.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Name</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-00.0</td><td>Function</td><td>[1] Warning</td><td>Set the value for enabling stator monitoring.</td></tr>
<tr><td>45-00.1</td><td>Function</td><td>[1] Warning</td><td>Set the value for enabling load envelope.</td></tr>
<tr><td>45-00.2</td><td>Function</td><td>[1] Warning</td><td>Set the option for enabling sensor 1.</td></tr>
<tr><td>45-00.3</td><td>Function</td><td>[0] Off</td><td>Set the option for enabling sensor 2.</td></tr>
<tr><td>45-00.4</td><td>Function</td><td>[0] Off</td><td>Set the option for enabling sensor 3.</td></tr>
<tr><td>45-00.5</td><td>Function</td><td>[0] Off</td><td>Set the option for enabling sensor 4.</td></tr>
<tr><td>45-00.6</td><td>Function</td><td>[1] Warning</td><td>Set the option for enabling cavitation.</td></tr>
</table>
</div>

<span id="page-23"></span>
