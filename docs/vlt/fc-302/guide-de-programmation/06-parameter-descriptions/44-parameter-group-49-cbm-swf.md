# 6.44 Parameter Group 49- CBM-SWF

## 6.44.1 49-0* Cockpit: Monitoring

Use the parameters in this group for configuring and providing overall status of the sine-wave filter monitoring functions.

### 49-00 Autonomous Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0787-21.png){width=720px}

<span id="page-788"></span>

Autonomous monitoring function for CBM-SWF. Select [1] Warning or [2] Alarm & warning notification to start the monitoring of the sine-wave filter.

For manual testing and immediate, on-demand measurements (bypassing the default 2-day waiting period), toggle this parameter from [1] Warning or [2] Alarm and warning to [0] Off and then back to the original option.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Warning</td><td></td></tr>
<tr><td>[2]</td><td>Alarm &amp; warning</td><td></td></tr>
</table>
</div>

### 49-01 Autonomous Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the status of the monitoring function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The autonomous monitoring function is disabled. There is no check of the SWF capacitors.</td></tr>
<tr><td>[1]</td><td>Ready - latest available</td><td>Measurement is done successfully, and the latest results are available for readout.</td></tr>
<tr><td>[2]</td><td>Measurement in progress</td><td>Measurement is in progress. Notification and data will be available shortly.</td></tr>
<tr><td>[3]</td><td>Waiting for new measurement</td><td>The result of the latest measurement requires further verification. A new measurement will start at the time set in parameter 49-03 Next Measurement.</td></tr>
<tr><td>[4]</td><td>Standby - baseline in progress</td><td>Baseline is in progress and monitoring cannot be enabled. Allow the baseline to finish before enabling monitoring.</td></tr>
<tr><td>[5]</td><td>Standby - voltage limit</td><td>The voltage limit is reached, which temporarily stops the capacitor measurement. The algorithm re-enables itself when getting inside the normal voltage range allowed for measurement.</td></tr>
<tr><td>[6]</td><td>Standby - speed out of range</td><td>The speed limit is reached, which temporarily stops the measurement. The allowed speed range is 1.5 Hz to 1.1 times the nominal frequency. The algorithm re-enables itself automatically when getting inside the normal speed range allowed for measurement.</td></tr>
<tr><td>[7]</td><td>Standby - after alarm reset</td><td>Any alarm or reset of the drive stops the autonomous monitoring immediately and stays on hold until the alarm clears. The algorithm re-enables itself automatically. Wait until the alarm clears, then check the drive and sine-wave filter for faults.</td></tr>
<tr><td>[8]</td><td>Standby - manual interrupt local</td><td>The current measurement is manually stopped while the drive<br>is configured to use local reference from LCP. Re-enable the autonomous function.</td></tr>
</table>
</div>

