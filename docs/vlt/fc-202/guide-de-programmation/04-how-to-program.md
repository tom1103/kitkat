# 4 How to Program

## 4.1 The Local Control Panel

### 4.1.1 Overview of the LCP

Easily program the drive via the local control panel (LCP).

![](_img/p0027-05.png){width=682px}

**Figure 9: The LCP**

- **1** Graphical display with status lines.

- **3** Navigation keys and indicator lights.

- **a** Status line: Status message showing icons and graphics.

   - **2** Menu keys and indicator lights - changing parameters and switching between display functions.

   - **4** Operation keys and indicator lights.

   - **b** Line 1–2: Operator data lines showing data defined or selected. Add up to 1 extra line by pressing [Status].

- **c** Status line: Status messages showing text.

The LCP display can show up to 5 items of operating data while showing _Status_ .

- **NOTE:** If start-up is delayed, the LCP shows the INITIALIZING message until it is ready. Adding or removing options can delay the start-up.

### 4.1.2 LCD Display

The display has backlight and a total of 6 alpha-numeric lines. The display lines show the direction of rotation (arrow), the selected setup, and the programming setup. The display is divided into 3 sections.

<span id="page-28"></span>

##### Top section

The top section shows up to 2 measurements in normal operating status.

**NOTE:** The EM-x number in the middle of the top line indicates the active setup in parameter groups 24-0x Emergency Mode and 24-4x Emergency Mode 2. The active emergency mode setup can also be read in parameter 0-17 Active Emergency Setup.

##### Middle section

The top line shows up to 5 measurements with related unit, regardless of status (except in the case of alarm/warning).

##### Bottom section

The bottom section always shows the state of the drive in _Status_ mode.

![](_img/p0028-08.png){width=683px}

**Figure 10: Overview of the Display**

The active setup (selected as the active setup in parameter 0-10 Active Set-up) is shown. When programming another setup than the active setup, the number of the programmed setup appears to the right.

##### Display contrast adjustment

Press [Status] and [▲] for darker display.

Press [Status] and [▼] for brighter display.

Most parameter setups can be changed immediately via the LCP, unless a password has been created via parameter 0-60 Main Menu Password or via parameter 0-65 Quick Menu Password.

##### Indicator lights

If certain threshold values are exceeded, the alarm and/or warning indicator lights up, A status and alarm text appear on the LCP. The ON indicator light is activated when the drive receives mains voltage, via a DC bus terminal, or 24 V external supply. At the same time, the back indicator light is on.

- Green LED/On: Control section is working.

- Yellow LED/Warn.: Indicates a warning.

- Flashing Red LED/Alarm: Indicates an alarm.

<span id="page-29"></span>

On Warn. Alarm

**Figure 11: Indicator Lights**

### 4.1.3 LCP Keys

##### Control keys

The control keys are divided into functions. The keys below the display and indicator lights are used for parameter setup, including option of display indication during normal operation.

**Table 2: LCP Keys and Description**

|**LCP keys**|**Description**|
|---|---|
|[Status]|Indicates the status of the drive and/or the motor.<br>Select between 3 different readouts by pressing [_Status_]: 5 line<br>readouts, 4 line readouts, or smart logic control.<br>Press [_Status_] for selecting the mode of display or for changing<br>back to display mode from either the quick menu mode, the main<br>menu mode, or the alarm mode. Also use [_Status_] to toggle single<br>or double readout mode.|
|[Quick Menu]|Allows quick access to different quick menus such as:<br>l<br>My personal menu<br>l<br>Quick set-up<br>l<br>Function set-ups<br>l<br>SmartStart<br>l<br>Changes made<br>l<br>Loggings<br>l<br>Water and pumps<br>Press [_Quick Menu_] to program the parameters belonging to the<br>Quick Menu. It is possible to switch directly between quick menu<br>mode and main menu mode.|
|[Main Menu]|Use the main menu for programming all parameters. It is possi-<br>ble to switch directly between main menu mode and quick menu<br>mode. Parameter shortcut can be carried out by pressing down<br>[_Main Menu_] for 3  s. The parameter shortcut allows direct access<br>to any parameter.|
|[Alarm Log]|Shows and alarm list of the 5 latest alarms (numbered A1–A5).<br>To obtain more details about an alarm, press the navigation keys<br>to maneuver to the alarm number and press [_OK_]. Information<br>about the condition of the drive before it enters the alarm mode is<br>shown.|
|[Back]|Returns to the previous step or layer in the navigation structure.|
|[Cancel]|Last change or command is canceled as long as the display has<br>not been changed.|

