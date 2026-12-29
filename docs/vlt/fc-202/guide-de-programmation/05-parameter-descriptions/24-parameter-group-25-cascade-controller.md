# 5.24 Parameter Group 25- Cascade Controller

## 5.24.1 Introduction to Cascade Controller Parameters

Parameters for configuring the basic cascade controller for sequence control of multiple pumps. For a more application-oriented description and wiring examples, see the section _Application Examples, Cascade Controller_ in the design guide. For more information on using the advanced cascade controller options, refer to Parameter Group 27-** Cascade CTL Option.

To configure the cascade controller to the actual system and the required control strategy, follow the sequence starting with parameter group 25-0* System Settings and next parameter group 25-5* Alternation Settings. These parameters can normally be set in advance. Parameters in parameter groups 25-2* Bandwidth Settings and 25-4* Staging Settingsoften depend on the dynamic of the system and final adjustment to be done at the commissioning of the plant.

**NOTE:** The cascade controller is supposed to operate in closed loop controlled by the built-in PI controller ([3] Closed loop selected in parameter 1-00 Configuration Mode). If [0] Open loop is selected in parameter 1-00 Configuration Mode, all fixed-speed pumps are destaged, but the variable-speed pump is still controlled by the drive, now as an open-loop configuration.

<span id="page-519"></span>

![](../_img/p0519-01.png){width=682px}

**Figure 116: Cascade Controller Sample Setup**

## 5.24.2 25-0* System Settings

The parameters in this parameter group are related to the control principles and the configuration of the system.

### 25-00 Cascade Controller

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

For operation of multiple devices (pump/fan) systems where capacity is adapted to actual load with speed control combined with on/off control of the devices. For simplicity, only pump systems are described. To enable the cascade controller functionality, set parameter 1-00 Configuration Mode to [3] Closed loop.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The cascade controller is not active. All built-in relays assigned<br>to pump motors in the cascade function are de-energized. If<br>a variable-speed pump is connected to the drive directly (not controlled by a built-in relay), this pump/fan is controlled as a single-pump system.</td></tr>
<tr><td>[1]</td><td>Basic cascade ctrl</td><td>The cascade controller is active and stages/destages the pump according to the load on the system.</td></tr>
<tr><td>[2]</td><td>Motor alternation only</td><td></td></tr>
</table>
</div>

<span id="page-520"></span>

### 25-02 Motor Start

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Direct on line</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Motors are connected to mains directly with a contactor or with a soft starter. When the value of parameter 25-02 Motor Start is set to an option other than [0] Direct on line, parameter 25-50 Lead Pump Alternation is automatically set to the default of [0] Direct on line.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Direct on line</td><td>Each fixed-speed pump is connected to mains directly via a contactor.</td></tr>
<tr><td>[1]</td><td>Soft starter</td><td>Each fixed-speed pump is connected to mains via a soft starter.</td></tr>
<tr><td>[2]</td><td>Star-Delta</td><td>Fixed pumps connected with star-delta starters are staged in<br>the same way as pumps connected with soft starters. They are destaged in the same way as pumps connected directly to mains.</td></tr>
</table>
</div>

### 25-04 Pump Cycling

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Size related:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

To provide equal hours of operation with fixed-speed pumps, the pump used can be cycled. The selection of pump cycling is either first in-last out or equal running hours for each pump.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>The fixed-speed pumps are connected in the order 1–2 and disconnected in the order 2–1 (last in-first out).</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>The fixed-speed pumps are connected/disconnected to have equal running hours for each pump.</td></tr>
</table>
</div>

### 25-05 Fixed Lead Pump

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Fixed lead pump is a configuration when the variable-speed pump is connected directly to the drive. If a contactor is applied between the drive and the pump, this contactor is not controlled by the drive. If operating with parameter 25-50 Lead Pump Alternation set to other than [0] Off, set this parameter to [0] No.

<span id="page-521"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No</td><td>The lead-pump function can alternate between the pumps controlled by the 2 built-in relays. Connect 1 pump to the built-in relay 1 and the other pump to relay 2. The pump function (cascade pump1 and cascade pump2) is automatically assigned to the relays (maximum 2 pumps can be controlled by the drive in this case).</td></tr>
<tr><td>[1]</td><td>Yes</td><td>The lead pump is fixed (no alternation) and connected directly to the drive. Parameter 25-50 Lead Pump Alternation is automatically set to [0] Off. Built-in relays, relay 1 and relay 2, can be assigned to separate fixed-speed pumps. In total, the drive can control 3 pumps.</td></tr>
</table>
</div>

