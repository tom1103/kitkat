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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Ready</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is a command parameter that allows manual control of individual pump states. Selecting 1 of the options executes the command in the option and then returns to option [0] No operation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>The drive does not issue any commands.</td></tr>
<tr><td>[1]</td><td>Online</td><td>The pump is available to the Cascade Controller.</td></tr>
<tr><td>[2]</td><td>Alternate - on</td><td>The drive forces the selected pump to be the lead pump.</td></tr>
<tr><td>[3]</td><td>Offline - off</td><td>The drive turns off the pump and makes it unavailable for cascading.</td></tr>
</table>
</div>

<span id="page-553"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Offline - on</td><td>The drive turns on the pump and makes it unavailable for cascading.</td></tr>
<tr><td>[5]</td><td>Offline - spin</td><td>The drive initiates a pump spin.</td></tr>
</table>
</div>

### 27-03 Current Runtime Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the total number of hours that each pump has run since the last reset. This value is used to balance the running hours between pumps. To reset the value to 0, use parameter 27-91 Cascade Reference.

### 27-04 Pump Total Lifetime Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Do not use this parameter to set a certain value for maintenance purposes.

This parameter shows the total hours run for each connected pump.

## 5.26.7 27-1* Configuration

Use the parameters in this group for configuring the Cascade Controller option.

### 27-10 Cascade Controller

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the operating mode for the Cascade Controller. To enable the cascade controller functionality, set parameter 1-00 Configuration Mode to [3] Closed loop.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Turns off the Cascade Controller option.</td></tr>
<tr><td>[1]</td><td>Master/follower</td><td>Select this option to use only variable-speed pumps connected to drives. Selecting this option sets parameter 8-30 Protocol to [23] Modbus multi master.</td></tr>
<tr><td>[2]</td><td>Mixed pumps</td><td>Select this option to use both variable and fixed-speed pumps.</td></tr>
<tr><td>[3]</td><td>Basic cascade control</td><td>Turns off the Cascade Controller option and reverts to basic cascade operation (see parameter group 25-** Cascade Controller for more information). Selecting this option increases the number of pumps that the basic Cascade Controller can control. The extra relays on the option can be used to extend the basic Cascade Controller with 3 relays.</td></tr>
</table>
</div>

<span id="page-554"></span>

### 27-11 Number of Drives

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 8</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows how many drives the Cascade Controller controls. Depending on the option installed, the Cascade Controller can control the following number of drives:

- VLT® Extended Cascade Controller MCO 101: 1–6

- VLT® Advanced Cascade Controller MCO 102: 1–8

- Cascade CTL License software (type code LXX1): 1–8

### 27-12 Number of Pumps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 2 - 8</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows how many pumps the Cascade Controller controls. Depending on the configuration, the Cascade Controller can control the following number of pumps:

- VLT® Extended Cascade Controller MCO 101: 0–6

- VLT® Advanced Cascade Controller MCO 102: 0–8

- Cascade CTL License software (type code LXX1): 1–8

### 27-13 Max Number of Pumps Running

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 8</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the number of pumps that are currently running.

### 27-14 Pump Capacity

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the capacity of each pump in the system relative to the 1st pump. This is an indexed parameter with 1 entry per pump. The capacity of the 1st pump is 100%.

### 27-16 Runtime Balancing

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Balanced priority 1</td><td><strong>Parameter type:</strong></td><td>Option, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during configuration:</strong></td><td>True</td></tr>
</table>
</div>

Set the priority of each pump for balancing its running hours. Pumps with the same priority are staged/destaged based on the running hours.

<span id="page-555"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Balanced priority 1</td><td>Turned on first, turned off last.</td></tr>
<tr><td>[1]</td><td>Balanced priority 2</td><td>Turned on if no priority 1 pumps are available. Turned off before priority 1 pumps are turned off.</td></tr>
<tr><td>[2]</td><td>Spare pump</td><td>Turned on last, turned off first.</td></tr>
</table>
</div>

