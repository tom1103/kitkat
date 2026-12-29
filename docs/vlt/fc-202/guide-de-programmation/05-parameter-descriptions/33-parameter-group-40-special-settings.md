# 5.33 Parameter Group 40- Special Settings

## 5.33.1 40-1* Aux. Functions Control

### 40-10 Kin. Back-up UdcRef

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 300 - 1080 V</td></tr>
</table>
</div>

<span id="page-630"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set DC-link voltage for kinetic backup mode. To set a higher DC-link voltage for riding through an unbalanced fault, set parameter 14-10 Mains Failure to [4] Kinetic back-up and leave parameter 40-14 Mains Loss Duration as set. If ride through is not required, set parameter 14-10 Mains Failure to either [1] Ctrl. ramp-down, [2] Ctrl. ramp-down, trip, or [5] Kinetic back-up, trip.

### 40-11 Kin. Back-up Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The kinetic back-up controller integral time value enables optimizing the DC-link voltage response. If there is external capacitance on the DC link, increase the value. To obtain a fast control response, decrease the value. However, if the value is too low, the process becomes unstable.

### 40-12 Kin.Back-up Lead Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.150 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 1.000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter is only valid in VVC+ control.

This parameter specifies the kinetic backup controller lead filter time. Increase this value to ensure stable DC-link voltage control for high-inertia applications.

### 40-13 Kin. Back-up Min Run Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 2 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Minimum runtime of the kinetic back-up. Kinetic backup control must run during this time, even mains voltage can come back within this time span. The purpose of this function is to avoid the drive frequently changing in and out of kinetic back-up mode, if fluctuating mains voltage occurs.

### 40-14 Mains Loss Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60.00 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.05 - 60.00 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>UInt16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum value of mains loss duration. When parameter 14-10 Mains Failure = [4] Kinetic Back-up, the DC-link voltage boosts to the value set in parameter 40-10 Kin. Back-up UdcRef. The drive then returns to normal operation. The drive allows 2 successive mains faults. A 3rd mains fault triggers a trip. Setting this parameter to 60 s disables the function.

<span id="page-631"></span>

### 40-15 Kin.Back-up Start Off

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0 V</td><td><strong>Parameter type:</strong></td><td>Range, -200.0 - 200.0 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the voltage offset to be added to the kinetic backup reference to boost the gain when kinetic back-up is activated. This function is used in low-inertia applications.

## 5.33.2 40-2* PM Motor Specific

### 40-26 Individual Currents

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select whether or not to use individual axis currents for induction calculations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

## 5.33.3 40-3* Fieldbus Profile

### 40-37 Motor Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the current in percent of the motor current set in parameter 1-24 Motor Current.

### 40-38 Motor Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Conversion index:</strong></td><td>-2</td><td><strong>Data type:</strong></td><td>N2</td></tr>
<tr><td><strong>Change during operation:</strong></td><td>True</td><td></td><td></td></tr>
</table>
</div>

View the power in percent of the motor power set in parameter 1-20 Motor Power [kW].

### 40-39 Motor Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the torque in percent of the rated torque set in parameter 1-26 Motor Cont. Rated Torque.

<span id="page-632"></span>

## 5.33.4 40-4* Extend. Alarm Log

### 40-40 Fault Log: Ext. Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the present reference value applied on impulse or analog basis when the logged event occurred.

### 40-41 Alarm Log: Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor frequency when the logged event occurred.

### 40-42 Fault Log: Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor current measured when the logged event occurred.

### 40-43 Fault Log: Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor voltage when the logged event occurred.

### 40-44 Fault Log: DC Link Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the DC-link voltage when the logged event occurred.

### 40-45 Fault Log: Control Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the control word sent from the drive when the logged event occurred.

### 40-46 Fault Log: Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
</table>
</div>

<span id="page-633"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the status word sent from the drive when the logged event occurred.

### 40-47 Alarm Log: Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Nm</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor torque when the logged event occurred.

### 40-48 Alarm Log: CBM Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual CBM value for this alarm.

### 40-49 Alarm Log: CBM Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the CBM threshold for this alarm.

## 5.33.5 40-5* Advanced Control Settings

### 40-50 Flux Sensorless Model Shift

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to enable or disable the shifting between flux model 1 and flux model 2 at low speed. See also parameter 1-66 Min. Current at Low Speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Shifting between flux models 1 and 2 is disabled.</td></tr>
<tr><td>[1]</td><td>On</td><td>Shifting between flux models 1 and 2 is enabled.</td></tr>
</table>
</div>

### 40-51 Flux Sensorless Corr. Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 200.0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Adjust the flux correction gain used at low speed.

