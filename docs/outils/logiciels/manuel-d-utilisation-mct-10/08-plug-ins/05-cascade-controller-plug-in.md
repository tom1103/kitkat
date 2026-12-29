# 8.5 Cascade Controller Plug-in

## 8.5.1 Overview of Cascade Controller Plug-in

The cascade controller is intended for pump applications where multiple motors control a common flow, level, or pressure. By varying the speed of the motors, variable speed control is provided for the system. This maintains constant pressure while eliminating pressure surges, resulting in reduced system stress and quieter operation.

Three versions of cascade controllers are available:

- l

- Basic cascade controller

- ¢ Delivered as part of the software in the VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202. The 2 relays on the power card control the speed of a device connected to the drive output and on/off control devices.

<span id="page-107"></span>

- Extended cascade controller

   - ¢ Allows more devices to be applied to the control circuitry and offers more cascade principles. It is available only in the FC 202 with a VLT® Extended Cascade Controller MCO 101 option card installed.

- Advanced cascade controller

   - ¢ Offers the cascade principles similar to extended cascade, but allows extra devices to be applied to the control circuitry. It is available only in the FC 202 by using the VLT® Advanced Cascade Controller MCO 102 option card.

The add-on option cards MCO 101 and MCO 102 can be used with the basic cascade controller (parameter group 25- ** Cascade Controller) and with the extended/advanced cascade controller (parameter group 27-** Cascade CTL Option).

The cascade controller can be configured in VLT® Motion Control Tool MCT 10 from the cascade controller plug-in. Basic mode supports the basic cascade controller, and extended mode supports the extended/advanced cascade options MCO 101/MCO 102.

The MCT 10 Cascade Controller view is divided into 4 tabs in both cascade modes:

- Preconditions.

- Setup.

- System Optimizing.

- Service.

## 8.5.2 Tabs in the Cascade Controller Plug-in

### 8.5.2.1 The Preconditions Tab

The _Preconditions_ tab contains the general setup required for the cascade controller to operate in an application. It can also be used in general to set up the closed loop for other applications without the need for the cascade control. Use _Preconditions_ to configure:

- General configuration.

- Setpoint and feedback.

- Digital input.

<span id="page-108"></span>

![](../_img/p0108-01.png){width=682px}

*Figure 121: Preconditions*

#### 8.5.2.1.1 Areas in the Preconditions Tab

#### General Configuration

Closed loop is the configuration mode of the drive. Enabling or disabling the checkbox changes parameter 1-00 Configuration Mode.

**Table 6: Closed-loop Checkbox Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Options</strong></th><th><strong>Parameter</strong> 1-00 Configuration Mode</th></tr>
<tr><td>Enabled</td><td>[1] Closed loop</td></tr>
<tr><td>Disabled</td><td>[0] Speed open loop</td></tr>
</table>
</div>

Level control configures the inverse mode of the PID controller. It causes the drive output frequency to increase when the feedback is greater than the setpoint reference. If the checkbox is disabled, the PID is configured to normal control. Digital I/O mode and DI 32 are enabled.

<span id="page-109"></span>

![](../_img/p0109-01.png){width=682px}

**Figure 122: Level Control**

Enabling the checkbox configures the PID to inverse control, and digital I/O mode and DI 32 are disabled. The drive graphic is updated to reflect the general configuration.

![](../_img/p0109-04.png){width=682px}

**Figure 123: General Configuration**

The setpoint is used in closed loop as the reference to compare the feedback values. It can be offset with the digital, analog, or bus references. Enabling the internal setpoint allows for entering a numerical value for the reference source. If the external setpoint is selected, the reference source is set to AI53. The internal setpoint settings remain in the field allowing to switch between a preset- or an external setpoint.

Setpoint and feedback unit type configures the pressure unit for the closed-loop setpoint and feedback. The pressure unit can be defined in:

- %.

- mbar.

- bar.

- Pa.

- kPa.

- m WG.

- psi.

- lb/in<sup>2</sup> .

- in WG.

- ft WG.

General configuration affected parameters

- Parameter 1-00 Configuration Mode.

- Parameter 20-81 PID Normal/Inverse Control.

<span id="page-110"></span>

- Parameter 3-15 Reference 1 Source.

- Parameter 20-12 Reference/Feedback Unit.

#### Setpoint and Feedback