### 27-17 Motor Starters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Direct online</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the type of the mains starter for the fixed-speed pumps. All fixed-speed pumps must have the same starter type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Direct online</td><td></td></tr>
<tr><td>[1]</td><td>Soft starter</td><td>This option adds a delay when staging and destaging pumps. The delay is defined in parameter 27-41 Ramp Down Delay and parameter 27-42 Ramp Up Delay.</td></tr>
<tr><td>[2]</td><td>Star/delta</td><td>This option adds a delay when staging pumps. The delay is defined in parameter 27-42 Ramp Up Delay.</td></tr>
</table>
</div>

### 27-18 Spin Time for Unused Pumps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 99 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Ensure that the value in this parameter does not cause overpressure in the system.

Enter the time to spin unused pumps. If a fixed-speed pump has not run in the last 72 hours, it is turned on for this time. This function prevents the damage caused by leaving the pump off for too long. To disable the function, set the value of this parameter to 0.

### 27-19 Reset Current Runtime Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select [1] Do reset to reset all current run-time hours to 0. The run-time hours value is used for run-time balancing.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td></td></tr>
<tr><td>[1]</td><td>Do reset</td><td></td></tr>
</table>
</div>

## 5.26.8 27-2* Bandwidth Settings

Parameters for configuring the control response.

<span id="page-556"></span>

### 27-20 Normal Operating Range

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum offset from the setpoint before a pump may be added or removed. The value is a percentage of parameter 21-12 Ext. 1 Maximum Reference. The system must be outside the normal operating range for the time specified in parameter 27-23 Staging Delay or parameter 27-24 Destaging Delay before a cascade operation takes place. Normal operation is operation with at least 1 variable-speed pump available.

![](../_img/p0556-05.png){width=412px}

**Figure 130: SBW Staging Delay**

![](../_img/p0556-07.png){width=683px}

**Figure 131: SBW Destaging Delay**

### 27-21 Override Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100=Disabled %</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-557"></span>

Enter the maximum offset from the setpoint before a pump is added or removed immediately, for example, if there was a sudden water demand. The value is a percentage of parameter 21-12 Ext. 1 Maximum Reference. This parameter allows responding to sudden changes in demand without a delay. The override functionality can be disabled by setting this parameter to 100%.

![](../_img/p0557-02.png){width=682px}

**Figure 132: OBW Time**

### 27-22 Fixed Speed Only Operating Range

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 27-21</td></tr>
<tr><td><strong>Conversion index:</strong></td><td>0</td><td><strong>Data type:</strong></td><td>Uint8</td></tr>
<tr><td><strong>Change during operation:</strong></td><td>True</td><td></td><td></td></tr>
</table>
</div>

Enter the allowed offset from the setpoint at which a fixed-speed pump is added or removed when there are no operational variablespeed pumps. The value is a percentage value of parameter 21-12 Ext. 1 Maximum Reference. The system must be outside this limit for the time specified in parameter 27-23 Staging Delay or parameter 27-24 Destaging Delay before a cascade operation takes place.

<span id="page-558"></span>

![](../_img/p0558-01.png){width=10px}

![](../_img/p0558-02.png){width=412px}

**Figure 133: SBW Staging Delay**

![](../_img/p0558-04.png){width=683px}

**Figure 134: SBW Destaging Delay**

### 27-23 Staging Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the time during which the system feedback must remain below the operating range before a fixed-speed pump is turned on. If the system is operating with at least 1 variable-speed pump available, parameter 27-20 Normal Operating Range is used. If no variable-speed pumps are available, parameter 27-22 Fixed Speed Only Operating Range is used.

### 27-24 Destaging Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-559"></span>

Enter the time during which the system feedback must remain above the operating range before a pump is turned off. If the system is operating with at least 1 variable-speed pump available, parameter 27-20 Normal Operating Range is used. If no variable-speed pumps are available, parameter 27-22 Fixed Speed Only Operating Range is used.

### 27-25 Override Hold Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the minimum time that must elapse after staging or destaging before another staging or destaging may take place due to the system exceeding the value in parameter 27-21 Override Limit. This value allows the system to stabilize after a pump is turned on or off. If this delay is not long enough, the transients caused by turning a pump on or off may cause the system to add or remove another pump unnecessarily.

### 27-27 Min Speed Destage Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300=Disabled s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the time that the lead pump must run at minimum speed while the system feedback is still inside the normal operating band before a pump is turned off to save energy. Energy savings are achieved by turning off a pump if all variable-speed pumps are operating at minimum speed, but the feedback is still within the specified band. Under these conditions, a pump may be turned off and the system is still able to maintain control. The pumps that remain on operate more efficiently.

