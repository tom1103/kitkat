# 6 Programming

## 6.1 Parameter Descriptions

### 6.1.1 Overview of Parameter Descriptions

The parameters in this section are limited to the parameters required for operating the VLT® Advanced Harmonic Filter AHF 005/AHF 010. For reference to other parameters, refer to the _Frequency Converter Programming Guide_ .

### 6.1.2 Parameter Group 5-0* Digital I/O mode

**Table 17: 5-00 Digital I/O Mode**

|**Option**||**Function**|
|---|---|---|
|||Digital inputs and programmed digital outputs are pre-programmable for operation ei-<br>ther in PNP or NPN systems.|
|||**NOTICE**|
|||Perform a power cycle to activate the parameter once it has been changed.|
|[0]*|PNP|Action on positive directional pulses (↕). PNP systems are pulled down to GND.|
|[1]|NPN|Action on negative directional pulses (↕). NPN systems are pulled up to +24 V, internally<br>in the drive.|

**Table 18: 5-01 Terminal 27 Mode**

|**Option**||**Function**|
|---|---|---|
|||**NOTICE**|
|||This parameter cannot be changed while the motor is running.|
|[0]*|Input|Defines terminal 27 as a digital input.|
|[1]|Output|Defines terminal 27 as a digital output.|

**Table 19: 5-02 Terminal 29 Mode**

|**Option**||**Function**|
|---|---|---|
|||**NOTICE**|
|||This parameter is available for FC 302 only.|
|[0]*|Input|Defines terminal 19 as a digital input.|
|[1]|Output|Defines terminal 29 as a digital output.|

<span id="page-51"></span>

### 6.1.3 Parameter Group 5-1* Digital Inputs

The digital inputs are used for selecting various functions in the drive. Table 20 shows which functions can be assigned to digital inputs. Functions in group 1 have higher priority than the functions in group 2.

Group 1 Reset, coast stop, reset, and coast stop, quick stop, DC brake, stop, and the [ _Off_ ] key. Group 2 Start, latched start, reversing, start reversing, jog, and freeze output.

**Table 20: Digital Input Functions**

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
|No operation|[0]|All, terminal 32, 33|
|Reset|[1]|All|
|Coast inverse|[2]|All, terminal 27|
|Coast and reset inverse|[3]|All|
|Quick stop inverse|[4]|All|
|DC brake inverse|[5]|All|
|Stop inverse|[6]|All|
|Start|[8]|All, terminal 18|
|Latched start|[9]|All|
|Reversing|[10]|All, terminal 19|
|Start reversing|[11]|All|
|Enable start forward|[12]|All|
|Enable start reverse|[13]|All|
|Jog|[14]|All, terminal 29|
|Preset reference on|[15]|All|
|Preset ref bit 0|[16]|All|
|Preset ref bit 1|[17]|All|
|Preset ref bit 2|[18]|All|
|Freeze reference|[19]|All|
|Freeze output|[20]|All|
|Speed up|[21]|All|
|Speed down|[22]|All|
|Set-up select bit 0|[23]|All|
|Set-up select bit 1|[24]|All|
|Precise stop inverse|[26]|18, 19|
|Precise start, stop|[17]|18, 19|
|Catch up|[28]|All|
|Slow down|[29]|All|
|Counter input|[30]|29, 33|
|Pulse input edge triggered|[31]|29, 33|

<span id="page-52"></span>

**Table 20: Digital Input Functions -** (continued)

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
|Pulse input time based|[32]|29, 33|
|Ramp bit 0|[34]|All|
|Ramp bit 1|[35]|All|
|Latched precise start|[40]|18, 19|
|Latched precise stop inverse|[41]|18, 19|
|External interlock|[51]|–|
|DigiPot increase|[55]|All|
|DigiPot decrease|[56]|All|
|DigiPot clear|[57]|All|
|DigiPot hoist|[58]|All|
|Counter A (up)|[60]|29, 33|
|Counter A (down)|[61]|29, 33|
|Reset Counter A|[62]|All|
|Counter B (up)|[63]|29, 33|
|Counter B (down)|[64]|29, 33|
|Reset Counter B|[65]|All|
|Mech. brake feedb.|[70]|All|
|Mech. brake feedb. inv.|[71]|All|
|PID error inv.|[72]|All|
|PID reset I-part|[73]|All|
|PID enable|[74]|All|
|MCO specific|[75]|All|
|PTC card 1|[80]|All|
|PROFIdrive OFF2|[91]|All|
|PROFIdrive OFF3|[92]|All|
|Light-load detection|[94]|All|
|Evacuation|[95]|All|
|Mains loss|[96]|32, 33|
|Mains loss inverse|[97]|32, 33|
|Start edge triggered|[98]|All|
|Safety option reset|[100]|–|
|Enable master offset|[108]|All|
|Start virtual master|[109]|All|
|Start homing|[110]|All|
|Activate touch|[111]|All|
|Relative position|[112]|All|

