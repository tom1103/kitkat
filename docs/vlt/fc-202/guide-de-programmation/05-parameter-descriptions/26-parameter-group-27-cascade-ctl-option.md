# 5.26 Parameter Group 27- Cascade CTL Option

## 5.26.1 Introduction to Cascade Controller Option Parameters

Parameter group 27-** Cascade CTL Option is available if 1 of the following conditions is met:

- VLT® Extended Cascade Controller MCO 101 is installed.

- VLT® Advanced Cascade Controller MCO 102 is installed.

- The drive was ordered with type code LXX1.

### Relay wiring configuration using MCO 101 or MCO 102

For a detailed description of commissioning for mixed pump and master/follower applications (using relay operation), refer to VLT® Cascade Controller Options MCO 101/102 Operating Instructions.

<span id="page-549"></span>

### Serial communication wiring configuration

The serial communication wiring configuration supports the master/follower cascade controller setup controlling up to 8 pumps in total. Basic functionality and staging principles are programmed via parameter group 27-** Cascade CTL Option supporting configurations of up to 8 drives/pumps.

In water distributions systems, it is usually a requirement that the cascade system has s redundant master functionality. This functionality can be achieved by having a cascade controller enabled in multiple drives in the same system.

At least 1 of the drives in the setup must have parameter group 27-** Cascade CTL Option enabled. When this parameter group is available, [23] Modbus multi master is enabled in parameter 8-30 Protocol.

When master functionality is used with [23] Modbus multi master in parameter 8-30 Protocol, this will take up setup 1 and setup 2. The remaining setups can be used for other purposes. All drives capable of being assigned as master power up as being a follower. The drive with the lowest address in the system will be the first to be assigned as master, and thereby keeping the remaining drives in follower setup. If an assigned master fails, or is powered off due to maintenance, the next lowest address is assigned automatically as master. If the drive with a lower address is reinserted into the system, the lowest address will be reinserted as a follower. Assignment of master functionality to the lowest address in the system, does NOT happen automatically. When appropriate, for example during night time, the assigned master drive must be power-cycled. The lowest address will then be assigned master of the system.

**NOTE:** Each possible master must have its own feedback signal.

If a drive must act differently when being assigned as master compared to being assigned as follower, this difference can be programmed as parameter differences between setup 1 (master closed loop) and setup 2 (follower open loop).

Drives must be addressed with a unique address or forward-running number. For follower drives, set [2] Modbus RTU in parameter 8-30 Protocol. Reaction at communication loss can be set in parameter 8-03 Control Timeout Time and parameter 8-04 Control Timeout Function. Apply this setting to all drives in the system. This configuration only supports the master/follower mode.

**NOTE:** Terminate the RS-485 bus with a resistor at both ends. For this purpose, set switch S801 on the control card to ON.

<span id="page-550"></span>

![](../_img/p0550-01.png){width=683px}

![](../_img/p0550-02.png){width=702px}

**Figure 128: Serial Communication Wiring**

## 5.26.2 Master/Follower Configuration

The master/follower cascade control mode offers the best performance, the most precise control, and maximum energy savings. This mode controls multiple equally-sized pumps in parallel, runs all pumps at the same speed, and stages the pumps on and off according to system requirements.

Compared to the closed-loop cascade control using feedback, the master drive uses the speed values from the follower drives for controlling when to either stage or destage pumps.

Set the stage-on and destage speed according to the system requirements to obtain the highest energy savings. In the master/follower configuration, the master drive runs in closed loop, while the follower drives run in open loop. All follower drives are connected to mains and the motor in the same way as the master drive. In this configuration, each pump is controlled by a drive. All pumps and drives must be of the same size.

## 5.26.3 Mixed-pump Configuration

This configuration combines some of the benefits of the master/follower configuration with some of the initial cost savings of the fixedspeed configuration. Use this configuration when the extra capacity of the fixed pump is rarely needed.

The mixed-pump configuration supports a mix of variable-speed pumps connected to the drives with extra fixed-speed pumps. First, the variable-speed pumps are staged on and destaged based on the drive speed. After that, the fixed-speed pumps are staged on and destaged based on the feedback pressure.

**NOTE:** All drives must have the same power range. All variable-speed pumps must be of the same size. Fixed-speed pumps can be of different sizes.

<span id="page-551"></span>

![](../_img/p0551-01.png){width=682px}

**Figure 129: Mixed-pump Configuration**

