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

|**Options**|**Parameter**1-00 Configuration Mode|
|---|---|
|Enabled|[1] Closed loop|
|Disabled|[0] Speed open loop|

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

|**View**|**Description**|
|---|---|
|Motor start|The view defines the configuration principle:<br>l<br>Direct on line – each lag pump is cut in directly via a contactor.<br>l<br>Soft starter – must be used for all fixed-speed pumps and can<br>be used to replace traditional contactors. When using soft<br>starters, a delay is added from the staging signal occurs until<br>staging takes place. The delay is required due to the ramp time<br>of the fixed speed pump.|
|Enable pump cycling|The view defines whether the pump cycling is enabled or not:<br>l<br>Disabled - lag and lead pumps are cut in to have equal hours<br>run for each pump.<br>l<br>Enabled - lag pumps are cut in according to the first-in, last-<br>out principle.|
|Fixed lead pump|This view defines whether a drive uses a fixed lead pump or not.<br>The lead pumps are connected directly to the relays on the drive<br>control card. This is shown inFigure<br>126<br>. To obtain equal hours of<br>operation within the fixed-speed pumps, the lead pump can be<br>alternated. Timers on the relay outputs monitor the hours run of<br>each pump. When a pump is not operating for a long time, corro-<br>sion may become an issue. When it is configured for alternating<br>lead pump, select Alternation details to set up principles for alter-<br>nation.|
|Lead pump alternation|This view instructs the drive to change the lead pump so all<br>pumps run for the same period. The following options are avail-<br>able:<br>l<br>Off - no lead pump alternation occurs.<br>l<br>At staging - lead pump alternation occurs at pump staging.<br>l<br>At command - lead pump alternation occurs at explicit<br>commands.<br>l<br>At staging or command - lead pump alternation occurs at<br>pump staging and at explicit commands.|
|Alternation time interval|In this view, define the time period between automatic alternation<br>of the lead pump:<br>l<br>1–999.9 h - when the time expires, the lead pump alternates.|
|Alternation time value|This view contains the actual value of the alternation timer.|
|Alternation predefined time|In this view, set the time to perform an alternation. The time for-<br>mat depends on the settings configured in the drive.|
|Alternate if load <50%|In this view, define whether the lead pump must be alternated:<br>l<br>Enabled - pump alternation is carried out only if the capacity is<br>equal to or below 50%.|
|Staging mode at alternation|In this view, configure the staging mode at alternation and deter-<br>mine the time of the variable-speed pump deceleration:<br>l<br>Quick.<br>l<br>Slow.|
|Delay before cutting in next pump|In this view, set the time between stopping the old lead pump and<br>starting another. Range: 0.1–5.0 s.|

<span id="page-114"></span>

**Table 7: View and Selection Descriptions -** (continued)

|**View**|**Description**|
|---|---|
|Delay before cutting in on mains|Time delay before a fixed-speed pump is staged on according<br>to the normal staging sequence. When it expires, a fixed-speed<br>pump must be staged on according to normal staging. Range:<br>0.1–5.s.|
|Staging/destaging settings|In this view, configure when to add and remove a stage from a<br>running application. A stage is a representation of a 100% pump.|
|Staging bandwidth (SBW)|In this view, define the band around the head setpoint and con-<br>figure it as a percentage of the maximum reference. If the actual<br>head exceeds the bandwidth for a specified time and the speed is<br>at motor speed high limit, a stage is added. If the speed is at motor<br>speed low limit, a stage is removed. Range: 1–100%.|
|Override bandwidth (OBW)|Preserves a stable head in the application. When quick changes<br>in the system demands occur, the override bandwidth must add/<br>remove a stage immediately when the actual exceeds override<br>bandwidth. To avoid unintended staging until the head has set-<br>tled after start, override bandwidth has a delay until the lead<br>pump has reached motor nominal speed or motor speed high<br>limit after a start command. Range: SBW to 100%.|
|Fixed speed pumps staging bandwidth (FSBW)|Ensures that the cascade controller continues if the drive issues an<br>alarm. Keeping the head on the setpoint requires a frequent stag-<br>ing and destaging. When only fixed–speed pumps are running, a<br>wider bandwidth (FSBW) is used instead of SBW. Range: SBW to<br>OBW.|
|OBW timer|Avoids frequent staging/destaging. The OBW timer prevents stag-<br>ing a pump until the application pressure is stabilized. Range: 0–<br>300 s.|
|SBW staging delay|Delay between the feedback signal being below the staging band-<br>width and a lag pump being added. SBW destaging delay is the<br>time between when the feedback signal is above the staging<br>bandwidth and when a lag pump is removed. Range: 0–3000 s.|
|Ramp-down delay and ramp-up delay|For use with soft starters. The ramp-down delay is for setting the<br>lead pump ramp-down delay before staging a fixed-speed pump<br>on. Ramp-up delay is for setting the lead pump ramp-up delay be-<br>fore a fixed-speed pump is destaged.|
|Stage- and destage threshold|The percentage of maximum pump speed to stage on and to<br>destage fixed-speed pump. The thresholds must be configured as<br>a percentage of motor speed high limit.|