<span id="page-789"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[9]</td><td>High Dynamic Loading</td><td>Monitoring is temporarily on hold due to too high dynamical changes of the speed or loading. The algorithm re-enables itself automatically when normal conditions are established.</td></tr>
<tr><td>[10]</td><td>Communication failed</td><td>Monitoring is temporarily on hold due to internal communication errors. Re-enable the autonomous function. If it is not successful, contact support.</td></tr>
<tr><td>[11]</td><td>Capacitor disconnect on all phases</td><td>The monitoring detected a connection problem with all 3 SWF capacitors and it temporarily on hold. The algorithm runs again to check the capacitance at the time set in parameter 49-03 Next Measurement. Check if the sine-wave filter components are disconnected or damaged.</td></tr>
<tr><td>[12]</td><td>Baseline data not available</td><td>Baseline data is missing, thus monitoring is not allowed to start. Perform a new baseline.</td></tr>
<tr><td>[13]</td><td>Capacitor disconnected on phase U</td><td>The monitoring detected a connection problem, either with the capacitor or inductor of a given phase and is temporarily on hold. The algorithm runs again to check the capacitance at the time set in parameter 49-03 Next Measurement. Check if the sine-wave filter components are disconnected or damaged.</td></tr>
<tr><td>[14]</td><td>Capacitor disconnected on phase V</td><td>Same description as [13] Capacitor disconnected on phase U.</td></tr>
<tr><td>[15]</td><td>Capacitor disconnected on phase W</td><td>Same description as [13] Capacitor disconnected on phase U.</td></tr>
<tr><td>[16]</td><td>Upper measurement limit exceeded on phase U</td><td>The monitoring detected that the measurement of a given phase falls outside of the higher limit of the measurement range. The algorithm runs again to check the capacitance measurement<br>at the time set in parameter 49-03 Next Measurement. Check if capacitors are disconnected or damaged. Alternatively, set the operation point of the drive at a lower loading current. Another alternative is to increase parameter 49-15 Frequency Sweep Max to a higher value, for example, 1800 Hz. Then start a new baseline.</td></tr>
<tr><td>[17]</td><td>Upper measurement limit exceeded on phase V</td><td>Same description as [16] Upper measurement limit exceeded on phase U.</td></tr>
<tr><td>[18]</td><td>Upper measurement limit exceeded on phase W</td><td>Same description as [16] Upper measurement limit exceeded on phase U.</td></tr>
<tr><td>[19]</td><td>Lower measurement limit exceeded on phase U</td><td>The monitoring detected that the measurement of a given phase falls outside of the lower limit of the measurement range. The algorithm runs again to check the capacitance measurement at the time set in parameter 49-03 Next Measurement. Check if the capacitors are disconnected or damaged. Alternatively, set the operation point of the drive at a higher loading current. Another alternative is to decrease parameter 49-14 Frequency Sweep Min at a lower value, for example, 150 Hz. Then start a new baseline.</td></tr>
<tr><td>[20]</td><td>Lower measurement limit exceeded on phase V</td><td>Same description as [19] Lower measurement limit exceeded on phase U.</td></tr>
<tr><td>[21]</td><td>Lower measurement limit exceeded on phase W.</td><td>Same description as [19] Lower measurement limit exceeded on phase U.</td></tr>
<tr><td>[22]</td><td>Upper measurement limit exceeded on all phases</td><td>Same description as [16] Upper measurement limit exceeded on phase U.</td></tr>
</table>
</div>

![](../_img/p0789-02.png){width=720px}

<span id="page-790"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[23]</td><td>Lower measurement limit exceeded on all phases.</td><td>Same description as [19] Lower measurement limit exceeded on phase U.</td></tr>
<tr><td>[24]</td><td>Motor is not connected</td><td>The motor is not connected, and monitoring is temporarily set on hold. The drive is kept in operation without any other action. It can also happen for low drive current, for example, during AEO. Check and reconnect the motor cable and restart the application. Alternatively, allow the drive current to increase.</td></tr>
<tr><td>[25]</td><td>Standby - AMA</td><td>Measurement is on hold while AMA is running. Measurement resumes once AMA is completed.</td></tr>
<tr><td>[26]</td><td>Standby - kinetic backup</td><td>Measurement is on hold during kinetic backup. Measurement resumes once kinetic backup is completed.</td></tr>
<tr><td>[27]</td><td>Standby - mains failure</td><td>Measurement is on hold during mains failure. Measurement resumes once the mains failure is resolved.</td></tr>
<tr><td>[28]</td><td>Standby - stall limit</td><td>Measurement is on hold during stall limit. Resumes measurement once the stall limit is resolved.</td></tr>
<tr><td>[29]</td><td>Standby - active power derate</td><td>Measurement is on hold during active power derate. Measurement resumes after power derate.</td></tr>
<tr><td>[30]</td><td>Communication timeout</td><td>Measurement is halted due to an error that occurred internally. The algorithm restarts measurement at the time set in parameter 49-03 Next Measurement.</td></tr>
<tr><td>[31]</td><td>Standby - drive OFF state</td><td>Measurement is on hold as the drive is in OFF state. Start the drive with the specified speed range.</td></tr>
<tr><td>[32]</td><td>Standby - drive in standby state</td><td>Measurement is on hold as the drive is in standby state. Enable [Start] digital output pin and run the drive the specified speed range.</td></tr>
<tr><td>[33]</td><td>Standby - manual interrupt remote</td><td>Current measurement is manually stopped via fieldbus by<br>a remote reference. Re-enable the autonomous function in parameter 49-00 Autonomous Function.</td></tr>
<tr><td>[34]</td><td>Standby - drive in coast state</td><td>Measurement is on hold due as the drive is in coast state. Start the drive with the specified speed range.</td></tr>
</table>
</div>

### 49-02 Autonomous Capacitance Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the latest lowest value of U, V, W phase capacitance in percentage of parameter 49-13 Baseline Capacitance Value.