<span id="page-53"></span>

**Table 20: Digital Input Functions -** (continued)

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
|Enable reference|[113]|All|
|Sync. to Pos. mode|[114]|All|
|Home sensor|[115]|18, 32, 33|
|Home sensor inverse|[116]|18, 32, 33|
|Touch sensor|[117]|18, 32, 33|
|Touch sensor inverse|[118]|18, 32, 33|
|Speed mode|[119]|All|
|Power limit mot.|[231]|All|
|Power limit gen.|[232]|All|
|Power limit both|[233]|All|
|Light load + evacuation|[234]|All|

VLT® AutomationDrive FC 301/FC 302 standard terminals are 18, 19, 27, 29, 32, and 33. VLT® General Purpose I/O MCB 101 terminals are X30/2, X30/3, and X30/4.

Terminal 29 functions as an output for FC 102, 103, 202 and FC 302.

Functions dedicated to only 1 digital input are stated in the associated parameter.

All digital inputs can be programmed to these functions:

**Table 21: 5-10 Digital Inputs - 1**

|**Option**||**Function**|
|---|---|---|
|[0]|No operation|No reaction to signals transmitted to the terminal.|
|[1]|Reset|Resets the drive after a trip/alarm. Not all alarms can be reset.|
|[2]|Coast inverse|(Default digital input 27): Coast stop, inverted input (NC). The drive leaves the motor in<br>free mode. Logic 0⇒coast stop.|
|[3]|Coast and reset inverse|Reset and coast stop inverted input (NC). Leaves the motor in free mode and resets the<br>drive. Logic 0⇒coast stop and reset.|
|[4]|Quick stop inverse|Inverted input (NC). Generates a stop in accordance with quick stop ramp time set in pa-<br>rameter3-81 Quick Stop Ramp Time. When the motor stops, the shaft is in free mode.<br>Logic 0⇒quick stop.|
|[5]|DC brake inverse|Inverted input for DC brake (NC). Stops motor by energizing it with a DC current for a cer-<br>tain time period. See parameter2-01 DC Brake Currentto parameter2-03 DC Brake Cut<br>In Speed [RPM]. The function is only active when the value in parameter2-02 DC Braking<br>Timeis different from 0. Logic 0⇒DC brake.|

<span id="page-54"></span>

|**Option**||**Function**|
|---|---|---|
|[6]|Stop inverse|Stop inverted function. Generates a stop function when the selected terminal goes from<br>logical level 1 to logical level 0.<br>The stop is performed according to the selected ramp time:<br>l<br>Parameter3-42 Ramp 1 Ramp Downtime,<br>l<br>Parameter3-52 Ramp 2 Ramp Downtime,<br>l<br>Parameter3-62 Ramp 3 Ramp downtime, and<br>l<br>Parameter3-72 Ramp 4 Ramp Downtime.|
|||**NOTICE**|
|||When the drive is at the torque limit and has received a stop command, it may<br>not stop by itself. To ensure that the drive stops, configure a digital output to<br>[27] Torque limit and stop. Connect this digital output to a digital input that is<br>configured as coast.|
|[8]|Start|(Default digital input 18): Select start for a start/stop command. Logic 1 = start, logic 0 =<br>stop.|
|[9]|Latched start|If a pulse is applied for minimum 2 ms, the motor starts. The motor stops when stop in-<br>verse is activated, or a reset command (via DI) is given.|
|[10]|Reversing|(Default digital input 19). Change the direction of motor shaft rotation. Select logic 1 to<br>reverse. The reversing signal only changes the direction of rotation. It does not activate<br>the start function. Select both directions in parameter4-10 Motor Speed Direction. The<br>function is not active in process closed loop.|
|[11]|Start reversing|Used for start/stop and for reversing on the same wire. Signals on start are not allowed at<br>the same time.|
|[12]|Enable start forward|Disengages the counterclockwise movement and allows clockwise direction.|
|[13]|Enable start reverse|Disengages the clockwise movement and allows counterclockwise direction.|
|[14]|Jog|(Default digital input 29): Activate jog speed. See parameter3-11 Jog Speed [Hz].|
|[15]|Preset reference on|Shifts between external reference and preset reference. It is assumed that[1] Exter-<br>nal/presethas been selected in parameter3-04 Reference Function. Logic 0 = external<br>reference active; logic 1 = 1 of the 8 preset references is active.|
|[16]|Preset ref bit 0|Preset reference bit 0, 1, and 2 enable a choice between 1 of the 8 preset references ac-<br>cording to Table<br>22<br>.|
|[17]|Preset ref bit 1|Same as[16] Preset ref bit 0.|
|[18]|Preset ref bit 2|Same as[16] Preset ref bit 0.|