Configure the analog input used as setpoint and feedback. The general configuration assumes the AI 53 (analog input 53) is used for the setpoint and the AI 54 (analog input 54) is used as feedback. The signal type can only be changed from current to voltage input with the switches on the control board of the drive. Click _Show location_ to see the specific location on the drive.

![](../_img/p0110-05.png){width=682px}

**Figure 124: AI53 and AI54**

Configure the signal type in accordance with the hardware switches.

![](../_img/p0110-08.png){width=698px}

_Setpoint high_ and _Feedback high_ configure the analog input scaling value corresponding to the maximum reference feedback value. _Setpoint low_ and _Feedback low_ are used to configure the analog input scaling value corresponding to the minimum reference feedback value. The minimum and maximum references are the lowest and highest values obtainable by adding all references together.

To receive notification of a missing or defective transmitter, define live zero among the functions:

- Off.

- Freeze output.

- Stop.

<span id="page-111"></span>

- Jogging.

- Maximum speed.

- Stop and trip.

- Select setup 1.

- Select setup 2.

- Select setup 3.

- Select setup 4.

The function is activated if the signal on terminal AI 53 or AI 54 is below 50% of the value defined in AI 53 low or AI 54 low. Default Live Zero Timeout time is 10 s and can be reconfigured in parameter 6-00 Live Zero Timeout Time.

Enable _Terminal 53 live zero_ and _Terminal 54 live zero_ to disable the live zero monitoring if the analog outputs are used as part of a decentral I/O system. As default, both checkboxes are enabled.

##### Setpoint and feedback affected parameters

- Parameter 3-02 Minimum Reference.

- Parameter 3-03 Maximum Reference.

- Parameter 6-01 Live Zero Timeout Function.

- Parameter 6-10 Terminal 53 Low Voltage.

- Parameter 6-11 Terminal 53 High Voltage.

- Parameter 6-12 Terminal 53 Low Current.

- Parameter 6-13 Terminal 53 High Current.

- Parameter 6-14 Terminal 53 Low Ref./Feedb. Value.

- Parameter 6-15 Terminal 53 High Ref./Feedb. Value.

- Parameter 6-17 Terminal 53 Live Zero.

- Parameter 6-20 Terminal 54 Low Voltage.

- Parameter 6-21 Terminal 54 High Voltage.

- Parameter 6-22 Terminal 54 Low Current.

- Parameter 6-23 Terminal 54 High Current.

- Parameter 6-24 Terminal 54 Low Ref./Feedb. Value.

- Parameter 6-25 Terminal 54 High Ref./Feedb. Value.

- Parameter 6-27 Terminal 54 Live Zero.

#### Digital Input

If a low-level signal is available, the DI32 (digital input 32) can be programmed to stop inverse or to external interlock, and an external interlock delay can be configured. The type of pulse to trigger can be configured from the digital I/O mode drop-down list.

### 8.5.2.2 The Set-up Tab

The _Set-up_ tab contains the configuration interface for the cascade controller, parameter group 25-** Cascade Controller. The cascade principle can be configured to _Basic Cascade Ctrl_ or _Motor Alternation Only_ (VLT® AQUA Drive FC 202 only).

<span id="page-112"></span>

![](../_img/p0112-01.png){width=682px}

**Figure 125: Configuration Interface for Parameter Group 25-** Cascade Controller**

#### 8.5.2.2.1 Cascade Principles

#### Basic Cascade Control

Select basic cascade control to configure:

- Motor start.

- Pump configuration.

- Staging/destaging settings.

![](../_img/p0112-09.png){width=682px}

**Figure 126: View of Basic Cascade Control Set-up Tab**

<span id="page-113"></span>