![](_img/p0029-09.png){width=702px}

<span id="page-30"></span>

**Table 2: LCP Keys and Description - (continued)**

|**LCP keys**|**Description**|
|---|---|
|[Info]|Supplies information about a command, parameter, or func-<br>tion in any display window. [_Info_] provides detailed information<br>whenever help is needed. Exit info mode by pressing either [_Info_],<br>[_Back_], or [_Cancel_].|
|Navigation keys|The 4 navigation keys are used to navigate between the different<br>options available in Quick Menu, Main Menu, and Alarm Log. Press<br>the keys to move the cursor.|
|[OK]|Press to select a parameter marked by the cursor and to enable<br>the change of a parameter.|

##### Local control keys

Local control keys are at the bottom of the control panel.

**Table 3: Local Control Keys and Description**

|**LCP keys**|**Description**|
|---|---|
|[Hand On]|Enables control of the drive via the LCP.<br>[_Hand On_] also starts the motor, and it is now possible to enter<br>the motor speed data with the navigation keys. The key can be se-<br>lected as[1] Enableor[0] Disable via parameter 0-40 [Hand On]<br>Key on LCP.<br>External stop signals activated with control signals or a fieldbus<br>override a start command via the LCP.<br>The following control signals are still active when [Hand On] is ac-<br>tivated:<br>l<br>[_Hand On_] - [_Off_] - [_Auto On_]<br>l<br>Reset<br>l<br>Coast stop inverse<br>l<br>Setup select bit 0 - Setup select bit 1<br>l<br>Stop command from serial communication<br>l<br>Quick stop<br>l<br>DC brake|
|[Off]|Stops the connected motor. The key can be selected as[1] Enable<br>or[0] Disable via parameter 0-41 [Off] Key on LCP. If the external<br>stop function is not selected and the [Off] key is inactive, the mo-<br>tor can be stopped by disconnecting the voltage.|

<span id="page-31"></span>

**Table 3: Local Control Keys and Description - (continued)**

|**LCP keys**|**Description**|
|---|---|
|[Auto On]|Enables the drive to be controlled via the control terminals and/or<br>serial communication.<br>When a start signal is applied on the control terminals and/or the<br>bus, the drive starts. The key can be selected as[1] Enableor[0]<br>Disable via parameter 0-42 [Auto On] Key on LCP.|
||**NOTE:**An active HAND-OFF-AUTO signal via the digital inputs has<br>higher priority than the control keys [_Hand On_] – [_Auto On_].|
|[Reset]|Use [_Reset_] for resetting the drive after an alarm (trip). It can be se-<br>lected as[1] Enableor[0] Disable via parameter 0-43 [Reset] Key<br>on LCP.<br>The parameter shortcut can be carried out be pressing down the<br>[_Main Menu_] key for 3 s. The parameter shortcut provides direct ac-<br>cess to any parameter.|

### 4.1.4 Quick Transfer of Parameter Settings between Multiple Drives

When setup of a drive is completed, store the data in the LCP. Then connect the LCP to another drive and copy the parameter settings to the new drive.

### 4.1.5 Transferring Data

#### 4.1.5.1 Transferring Data from the Drive to the LCP

**1.** Go to parameter 0-50 LCP Copy.

**2.** Press [ _OK_ ]

**3.** Select [1] All to LCP.

**4.** Press [ _OK_ ].

#### 4.1.5.2 Transferring Data from the LCP to the Drive

**1.** Go to parameter 0-50 LCP Copy.

**2.** Press [ _OK_ ].

**3.** Select [2] All from LCP.

**4.** Press [ _OK_ ].

### 4.1.6 Display Mode

In normal operation, up to 5 different operating variables can be indicated continuously in the middle section: 1.1, 1.2, and 1.3, as well as 2 and 3.

### 4.1.7 Display Mode - Selection of Readouts

It is possible to toggle between 3 status readout screens by pressing [ _Status_ ].

Operating variables with different formatting are shown in each status view (status view I, status view II, and status view III).

Refer to <u>Table 4 to see the measurements that can be linked to each of the operating variables. When options are mounted, more</u> measurements are available.

<span id="page-32"></span>

Define the links:

- Parameter 0-20 Display Line 1.1 Small.

- Parameter 0-21 Display Line 1.2 Small.

- Parameter 0-22 Display Line 1.3 Small.

