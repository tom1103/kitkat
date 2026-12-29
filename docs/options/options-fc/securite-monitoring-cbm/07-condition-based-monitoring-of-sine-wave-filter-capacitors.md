# 7 Condition-based Monitoring of Sine Wave Filter Capacitors

## 7.1 Introduction

### 7.1.1 Overview

This chapter describes how to set up the Condition-based Monitoring - Sine-wave Filter (CBM-SWF) function for estimating capacitor degradation in sine-wave filters. The CBM-SWF functionality can be used on Danfoss and non Danfoss sine-wave filters, both newly installed filters and filters that are already in operation in the field.

![](_img/p0053-05.png){width=682px}

*Figure 15: Filter Capacitors Connected in Star Configuration (Y Connection)*

**Figure 16: Filter Capacitors Connected in Delta Configuration**

### 7.1.2 Functionality

Capacitors have an end-of-life (EOL) which is usually defined by critical parameters such as capacitance, ESR, or leakage current that are outside of the specified margins. When reaching EOL, the capacitor begins an irreversible change, and the risk of avalanche degradation increases exponentially. After passing the EOL point, it is difficult to predict the remaining lifetime. Although the capacitor may still be operating, its internal structure and materials have degraded, which poses a risk to the installation.

![](_img/p0053-09.png){width=682px}

**Figure 17: Degradation of Capacitor over Time**

<span id="page-54"></span>

The CBM-SWF function measures capacitor degradation using the internal sensors of the drive. The advanced control generates a specific excitation and reads the resulting signature from the current and voltage signals. Using this method, the Danfoss drive determines changes in capacitance by comparing the present value to a baseline value recorded during the initial operational life.

The following is needed:

- Baseline readings:

   - ¢ The signature of a healthy capacitor is detected and saved during the baseline process.

   - ¢ The baseline process compares the measurements against nameplate capacitance values.

   - ¢ The result is given as a percentage of the nameplate capacitance.

- Monitoring readings:

   - ¢ The signature of the capacitor is measured periodically while the CBM-SWF is in operation.

   - ¢ The algorithm calculates the degradation levels by comparing the actual signature against the baseline signature.

   - ¢ The result is given as a percentage of the baseline value.

Both the baseline and monitoring processes are initiated manually, but afterwards monitoring runs autonomously. During baseline and monitoring, various messages and information on the LCP or MCT 10 guide the user. The CBM function is capable of:

- estimating the percentage capacitance change of each of the 3 capacitors in the sine-wave filter.

- indicating compete disconnection of 1 or more capacitors.

- running autonomously, detecting and reporting capacitor degradation.

- providing warnings/alarms based on user-defined thresholds.

- providing the status of the function in different stages of execution.

- integration with LCP, MCT 10, digital I/Os, relay, and fieldbus communication.

### 7.1.3 Stages of CBM

#### 7.1.3.1 Baseline Measurement

Before filter monitoring can start, complete a baseline measurement. During this measurement, the sine-wave filter capacitance is measured. The baseline measurement estimates the actual installed capacitance as a percentage of the nameplate value specified in parameter 14-56 Capacitance Output Filter.

Accuracy is affected by the tolerance and known accuracies of both the filter capacitor and the filter inductor as specified in parameter 14-56 Capacitance Output Filter and parameter 14-57 Inductance Output Filter. Baseline measurements of new filters may have estimation errors within ±10% of the capacitor nameplate value. Tolerance errors tend to increase over time due to component aging and drift during extended hours run.

The baseline measurement typically takes 2–3 minutes.

#### 7.1.3.2 Monitoring Phase

During the monitoring phase, the capacitors in the sine-wave filter are measured for every 2 days. If a trigger point is exceeded, a warning or alarm is raised. The CBM-SWF adjusts automatically to have more frequent measurements when the estimated capacitance crosses the warning levels.

The actual results show the capacitance values of all 3 capacitors in the sine-wave filter as a percentage of the baseline value.

**NOTE:** The CBM monitoring can only measure relative changes in capacitance, starting from the time of baseline. This change is associated with capacitor degradation. The method does not measure the absolute capacitance value in Farads.

<span id="page-55"></span>

The following tables show examples of how to read the baseline and monitoring results. The percentage results are converted to their equivalent absolute capacitance in Farads for a better understanding.

**Table 20: Example of Baseline Result**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nameplate value, parameter 14-56 Capac-itance Output Filter</strong></th><th><strong>Parameter 49-13 Baseline Capacitance Value</strong></th><th><strong>Equivalent absolute value</strong></th></tr>
<tr><td>30 uF</td><td>97%</td><td>30 uF x 97%=29.1 uF</td></tr>
</table>
</div>

