# 5.7.2 5-1* Digital Inputs

The digital inputs are used for selecting various functions in the drive. Refer to Table 21 for functions which can be assigned to digital inputs.

Functions in function group 1 have higher priority than functions in function group 2.

**Table 21: Function Groups**

|**Group**|**Functions**|
|---|---|
|1|Reset, coast stop, reset and coast stop, quick stop, DC brake, stop,<br>and the [Off] key.|
|2|Start, latched start, reversing, start reversing, jog, and freeze out-|
||put.|

**Table 22: Digital Input Functions and Terminals**

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
|No operation|[0]|All, terminal 32, 33|
|Reset|[1]|All|
|Coast inverse|[2]|All, terminal 27|
|Coast and reset inv|[3]|All|
|DC-brake inverse|[5]|All|
|Stop inverse|[6]|All|
|External interlock|[7]|All|
|Start|[8]|All, terminal 18|
|Latched start|[9]|All|
|Reversing|[10]|All|
|Start reversing|[11]|All|
|Jog|[14]|All, terminal 29|

<span id="page-143"></span>

**Table 22: Digital Input Functions and Terminals - (continued)**

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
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
|Pulse input|[32]|All|
|Ramp bit 0|[34]|All|
|Mains failure inverse|[36]|All|
|Emergency mode|[37]|All|
|Ref source bit 0|[42]|All|
|Hand/auto start|[51]|All|
|Run permissive|[52]|All|
|Hand start|[53]|All|
|Auto Start|[54]|All|
|DigiPot increase|[55]|All|
|DigiPot decrease|[56]|All|
|DigiPot clear|[57]|All|
|Counter A (up)|[60]|Terminal 29, 33|
|Counter A (down)|[61]|Terminal 29, 33|
|Reset counter A|[62]|All|
|Counter B (up)|[63]|Terminal 29, 33|
|Counter B (down)|[64]|Terminal 29, 33|
|Reset counter B|[65]|All|
|Sleep mode|[66]|All|
|Timed actions disabled|[68]|All|
|Constant OFF actions|[69]|All|
|Constant ON actions|[70]|All|
|MCO specific|[75]|All|
|Reset preventive maintenance. word|[78]|All|
|PTC card 1|[80]||
|Latched pump derag|[85]|All|

<span id="page-144"></span>

**Table 22: Digital Input Functions and Terminals - (continued)**

|**Digital input function**|**Select**|**Terminal**|
|---|---|---|
|Flow confirmation|[86]|All|
|Reset flow totalized volume counter|[87]|All|
|Reset flow actual volume counter|[88]|All|
|Reset derag counter|[89]|All|
|Lead pump start|[120]|All|
|Lead pump alternation|[121]|All|
|Pump 1 interlock|[130]|All|
|Pump 2 interlock|[131]|All|
|Pump 3 interlock|[132]|All|
|Pump 4 interlock|[133]|All|
|Pump 5 interlock|[134]|All|
|Pump 6 interlock|[135]|All|
|Pump 7 interlock|[136]|All|
|Pump 8 interlock|[137]|All|
|Pump 9 interlock|[138]|All|
|Pump 1 inverse interlock|[139]|All|
|Pump 2 inverse interlock|[140]|All|
|Pump 3 inverse interlock|[141]|All|
|Pump 4 inverse interlock|[142]|All|
|Pump 5 inverse interlock|[143]|All|
|Pump 6 inverse interlock|[144]|All|
|Pump 7 inverse interlock|[145]|All|
|Pump 8 inverse interlock|[146]|All|
|Pump 9 inverse interlock|[147]|All|
|Emcy mode ref bit 0|[190]|All|
|Emcy mode ref bit 1|[191]|All|
|Emcy mode ref bit 2|[192]|All|
|Emergency setup bit 0|[193]|All|
|Emergency setup bit 1|[194]|All|
|Test emcy mode|[195]|All|
|Reset emcy mode|[196]|All|

