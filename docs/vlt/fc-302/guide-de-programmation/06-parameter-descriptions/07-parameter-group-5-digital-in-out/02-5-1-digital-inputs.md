# 6.7.2 5-1* Digital Inputs

NOTE: The following parameter is only available in FC 302:

l Parameter 5-13 Terminal 29 Digital Input

The digital inputs are used for selecting various functions in the drive. Refer to Table 24 for functions which can be assigned to digital inputs.

<span id="page-199"></span>

Functions in function group 1 have higher priority than functions in function group 2.

**Table 23: Function Groups**

|**Group**|**Functions**|
|---|---|
|1|Reset, coast stop, reset and coast stop, quick stop, DC brake, stop,<br>and the [_Off_] key.|
|2|Start, latched start, reversing, start reversing, jog, and freeze out-|
||put.|

**Table 24: Digital Input Functions and Terminals**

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
|Precise stop inverse|[26]|Terminal 18, 19|
|Precise start, stop|[27]|Terminal 18, 19|
|Catch up|[28]|All|
|Slow down|[29]|All|
|Counter input|[30]|Terminal 29, 33|

<span id="page-200"></span>

**Table 24: Digital Input Functions and Terminals -** (continued)

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
|Pulse input edge triggered|[31]|Terminal 29, 33|
|Pulse input time based|[32]|Terminal 29, 33|
|Ramp bit 0|[34]|All|
|Ramp bit 1|[35]|All|
|Emergency mode|[37]|All|
|Latched precise start|[40]|Terminal 18, 19|
|Latched precise stop inverse|[41]|Terminal 18, 19|
|Restart drive|[44]|All|
|External interlock|[51]|–|
|DigiPot increase|[55]|All|
|DigitPot decrease|[56]|All|
|DigiPot clear|[57]|All|
|DigiPot hoist|[58]|All|
|Counter A (up)|[60]|Terminal 29, 33|
|Counter A (down)|[61]|Terminal 29, 33|
|Reset counter A|[62]|All|
|Counter B (up)|[63]|Terminal 29, 33|
|Counter B (down)|[64]|Terminal 29, 33|
|Reset counter B|[65]|All|
|Timed actions disabled|[68]|All|
|Mech. brake feedb.|[70]|All|
|Mech. brake feedb. inv.|[71]|All|
|PID error inv.|[72]|All|
|PID reset I-part|[73]|All|
|PID enable|[74]|All|
|MCO specific|[75]|All|
|Reset maint. word|[78]||
|PTC card 1|[80]|All|
|PROFIdrive OFF2|[91]|All|
|PROFIdrive OFF3|[92]|All|
|Light-load detection|[94]|All|
|Evacuation|[95]|All|
|Mains loss|[96]|Terminal 32, 33|
|Mains loss inverse|[97]|Terminal 32, 33|
|Start edge triggered|[98]|All|
|Safety option reset|[100]||

<span id="page-201"></span>

**Table 24: Digital Input Functions and Terminals -** (continued)

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
|Activate CAM cycles|[102]||
|Act. CAM cycles inv.|[103]||
|Active CAM table|[104]||
|Set vir. mas. pos. to actual|[105]||
|Set master home|[106]||
|Target inverse|[107]||
|Enable master offset|[108]|All|
|Start virtual master|[109]|All|
|Start homing|[110]|All|
|Activate touch|[111]|All|
|Relative position|[112]|All|
|Enable reference|[113]|All|
|Sync. to pos. mode|[114]|All|
|Home sensor|[115]|All|
|Home sensor inverse|[116]|All|
|Touch sensor|[117]|All|
|Touch sensor inverse|[118]|All|
|Speed mode|[119]|All|
|Position vir. master|[122]||
|Master marker|[123]||
|Master marker inv.|[124]||
|Follower marker|[125]||
|Follower marker inv.|[126]||
|Dir. home sensor|[127]|All|
|Dir. home sen. inv.|[128]|All|
|Constant OFF actions|[129]||
|Constant ON actions|[130]||
|Emcy mode ref bit 0|[190]|All|
|Emcy mode ref bit 1|[191]|All|
|Emcy mode ref bit 2|[192]|All|
|Test emcy mode|[195]|All|
|Reset emcy mode|[196]|All|
|Power limit mot.|[231]|All|
|Power limit gen.|[232]|All|
|Power limit both|[233]|All|
|Light load + evacuation|[234]|All|

<span id="page-202"></span>

VLT® AutomationDrive FC 301/FC 302 standard terminals are 18, 19, 27, 29, 32, and 33. VLT® General Purpose I/O MCB 101 terminals are X30/2, X30/3, and X30/4. In FC 302, terminal 29 also functions as an output.

Functions dedicated to only 1 digital input are stated in the associated parameter.

All digital inputs can be programmed to these functions:

**Table 25: Digital Inputs, Function Descriptions - 1**