**Table 21: Example of Monitoring Result After the Capacitor Degraded Over Time**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Start value for monitoring</strong></th><th><strong>Parameter 49-02 Autonomous Capaci-tance Value</strong></th><th><strong>Equivalent absolute value</strong></th></tr>
<tr><td>100% (29.1uF)</td><td>85%</td><td>29.1 uF x 85%=24.7 uF</td></tr>
</table>
</div>

## 7.2 Commissioning of CBM-SWF

### 7.2.1 Introduction to Commissioning

The commissioning of CBM-SWF depends on whether the sine-wave filter is a new installation or is already in operation. If the capacitance has already started to degrade, adjust the thresholds to the actual condition, see 7.2.3 <u>Retrofitting Installations with CBMSWF.</u>

### 7.2.2 New Installation of a Sine-wave Filter

**IMPORTANT:** Disconnect the sine-wave filter when running the AMA (automatic motor adaptation), see parameter 1-29 Automatic Motor Adaptation (AMA).

Before running the baseline and starting the monitoring phase, ensure that the drive settings are configured correctly, and that the application runs without errors.

For easy setup, use the Smart Setup on the graphical LCP to configure the basic settings for the drive, the sine-wave filter, and the application before running the CBM-SWF baseline measurement.

### 7.2.3 Retrofitting Installations with CBM-SWF

For existing sine-wave filters that are already in operation, it is recommended to measure the SWF capacitor values manually before running the baseline. This can be done by disconnecting at least 2 phases of the motor cable and measuring the phase-to-phase capacitance using a capacitance meter.

The equivalent star-connected capacitance is calculated using the following formula:

Cstar equivalent=2 x Cmeasured phase-phase

Compare the measured Cstar equivalent capacitance value (in Farads) with the nameplate value of the filter and the value in parameter 14-56 Capacitance Output Filter. A capacitance value below 80% of the nameplate value indicates significant capacitor degradation. The manufacturing tolerance listed on the capacitor nameplate is not considered degradation.

Corrective actions, such as replacing or repairing the sine-wave filter, should be planned. Although the application can still run with a low capacitance detected during the baseline measurement, the control performance may be affected.

If the baseline capacitance level is already at an 80–90% degradation level, adjust the warning and alarm thresholds to higher levels. This accounts for the lost capacitance over time in operation and triggers the appropriate events earlier compared to a new, healthy capacitor. Figure 18 shows how to set the thresholds depending on results obtained from parameter 49-13 Baseline Capacitance Value. The table shows the same data rounded to the lowest integer.

<span id="page-56"></span>

![](_img/p0056-02.png){width=683px}

**Figure 18: Threshold Levels as a Function of Baseline Results**

**Table 22: Threshold Values as a Function on the Estimated Baseline Results**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Baseline [%]</strong></th><th><strong>&gt;100</strong></th><th><strong>94</strong></th><th><strong>93</strong></th><th><strong>92</strong></th><th><strong>91</strong></th><th><strong>90</strong></th><th><strong>89</strong></th><th><strong>88</strong></th><th><strong>87</strong></th><th><strong>86</strong></th><th><strong>85</strong></th><th><strong>84</strong></th><th><strong>83</strong></th><th><strong>82</strong></th><th><strong>81</strong></th><th><strong>80</strong></th></tr>
<tr><td>Parameter 49-20 Warning S1 Threshold</td><td>90</td><td>90</td><td>90</td><td>91</td><td>91</td><td>92</td><td>92</td><td>93</td><td>93</td><td>94</td><td>95</td><td>95</td><td>96</td><td>96</td><td>97</td><td>97</td></tr>
<tr><td>Parameter 49-21 Warning S2 Threshold</td><td>85</td><td>85</td><td>85</td><td>86</td><td>87</td><td>88</td><td>89</td><td>90</td><td>90</td><td>91</td><td>92</td><td>93</td><td>94</td><td>95</td><td>95</td><td>96</td></tr>
<tr><td>Parameter 49-22 Alarm Threshold</td><td>75</td><td>75</td><td>76</td><td>77</td><td>79</td><td>80</td><td>81</td><td>83</td><td>84</td><td>86</td><td>87</td><td>88</td><td>90</td><td>91</td><td>93</td><td>94</td></tr>
</table>
</div>

### 7.2.4 Commissioning Baseline Setup

Before running the baseline, ensure that the application is commissioned with motor data, the AMA is completed, and the application can run within the defined speed range. At a minimum, configure the following parameters:

- Parameter 1-01 Motor Control Principle = [1] VVC+

- Parameter 14-55 Output Filter = [1] Sine-wave filter, [2] Sine-wave filter fixed, or [5] All mode filter

First, select the correct sine-wave filter type in parameter 49-18 Sine-wave Filter Type.

- If the sine-wave filter is a Danfoss type, no extra settings are required.

- If the sine-wave filter is a non Danfoss type, select whether the capacitors are connected in start or delta, see Figure 15 and Figure <u>16.</u>

<span id="page-57"></span>

![](_img/p0057-02.png){width=382px}

Select [1] Baseline start in parameter 49-10 Baseline Generate to start the baseline.

The baseline measurement is performed with the motor rotating at a speed and load appropriate for the application. Ideally, the motor speed is between 300 RPM and 90% of the nominal speed, for example, up to 1400 RPM for a motor with a 1500 RPM nominal speed. For increased accuracy, run the test under no-load or light-load conditions with minimal load variation.

The drive automatically executes a sequence of 4 steps to measure the capacitance. If operation conditions are outside the specified limits, parameter 49-11 Baseline Status shows the corresponding fault code. To see the status codes for baseline, refer to 9.5.2 <u>49-1* Baseline Settings.</u>

During the baseline measurement, a change in sound around the sine-wave filter may be noticeable. The process can be stopped at any time by setting parameter 49-10 Baseline Generate to [0] Off.

Once the baseline completes, the measured values are automatically stored in EEPROM, overwriting any previous values. After the baseline, all capacitance values are reset to 100%, indicating the starting point for degradation monitoring. The parameters set to 100% are the following:

- Parameter 49-02 Autonomous Capacitance Value

- Parameter 49-31 Capacitance of Phase U

- Parameter 49-32 Capacitance of Phase V

- Parameter 49-33 Capacitance of Phase W

**NOTE:** Danfoss recommends not to perform the baseline on filters that have already run the CBM-SWF function for years, as the new baseline overwrites the previous data. If baselining is required on existing filters, refer to <u>7.2.3 Retrofitting Installations with CBM-SWF.</u>

Parameter 49-13 Baseline Capacitance shows an estimate of the capacitor degradation after the baseline.

Ensure that the nameplate data for the sine-wave filter parameters are set correctly. If not, the baseline results will be inaccurate.

A baseline capacitance value below 80% indicates significant capacitor degradation. Under such circumstances, plan for corrective actions such as replacing or repairing the sine-wave filter. Although the application can still be started even with a low capacitance detected during baseline, the performance may be affected.

![](_img/p0057-17.png){width=444px}

**Figure 19: Example of Baseline Parameter Settings**

### 7.2.5 Commissioning Monitoring

During the monitoring phase, the drive measures the capacitor capacitance level based on the baseline measurement results.

<span id="page-58"></span>

Start the CBM-SWF monitoring phase via parameter 49-00 Autonomous Monitoring. The function runs while the motor is operating.

Enable autonomous monitoring by setting parameter 49-00 Autonomous Monitoring to 1 of the following:

- [0] Off: The CBM-SWF function is disabled.

- [1] Warning: The CBM-SWF function issues warnings if the thresholds are crossed.

- [2] Alarm and warning: The CBM-SWF function issues warnings and an alarm if the respective thresholds are crossed. The drive stops on alarm.

![](_img/p0058-06.png){width=394px}

**Figure 20: Possible Settings for Parameter 49-00 Autonomous Monitoring**

Parameter group 49-0* Cockpit Monitoring shows the latest capacitance measurements, status information, and the scheduled time for the next measurement. For more details on status information, refer to 9.5.1 <u>49-0* Cockpit: Monitoring.</u>

![](_img/p0058-10.png){width=459px}

**Figure 21: Parameters for Cockpit Monitoring**

**NOTE:** For manual testing and immediate, on-demand measurements (bypassing the default 2-day waiting period), toggle parameter 49-00 Autonomous Monitoring from [1] Warning or [2] Alarm & warning to [0] Off and then back to the original setting.

The capacitance value in parameter 49-02 Autonomous Capacitance Value is compared against the defined thresholds in parameter group 49-2* Threshold Config to trigger warnings and alarms.

![](_img/p0058-15.png){width=465px}

**Figure 22: Parameters for Threshold Configuration**

Parameter group 49-3* Adv. Monitoring Readouts 1 shows the estimated capacitance for each of the 3 phases. This information helps identify which capacitor may need replacement. However, always verify the need for replacement by measuring all 3 capacitors with a calibrated meter.