**Table 22: Preset Reference Bit**

|**Preset ref. bit**|**2**|**1**|**0**|
|---|---|---|---|
|Preset ref. 0|0|0|0|
|Preset ref. 1|0|0|1|
|Preset ref. 2|0|1|0|
|Preset ref. 3|0|1|1|
|Preset ref. 4|1|0|0|

<span id="page-55"></span>

**Table 22: Preset Reference Bit -** (continued)

|**Preset ref. bit**|**2**|**1**<br>**0**|
|---|---|---|
|Preset ref. 5|1|0<br>1|
|Preset ref. 6|1|1<br>0|
|Preset ref. 7|1|1<br>1|

**Table 23: 5-10 Digital Inputs - 2**

|**Option**||**Function**|
|---|---|---|
|[19]|Freeze ref|Freezes the actual reference, which is now the point of enable/condition to be used for<br>[21] Speed upand[22] Speed down. If speed up/speed down is used, the speed change<br>always follows ramp 2 (parameter3-51 Ramp 2 Ramp Up Timeand parameter3-52 Ramp<br>2 Ramp Downtime) in the range 0–parameter3-03 Maximum Reference.|
|[20]|Freeze output|Freezes the actual motor frequency (Hz), which is now the point of enable/condition<br>to be used for[21] Speed upand[22] Speed down. If speed up/speed down is used, the<br>speed change always follows ramp 2 (parameter3-51 Ramp 2 Ramp Up Timeand para-<br>meter3-52 Ramp 2 Ramp Downtime) in the range 0–parameter1-23 Motor Frequency.|
|||**NOTICE**|
|||When freeze output is active, the drive cannot be stopped via a low[8] Start<br>signal. Stop the drive via a terminal programmed for[2] Coasting inverseor[3]<br>Coastandreset inverse.|
|[21]|Speed up|Select[21] Speedup and[22] Speed downfor digital control of the up/down speed (mo-<br>tor potentiometer). Activate this function by selecting either[19] Freeze refor[20] Freeze<br>output. When speed up/speed down is activated for less than 400 ms, the resulting refer-<br>ence is increased/decreased by 0.1%. If speed up/speed down is activated for more than<br>400 ms, the resulting reference follows the setting in ramping up/down parameters 3-<br>x1/3-x2.|

**Table 24: Shut Down/Catch Up**

||**Shut down**|**Catch up**|
|---|---|---|
|Unchanged speed|0|0|
|Reduced by %-value|1|0|
|Increased by %-value|0|1|
|Reduced by %-value|1|1|

**Table 25: 5-10 Digital Inputs - 3**

|**Option**||**Function**|
|---|---|---|
|[22]|Speed down|Same as[21] Speed up.|
|[23]|Set-up select bit 0|Select[23] Set-up select bit 0or select[24] Set-up select bit 1to select 1 of the 4 set-ups.<br>Set parameter0-10 Active Set-upto[9] Multi Set-up.|
|[24]|Set-up select bit 1|(Default digital input 32): Same as[23] Set-up select bit 0.|
|[26]|Precise stop inv.|Sends an inverted stop signal when the precise stop function is activated in parameter<br>1-83 Precise Stop Function. Precise stop inverse function is available for terminals 18 or<br>19.|

<span id="page-56"></span>