- Parameter 0-23 Display Line 2 Large.

- Parameter 0-24 Display Line 3 Large.

Access the parameters via [ _Quick Menu_ ], _Q3 Function Set-ups_ , _Q3-1 General Settings_ , _Q3-11 Display Settings_ .

Each readout parameter selected in parameter 0-20 Display Line 1.1 Small to parameter 0-24 Display Line 3 Large has its own scale and digits after a possible decimal point. The larger the numeric value of parameter is, the fewer digits are shown after the decimal point.

Example: Current readout 5.25 A, 15.2 A, 105 A.

**Table 4: Units**

|**Operating variable**|**Unit**|
|---|---|
|Parameter16-00 Control Word|hex|
|Parameter16-01 Reference [Unit]|[Unit]|
|Parameter16-02 Reference [%]|%|
|Parameter16-03 Status Word|hex|
|Parameter16-05 Main Actual Value [%]|%|
|Parameter16-06 Actual Position||
|Parameter16-09 Custom Readout||
|Parameter16-10 Power [kW]|[kW]|
|Parameter16-11 Power [hp]|[hp]|
|Parameter16-12 Motor Voltage|[V]|
|Parameter16-13 Frequency|[Hz]|
|Parameter16-14 Motor current|[A]|
|Parameter16-15 Frequency [%]|%|
|Parameter16-16 Torque [Nm]|Nm|
|Parameter16-17 Speed [RPM]|[RPM]|
|Parameter16-18 Motor Thermal|%|
|Parameter16-20 Motor Angle||
|Parameter16-21 Torque [%] High Res.|%|
|Parameter16-22 Torque [%]|%|
|Parameter16-23 Motor Shaft Power [kW]|kW|
|Parameter16-24 Calibrated Stator Resistance|Ω|
|Parameter16-25 Torque [Nm] High|Nm|
|Parameter16-30 DC Link Voltage|V|
|Parameter16-32 Brake Energy /s|kW|
|Parameter16-33 Brake Energy Average|kW|
|Parameter16-34 Heatsink Temp.|°C|

<span id="page-33"></span>

**Table 4: Units - (continued)**

|**Operating**|**variable**|**Unit**|
|---|---|---|
|Parameter|16-35 Inverter Thermal|%|
|Parameter|16-36 Inv. Nom. Current|A|
|Parameter|16-37 Inv. Max. Current|A|
|Parameter <br>with the se|16-38 SL Controller State(This is an array parameter<br>lections 16-38.0–16-38.3).||
|Parameter|16-39 Control Card Temp.|°C|
|Parameter|16-40 Logging Buffer Full||
|Parameter|16-42 Service Log Counter||
|Parameter|16-43 Timed Actions Status||
|Parameter|16-45 Motor Phase U Current|A|
|Parameter|16-46 Motor Phase V Current|A|
|Parameter|16-47 Motor Phase W Current|A|
|Parameter|16-48 Speed Ref. After Ramp [RPM]|RPM|
|Parameter|16-49 Current Fault Source||
|Parameter|16-50 External Reference||
|Parameter|16-51 Pulse Reference||
|Parameter|16-52 Feedback[Unit]|[Unit]|
|Parameter|16-53 Digi Pot Reference||
|Parameter|16-57 Feedback [RPM]|RPM|
|Parameter|16-60 Digital Input|bin|
|Parameter|16-61 Terminal 53 Switch Setting|V|
|Parameter|16-62 Analog Input 53||
|Parameter|16-63 Terminal 54 Switch Setting|V|
|Parameter|16-64 Analog Input 54||
|Parameter|16-65 Analog Output 42 [mA]|[mA]|
|Parameter|16-66 Digital Output [bin]|[bin]|
|Parameter|16-67 Pulse Input #29 [Hz]|[Hz]|
|Parameter|16-68 Freq. Input #33 [Hz]|[Hz]|
|Parameter|16-69 Pulse Output #27 [Hz]|[Hz]|
|Parameter|16-70 Pulse Output #29 [Hz]|[Hz]|
|Parameter|16-71 Relay Output [bin]||
|Parameter|16-72 Counter A||
|Parameter|16-73 Counter B||
|Parameter|16-74 Prec. Stop Counter||
|Parameter|16-80 Fieldbus CTW 1|hex|
|Parameter|16-82 Fieldbus REF 1|hex|
|Parameter|16-84 Comm. Option STW|hex|

<span id="page-34"></span>