### 25-06 Number of Pumps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2</td><td><strong>Parameter type:</strong></td><td>Range, 2 - 9</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The number of pumps connected to the cascade controller including the variable-speed pump. If the variable-speed pump is connected directly to the drive, and the other fixed-speed pumps (lag pumps) are controlled by the 2 built-in relays, 3 pumps can be controlled. If both the variable-speed and fixed-speed pumps are to be controlled by built-in relays, only 2 pumps can be connected. If parameter 25-05 Fixed Lead Pump is set to [0] No: 1 variable-speed pump and 1 fixed-speed pump, both controlled by built-in relay. If parameter 25-05 Fixed Lead Pump is set to [1] Yes: 1 variable-speed pump and 1 fixed-speed pump controlled by built-in relays. 1 lead pump, see parameter 25-05 Fixed Lead Pump. 2 fixed-speed pumps controlled by built-in relays.

## 5.24.3 25-2* Bandwidth Settings

Parameters for setting the bandwidth within which the pressure is allowed to operate before staging/destaging fixed speed pumps. These parameters also include various timers to stabilize the control.

### 25-20 Staging Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - par. 25-21 [%]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the staging bandwidth (SBW) percentage to accommodate normal system pressure fluctuation. In cascade control systems, to avoid frequent switching of fixed speed pumps, the desired system pressure is typically kept within a bandwidth rather than at a constant level. The SBW is programmed as a percentage of parameter 20-13 Minimum Reference/ Feedb. and parameter 20-14 Maximum Reference/ Feedb. For example, if the setpoint is 5 bar and the SBW is set to 10%, a system pressure between 4.5 and 5.5 bar is tolerated. No staging or destaging occurs within this bandwidth.

SBW Setpoint SBW

**Figure 117: Staging Bandwidth**

<span id="page-522"></span>

### 25-21 Override Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, par. 25-20 - 100 %</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When a large and quick change in the system demand occurs (such as a sudden water demand), the system pressure rapidly changes and an immediate staging or destaging of a fixed-speed pump becomes necessary to match the requirement. The override bandwidth (OBW) is programmed to override the staging/destaging timer (parameter 25-23 SBW Staging Delay and parameter 25-24 SBW Destaging Delay) for immediate response. Always program the OBW to a higher value than the value set in parameter 25-20 Staging Bandwidth. The OBW is a percentage of parameter 3-02 Minimum Reference and parameter 3-03 Maximum Reference.

![](../_img/p0522-04.png){width=683px}

**Figure 118: Override Bandwidth**

![](../_img/p0522-06.png){width=703px}

Setting the OBW too close to the SBW could defeat the purpose with frequent staging at momentary pressure changes. Setting the OBW too high might lead to unacceptably high or low pressure in the system while the SBW timers are running. The value can be optimized with increased familiarity with the system. See parameter 25-25 OBW Time. To avoid unintended staging during the commissioning phase and fine-tuning of the controller, initially leave the OBW at the factory setting of 100% (Off). When the fine-tuning is completed, set the OBW to the required value. Initial value of 10% is suggested.

### 25-22 Fixed Speed Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10%</td><td><strong>Parameter type:</strong></td><td>Range, par. 25-20 - par. 25-21 %</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When the cascade control system runs normally and the drive issues a trip alarm, it is important to maintain the system head. The cascade controller does this by continuing to stage/destage the fixed-speed pump on and off. As keeping the head at the setpoint would require frequent staging and destaging when only a fixed-speed pump is running, a wider fixed-speed bandwidth (FSBW) is used instead of SBW. In alarm situations, or if the start signal on the digital input goes low, it is possible to stop the fixed-speed pumps by pressing [Off] or [Hand On]. If the issued alarm is a trip lock alarm, the cascade controller stops the system immediately by cutting out all the fixed-speed pumps. This is basically the same as emergency stop (coast/coast inverse command) for the cascade controller.

<span id="page-523"></span>

### 25-23 SBW Staging Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Immediate staging of a fixed-speed pump is not desirable when a momentary pressure drop in the system exceeds the staging bandwidth (SBW). Staging is delayed by the length of the time programmed. If the pressure increases within the SBW before the timer has elapsed, the timer is reset.