<span id="page-115"></span>

**Table 7: View and Selection Descriptions -** (continued)

|**View**|**Description**|
|---|---|
|Destaging speed|To avoid an overshoot when adding a fixed-speed pump, the<br>variable-speed pump ramps to motor speed low limit. When the<br>variable pump reaches staging speed, the fixed-speed pump is<br>staged on. To avoid an undershoot when removing a fixed-speed<br>pump, the variable-speed pump ramps to motor speed high limit.<br>Available options: RPM or Hz.|
|Enable staging function|Avoids frequent staging of fixed-speed pumps. Enabling the<br>checkbox starts the stage function timer. Enable destage function<br>ensures that the lowest numbers of pumps are running to save<br>energy and to avoid dead head water circulation in the variable-<br>speed pump. Enabling the checkbox starts the destage function<br>timer.|

**Table 8: Number of Pumps Configurable from the Drop-down List**

|**Function**|**Number of pumps**|
|---|---|
|Fixed lead pump|2–3|
|Alternating lead pump|2|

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

|**Field**|**Description**|
|---|---|
|PID anti-windup|Controls the integration of the PID controller. If the checkbox is<br>enabled, the PID controller stops integrating the error between<br>the feedback and the setpoint reference if it is not possible to ad-<br>just the output frequency of the drive to correct the error. This<br>situation can occur when the drive has reached the minimum or<br>maximum output frequency, or when the drive is stopped. If the<br>checkbox is disabled, the PID controller continues integrating the<br>error between the feedback and setpoint reference, even though<br>the drive cannot adjust its output frequency to correct this error.|
|PID proportional gain|Adjusts the output of the PID controller of the drive based on the<br>error between the feedback and the setpoint reference. A quick<br>PID controller response is obtained using a large value. If too large,<br>the drive output frequency may become unstable. The value is<br>configurable from 0–10.00.|
|PID integral time|The duration of integrating the error between the feedback and<br>the setpoint reference to ensure the error approaches 0. Quick<br>speed adjustments are obtained using a short duration. At a too<br>short value, the drive output frequency may become unstable.<br>The time is configurable from 0.01–10000.00 s.|

<span id="page-118"></span>

**Table 9: Description of PID functions -** (continued)

|**Field**|**Description**|
|---|---|
|PID differentiation time|The time the differentiator monitors the rate of change of the<br>feedback. If it is quickly changing, it adjusts the output of the PID<br>controller to reduce the rate of change of the feedback. Quick PID<br>controller responses are obtained using a long duration of time.<br>However, at too large values, the drive output frequency may be-<br>come unstable. Differential time is useful in situations where fast<br>responses and precise speed control are required. The time is con-<br>figurable from 0.00–10.00 s.|
|Terminal 54 Filter Time Constant|A first-order digital low-pass filter constant for suppressing elec-<br>trical noise from terminal 54. A high time constant improves the<br>dampening, but also increases the time delay through the filter.<br>The value can only be adjusted while the drive is stopped. The<br>time constant can be configured from 0.001–10.000 s.|

### 8.5.2.4 The Service Tab

The _Service_ tab provides a simple way to make cascade controller service.

**Table 10: Service Tab Views**

|**View**|**Description**|**Basic cascade controller**|**Extended cascade controller**|
|---|---|---|---|
|Cascade status|–|✓|✓|
|Pump status|Readout of the status for each<br>pump selected with a string,<br>which consists of the pump<br>number and the status of the<br>pump. A readout with 2 pumps<br>could be 1:D 2:O.<br>l<br>1:D – Pump 1 running on<br>drive.<br>l<br>2:O – Pump 2 off.|✓|✓|
|Lead pump|Shows the actual lead pump in<br>the application. When an alter-<br>nation takes place, the field is<br>updated to reflect the current<br>lead pump.|✓|✓|
|Manual alternation|Select a new lead pump. The<br>items available from the drop-<br>down list are_Off_for the number<br>of pumps.|✓|￿|
|Relay status|Select relay status to update the<br>status of the relays. The status<br>can be<br>l<br>On - the relay is activated.<br>l<br>Off - the relay is deactivated.<br>The values can only be updated<br>if the drive is online.|✓|✓|

<span id="page-119"></span>

**Table 10: Service Tab Views -** (continued)

|**View**|**Description**|**Basic cascade controller**|**Extended cascade controller**|
|---|---|---|---|
|Relay ON time|Monitors the total hours run of<br>the connected relay. The resolu-<br>tion is in hours run. Reset relay<br>counter resets all relay on-times.<br>It is only available if the drives<br>are connected online.|✓|￿|
|Pump interlock|Disables a certain pump and is<br>configurable from a checkbox<br>at each pump.|✓|￿|
|Pump ON time|Monitors the total hours run of<br>the connected pump. The res-<br>olution is in hours run._Reset_<br>clears the hours run of a specific<br>pump.|✓|￿|
|Current run-time hours|Readout of the total number of<br>hours run for each pump since<br>last reset. The time is used to<br>balance the hours run between<br>pumps.|￿|✓|
|Pump total lifetime hours|Total hours run for each con-<br>nected pump.|￿|✓|
|Manual pump control|Readout of the command para-<br>meter that allows manual con-<br>trol of individual pump states.|￿|✓|
|Reset relay counter|Resets all relay on-times. Only<br>available if the drive is online.|￿|✓|