|**Option**||**Function**|
|---|---|---|
|[27]|Precise start, stop|Use when[0] Precise ramp stopis selected in parameter1-83 Precise Stop Function.<br>Precise start, stop is available for terminals 18 and 19.<br>Precise start ensures that the rotor turning angle from standing still to reference is the<br>same for each start (for same ramp time, same set point). This function is the equivalent<br>to the precise stop where the rotor turning angle from reference to standstill is the same<br>for each stop.<br>When using parameter1-83 Precise Stop Functionoption[1] Cnt stop with resetor[2] Cnt<br>stop w/o reset:<br>The drive needs a precise stop signal before reaching the value of parameter1-84 Precise<br>Stop Counter Value. If this signal is not supplied, the drive does not stop when the value<br>in parameter1-84 Precise Stop Counter Valueis reached.<br>Trigger precise start, stop by a digital input. The function is available for terminals 18 and<br>19.|
|[28]|Catch up|Increases reference value by percentage (relative) set in parameter3-12 Catch up/slow<br>Down Value.|
|[29]|Slow down|Reduces reference value by percentage (relative) set in parameter3-12 Catch up/slow<br>Down Value.|
|[30]|Counter input|Precise stop function in parameter1-83 Precise Stop Functionacts as counter stop or<br>speed compensated counter stop with or without reset. Set the counter value in parame-<br>ter1-84 Precise Stop Counter Value.|
|[31]|Pulse edge triggered|Counts the number of pulse flanks per sample time. This gives a higher resolution at high<br>frequencies, but is not as precise at lower frequencies. Use this pulse principle for en-<br>coders with low resolution (for example 30 PPR).<br>Pulse<br>bb463.10|
|||Sample time<br>e30<br>**Figure 28: Pulse Flanks per Sample Time**|
|[32]|Pulse time-based|Measures the duration between pulse flanks. This gives a higher resolution at lower fre-<br>quencies, but is not as precise at higher frequencies. This principle has a cutoff frequency,<br>which makes it unsuited for encoders with low resolutions (for example 30 PPR) at low<br>speeds.|
|||2.12<br>Speed [RPM]<br>Speed [RPM]|
|||e30bb46|
|||Time [sec]<br>a<br>b<br>Time [sec]|
|||a<br>Low encoder resolution<br>b<br>Standard encoder resolution|
|||Pulse<br>4.11|
|||Timer<br>b46|
|||Time counter<br>Sample time<br>e30b|
|||Read timer:<br>20 timer tides<br>Read timer:<br>20 timer tides<br>Time start<br>**Figure 29: Duration Between Pulse Flanks**|

<span id="page-57"></span>

|**Option**||**Function**|
|---|---|---|
|[34]|Ramp bit 0|Enables a selection between 1 of the 4 ramps available, according to Table<br>26<br>.|
|[35]|Ramp bit 1|Same as_[34] Ramp bit 0_.|

**Table 26: Preset Ramp Bit**

|**Preset ramp bit**|**1**<br>**0**|
|---|---|
|Ramp 1|0<br>0|
|Ramp 2|0<br>1|
|Ramp 3|1<br>0|
|Ramp 4|1<br>1|

**Table 27: 5-10 Digital Inputs - 4**