## 5.26.4 Unequal Pump Size Configuration

The unequal pump size configuration supports a limited mix of fixed-speed pumps in different sizes. This configuration provides the larges range of system output with the smallest number of pumps.

## 5.26.5 Using Soft Starters for Fixed-speed Pumps

In a mixed-pump configuration, contactors can be replaced with soft starters.

**NOTE:** Mixing soft starters and contactors hinders the control of the output pressure during the staging and destaging transitions. The use of soft starters delays staging due to the ramp time of a fixed-speed pump.

## 5.26.6 27-0* Control & Status

The parameters in this parameter group are used for monitoring and controlling pumps.

### 27-01 Pump Status

|**Default value:**|[0] Ready|**Parameter type:**|Readout, Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows the status of each pump in the system.

|**Index**|**Status**|**Description**|
|---|---|---|
|[0]*|Ready|The pump is available for use by the Cascade Controller.|
|[1]|On drive|The pump is:|
|||l<br>running.|
|||l<br>connected to the drive.|
|||l<br>controlled by the Cascade Controller.|

<span id="page-552"></span>

|**Index**|**Status**|**Description**|
|---|---|---|
|[2]|On mains|The pump is:<br>l<br>running.<br>l<br>connected to mains.<br>l<br>controlled by the Cascade Controller.|
|[3]|Offline - off|The pump is off and not available for use by the Cascade<br>Controller.|
|[4]|Offline - on mains|The pump is:<br>l<br>running.<br>l<br>connected to mains.|
|||l<br>not available for use by the Cascade Controller.|
|[5]|Offline - on drive|The pump is:<br>l<br>running.<br>l<br>connected to the drive.|
|||l<br>Not available for use by the Cascade Controller.|
|[6]|Offline - fault|The pump is:<br>l<br>running.|
|||l<br>connected to mains.<br>l<br>not available for use by the Cascade Controller.|
|[7]|Offline - hand|The pump is:<br>l<br>running.|
|||l<br>connected to mains.|
|||l<br>Not available for use by the Cascade Controller.|
|[8]|Offline - external interlock|The pump is off and is externally interlocked.|
|[9]|Spinning|The Cascade Controller is off and is externally interlocked.|
|[10]|No relay connection|The pump is not directly connected to the drive, and a relay is not<br>assigned to the pump.|

### 27-02 Manual Pump Control

|**Default value:**|[0] No operation|**Parameter type:**|Option, Array [9]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is a command parameter that allows manual control of individual pump states. Selecting 1 of the options executes the command in the option and then returns to option [0] No operation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|The drive does not issue any commands.|
|[1]|Online|The pump is available to the Cascade Controller.|
|[2]|Alternate - on|The drive forces the selected pump to be the lead pump.|
|[3]|Offline - off|The drive turns off the pump and makes it unavailable for<br>cascading.|

<span id="page-553"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[4]|Offline - on|The drive turns on the pump and<br>cascading.|makes it unavailable for|
|[5]|Offline - spin|The drive initiates a pump spin.||
|**7-03 Current Ru**<br>**Default value:**|**ntime Hours**<br>0 h|**Parameter type:**|Readout, Array [9]|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|True|

### 27-03 Current Runtime Hours

This parameter shows the total number of hours that each pump has run since the last reset. This value is used to balance the running hours between pumps. To reset the value to 0, use parameter 27-91 Cascade Reference.

### 27-04 Pump Total Lifetime Hours

|**Default value:**|0 h|**Parameter type:**|Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|True|

**NOTE:** Do not use this parameter to set a certain value for maintenance purposes.

This parameter shows the total hours run for each connected pump.

## 5.26.7 27-1* Configuration

Use the parameters in this group for configuring the Cascade Controller option.

### 27-10 Cascade Controller

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Select the operating mode for the Cascade Controller. To enable the cascade controller functionality, set parameter 1-00 Configuration Mode to [3] Closed loop.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|Turns off the Cascade Controller option.|
|[1]|Master/follower|Select this option to use only variable-speed pumps connected to<br>drives. Selecting this option sets parameter8-30 Protocolto[23]<br>Modbus multi master.|
|[2]|Mixed pumps|Select this option to use both variable and fixed-speed pumps.|
|[3]|Basic cascade control|Turns off the Cascade Controller option and reverts to basic<br>cascade operation (see parameter group25-** Cascade Controller<br>for more information). Selecting this option increases the number<br>of pumps that the basic Cascade Controller can control. The extra<br>relays on the option can be used to extend the basic Cascade<br>Controller with 3 relays.|