**Table 4: Units - (continued)**

|**Operating variable**|**Unit**|
|---|---|
|Parameter16-85 FC Port CTW 1|hex|
|Parameter16-86 FC Port REF 1|hex|
|Parameter16-87 Bus Readout Alarm/Warning(This is an array pa-<br>rameter with the selections 16-87.0–16.87.2).||
|Parameter16-88 Fieldbus Torque FF.||
|Parameter16-89 Configurable Alarm/Warning Word||
|Parameter16-90 Alarm Word|hex|
|Parameter16-92 Warning Word|hex|
|Parameter16-93 Warning Word 2|hex|
|Parameter16-94 Ext. Status Word|hex|
|Parameter16-95 Ext. Status Word 2|hex|
|Parameter16-96 Maintenance Word|hex|
|Parameter16-97 Alarm Word 3|hex|
|Parameter16-98 Warning Word 3|hex|

### 4.1.8 Status Views

#### 4.1.8.1 Status View I

The readout state is standard after start-up or initialization. Press [Info] to obtain information about the units linked to the shown operating variables (1.1, 1.2, 1.3, 2, and 3). See the operating variables in the following illustration.

![](_img/p0034-06.png){width=683px}

**Figure 12: Status View I**

#### 4.1.8.2 Status View II

See the operating variables (1.1, 1.2, 1.3, and 2) shown in the following illustration. In the example, speed, motor current, motor power, and frequency are selected in the 1st and 2nd lines.

<span id="page-35"></span>

![](_img/p0035-01.png){width=682px}

**Figure 13: Status View II**

#### 4.1.8.3 Status View III

This state shows the event and action of the smart logic control.

![](_img/p0035-05.png){width=682px}

**Figure 14: Status View III**

### 4.1.9 Quick Menu Key Functions

Press [ _Quick Menu_ ] to enter a list of different areas contained in the Quick Menu.

![](_img/p0035-09.png){width=682px}

**Figure 15: Quick Menus**

Select _Q1 My Personal Menu_ to show the selected personal parameters. These parameters are selected in parameter 0-25 My Personal Menu. Up to 50 different parameters can be added in this menu.

Select _Q2 Quick Setup_ to go through a selection of parameters to get the motor running almost optimally. The default settings for the other parameters consider the required control functions and the configuration of signal inputs/outputs (control terminals).

Parameters are selected via the navigation keys. The parameters in <u>Table 5</u> are accessible.

<span id="page-36"></span>

**Table 5: Selection of Parameter**

|**Parameter**|**Setting**|
|---|---|
|Parameter0-01 Language|Select the language. Default is[0] English.|
|Parameter1-20 Motor Power [kW]|[kW]|
|Parameter1-22 Motor Voltage|[V]|
|Parameter1-23 Motor Frequency|[Hz]|
|Parameter1-24 Motor Current|[A]|
|Parameter1-25 Motor Nominal Speed|[RPM]|
|Parameter5-12 Terminal 27 Digital Input|[0] No function|
|Parameter1-29 Automatic Motor Adaptation (AMA)|[1] Enable complete AMA|
|Parameter3-02 Minimum Reference|[RPM]|
|Parameter3-03 Maximum Reference|[RPM]|
|Parameter3-41 Ramp 1 Ramp Up Time|[s]|
|Parameter3-42 Ramp 1 Ramp Down Time|[s]|
|Parameter3-13 Reference Site|Select whether to control the drive via digital inputs, LCP, or re-<br>mote control.|

_1) If terminal 27 is set to_ [0] No operation _, no connection to +24 V on terminal 27 is necessary._

Select _Changes made_ to get the information about:

- The last 10 changes. Use the [▲] [▼] navigation keys to scroll between the last 10 changed parameters.

- The changes made since default setting.

Select _Loggings_ to get information about the shown line readouts. The information is shown as graphs. Only parameters selected in parameter 0-20 Display Line 1.1 Small and parameter 0-24 Display Line 3 Large can be viewed. It is possible to store up to 120 samples in the memory for later reference.

### 4.1.10 Q2 Quick Setup

The parameters can easily be set up for most applications only by using the Quick Setup. After pressing [ _Quick Menu_ ], the different options in the Quick Menu are listed.

![](_img/p0036-10.png){width=683px}

**Figure 16: Quick Menu View**

The Quick Setup provides access to the 18 most important setups in the drive.

<span id="page-37"></span>

**Table 6: Quick Setup Parameters**