|**Option**||**Function**|
|---|---|---|
|[0]|No operation|No reaction to signals transmitted to the terminal.|
|[1]|Reset|Resets the drive after a trip/alarm. Not all alarms can be reset.|
|[2]|Coast inverse|(Default digital input 27): Coast stop, inverted input (NC). The<br>drive leaves the motor in free mode. Logic 0⇒coast stop.|
|[3]|Coast and reset inverse|Reset and coast stop inverted input (NC). Leaves the motor in free<br>mode and resets the drive. Logic 0⇒coast stop and reset.|
|[4]|Quick stop inverse|Inverted input (NC). Generates a stop in accordance with quick<br>stop ramp time set in parameter3-81 Quick Stop Ramp Time.<br>When the motor stops, the shaft is in free mode. Logic 0⇒quick<br>stop.|
|[5]|DC brake inverse|Inverted input for DC brake (NC). Stops motor by energizing it<br>with a DC current for a certain time period. See parameter2-01<br>DC Brake Currentto parameter2-03 DC Brake Cut In Speed [RPM].<br>The function is only active when the value in parameter2-02 DC<br>Braking Timeis different from 0. Logic 0⇒DC brake.|
|[6]|Stop inverse|Stop inverted function. Generates a stop function when the se-<br>lected terminal goes from logical level 1 to logical level 0.<br>The stop is performed according to the selected ramp time:<br>l<br>Parameter3-42 Ramp 1 Ramp Down Time,<br>l<br>Parameter3-52 Ramp 2 Ramp Down Time,<br>l<br>Parameter3-62 Ramp 3 Ramp down Time, and<br>l<br>Parameter3-72 Ramp 4 Ramp Down Time.|
|||NOTE:When the drive is at the torque limit and has received a<br>stop command, it may not stop by itself. To ensure that the drive stops,<br>configure a digital output to[27] Torque limit and stop. Connect this<br>digital output to a digital input that is configured as coast.|
|[8]|Start|(Default digital input 18): Select start for a start/stop command.<br>Logic 1 = start, logic 0⇒stop.|
|[9]|Latched start|If a pulse is applied for minimum 2 ms, the motor starts. The motor<br>stops when stop inverse is activated, or a reset command (via DI,<br>bus, or LCP) is given.|
|[10]|Reversing|(Default digital input 19): Change the direction of motor shaft ro-<br>tation. Select logic 1 to reverse. The reversing signal only changes<br>the direction of rotation. It does not activate the start function.<br>Select both directions in parameter4-10 Motor Speed Direction.<br>The function is not active in process closed loop.|
|[11]|Start reversing|Used for start/stop and for reversing on the same wire. Signals on<br>start are not allowed at the same time.|

<span id="page-203"></span>

|**Option**||**Function**|
|---|---|---|
|[12]|Enable start forward|Disengages the counterclockwise movement and allows clockwise<br>direction.|
|[13]|Enable start reverse|Disengages the clockwise movement and allows counterclockwise<br>direction.|
|[14]|Jog|(Default digital input 29): Activate jog speed. See parameter3-11<br>Jog Speed [Hz].|
|[15]|Preset reference on|Shifts between external reference and preset reference. It is as-<br>sumed that[1] External/presethas been selected in parameter<br>3-04 Reference Function. Logic 0 = external reference active; logic<br>1 = 1 of the 8 preset references is active.|
|[16]|Preset ref bit 0|Preset reference bit 0, 1, and 2 enable a choice between 1 of the 8<br>preset references according toTable<br>26<br>.|
|[17]|Preset ref bit 1|Same as[16] Preset ref bit 0.|
|[18]|Preset ref bit 2|Same as[16] Preset ref bit 0.|

**Table 26: Preset Reference Bit**

|**Preset ref. bit**|**2**|**1**|**0**|
|---|---|---|---|
|Preset ref. 0|0|0|0|
|Preset ref. 1|0|0|1|
|Preset ref. 2|0|1|0|
|Preset ref. 3|0|1|1|
|Preset ref. 4|1|0|0|
|Preset ref. 5|1|0|1|
|Preset ref. 6|1|1|0|
|Preset ref. 7|1|1|1|

<span id="page-204"></span>

**Table 27: Digital Inputs, Function Descriptions - 2**

|**Option**||**Function**|
|---|---|---|
|[19]|Freeze ref|Freezes the actual reference, which is now the point of en-<br>able/condition to be used for[21] Speed upand[22] Speed down.<br>If speed up/speed down is used, the speed change always follows<br>ramp 2 (parameter3-51 Ramp 2 Ramp Up Timeand parameter<br>3-52 Ramp 2 Ramp Down Time) in the range 0–parameter3-03<br>Maximum Reference.|
|[20]|Freeze output|Freezes the actual motor frequency (Hz), which is now the point<br>of enable/condition to be used for[21] Speed upand[22] Speed<br>down. If speed up/speed down is used, the speed change always<br>follows ramp 2 (parameter3-51 Ramp 2 Ramp Up Timeand para-<br>meter3-52 Ramp 2 Ramp Down Time) in the range 0–parameter<br>1-23 Motor Frequency.|
|||NOTE:When freeze output is active, the drive cannot be stopped<br>via a low[8] Start signal. Stop the drive via a terminal programmed for<br>[2] Coasting inverseor[3] Coast and reset inverse.|
|[21]|Speed up|Select[21] Speedup and[22] Speed downfor digital control of the<br>up/down speed (motor potentiometer). Activate this function by<br>selecting either[19] Freeze refor[20] Freeze output. When speed<br>up/speed down is activated for less than 400 ms, the resulting ref-<br>erence is increased/decreased by 0.1%. If speed up/speed down<br>is activated for more than 400 ms, the resulting reference follows<br>the setting in ramping up/down parameters 3- x1/3-x2.|

**Table 28: Shut Down/Catch Up**

||**Shut down**|**Catch up**|
|---|---|---|
|Unchanged speed|0|0|
|Reduced by %-value|1|0|
|Increased by %-value|0|1|
|Reduced by %-value|1|1|

**Table 29: Digital Inputs, Function Descriptions - 3**

|**Option**||**Function**|
|---|---|---|
|[22]|Speed down|Same as[21] Speed up.|
|[23]|Set-up select bit 0|Select[23] Set-up select bit 0or select[24] Set-up select bit 1to<br>select 1 of the 4 set-ups. Set parameter0-10 Active Set-upto[9]<br>Multi Set-up.|
|[24]|Set-up select bit 1|(Default digital input 32): Same as[23] Set-up select bit 0.|
|[26]|Precise stop inv.|Sends an inverted stop signal when the precise stop function is<br>activated in parameter1-83 Precise Stop Function. Precise stop<br>inverse function is available for terminals 18 or 19.|