<span id="page-634"></span>

### 40-52 Speed PID Anti Windup Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This Flux parameter is active in the drive when the following parameters are set to 1 of the values listed here:

- Parameter 1-00 Configuration Mode

   - ¢ [0] Speed open loop or

   - ¢ [1] Speed closed loop or

   - ¢ [4] Torque open loop

- Parameter 1-01 Motor Control Principle

   - ¢ [2] Flux sensorless or

   - ¢ [3] Flux w/motor feedback

- Parameter 1-10 Motor Construction

   - ¢ [0] Asynchron or

   - ¢ [1] PM, non-salient SPM or

   - ¢ [2] PM, salient IPM

### 40-53 Current PID Anti Windup Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Paramter type:</strong></td><td>Range, 0 - 500%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This Flux parameter is active in the drive when the following parameters are set to 1 of the values listed here:

- Parameter 1-00 Configuration Mode

- ¢ [0] Speed open loop or

   - ¢ [1] Speed closed loop or

   - ¢ [4] Torque open loop

- Parameter 1-01 Motor Control Principle

   - ¢ [2] Flux sensorless or

   - ¢ [3] Flux w/motor feedback

- Parameter 1-10 Motor Construction

   - ¢ [0] Asynchron or

   - ¢ [1] PM, non-salient SPM or

   - ¢ [2] PM, salient IPM

### 40-55 Modulation Index

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 80 - 106%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-635"></span>

**NOTE:** This parameter is for IPM and SPM motors in VVC+ control principle only.

Activate this parameter by setting parameter 14-03 Overmodulation to [2] User Defined. Use this parameter to set the maximum modulation index and thus trim the application, especially if running with high-power motors without sine-wave filters. Increasing the maximum modulation index increases the motor voltage and improves efficiency and stability. Setting the modulation index too high may lead to torque ripples on the motor shaft.

### 40-56 Rotor Position Estimation Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 10 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When running IPM with high speed, high load, and low mains voltage, there is an increased risk of nuisance alarms. To reduce the risk of alarms, decrease the value, which then increases control stability.

## 5.33.6 40-6* IPv6 Settings

### 40-60 IPv6 Address Assignment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Disable</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the method for assigning the IP address. If selecting [0] Manual, the IP address can be set in parameter 40-61 IPv6 Address. To stop communication via IPv6, select [3] Disable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Manual</td><td></td></tr>
<tr><td>[1]</td><td>Auto configuration</td><td></td></tr>
<tr><td>[2]</td><td>DHCPv6</td><td></td></tr>
<tr><td>[3]*</td><td>Disable</td><td></td></tr>
</table>
</div>

### 40-61 IPv6 Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[39]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for configuring the IP address of the option in IPv6 format.

### 40-62 Prefix Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** If parameter 40-60 IPv6 Address is set to [1] Auto Configuration or [2] DHCPv6, this parameter is read-only.

<span id="page-636"></span>

Use this parameter for configuring the submask of the option.

### 40-63 Default Gateway

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 3 - 39</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[39]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for setting the default gateway for IPv6.

### 40-64 DHCPv6 Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 3 - 39</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[39]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the IP address of the detected DHCPv6 server.

### 40-65 Lease Expires IPv6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimD</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the remaining time for the currently assigned IP address by the DHCPv6 server in the format DD:HH:MM:SS.

### 40-66 Name Servers IPv6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[39]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the IP address found on the DHCPv6 server.

## 5.33.7 40-8* IoT Settings

### 40-80 IoT Profile

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disable</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0636-17.png){width=362px}

Select the profile to publish data on the selected IoT protocol.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disable</td><td></td></tr>
<tr><td>[1]</td><td>Profile 1</td><td></td></tr>
<tr><td>[2]</td><td>Profile 2</td><td></td></tr>
<tr><td>[3]</td><td>Profile 3</td><td></td></tr>
</table>
</div>

<span id="page-637"></span>

### 40-81 IoT Connection Info

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[64]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the status and configuration information of the current IoT protocol.

## 5.33.8 40-9* Security

### 40-90 UUID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 36 - 36</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[36]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The Universal Unique Identifier (UUID) identifies this device within the network.

### 40-92 802.1X Port-Based Network Access Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for setting the protocol used for network port access control using 802.1X.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disable</td><td></td></tr>
<tr><td>[1]</td><td>Enable EAP-TLS</td><td></td></tr>
</table>
</div>

![](../_img/p0637-12.png){width=362px}

### 40-99 Protocol Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the protocol status word for the drive in hex code.