|**Parameter**|**[Unit]**|
|---|---|
|Parameter0-01 Language||
|Parameter1-20 Motor Power [kW]|[kW]|
|Parameter1-21 Motor Power [HP]|[hp]|
|Parameter1-22 Motor Voltage<sup>(1)(1)</sup>|[V]|
|Parameter1-23 Motor Frequency|[Hz]|
|Parameter1-24 Motor Current|[A]|
|Parameter1-25 Motor Nominal Speed|[RPM]|
|Parameter1-28 Motor Rotation Check|[Hz]|
|Parameter3-41 Ramp 1 Ramp Up Time|[s]|
|Parameter3-42 Ramp 1 Ramp Down Time|[s]|
|Parameter4-11 Motor Speed Low Limit<br>[RPM]|[RPM]|
|Parameter4-12 Motor Speed Low Limit<br>[Hz]<sup>(1)</sup>|[Hz]|
|Parameter4-13 Motor Speed High Limit<br>[RPM]|[RPM]|
|Parameter4-14 Motor Speed High Limit<br>[Hz]<sup>(1)</sup>|[Hz]|
|Parameter3-19 Jog Speed [RPM]|[RPM]|
|Parameter3-11 Jog Speed [Hz]<sup>(1)</sup>|[Hz]|
|Parameter5-12 Terminal 27 Digital Input||
|Parameter5-40 Function Relay||

_1) The information shown in the display depends on the selections made in parameter_ 0-02 Motor Speed Unit _and parameter_ 0-03 Regional Settings _. The default settings of parameter_

0-02 Motor Speed Unit _and parameter_ 0-03 Regional Settings _depend on which region of the world the drive is supplied to, but can be reprogrammed as required._

- _2) Parameter_ 5-40 Function Relay _is an array. Select between_ [0] Relay1 _or_ [1] Relay2 _. Standard setting is_ [0] Relay1 _with the default option_ [9] Alarm _._

**NOTE:** If [0] No Operation is selected in parameter 5-12 Terminal 27 Digital Input, start can be enabled without connecting +24 V on terminal 27.

### 4.1.11 Programming in the Quick Setup

This procedure shows an example of how to program the ramp-down time in the Quick Setup.

###### Procedure

**1.** Select _Quick Setup_ .

   -  Parameter 0-01 Language  appears in Quick Setup.

**2.** Press [▼] repeatedly until parameter 3-42 Ramp 1 Ramp Down Time appears with the default setting of 20 s.

**3.** Press [ _OK_ ].

**4.** Press [◄] to highlight the 3rd digit before the comma.

**5.** Change _0_ to _1_ by pressing [▲].

<span id="page-38"></span>

**6.** Press [►] to highlight the digit _2_ .

   **7.** Change _2_ to _0_ by pressing [▼].

   **8.** Press [ _OK_ ].

-  The new ramp-down time is now set to 100 s.

### 4.1.12 Q3 Function Set-ups

The Function Set-ups provide quick access to all parameters required for most water and wastewater applications, including:

- Variable torque

- Constant torque

- Pumps

- Dosing pumps

- Well pumps

- Booster pumps

- Mixer pumps

- Aeration blowers

The Function Set-up parameters are grouped as follows:

- Other pumps

- Fan applications

Among other features, the Function Set-ups also include parameters for selecting the following:

- Which variables to show on the LCP.

- Digital preset speeds.

- Scaling of analog references.

- Closed-loop single-zone and multi-zone applications.

- Specific functions related to water.

- Wastewater applications.

### 4.1.13 Function Set-ups Overview

#### 4.1.13.1 Function Set-up Q3-1 General Settings

**Table 7: Q3-1 General Settings**

||**Q3-1 Gene**|**ral settings**||
|---|---|---|---|
|**Q3-10 Clock settings**|**Q3-11 Display settings**|**Q3-12 Analog output**|**Q3-13 Relays**|
|Parameter0-70 Date and Time|Parameter0-20 Display Line 1.1<br>Small|Parameter6-50 Terminal 42<br>Output|Relay 1⇨Parameter5-40<br>Function Relay|
|Parameter0-71 Date Format|Parameter0-21 Display Line 1.2<br>Small|Parameter6-51 Terminal 42<br>Output Min Scale|Relay 2⇨Parameter5-40<br>Function Relay|
|Parameter0-72 Time Format|Parameter0-22 Display Line 1.3|Parameter6-52 Terminal 42|Option relay 7⇨Parameter|
||Small|Output Max Scale|5-40 Function Relay|
|Parameter0-74 DST/|Parameter0-23 Display Line 2|–|Option relay 8⇨Parameter|
|Summertime|Large||5-40 Function Relay|