**Table 7: View and Selection Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>View</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Motor start</td><td>The view defines the configuration principle:<br>• Direct on line – each lag pump is cut in directly via a contactor.<br>• Soft starter – must be used for all fixed-speed pumps and can be used to replace traditional contactors. When using soft starters, a delay is added from the staging signal occurs until staging takes place. The delay is required due to the ramp time of the fixed speed pump.</td></tr>
<tr><td>Enable pump cycling</td><td>The view defines whether the pump cycling is enabled or not:<br>• Disabled - lag and lead pumps are cut in to have equal hours run for each pump.<br>• Enabled - lag pumps are cut in according to the first-in, last-out principle.</td></tr>
<tr><td>Fixed lead pump</td><td>This view defines whether a drive uses a fixed lead pump or not. The lead pumps are connected directly to the relays on the drive control card. This is shown in Figure 126. To obtain equal hours of operation within the fixed-speed pumps, the lead pump can be alternated. Timers on the relay outputs monitor the hours run of each pump. When a pump is not operating for a long time, corro-sion may become an issue. When it is configured for alternating lead pump, select Alternation details to set up principles for alter-nation.</td></tr>
<tr><td>Lead pump alternation</td><td>This view instructs the drive to change the lead pump so all pumps run for the same period. The following options are avail-able:<br>• Off - no lead pump alternation occurs.<br>• At staging - lead pump alternation occurs at pump staging.<br>• At command - lead pump alternation occurs at explicit commands.<br>• At staging or command - lead pump alternation occurs at pump staging and at explicit commands.</td></tr>
<tr><td>Alternation time interval</td><td>In this view, define the time period between automatic alternation of the lead pump:<br>• 1–999.9 h - when the time expires, the lead pump alternates.</td></tr>
<tr><td>Alternation time value</td><td>This view contains the actual value of the alternation timer.</td></tr>
<tr><td>Alternation predefined time</td><td>In this view, set the time to perform an alternation. The time for-mat depends on the settings configured in the drive.</td></tr>
<tr><td>Alternate if load &lt;50%</td><td>In this view, define whether the lead pump must be alternated:<br>• Enabled - pump alternation is carried out only if the capacity is equal to or below 50%.</td></tr>
<tr><td>Staging mode at alternation</td><td>In this view, configure the staging mode at alternation and deter-mine the time of the variable-speed pump deceleration:<br>• Quick.<br>• Slow.</td></tr>
<tr><td>Delay before cutting in next pump</td><td>In this view, set the time between stopping the old lead pump and starting another. Range: 0.1–5.0 s.</td></tr>
</table>
</div>

<span id="page-114"></span>

**Table 7: View and Selection Descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>View</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Delay before cutting in on mains</td><td>Time delay before a fixed-speed pump is staged on according<br>to the normal staging sequence. When it expires, a fixed-speed pump must be staged on according to normal staging. Range: 0.1–5.s.</td></tr>
<tr><td>Staging/destaging settings</td><td>In this view, configure when to add and remove a stage from a running application. A stage is a representation of a 100% pump.</td></tr>
<tr><td>Staging bandwidth (SBW)</td><td>In this view, define the band around the head setpoint and con-figure it as a percentage of the maximum reference. If the actual head exceeds the bandwidth for a specified time and the speed is at motor speed high limit, a stage is added. If the speed is at motor speed low limit, a stage is removed. Range: 1–100%.</td></tr>
<tr><td>Override bandwidth (OBW)</td><td>Preserves a stable head in the application. When quick changes<br>in the system demands occur, the override bandwidth must add/remove a stage immediately when the actual exceeds override bandwidth. To avoid unintended staging until the head has set-tled after start, override bandwidth has a delay until the lead pump has reached motor nominal speed or motor speed high limit after a start command. Range: SBW to 100%.</td></tr>
<tr><td>Fixed speed pumps staging bandwidth (FSBW)</td><td>Ensures that the cascade controller continues if the drive issues an alarm. Keeping the head on the setpoint requires a frequent stag-ing and destaging. When only fixed–speed pumps are running, a wider bandwidth (FSBW) is used instead of SBW. Range: SBW to OBW.</td></tr>
<tr><td>OBW timer</td><td>Avoids frequent staging/destaging. The OBW timer prevents stag-ing a pump until the application pressure is stabilized. Range: 0– 300 s.</td></tr>
<tr><td>SBW staging delay</td><td>Delay between the feedback signal being below the staging band-width and a lag pump being added. SBW destaging delay is the time between when the feedback signal is above the staging bandwidth and when a lag pump is removed. Range: 0–3000 s.</td></tr>
<tr><td>Ramp-down delay and ramp-up delay</td><td>For use with soft starters. The ramp-down delay is for setting the lead pump ramp-down delay before staging a fixed-speed pump on. Ramp-up delay is for setting the lead pump ramp-up delay be-fore a fixed-speed pump is destaged.</td></tr>
<tr><td>Stage- and destage threshold</td><td>The percentage of maximum pump speed to stage on and to destage fixed-speed pump. The thresholds must be configured as a percentage of motor speed high limit.</td></tr>
</table>
</div>