<span id="page-205"></span>

|**Option**||**Function**|
|---|---|---|
|[27]|Precise start, stop|Use when_[0] Precise ramp stop_is selected in parameter_1-83 Pre-_<br>_cise Stop Function_. Precise start, stop is available for terminals 18<br>and 19. Precise start ensures that the rotor turning angle from<br>standing still to reference is the same for each start (for same ramp<br>time, same setpoint). This function is the equivalent to the precise<br>stop where the rotor turning angle from reference to standstill is<br>the same for each stop. When using parameter1-83 Precise Stop<br>Functionoption[1] Cnt stop with resetor[2] Cnt stop w/o reset:<br>The drive needs a precise stop signal before reaching the value<br>of parameter1-84 Precise Stop Counter Value. If this signal is not<br>supplied, the drive does not stop when the value in parameter<br>1-84 Precise Stop Counter Valueis reached. Trigger precise start,<br>stop by a digital input. The function is available for terminals 18<br>and 19.|
|[28]|Catch up|Increases reference value by percentage (relative) set in parameter<br>3-12 Catch up/slow Down Value.|
|[29]|Slow down|Reduces reference value by percentage (relative) set in parameter<br>3-12 Catch up/slow Down Value.|
|[30]|Counter input|Precise stop function in parameter1-83 Precise Stop Functionacts<br>as counter stop or speed-compensated counter stop with or with-<br>out reset. Set the counter value in parameter1-84 Precise Stop<br>Counter Value.|
|[31]|Pulse edge triggered|Counts the number of pulse flanks per sample time. This gives a<br>higher resolution at high frequencies, but is not as precise at lower<br>frequencies. Use this pulse principle for encoders with low resolu-<br>tion (for example 30 PPR).|
|||Pulse<br>Sample time<br>e30bb463.10<br>**Figure 65: Pulse Flanks per Sample Time**|
|[32]|Pulse time-based|Measures the duration between pulse flanks. This gives a higher<br>resolution at lower frequencies, but is not as precise at higher fre-<br>quencies. This principle has a cutoff frequency, which makes it un-<br>suited for encoders with low resolutions (for example 30 PPR) at<br>low speeds.|
|||2.12<br>Speed [RPM]<br>Speed [RPM]|
|||e30bb46|
|||Time [sec]<br>a<br>b<br>Time [sec]|
|||Time counter<br>Sample time<br>Timer<br>Pulse<br>e30bb464.11|
|||Read timer:<br>20 timer tides<br>Read timer:<br>20 timer tides<br>Time start<br>**Figure 66: Duration Between Pulse Flanks**|

![](../../_img/p0205-03.png){width=720px}

<span id="page-206"></span>

|**Option**||**Function**|
|---|---|---|
|[34]|Ramp bit 0|Enables a selection between 1 of the 4 ramps available, according|
|||toTable<br>30<br>.|
|[35]|Ramp bit 1|Same as[34] Ramp bit 0.|

**Table 30: Preset Ramp Bit**

|**Preset ramp bit**|**1**|**0**|
|---|---|---|
|Ramp 1|0|0|
|Ramp 2|0|1|
|Ramp 3|1|0|
|Ramp 4|1|1|

**Table 31: Digital Inputs, Function Descriptions - 4**

|**Option**||**Function**|
|---|---|---|
|[37]|Emergency mode|A signal applied puts the drive into emergency mode and the pre-<br>set ref bits 0–2 define the operation mode of emergency mode<br>where all other commands are disregarded. See parameter group<br>24-0* Emergency Modeand parameter group24-2* Emergency<br>Mode 2.|
|[40]|Latched precise start|A latched precise start only requires a pulse of 3 ms on terminals<br>18 or 19. When using for parameter1-83 Precise Stop Function[1]<br>Cnt stop with resetor[2] Cnt stop w/o reset: When the reference<br>is reached, the drive internally enables the precise stop signal.<br>This means that the drive does the precise stop when the counter<br>value of parameter1-84 Precise Stop Counter Valueis reached.|
|[41]|Latched precise stop inverse|Sends a latched stop signal when the precise stop function is acti-<br>vated in parameter1-83 Precise Stop Function. The latched precise<br>stop inverse function is available for terminals 18 or 19.|
|[44]|Restart drive||
|[51]|External interlock|This function makes it possible to give an external fault to the<br>drive. This fault is treated in the same way as an internally gener-<br>ated alarm.|
|[55]|DigiPot increase|Increase signal to the digital potentiometer function described in<br>parameter group3-9* Digital Pot. Meter.|
|[56]|DigiPot Decrease|Decrease signal to the digital potentiometer function described in<br>parameter group3-9* Digital Pot. Meter.|
|[57]|DigiPot Clear|Clears the digital potentiometer reference described in parameter<br>group3-9* Digital Pot. Meter.|
|[58]|DigiPot hoist||
|[60]|Counter A (up)|(Terminal 29 or 33 only). Input for increment counting in the SLC<br>counter.|
|[61]|Counter A (down)|(Terminal 29 or 33 only). Input for decrement counting in the SLC<br>counter.|

<span id="page-207"></span>