![](../_img/p0559-08.png){width=682px}

**Figure 135: Destage Function Time**

## 5.26.9 27-3* Staging Speed

The parameters in this group are used for configuring the master/follower control response.

### 27-30 Auto Tune Staging Speeds

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-560"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled|When this option is selected, the drive calculates and keeps<br>parameters27-31to27-34up to date. If any of these 4 parameters<br>are modified via fieldbus or LCP, the new values are used but are<br>continuously tuned automatically. The drive recalculates and<br>updates the parameters when staging occurs and optimizes<br>the settings to ensure high performance and low energy<br>consumption.|
|**27-31 Stage On Speed [RPM]**|||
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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [11]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If the lead pump speed is exceeding the value in this parameter for the time specified in parameter 27-23 Staging Delay, and a variablespeed pump is available, the variable-speed pump is turned on.

### 27-33 Stage Off Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [11]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If the lead pump speed is lower than the value in this parameter for the time specified in parameter 27-24 Destaging Delay, and more than 1 variable-speed pump is on, a variable-speed pump is turned off.

### 27-34 Stage Off Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [11]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If the lead pump speed is lower than the value in this parameter for the time specified in parameter 27-24 Destaging Delay, and more than 1 variable-speed pump is on, a variable-speed pump is turned off.

## 5.26.10 27-4* Staging Settings

Parameters in this group are used for configuring the staging transition.

### 27-40 Auto Tune Staging Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0561-16.png){width=701px}

<span id="page-562"></span>

When this parameter is enabled, the staging and destaging thresholds are auto tuned during operation. The settings are optimized to prevent the pressure from overshooting or undershooting when staging and destaging pumps.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

![](../_img/p0562-03.png){width=362px}

### 27-41 Ramp Down Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>0 - 120 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay between turning on a pump controlled by a soft starter and ramping down a pump controlled by the drive. This parameter is only used for soft starter and start/delta-controlled pumps.

![](../_img/p0562-07.png){width=683px}

**Figure 138: Ramp Down Delay**

### 27-42 Ramp Up Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 12 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay between turning off a pump controlled by a soft starter and ramping up a soft starter and ramping up a pump controlled by the drive. This parameter is only used for soft starter-controlled pumps, and not for star/delta-controlled pumps.

<span id="page-563"></span>

![](../_img/p0563-01.png){width=682px}

**Figure 139: Ramp-up Delay**

### 27-43 Staging Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the actual staging speed based on the staging threshold.

### 27-46 Staging Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the actual staging speed based on the staging threshold.

### 27-47 Destaging Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the actual destaging speed based on the destaging threshold.

### 27-48 Destaging Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the actual destaging speed based on the destaging threshold.

### 27-49 Staging Principle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-565"></span>

Using the Rapid Staging function is convenient in systems with rapid demand changes. When [1] Rapid staging is selected, the drive returns to closed-loop operation immediately after a pump was either staged or destaged.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td></td></tr>
<tr><td>[1]</td><td>Rapid staging</td><td>The drive returns to closed-loop operation immediately after staging or destaging a pump.</td></tr>
</table>
</div>

## 5.26.11 27-5* Alternate Settings

The parameters in this group are for configuring alternation.

### 27-50 Automatic Alternation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When this parameter is enabled, the Cascade Controller selects the best time to alternate the lead pump.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The Cascade Controller is not allowed to select the best time to alternate the lead pump.</td></tr>
</table>
</div>

### 27-51 Alternation Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select if alternation at destaging should be allowed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Alternation at destaging is not possible.</td></tr>
<tr><td>[1]</td><td>At destage</td><td>Alternation at destaging is possible.</td></tr>
</table>
</div>

### 27-52 Alternation Time Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 min</td><td><strong>Parameter type:</strong></td><td>Range, 0=Disabled - 10080 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the time between alternations. Disable the alternation by entering the value 0. Parameter 27-53 Alternation Timer Value shows the time remaining until the next alternation occurs.

### 27-53 Alternation Time Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 min</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0565-17.png){width=701px}

<span id="page-566"></span>

Shows the time remaining before an interval-based alternation occurs. Parameter 27-52 Alternation Time Interval defines the time interval.