### 49-03 Next Measurement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-791"></span>

This parameter shows the next measurement time in the time-of-day format. The parameter is only valid if the date and time is set.

## 6.44.2 49-1* Baseline Settings

Use the parameters in this group for configuring how to capture baseline data. Progress and status are provided in readout parameters.

### 49-10 Baseline Generate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Baseline off</td><td>No baselining is taking place.</td></tr>
<tr><td>[1]</td><td>Baseline start</td><td>Select this option to start the initial baseline measurement of the sine-wave filter.</td></tr>
</table>
</div>

### 49-11 Baseline Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Not started</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the status of the baseline monitoring function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Not started</td><td>Baseline is not yet performed, and there is no data available to start any monitoring.</td></tr>
<tr><td>[1]</td><td>Baseline running</td><td>Baseline has started to run at the selected speed and current. After all steps are successfully completed, data is saved into EEPROM.<br>If the baseline fails, details are available in the status code via the LCP or VLT® Motion Control Tool MCT 10.</td></tr>
<tr><td>[2]</td><td>Baseline completed</td><td>Baseline is successfully completed, and data is available for use. Monitoring can be enabled.</td></tr>
<tr><td>[3]</td><td>BL fail - no connection all phases</td><td>The capacitor of a given phase is disconnected from the sine-wave filter. Check the filter capacitors or their connection and replace if needed.</td></tr>
<tr><td>[4]</td><td>BL fail - no connection U phase</td><td>Same description as [3] BL fail - no connection all phases.</td></tr>
<tr><td>[5]</td><td>BL fail - no connection V phase</td><td>Same description as [3] BL fail - no connection all phases.</td></tr>
<tr><td>[6]</td><td>BL fail - no connection W phase</td><td>Same description as [3] BL fail - no connection all phases</td></tr>
<tr><td>[7]</td><td>BL fail - manual interrupt remote</td><td>The baseline process is remotely stopped. Restart the baseline to get capacitance data.</td></tr>
<tr><td>[8]</td><td>BL fail - alarm</td><td>An alarm occurred during baseline. Check for correct installation of the drive and its settings and restart the baseline.</td></tr>
<tr><td>[9]</td><td>BL fail - time out</td><td>The baseline step is not able to get data in due time. Check for correct drive settings and restart the baseline.</td></tr>
</table>
</div>

<span id="page-792"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>BL fail - low capacitance in U phase</td><td>The capacitor of the given phase is lower than 50% of the nameplate value and is considered abnormal to continue the baseline. Check for correct installation of the sine-wave filter. Measure and replace capacitors if needed and restart the baseline.</td></tr>
<tr><td>[11]</td><td>BL fail - low capacitance in V phase</td><td>Same description as [10] BL fail - low capacitance in U phase.</td></tr>
<tr><td>[12]</td><td>BL fail - low capacitance in W phase</td><td>Same description as [10] BL fail - low capacitance in U phase.</td></tr>
<tr><td>[13]</td><td>BL fail - state B comm fail</td><td>This is an internal drive error regarding communication between processors. Check for correct settings of the drive and restart the baseline.</td></tr>
<tr><td>[14]</td><td>BL fail - others</td><td>This is an internal drive error. Check for correct settings of the drive and restart the baseline.</td></tr>
<tr><td>[15]</td><td>BL fail - upper measurement limit exceeded on phase U</td><td>Measurement of a given phase is outside the higher limit of<br>the measurement range. Check for correct installation of the sine-wave filter, measure and replace capacitors if needed. Alternatively, set the operation point of the drive at a lower loading current. Another alternative is to increase parameter 49-15 Frequency Sweep Max to a higher value, for example,<br>1800 Hz. Then restart the baseline.</td></tr>
<tr><td>[16]</td><td>BL fail - upper measurement limit exceeded on phase V</td><td>Same description as [15] BL fail - upper measurement limit exceeded on phase U.</td></tr>
<tr><td>[17]</td><td>BL fail - upper measurement limit exceeded on phase W</td><td>Same description as [15] BL fail - upper measurement limit exceeded on phase U.</td></tr>
<tr><td>[18]</td><td>BL fail - upper measurement limit exceeded on all phases</td><td>Same description as [15] BL fail - upper measurement limit exceeded on phase U.</td></tr>
<tr><td>[19]</td><td>BL fail - lower measurement limit exceeded on phase U</td><td>Measurement of a given phase is outside of the lower limit of<br>the measurement range. Check for correct installation of the sine-wave filter, measure and replace capacitors if needed. Alternatively, set the operation point of the drive at a higher loading current. Another alternative is to decrease parameter 49-14 Frequency Sweep Minto a lower value, for example, 150 Hz. Then restart the baseline.</td></tr>
<tr><td>[20]</td><td>BL fail - lower measurement limit exceeded on phase V</td><td>Same description as [19] BL fail - lower measurement limit exceeded on phase U.</td></tr>
<tr><td>[21]</td><td>BL fail - lower measurement limit exceeded on phase W</td><td>Same description as [19] BL fail - lower measurement limit exceeded on phase U.</td></tr>
<tr><td>[22]</td><td>BL fail - lower measurement limit exceeded on all phases</td><td>Same description as [19] BL fail - lower measurement limit exceeded on phase U.</td></tr>
<tr><td>[23]</td><td>BL fail - motor is not connected</td><td>The motor is not detected. The baseline stops without saving<br>the data. It can also happen at low drive current, for example, during AEO. Check and reconnect the motor cable and restart the application. Alternatively, allow the drive current to increase by using higher loading. Restart the baseline.</td></tr>
<tr><td>[24]</td><td>BL fail - speed not in range</td><td>The speed is outside the specified range of 1.5 Hz to 110% nominal speed. Set the speed in the specified range and restart the baseline.</td></tr>
</table>
</div>