All = Terminals 18, 19, 27, 29, 32, 33, X30/2, X30/3, X30/4. X30/ are the terminals on VLT® General Purpose I/O MCB 101.

Functions dedicated to only 1 digital input are stated in the associated parameter.

All digital inputs can be programmed to these functions:

<span id="page-145"></span>

**Table 23: Digital Inputs, Function Descriptions - 1**

|**Option**||**Function**|
|---|---|---|
|[0]|No operation|No reaction to signals transmitted to the terminal.|
|[1]|Reset|Resets the drive after a trip/alarm. Not all alarms can be reset.|
|[2]|Coast inverse|(Default digital input 27): Coast stop, inverted input (NC). The<br>drive leaves the motor in free mode. Logic 0 = coast stop.|
|[3]|Coast and reset inverse|Reset and coast stop inverted input (NC). Leaves the motor in free<br>mode and resets the drive. Logic 0 = coast stop and reset.|
|[5]|DC-brake inverse|Inverted input for DC brake (NC). Stops motor by energizing it<br>with a DC current for a certain time period. See parameter2-01<br>DC Brake Currentto parameter2-03 DC Brake Cut In Speed [RPM].<br>The function is only active when the value in parameter2-02 DC<br>Braking Timeis different from 0. Logic 0 = DC brake.|
|[6]|Stop inverse|Stop inverted function. Generates a stop function when the se-<br>lected terminal goes from logical level 1 to logical level 0.<br>The stop is performed according to the selected ramp time:<br>l<br>Parameter3-42 Ramp 1 Ramp Down Time.<br>l<br>Parameter3-52 Ramp 2 Ramp Down Time.|
|||**NOTE:**When the drive is at the torque limit and has received a<br>stop command, it may not stop by itself. To ensure that the drive stops,<br>configure a digital output to[27] Torque limit and stop. Connect this<br>digital output to a digital input that is configured as coast.|
|[7]|External interlock|Same function as coasting inverse and stop inverse, but this op-<br>tion generates the alarm message_External fault_on the display<br>when the terminal programmed for coast inverse has signal 0. The<br>alarm message is also active via digital outputs and relay outputs<br>if programmed for external interlock. When the external interlock<br>is removed, the alarm can be reset using a digital input or the [Re-<br>set] key. A delay can be programmed in parameter22-00 External<br>Interlock Delay. After applying a signal to the input, the reaction<br>described above is delayed with the time set in parameter22-00<br>External Interlock Delay.|
|[8]|Start|(Default digital input 18): Select start for a start/stop command.<br>Logic 1 = start, logic 0 = stop.|
|[9]|Latched start|If a pulse is applied for minimum 2 ms, the motor starts. The motor<br>stops when stop inverse is activated, or a reset command (via DI,<br>bus, or LCP) is given.|
|[10]|Reversing|(Default digital input 19): Change the direction of motor shaft ro-<br>tation. Select logic 1 to reverse. The reversing signal only changes<br>the direction of rotation. It does not activate the start function.<br>Select both directions in parameter4-10 Motor Speed Direction.|
|[11]|Start reversing|Used for start/stop and for reversing on the same wire. Signals on<br>start are not allowed at the same time.|
|[14]|Jog|(Default digital input 29): Activate jog speed. See parameter3-11<br>Jog Speed [Hz].|

![](../../_img/p0145-03.png){width=702px}

<span id="page-146"></span>