![](../_img/p0523-04.png){width=682px}

**Figure 119: SBW Staging Delay**

### 25-24 SBW Destaging Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3000 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Immediate destaging of a fixed-speed pump is not recommended when a momentary pressure increases in the system that exceeds the staging bandwidth (SBW). Destaging is delayed by the length of time programmed. If the pressure decreases within the SBW before the timer has elapsed, the timer is reset.

<span id="page-524"></span>

![](../_img/p0524-01.png){width=683px}

**Figure 120: SBW Destaging Delay**

### 25-25 OBW Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Staging a fixed-speed pump creates a momentary pressure peak in the system, which might exceed the override bandwidth (OBW). It is not recommended to destage a pump in response to a staging pressure peak. The OBW time can be programmed to prevent staging until the system pressure has stabilized and normal control established. Set the timer to a value that allows the system to stabilize after staging. The 10 s factory setting is appropriate in most applications. In highly dynamic systems, a shorter time may be wanted.

![](../_img/p0524-06.png){width=683px}

**Figure 121: Override Bandwidth Time**

### 25-26 Destage at No-Flow

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-525"></span>

This parameter ensures that when a no-flow situation occurs, the fixed-speed pumps are destaged 1 by 1 until the no-flow signal disappears. This requires that no-flow detection is active. See parameter group 22-2* No-Flow Detection. If [0] Disabled is selected, the cascade controller does not change the normal behavior of the system.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

![](../_img/p0525-03.png){width=362px}

### 25-27 Stage Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If the stage function is set to [0] Disabled, parameter 25-28 Stage Function Time is not activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

![](../_img/p0525-08.png){width=362px}

### 25-28 Stage Function Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The stage function time is programmed to avoid frequent staging of the fixed-speed pumps. The stage function time starts if [1] Enabled is selected in parameter 25-27 Stage Function, and the variable-speed pump runs at motor speed high limit (parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz]) with at least 1 fixed-speed pump in the stop position. When the programmed value of the timer expires, a fixed-speed pump is staged.

### 25-29 Destage Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The destage function ensures that the lowest numbers of pumps are running to save energy and to avoid dead-head water circulation in the variable-speed pump. If the destage function is set to [0] Disabled, parameter 25-30 Destage Function Time is not activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

![](../_img/p0525-16.png){width=362px}

### 25-30 Destage Function Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0525-19.png){width=701px}

<span id="page-526"></span>

The destage function timer is programmable to avoid frequent staging/destaging of the fixed-speed pumps. The destage function time starts when the adjustable-speed pump is running at parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz], with 1 or more fixed-speed pumps in operation and system requirements satisfied. In this situation, the adjustable-speed pump contributes a little to the system. When the programmed value of the timer expires, a stage is removed, avoiding dead-head water circulation in the adjustable-speed pump.

![](../_img/p0526-02.png){width=683px}

**Figure 122: Destage Function Time**

## 5.24.4 25-4* Staging Settings

Parameters determining the conditions for staging/destaging of the pumps.

### 25-40 Ramp Down Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 120 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Use this option only if [1] Soft starter or [2] Star-Delta is selected in parameter 25-02 Motor Start.

When adding a fixed-speed pump controlled by a soft starter or a star-delta starter, it is possible to delay the ramp down of the lead pump until a preset time after the start of the fixed-speed pump. This delay eliminates pressure surges or water hammer in the system.

<span id="page-527"></span>

![](../_img/p0527-01.png){width=682px}

**Figure 123: Staging with Ramp-down Delay**

### 25-41 Ramp Up Delay

![](../_img/p0527-04.png){width=703px}

**NOTE:** Use this option only if [1] Soft starter is selected in parameter 25-02 Motor Start.

When removing a fixed-speed pump controlled by a soft starter, it is possible to delay the ramp up of the lead pump until a preset time after the stop of the fixed-speed pump. This delay eliminates pressure surges or water hammer in the system.

<span id="page-528"></span>

![](../_img/p0528-01.png){width=683px}

**Figure 124: Destaging with Ramp-up Delay**