### 27-54 Alternation At Time of Day

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enable alternating pumps at a specific time of day. The time is set in parameter 27-55 Alternation Predefined Time. This parameter requires a real-time clock.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

![](../_img/p0566-06.png){width=362px}

### 27-55 Alternation Predefined Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDayWoDate</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the time of day for pump alternation. This parameter is only available if parameter 27-54 Alternation At Time of Day is set to [1] Enabled.

### 27-56 Alternate Capacity is <

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter ensures that the lead pump is operating at a speed lower than a certain value before the time-based alternation takes place. This behavior ensures that alternation only takes place when the interruption in operation does not affect the quality of the process and minimizes the system disturbance caused by alternations. The value is a percentage of the capacity of pump 1. Setting this parameter to 0% disables it.

### 27-58 Run Next Pump Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.1 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay between stopping the current lead pump and starting the next lead pump during alternation. This parameter gives the contactors time to switch while both pumps are stopped.

<span id="page-567"></span>

![](../_img/p0567-01.png){width=682px}

**Figure 142: Run Next Pump Delay**

## 5.26.12 27-6* Digital Inputs

The parameters in this group are for configuring digital inputs. The parameters are only available if VLT® Advanced Cascade Controller MCO 102 is installed.

### 27-60 Terminal X66/1 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0567-07.png){width=362px}

Select the function for this digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[7]</td><td>External interlock</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched start</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[14]</td><td>Jog</td><td></td></tr>
<tr><td>[15]</td><td>Preset reference on</td><td></td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td></td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td></td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td></td></tr>
<tr><td>[19]</td><td>Freeze reference</td><td></td></tr>
</table>
</div>

![](../_img/p0567-10.png){width=702px}

<span id="page-568"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[20]</td><td>Freeze output</td><td></td></tr>
<tr><td>[21]</td><td>Speed up</td><td></td></tr>
<tr><td>[22]</td><td>Speed down</td><td></td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td></td></tr>
<tr><td>[24]</td><td>Set-up select bit 1</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
<tr><td>[36]</td><td>Mains failure inverse</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[42]</td><td>Ref source bit 0</td><td></td></tr>
<tr><td>[51]</td><td>hand/auto start</td><td></td></tr>
<tr><td>[52]</td><td>Run permissive</td><td></td></tr>
<tr><td>[53]</td><td>Hand start</td><td></td></tr>
<tr><td>[54]</td><td>Auto start</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Preset preventive maintenance word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td></td></tr>
<tr><td>[86]</td><td>Flow confirmation</td><td></td></tr>
<tr><td>[87]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[88]</td><td>Reset flow actual volume counter</td><td></td></tr>
<tr><td>[89]</td><td>Reset derag counter</td><td></td></tr>
<tr><td>[120]</td><td>Lead pump start</td><td></td></tr>
<tr><td>[121]</td><td>Lead pump alternation</td><td></td></tr>
<tr><td>[130]</td><td>Pump 1 interlock</td><td></td></tr>
<tr><td>[131]</td><td>Pump 2 interlock</td><td></td></tr>
<tr><td>[132]</td><td>Pump 3 interlock</td><td></td></tr>
<tr><td>[133]</td><td>Pump 4 interlock</td><td></td></tr>
<tr><td>[134]</td><td>Pump 5 interlock</td><td></td></tr>
<tr><td>[135]</td><td>Pump 6 interlock</td><td></td></tr>
<tr><td>[136]</td><td>Pump 7 interlock</td><td></td></tr>
<tr><td>[137]</td><td>Pump 8 interlock</td><td></td></tr>
</table>
</div>

![](../_img/p0568-02.png){width=701px}

<span id="page-569"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[138]</td><td>Pump 9 interlock</td><td></td></tr>
<tr><td>[139]</td><td>Pump 1 inverse interlock</td><td></td></tr>
<tr><td>[140]</td><td>Pump 2 inverse interlock</td><td></td></tr>
<tr><td>[141]</td><td>Pump 3 inverse interlock</td><td></td></tr>
<tr><td>[142]</td><td>Pump 4 inverse interlock</td><td></td></tr>
<tr><td>[143]</td><td>Pump 5 inverse interlock</td><td></td></tr>
<tr><td>[144]</td><td>Pump 6 inverse interlock</td><td></td></tr>
<tr><td>[145]</td><td>Pump 7 inverse interlock</td><td></td></tr>
<tr><td>[146]</td><td>Pump 8 inverse interlock</td><td></td></tr>
<tr><td>[147]</td><td>Pump 9 inverse interlock</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[193]</td><td>Emergency setup bit 0</td><td></td></tr>
<tr><td>[194]</td><td>Emergency setup bit 1</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
</table>
</div>