|**Option**||**Function**|
|---|---|---|
|[15]|Preset reference on|Shifts between external reference and preset reference. It is as-<br>sumed that[1] External/presethas been selected in parameter<br>3-04 Reference Function. Logic 0 = external reference active; logic<br>1 = 1 of the 8 preset references is active.|
|[16]|Preset ref bit 0|Preset reference bit 0, 1, and 2 enable a choice between 1 of the 8<br>preset references according toTable<br>24<br>.|
|[17]|Preset ref bit 1|Same as[16] Preset ref bit 0.|
|[18]|Preset ref bit 2|Same as[16] Preset ref bit 0.|
|**able 24: Preset Refe**<br>**Preset ref. bit**|**rence Bit**<br>**2**|**1**<br>**0**|
|Preset ref. 0|0|0<br>0|
|Preset ref. 1|0|0<br>1|
|Preset ref. 2|0|1<br>0|
|Preset ref. 3|0|1<br>1|
|Preset ref. 4|1|0<br>0|
|Preset ref. 5|1|0<br>1|
|Preset ref. 6|1|1<br>0|
|Preset ref. 7|1|1<br>1|

**Table 24: Preset Reference Bit**

<span id="page-147"></span>

**Table 25: Digital Inputs, Function Descriptions - 2**

|**Option**||**Function**|
|---|---|---|
|[19]|Freeze ref|Freezes the actual reference, which is now the point of en-<br>able/condition to be used for[21] Speed upand[22] Speed down.<br>If speed up/speed down is used, the speed change always follows<br>ramp 2 (parameter3-51 Ramp 2 Ramp Up Timeand parameter<br>3-52 Ramp 2 Ramp Down Time) in the range 0–parameter3-03<br>Maximum Reference.|
|[20]|Freeze output|Freezes the actual motor frequency (Hz), which is now the point<br>of enable/condition to be used for[21] Speed upand[22] Speed<br>down. If speed up/speed down is used, the speed change always<br>follows ramp 2 (parameter3-51 Ramp 2 Ramp Up Timeand para-<br>meter3-52 Ramp 2 Ramp Down Time) in the range 0–parameter<br>1-23 Motor Frequency.|
|||**NOTE:**When freeze output is active, the drive cannot be stopped<br>via a low[8] Start signal. Stop the drive via a terminal programmed for<br>[2] Coasting inverseor[3] Coast and reset inverse.|
|[21]|Speed up|Select[21] Speedup and[22] Speed downfor digital control of the<br>up/down speed (motor potentiometer). Activate this function by<br>selecting either[19] Freeze refor[20] Freeze output. When speed<br>up/speed down is activated for less than 400 ms, the resulting ref-<br>erence is increased/decreased by 0.1%. If speed up/speed down<br>is activated for more than 400 ms, the resulting reference follows<br>the setting in ramping up/down parameters 3- x1/3-x2.|

**Table 26: Shut Down/Catch Up**

|**Speed**|**Shut down**|**Catch up**|
|---|---|---|
|Unchanged speed|0|0|
|Reduced by %-value|1|0|
|Increased by %-value|0|1|
|Reduced by %-value|1|1|

**Table 27: Digital Inputs, Function Descriptions - 3**

|**Option**||**Function**|
|---|---|---|
|[22]|Speed down|Same as[21] Speed up.|
|[23]|Set-up select bit 0|Select[23] Set-up select bit 0or select[24] Set-up select bit 1to<br>select 1 of the 4 set-ups. Set parameter0-10 Active Set-upto[9]<br>Multi Set-up.|
|[24]|Set-up select bit 1|(Default digital input 32): Same as[23] Set-up select bit 0.|
|[30]|Counter input|Precise stop function in parameter1-83 Precise Stop Functionacts<br>as counter stop or speed-compensated counter stop with or with-<br>out reset. Set the counter value in parameter1-84 Precise Stop<br>Counter Value.|
|[32]|Pulse input|Select this option when using a pulse sequence as either reference<br>or feedback. Scaling is done in parameter group5-5* Pulse Input.|

![](../../_img/p0147-07.png){width=702px}

<span id="page-148"></span>

|**Option**||**Function**|
|---|---|---|
|[34]|Ramp bit 0|Select which ramp to use. Logic 0 selects ramp 1, while logic 1 se-|
|||lects ramp 2.|
|[36]|Mains failure inverse|Activates the function selected in parameter14-10 Mains Failure.|
|||Mains failure is active in the logic 0 situation.|

