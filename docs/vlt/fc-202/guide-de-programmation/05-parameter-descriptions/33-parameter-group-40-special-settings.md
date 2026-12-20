# 5.33 Parameter Group 40- Special Settings

## 5.33.1 40-1* Aux. Functions Control

### 40-10 Kin. Back-up UdcRef

|**Default value:**|Size related|**Parameter type:**<br>Range, 300 - 1080 V|
|---|---|---|

<span id="page-630"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

Set DC-link voltage for kinetic backup mode. To set a higher DC-link voltage for riding through an unbalanced fault, set parameter 14-10 Mains Failure to [4] Kinetic back-up and leave parameter 40-14 Mains Loss Duration as set. If ride through is not required, set parameter 14-10 Mains Failure to either [1] Ctrl. ramp-down, [2] Ctrl. ramp-down, trip, or [5] Kinetic back-up, trip.

### 40-11 Kin. Back-up Integral Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.001 - 1.000 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

The kinetic back-up controller integral time value enables optimizing the DC-link voltage response. If there is external capacitance on the DC link, increase the value. To obtain a fast control response, decrease the value. However, if the value is too low, the process becomes unstable.

### 40-12 Kin.Back-up Lead Filter Time

|**Default value:**|0.150 s|**Parameter type:**|Range, 0.001 - 1.000 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

**NOTE:** This parameter is only valid in VVC+ control.

This parameter specifies the kinetic backup controller lead filter time. Increase this value to ensure stable DC-link voltage control for high-inertia applications.

### 40-13 Kin. Back-up Min Run Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.005 - 2 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

Minimum runtime of the kinetic back-up. Kinetic backup control must run during this time, even mains voltage can come back within this time span. The purpose of this function is to avoid the drive frequently changing in and out of kinetic back-up mode, if fluctuating mains voltage occurs.

### 40-14 Mains Loss Duration

|**Default value:**|60.00 s|**Parameter type:**|Range, 0.05 - 60.00 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|UInt16|**Change during operation:**|True|

Enter the maximum value of mains loss duration. When parameter 14-10 Mains Failure = [4] Kinetic Back-up, the DC-link voltage boosts to the value set in parameter 40-10 Kin. Back-up UdcRef. The drive then returns to normal operation. The drive allows 2 successive mains faults. A 3rd mains fault triggers a trip. Setting this parameter to 60 s disables the function.

<span id="page-631"></span>

### 40-15 Kin.Back-up Start Off

|**Default value:**|0.0 V|**Parameter type:**|Range, -200.0 - 200.0 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the voltage offset to be added to the kinetic backup reference to boost the gain when kinetic back-up is activated. This function is used in low-inertia applications.

## 5.33.2 40-2* PM Motor Specific

### 40-26 Individual Currents

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select whether or not to use individual axis currents for induction calculations.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|On||

## 5.33.3 40-3* Fieldbus Profile

### 40-37 Motor Current

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

View the current in percent of the motor current set in parameter 1-24 Motor Current.

### 40-38 Motor Power

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Conversion index:**|-2|**Data type:**|N2|
|**Change during**|True|||
|**operation:**||||

View the power in percent of the motor power set in parameter 1-20 Motor Power [kW].

### 40-39 Motor Torque

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

View the torque in percent of the rated torque set in parameter 1-26 Motor Cont. Rated Torque.

<span id="page-632"></span>

## 5.33.4 40-4* Extend. Alarm Log

### 40-40 Fault Log: Ext. Reference

|**Default value:**|0%|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the present reference value applied on impulse or analog basis when the logged event occurred.

### 40-41 Alarm Log: Frequency

|**Default value:**|0 Hz|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the actual motor frequency when the logged event occurred.

### 40-42 Fault Log: Current

|**Default value:**|0 A|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

View the motor current measured when the logged event occurred.

### 40-43 Fault Log: Voltage

|**Default value:**|0 V|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the motor voltage when the logged event occurred.

### 40-44 Fault Log: DC Link Voltage

|**Default value:**|0 V|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the DC-link voltage when the logged event occurred.

### 40-45 Fault Log: Control Word

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

View the control word sent from the drive when the logged event occurred.

### 40-46 Fault Log: Status Word

|**Default value:**<br>0|**Parameter type:**|Readout, Array [10]|
|---|---|---|

<span id="page-633"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|V2|**Change during operation:**|False|
|iew the status wor<br>**0-47 Alarm Log:**<br>**Default value:**|d sent from the drive when the l<br>**Torque**<br>0 Nm|ogged event occurred.<br>**Parameter type:**|Readout, Array [10]|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int32|**Change during operation:**|False|

View the status word sent from the drive when the logged event occurred.

### 40-47 Alarm Log: Torque

View the actual motor torque when the logged event occurred.

### 40-48 Alarm Log: CBM Value