<span id="page-115"></span>

**Table 7: View and Selection Descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>View</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Destaging speed</td><td>To avoid an overshoot when adding a fixed-speed pump, the variable-speed pump ramps to motor speed low limit. When the variable pump reaches staging speed, the fixed-speed pump is staged on. To avoid an undershoot when removing a fixed-speed pump, the variable-speed pump ramps to motor speed high limit. Available options: RPM or Hz.</td></tr>
<tr><td>Enable staging function</td><td>Avoids frequent staging of fixed-speed pumps. Enabling the checkbox starts the stage function timer. Enable destage function ensures that the lowest numbers of pumps are running to save energy and to avoid dead head water circulation in the variable-speed pump. Enabling the checkbox starts the destage function timer.</td></tr>
</table>
</div>

**Table 8: Number of Pumps Configurable from the Drop-down List**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Number of pumps</strong></th></tr>
<tr><td>Fixed lead pump</td><td>2–3</td></tr>
<tr><td>Alternating lead pump</td><td>2</td></tr>
</table>
</div>

![](../_img/p0115-05.png){width=278px}

**Figure 127: Alternation Details**

If configuring the lead pump alternation _At command_ or _At staging or command_ , the alternation event can be configured to:

- External - Alternation takes place when a signal is applied to 1 of the digital inputs in the terminal strip.

- Alternation time interval - Alternation takes place every time the alternation time interval expires.

- Sleep mode - Alternation takes place each time the lead pump goes into sleep mode. Set the no-flow function to sleep mode or apply an external signal for this function.

- Predefined time - Alternation takes place at a defined time of the day. If _Alternation predefined time_ is set, the alternation is carried out every day at the specified time.

<span id="page-116"></span>

![](../_img/p0116-01.png){width=682px}

**Figure 128: Staging and Destaging Details**

Stage function time is the time before staging on a fixed speed if the lead pump is at maximum speed. The stage timer starts when the adjustable-speed pump is running at motor speed high limit with 1 or more constant-speed pumps stopped. When the timer expires, a fixed-speed pump is staged. The destage function time is the time before staging on a fixed speed if the lead pump is at minimum speed. It starts when the adjustable-speed pump is running at motor speed low limit with 1 or more fixed-speed pumps in operation. When the timer expires, a stage is removed avoiding dead head water circulation within the adjustable-speed pump.

If the _Destage at no-flow_ checkbox is enabled, a stage is removed when there is a no-flow situation.

#### Motor Alternation Only

In _Motor alternation only_ , 1 drive and 2 pumps are connected through contactors to both the drive and to mains. The functionality is used to allow the alternation between pumps that share a drive. The alternation takes place at an external command signal or a preprogrammed event.

### 8.5.2.3 The System Optimizing Tab

The _System optimizing_ tab provides a simple way to start and stop the cascade controller. It allows configuration of:

- PID controller.

- Feedback low-pass filter.

<span id="page-117"></span>

![](../_img/p0117-01.png){width=682px}

**Figure 129: Start and Stop Cascade Controller**

**Table 9: Description of PID functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Description</strong></th></tr>
<tr><td>PID anti-windup</td><td>Controls the integration of the PID controller. If the checkbox is enabled, the PID controller stops integrating the error between the feedback and the setpoint reference if it is not possible to ad-just the output frequency of the drive to correct the error. This situation can occur when the drive has reached the minimum or maximum output frequency, or when the drive is stopped. If the checkbox is disabled, the PID controller continues integrating the error between the feedback and setpoint reference, even though the drive cannot adjust its output frequency to correct this error.</td></tr>
<tr><td>PID proportional gain</td><td>Adjusts the output of the PID controller of the drive based on the error between the feedback and the setpoint reference. A quick PID controller response is obtained using a large value. If too large, the drive output frequency may become unstable. The value is configurable from 0–10.00.</td></tr>
<tr><td>PID integral time</td><td>The duration of integrating the error between the feedback and the setpoint reference to ensure the error approaches 0. Quick speed adjustments are obtained using a short duration. At a too short value, the drive output frequency may become unstable. The time is configurable from 0.01–10000.00 s.</td></tr>
</table>
</div>