<span id="page-554"></span>

### 27-11 Number of Drives

|**Default value:**|Size related|**Parameter type:**|Range, 1 - 8|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

This parameter shows how many drives the Cascade Controller controls. Depending on the option installed, the Cascade Controller can control the following number of drives:

- VLT® Extended Cascade Controller MCO 101: 1–6

- VLT® Advanced Cascade Controller MCO 102: 1–8

- Cascade CTL License software (type code LXX1): 1–8

### 27-12 Number of Pumps

|**Default value:**|Size related|**Parameter type:**|Range, 2 - 8|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

This parameter shows how many pumps the Cascade Controller controls. Depending on the configuration, the Cascade Controller can control the following number of pumps:

- VLT® Extended Cascade Controller MCO 101: 0–6

- VLT® Advanced Cascade Controller MCO 102: 0–8

- Cascade CTL License software (type code LXX1): 1–8

### 27-13 Max Number of Pumps Running

|**Default value:**|Size related|**Parameter type:**|Range, 1 - 8|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows the number of pumps that are currently running.

### 27-14 Pump Capacity

|**Default value:**|Size related|**Parameter type:**|Array [9]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Enter the capacity of each pump in the system relative to the 1st pump. This is an indexed parameter with 1 entry per pump. The capacity of the 1st pump is 100%.

### 27-16 Runtime Balancing

|**Default value:**|[0] Balanced priority 1|**Parameter type:**|Option, Array [9]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during configuration:**|True|

Set the priority of each pump for balancing its running hours. Pumps with the same priority are staged/destaged based on the running hours.

<span id="page-555"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Balanced priority 1|Turned on first, turned off last.|
|[1]|Balanced priority 2|Turned on if no priority 1 pumps are available. Turned off before<br>priority 1 pumps are turned off.|
|[2]|Spare pump|Turned on last, turned off first.|
|**7-17 Motor Star**<br>**Default value:**|**ters**<br>[0] Direct online|**Parameter type:**<br>Option|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>False|

### 27-17 Motor Starters

Select the type of the mains starter for the fixed-speed pumps. All fixed-speed pumps must have the same starter type.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Direct online||
|[1]|Soft starter|This option adds a delay when staging and destaging pumps.<br>The delay is defined in parameter27-41 Ramp Down Delayand<br>parameter27-42 Ramp Up Delay.|
|[2]|Star/delta|This option adds a delay when staging pumps. The delay is<br>defined in parameter27-42 Ramp Up Delay.|

### 27-18 Spin Time for Unused Pumps

|**Default value:**|Size related|**Parameter type:**|Range, 0=Off - 99 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

**NOTE:** Ensure that the value in this parameter does not cause overpressure in the system.

Enter the time to spin unused pumps. If a fixed-speed pump has not run in the last 72 hours, it is turned on for this time. This function prevents the damage caused by leaving the pump off for too long. To disable the function, set the value of this parameter to 0.

### 27-19 Reset Current Runtime Hours

|**Default value:**|[0] Do not reset|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select [1] Do reset to reset all current run-time hours to 0. The run-time hours value is used for run-time balancing.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Do not reset||
|[1]|Do reset||

## 5.26.8 27-2* Bandwidth Settings

Parameters for configuring the control response.

<span id="page-556"></span>

### 27-20 Normal Operating Range

|**Default value:**|Size related|**Parameter type:**|Range,|1 - 100%|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0||
|**Data type:**|Uint8|**Change during operation:**|True||

Enter the maximum offset from the setpoint before a pump may be added or removed. The value is a percentage of parameter 21-12 Ext. 1 Maximum Reference. The system must be outside the normal operating range for the time specified in parameter 27-23 Staging Delay or parameter 27-24 Destaging Delay before a cascade operation takes place. Normal operation is operation with at least 1 variable-speed pump available.

![](../_img/p0556-05.png){width=412px}

**Figure 130: SBW Staging Delay**

![](../_img/p0556-07.png){width=683px}

**Figure 131: SBW Destaging Delay**

### 27-21 Override Limit

|**Default value:**|100%|**Parameter type:**|Range, 0 - 100=Disabled %|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-557"></span>