![](../_img/p0792-02.png){width=701px}

<span id="page-793"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[25]</td><td>BL fail - RMS current variation</td><td>The drive current changed by more than 15% during baseline. The baseline repeats the measurement 3 times and stops if conditions still are not met. Set the load profile to fit the given interval and repeat the baseline.</td></tr>
<tr><td>[26]</td><td>BL fail - Drive OFF state</td><td>The drive is in OFF state which does not allow the baseline to proceed. Start the drive in hand-on or auto-on mode within the specified speed range and restart the baseline.</td></tr>
<tr><td>[27]</td><td>BL fail - voltage limit</td><td>The drive output voltage reached the maximum voltage during the measurements. The baseline repeats the measurement 3 times and stops if conditions are still not met. Set the load profile to fit the given interval and repeat the baseline.</td></tr>
<tr><td>[28]</td><td>BL fail - high dynamic</td><td>The drive current changed rapidly during measurement. Set the load profile to fit the given interval and repeat the baseline.</td></tr>
<tr><td>[29]</td><td>BL fail - AMA running</td><td>The drive is running AMA. Disconnect SWF and run the drive to finish the AMA. When the AMA is complete, restart the baseline by connecting the SWF.</td></tr>
<tr><td>[30]</td><td>BL fail - k.backup</td><td>The drive is in kinetic backup mode. Allow the drive to finish the kinetic backup and restart the baseline.</td></tr>
<tr><td>[31]</td><td>BL fail - mains failure</td><td>Mains supply does not meet the conditions for drive operation. Restore the power supply to fulfill the normal operating conditions of the drive and restart the baseline.</td></tr>
<tr><td>[32]</td><td>BL fail - coast mode</td><td>The drive is in coast mode. Allow the drive to get out of coast mode and restart the baseline.</td></tr>
<tr><td>[33]</td><td>BL fail - stall protection</td><td>The drive is in stall mode. Allow the drive to finish stall mode and restart the baseline.</td></tr>
<tr><td>[34]</td><td>BL fail - active power derate</td><td>The drive is in active power derate mode. Allow the drive to finish the active power mode and restart the baseline.</td></tr>
<tr><td>[35]</td><td>BL fail - manual interrupt local</td><td>The baseline was interrupted manually via LCP or MCT 10. Restart the baseline to get capacitance data.</td></tr>
<tr><td>[36]</td><td>BL fail - state 1 comm fail</td><td>This is an internal drive error regarding communication between processors. Check for correct settings of the drive and try to start a new baseline.</td></tr>
<tr><td>[37]</td><td>BL fail - SWF not selected</td><td>The sine-wave filter option is not selected. If the drive starts<br>with parameter 14-22 Operation Mode set to [2] Initialization after baseline completion, the baseline capacitance value shows incorrect data. Set parameter 14-55 Output Filter to either [1] Sine-wave filter or [2] Sine-wave filter fixed. Then set parameters 14-56 Capacitance Output Filter and 14-57 Inductance Output Filter to appropriate values before restarting the drive.</td></tr>
<tr><td>[38]</td><td>BL fail - motor type incorrect</td><td>The selected motor type is not supported. Set parameter 1-10 Motor Construction to [0] Asynchron.</td></tr>
<tr><td>[39]</td><td>BL fail - ctrl. principle incorrect</td><td>The selected motor control principle is not supported. Set parameter 1-01 Motor Control Principle to [1] VVC+.</td></tr>
</table>
</div>

