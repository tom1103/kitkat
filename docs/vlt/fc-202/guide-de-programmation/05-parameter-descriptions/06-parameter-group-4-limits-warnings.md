# 5.6 Parameter Group 4- Limits/Warnings

## 5.6.1 4-1* Motor Limits

Define torque, current, and speed limits for the motor, and the reaction of the drive when the limits are exceeded.

A limit may generate a message in the display. A warning always generates a message in the display or on the fieldbus. A monitoring function may initiate a warning or a trip, after which the drive stops and generates an alarm message.

### 4-10 Motor Speed Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Clockwise</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

Select the motor speed directions required. Use this parameter to prevent unwanted reversing. When parameter 1-00 Configuration Mode is set to [3] Process, parameter 4-10 Motor Speed Direction is set to [0] Clockwise as default. The setting in parameter 4-10 Motor Speed Direction does not limit options for setting parameter 4-13 Motor Speed High Limit [RPM].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Clockwise</td><td>The reference is set to CW rotation. Reversing input (default terminal 19) must be open.</td></tr>
<tr><td>[2]</td><td>Both directions</td><td>Allows the motor to rotate in both directions.</td></tr>
</table>
</div>

### 4-11 Motor Speed Low Limit [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - setting in par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the minimum limit for motor speed. The motor speed low limit can be set to correspond to the manufacturer’s recommended minimum motor speed. The motor speed low limit must not exceed the setting in parameter 4-13 Motor Speed High Limit [RPM].

<span id="page-135"></span>

### 4-12 Motor Speed Low Limit [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - setting in par. 4-14 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the minimum limit for motor speed. The motor speed low limit can be set to correspond to the minimum output frequency of the motor shaft. The motor speed low limit must not exceed the setting in parameter 4-14 Motor Speed High Limit [Hz].

### 4-13 Motor Speed High Limit [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum limit for motor speed. The motor speed high limit can be set to correspond to the manufacturer’s maximum nominal motor speed. The motor speed high limit must exceed the setting in parameter 4-11 Motor Speed Low Limit [RPM].

### 4-14 Motor Speed High Limit [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 1000.0 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum limit for motor speed in Hz. Parameter 4-14 Motor Speed High Limit [Hz] can be set to correspond to the manufacturer's recommended maximum motor speed. The motor speed high limit must exceed the value in parameter 4-12 Motor Speed Low Limit [Hz]. The output frequency must not exceed 10% of the switching frequency (parameter 14-01 Switching Frequency).

### 4-16 Torque Limit Motor Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** If changing parameter 4-16 Torque Limit Motor Mode when parameter 1 -00 Configuration Mode is set to [0] Speed open loop, parameter 1-66 Min. Current at Low Speed is automatically readjusted.

**NOTE:** When parameter 1-00 Configuration Mode is set to [0] Speed open loop, parameter 1-66 Min. Current at Low Speed is automatically readjusted.

**NOTE:** The torque limit reacts to the actual, non-filtered torque, including torque spikes. This is not the torque that is seen from the LCP or the fieldbus as the torque is filtered.

This function limits the torque on the shaft to protect the mechanical installation.

### 4-17 Torque Limit Generator Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000.0%</td></tr>
</table>
</div>

<span id="page-136"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This function limits the torque on the shaft to protect the mechanical installation.

### 4-18 Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1.0 - 1000.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

- **NOTE:** If [20] ATEX ETR is selected in parameter 1-90 Motor Thermal Protection, set parameter 4-18 Current Limit current limit to 150%.

This is a true current limit function that continues in the oversynchronous range. However, due to field weakening the motor torque at current limit will drop accordingly when the voltage increase stops above the synchronized speed of the motor.

### 4-19 Max Output Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 590 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

**NOTE:** Maximum output frequency cannot exceed 10% of the inverter switching frequency (parameter 14-01 Switching Frequency).