|**Option**||**Function**|
|---|---|---|
|[62]|Reset Counter A|Input for reset of counter A.|
|[63]|Counter B (up)|(Terminal 29 or 33 only). Input for increment counting in the SLC<br>counter.|
|[64]|Counter B (down)|(Terminal 29 or 33 only). Input for decrement counting in the SLC<br>counter.|
|[65]|Reset Counter B|Input for reset of counter B.|
|[68]|Timed actions disabled||
|[70]|Mech. Brake Feedback|Brake feedback for hoisting applications: Set parameter1-01<br>Motor Control Principleto[3] Flux w/ motor feedback; set parame-<br>ter1-72 Start Functionto[6] Hoist mech brake Ref.|
|[71]|Mech. Brake Feedback inv.|Inverted brake feedback for hoisting applications.|
|[72]|PID error inverse|When enabled, this option inverts the resulting error from<br>the process PID controller. Available only if parameter1-00<br>Configuration Modeis set to[6] Surface Winder,[7] Extended PID<br>Speed OL, or[8] Extended PID Speed CL.|
|[73]|PID reset I-part|When enabled, this option resets the I-part of the process PID<br>controller. Equivalent to parameter7-40 Process PID I-part Reset.<br>Available only if parameter1-00 Configuration Modeis set to[6]<br>Surface Winder,[7] Extended PID Speed OL, or[8] Extended PID<br>Speed CL.|
|[74]|PID enable|Enables the extended process PID controller. Equivalent to para-<br>meter7-50 Process PID Extended PID. Available only if parameter<br>1-00 Configuration Modeis set to[7] Extended PID Speed OLor[8]<br>Extended PID Speed CL.|
|[75]|MCO specific||
|[78]|Reset main. word|Resets all data in parameter16-96 Maintenance Wordto 0.|
|[80]|PTC Card 1|All digital inputs can be set to[80] PTC Card 1. However, only 1<br>digital input must be set to this option.|
|[91]|PROFIdrive OFF2|The functionality is the same as the corresponding control word<br>bit of the PROFIBUS/PROFINET option.|
|[92]|PROFIdrive OFF3|The functionality is the same as the corresponding control word<br>bit of the PROFIBUS/PROFINET option.|
|[94]|Light Load Detection|Light-load detection is a feature for lift application to ensure<br>that the lift runs in the evacuation direction which requires the<br>least energy (UPS capacity), during an emergency. See parame-<br>ter30-25 Light Load Delay [s], parameter30-26 Delay Before<br>Measurements, parameter30-27 Light Load Speed [%], parameter<br>30-28 Evacuation Speed [%], and parameter30-29 Ramp Timefor<br>light-load detection configurations.|
|||NOTE:Flying start overrules light load detection.|

<span id="page-208"></span>

|**Option**||**Function**|
|---|---|---|
|[95]|Evacuation|Evacuation Mode is a feature for lift application to enable drives to<br>operate at reduced DC voltage for evacuation of people if there is<br>power failure. When the feature is activated, undervoltage limits<br>and enable voltage limits are reduced so that the drive can be op-<br>erated with 230  V single-phase UPS-supply.|
|[96]|Mains loss|Select to improve kinetic back-up. When the mains voltage goes<br>back to a level that is close to (but still lower than) the detection<br>level, the output speed increases and kinetic back-up remains ac-<br>tive. To avoid this situation, send a status signal to the drive. When<br>the signal on the digital input is low (0), the drive forcibly turns off<br>the kinetic back-up.|
|||NOTE:Only available for pulse inputs at terminals 32/33.|
|[97]|Mains loss inverse|When the signal on the digital input is high (1), the drive forcibly<br>turns off the kinetic backup. For more details, see the description<br>of[96] Mains loss.|
|||NOTE:Only available for pulse inputs at terminals 32/33.|
|[98]|Start edge triggered|Edge-triggered start command. Keeps the start command alive. It<br>can be used for a start push key.|
|[100]|Safety option reset|Resets the safety option. Available only when the safety option is<br>mounted.|
|[102]|Activate CAM Cycles|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.<br>Normally-open contact for activating the number of CAM cycles<br>set in parameter17-97 Number of CAM Cycles.|
|[103]|Act. CAM cycles inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.<br>Normally-closed contact for activating the number of CAM cycles<br>set in parameter17-97 Number of CAM Cycles.|
|[104]|Activate CAM table|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.<br>Signal for activation of new CAM table while running with bump-<br>less transfer.|
|[105]|Set vir. mas. pos. to actual|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.<br>Signal for setting virtual master position = actual follower posi-<br>tion. This is needed for setting the correct starting position for po-<br>sition-controlled virtual master ensuring that the virtual master<br>position is aligned with the physical position of the follower.|

<span id="page-209"></span>

|**Option**||**Function**|
|---|---|---|
|[106]|Set master home|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.<br>Sets the actual master position to the value of parameter17-88<br>Master Home Position.|
|[107]|Target inverse|NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.<br>Changes the sign of the set target position. For example, if the set<br>target is 1000, the activation of this option changes the value to<br>-1000.|
|[108]|Enable master offset|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Activates the master offset selected in parameter3-26 Master<br>Offsetwhen parameter17-93 Master Offset Selectionhas a<br>selection from[1] Absoluteto[5] Relative Touch Sensor.|
|[109]|Enable. vir.master|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.<br>Enables signal for the virtual master function. Only applicable<br>when option[10] Synchronizationis selected in parameter1-00<br>Configuration Mode.|
|[110]|Start homing|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Starts the homing function selected in parameter17-80 Homing<br>Function. Must remain high until homing is done, otherwise<br>homing is aborted.|
|[111]|Activate touch|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Activates monitoring of the touch sensor input.|
|[112]|Relative position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>This option selects between absolute and relative positioning. The<br>option is valid for the next positioning command.|

<span id="page-210"></span>