<span id="page-39"></span>

**Table 7: Q3-1 General Settings - (continued)**

||**Q3-1 Gen**|**eral settings**||
|---|---|---|---|
|**Q3-10 Clock settings**|**Q3-11 Display settings**|**Q3-12 Analog output**|**Q3-13 Relays**|
|Parameter0-76 DST/|Parameter0-24 Display Line 3|–|Option relay 9⇨Parameter|
|Summertime Start|Large||5-40 Function Relay|
|Parameter0-77 DST/|Parameter0-37 Display Text 1|–|–|
|Summertime End||||
|–|Parameter0-38 Display Text 2|–|–|
|–|Parameter0-39 Display Text 3|–|–|

#### 4.1.13.2 Function Set-up Q3-2 Open-loop Settings

**Table 8: Q3-2 Open-loop Settings**

||**Q3-2 Open-loop settings**|
|---|---|
|**Q3-20 Digital reference**|**Q3-21 Analog reference**|
|Parameter3-02 Minimum Reference|Parameter3-02 Minimum Reference|
|Parameter3-03 Maximum Reference|Parameter3-03 Maximum Reference|
|Parameter3-10 Preset Reference|Parameter6-10 Terminal 53 Low Voltage|
|Parameter5-13 Terminal 29 Digital Input|Parameter6-11 Terminal 53 High Voltage|
|Parameter5-14 Terminal 32 Digital Input|Parameter6-14 Terminal 53 Low Ref./Feedb. Value|
|Parameter5-15 Terminal 33 Digital Input|Parameter6-15 Terminal 53 High Ref./Feedb. Value|

#### 4.1.13.3 Function Set-up Q3-3 Closed-loop Settings

**Table 9: Q3-3 Closed-loop Settings**

|**Q3-3 C**|**losed-loop Settings**|
|---|---|
|**Q3-30 Feedback settings**|**Q3-31 PID settings**|
|Parameter1-00 Configuration Mode|Parameter20-81 PID Normal/Inverse Control|
|Parameter20-12 Reference/Feedback Unit|Parameter20-82 PID Start Speed [RPM]|
|Parameter3-02 Minimum Reference|Parameter20-21 Setpoint 1|
|Parameter3-03 Maximum Reference|Parameter20-93 PID Proportional Gain|
|Parameter6-20 Terminal 54 Low Voltage|Parameter20-94 PID Integral Time|
|Parameter6-21 Terminal 54 High Voltage|–|
|Parameter6-24 Terminal 54 Low Ref./Feedb. Value|–|
|Parameter6-25 Terminal 54 High Ref./Feedb. Value|–|
|Parameter6-00 Live Zero Timeout Time|–|
|Parameter6-01 Live Zero Timeout Function|–|

### 4.1.14 Quick Menu, Q4 SmartStart

SmartStart runs automatically on the 1st power-up of the drive or after a reset to factory settings. SmartStart guides users through a series of steps to ensure correct and most efficient motor control. SmartStart can also be started directly via the Quick Menu.

<span id="page-40"></span>

The following settings are available via SmartStart:

- Single pump/motor: In open loop or closed loop.

- Motor alternation: 2 motors share 1 drive.

- Basic cascade control: Speed control of a single pump in a multi-pump system. For example, this can be a cost-effective solution in booster sets.

- Master/follower: Control of up to 8 drives and pumps to ensure smooth operation of the overall pump system.

### 4.1.15 Main Menu Mode

Press [ _Main Menu_ ] to enter the main menu mode. The readout in the following illustration appears on the display. The middle and bottom sections in the display show a list of parameter groups, which can be selected by toggling the [▲] and [▼] keys.

|1107 RPM          3.84 A|1(1)|6.13|
|---|---|---|
|Main Menu<br>0-** Operation/Display||e30bp06|
|1-** Load/Motor|||
|2-** Brakes|||
|3-** References/Ramps|||

**Figure 17: Main Menu Mode**

Each parameter has a name and number which remain the same regardless of the programming mode. In the main menu mode, the parameters are divided into groups. The 1st digit of the parameter number (from the left) indicates the parameter group number.

All parameters can be changed in the Main Menu. However, depending on the choice of configuration (parameter 1-00 Configuration Mode), some parameters can be hidden. For example, open loop hides all the PID parameters, and other enabled options make more parameter groups visible.