<span id="page-118"></span>

**Table 9: Description of PID functions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Description</strong></th></tr>
<tr><td>PID differentiation time</td><td>The time the differentiator monitors the rate of change of the feedback. If it is quickly changing, it adjusts the output of the PID controller to reduce the rate of change of the feedback. Quick PID controller responses are obtained using a long duration of time. However, at too large values, the drive output frequency may be-come unstable. Differential time is useful in situations where fast responses and precise speed control are required. The time is con-figurable from 0.00–10.00 s.</td></tr>
<tr><td>Terminal 54 Filter Time Constant</td><td>A first-order digital low-pass filter constant for suppressing elec-trical noise from terminal 54. A high time constant improves the dampening, but also increases the time delay through the filter. The value can only be adjusted while the drive is stopped. The time constant can be configured from 0.001–10.000 s.</td></tr>
</table>
</div>

### 8.5.2.4 The Service Tab

The _Service_ tab provides a simple way to make cascade controller service.

**Table 10: Service Tab Views**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>View</strong></th><th><strong>Description</strong></th><th><strong>Basic cascade controller</strong></th><th><strong>Extended cascade controller</strong></th></tr>
<tr><td>Cascade status</td><td>–</td><td>✓</td><td>✓</td></tr>
<tr><td>Pump status</td><td>Readout of the status for each pump selected with a string, which consists of the pump number and the status of the pump. A readout with 2 pumps could be 1:D 2:O.<br>• 1:D – Pump 1 running on drive.<br>• 2:O – Pump 2 off.</td><td>✓</td><td>✓</td></tr>
<tr><td>Lead pump</td><td>Shows the actual lead pump in the application. When an alter-nation takes place, the field is updated to reflect the current lead pump.</td><td>✓</td><td>✓</td></tr>
<tr><td>Manual alternation</td><td>Select a new lead pump. The items available from the drop-down list are Off for the number of pumps.</td><td>✓</td><td>￿</td></tr>
<tr><td>Relay status</td><td>Select relay status to update the status of the relays. The status can be<br>• On - the relay is activated.<br>• Off - the relay is deactivated. The values can only be updated if the drive is online.</td><td>✓</td><td>✓</td></tr>
</table>
</div>

<span id="page-119"></span>

**Table 10: Service Tab Views -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>View</strong></th><th><strong>Description</strong></th><th><strong>Basic cascade controller</strong></th><th><strong>Extended cascade controller</strong></th></tr>
<tr><td>Relay ON time</td><td>Monitors the total hours run of the connected relay. The resolu-tion is in hours run. Reset relay counter resets all relay on-times. It is only available if the drives are connected online.</td><td>✓</td><td>￿</td></tr>
<tr><td>Pump interlock</td><td>Disables a certain pump and is configurable from a checkbox at each pump.</td><td>✓</td><td>￿</td></tr>
<tr><td>Pump ON time</td><td>Monitors the total hours run of the connected pump. The res-olution is in hours run. Reset clears the hours run of a specific pump.</td><td>✓</td><td>￿</td></tr>
<tr><td>Current run-time hours</td><td>Readout of the total number of hours run for each pump since last reset. The time is used to balance the hours run between pumps.</td><td>￿</td><td>✓</td></tr>
<tr><td>Pump total lifetime hours</td><td>Total hours run for each con-nected pump.</td><td>￿</td><td>✓</td></tr>
<tr><td>Manual pump control</td><td>Readout of the command para-meter that allows manual con-trol of individual pump states.</td><td>￿</td><td>✓</td></tr>
<tr><td>Reset relay counter</td><td>Resets all relay on-times. Only available if the drive is online.</td><td>￿</td><td>✓</td></tr>
</table>
</div>

<span id="page-120"></span>

![](../_img/p0120-02.png){width=682px}

**Figure 130: Service Tab Basic Cascade Controller**

![](../_img/p0120-04.png){width=619px}

**Figure 131: Service Tab Extended Cascade Controller**

<span id="page-121"></span>