|**Option**||**Function**|
|---|---|---|
|[113]|Enable reference||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Positioning mode: The drive activates the selected positioning<br>type and target, and starts the motion towards the new target.<br>The motion starts either immediately or when active position-<br>ing is completed, depending on the settings of parameter17-90<br>Absolute Position Modeand parameter17-91 Relative Position<br>Mode.<br>Synchronization mode: High signal locks the actual follower posi-<br>tion to the actual master position. The follower starts and catches<br>up with the master. Low signal stops the synchronization and the<br>follower makes a controlled stop.|
|[114]|Sync. to pos. mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Select positioning in synchronization mode.|
|[115]|Home sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Normally-open contact for defining the home position. The func-<br>tion is defined in parameter17-80 Homing Function.|
|[116]|Home sensor inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Normally-closed contact for defining the home position. The func-<br>tion is defined in parameter17-80 Homing Function.|
|[117]|Touch sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Normally-open contact. Serves as a reference for touch probe po-<br>sitioning.|
|[118]|Touch sensor inv|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Normally-closed contact. Serves as a reference for touch probe po-<br>sitioning.|
|[119]|Speed mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.<br>Select the speed mode when[9] Positioningor[10] Synchroniza-<br>tionis selected in parameter1-00 Configuration Mode. Speed<br>reference is set by reference resource 1 or fieldbus REF1 relative to<br>parameter3-03 Maximum Reference.|

<span id="page-211"></span>

|**Option**||**Function**|
|---|---|---|
|[122]|Position vir. master|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.<br>Activates position-controlled virtual master when[10] Synchro-<br>nizationis selected in parameter1-00 Configuration Mode. When<br>the option is selected, the following occurs:<br>l<br>Target position is set by Fieldbus Pos. Ref. or preset target is as<br>defined in parameter3-20 Preset Target.<br>l<br>Speed is set relative to parameter3-27 Virtual Master Max Ref<br>by the source selected in parameter3-15 Reference Resource 1<br>or fieldbus REF1.<br>l<br>Acceleration and deceleration are set as defined in parameter<br>group3-6* Ramp 3.|
|[123]|Master marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.<br>Normally-open contact. Serves as input for master marker signal<br>during marker synchronization based on the option selected in<br>parameter3-33 Sync. Mode & Start behavior.|
|[124]|Master marker inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.<br>Normally-closed contact. Activates master marker signal for<br>marker synchronization based on the option selected in parame-<br>ter3-33 Sync. Mode & Start Behavior.|
|[125]|Follower marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.<br>Normally-open contact. Serves as input for follower marker signal<br>during marker synchronization based on the option selected in<br>parameter3-33 Sync. Mode & Start Behavior.|
|[126]|Follow marker inv|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.<br>Normally-closed contact. Serves as input for follower marker sig-<br>nal during marker synchronization based on the option selected<br>in parameter3-33 Sync. Mode & Start Behavior.|
|[127]|Dir. home sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|||Normally open contact for defining the home position at the same<br>edge of the sensor signal independent of running direction. Only<br>for the 2 homing types[2] Home Syncand[9] Direction with Sen-<br>sor.|

<span id="page-212"></span>

|**Option**||**Function**|
|---|---|---|
|[128]|Dir. home sen. inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.<br>Normally closed contact for defining the home position at the<br>same edge of the sensor signal independent of running direction.<br>Only for the 2 homing types[2] Home Syncand[9] Direction with<br>Sensor.|
|[129]|Constant OFF actions||
|[130]|Constant ON actions||
|[190]|Emcy mode ref bit 0|Enables a choice between 1 of the 8 preset reference according to<br>Table<br>26<br>.|
|[191]|Emcy mode ref bit 1|Enables a choice between 1 of the 8 preset reference according to<br>Table<br>26<br>.|
|[192]|Emcy mode ref bit 2|Enables a choice between 1 of the 8 preset reference according to<br>Table<br>26<br>.|
|[195]|Test emcy mode|Activation of emergency mode via parameter24-09 Emergency<br>Mode Alarm Handling, option[2] Trip all alarms/testwith stop<br>on all alarms and in normal operation mode. The test timer is<br>set in parameter24-42 Timeout for Emergency Mode Test, and<br>countdown starts when the test signal is active.|
|[196]|Reset emcy mode|When operating in emergency mode with impulse signals (pa-<br>rameter24-43 Emergency Mode Signal Operation, option[2] Im-<br>pulse, set-reset) the reset signal stops the emergency mode opera-<br>tion.|
|[231]|Power limit mot.|NOTE:This option is only available in FC 302.<br>Serves as input to activate the power limit function in the motor<br>mode. See parameter group4-8* Power Limit.|
|[232]|Power limit gen.|NOTE:This option is only available in FC 302.<br>Serves as input to activate the power limit function in the generat-<br>ing mode. See parameter group4-8* Power Limit.|
|[233]|Power limit both|NOTE:This option is only available in FC 302.<br>Serves as input to activate the power limit function in both the<br>motor and the generating mode. See parameter group4-8* Power<br>Limit.|
|[234]|Light load + evacuation|NOTE:This option is only available in FC 302.<br>Use this option to activate both light-load detection and evacua-<br>tion.|

<span id="page-213"></span>

## 5-10 Terminal 18 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function from the available digital input range and the additional options [60] Counter A (up), [61] Counter A (down), [63] Counter B (up), and [64] Counter B (down). Counters are used in smart logic control functions. All functions are described in Table 25, <u>Table 27, Table 29, and Table 31.</u>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation||
|[1]|Reset||
|[2]|Coast inverse||
|[3]|Coast and reset inv||
|[4]|Quick stop inverse||
|[5]|DC-brake inverse||
|[6]|Stop inverse||
|[8]|Start||
|[9]|Latched||
|[10]|Reversing||
|[11]|Start reversing||
|[12]|Enable start forward||
|[13]|Enable start reverse||
|[14]|Jog||
|[15]|Preset reference on||
|[16]|Preset ref bit 0||
|[17]|Preset ref bit 1||
|[18]|Preset ref bit 2||
|[19]|Freeze reference||
|[20]|Freeze output||
|[21]|Speed up||
|[22]|Speed down||
|[23]|Set-up select bit 0||
|[24]|Set-up select bit 1||
|[26]|Precise stop inverse||
|[27]|Precise start, stop||
|[28]|Catch up||
|[29]|Slow down||
|[34]|Ramp bit 0||