Enter the maximum offset from the setpoint before a pump is added or removed immediately, for example, if there was a sudden water demand. The value is a percentage of parameter 21-12 Ext. 1 Maximum Reference. This parameter allows responding to sudden changes in demand without a delay. The override functionality can be disabled by setting this parameter to 100%.

![](../_img/p0557-02.png){width=682px}

**Figure 132: OBW Time**

### 27-22 Fixed Speed Only Operating Range

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 27-21|
|---|---|---|---|
|**Conversion index:**|0|**Data type:**|Uint8|
|**Change during**|True|||
|**operation:**||||

Enter the allowed offset from the setpoint at which a fixed-speed pump is added or removed when there are no operational variablespeed pumps. The value is a percentage value of parameter 21-12 Ext. 1 Maximum Reference. The system must be outside this limit for the time specified in parameter 27-23 Staging Delay or parameter 27-24 Destaging Delay before a cascade operation takes place.

<span id="page-558"></span>

![](../_img/p0558-01.png){width=10px}

![](../_img/p0558-02.png){width=412px}

**Figure 133: SBW Staging Delay**

![](../_img/p0558-04.png){width=683px}

**Figure 134: SBW Destaging Delay**

### 27-23 Staging Delay

|**Default value:**|15 s|**Parameter type:**|Range, 0 - 3000 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the time during which the system feedback must remain below the operating range before a fixed-speed pump is turned on. If the system is operating with at least 1 variable-speed pump available, parameter 27-20 Normal Operating Range is used. If no variable-speed pumps are available, parameter 27-22 Fixed Speed Only Operating Range is used.

### 27-24 Destaging Delay

|**Default value:**|15 s|**Parameter type:**|Range, 0 - 3000 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-559"></span>

Enter the time during which the system feedback must remain above the operating range before a pump is turned off. If the system is operating with at least 1 variable-speed pump available, parameter 27-20 Normal Operating Range is used. If no variable-speed pumps are available, parameter 27-22 Fixed Speed Only Operating Range is used.

### 27-25 Override Hold Time

|**Default value:**|10 s|**Parameter type:**|Range, 0 - 300 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the minimum time that must elapse after staging or destaging before another staging or destaging may take place due to the system exceeding the value in parameter 27-21 Override Limit. This value allows the system to stabilize after a pump is turned on or off. If this delay is not long enough, the transients caused by turning a pump on or off may cause the system to add or remove another pump unnecessarily.

### 27-27 Min Speed Destage Delay

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 300=Disabled s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the time that the lead pump must run at minimum speed while the system feedback is still inside the normal operating band before a pump is turned off to save energy. Energy savings are achieved by turning off a pump if all variable-speed pumps are operating at minimum speed, but the feedback is still within the specified band. Under these conditions, a pump may be turned off and the system is still able to maintain control. The pumps that remain on operate more efficiently.

![](../_img/p0559-08.png){width=682px}

**Figure 135: Destage Function Time**

## 5.26.9 27-3* Staging Speed

The parameters in this group are used for configuring the master/follower control response.

### 27-30 Auto Tune Staging Speeds

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-560"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled|When this option is selected, the drive calculates and keeps<br>parameters27-31to27-34up to date. If any of these 4 parameters<br>are modified via fieldbus or LCP, the new values are used but are<br>continuously tuned automatically. The drive recalculates and<br>updates the parameters when staging occurs and optimizes<br>the settings to ensure high performance and low energy<br>consumption.|
|**27-31 Stage On S**|**peed [RPM]**||
|**Default value:**|Size related|**Parameter type:**<br>Array [11]|
|**Setup:**|All setups|**Conversion index:**<br>67|
|**Data type:**|Uint16|**Change during operation:**<br>True|

To be used if RPM is selected. If the lead pump is operating above Stage On Speed for the time specified in parameter 27-23 Staging Delay and a variable-speed pump is available, it is turned on.

![](../_img/p0560-03.png){width=683px}

**Figure 136: SBW Staging Delay**

<span id="page-561"></span>

![](../_img/p0561-01.png){width=682px}

**Figure 137: SBW Destaging Delay**

### 27-32 Stage On Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Array [11]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

If the lead pump speed is exceeding the value in this parameter for the time specified in parameter 27-23 Staging Delay, and a variablespeed pump is available, the variable-speed pump is turned on.

### 27-33 Stage Off Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Array [11]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

If the lead pump speed is lower than the value in this parameter for the time specified in parameter 27-24 Destaging Delay, and more than 1 variable-speed pump is on, a variable-speed pump is turned off.