### 25-42 Staging Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When adding a fixed-speed pump to prevent an overshoot of pressure, the variable-speed pump ramps down to a lower speed. When the variable-speed pump reaches the staging speed, the fixed-speed pump is staged on. The staging threshold is used to calculate the speed of the variable-speed pump when the “cut-in point” of the fixed-speed pump occurs. The calculation of the staging threshold is the ratio of parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz], to parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz], expressed in percent. Staging threshold must range from

to 100%, where nHIGH is motor speed high limit.

**NOTE:** If the setpoint is reached after staging before the variable speed pump reaches its minimum speed, the system enters the state closed loop when the feedback pressure is crossing the setpoint.

![](../_img/p0528-08.png){width=683px}

**Figure 125: Staging Threshold**

### 25-43 Destaging Threshold

![](../_img/p0528-11.png){width=703px}

<span id="page-529"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When removing a fixed-speed pump to prevent an undershoot of pressure, the variable-speed pump ramps up to a higher speed. When the variable-speed pump reaches the destaging speed, the fixed-speed pump is destaged. The destaging threshold is used to calculate the speed of the variable-speed pump when the destaging of the fixed-speed pump occurs. The calculation of the destaging threshold is the ratio of parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz], to parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz], expressed in percent. Destaging threshold must range from

to 100%, where nLOW is motor speed low limit and nHIGH is motor speed high limit.

![](../_img/p0529-04.png){width=682px}

**Figure 126: Destaging Threshold**

### 25-44 Staging Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the calculated value for staging speed. When adding a fixed-speed pump to prevent an overshoot of pressure, the variablespeed pump ramps down to a lower speed. When the variable-speed pump reaches the staging speed, the fixed-speed pump is staged on. Staging speed calculation is based on parameter 25-42 Staging Threshold and parameter 4-13 Motor Speed High Limit [RPM]. Staging speed is calculated with the following formula:
where nHIGH is motor speed high limit and nSTAGE100% is the value of the staging threshold.

### 25-45 Staging Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the calculated value for staging speed. When adding a fixed-speed pump to prevent an overshoot of pressure, the variablespeed pump ramps down to a lower speed. When the variable-speed pump reaches the staging speed, the fixed-speed pump is staged on. Staging speed calculation is based on parameter 25-42 Staging Threshold and parameter 4-14 Motor Speed High Limit [Hz].

The staging speed is calculated with the following formula:
where nHIGH is motor speed high limit, and nSTAGE100% is the value of the staging threshold.

### 25-46 Destaging Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-530"></span>

Readout of the calculated value for destaging speed. When removing a fixed-speed pump to prevent an overshoot of pressure, the variable-speed pump ramps up to a higher speed. When the variable-speed pump reaches the destaging speed, the fixed-speed pump is destaged. Destaging speed calculation is based on parameter 25-43 Destaging Threshold and parameter 4-13 Motor Speed High Limit [RPM].

The staging speed is calculated with the following formula:
where nHIGH is motor speed high limit, and nDESTAGE100% is the value of the destaging threshold.

### 25-47 Destaging Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the calculated value for destaging speed. When removing a fixed-speed pump to prevent an overshoot of pressure, the variable-speed pump ramps up to a higher speed. When the variable-speed pump reaches the destaging speed, the fixed-speed pump is destaged. Destaging speed calculation is based on parameter 25-43 Destaging Threshold and parameter 4-14 Motor Speed High Limit [Hz].

The staging speed is calculated with the following formula:
where nHIGH is motor speed high limit, and nDESTAGE100% is the value of the destaging threshold.

### 25-49 Staging Principle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the staging principle for the staging of fixed-speed pumps (direct online models). To configure the drive to return to closedloop operation immediately after a pump was staged or destaged, select [1] Rapid staging. Use [1] Rapid staging in systems with rapid demand changes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td></td></tr>
<tr><td>[1]</td><td>Rapid staging</td><td></td></tr>
</table>
</div>

## 5.24.5 25-5* Alternation Settings

Parameters for defining the conditions for alternation of variable-speed pump (lead) if selected as control strategy.

### 25-50 Lead Pump Alternation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** If parameter 25-05 Fixed Lead Pump is set to [1] Yes, it is only possible to select [0] Off.

<span id="page-531"></span>