|**Default value:**|0%|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual CBM value for this alarm.

### 40-49 Alarm Log: CBM Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

View the CBM threshold for this alarm.

## 5.33.5 40-5* Advanced Control Settings

### 40-50 Flux Sensorless Model Shift

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter to enable or disable the shifting between flux model 1 and flux model 2 at low speed. See also parameter 1-66 Min. Current at Low Speed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Shifting between flux models 1 and 2 is disabled.|
|[1]|On|Shifting between flux models 1 and 2 is enabled.|
|**0-51 Flux Senso**<br>**Default value:**|**rless Corr. Gain**<br>Size related|**Parameter type:**<br>Range, 0.1 - 200.0|
|**Setup:**|All setups|**Conversion index:**<br>-1|
|**Data type:**|Uint32|**Change during operation:**<br>True|

### 40-51 Flux Sensorless Corr. Gain

Adjust the flux correction gain used at low speed.

<span id="page-634"></span>

### 40-52 Speed PID Anti Windup Gain

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 500%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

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

|**Default value:**|Size related|**Paramter type:**|Range, 0 - 500%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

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

|**Default value:**|100%|**Parameter type:**|Range, 80 - 106%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-635"></span>

**NOTE:** This parameter is for IPM and SPM motors in VVC+ control principle only.

Activate this parameter by setting parameter 14-03 Overmodulation to [2] User Defined. Use this parameter to set the maximum modulation index and thus trim the application, especially if running with high-power motors without sine-wave filters. Increasing the maximum modulation index increases the motor voltage and improves efficiency and stability. Setting the modulation index too high may lead to torque ripples on the motor shaft.

### 40-56 Rotor Position Estimation Gain

|**Default value:**|100%|**Parameter type:**|Range, 10 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

When running IPM with high speed, high load, and low mains voltage, there is an increased risk of nuisance alarms. To reduce the risk of alarms, decrease the value, which then increases control stability.

## 5.33.6 40-6* IPv6 Settings

### 40-60 IPv6 Address Assignment

|**Default value:**|[3] Disable|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the method for assigning the IP address. If selecting [0] Manual, the IP address can be set in parameter 40-61 IPv6 Address. To stop communication via IPv6, select [3] Disable.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Manual|||
|[1]|Auto configuration|||
|[2]|DHCPv6|||
|[3]*|Disable|||
|**0-61 IPv6 Address**<br>**Default value:**|Size related|**Parameter type:**|Array [4]|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[39]|**Change during operation:**|True|

### 40-61 IPv6 Address

Use this parameter for configuring the IP address of the option in IPv6 format.

### 40-62 Prefix Length

|**Default value:**|0|**Parameter type:**|Array [4]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** If parameter 40-60 IPv6 Address is set to [1] Auto Configuration or [2] DHCPv6, this parameter is read-only.

<span id="page-636"></span>

Use this parameter for configuring the submask of the option.

### 40-63 Default Gateway

|**Default value:**|Size related|**Parameter type:**|Range, 3 - 39|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[39]|**Change during operation:**|True|

Use this parameter for setting the default gateway for IPv6.

### 40-64 DHCPv6 Server

|**Default value:**|Size related|**Parameter type:**|Range, 3 - 39|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[39]|**Change during operation:**|True|

This parameter shows the IP address of the detected DHCPv6 server.

### 40-65 Lease Expires IPv6

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimD|**Change during operation:**|True|

This parameter shows the remaining time for the currently assigned IP address by the DHCPv6 server in the format DD:HH:MM:SS.

### 40-66 Name Servers IPv6

|**Default value:**|Size related|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[39]|**Change during operation:**|True|

This parameter shows the IP address found on the DHCPv6 server.

## 5.33.7 40-8* IoT Settings

### 40-80 IoT Profile

|**Default value:**|[0] Disable|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0636-17.png){width=362px}

Select the profile to publish data on the selected IoT protocol.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disable||
|[1]|Profile 1||
|[2]|Profile 2||
|[3]|Profile 3||

<span id="page-637"></span>

### 40-81 IoT Connection Info

|**Default value:**|0|**Parameter type:**|Array [8]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[64]|**Change during operation:**|True|

Shows the status and configuration information of the current IoT protocol.

## 5.33.8 40-9* Security

### 40-90 UUID

|**Default value:**|Size related|**Parameter type:**|Range, 36 - 36|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[36]|**Change during operation:**|True|

The Universal Unique Identifier (UUID) identifies this device within the network.

### 40-92 802.1X Port-Based Network Access Control

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter for setting the protocol used for network port access control using 802.1X.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disable||
|[1]|Enable EAP-TLS||

![](../_img/p0637-12.png){width=362px}

### 40-99 Protocol Status Word

|**Default value:**|0|**Parameter type:**|Array [10]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the protocol status word for the drive in hex code.