### 4.1.16 Parameter Selection

In the main menu mode, the parameters are divided into groups. Select a parameter group with the navigation keys.

After selecting a parameter group, select a parameter with the navigation keys.

The middle section on the display shows the parameter number and name, and the selected parameter value.

|740RPM|10.64A|1 [1]|7.10|
|---|---|---|---|
|Basic  Settings||0-0*|p06|
|0 -01 Language|||e30b|
|[0] English||||

**Figure 18: Parameter Selection**

### 4.1.17 Changing Data

The procedure for changing data in the quick menu mode and the main menu mode is the same. Press [ _OK_ ] to change the selected parameter.

The procedure for changing data depends on whether the selected parameter represents a numeric data value or a text value.

<span id="page-41"></span>

### 4.1.18 Changing a Text Value

If the selected parameter is a text value, change the text value with the [▲] [▼] keys.

Place the cursor on the value to save and press [ _OK_ ].

|740RPM|10.64 A|1 [1]|
|---|---|---|
|Basic Settings||0-0*|
|0 -01  Language|||
|[0]  English|||

|e30bp068.11|
|---|

**Figure 19: Changing a Text Value**

### 4.1.19 Changing a Data Value

If the selected parameter shows a numeric data value, change the selected data value with the [◄] [►] and the [▲] [▼] navigation keys. Press the [◄] [►] keys to move the cursor horizontally.

![](_img/p0041-09.png){width=682px}

**Figure 20: Changing a Data Value**

Press the [▲] [▼] keys to change the data value. [▲] increases the data value, and [▼] decreases the data value. Place the cursor on the value to save and press [ _OK_ ].

![](_img/p0041-12.png){width=682px}

**Figure 21: Saving a Data Value**

### 4.1.20 Infinitely Variable Change of Numeric Data Value

If the selected parameter shows a numeric data value, select a digit with [◄] [►].

<span id="page-42"></span>

![](_img/p0042-01.png){width=227px}

**Figure 22: Selecting a Digit**

Change the selected digit infinitely variably with [▲] [▼]. The cursor indicates the selected digit. Place the cursor on the digit to save and press [ _OK_ ].

|957 RPM<br>11.58A|1 (1)|72.10|
|---|---|---|
|Start Adjustments|1-7*|bp0|
|1-71  High starting torque time||e30|
|0.   s<br>4|||

**Figure 23: Saving**

### 4.1.21 Value, Step by Step

Certain parameters can be changed step by step. This applies to:

- Parameter 1-20 Motor Power [kW].

- Parameter 1-22 Motor Voltage.

- Parameter 1-23 Motor Frequency.

The parameters are changed both as a group of numeric data values and as numeric data values that are infinitely varying.

### 4.1.22 Readout and Programming of Indexed Parameters

Parameters are indexed when placed in a rolling stack. Parameter 15-30 Fault Log: Error Code to parameter 15-32 Alarm Log: Time contain a fault log, which can be read out. Select a parameter, press [ _OK_ ], and press the [▲] [▼] keys to scroll through the value log.

### 4.1.23 Changing Values of Indexed Parameters

Change parameter 3-10 Preset Reference as an example.

###### Procedure

**1.** Select the parameter, press [ _OK_ ], and press [▲] [▼] to scroll through the indexed values.

**2.** To change the parameter value, select the indexed value and press [ _OK_ ].

**3.** Change the value by pressing [▲] [▼].

**4.** Press [ _OK_ ] to accept the new setting.

**5.** Press [ _Cancel_ ] to abort. Press [ _Back_ ] to leave the parameter.

<span id="page-43"></span>

## 4.2 The Numerical Control Panel

### 4.2.1 Overview of the Numerical LCP

![](_img/p0043-03.png){width=265px}

**Figure 24: NLCP**

- **1** Numeric display.

   - **2** Menu keys and indicator lights - changing parameters and switching between display functions.

- **3** Navigation keys and indicator lights. **4** Operation keys and indicator lights.

###### Display line

Status messages showing icons and numeric value.

###### Indicator lights

- Green LED/On: indicates if control section is on.

- Yellow LED/Wrn: indicates a warning.

- Flashing red LED/Alarm: indicates an alarm.

### 4.2.2 LCP Keys, Numerical LCP

The control keys are divided into functions. The keys below the display and indicator lights are used for parameter setup, including option of display indication during normal operation.