![](../../_img/p0213-05.png){width=720px}

<span id="page-214"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[35]|Ramp bit 1||
|[37]|Emergency mode||
|[40]|Latched precise start||
|[41]|Latch prec stop inv||
|[44]|Restart drive||
|[51]|External interlock||
|[55]|DigiPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[58]|DigiPot hoist||
|[62]|Reset counter A||
|[65]|Reset counter B||
|[68]|Timed actions disabled||
|[70]|Mech. brake feedb.||
|[71]|Mech. brake feedb. inv.||
|[72]|PID error inverse||
|[73]|PID reset 1 part||
|[74]|PID enable||
|[75]|MCO specific||
|[78]|Reset maint. word||
|[80]|PTC card 1||
|[91]|PROFIdrive OFF2||
|[92]|PROFIdrive OFF3||
|[94]|Light load detection||
|[95]|Evacuation mode||
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[98]|Start edge triggered||
|[100]|Safe option reset||
|[102]|Activate CAM cycles||
|[103]|Act. CAM cycles inv.||
|[104]|Active CAM table||
|[105]|Set vir. mas. pos. to actual||
|[106]|Set master home||
|[107]|Target inverse||
|[108]|Enable mast. offset||
|[109]|Enable vir. master||

<span id="page-215"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[122]|Position vir. master||
|[123]|Master marker||
|[124]|Master marker inv.||
|[125]|Follower marker||
|[126]|Follow. marker inv.||
|[127]|Dir. home sensor||
|[128]|Dir. home sen. inv.||
|[129]|Constant OFF actions||
|[130]|Constant ON actions||
|[190]|Emcy mode ref bit 0||
|[191]|Emcy mode ref bit 1||
|[192]|Emcy mode ref bit 2||
|[195]|Test emcy mode||
|[196]|Reset emcy mode||
|[231]|Power limit mot.||
|||NOTE:This option is only available in FC 302.|
|[232]|Power limit gen.||
|||NOTE:This option is only available in FC 302.|
|[233]|Power limit both||
|||NOTE:This option is only available in FC 302.|
|[234]|Light load + evacuation||
|||NOTE:This option is only available in FC 302.|

## 5-11 Terminal 19 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-216"></span>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-12 Terminal 27 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|No operation|||
|[1]|Reset|||
|[2]|Coast inverse|||
|[3]|Coast and reset inv|||
|[4]|Quick stop inverse|||
|[5]|DC-brake inverse|||
|[6]|Stop inverse|||
|[8]|Start|||
|[9]|Latched start|||
|[10]|Reversing|||
|[11]|Start reversing|||
|[12]|Enable start forward|||
|[13]|Enable start reverse|||
|[14]|Jog|||
|[15]|Preset reference on|||
|[16]|Preset ref bit 0|||
|[17]|Preset ref bit 1|||
|[18]|Preset ref bit 2|||
|[19]|Freeze reference|||
|[20]|Freeze output|||
|[21]|Speed up|||
|[22]|Speed down|||
|[23]|Set-up select bit 0|||
|[24]|Set-up select bit 1|||
|[28]|Catch up|||
|[29]|Slow down|||
|[34]|Ramp bit 0|||
|[35]|Ramp bit 1|||
|[37]|Emergency mode|||
|[44]|Restart drive|||
|[51]|External interlock|||

<span id="page-217"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[55]|DigiPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[58]|DigiPot hoist||
|[62]|Reset counter A||
|[65]|Reset counter B||
|[68]|Timed actions disabled||
|[70]|Mech. brake feedb.||
|[71]|Mech. brake feedb. inv.||
|[72]|PID error inverse||
|[73]|PID reset I part||
|[74]|PID enable||
|[75]|MCO specific||
|[78]|Reset maint. word||
|[80]|PTC card 1||
|[91]|PROFIdrive OFF2||
|[92]|PROFIdrive OFF3||
|[94]|Light load detection|NOTE:This option is only available in FC 302.|
|[95]|Evacuation mode||
|||NOTE:This option is only available in FC 302.|
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[98]|Start edge triggered||
|[100]|Safe option reset||
|[102]|Activate CAM cycles||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[103]|Act. CAM cycles inv.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[104]|Activate CAM table||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[105]|Set vir. mas. pos. to actual||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|

<span id="page-218"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[106]|Set master home|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[107]|Target inverse|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[108]|Enable master offset|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[109]|Start virtual master|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[110]|Start homing|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[111]|Activate touch|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[112]|Relative position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[113]|Enable reference|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[114]|Sync. to pos. mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[115]|Home sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[116]|Home sensor inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[117]|Touch sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[118]|Touch sensor inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|

<span id="page-219"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[119]|Speed mode||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[122]|Position vir. master|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[123]|Master marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[124]|Master marker inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[125]|Follower marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[126]|Follower mar. inv.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[127]|Dir. home sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[128]|Dir. home sen. inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[129]|Constant OFF actions||
|[130]|Constant ON actions||
|[190]|Emcy mode ref bit 0||
|[191]|Emcy mode ref bit 1||
|[192]|Emcy mode ref bit 2||
|[195]|Test emcy mode||
|[196]|Reset emcy mode||
|[231]|Power limit mot||
|||NOTE:This option is only available in FC 302.|
|[232]|Power limit gen.||
|||NOTE:This option is only available in FC 302.|