**Table 11: Status Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>View</strong></th><th><strong>Status</strong></th><th><strong>Status description</strong></th></tr>
<tr><td rowspan="12">Cascade status</td><td>Disabled</td><td>The cascade controller is disabled.</td></tr>
<tr><td>Emergency</td><td>All pumps have been stopped by a coast/coast inverse or an external interlock com-mand applied to the drive.</td></tr>
<tr><td>Off</td><td>All pumps have been stopped by a stop command applied to the drive.</td></tr>
<tr><td>In open loop</td><td>Configuration mode has been set for open loop. All fixed-speed pumps are stopped, and the variable-speed pump continues to run.</td></tr>
<tr><td>Frozen</td><td>Staging/destaging of pumps has been locked and the reference is locked.</td></tr>
<tr><td>Jogging</td><td>All fixed-speed pumps are stopped. When stopped, the variable-speed pump runs at jog speed.</td></tr>
<tr><td>Running</td><td>A start command is applied to the drive and the cascade controller controls the pumps.</td></tr>
<tr><td>Running FSBW</td><td>The drive is tripped and the cascade con-troller controls the fixed-speed pumps based on fixed-speed bandwidth.</td></tr>
<tr><td>Staging</td><td>The cascade controller is staging fixed-speed pumps.</td></tr>
<tr><td>Destaging</td><td>The cascade controller is destaging fixed-speed pumps.</td></tr>
<tr><td>Alternating</td><td>The lead pump alternation selection is different than Off and an alternation se-quence is taking place.</td></tr>
<tr><td>Lead not set</td><td>No pump is available to be assigned as variable-speed pump.</td></tr>
<tr><td rowspan="4">Pump status</td><td>X</td><td>Disabled. The pump is interlocked either via pump interlock or signal on a digital in-put programmed for pump interlock in dig-ital inputs.</td></tr>
<tr><td>Off</td><td>Stopped by the cascade controller, but not interlocked.</td></tr>
<tr><td>D</td><td>Running on drive, regardless of whether the variable-speed pump is connected di-rectly or controlled via a relay in the drive.</td></tr>
<tr><td>R</td><td>Running on mains. Fixed-speed pump run-ning.</td></tr>
<tr><td rowspan="2">Relay Status<sup>(1)(1)</sup></td><td>On</td><td>The relay is activated.</td></tr>
<tr><td>Off</td><td>The relay is deactivated.</td></tr>
</table>
</div>

<span id="page-122"></span>

**Table 11: Status Descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>View</strong></th><th><strong>Status</strong></th><th><strong>Status description</strong></th></tr>
<tr><td rowspan="6">Manual pump control <sup>(2)(2)</sup></td><td>No operation</td><td>The function is disabled.</td></tr>
<tr><td>Online</td><td>Makes the pump available to the cascade controller.</td></tr>
<tr><td>Alternate On</td><td>Forces the selected pump to be the lead pump.</td></tr>
<tr><td>Offline-Off</td><td>Turns off the pump and makes the pump unavailable for cascading.</td></tr>
<tr><td>Offline-On</td><td>Turns on the pump and makes the pump available for cascading.</td></tr>
<tr><td>Offline-Spin</td><td>Initiates a pump spin.</td></tr>
</table>
</div>

_1) Only available in basic cascade controller._

_2) Only available in extended cascade controller._

Relay status enables readout of the function and status of each relay.

![](../_img/p0122-06.png){width=682px}

**Figure 132: Relay Status**

## 8.5.3 Extended Cascade Controller Options

### 8.5.3.1 Overview of Extended Cascade Controller Options

The Extended Cascade Controller offers 2 cascade modes that are not available in basic cascade control. The 2 modes are:

- Master/Follower.

- Mixed Pumps.

### 8.5.3.2 The Set-up Tab

Set-up is the interface for setting up the add-on cascade controller option. The _Cascade mode_ drop-down list is extended with _Master/ Follower_ and _Mixed Pumps_ .

<span id="page-123"></span>

![](../_img/p0123-01.png){width=589px}

**Figure 133: Cascade Mode Drop-down List**

### 8.5.3.3 Master/Follower

The master/follower function allows configuring:

- Motor start.

- Pump configuration.

- Connections.

- Staging/destaging.

- Master pulse output signal.

- Spin time unused pump.

- Run-time balancing.

<span id="page-124"></span>

![](../_img/p0124-01.png){width=682px}

**Figure 134: Master/Follower**

The motor start drop-down list is similar to the configuration available in <u>Basic Cascade Control.</u>