### 27-34 Stage Off Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Array [11]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

If the lead pump speed is lower than the value in this parameter for the time specified in parameter 27-24 Destaging Delay, and more than 1 variable-speed pump is on, a variable-speed pump is turned off.

## 5.26.10 27-4* Staging Settings

Parameters in this group are used for configuring the staging transition.

### 27-40 Auto Tune Staging Settings

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0561-16.png){width=701px}

<span id="page-562"></span>

When this parameter is enabled, the staging and destaging thresholds are auto tuned during operation. The settings are optimized to prevent the pressure from overshooting or undershooting when staging and destaging pumps.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

![](../_img/p0562-03.png){width=362px}

### 27-41 Ramp Down Delay

|**Default value:**|10 s|**Parameter type:**|0 - 120 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the delay between turning on a pump controlled by a soft starter and ramping down a pump controlled by the drive. This parameter is only used for soft starter and start/delta-controlled pumps.

![](../_img/p0562-07.png){width=683px}

**Figure 138: Ramp Down Delay**

### 27-42 Ramp Up Delay

|**Default value:**|2 s|**Parameter type:**|Range, 0 - 12 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the delay between turning off a pump controlled by a soft starter and ramping up a soft starter and ramping up a pump controlled by the drive. This parameter is only used for soft starter-controlled pumps, and not for star/delta-controlled pumps.

<span id="page-563"></span>

![](../_img/p0563-01.png){width=682px}

**Figure 139: Ramp-up Delay**

### 27-43 Staging Threshold

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the speed in the staging ramp at which the fixed-speed pump is turned on. The value is a percentage of the maximum pump speed. If parameter 27-0 Auto Tune Staging Settings is set to [1] Enabled, parameter 27-43 Staging Threshold and parameter 27-44 Destaging Threshold are kept up to date with the new calculated values. If parameters 27-43 and 27-44 are modified via the fieldbus or the LCP, the new values are used but are continuously tuned automatically.

![](../_img/p0563-06.png){width=682px}

**Figure 140: Staging Threshold**

### 27-44 Destaging Threshold

![](../_img/p0563-09.png){width=703px}

Enter the speed in the staging ramp at which the fixed-speed pump is turned off. The value is a percentage of the maximum pump speed. If parameter 27-40 Auto Tune Staging Settings is set to [1] Enabled, parameter 27-43 Staging Threshold and 27-44 Destaging Threshold are kept up to date with the new calculated values. If parameters 27-43 and 27-44 are modified via the fieldbus or the LCP, the new values are used but are continuously tuned automatically.

<span id="page-564"></span>

![](../_img/p0564-01.png){width=683px}

**Figure 141: Destaging Threshold**

### 27-45 Staging Speed [RPM]

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the actual staging speed based on the staging threshold.

### 27-46 Staging Speed [Hz]

|**Default value:**|0 Hz|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the actual staging speed based on the staging threshold.

### 27-47 Destaging Speed [RPM]

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the actual destaging speed based on the destaging threshold.

### 27-48 Destaging Speed [Hz]

|**Default value:**|0 Hz|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the actual destaging speed based on the destaging threshold.

### 27-49 Staging Principle

|**Default value:**|[0] Normal|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

<span id="page-565"></span>

Using the Rapid Staging function is convenient in systems with rapid demand changes. When [1] Rapid staging is selected, the drive returns to closed-loop operation immediately after a pump was either staged or destaged.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Normal||
|[1]|Rapid staging|The drive returns to closed-loop operation immediately after|
|||staging or destaging a pump.|

## 5.26.11 27-5* Alternate Settings

The parameters in this group are for configuring alternation.

### 27-50 Automatic Alternation

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

When this parameter is enabled, the Cascade Controller selects the best time to alternate the lead pump.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|The Cascade Controller is not allowed to select the best time to<br>alternate the lead pump.|

### 27-51 Alternation Event

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select if alternation at destaging should be allowed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Alternation at destaging is not possible.|
|[1]|At destage|Alternation at destaging is possible.|
|**7-52 Alternatio**<br>**Default value:**|**n Time Interval**<br>0 min|**Parameter type:**<br>Range, 0=Disabled - 10080 min|
|**Setup:**|All setups|**Conversion index:**<br>70|
|**Data type:**|Uint16|**Change during operation:**<br>True|