<span id="page-220"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[233]|Power limit both|||
|||NOTE:This option is only av|ailable in FC 302.|
|[234]|Light load + evacuation|||
|||NOTE:This option is only av|ailable in FC 302.|
|5-13 Terminal 29|Digital Input|||
|**Default value:**|Size related|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|No operation|||
|[1]|Reset|||
|[2]|Coast inverse|||
|[3]|Coast and reset inv|||
|[4]|Quick stop inverse|||
|[5]|DC-brake inverse|||
|[6]|Stop inverse|||
|[8]|Start|||
|[9]|Latched start|||
|[10]|Reversing|||
|[11]|Start reversing|||
|[12]|Enable start forward|||
|[13]|Enable start reverse|||
|[14]|Jog|||
|[15]|Preset reference on|||
|[16]|Preset ref bit 0|||
|[17]|Preset ref bit 1|||
|[18]|Preset ref bit 2|||
|[19]|Freeze reference|||
|[20]|Freeze output|||
|[21]|Speed up|||
|[22]|Speed down|||
|[23]|Set-up select bit 0|||
|[24]|Set-up select bit 1|||
|[28]|Catch up|||
|[29]|Slow down|||

![](../../_img/p0220-02.png){width=701px}

<span id="page-221"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[30]|Counter input||
|[31]|Pulse edge triggered||
|[32]|Pulse time based||
|[34]|Ramp bit 0||
|[35]|Ramp bit 1||
|[37]|Emergency mode||
|[44]|Restart drive||
|[51]|External interlock||
|[55]|DigiPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[58]|DigiPot hoist||
|[60]|Counter A (up)||
|[61]|Counter A (down)||
|[62]|Reset counter A||
|[63]|Counter B (up)||
|[64]|Counter A (down)||
|[65]|Reset counter B||
|[68]|Timed actions disabled||
|[70]|Mech. brake feedb.||
|[71]|Mech. brake feedb. inv.||
|[72]|PID error inverse||
|[73]|PID reset I part||
|[74]|PID enable||
|[75]|MCO specific||
|[78]|Reset maint. word||
|[80]|PTC card 1||
|[91]|PROFIdrive OFF2||
|[92]|PROFIdrive OFF3||
|[94]|Light load detection||
|||NOTE:This option is only available in FC 302.|
|[95]|Evacuation mode||
|||NOTE:This option is only available in FC 302.|
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[98]|Start edge triggered||
|[100]|Safe option reset||

<span id="page-222"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[102]|Activate CAM cycles|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[103]|Act. CAM cycles inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[104]|Activate CAM table|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[105]|Set vir. mas. pos. to actual|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[106]|Set master home|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[107]|Target inverse|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[108]|Enable master offset|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[109]|Start virtual master|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[110]|Start homing|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[111]|Activate touch|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[112]|Relative position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[113]|Enable reference|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[114]|Sync. to pos. mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|

<span id="page-223"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[115]|Home sensor||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[116]|Home sensor inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[117]|Touch sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[118]|Touch sensor inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[119]|Speed mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[122]|Position vir. master||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[123]|Master marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[124]|Master marker inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[125]|Follower marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[126]|Follower mar. inv.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[127]|Dir. home sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[128]|Dir. home sen. inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[129]|Constant OFF actions||
|[130]|Constant ON actions||
|[190]|Emcy mode ref bit 0||
|[191]|Emcy mode ref bit 1||

![](../../_img/p0223-02.png){width=720px}

<span id="page-224"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[192]|Emcy mode ref bit 2||
|[195]|Test emcy mode||
|[196]|Reset emcy mode||
|[231]|Power limit mot|NOTE:This option is only available in FC 302.|
|[232]|Power limit gen.|NOTE:This option is only available in FC 302.|
|[233]|Power limit both|NOTE:This option is only available in FC 302.|
|[234]|Light load + evacuation|NOTE:This option is only available in FC 302.|

## 5-14 Terminal 32 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-12 Terminal 27 Digital Input.

## 5-15 Terminal 33 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-16 Terminal X30/2 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-12 Terminal 12 Digital Input.

## 5-17 Terminal X30/3 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-12 Terminal 27 Digital Input.

<span id="page-225"></span>

## 5-18 Terminal X30/4 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## Parameter 5-19 Terminal 37 Safe Stop

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: Options [4] PTC 1 Alarm to [9] PTC 1 & Relay W/A are only available when the VLT® PTC Thermistor Card MCB 112 is connected.

NOTE: Selecting Auto Reset/Warning enables automatic restart of the drive.

Use this parameter to configure the Safe Torque Off functionality. A warning message makes the drive coast the motor and enables the automatic restart. An alarm message makes the drive coast the motor and requires a manual restart (via a fieldbus, Digital I/O, or by pressing [RESET] on the LCP). When the VLT® PTC Thermistor Card MCB 112 is mounted, configure the PTC options to get the full benefit from the alarm handling.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]|Safe stop alarm|Coasts the drive when Safe Torque Off is activated. Manual reset<br>from LCP, digital input, or fieldbus.|
|[3]|Safe stop warning|Coasts the drive when Safe Torque Off is activated (terminal 37<br>off). When the Safe Torque Off circuit is re-established, the drive<br>continues without manual reset.|
|[4]|PTC 1 alarm|Coasts the drive when Safe Torque Off is activated. Manual reset<br>from LCP, digital input, or fieldbus.|
|[5]|PTC 1 warning|Coasts the drive when Safe Torque Off is activated (terminal 37<br>off). When the Safe Torque Off circuit is re-established, the drive<br>continues without manual reset, unless a digital input set to[80]<br>PTC Card 1is still enabled.|
|[6]|PTC 1 & Relay A|This option is used when the VLT® PTC Thermistor Card MCB 112<br>gates with a stop key through a safety relay to terminal 37. Coasts<br>the drive when Safe Torque Off is activated. Manual reset from LCP,<br>digital input, or fieldbus.|
|[7]|PTC 1 & Relay W|This option is used when the VLT® PTC Thermistor Card MCB 112<br>gates with a stop key through a safety relay to terminal 37. Coasts<br>the drive when Safe Torque Off is activated (terminal 37 off). When<br>the Safe Torque Off circuit is re-established, the drive continues<br>without manual reset, unless a digital input set to[80] PTC Card 1<br>is still enabled.|