<span id="page-794"></span>

### 49-12 Baseline History

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Time stamp of the baseline capture completion in the time-of-day format. The parameter is only valid if the date and time are set.

### 49-13 Baseline Capacitance Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the average value of the U, V, and W phase capacitance captured during baseline measurement. The average value is shown as a percentage of parameter 14-56 Capacitance Output Filter.

### 49-14 Frequency Sweep Min

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>300 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 100 - 1200 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If the measurement fails with a Lower measurement limit exceeded, try to lower the minimum limit.

### 49-15 Frequency Sweep Max

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1600 Hz</td><td><strong>Parameter type:</strong></td><td>Range, Par. 49-14 - 2500 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If the measurement fails with an Upper measurement limit exceeded, try to increase the maximum limit.

### 49-16 Baseline Progress

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type;</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

49-18 SineWave Filter Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Danfoss</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the drive is running.

Select the filter connection type.

<span id="page-795"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Danfoss</td><td>Use this option for Danfoss sine-wave filters.</td></tr>
<tr><td>[1]</td><td>Delta NonDanfoss</td><td>Use this option for sine-wave filters with delta-connected capacitors.</td></tr>
<tr><td>[2]</td><td>Star NonDanfoss</td><td>Use this option for sine-wave filters with star-connected capacitors.</td></tr>
</table>
</div>

## 6.44.3 49-2* Threshold Config.

Use the parameters in this group for configuring thresholds for warnings and alarms.

### 49-20 Warning S1 Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>90%</td><td><strong>Parameter type:</strong></td><td>Range, 50 - 130%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the 1st warning threshold level, _Warning 541, SineWaveFilter_ . The level for this warning must be higher than the level set in parameter 49-21 Warning S2 Threshold.

### 49-21 Warning S2 Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>85%</td><td><strong>Parameter type:</strong></td><td>Range, 50% - Par. 49-20 [%]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the 2nd warning threshold level, _Warning 531, SineWaveFilter S2_ . The level for this warning must be higher than the level set in parameter 49-22 Alarm Threshold.

### 49-22 Alarm Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>75%</td><td><strong>Parameter type:</strong></td><td>Range, 50% - Par. 49-21 [%]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the alarm threshold level where the drive should stop the application ( _Alarm 541, SineWaveFilter_ ).

### 49-23 Warning S1 Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 min</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 180 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the monitoring delay trigger time for warning S1.

### 49-24 Warning S2 Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 min</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 180 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
</table>
</div>

![](../_img/p0795-18.png){width=720px}

<span id="page-796"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the monitoring delay trigger time for warning S2.

### 49-25 Alarm Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 min</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 180 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the monitoring delay trigger time for alarm.

### 49-26 Last Modified Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the last modified time of the thresholds in the time-of-day format. The parameter is only valid if the date and time are set.

## 6.44.4 49-3* Adv Monitoring Readouts 1

Use the parameters in this group to show monitoring capacitance data.

### 49-30 Readout Setting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Actual</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select which readout configuration to use for updating the relative readouts in parameter group 49-3* Adv Monitoring Readouts 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Actual</td><td>This setting represents the relative actual capacitance in respect to the baseline value.</td></tr>
</table>
</div>

### 49-31 Capacitance of Phase U

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the capacitance of the U phase measured during monitoring.

### 49-32 Capacitance of Phase V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0796-20.png){width=701px}

<span id="page-797"></span>

This parameter shows the capacitance of the V phase measured during monitoring.

### 49-33 Capacitance of Phase W

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the capacitance of the W phase measured during monitoring.

### 49-34 Measurement History

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the last time stamp of capacitance measured in the time-of-day format. The parameter is only valid if the date and time are set.