<span id="page-120"></span>

![](../_img/p0120-02.png){width=682px}

**Figure 130: Service Tab Basic Cascade Controller**

![](../_img/p0120-04.png){width=619px}

**Figure 131: Service Tab Extended Cascade Controller**

<span id="page-121"></span>

**Table 11: Status Descriptions**

|**View**|**Status**|**Status description**|
|---|---|---|
|Cascade status|Disabled|The cascade controller is disabled.|
||Emergency|All pumps have been stopped by a coast/<br>coast inverse or an external interlock com-<br>mand applied to the drive.|
||Off|All pumps have been stopped by a stop<br>command applied to the drive.|
||In open loop|Configuration mode has been set for open<br>loop. All fixed-speed pumps are stopped,<br>and the variable-speed pump continues to<br>run.|
||Frozen|Staging/destaging of pumps has been<br>locked and the reference is locked.|
||Jogging|All fixed-speed pumps are stopped. When<br>stopped, the variable-speed pump runs at<br>jog speed.|
||Running|A start command is applied to the drive<br>and the cascade controller controls the<br>pumps.|
||Running FSBW|The drive is tripped and the cascade con-<br>troller controls the fixed-speed pumps<br>based on fixed-speed bandwidth.|
||Staging|The cascade controller is staging fixed-<br>speed pumps.|
||Destaging|The cascade controller is destaging fixed-<br>speed pumps.|
||Alternating|The lead pump alternation selection is<br>different than_Off_and an alternation se-<br>quence is taking place.|
||Lead not set|No pump is available to be assigned as<br>variable-speed pump.|
|Pump status|X|Disabled. The pump is interlocked either<br>via pump interlock or signal on a digital in-<br>put programmed for pump interlock in dig-<br>ital inputs.|
||Off|Stopped by the cascade controller, but not<br>interlocked.|
||D|Running on drive, regardless of whether<br>the variable-speed pump is connected di-<br>rectly or controlled via a relay in the drive.|
||R|Running on mains. Fixed-speed pump run-<br>ning.|
|Relay Status<sup>(1)(1)</sup>|On|The relay is activated.|
||Off|The relay is deactivated.|

<span id="page-122"></span>

**Table 11: Status Descriptions -** (continued)

|**View**|**Status**|**Status description**|
|---|---|---|
|Manual pump control<sup>(2)(2)</sup>|No operation|The function is disabled.|
||Online|Makes the pump available to the cascade<br>controller.|
||Alternate On|Forces the selected pump to be the lead<br>pump.|
||Offline-Off|Turns off the pump and makes the pump<br>unavailable for cascading.|
||Offline-On|Turns on the pump and makes the pump<br>available for cascading.|
||Offline-Spin|Initiates a pump spin.|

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

|**Field**|**Description**|
|---|---|
|Normal operating range|The allowed offset from the setpoint before a pump may be<br>added or removed. The system must be outside of the limit for the<br>time specified in_Staging delay_.|
|Override limit|The allowed offset from the setpoint before a pump is immedi-<br>ately added or removed.|

<span id="page-126"></span>

**Table 12: Staging and Destaging Description -** (continued)

|**Field**|**Description**|
|---|---|
|Autotune stage/destage threshold|Optimizes the threshold values during operation. The settings<br>are updated to avoid pressure overshoots and undershoots when<br>staging and destaging.|
|Autotune stage on/off speeds|Stage on and off speeds are continually autotuned during opera-<br>tion. Settings are optimized to ensure high performance and low<br>energy consumption.|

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

|**Mode**|**Description**|
|---|---|
|Mixed pump|A mix of variable-speed pumps connected to drives and more<br>fixed-speed pumps.|
|Unequal size pump|Limited mix of fixed-speed pumps in different sizes.|
|Mixed pump with alternation|Alternates the drive between 2 pumps along with controlling<br>more fixed-speed pumps.|

Select _Pump size_ to configure the fixed pump capacity in the application. All variable-speed pumps are read-only and 100% in capacity.

![](../_img/p0128-04.png){width=281px}

**Figure 140: Configure Fixed Pump Capacity**

For configuration of connection, refer to <u>8.5.3.3 Master/Follower. For mixed pump alternation details configuration, refer to Basic Cascade Control.</u>

The dialog _Staging and destaging details_ is similar to <u>Basic Cascade Control</u> with the additional option to configure minimum speed destage delay. Configure for how many seconds the lead pump must run at minimum speed while system feedback is in normal operation band. When the time has elapsed, the pump turns off to save energy.

![](../_img/p0128-09.png){width=682px}

**Figure 141: Staging/Destaging**

_Spin time unused pump_ and _Runtime balancing_ configurations are similar to the master/follower configuration.

<span id="page-129"></span>