### 27-52 Alternation Time Interval

Enter the time between alternations. Disable the alternation by entering the value 0. Parameter 27-53 Alternation Timer Value shows the time remaining until the next alternation occurs.

### 27-53 Alternation Time Value

|**Default value:**|0 min|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|70|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0565-17.png){width=701px}

<span id="page-566"></span>

Shows the time remaining before an interval-based alternation occurs. Parameter 27-52 Alternation Time Interval defines the time interval.

### 27-54 Alternation At Time of Day

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enable alternating pumps at a specific time of day. The time is set in parameter 27-55 Alternation Predefined Time. This parameter requires a real-time clock.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

![](../_img/p0566-06.png){width=362px}

### 27-55 Alternation Predefined Time

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDayWoDate|**Change during operation:**|True|

Enter the time of day for pump alternation. This parameter is only available if parameter 27-54 Alternation At Time of Day is set to [1] Enabled.

### 27-56 Alternate Capacity is <

|**Default value:**|0%|**Parameter type:**|Range, 0=Off - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter ensures that the lead pump is operating at a speed lower than a certain value before the time-based alternation takes place. This behavior ensures that alternation only takes place when the interruption in operation does not affect the quality of the process and minimizes the system disturbance caused by alternations. The value is a percentage of the capacity of pump 1. Setting this parameter to 0% disables it.

### 27-58 Run Next Pump Delay

|**Default value:**|0.1 s|**Parameter type:**|Range, 0.1 - 5 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the delay between stopping the current lead pump and starting the next lead pump during alternation. This parameter gives the contactors time to switch while both pumps are stopped.

<span id="page-567"></span>

![](../_img/p0567-01.png){width=682px}

**Figure 142: Run Next Pump Delay**

## 5.26.12 27-6* Digital Inputs

The parameters in this group are for configuring digital inputs. The parameters are only available if VLT® Advanced Cascade Controller MCO 102 is installed.

### 27-60 Terminal X66/1 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0567-07.png){width=362px}

Select the function for this digital input.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function||
|[1]|Reset||
|[2]|Coast inverse||
|[3]|Coast and reset inv||
|[5]|DC-brake inverse||
|[6]|Stop inverse||
|[7]|External interlock||
|[8]|Start||
|[9]|Latched start||
|[10]|Reversing||
|[11]|Start reversing||
|[14]|Jog||
|[15]|Preset reference on||
|[16]|Preset ref bit 0||
|[17]|Preset ref bit 1||
|[18]|Preset ref bit 2||
|[19]|Freeze reference||

![](../_img/p0567-10.png){width=702px}

<span id="page-568"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[20]|Freeze output|
|[21]|Speed up|
|[22]|Speed down|
|[23]|Set-up select bit 0|
|[24]|Set-up select bit 1|
|[34]|Ramp bit 0|
|[36]|Mains failure inverse|
|[37]|Emergency mode|
|[42]|Ref source bit 0|
|[51]|hand/auto start|
|[52]|Run permissive|
|[53]|Hand start|
|[54]|Auto start|
|[55]|DigiPot increase|
|[56]|DigiPot decrease|
|[57]|DigiPot clear|
|[62]|Reset counter A|
|[65]|Reset counter B|
|[66]|Sleep mode|
|[75]|MCO specific|
|[78]|Preset preventive maintenance word|
|[80]|PTC card 1|
|[85]|Latched pump derag|
|[86]|Flow confirmation|
|[87]|Reset flow totalized volume counter|
|[88]|Reset flow actual volume counter|
|[89]|Reset derag counter|
|[120]|Lead pump start|
|[121]|Lead pump alternation|
|[130]|Pump 1 interlock|
|[131]|Pump 2 interlock|
|[132]|Pump 3 interlock|
|[133]|Pump 4 interlock|
|[134]|Pump 5 interlock|
|[135]|Pump 6 interlock|
|[136]|Pump 7 interlock|
|[137]|Pump 8 interlock|

![](../_img/p0568-02.png){width=701px}

<span id="page-569"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[138]|Pump 9 interlock||
|[139]|Pump 1 inverse interlock||
|[140]|Pump 2 inverse interlock||
|[141]|Pump 3 inverse interlock||
|[142]|Pump 4 inverse interlock||
|[143]|Pump 5 inverse interlock||
|[144]|Pump 6 inverse interlock||
|[145]|Pump 7 inverse interlock||
|[146]|Pump 8 inverse interlock||
|[147]|Pump 9 inverse interlock||
|[190]|Emcy mode ref bit 0||
|[191]|Emcy mode ref bit 1||
|[192]|Emcy mode ref bit 2||
|[193]|Emergency setup bit 0||
|[194]|Emergency setup bit 1||
|[195]|Test emcy mode||
|[196]|Reset emcy mode||