|**Option**||**Function**|
|---|---|---|
|[40]|Latched precise start|A latched precise start only requires a pulse of 3 ms on terminals 18 or 19. When using<br>for parameter1-83 Precise Stop Function[1] Cnt stop with resetor[2] Cnt stop w/o reset:<br>When the reference is reached, the drive internally enables the precise stop signal. This<br>means that the drive does the precise stop when the counter value of parameter1-84<br>Precise Stop Counter Valueis reached.|
|[41]|Latched precise stop inverse|Sends a latched stop signal when the precise stop function is activated in parameter1-83<br>Precise Stop Function. The latched precise stop inverse function is available for terminals<br>18 or 19.|
|[51]|External interlock|This function makes it possible to give an external fault to the drive. This fault is treated in<br>the same way as an internally generated alarm.|
|[55]|DigiPot increase|Increase signal to the digital potentiometer function described in parametergroup 3-9*<br>Digital Pot. Meter.|
|[56]|DigiPot Decrease|Decrease signal to the digital potentiometer function described in parametergroup 3-9*<br>Digital Pot. Meter.|
|[57]|DigiPot Clear|Clears the digital potentiometer reference described in parametergroup 3-9* Digital Pot.<br>Meter.|
|[60]|Counter A|(Terminal 29 or 33 only). Input for increment counting in the SLC counter.|
|[61]|Counter A|(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.|
|[62]|Reset Counter A|Input for reset of counter A.|
|[63]|Counter B|(Terminal 29 or 33 only). Input for increment counting in the SLC counter.|
|[64]|Counter B|(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.|
|[65]|Reset Counter B|Input for reset of counter B.|
|[70]|Mech. Brake Feedback|Brake feedback for hoisting applications: Set parameter1-01 Motor Control Principleto<br>[3] Flux w/ motor feedback; set parameter1-72 Start Functionto[6] Hoist mech brake Ref.|
|[71]|Mech. Brake Feedback inv.|Inverted brake feedback for hoisting applications.|
|[72]|PID error inverse|When enabled, this option inverts the resulting error from the process PID controller.<br>Available only if parameter1-00 Configuration Modeis set to[6] Surface Winder,[7] Ex-<br>tended PID Speed OL, or[8] Extended PID Speed CL.|

<span id="page-58"></span>

|**Option**||**Function**|
|---|---|---|
|[73]|PID reset I-part|When enabled, this option resets the I-part of the process PID controller. Equivalent to<br>parameter7-40 Process PID I-part Reset. Available only if parameter1-00 Configuration<br>Modeis set to_[6] Surface Winder_,[7] Extended PID Speed OL, or[8] Extended PID Speed CL.|
|[74]|PID enable|Enables the extended process PID controller. Equivalent to parameter7-50 Process PID<br>Extended PID. Available only if parameter1-00 Configuration Modeis set to[7] Extended<br>PID Speed OLor[8] Extended PID Speed CL.|
|[80]|PTC Card 1|All digital inputs can be set to[80] PTC Card 1. However, only 1 digital input must be set<br>to this option.|
|[91]|PROFIdrive OFF2|The functionality is the same as the corresponding control word bit of the PROFIBUS/<br>PROFINET option.|
|[92]|PROFIdrive OFF3|The functionality is the same as the corresponding control word bit of the PROFIBUS/<br>PROFINET option.|
|[94]|Light Load Detection|Light-load detection is a feature for lift application to ensure that the lift runs in the evac-<br>uation direction which requires the least energy (UPS capacity), during an emergency.<br>See parameter30-25 Light Load Delay [s], parameter30-26 Delay Before Measurements,<br>parameter30-27 Light Load Speed [%], parameter30-28 Evacuation Speed [%], and<br>parameter30-29 Ramp Timefor light-load detection configurations.|
|||**NOTICE**<br>Flying start overrules light load detection.|
|[95]|Evacuation|Evacuation Mode is a feature for lift application to enable drives to operate at reduced<br>DC voltage for evacuation of the people if there is power failure. When the feature is acti-<br>vated, under voltage limits and enable voltage limits is reduced so that the drive can be<br>operated with 230 V single-phase UPS-supply.|
|[96]|Mains loss|Select to improve kinetic backup. When the mains voltage goes back to a level that is<br>close to (but still lower than) the detection level, the output speed increases and kinetic<br>backup remains active. To avoid this situation, send a status signal to the drive. When the<br>signal on the digital input is low (0), the drive forcibly turns off the kinetic backup.|
|||**NOTICE**|
|||Only available for pulse inputs at terminals 32/33.|
|[97]|Mains loss inverse|When the signal on the digital input is high (1), the drive forcibly turns off the kinetic<br>backup. For more details, see the description of[96] Mains loss.|
|||**NOTICE**|
|||Only available for pulse inputs at terminals 32/33.|
|[98]|Start edge triggered|Edge-triggered start command. Keeps the start command alive. It can be used for a start<br>push key.|
|[100]|Safe option reset|Resets the safety option. Available only when the safety option is mounted.|

<span id="page-59"></span>

|**Option**||**Function**|
|---|---|---|
|[106]|Set master home|**NOTICE**|
|||This option is available only with IMC software version 48.2X or newer.<br>Sets actual master position to the value of parameter17-88 Master Home Position.|
|[107]|Target Inverse|**NOTICE**|
|||This option is available only with IMC software version 48.3X or newer.<br>Changes the sign of the set target position. For example, if the set target is 1000, the acti-<br>vation of this option changes the value to -1000.|
|[108]|Enable Master Offset|**NOTICE**|
|||This option is available only with IMC software version 48.1X or newer.|
|||Activates the master offset selected in parameter3-26 Master Offsetwhen parameter<br>17-93 Master Offset Selectionhas a selection from[1] Absoluteto[5] Relative Touch Sen-<br>sor.|
|[109]|Enable Vir.Master|**NOTICE**|
|||<br>This option is available only with IMC software version 48.1X or newer.<br>Enable signal for the virtual master function. Only applicable when option[10] Synchro-<br>nizationis selected in parameter1-00 Configuration Mode.|
|[110]|Start homing|**NOTICE**|
|||This option is available only with IMC software version 48.0X or newer.<br>Starts the homing function selected in parameter17-80 Homing Function. Must remain<br>high until homing is done, otherwise homing is aborted.|
|[111]|Activate touch|**NOTICE**|
|||This option is available only with IMC software version 48.0X or newer.|
|||Activates the monitoring of the touch sensor input.|
|[112]|Relative position|**NOTICE**<br>This option is available only with IMC software version 48.0X or newer.|
|||This option selects between absolute and relative positioning. The option is valid for the<br>next positioning command.|

<span id="page-60"></span>

|**Option**||**Function**|
|---|---|---|
|[113]|Enable reference|**NOTICE**|
|||This option is available only with IMC software version 48.0X or newer.|
|||Positioning mode: The drive activates the selected positioning type and target and starts<br>the motion towards the new target. The motion starts either immediately or when active<br>positioning is completed, depending on settings of parameter17-90 Absolute Position<br>Modeand parameter17-91 Relative Position Mode. Synchronization mode: High signal<br>locks the actual follower position to the actual master position. The follower starts and<br>catches up with the master. Low signal stops the synchronization and the follower makes<br>a controlled stop.|
|[114]|Sync. to Pos. Mode|**NOTICE**|
|||This option is available only with IMC software version 48.0X or newer.|
|||Select positioning in synchronization mode.|
|[115]|Home sensor|**NOTICE**<br>This option is available only with IMC software version 48.0X or newer.<br>Normally-open contact for defining the home position. The function is defined in para-<br>meter17-80 Homing Function.|
|[116]|Home sensor inv.|**NOTICE**|
|||This option is available only with IMC software version 48.0X or newer.|
|||Normally-closed contact for defining the home position. The function is defined in para-<br>meter17-80 Homing Function.|
|[117]|Touch sensor|**NOTICE**|
|||This option is available only with IMC software version 48.0X or newer.|
|||Normally-open contact. Serves as a reference for touch probe positioning.|
|[118]|Touch sensor inv.|**NOTICE**|
|||This option is available only with IMC software version 48.0X or newer.|
|||Normally-closed contact. Serves as a reference for touch probe positioning.|
|[119]|Speed mode|**NOTICE**|
|||This option is available only with IMC software version 48.1X or newer.|
|||Select the speed mode when[9] Positioningor[10] Synchronizationis selected in pa-<br>rameter1-00 Configuration Mode. Speed reference is set by reference resource 1 or<br>fieldbus REF1 relative to parameter3-03 Maximum Reference.|

<span id="page-61"></span>

|**Option**||**Function**|
|---|---|---|
|[122]|Position vir. Master|**NOTICE**|
|||This option is available only with IMC software version 48.4X or newer.|
|||Activates position-controlled virtual master when[10] Synchronizationis selected in pa-<br>rameter1-00 Configuration Mode. When the option is selected, the following occurs:<br>l<br>Target position is set by Fieldbus Pos Ref or preset target is as defined in parameter<br>3-20 Preset Target.<br>l<br>Speed is set relative to parameter3-27 Virtual Master Max Refby the source selected<br>in parameter3-15 Reference Resource 1or fieldbus REF1.<br>l<br>Acceleration and deceleration are set as defined in parameter group3-6* Ramp 3.|
|[123]|Master marker|**NOTICE**|
|||This option is available only with IMC software version 48.4X or newer.|
|||Normally-open contact. Serves as input for master marker signal during marker synchro-<br>nization based on the option selected in parameter3-33 Sync. Mode & Start Behavior.|
|[124]|Master marker inv.|**NOTICE**|
|||This option is available only with IMC software version 48.4X or newer.|
|||Normally-closed contact. Activates master marker signal for marker synchronization<br>based on the option selected in parameter3-33 Sync. Mode & Start Behavior.|
|[125]|Follower marker|**NOTICE**|
|||This option is available only with IMC software version 48.4X or newer.|
|||Normally-open contact. Serves as input for follower marker signal during marker<br>synchronization based on the option selected in parameter3-33 Sync. Mode & Start<br>Behavior.|
|[126]|Follower marker inv.|**NOTICE**|
|||This option is available only with IMC software version 48.4X or newer.|
|||Normally-closed contact. Serves as input for follower marker signal during marker<br>synchronization based on the option selected in parameter3-33 Sync. Mode & Start<br>Behavior.|
|[231]|Power limit mot.|Serves as input to activate the power limit function in the motor mode. See parameter<br>group4-8* Power Limit.|
|[232]|Power limit gen.|Serves as input to activate the power limit function in the generating mode. See parame-<br>ter group4-8* Power Limit.|
|[233]|Power limit both|Serves as input to activate the power limit function in both the motor and the generating<br>mode. See parameter group4-8* Power Limit.|
|[234]|Light load + evacuation|Serves as input to activate the power limit function in both the motor and the generating<br>mode. See parameter group4-8* Power Limit.|

<span id="page-62"></span>

**Table 28: 5-12 Terminal 27 Digital Input**

|**Option**||**Function**|
|---|---|---|
|Functions are described in|parameter group5-1* Digital Inputs.||
|[0]|No operation||
|[1]|Reset||
|[2]|Coast inverse||
|[3]|Coast and reset inv.||
|[4]|Quick stop inverse||
|[5]|DC-brake inverse||
|[6]|Stop inverse||
|[8]|Start||
|[9]|Latched start||
|[10]|Reversing||
|[11]|Start reversing||
|[12]|Enable start forward||
|[13]|Enable start reverse||
|[14]|Jog||
|[15]|Preset reference on||
|[16]|Preset ref bit 0||
|[17]|Preset ref bit 1||
|[18]|Preset ref 2||
|[19]|Freeze reference||
|[20]|Freeze output||
|[21]|Speed up||
|[22]|Speed down||
|[23]|Set-up select bit 0||
|[24]|Set-up select bit 1||
|[28]|Catch up||
|[29]|Slow down||
|[34]|Ramp bit 0||
|[35]|Ramp bit 1||
|[44]|Restart drive||
|[51]|External interlock||
|[55]|DigitPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[58]|DigiPot Hoist||
|[62]|Reset Counter A||

<span id="page-63"></span>

|**Option**||**Function**|
|---|---|---|
|[65]|Reset Counter B||
|[70]|Mech. brake feedb.||
|[71]|Mech. brake feedb. inv.||
|[72]|PID error inverse||
|[73]|PID reset I part||
|[74]|PID enable||
|[75]|MCO specific||
|[78]|Reset main. word||
|[80]|PTC card 1||
|[91]|PROFIdrive OFF2||
|[92]|PROFIdrive OFF3||
|[94]|Light load detection||
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[98]|Start edge triggered||
|[100]|Safe option reset||
|[107]|Target inverse||
|[108]|Enable master offset||
|[109]|Start virtual master||
|[110]|Start homing||
|[111]|Activate touch||
|[112]|Relative position||
|[113]|Enable reference||
|[114]|Sync. to pos. mode||
|[115]|Home sensor||
|[116]|Home sensor inv.||
|[117]|Touch sensor||
|[118]|Touch sensor inv.||
|[119]|Speed mode||
|[231]|Power limit mot.||
|[232]|Power limit gen.||
|[233]|Power limit both||

<span id="page-64"></span>

**Table 29: 5-13 Terminal 29 Digital Input**

**Option Function** Select the function from the available digital input range and the additional options [60] Counter A, [61] Counter A, [63] Counter B, and [64] Counter B. Counters are used in smart logic control functions.

|This parameter is not|**NOTICE**<br>available for FC 301.|
|---|---|
|Functions are described in parameter group5-1* Digital Inputs.||
|[0]|No operation|
|[1]|Reset|
|[2]|Coast inverse|
|[3]|Coast and reset inv.|
|[4]|Quick stop inverse|
|[5]|DC-brake inverse|
|[6]|Stop inverse|
|[8]|Start|
|[9]|Latched start|
|[10]|Reversing|
|[11]|Start reversing|
|[12]|Enable start forward|
|[13]|Enable start reverse|
|[14]|Jog|
|[15]|Preset reference on|
|[16]|Preset ref bit 0|
|[17]|Preset ref bit 1|
|[18]|Preset ref bit 2|
|[19]|Freeze reference|
|[20]|Freeze output|
|[21]|Speed up|
|[22]|Speed down|
|[23]|Set-up select bit 0|
|[24]|Set-up select bit 1|
|[28]|Catch up|
|[29]|Slow down|
|[30]|Counter input|
|[31]|Pulse edge triggered|
|[32]|Pulse time based|
|[34]|Ramp bit 0|
|[35]|Ramp bit 1|

<span id="page-65"></span>

|**Option**||**Function**|
|---|---|---|
|[44]|Restart drive||
|[51]|External interlock||
|[55]|DigiPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[58]|DigiPot hoist||
|[60]|Counter A (up)||
|[61]|Counter A (down)||
|[62]|Reset Counter A||
|[63]|Counter B (up)||
|[64]|Counter B (down)||
|[65]|Reset Counter B||
|[70]|Merch. brake feedb.||
|[71]|Mech. brake feedb. inv.||
|[72]|PID error inverse||
|[73]|PID reset I-part||
|[74]|PID enable||
|[75]|MCO specific||
|[78]|Reset main. word||
|[80]|PTC card 1||
|[91]|PROFIdrive OFF2||
|[92]|PROFIdrive OFF3||
|[94]|Light load detection||
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[98]|Start edge triggered||
|[100]|Safe option reset||
|[107]|Target inverse||
|[108]|Enable master offset||
|[109]|Start virtual master||
|[110]|Start homing||
|[111]|Activate touch||
|[112]|Relative position||
|[113]|Enable reference||
|[114]|Sync. to Pos. mode||
|[115]|Home sensor||

<span id="page-66"></span>

|**Option**||**Function**|
|---|---|---|
|[116]|Home sensor inv.||
|[117]|Touch sensor||
|[118]|Touch sensor inv.||
|[119]|Speed mode||
|[231]|Power limit mot.||
|[232]|Power limit gen.||
|[233]|Power limit both||

### 6.1.4 Parameter Group 5-3* Digital Outputs

##### 5-30 Terminal 27 Digital Output

This manual only shows the option relevant for the VLT® Advanced Harmonic Filter  AHF 005/AHF 010. Refer to the _Frequency Converter Programming Guide_ for the complete list of options in this parameter.

**Table 30: 5-30 Terminal 27 Digital Output**

|**Option:**||**Function:**|
|---|---|---|
|[188]|AHF Capacitor Connect|This function is not suitable when multiple frequency converters are connected to a sin-<br>gle filter.|
|||The capacitors are turned on at 20% (hysteresis of 50% gives an interval of 10–30%). The<br>capacitors are disconnected below 10%. The of delay is 10 s and restarts if the nominal<br>power goes above 10% during the delay.|
|||Parameter5-80 AHF Cap Reconnect Delayis used to guarantee a minimum off-time for<br>the capacitors.|

##### 5-40 Function Relay

This manual only shows the option relevant for the VLT® Advanced Harmonic Filter  AHF 005/AHF 010. Refer to the frequency converter programming guide for the complete list of options in this parameter.

**Table 31: 5-40 Function Relay**

|**Option:**||**Function:**|
|---|---|---|
|[188]|AHF Capacitor Connect|This function is not suitable when multiple frequency converters are connected to a sin-<br>gle filter.|
|||The capacitors are turned on at 20% (hysteresis of 50% gives an interval of 10–30%). The<br>capacitors are disconnected below 10%. The off delay is 10 s and restarts if the nominal<br>power goes above 10% during the delay.|
|||Parameter5-80 AHF Cap Reconnect Delayis used to guarantee a minimum off-time for<br>the capacitors.|

##### 5-80 AHF Cap Reconnect Delay

**Table 32: 5-80 AHF Cap Reconnect Delay**

|**Range:**||**Function:**|
|---|---|---|
|25 s*|[1–120 s]|Guarantees a minimum off-time for the capacitors. The timer starts once the AHF capac-|
|||itor disconnects and has to expire before the output is allowed to be on again. It only|
|||turns on again if the frequency converter power is 20–30%.|

<span id="page-67"></span>

### 6.1.5 DC-link Compensation Disabling

**NOTICE**

To prevent resonances in the DC link, disable the dynamic DC-link compensation by setting parameter 14-51 DC-link Compensation to [0] Off.

The FC series drives include a feature which ensures that the output voltage is independent of any voltage fluctuation in the DC link, for example, caused by fast fluctuation in the mains supply voltage. Sometimes, this dynamic compensation can produce resonances in the DC link and should then be disabled. Typical cases are where the VLT® Advanced Harmonic Filter AHF 005/AHF 010 is used on supply grids with high short-circuit ratio. Fluctuations can often be recognized by increased acoustic noise and, in extreme cases, by unintended tripping.

##### Parameter 14-51 DC-Link Compensation

**Table 33: 14-51 DC-Link Compensation**

|**Option:**||**Function:**|
|---|---|---|
|||The rectified AC-DC voltage in the frequency converter's DC link is associated with volt-<br>age ripples.<br>These ripples can increase in magnitude with increased load.<br>These ripples are undesirable because they can generate current and torque ripples. A<br>compensation method is used to reduce these voltage ripples in the DC link. In general,<br>DC-link compensation is recommended for most applications, but pay attention when<br>operating in field weakening as it can generate speed oscillations at the motor shaft. In<br>field weakening, turn off DC-link compensation.|
|[0]|Off|Disables DC-link compensation.|
|[1]|On|Enables DC-link compensation.|

<span id="page-68"></span>