Lead pump alternation equalizes the use of pumps by periodically changing the pump that is speed-controlled. This ensures that pumps are equally used over time. Alternation equalizes the usage of pumps by always selecting the pump with the lowest number of hours run to stage on next.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>No alternation of lead-pump function takes place. If parameter 25-02 Motor Start is set to other than [0] Direct on line, it is not possible to set this parameter to options other than [0] Off.</td></tr>
<tr><td>[1]</td><td>At staging</td><td>Alternation of the lead-pump function takes place when staging another pump.</td></tr>
<tr><td>[2]</td><td>At command</td><td>Alternation of the lead-pump function takes place at an external command signal or a preprogrammed event. See parameter 25-51 Alternation Event for available options.</td></tr>
<tr><td>[3]</td><td>At staging or command</td><td>Alternation of the lead pump takes place at staging or according to [2] At command.</td></tr>
</table>
</div>

### 25-51 Alternation Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] External</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is only active if the options [2] At command or [3] At staging or command have been selected in parameter 25-50 Lead Pump Alternation. If an alternation event is selected, the alternation of lead pump takes place every time the event occurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>External</td><td>Alternation takes place when a signal is applied to 1 of the digital inputs on the terminal strip and this input has been assigned to [121] Lead Pump Alternation in parameter group 5-1* Digital Inputs.</td></tr>
<tr><td>[1]</td><td>Alternation time interval</td><td>Alternation takes place every time parameter 25-52 Alternation Time Interval expires.</td></tr>
<tr><td>[2]</td><td>Sleep mode</td><td>Alternation takes place each time the lead pump goes into sleep mode. Set parameter 20-23 Setpoint 3 to [1] Sleep Mode or apply an external signal for this function.</td></tr>
<tr><td>[3]</td><td>Predefined time</td><td>Alternation takes place at a defined time of the day. If parameter 25-54 Alternation Predefined Time is set, the alternation is carried out every day at the specified time. Default time is midnight (00:00 or 12:00AM depending on the time format).</td></tr>
</table>
</div>

### 25-52 Alternation Time Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>24 h</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 999 h</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If selecting [1] Alternation time interval in parameter 25-21 Alternation Event, the alternation of the variable-speed pump takes place every time the alternation time interval expires (can be checked in parameter 25-53 Alternation Time Value). The timer pauses when the drive is not running.

<span id="page-532"></span>

### 25-53 Alternation Timer Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[7]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout parameter for the alternation time interval value set in parameter 25-52 Alternation Time Interval.

### 25-54 Alternation Predefined Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDaywoDate</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If selecting [3] Predefined Time in parameter 25-51 Alternation Event, the variable-speed pump alternation is carried out every day at the specified time set in alternation predefined time. Default time is midnight (00:00 or 12:00AM depending on the time format).

### 25-55 Alternation if Load <50%

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Only valid if parameter 25-50 Lead Pump Alternation is different from [0] Off.

If selecting [1] Enabled, the pump alternation can only occur if the capacity is equal to or below 50%. The capacity calculation is the ratio of running pumps (including the variable-speed pump) to the total number of available pumps (including variable-speed pump, but not those that are interlocked). For the basic cascade controller, all pumps are of equal size.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>The lead-pump alternation takes place at any pump capacity.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>The lead-pump function is alternated only if the number of pumps running are providing less than 50% of total pump capacity.</td></tr>
</table>
</div>

### 25-56 Staging Mode at Alternation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Slow</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Only valid if parameter 25-50 Lead Pump Alternation is different from [0] Off.

This parameter is only active if the option selected in parameter 25-50 Lead Pump Alternation is different from [0] Off. 2 types of staging and destaging of pumps are possible. Slow transfer makes staging and destaging smooth. Quick transfer makes staging and destaging as fast as possible; the variable-speed pump is just cut out (coasted).

<span id="page-533"></span>

The following illustration is an example of the slow transfer-staging. The variable-speed pump (top graph) and 1 fixed-speed pump (bottom graph) run before the staging command. When the [0] Slow transfer command is activated, an alternation is carried out by ramping the variable-speed pump to parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz], and then decelerated to zero speed. After a delay before starting the next pump (parameter 25-58 Run Next Pump Delay), the next lead pump (middle graph) is accelerated and another original lead pump (top graph) is added after the delay before running on mains (parameter 25-59 Run on Mains Delay) as a fixed-speed pump. The next lead pump (middle graph) is decelerated to motor speed low limit and then allowed to vary speed to maintain system pressure.