![](../_img/p0569-02.png){width=362px}

### 27-61 Terminal X66/3 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-62 Terminal X66/5 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-63 Terminal X66/7 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-64 Terminal X66/9 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-570"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-65 Terminal X66/11 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

### 27-66 Terminal X66/13 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 27-60 Terminal X66/1 Digital Input.

## 5.26.13 27-7* Connections

The parameters in this group are for configuring relay connections.

### 27-70 Relay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Standard relay</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter is only relevant for a relay wiring configuration. Use this parameter to set up the function of the option relays. This parameter is an array. The visibility of options depends on the MCO option installed in the drive.

- VLT® Extended Cascade Controller MCO 101: Relays 10–12 are available.

- VLT® Advanced Cascade Controller MCO 102: Relays 13–20 are available.

In any case, the standard relays (Relay 1 and relay 2), and the relays in the VLT® Relay Option MCB 105 are available. To set the function of a specific relay, select the relay and then select the function. If the option [0] Standard relay is selected, the relay can be used as a general-purpose relay and the function can be set in parameter group 5-4* Relays.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Navn</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Standard relay</td><td>Enable follower drive X.</td></tr>
<tr><td>[1]</td><td>Drive 2 enable</td><td></td></tr>
<tr><td>[2]</td><td>Drive 3 enable</td><td></td></tr>
<tr><td>[3]</td><td>Drive 4 enable</td><td></td></tr>
<tr><td>[4]</td><td>Drive 5 enable</td><td></td></tr>
<tr><td>[5]</td><td>Drive 6 enable</td><td></td></tr>
<tr><td>[6]</td><td>Drive 7 enable</td><td></td></tr>
<tr><td>[7]</td><td>Drive 8 enable</td><td></td></tr>
</table>
</div>

![](../_img/p0570-18.png){width=702px}

<span id="page-571"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Navn</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[8]</td><td>Pump 1 to drive 1</td><td></td></tr>
<tr><td>[9]</td><td>Pump 1 to drive 2</td><td></td></tr>
<tr><td>[10]</td><td>Pump 1 to drive 3</td><td></td></tr>
<tr><td>[11]</td><td>Pump 1 to drive 4</td><td></td></tr>
<tr><td>[12]</td><td>Pump 1 to drive 5</td><td></td></tr>
<tr><td>[13]</td><td>Pump 1 to drive 6</td><td></td></tr>
<tr><td>[14]</td><td>Pump 1 to drive 7</td><td></td></tr>
<tr><td>[15]</td><td>Pump 1 to drive 8</td><td></td></tr>
<tr><td>[16]</td><td>Pump 2 to drive 1</td><td></td></tr>
<tr><td>[17]</td><td>Pump 2 to drive 2</td><td></td></tr>
<tr><td>[18]</td><td>Pump 2 to drive 3</td><td></td></tr>
<tr><td>[19]</td><td>Pump 2 to drive 4</td><td></td></tr>
<tr><td>[20]</td><td>Pump 2 to drive 5</td><td></td></tr>
<tr><td>[21]</td><td>Pump 2 to drive 6</td><td></td></tr>
<tr><td>[22]</td><td>Pump 2 to drive 7</td><td></td></tr>
<tr><td>[23]</td><td>Pump 2 to drive 8</td><td></td></tr>
<tr><td>[24]</td><td>Pump 3 to drive 1</td><td></td></tr>
<tr><td>[25]</td><td>Pump 3 to drive 2</td><td></td></tr>
<tr><td>[26]</td><td>Pump 3 to drive 3</td><td></td></tr>
<tr><td>[27]</td><td>Pump 3 to drive 4</td><td></td></tr>
<tr><td>[28]</td><td>Pump 3 to drive 5</td><td></td></tr>
<tr><td>[29]</td><td>Pump 3 to drive 6</td><td></td></tr>
<tr><td>[30]</td><td>Pump 3 to drive 7</td><td></td></tr>
<tr><td>[31]</td><td>Pump 3 to drive 8</td><td></td></tr>
<tr><td>[32]</td><td>Pump 4 to drive 1</td><td></td></tr>
<tr><td>[33]</td><td>Pump 4 to drive 2</td><td></td></tr>
<tr><td>[34]</td><td>Pump 4 to drive 3</td><td></td></tr>
<tr><td>[35]</td><td>Pump 4 to drive 4</td><td></td></tr>
<tr><td>[36]</td><td>Pump 4 to drive 5</td><td></td></tr>
<tr><td>[37]</td><td>Pump 4 to drive 6</td><td></td></tr>
<tr><td>[38]</td><td>Pump 4 to drive 7</td><td></td></tr>
<tr><td>[39]</td><td>Pump 4 to drive 8</td><td></td></tr>
<tr><td>[40]</td><td>Pump 5 to drive 1</td><td></td></tr>
<tr><td>[41]</td><td>Pump 5 to drive 2</td><td></td></tr>
<tr><td>[42]</td><td>Pump 5 to drive 3</td><td></td></tr>
<tr><td>[43]</td><td>Pump 5 to drive 4</td><td></td></tr>
<tr><td>[44]</td><td>Pump 5 to drive 5</td><td></td></tr>
</table>
</div>