<span id="page-44"></span>

**Table 10: LCP Keys and Description**

![](_img/p0044-02.png){width=705px}

*Figure 25: Status Mode*

*Figure 26: Alarm*

*Figure 27: Main Menu/Quick Setup*

**Local control keys:** Local control keys are at the bottom of the control panel.

<span id="page-45"></span>

**Table 11: Local Control Keys and Description**

|**LCP keys**|**Description**|
|---|---|
|[_Hand On_]|Enables control of the drive via the LCP.<br>[_Hand On_] also starts the motor, and it is now possible to enter<br>the motor speed data with the navigation keys. The key can be se-<br>lected as[1] Enableor[0] Disable via parameter 0-40 [Hand on]<br>Key on LCP.<br>External stop signals activated with control signals or a fieldbus<br>override a start command via the LCP.<br>The following control signals are still active when [_Hand On_] is acti-<br>vated:<br>l<br>[_Hand On_] - [_Off_] - [_Auto On_]<br>l<br>Reset<br>l<br>Coast stop inverse<br>l<br>Reversing<br>l<br>Setup select lsb - Setup select msb<br>l<br>Stop command from serial communication<br>l<br>Quick stop<br>l<br>DC brake|
|[_Off_]|Stops the connected motor. The key can be selected as[1] Enable<br>or[0] Disable via parameter 0-41 [Off] Key on LCP.<br>If the external stop function is not selected and the_[Off]_key is in-<br>active, the motor can be stopped by disconnecting the voltage.|
|[_Auto On_]|Enables the drive to be controlled via the control terminals and/or<br>serial communication.<br>When a start signal is applied on the control terminals and/or the<br>bus, the drive starts. The key can be selected as[1] Enableor[0]<br>Disablevia parameter0-42 [Auto on] Key on LCP.|
||**NOTE:**An active HAND-OFF-AUTO signal via the digital inputs has<br>higher priority than the control keys [_Hand On_] – [_Auto On_].|
|[_Reset_]|Is used for resetting the drive after an alarm (trip). It can be se-<br>lected as[1] Enableor[0] Disable via parameter 0-43 [Reset] key<br>on LCP.|

## 4.3 Restoring Factory Default Settings

### 4.3.1 Restoring Factory Default Settings Using the Recommended Initialization

**NOTICE**

- **LOSS OF DATA** Restoring default settings results in a loss of programming, motor data, localization, and monitoring records. l To create a backup, upload data to the LCP before initialization.

**1.** Press [ _Main Menu_ ] twice to access parameters.

**2.** Go to parameter 14-22 Operation Mode and press [ _OK_ ].

<span id="page-46"></span>

Parameter 14-22 Operation Mode does not reset the following settings:

   - ¢ Running hours.

   - ¢ Serial communication options.

   - ¢ Personal menu settings.

   - ¢ Fault log, alarm log, and other monitoring functions.

**3.** Scroll to _Initialization_ and press [ _OK_ ].

**4.** Remove power to the unit and wait for the display to turn off.

**5.** Apply power to the unit. Default parameter settings are restored during start-up. Start-up takes slightly longer than normal.

**6.** After _alarm 80, Drive initialized_ appears, press [ _Reset_ ].

### 4.3.2 Restoring Factory Default Settings Using Manual Initialization

**NOTICE**

##### LOSS OF DATA

Restoring default settings results in a loss of programming, motor data, localization, and monitoring records.

l To create a backup, upload data to the LCP before initialization.

**NOTE:** A manual initialization also resets serial communication, RFI filter settings, and fault log settings.

###### Procedure

**1.** Remove power to the unit and wait for the display to turn off.

**2.** Press and hold [ _Status_ ], [ _Main Menu_ ], and [ _OK_ ] simultaneously while applying power to the unit (approximately 5 s or until an audible click sounds and the fan starts).

Manually initializing does not reset the following parameter settings:

- ¢ Parameter 15-00 Operating Hours

- ¢ Parameter 15-03 Power Up's

- ¢ Parameter 15-04 Over Temp's

- ¢ Parameter 15-05 Over Volt's

Start-up takes slightly longer than normal.

### 4.3.3 Resetting all Parameters

**1.** Press [ _Hand on_ ]+[ _OK_ ]+[ _Reset_ ] simultaneously.

<span id="page-47"></span>

![](_img/p0047-01.png){width=638px}

 All parameters are reset and the security file is deleted.

<span id="page-48"></span>