<span id="page-59"></span>

![](_img/p0059-02.png){width=459px}

**Figure 23: Parameters for Advanced Monitoring Readouts 1**

The estimated capacitance shown in these menus is a filtered value derived from multiple raw measurements to minimize noise from the energized motor. Motor speed and load variations can introduce slight disturbances in each measurement. The estimation accuracy is maximized after approximately 5 successive measurements.

### 7.2.6 Autonomous Monitoring

The drive measures the sine-wave filter capacitance autonomously, following these rules:

- The measurement starts immediately after a power cycle of a drive.

- The measurement starts immediately after enabling Autonomous monitoring. If Autonomous monitoring is set to Off, the measurement stops immediately regardless of the current mode.

- For capacitors estimated to be healthy: every 2nd day.

- For estimated capacitance below the Warning 1 threshold: every day.

- For estimated capacitance below the Warning 2 threshold: every half day.

- When the estimated result reaches a threshold, another measurement is performed after a 10-minute interval to verify the result.

<span id="page-60"></span>

![](_img/p0060-02.png){width=683px}

**Figure 24: Periodic Measurement**

The activation logic enters a temporary standby mode if the application is operating in a limitation, protection, or derating phase. Once these conditions are resolved, the autonomous function resumes operation with an immediate new measurement.

The function operates under the following conditions:

- Control type: VVC+

- Motor type: induction motor

- Speed range: 1.5 Hz...100% x nominal motor speed

### 7.2.7 Graphical LCP Setup

The LCP can be set up to show different values related to the CBM - Sine-wave Filter.

- Parameter 49-01 Autonomous Status

- Parameter 49-02 Autonomous Capacitance Value

<span id="page-61"></span>

- Parameter 49-11 Baseline Status

The best place to show data on line 1 is the 1st location which set in parameter 0-20 Display Line 1.1 Small. Trying to show data on line 1.3 (parameter 0-22 Display Line 1.3 Small) truncates the message, and it disappears from the LCP.

Example:

- Parameter 0-20 Display Line 1.1 Small: parameter 49-01 Autonomous Status

- Parameter 0-22 Display Line 1.3 Small: parameter 49-02 Autonomous Capacitance Value

### 7.2.8 Fieldbus Communication - CBM SWF

The following parameters can be read on a fieldbus by setting bits 2–19 to 1 of the following options:

- Parameter 12-22.2 Process Data Config Read: Parameter 49-01 Autonomous Status

- Parameter 12-22.3 Process Data Config Read: Parameter 49-02 Autonomous Capacitance Value

The fieldbus can also be used to control the drive from a remote-control system. See the warning and alarm codes in <u>7.2.9 Alarm and Warning Words - CBM SWF.</u>

### 7.2.9 Alarm and Warning Words - CBM SWF

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Number, parameter 18-67 Alarm Word 4, and parameter 18-68 Warning Word 4. The alarm and warning numbers are shown in the LCP.

**Table 23: Bits for Configuring Alarm and Warning Numbers**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Alarm or warning overview</strong></th><th><strong>Alarm number</strong></th><th><strong>Warning number</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Alarm</td><td>541</td><td>–</td><td>0x1</td><td>0xC0</td><td>Sine-wave Filter Alarm</td></tr>
<tr><td>Warning S2</td><td>–</td><td>531</td><td>–</td><td>0xC0</td><td>Sine-wave Filter Warning S2</td></tr>
<tr><td>Warning S1</td><td>–</td><td>541</td><td>–</td><td>0x40</td><td>Sine-wave Filer Warning S1</td></tr>
<tr><td>Warning</td><td>–</td><td>549</td><td>–</td><td>–</td><td>SWF Out of Range Measurement</td></tr>
</table>
</div>

<u>Table 24</u> shows the alarm and warning conversion. The conversion for bit, hexadecimal, and decimal are listed for parameter 18-67 Alarm Word 4 and parameter 18-68 Warning Word 4.

**Table 24: Alarm and Warning Conversion Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hexadecimal</strong></th><th><strong>Decimal</strong></th><th><strong>Alarm word 4 Parameter 18-67</strong></th><th><strong>Warning word 4 Parameter 18-68</strong></th></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0x1</td><td>0xC0</td></tr>
<tr><td>7</td><td>40</td><td>64</td><td>–</td><td>0x40</td></tr>
<tr><td>8</td><td>80</td><td>128</td><td>–</td><td>0x80</td></tr>
</table>
</div>

<span id="page-62"></span>