![](../_img/p0569-02.png){width=362px}

### 27-61 Terminal X66/3 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-62 Terminal X66/5 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-63 Terminal X66/7 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-64 Terminal X66/9 Digital Input

|**Default value:**<br>–|**Parameter type:**<br>Option|
|---|---|

<span id="page-570"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-65 Terminal X66/11 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-66 Terminal X66/13 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

## 5.26.13 27-7* Connections

The parameters in this group are for configuring relay connections.

### 27-70 Relay

|**Default value:**|[0] Standard relay|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

This parameter is only relevant for a relay wiring configuration. Use this parameter to set up the function of the option relays. This parameter is an array. The visibility of options depends on the MCO option installed in the drive.

- VLT® Extended Cascade Controller MCO 101: Relays 10–12 are available.

- VLT® Advanced Cascade Controller MCO 102: Relays 13–20 are available.

In any case, the standard relays (Relay 1 and relay 2), and the relays in the VLT® Relay Option MCB 105 are available. To set the function of a specific relay, select the relay and then select the function. If the option [0] Standard relay is selected, the relay can be used as a general-purpose relay and the function can be set in parameter group 5-4* Relays.

|**Option**|**Navn**|**Description**|
|---|---|---|
|[0]*|Standard relay|Enable follower drive X.|
|[1]|Drive 2 enable||
|[2]|Drive 3 enable||
|[3]|Drive 4 enable||
|[4]|Drive 5 enable||
|[5]|Drive 6 enable||
|[6]|Drive 7 enable||
|[7]|Drive 8 enable||

![](../_img/p0570-18.png){width=702px}

<span id="page-571"></span>

|**Option**|**Navn**|**Description**|
|---|---|---|
|[8]|Pump 1 to drive 1||
|[9]|Pump 1 to drive 2||
|[10]|Pump 1 to drive 3||
|[11]|Pump 1 to drive 4||
|[12]|Pump 1 to drive 5||
|[13]|Pump 1 to drive 6||
|[14]|Pump 1 to drive 7||
|[15]|Pump 1 to drive 8||
|[16]|Pump 2 to drive 1||
|[17]|Pump 2 to drive 2||
|[18]|Pump 2 to drive 3||
|[19]|Pump 2 to drive 4||
|[20]|Pump 2 to drive 5||
|[21]|Pump 2 to drive 6||
|[22]|Pump 2 to drive 7||
|[23]|Pump 2 to drive 8||
|[24]|Pump 3 to drive 1||
|[25]|Pump 3 to drive 2||
|[26]|Pump 3 to drive 3||
|[27]|Pump 3 to drive 4||
|[28]|Pump 3 to drive 5||
|[29]|Pump 3 to drive 6||
|[30]|Pump 3 to drive 7||
|[31]|Pump 3 to drive 8||
|[32]|Pump 4 to drive 1||
|[33]|Pump 4 to drive 2||
|[34]|Pump 4 to drive 3||
|[35]|Pump 4 to drive 4||
|[36]|Pump 4 to drive 5||
|[37]|Pump 4 to drive 6||
|[38]|Pump 4 to drive 7||
|[39]|Pump 4 to drive 8||
|[40]|Pump 5 to drive 1||
|[41]|Pump 5 to drive 2||
|[42]|Pump 5 to drive 3||
|[43]|Pump 5 to drive 4||
|[44]|Pump 5 to drive 5||

![](../_img/p0571-02.png){width=701px}

<span id="page-572"></span>