![](../../_img/p0225-10.png){width=720px}

<span id="page-226"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[8]|PTC 1 & Relay A/W|This option enables using a combination of alarm and warning.|
|[9]|PTC 1 & Relay W/A|This option enables using a combination of warning and alarm.|

**Table 32: Overview of Functions, Alarms, and Warnings**

|**Function**|**Number**|**PTC**|**Relay**|
|---|---|---|---|
|No function|[0]|–|–|
|Safe Torque Off alarm|[1]*|–|Safe Torque Off [A68<sup>(1)(1)</sup>]|
|Safe Torque Off warning|[3]|–|Safe Torque Off [W68<sup>(1)</sup>]|
|PTC 1 alarm|[4]|PTC 1 Safe Torque Off [A71]|–|
|PTC 1 warning|[5]|PTC 1 Safe Torque Off [W71]|–|
|PTC 1 and relay A|[6]|PTC 1 Safe Torque off [A71]|Safe Torque Off [A68]|
|PTC 1 and relay W|[7]|PTC 1 Safe Torque Off [W71]|Safe Torque Off [W68]|
|PTC 1 and relay A/W|[8]|PTC 1 Safe Torque Off [A71]|Safe Torque Off [W68]|
|PTC 1 and relay W/A|[9]|PTC 1 Safe Torque Off [W71]|Safe Torque Off [A68]|

_1) W means warning and A means alarm._

A dangerous failure related to STO issues _alarm 72, Dangerous Failure_ .

## 5-20 Terminal X46/1 Digital Input

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

All functions are described in <u>Table 25, Table 27, Table 29, and Table 31.</u>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation||
|[1]|Reset||
|[2]|Coast inverse||
|[3]|Coast and reset inv||
|[4]|Quick stop inverse||
|[5]|DC-brake inverse||
|[6]|Stop inverse||
|[8]|Start||
|[9]|Latched||
|[10]|Reversing||
|[11]|Start reversing||
|[12]|Enable start forward||
|[13]|Enable start reverse||
|[14]|Jog||

<span id="page-227"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[15]|Preset reference on||
|[16]|Preset ref bit 0||
|[17]|Preset ref bit 1||
|[18]|Preset ref bit 2||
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
|[37]|Emergency mode||
|[44]|Restart drive||
|[51]|External interlock||
|[55]|DigiPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[58]|DigiPot hoist||
|[62]|Reset counter A||
|[65]|Reset counter B||
|[68]|Timed actions disabled||
|[70]|Mech. brake feedb.||
|[71]|Mech. brake feedb. inv.||
|[72]|PID error inverse||
|[73]|PID reset 1 part||
|[74]|PID enable||
|[75]|MCO specific||
|[78]|Reset maint. word||
|[80]|PTC card 1||
|[91]|PROFIdrive OFF2||
|[92]|PROFIdrive OFF3||
|[94]|Light load detection||

NOTE: This option is only available in FC 302.

<span id="page-228"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[95]|Evacuation mode||
|||NOTE:This option is only available in FC 302.|
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[98]|Start edge triggered||
|[100]|Safe option reset||
|[102]|Activate CAM cycles|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[103]|Act. CAM cycles inv.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[104]|Activate CAM table|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[105]|Set. vir. mas. pos. to actual|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[106]|Set master home|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[107]|Target inverse|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[108]|Enable master offset|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[109]|Start virtual master|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[110]|Start homing|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[111]|Activate touch|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[112]|Relative position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|

![](../../_img/p0228-02.png){width=701px}

<span id="page-229"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[113]|Enabled reference|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[114]|Sync. to pos. mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[115]|Home sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[116]|Home sensor inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[117]|Touch sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[118]|Touch sensor inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[119]|Speed mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[122]|Position vir. master|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[123]|Master marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[124]|Master marker inv|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[125]|Follower marker|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[126]|Follow. marker inv.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[127]|Dir. home sensor|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|

<span id="page-230"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[128]|Dir. home sen. inv.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[129]|Constant OFF actions||
|[130]|Constant ON actions||
|[190]|Emcy mode ref bit 0||
|[191]|Emcy mode ref bit 1||
|[192]|Emcy mode ref bit 2||
|[195]|Test emcy mode||
|[196]|Reset emcy mode||
|[231]|Power limit mot.|NOTE:This option is only available in FC 302.|
|[232]|Power limit gen.|NOTE:This option is only available in FC 302.|
|[233]|Power limit both|NOTE:This option is only available in FC 302.|
|[234]|Light load + evacuation|NOTE:This option is only available in FC 302.|

## 5-21 Terminal X46/3 Digital Input

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-22 Terminal X46/5 Digital Input

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-23 Terminal X46/7 Digital Input

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

<span id="page-231"></span>

## 5-24 Terminal X46/9

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-25 Terminal X46/11 Digital Input

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-26 Terminal X46/13 Digital Input

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-29 Sensor Input Bounce Filter

|**Default value:**|1 ms|**Parameter type:**|Range,|1 - 5000 ms|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3||
|**Data type:**|Uint16|**Change during operation:**|True||

NOTE: This parameter is only available in FC 302 with IMC software version 48-98 or newer.

Bounce filter for Home, Touch, and Marker sensor signals to avoid capturing false signals during bouncing. The sensor signal must be low for the filter time duration before a new instance is captured.