Provides a final limit on the output frequency for improved safety in applications where overspeeding is to be avoided. This limit is final in all configurations (independent of the setting in parameter 1-00 Configuration Mode).

## 5.6.2 4-4* Motor Monitoring

### 4-46 Motor Protection Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 A</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10000.00 A</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the peak motor current at which the drive disables the PWM to protect the motor.

### 4-47 Motor Protection Reaction Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 us</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 100 us</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-7</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-137"></span>

The maximum time the peak motor current can exceed the motor protection current limit before the drive disables the PWM to protect the motor.

### 4-49 Motor Check Time Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] As fast as possible</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the time interval at which the connections between the motor and the drive are checked, when the motor is stopped. The motor check is performed at a specified interval, unless the motor is started in between.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>As fast as possible</td><td>The motor time constant (x10) is used as the time interval to check the motor.</td></tr>
<tr><td>[5]</td><td>Every 1 hour</td><td></td></tr>
<tr><td>[10]</td><td>Every 2 hours</td><td></td></tr>
<tr><td>[15]</td><td>Every 12 hours</td><td></td></tr>
<tr><td>[20]</td><td>Every 24 hours</td><td></td></tr>
</table>
</div>

## 5.6.3 4-5* Adj. Warnings

Define adjustable warning limits for current, speed, reference, and feedback.

Warnings are shown on the LCP and can be programmed to be outputs or to be read out via fieldbus in the extended status word.

![](../_img/p0137-09.png){width=682px}

**Figure 56: Adjustable Warnings**

### 4-50 Warning Current Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 A</td><td><strong>Parameter type:</strong></td><td>Range, 0 - setting in par. 4-51</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-138"></span>

Enter the ILOW value. When the motor current drops below this limit, the display reads _Current Low_ . The signal outputs can be programmed to produce a status signal on terminal 27 or 29 and on relay output 01 or 02.

### 4-51 Warning Current High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, setting in par. 4-50 -setting in par. 16-37</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the IHIGH value. When the motor current exceeds this limit, the display reads _Current High_ . The signal outputs can be programmed to produce a status signal on terminal 27 or 29.

### 4-52 Warning Speed Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 0 - setting in par. 4-53 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the nLOW value. When the motor speed exceeds this limit, the display reads _Speed low_ . The signal outputs can be programmed to produce a status signal on terminal 27 or 29 and on relay output 01 or 02.

### 4-53 Warning Speed High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, setting in par. 4-52 -60000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the nHIGH value. When the motor speed exceeds this value, the display reads _Speed high_ . The signal outputs can be programmed to produce a status signal on terminals 27 or 29 and on relay outputs 01 or 02.

### 4-54 Warning Reference Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-999999.999</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 - setting in par. 4-55</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the lower reference limit. When the actual reference drops below this limit, the display indicates RefLOW. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 and on relay output 01 or 02.

### 4-55 Warning Reference High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>999999.999</td><td><strong>Parameter type:</strong></td><td>Range, setting in par. 4-54 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the upper reference limit. When the actual reference exceeds this limit, the display reads Refhigh. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 and on relay output 01 or 02.

<span id="page-139"></span>

### 4-56 Warning Feedback Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-999999.999 ReferenceFeedbackUnit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 - par. 4-57 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the lower feedback limit. When the feedback drops below this limit, the display reads FeedbLow. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 and on relay output 01 or 02.

### 4-57 Warning Feedback High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>999999.999 ReferenceFeedbackUnit</td><td><strong>Parameter type:</strong></td><td>Range, par 4-56 - 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the upper feedback limit. When the feedback exceeds this limit, the display reads FeedbHigh. The signal outputs can be programmed to produce a status signal on terminal 27 or 29 and on relay output 01 or 02.