**Table 28: Preset Ramp Bit**

|**Preset ramp bit**|**1**|**0**|
|---|---|---|
|Ramp 1|0|0|
|Ramp 2|0|1|
|Ramp 3|1|0|
|Ramp 4|1|1|

**Table 29: Digital Inputs, Function Descriptions - 4**

|**Option**||**Function**|
|---|---|---|
|[37]|Emergency mode|A signal applied puts the drive into emergency mode and the pre-<br>set ref bits 0–2 define the operation mode of emergency mode<br>where all other commands are disregarded. See parameter group<br>24-0* Emergency Modeand parameter group24-2* Emergency<br>Mode 2.|
|[42]|Ref source bit 1|An active input in bit 0 selects AI54 as the reference source (see<br>parameter group3-1* References, option[35] Digital input select).<br>An inactive iput selects AI53.|
|[51]|Hand/auto start|Selects hand or auto start. High signal selects auto on only, low<br>signal selects hand on only.|
|[52]|Run permissive|The input terminal, for which the run permissive has been pro-<br>grammed, must be logic 1 before a start command can be ac-<br>cepted. Run permissive has a logic AND function related to the ter-<br>minal, which is programmed for[8] Start,[14] Jog, or[20] Freeze<br>Output. To start running the motor, both conditions must be ful-<br>filled. If run permissive is programmed on multiple terminals,[52]<br>Run permissiveneeds only be logic 1 on 1 of the terminals to carry<br>out the function. The digital output signal for run request ([8]<br>Start,[14] Jog, or[20] Freeze output) programmed in parameter<br>group5-3* Digital Outputsor parameter group5-4* Relaysis not<br>affected by run permissive.|
|||**NOTE:**If no run permissive signal is applied, but either run, jog,<br>or freeze commands are activated, the status line in the display shows<br>either_Run Requested_,_Jog Requested_, or_Freeze Requested_.|

<span id="page-149"></span>