|**Option**|**Navn**|**Description**|
|---|---|---|
|[45]|Pump 5 to drive 6||
|[46]|Pump 5 to drive 7||
|[47]|Pump 5 to drive 8||
|[48]|Pump 6 to drive 1||
|[49]|Pump 6 to drive 2||
|[50]|Pump 6 to drive 3||
|[51]|Pump 6 to drive 4||
|[52]|Pump 6 to drive 5||
|[53]|Pump 6 to drive 6||
|[54]|Pump 6 to drive 7||
|[55]|Pump 6 to drive 8||
|[56]|Pump 7 to drive 1||
|[57]|Pump 7 to drive 2||
|[58]|Pump 7 to drive 3||
|[59]|Pump 7 to drive 4||
|[60]|Pump 7 to drive 5||
|[61]|Pump 7 to drive 6||
|[62]|Pump 7 to drive 7||
|[63]|Pump 7 to drive 8||
|[64]|Pump 8 to drive 1||
|[65]|Pump 8 to drive 2||
|[66]|Pump 8 to drive 3||
|[67]|Pump 8 to drive 4||
|[68]|Pump 8 to drive 5||
|[69]|Pump 8 to drive 6||
|[70]|Pump 8 to drive 7||
|[71]|Pump 8 to drive 8||
|[72]|Pump 1 to mains||
|[73]|Pump 2 to mains||
|[74]|Pump 3 to mains||
|[75]|Pump 4 to mains||
|[76]|Pump 5 to mains||
|[77]|Pump 6 to mains||
|[78]|Pump 7 to mains||
|[79]|Pump 8 to mains||

<span id="page-573"></span>

## 5.26.14 27-8* Advanced Settings

The parameters in this group contain the advanced settings for the Cascade Controller.

### 27-80 MultiMaster Primary Restore

|**Default value:**|[0] Resume|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|Resume|With this option selected, the m<br>master.|astership returns to the primary|
|[1]|Hold|This option retains the backup m<br>the primary master is received.|aster even when a response from|

### 27-81 Master Setup

|**Default value:**|[1] Set-up 1|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Use this parameter for configuring the setup to be used by the master when working in a multi-master system.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|Set-up 1||
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||

## 5.26.15 27-9* Readouts

This parameter group contains readout parameters for the Cascade CTL Option.

### 27-91 Cascade Reference

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|True|

This parameter shows the reference output for the follower drives. This reference is available even when the master drive is stopped. This is the speed that the drive operates at or would be operating at if it was on. The value is a percentage of parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz].

### 27-92 % Of Total Capacity

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-574"></span>

This parameter shows the operating point as a percentage value of the total system capacity. 100% means that all pumps are on at full speed.

### 27-93 Cascade Option Status

|**Default value:**|[0] Disabled|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows the status of the cascade system.

|**Index**|**Status**|**Description**|
|---|---|---|
|[0]*|Disabled|The cascade option is not used.|
|[1]|Off|The cascade function is turned off.|
|[2]|Running|The cascade function is running normally.|
|[3]|Running at FSBW|The cascade function is running in the fixed-speed mode. No<br>variable-speed pumps are available.|
|[4]|Jogging|The system is running at the jog speed set in parameter3-11 Jog<br>Speed [HZ].|
|[5]|In open loop|The control principle is set to open loop.|
|[6]|Freezed|The system is frozen in the current state. No changes take place.|
|[7]|Coast|The system is stopped due to coasting.|
|[8]|Alarm|The system is operating with an alarm.|
|[9]|Staging|A staging operation is in progress.|
|[10]|Destaging|A destaging operation is in progress.|
|[11]|Alternating|An alternation operation is in progress.|
|[12]|All offline||
|[13]|Cascade CTL sleep||

### 27-94 Cascade System Status

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

This parameter shows the status of each individual pump. The value depends on the wiring configuration.

- Relay wiring configuration:

   - ¢ The parameter shows the status of all relays configured in the system. The value has the format PUMP_NUMBER:PUMP_STATUS. PUMP_STATUS can have 1 of the following values: 0, R, D, X. For example, 1:D 2:R 3:0 4:X

D: Variable-speed pump. R: Fixed-speed pump. 0: Not running. X: Interlock

- Serial communication wiring configuration:

   - ¢ The parameter shows the system status. The value has the format MASTER/FOLLOWER:PUMP_STATUS. PUMP_STATUS can have 1 of the following values: 0, D, X. For example, M:D F:0 F:X

      - D: Variable-speed pump. 0: Not running. X: Interlock or OFF mode. x: Tripped or no communication.

<span id="page-575"></span>

### 27-95 Advanced Cascade Relay Output [bin]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the status of each individual relay. From left to right, the bits correspond to 13, 14, 15, 16, 17, 18, 19, 20.

### 27-96 Extended Cascade Relay Output [bin]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the status of the relay outputs. From left to right, the bits correspond to relay outputs 12, 11, and 10.