A drive controls each pump, and the number of drives corresponds to the number of pumps. Staging and destaging are done based on the speed of the drive. The master drive operating in closed loop controls the constant pressure. Up to 6 pumps can be controlled with the VLT® Extended Cascade Controller MCO 101 and up to 8 pumps with the VLT® Advanced Cascade Controller MC 102.

Select _Connections_ to configure the relay function for each relay in the application.

<span id="page-125"></span>

![](../_img/p0125-01.png){width=682px}

**Figure 135: Configure Relay Options**

##### NOTE: The number of available relays depends on the add-on option.

To set up the function of each relay, double-click the _Value_ field and select the relay from the drop-down list. If add-on option MCO 102 is installed, the relay option VLT® Relay Card MCB 105 may also be used as an expansion.

Select _Staging/Destaging settings_ to configure when to add and remove a stage from a running application. All stages are a representation of 100% pumps in _Master/Follower_ .

![](../_img/p0125-06.png){width=682px}

**Figure 136: Staging and Destaging Details**

**Table 12: Staging and Destaging Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Normal operating range</td><td>The allowed offset from the setpoint before a pump may be added or removed. The system must be outside of the limit for the time specified in Staging delay.</td></tr>
<tr><td>Override limit</td><td>The allowed offset from the setpoint before a pump is immedi-ately added or removed.</td></tr>
</table>
</div>

<span id="page-126"></span>

**Table 12: Staging and Destaging Description -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Autotune stage/destage threshold</td><td>Optimizes the threshold values during operation. The settings<br>are updated to avoid pressure overshoots and undershoots when staging and destaging.</td></tr>
<tr><td>Autotune stage on/off speeds</td><td>Stage on and off speeds are continually autotuned during opera-tion. Settings are optimized to ensure high performance and low energy consumption.</td></tr>
</table>
</div>

All supported stages On and Off settings can be configured in RPM or Hz. Select _Example_ to see a configuration example of 3 pumps.

Ramp-down delay and ramp-up delay are only configurable when motor start is configured to soft starter.

Select _Master pulse output signal_ to configure terminal 27 on the master drive.

![](../_img/p0126-06.png){width=419px}

**Figure 137: Master Pulse Output Signal**

In some applications, not all pumps are used regularly. Select _Spin time unused pump_ to configure the time a pump is allowed to idle.

<span id="page-127"></span>

![](../_img/p0127-01.png){width=420px}

**Figure 138: Spin Time Unused Pump**

Select _Runtime balancing_ to balance the running hours of the available pumps. Three balancing priorities are available for each pump.

![](../_img/p0127-05.png){width=296px}

**Figure 139: Balancing Running Hours**

### 8.5.3.4 Mixed Pumps

Select _Mixed pumps_ to configure:

- Motor start.

- Pump configuration.

- Pump size.

- Connections.

- Alternation details.

- Staging/destaging settings.

- Spin time unused pump.

- Runtime balancing.

The motor start drop-down list is similar to <u>Basic Cascade Control, but with the additional possibility to configure star/delta.</u>

_Mixed Pumps Cascade Mode_ can be configured to:

<span id="page-128"></span>

**Table 13: Mixed Pump Cascade Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Mode</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Mixed pump</td><td>A mix of variable-speed pumps connected to drives and more fixed-speed pumps.</td></tr>
<tr><td>Unequal size pump</td><td>Limited mix of fixed-speed pumps in different sizes.</td></tr>
<tr><td>Mixed pump with alternation</td><td>Alternates the drive between 2 pumps along with controlling more fixed-speed pumps.</td></tr>
</table>
</div>

Select _Pump size_ to configure the fixed pump capacity in the application. All variable-speed pumps are read-only and 100% in capacity.

![](../_img/p0128-04.png){width=281px}

**Figure 140: Configure Fixed Pump Capacity**

For configuration of connection, refer to <u>8.5.3.3 Master/Follower. For mixed pump alternation details configuration, refer to Basic Cascade Control.</u>

The dialog _Staging and destaging details_ is similar to <u>Basic Cascade Control</u> with the additional option to configure minimum speed destage delay. Configure for how many seconds the lead pump must run at minimum speed while system feedback is in normal operation band. When the time has elapsed, the pump turns off to save energy.

![](../_img/p0128-09.png){width=682px}

**Figure 141: Staging/Destaging**

_Spin time unused pump_ and _Runtime balancing_ configurations are similar to the master/follower configuration.

<span id="page-129"></span>