### 4-58 Missing Motor Phase Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The function detects missing motor phase while the motor is running. Shows alarms 30, 31, 32 if a motor phase is missing. Enable this function to protect the application and motor from malfunctioning if a motor phase is missing.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>The drive does not issue a missing motor phase alarm.</td></tr>
<tr><td>[1]</td><td>Trip 100 ms</td><td>The drive performs a scan for 100 ms to detect missing motor phase. When a missing motor phase is detected, the drive trips. This selection is recommended when the motor is running at a speed of 10 Hz and above.</td></tr>
<tr><td>[2]</td><td>Trip 1000 ms</td><td>The drive performs a scan for 1000 ms to detect missing motor phase. When a missing motor phase is detected, the drive trips. This selection is recommended when the motor is running at a low speed of 1 Hz and above.</td></tr>
<tr><td>[5]</td><td>Motor check</td><td><strong>NOTE:</strong> The motor automatically resumes operation when the motor is reconnected.<br>This option allows disconnection of the motor with a service switch without issuing an alarm. The drive coasts and automatically resumes operation when the motor is reconnected.</td></tr>
</table>
</div>

## 5.6.4 4-6* Speed Bypass

Some systems require that certain output frequencies or speeds are avoided due to resonance problems in the system. A maximum of 4 frequency or speed ranges can be avoided.

<span id="page-140"></span>

### 4-60 Bypass Speed From [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Some systems call for avoiding certain output speeds due to resonance problems in the system. Enter the lower limits of the speeds to be avoided.

### 4-61 Bypass Speed From [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Some systems require that certain output frequencies or speeds are avoided due to resonance problems in the system. Enter the lower limits of the speeds to be avoided.

### 4-62 Bypass Speed To [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Some systems call for avoiding certain output speeds due to resonance problems in the system. Enter the upper limits of the speeds to be avoided.

### 4-63 Bypass Speed To [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Some systems require that certain output frequencies or speeds are avoided due to resonance problems in the system. Enter the upper limits of the speeds to be avoided.

### 4-64 Semi-auto Bypass Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>No function.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Starts the semi-automatic bypass setup, which facilitates programming of the frequencies to be skipped due to resonances in the system.</td></tr>
</table>
</div>

## 5.6.5 Semi-automatic Bypass Speed Setup

Use semi-automatic bypass speed setup to facilitate the programming of frequencies to be skipped due to resonances in the system.

<span id="page-141"></span>

#### Procedure

**1.** Stop the motor.

**2.** Select [1] Enabled in parameter 4-64 Semi-auto Bypass Set-up.

**3.** Press [ _Hand On_ ] on the LCP to start the search for frequency bands causing resonances. The motor ramps up according to the ramp set.

**4.** When sweeping through a resonance band, press [ _OK_ ] on the LCP when leaving the band. The actual frequency is stored as the 1st element in parameter 4-62 Bypass Speed To [RPM] or parameter 4-63 Bypass Speed To [Hz] (array). Repeat this step for each resonance band identified at the ramp-up (maximum 4 can be adjusted).

   -  When maximum speed has been reached, the motor automatically begins to ramp down.

**5.** Repeat the preceding procedure when speed is leaving the resonance bands during deceleration. The actual frequencies registered when pressing [ _OK_ ] are stored in parameter 4-60 Bypass Speed From [RPM] or parameter 4-61 Bypass Speed From [Hz].

**6.** When the motor has ramped down to stop, press [ _OK_ ].

   -  Parameter 4-64 Semi-auto Bypass Set-up  automatically resets to Off. The drive stays in hand-on mode until [ _Off_ ] or [ _Auto On_ ] is pressed on the LCP. If the frequencies for a certain resonance band are not registered in the right order, all registrations are canceled, and the following message is shown: _Collected speed areas overlapping or not completely determined. Press [Cancel] to abort_ . Registration in the wrong order is when frequency values stored in parameter 4-62 Bypass Speed To [RPM] are higher than the values in parameter 4-60 Bypass Speed From [RPM], or if they do not have the same numbers of registrations for the Bypass From and Bypass To.