|**Option**||**Function**|
|---|---|---|
|[53]|Hand start|A signal applied puts the drive into hand-on mode as if [Hand On]<br>was pressed on the LCP and a normal stop command is overrid-<br>den. If disconnecting the signal, the motor stops. To make any<br>other start commands valid, another digital input must be as-<br>signed to[54] Auto Start, and a signal applied to this. The [Hand<br>On] and [Auto On] keys on the LCP have no impact. The [Off] key<br>on the LCP overrides[53] Hand startand[54] Auto start. Press ei-<br>ther [Hand On] or [Auto On] to make[53] Hand startand[54] Auto<br>startactive again. If there is no signal on neither[53] Hand start<br>nor[54] Auto start, the motor stops regardless of any normal start<br>command applied. If signals are applied to both[53] Hand start<br>and[54] Auto start, the function is auto start. If pressing [Off] on<br>the LCP, the motor stops regardless of the signal on[53] Hand<br>startand[54] Auto start.|
|[54]|Auto start|This selection puts the drive into auto mode as if [Auto On] has<br>been pressed. The function is similar to[53] Hand start.|
|[55]|DigiPot increase|Increase signal to the digital potentiometer function described in<br>parameter group3-9* Digital Pot. Meter.|
|[56]|DigiPot Decrease|Decrease signal to the digital potentiometer function described in<br>parameter group3-9* Digital Pot. Meter.|
|[57]|DigiPot Clear|Clears the digital potentiometer reference described in parameter<br>group3-9* Digital Pot. Meter.|
|[60]|Counter A (up)|(Terminal 29 or 33 only). Input for increment counting in the SLC<br>counter.|
|[61]|Counter A (down)|(Terminal 29 or 33 only). Input for decrement counting in the SLC<br>counter.|
|[62]|Reset Counter A|Input for reset of counter A.|
|[63]|Counter B (up)|(Terminal 29 or 33 only). Input for increment counting in the SLC<br>counter.|
|[64]|Counter B (down)|(Terminal 29 or 33 only). Input for decrement counting in the SLC<br>counter.|
|[65]|Reset Counter B|Input for reset of counter B.|
|[66]|Sleep mode|Forces the drive into sleep mode (see parameter group22-4*<br>Sleep Mode.|
|[68]|Timed actions disabled|Timed actions are disabled (see parameter group23-0* Timed<br>Actions).|
|[69]|Constant OFF actions|Timed actions are set for constant OFF (see parameter group23-0*<br>Timed Actions).|
|[70]|Constant ON actions|Timed actions are set for constant ON (see parameter group23-0*<br>Timed Actions).|
|[75]|MCO specific||
|[78]|Reset main. word|Resets all data in parameter16-96 Maintenance Wordto 0.|

<span id="page-150"></span>

|**Option**||**Function**|
|---|---|---|
|[80]|PTC card 1|All digital inputs can be set to[80] PTC Card 1. However, only 1<br>digital input must be set to this option.|
|[85]|Latched pump derag|Start deragging.|
|[86]|Flow confirmation||
|[87]|Reset flow totalized volume counter||
|[88]|Reset flow actual volume counter||
|[89]|Reset derag counter||
|[96]|Mains loss|Select to improve kinetic backup. When the mains voltage goes<br>back to a level that is close to (but still lower than) the detection<br>level, the output speed increases and kinetic backup remains ac-<br>tive. To avoid this situation, send a status signal to the drive. When<br>the signal on the digital input is low (0), the drive forcibly turns off<br>the kinetic backup.|
|||**NOTE:**Only available for pulse inputs at terminals 32/33.|
|[97]|Mains loss inverse|When the signal on the digital input is high (1), the drive forcibly<br>turns off the kinetic backup. For more details, see the description<br>of[96] Mains Loss.|
|||**NOTE:**Only available for pulse inputs at terminals 32/33.|
|[120]|Lead pump start|Starts/stops the lead pump (controlled by the drive). A start also<br>requires applying a system start signal, for example, to 1 of the<br>digital inputs set for[8] Start.|
|[121]|Lead pump alternation|Forces alternation of the lead pump in a cascade controller. Set pa-<br>rameter25-50 Lead Pump Alternationto either[2] At commandor<br>[3] At staging or at command. Parameter25-51 Alternation Event<br>can be set to any of the 4 options.|
|[130]|Pump 1 interlock|The function depends on the setting in parameter25-06 Number<br>of Pumps. If set to[0] No, Pump1 refers to the pump controlled<br>by relay1, and so on. If set to[1] Yes, Pump1 refers to the pump<br>controlled by the drive only (without any of the built-in relays in-<br>volved) and Pump2 to the pump controlled by relay1. Variable<br>speed pump (lead) cannot be interlocked in the basic cascade<br>controller.|
|[131]|Pump 2 interlock|See explanation in[130] Pump1 interlock.|
|[132]|Pump 3 interlock|See explanation in[130] Pump1 interlock.|
|[133]|Pump 4 interlock|See explanation in[130] Pump1 interlock.|
|[134]|Pump 5 interlock|See explanation in[130] Pump1 interlock.|
|[135]|Pump 6 interlock|See explanation in[130] Pump1 interlock.|
|[136]|Pump 7 interlock|See explanation in[130] Pump1 interlock.|
|[137]|Pump 8 interlock|See explanation in[130] Pump1 interlock.|
|[138]|Pump 9 interlock|See explanation in[130] Pump1 interlock.|

<span id="page-151"></span>

|**Option**||**Function**|
|---|---|---|
|[139]|Pump 1 inverse interlock||
|[140]|Pump 2 inverse interlock||
|[141]|Pump 3 inverse interlock||
|[142]|Pump 4 inverse interlock||
|[143]|Pump 5 inverse interlock||
|[144]|Pump 6 inverse interlock||
|[145]|Pump 7 inverse interlock||
|[146]|Pump 8 inverse interlock||
|[147]|Pump 9 inverse interlock||
|[190]|Emcy mode ref bit 0|Enables a choice between 1 of the 8 preset references according<br>toTable<br>24<br>.|
|[191]|Emcy mode ref bit 1|Enables a choice between 1 of the 8 preset references according<br>toTable<br>24<br>.|
|[192]|Emcy mode ref bit 2|Enables a choice between 1 of the 8 preset references according<br>toTable<br>24<br>.|
|[193]|Emergency mode setup bit 0|Switch between emergency mode setup 1 to 4 in parame-<br>ter group24-0* Emergency Modeand parameter group24-4*<br>Emergency Mode 2without changing starting setup mode for the<br>rest of the parameters.|
|[194]|Emergency mode setup bit 1|Switch between emergency mode setup 1 to 4 in parame-<br>ter group24-0* Emergency Modeand parameter group24-4*<br>Emergency Mode 2without changing starting setup mode for the<br>rest of the parameters.|
|[195]|Test emcy mode|Activation of emergency mode via parameter24-09 Emergency<br>Mode Alarm Handling, option[2] Trip all alarms/testwith stop<br>on all alarms and in normal operation mode. The test timer is<br>set in parameter24-42 Timeout for Emergency Mode Test, and<br>countdown starts when the test signal is active.|
|[196]|Reset emcy mode|When operating in emergency mode with impulse signals (pa-<br>rameter24-43 Emergency Mode Signal Operation, option[2] Im-<br>pulse, set-reset), the reset signal stops the emergency mode oper-<br>ation.|

## 5-10 Terminal 18 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function from the available digital input range. All functions are described in <u>Table 23, Table 25, Table 27, and Table 29.</u>

<span id="page-152"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation||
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
|[20]|Freeze output||
|[21]|Speed up||
|[22]|Speed down||
|[23]|Set-up select bit 0||
|[24]|Set-up select bit 1||
|[34]|Ramp bit 0||
|[36]|Mains failure inverse||
|[37]|Emergency mode||
|[42]|Ref source bit 0||
|[51]|Hand/auto on||
|[52]|Run permissive||
|[53]|Hand start||
|[54]|Auto start||
|[55]|DigiPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[62]|Reset counter A||
|[65]|Reset counter B||
|[66]|Sleep mode||
|[68]|Timed actions disabled||

![](../../_img/p0152-02.png){width=702px}

<span id="page-153"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[69]|Constant OFF actions||
|[70]|Constant ON actions||
|[75]|MCO specific||
|[78]|Reset maint. word||
|[80]|PTC card 1||
|[85]|Latched pump derag||
|[86]|Flow confirmation||
|[87]|Reset flow totalized volume counter||
|[88]|Reset flow actual volume counter||
|[89]|Reset derag counter||
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[120]|Lead pump start||
|[121]|Lead pump alternation||
|[130]|Pump 1 interlock||
|[131]|Pump 2 interlock||
|[132]|Pump 3 interlock||
|[133]|Pump 4 interlock||
|[134]|Pump 5 interlock||
|[135]|Pump 6 interlock||
|[136]|Pump 7 interlock||
|[137]|Pump 8 interlock||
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
|[193]|Emergency mode setup bit 0||
|[194]|Emergency mode setup bit 1||

![](../../_img/p0153-02.png){width=701px}

<span id="page-154"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[195]|Test emcy mode||
|[196]|Reset emcy mode||

![](../../_img/p0154-02.png){width=362px}

## 5-11 Terminal 19 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-12 Terminal 27 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-13 Terminal 29 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function from the available digital input range. All functions are described in <u>Table 23, Table 25, Table 27, and Table 29.</u>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation||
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

![](../../_img/p0154-13.png){width=702px}

<span id="page-155"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[19]|Freeze reference|
|[20]|Freeze output|
|[21]|Speed up|
|[22]|Speed down|
|[23]|Set-up select bit 0|
|[24]|Set-up select bit 1|
|[30]|Counter input|
|[32]|Pulse input|
|[34]|Ramp bit 0|
|[36]|Mains failure inverse|
|[37]|Emergency mode|
|[42]|Ref source bit 0|
|[51]|Hand/auto on|
|[52]|Run permissive|
|[53]|Hand start|
|[54]|Auto start|
|[55]|DigiPot increase|
|[56]|DigiPot decrease|
|[57]|DigiPot clear|
|[60]|Counter A (up)|
|[61]|Counter A (down)|
|[62]|Reset counter A|
|[63]|Counter B (up)|
|[64]|Counter B (down)|
|[65]|Reset counter B|
|[66]|Sleep mode|
|[68]|Timed actions disabled|
|[69]|Constant OFF actions|
|[70]|Constant ON actions|
|[75]|MCO specific|
|[78]|Reset maint. word|
|[80]|PTC card 1|
|[85]|Latched pump derag|
|[86]|Flow confirmation|
|[87]|Reset flow totalized volume counter|
|[88]|Reset flow actual volume counter|
|[89]|Reset derag counter|

![](../../_img/p0155-02.png){width=701px}

<span id="page-156"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[96]|Mains loss||
|[97]|Mains loss inverse||
|[120]|Lead pump start||
|[121]|Lead pump alternation||
|[130]|Pump 1 interlock||
|[131]|Pump 2 interlock||
|[132]|Pump 3 interlock||
|[133]|Pump 4 interlock||
|[134]|Pump 5 interlock||
|[135]|Pump 6 interlock||
|[136]|Pump 7 interlock||
|[137]|Pump 8 interlock||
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
|[193]|Emergency mode setup bit 0||
|[194]|Emergency mode setup bit 1||
|[195]|Test emcy mode||
|[196]|Reset emcy mode||

![](../../_img/p0156-02.png){width=362px}

## 5-14 Terminal 32 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

<span id="page-157"></span>

## 5-15 Terminal 33 Digital Inputs

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-13 Terminal 29 Digital Input.

## 5-16 Terminal X30/2

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-17 Terminal X30/3 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-18 Terminal X30/4 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## Parameter 5-19 Terminal 37 Safe Stop

|**Default value:**|[1] Safe stop alarm|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** Options [4] PTC 1 Alarm to [9] PTC 1 & Relay W/A are only available when the VLT® PTC Thermistor Card MCB 112 is connected.

**NOTE:** Selecting Auto Reset/Warning enables automatic restart of the drive.

Use this parameter to configure the Safe Torque Off functionality. A warning message makes the drive coast the motor and enables the automatic restart. An alarm message makes the drive coast the motor and requires a manual restart (via a fieldbus, Digital I/O, or by pressing [ _RESET_ ] on the LCP). When the VLT® PTC Thermistor Card MCB 112 is mounted, configure the PTC options to get the full benefit from the alarm handling.

<span id="page-158"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|Safe stop alarm|Coasts the drive when Safe Torque Off is activated. Manual reset<br>from LCP, digital input, or fieldbus.|
|[3]|Safe stop warning|Coasts the drive when Safe Torque Off is activated (terminal 37<br>off). When the Safe Torque Off circuit is re-established, the drive<br>continues without manual reset.|
|[4]|PTC 1 alarm|Coasts the drive when Safe Torque Off is activated. Manual reset<br>from LCP, digital input, or fieldbus.|
|[5]|PTC 1 warning|Coasts the drive when Safe Torque Off is activated (terminal 37<br>off). When the Safe Torque Off circuit is re-established, the drive<br>continues without manual reset, unless a digital input set to[80]<br>PTC Card 1is still enabled.|
|[6]|PTC 1 & Relay A|This option is used when the VLT® PTC Thermistor Card MCB 112<br>gates with a stop key through a safety relay to terminal 37. Coasts<br>the drive when Safe Torque Off is activated. Manual reset from LCP,<br>digital input, or fieldbus.|
|[7]|PTC 1 & Relay W|This option is used when the VLT® PTC Thermistor Card MCB 112<br>gates with a stop key through a safety relay to terminal 37. Coasts<br>the drive when Safe Torque Off is activated (terminal 37 off). When<br>the Safe Torque Off circuit is re-established, the drive continues<br>without manual reset, unless a digital input set to[80] PTC Card 1<br>is still enabled.|
|[8]|PTC 1 & Relay A/W|This option enables using a combination of alarm and warning.|
|[9]|PTC 1 & Relay W/A|This option enables using a combination of warning and alarm.|

**Table 30: Overview of Functions, Alarms, and Warnings**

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

## Parameter 5-20 Terminal X46/1 Digital Input

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../../_img/p0158-08.png){width=701px}