![](../_img/p0571-02.png){width=701px}

<span id="page-572"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Navn</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[45]</td><td>Pump 5 to drive 6</td><td></td></tr>
<tr><td>[46]</td><td>Pump 5 to drive 7</td><td></td></tr>
<tr><td>[47]</td><td>Pump 5 to drive 8</td><td></td></tr>
<tr><td>[48]</td><td>Pump 6 to drive 1</td><td></td></tr>
<tr><td>[49]</td><td>Pump 6 to drive 2</td><td></td></tr>
<tr><td>[50]</td><td>Pump 6 to drive 3</td><td></td></tr>
<tr><td>[51]</td><td>Pump 6 to drive 4</td><td></td></tr>
<tr><td>[52]</td><td>Pump 6 to drive 5</td><td></td></tr>
<tr><td>[53]</td><td>Pump 6 to drive 6</td><td></td></tr>
<tr><td>[54]</td><td>Pump 6 to drive 7</td><td></td></tr>
<tr><td>[55]</td><td>Pump 6 to drive 8</td><td></td></tr>
<tr><td>[56]</td><td>Pump 7 to drive 1</td><td></td></tr>
<tr><td>[57]</td><td>Pump 7 to drive 2</td><td></td></tr>
<tr><td>[58]</td><td>Pump 7 to drive 3</td><td></td></tr>
<tr><td>[59]</td><td>Pump 7 to drive 4</td><td></td></tr>
<tr><td>[60]</td><td>Pump 7 to drive 5</td><td></td></tr>
<tr><td>[61]</td><td>Pump 7 to drive 6</td><td></td></tr>
<tr><td>[62]</td><td>Pump 7 to drive 7</td><td></td></tr>
<tr><td>[63]</td><td>Pump 7 to drive 8</td><td></td></tr>
<tr><td>[64]</td><td>Pump 8 to drive 1</td><td></td></tr>
<tr><td>[65]</td><td>Pump 8 to drive 2</td><td></td></tr>
<tr><td>[66]</td><td>Pump 8 to drive 3</td><td></td></tr>
<tr><td>[67]</td><td>Pump 8 to drive 4</td><td></td></tr>
<tr><td>[68]</td><td>Pump 8 to drive 5</td><td></td></tr>
<tr><td>[69]</td><td>Pump 8 to drive 6</td><td></td></tr>
<tr><td>[70]</td><td>Pump 8 to drive 7</td><td></td></tr>
<tr><td>[71]</td><td>Pump 8 to drive 8</td><td></td></tr>
<tr><td>[72]</td><td>Pump 1 to mains</td><td></td></tr>
<tr><td>[73]</td><td>Pump 2 to mains</td><td></td></tr>
<tr><td>[74]</td><td>Pump 3 to mains</td><td></td></tr>
<tr><td>[75]</td><td>Pump 4 to mains</td><td></td></tr>
<tr><td>[76]</td><td>Pump 5 to mains</td><td></td></tr>
<tr><td>[77]</td><td>Pump 6 to mains</td><td></td></tr>
<tr><td>[78]</td><td>Pump 7 to mains</td><td></td></tr>
<tr><td>[79]</td><td>Pump 8 to mains</td><td></td></tr>
</table>
</div>