![](../_img/p0533-02.png){width=682px}

**Figure 127: Staging Mode at Alternation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Slow</td><td>At alternation, the variable-speed pump is ramped up to maximum speed and then ramped down to a standstill.</td></tr>
<tr><td>[1]</td><td>Quick</td><td>At alternation, the variable-speed pump is ramped up to maximum speed and then coasted to a standstill.</td></tr>
<tr><td>[2]</td><td>Slow down</td><td>At alternation, the variable-speed pump is ramped down to a standstill.</td></tr>
</table>
</div>

### 25-58 Run Next Pump Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.1 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is only active if the option selected in parameter 25-50 Lead Pump Alternation is different from [0] Off. This parameter sets the time between stopping the old variable-speed pump and starting another pump as a new variable-speed pump. Refer to parameter 25-56 Staging Mode at Alternation for a description of staging and alternation.

### 25-59 Run on Mains Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.5 s</td><td><strong>Parameter type:</strong></td><td>Range, Par. 25-58 - 5 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-534"></span>

**NOTE:** This parameter is only active if the option selected in parameter 25-50 Lead Pump Alternation is different from [0] Off.

This parameter sets the time between stopping the old variable-speed pump and starting this pump as a new fixed-speed pump. Refer to parameter 25-56 Staging Mode at Alternation for a description of staging and alternation.

## 5.24.6 25-8* Status

This parameter group contains readout parameters providing information about the operating status of the cascade controller and the pumps installed.

### 25-80 Cascade Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the status of the cascade controller.

### 25-81 Pump Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Pump status shows the status for the number of pumps selected in parameter 25-06 Number of Pumps. It is a readout of the status for each of the pumps showing a string, which consists of the pump number and the status of the pump. Example: Readout is with the abbreviation like “1:D 2:O” This means that pump 1 is running and the speed is controlled by the drive, and pump 2 is stopped.

### 25-82 Lead Pump

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout parameter for the actual variable-speed pump in the system. The lead-pump parameter is updated to reflect the current variable-speed pump in the system when an alternation takes place. If no lead pump is selected (cascade controller disabled or all pumps interlocked), the display shows N1.

### 25-83 Relay Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the status for each of the relays assigned to control the pumps. Every element in the array shows a relay. If a relay is activated, the corresponding element is set to On. If a relay is deactivated, the corresponding element is set to Off.

### 25-84 Pump ON Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
</table>
</div>

<span id="page-535"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the value for pump ON time. The cascade controller has separate counters for the pumps and for the relays that control the pumps. Pump ON time monitors the operating hours of each pump. The value of each pump ON time counter can be reset to 0 by writing in the parameter, for example, if the pump is replaced at a service.

### 25-85 Relay ON Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the value for relay ON time. The cascade controller has separate counters for the pumps and for the relays that control the pumps. Pump cycling is always done based on the relay counters, otherwise it would always use the new pump if a pump is replaced and its value in parameter 25-84 Pump ON Time is reset. To use parameter 25-04 Pump Cycling, the cascade controller is monitoring the relay ON time.

### 25-86 Reset Relay Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0535-08.png){width=362px}

Resets all elements in parameter 25-85 Relay ON Time counters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
</table>
</div>

### 25-87 Inverse Interlock

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the interlock status of the connected compressors.

## 5.24.7 25-9* Service

The parameters in this group are used if there is a service on 1 or more of the pumps controlled.

### 25-90 Pump Interlock

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

In this parameter, it is possible to disable 1 or more of the fixed lead pumps. For example, the pump is not selected for staging on even if it is the next pump in the operation sequence. It is not possible to disable the lead pump with the pump interlock command. The digital input interlocks are selected as [130] Pump 1 interlock – [132] Pump 3 interlock in parameter group 5-1* Digital In/Out.

<span id="page-536"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>The pump is active for staging/destaging.</td></tr>
<tr><td>[1]</td><td>On</td><td>The pump interlock command is given. If a pump runs, it is immediately destaged. If the pump does not run, it is not allowed to stage on.</td></tr>
</table>
</div>

### 25-91 Manual Alternation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 25-06</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout parameter for the actual variable-speed pump in the system. When an alternation takes place, the lead pump parameter is updated to reflect the current variable-speed pump in the system. If no lead pump is selected (cascade controller disabled or all pumps interlocked), the display shows N1.