<span id="page-159"></span>

Select the function from the available digital input range. All functions are described in <u>Table 23, Table 25, Table 27, and Table 29.</u>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation||
|[1]|Reset||
|[2]|Coast inverse||
|[3]|Coast and reset inv||
|[5]|DC-brake inverse||
|[6]|Stop inverse||
|[7]|External interlock||
|[8]|Start||
|[9]|Latched||
|[10]|Reversing||
|[11]|Start reversing||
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
|[34]|Ramp bit 0||
|[36]|Mains failure inverse||
|[37]|Emergency mode||
|[42]|Ref source bit 0||
|[51]|External interlock||
|[52]|Run permissive||
|[53]|Hand start||
|[54]|Auto start||
|[55]|DigiPot increase||
|[56]|DigiPot decrease||
|[57]|DigiPot clear||
|[62]|Reset counter A||
|[65]|Reset counter B||
|[66]|Sleep mode||

![](../../_img/p0159-03.png){width=701px}

<span id="page-160"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[68]|Timed actions disabled|
|[69]|Constant OFF actions|
|[70]|Constant ON actions|
|[75]|MCO specific|
|[78]|Reset maint. word|
|[80]|PTC card 1|
|[85]|Latched pump derag|
|[86]|Flow confirmation|
|[87]|Reset flow totalized volume counter|
|[88]|Reset flow actual volume counter|
|[89]|Reset derag counter|
|[96]|Mains loss|
|[97]|Mains loss inverse|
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
|[138]|Pump 9 interlock|
|[139]|Pump 1 inverse interlock|
|[140]|Pump 2 inverse interlock|
|[141]|Pump 3 inverse interlock|
|[142]|Pump 4 inverse interlock|
|[143]|Pump 5 inverse interlock|
|[144]|Pump 6 inverse interlock|
|[145]|Pump 7 inverse interlock|
|[146]|Pump 8 inverse interlock|
|[147]|Pump 9 inverse interlock|
|[190]|Emcy mode ref bit 0|
|[191]|Emcy mode ref bit 1|
|[192]|Emcy mode ref bit 2|
|[193]|Emergency setup bit 0|

![](../../_img/p0160-02.png){width=701px}

<span id="page-161"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[194]|Emergency setup bit 1|||
|[195]|Test emcy mode|||
|[196]<br>**-21 Terminal X4**|Reset emcy mode<br>**6/3 Digital Input**|||
|**Default value:**|–|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

## 5-21 Terminal X46/3 Digital Input

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-22 Terminal X46/5 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-23 Terminal X46/7 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-24 Terminal X46/9

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-25 Terminal X46/11 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-26 Terminal X46/13 Digital Input

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../../_img/p0161-18.png){width=701px}

<span id="page-162"></span>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.