<span id="page-573"></span>

## 5.26.14 27-8* Advanced Settings

The parameters in this group contain the advanced settings for the Cascade Controller.

### 27-80 MultiMaster Primary Restore

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Resume</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Resume</td><td>With this option selected, the mastership returns to the primary master.</td></tr>
<tr><td>[1]</td><td>Hold</td><td>This option retains the backup master even when a response from the primary master is received.</td></tr>
</table>
</div>

### 27-81 Master Setup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Set-up 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Use this parameter for configuring the setup to be used by the master when working in a multi-master system.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Set-up 1</td><td></td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
</table>
</div>

## 5.26.15 27-9* Readouts

This parameter group contains readout parameters for the Cascade CTL Option.

### 27-91 Cascade Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the reference output for the follower drives. This reference is available even when the master drive is stopped. This is the speed that the drive operates at or would be operating at if it was on. The value is a percentage of parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz].

### 27-92 % Of Total Capacity

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-574"></span>

This parameter shows the operating point as a percentage value of the total system capacity. 100% means that all pumps are on at full speed.

### 27-93 Cascade Option Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the status of the cascade system.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Status</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The cascade option is not used.</td></tr>
<tr><td>[1]</td><td>Off</td><td>The cascade function is turned off.</td></tr>
<tr><td>[2]</td><td>Running</td><td>The cascade function is running normally.</td></tr>
<tr><td>[3]</td><td>Running at FSBW</td><td>The cascade function is running in the fixed-speed mode. No variable-speed pumps are available.</td></tr>
<tr><td>[4]</td><td>Jogging</td><td>The system is running at the jog speed set in parameter 3-11 Jog Speed [HZ].</td></tr>
<tr><td>[5]</td><td>In open loop</td><td>The control principle is set to open loop.</td></tr>
<tr><td>[6]</td><td>Freezed</td><td>The system is frozen in the current state. No changes take place.</td></tr>
<tr><td>[7]</td><td>Coast</td><td>The system is stopped due to coasting.</td></tr>
<tr><td>[8]</td><td>Alarm</td><td>The system is operating with an alarm.</td></tr>
<tr><td>[9]</td><td>Staging</td><td>A staging operation is in progress.</td></tr>
<tr><td>[10]</td><td>Destaging</td><td>A destaging operation is in progress.</td></tr>
<tr><td>[11]</td><td>Alternating</td><td>An alternation operation is in progress.</td></tr>
<tr><td>[12]</td><td>All offline</td><td></td></tr>
<tr><td>[13]</td><td>Cascade CTL sleep</td><td></td></tr>
</table>
</div>

### 27-94 Cascade System Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the status of each individual pump. The value depends on the wiring configuration.

- Relay wiring configuration:

   - ¢ The parameter shows the status of all relays configured in the system. The value has the format PUMP_NUMBER:PUMP_STATUS. PUMP_STATUS can have 1 of the following values: 0, R, D, X. For example, 1:D 2:R 3:0 4:X

D: Variable-speed pump. R: Fixed-speed pump. 0: Not running. X: Interlock

- Serial communication wiring configuration:

   - ¢ The parameter shows the system status. The value has the format MASTER/FOLLOWER:PUMP_STATUS. PUMP_STATUS can have 1 of the following values: 0, D, X. For example, M:D F:0 F:X

      - D: Variable-speed pump. 0: Not running. X: Interlock or OFF mode. x: Tripped or no communication.

<span id="page-575"></span>

### 27-95 Advanced Cascade Relay Output [bin]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the status of each individual relay. From left to right, the bits correspond to 13, 14, 15, 16, 17, 18, 19, 20.

### 27-96 Extended Cascade Relay Output [bin]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the status of the relay outputs. From left to right, the bits correspond to relay outputs 12, 11, and 10.
