# 5 How to Program

## 5.1 The Graphical Local Control Panel

### 5.1.1 Overview of the LCP

Easily program the drive via the local control panel (LCP).

![](_img/p0026-05.png){width=682px}

**Figure 9: The LCP**

- 1 Graphical display with status lines. 2 Menu keys and indicator lights - changing parameters and switching between display functions.

- 3 Navigation keys and indicator lights. a Status line: Status message showing icons and graphics.

   - 4 Operation keys and indicator lights. b Line 1–2: Operator data lines showing data defined or selected. Add up to 1 extra line by pressing [Status].

- c Status line: Status messages showing text.

The LCP display can show up to 5 items of operating data while showing _Status_ .

NOTE: If start-up is delayed, the LCP shows the INITIALIZING message until it is ready. Adding or removing options can delay the start-up.

<span id="page-27"></span>

### 5.1.2 LCD Display

The display has backlight and a total of 6 alpha-numeric lines. The display lines show the direction of rotation (arrow), the selected setup, and the programming setup. The display is divided into 3 sections.

##### Top section

The top section shows up to 2 measurements in normal operating status.

NOTE: The EM-x number in the middle of the top line indicates the active setup in parameter groups 24-0x Emergency Mode and 24-4x Emergency Mode 2. The active emergency mode setup can also be read in parameter 0-17 Active Emergency Setup.

##### Middle section

The top line shows up to 5 measurements with related unit, regardless of status (except in the case of alarm/warning).

##### Bottom section

The bottom section always shows the state of the drive in _Status_ mode.

![](_img/p0027-10.png){width=682px}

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

<span id="page-28"></span>

On Warn. Alarm

**Figure 11: Indicator Lights**

### 5.1.3 LCP Keys

##### Control keys

The control keys are divided into functions. The keys below the display and indicator lights are used for parameter setup, including option of display indication during normal operation.

**Table 2: LCP Keys and Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LCP keys</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[Status]</td><td>Indicates the status of the drive and/or the motor.<br>Select between 3 different readouts by pressing [Status]: 5 line readouts, 4 line readouts, or smart logic control.<br>Press [Status] for selecting the mode of display or for changing back to display mode from either the quick menu mode, the main menu mode, or the alarm mode. Also use [Status] to toggle single or double readout mode.</td></tr>
<tr><td>[Quick Menu]</td><td>Allows quick access to different quick menus such as:<br>• My personal menu<br>• Quick set-up<br>• SmartStart<br>• Changes made<br>• Loggings<br>Press [Quick Menu] to program the parameters belonging to the Quick Menu. It is possible to switch directly between quick menu mode and main menu mode.</td></tr>
<tr><td>[Main Menu]</td><td>Use the main menu for programming all parameters. It is possible to switch directly between main menu mode and quick menu mode. Parameter shortcut can be car-ried out by pressing down [Main Menu] for 3 s. The parameter shortcut allows di-rect access to any parameter.</td></tr>
<tr><td>[Alarm Log]</td><td>Shows an alarm list of the 5 latest alarms (numbered A1–A5). To obtain more details about an alarm, press the navigation keys to maneuver to the alarm number and press [OK]. Information about the condition of the drive before it enters the alarm mode is shown.</td></tr>
<tr><td>[Back]</td><td>Returns to the previous step or layer in the navigation structure.</td></tr>
<tr><td>[Cancel]</td><td>Last change or command is canceled as long as the display has not been changed.</td></tr>
<tr><td>[Info]</td><td>Supplies information about a command, parameter, or function in any display win-dow. [Info] provides detailed information whenever help is needed. Exit info mode by pressing either [Info], [Back], or [Cancel].</td></tr>
<tr><td>Navigation keys</td><td>The 4 navigation keys are used to navigate between the different options available in Quick Menu, Main Menu, and Alarm Log. Press the keys to move the cursor.</td></tr>
<tr><td>[OK]</td><td>Press to select a parameter marked by the cursor and to enable the change of a pa-rameter.</td></tr>
</table>
</div>

<span id="page-29"></span>

##### Local control keys

Local control keys are at the bottom of the control panel.

**Table 3: Local Control Keys and Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LCP keys</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[Hand On]</td><td>Enables control of the drive via the LCP.<br>[Hand On] also starts the motor, and it is now possible to enter the motor speed data with the navigation keys. The key can be selected as [1] Enable or [0] Disable via parameter 0-40 [Hand On] Key on LCP.<br>External stop signals activated with control signals or a fieldbus override a start command via the LCP.<br>The following control signals are still active when [Hand On] is activated:<br>• [Hand On] - [Off] - [Auto On]<br>• Reset<br>• Coast stop inverse<br>• Setup select bit 0 - Setup select bit 1<br>• Stop command from serial communication<br>• Quick stop<br>• DC brake</td></tr>
<tr><td>[Off]</td><td>Stops the connected motor. The key can be selected as [1] Enable or [0] Disable via parameter 0-41 [Off] Key on LCP. If the external stop function is not selected and the [Off] key is inactive, the motor can be stopped by disconnecting the voltage.</td></tr>
<tr><td>[Auto On]</td><td>Enables the drive to be controlled via the control terminals and/or installed com-munication ports.<br>When a start signal is applied on the control terminals and/or the bus, the drive starts. The key can be selected as [1] Enable or [0] Disable via parameter 0-42 [Auto On] Key on LCP.<br>NOTE: An active HAND-OFF-AUTO signal via the digital inputs has higher priority than the control keys [Hand On] – [Auto On].</td></tr>
<tr><td>[Reset]</td><td>Use [Reset] for resetting the drive after an alarm (trip). It can be selected as [1] En-able or [0] Disable via parameter 0-43 [Reset] Key on LCP.<br>The parameter shortcut can be carried out be pressing down the [Main Menu] key for 3 s. The parameter shortcut provides direct access to any parameter.</td></tr>
</table>
</div>

### 5.1.4 Quick Transfer of Parameter Settings between Multiple Drives

When setup of a drive is completed, store the data in the LCP. Then connect the LCP to another drive and copy the parameter settings to the new drive.

### 5.1.5 Transferring Data

#### 5.1.5.1 Transferring Data from the Drive to the LCP

1. Go to parameter 0-50 LCP Copy.

2. Press [ _OK_ ]

3. Select [1] All to LCP.

4. Press [ _OK_ ].

<span id="page-30"></span>

#### 5.1.5.2 Transferring Data from the LCP to the Drive

1. Go to parameter 0-50 LCP Copy.

2. Press [ _OK_ ].

3. Select [2] All from LCP.

4. Press [ _OK_ ].

### 5.1.6 Display Mode

In normal operation, up to 5 different operating variables can be indicated continuously in the middle section: 1.1, 1.2, and 1.3, as well as 2 and 3.

### 5.1.7 Display Mode - Selection of Readouts

It is possible to toggle between 3 status readout screens by pressing [ _Status_ ].

Operating variables with different formatting are shown in each status view (status view I, status view II, and status view III).

Refer to <u>Table 4</u> to see the measurements that can be linked to each of the operating variables. When options are mounted, more measurements are available.

Define the links:

- Parameter 0-20 Display Line 1.1 Small.

- Parameter 0-21 Display Line 1.2 Small.

- Parameter 0-22 Display Line 1.3 Small.

- Parameter 0-23 Display Line 2 Large.

- Parameter 0-24 Display Line 3 Large.

Each readout parameter selected in parameter 0-20 Display Line 1.1 Small to parameter 0-24 Display Line 3 Large has its own scale and digits after a possible decimal point. The larger the numeric value of parameter is, the fewer digits are shown after the decimal point. Example: Current readout 5.25 A, 15.2 A, 105 A.

**Table 4: Units**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Operating variable</strong></th><th><strong>Unit</strong></th></tr>
<tr><td>Parameter 16-00 Control Word</td><td>hex</td></tr>
<tr><td>Parameter 16-01 Reference [Unit]</td><td>[Unit]</td></tr>
<tr><td>Parameter 16-02 Reference [%]</td><td>%</td></tr>
<tr><td>Parameter 16-03 Status Word</td><td>hex</td></tr>
<tr><td>Parameter 16-05 Main Actual Value [%]</td><td>%</td></tr>
<tr><td>Parameter 16-06 Actual Position</td><td></td></tr>
<tr><td>Parameter 16-09 Custom Readout</td><td></td></tr>
<tr><td>Parameter 16-10 Power [kW]</td><td>[kW]</td></tr>
<tr><td>Parameter 16-11 Power [hp]</td><td>[hp]</td></tr>
<tr><td>Parameter 16-12 Motor Voltage</td><td>[V]</td></tr>
<tr><td>Parameter 16-13 Frequency</td><td>[Hz]</td></tr>
<tr><td>Parameter 16-14 Motor current</td><td>[A]</td></tr>
<tr><td>Parameter 16-15 Frequency [%]</td><td>%</td></tr>
<tr><td>Parameter 16-16 Torque [Nm]</td><td>Nm</td></tr>
</table>
</div>

<span id="page-31"></span>

**Table 4: Units -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Operating variable</strong></th><th><strong>Unit</strong></th></tr>
<tr><td>Parameter 16-17 Speed [RPM]</td><td>[RPM]</td></tr>
<tr><td>Parameter 16-18 Motor Thermal</td><td>%</td></tr>
<tr><td>Parameter 16-20 Motor Angle</td><td></td></tr>
<tr><td>Parameter 16-21 Torque [%] High Res.</td><td>%</td></tr>
<tr><td>Parameter 16-22 Torque [%]</td><td>%</td></tr>
<tr><td>Parameter 16-23 Motor Shaft Power [kW]</td><td>kW</td></tr>
<tr><td>Parameter 16-24 Calibrated Stator Resistance</td><td>Ω</td></tr>
<tr><td>Parameter 16-25 Torque [Nm] High</td><td>Nm</td></tr>
<tr><td>Parameter 16-30 DC Link Voltage</td><td>V</td></tr>
<tr><td>Parameter 16-32 Brake Energy /s</td><td>kW</td></tr>
<tr><td>Parameter 16-33 Brake Energy Average</td><td>kW</td></tr>
<tr><td>Parameter 16-34 Heatsink Temp.</td><td>°C</td></tr>
<tr><td>Parameter 16-35 Inverter Thermal</td><td>%</td></tr>
<tr><td>Parameter 16-36 Inv. Nom. Current</td><td>A</td></tr>
<tr><td>Parameter 16-37 Inv. Max. Current</td><td>A</td></tr>
<tr><td>Parameter 16-38 SL Controller State (This is an array parameter with the selections 16-38.0–16-38.3).</td><td></td></tr>
<tr><td>Parameter 16-39 Control Card Temp.</td><td>°C</td></tr>
<tr><td>Parameter 16-40 Logging Buffer Full</td><td></td></tr>
<tr><td>Parameter 16-42 Service Log Counter</td><td></td></tr>
<tr><td>Parameter 16-43 Timed Actions Status</td><td></td></tr>
<tr><td>Parameter 16-45 Motor Phase U Current</td><td>A</td></tr>
<tr><td>Parameter 16-46 Motor Phase V Current</td><td>A</td></tr>
<tr><td>Parameter 16-47 Motor Phase W Current</td><td>A</td></tr>
<tr><td>Parameter 16-48 Speed Ref. After Ramp [RPM]</td><td>RPM</td></tr>
<tr><td>Parameter 16-49 Current Fault Source</td><td></td></tr>
<tr><td>Parameter 16-50 External Reference</td><td></td></tr>
<tr><td>Parameter 16-51 Pulse Reference</td><td></td></tr>
<tr><td>Parameter 16-52 Feedback[Unit]</td><td>[Unit]</td></tr>
<tr><td>Parameter 16-53 Digi Pot Reference</td><td></td></tr>
<tr><td>Parameter 16-57 Feedback [RPM]</td><td>RPM</td></tr>
<tr><td>Parameter 16-60 Digital Input</td><td>bin</td></tr>
<tr><td>Parameter 16-61 Terminal 53 Switch Setting</td><td>V</td></tr>
<tr><td>Parameter 16-62 Analog Input 53</td><td></td></tr>
<tr><td>Parameter 16-63 Terminal 54 Switch Setting</td><td>V</td></tr>
<tr><td>Parameter 16-64 Analog Input 54</td><td></td></tr>
<tr><td>Parameter 16-65 Analog Output 42 [mA]</td><td>[mA]</td></tr>
</table>
</div>

<span id="page-32"></span>

**Table 4: Units -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Operating variable</strong></th><th><strong>Unit</strong></th></tr>
<tr><td>Parameter 16-66 Digital Output [bin]</td><td>[bin]</td></tr>
<tr><td>Parameter 16-67 Pulse Input #29 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Parameter 16-68 Freq. Input #33 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Parameter 16-69 Pulse Output #27 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Parameter 16-70 Pulse Output #29 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Parameter 16-71 Relay Output [bin]</td><td></td></tr>
<tr><td>Parameter 16-72 Counter A</td><td></td></tr>
<tr><td>Parameter 16-73 Counter B</td><td></td></tr>
<tr><td>Parameter 16-74 Prec. Stop Counter</td><td></td></tr>
<tr><td>Parameter 16-80 Fieldbus CTW 1</td><td>hex</td></tr>
<tr><td>Parameter 16-82 Fieldbus REF 1</td><td>hex</td></tr>
<tr><td>Parameter 16-84 Comm. Option STW</td><td>hex</td></tr>
<tr><td>Parameter 16-85 FC Port CTW 1</td><td>hex</td></tr>
<tr><td>Parameter 16-86 FC Port REF 1</td><td>hex</td></tr>
<tr><td>Parameter 16-87 Bus Readout Alarm/Warning (This is an array pa-rameter with the selections 16-87.0–16.87.2).</td><td></td></tr>
<tr><td>Parameter 16-88 Fieldbus Torque FF.</td><td></td></tr>
<tr><td>Parameter 16-89 Configurable Alarm/Warning Word</td><td></td></tr>
<tr><td>Parameter 16-90 Alarm Word</td><td>hex</td></tr>
<tr><td>Parameter 16-92 Warning Word</td><td>hex</td></tr>
<tr><td>Parameter 16-93 Warning Word 2</td><td>hex</td></tr>
<tr><td>Parameter 16-94 Ext. Status Word</td><td>hex</td></tr>
<tr><td>Parameter 16-95 Ext. Status Word 2</td><td>hex</td></tr>
<tr><td>Parameter 16-96 Maintenance Word</td><td>hex</td></tr>
<tr><td>Parameter 16-97 Alarm Word 3</td><td>hex</td></tr>
<tr><td>Parameter 16-98 Warning Word 3</td><td>hex</td></tr>
</table>
</div>

### 5.1.8 Status Views

#### 5.1.8.1 Status View I

The readout state is standard after start-up or initialization. Press [Info] to obtain information about the units linked to the shown operating variables (1.1, 1.2, 1.3, 2, and 3). See the operating variables in the following illustration.

<span id="page-33"></span>

![](_img/p0033-01.png){width=682px}

**Figure 12: Status View I**

#### 5.1.8.2 Status View II

See the operating variables (1.1, 1.2, 1.3, and 2) shown in the following illustration. In the example, speed, motor current, motor power, and frequency are selected in the 1st and 2nd lines.

![](_img/p0033-05.png){width=682px}

**Figure 13: Status View II**

#### 5.1.8.3 Status View III

This state shows the event and action of the smart logic control.

![](_img/p0033-09.png){width=682px}

**Figure 14: Status View III**

### 5.1.9 Parameter Setup

The drive can be used for practically all assignments. The drive offers 2 programming modes:

- Main menu mode

- Quick menu mode

<span id="page-34"></span>

Main menu mode provides access to all parameters.

Quick menu mode enables operation of the drive by setting only a few basic parameters.

Parameters can be changed in either main menu mode or quick menu mode.

### 5.1.10 Quick Menu Key Functions

Press [ _Quick Menu_ ] to enter a list of different areas contained in the Quick Menu.

|0RPM                              0.00A                                1(1)|6.10|
|---|---|
|Quick Menus|c91|
|Q1 My Personal Menu|e30b|
|Q2 Quick Setup||
|Q4 Smart Setup||
|Q5 Changes Made||

**Figure 15: Quick Menus**

Select _Q1 My Personal Menu_ to show the selected personal parameters. These parameters are selected in parameter 0-25 My Personal Menu. Up to 50 different parameters can be added in this menu.

Select _Q2 Quick Setup_ to go through a selection of parameters to get the motor running almost optimally. The default settings for the other parameters consider the required control functions and the configuration of signal inputs/outputs (control terminals).

Parameters are selected via the navigation keys. The parameters in <u>Table 5</u> are accessible.

**Table 5: Selection of Parameter**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>Parameter 0-01 Language</td><td>Select the language. Default is [0] English.</td></tr>
<tr><td>Parameter 1-20 Motor Power [kW]</td><td>[kW]</td></tr>
<tr><td>Parameter 1-22 Motor Voltage</td><td>[V]</td></tr>
<tr><td>Parameter 1-23 Motor Frequency</td><td>[Hz]</td></tr>
<tr><td>Parameter 1-24 Motor Current</td><td>[A]</td></tr>
<tr><td>Parameter 1-25 Motor Nominal Speed</td><td>[RPM]</td></tr>
<tr><td>Parameter 5-12 Terminal 27 Digital Input</td><td>[0] No function</td></tr>
<tr><td>Parameter 1-29 Automatic Motor Adaptation (AMA)</td><td>[1] Enable complete AMA</td></tr>
<tr><td>Parameter 3-02 Minimum Reference</td><td>[RPM]</td></tr>
<tr><td>Parameter 3-03 Maximum Reference</td><td>[RPM]</td></tr>
<tr><td>Parameter 3-41 Ramp 1 Ramp Up Time</td><td>[s]</td></tr>
<tr><td>Parameter 3-42 Ramp 1 Ramp Down Time</td><td>[s]</td></tr>
<tr><td>Parameter 3-13 Reference Site</td><td>Select whether to control the drive via digital inputs, LCP, or re-mote control.</td></tr>
</table>
</div>

_1) If terminal 27 is set to_ [0] No operation _, no connection to +24 V on terminal 27 is necessary._

Select _Changes made_ to get the information about:

- The last 10 changes. Use the [▲] [▼] navigation keys to scroll between the last 10 changed parameters.

- The changes made since default setting.

<span id="page-35"></span>

Select _Loggings_ to get information about the shown line readouts. The information is shown as graphs. Only parameters selected in parameter 0-20 Display Line 1.1 Small and parameter 0-24 Display Line 3 Large can be viewed. It is possible to store up to 120 samples in the memory for later reference.

### 5.1.11 Initial Commissioning

The easiest way of carrying out the initial commissioning is be pressing [ _Quick Menu_ ] and following the quick setup procedure using LCP 102. Read the procedure from left to right. The example applies to an open-loop application.

**Table 6: Quick Setup Procedure**

![](_img/p0035-05.png){width=698px}

<span id="page-36"></span>

**Table 6: Quick Setup Procedure -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Press</strong></th></tr>
<tr><td>Parameter 1-29 Automatic Motor Adaptation (AMA)</td><td></td><td>Set the desired AMA function. Enabling com-plete AMA is recom-mended.</td><td></td><td></td></tr>
<tr><td>Parameter 3-02 Minimum Reference</td><td></td><td>Set the minimum speed of the motor shaft.</td><td></td><td></td></tr>
<tr><td>Parameter 3-03 Maximum Reference</td><td></td><td>Set the maximum speed of the motor shaft.</td><td></td><td></td></tr>
<tr><td>Parameter 3-41 Ramp 1 Ramp Up Time</td><td></td><td>Set the ramp-up time with reference to syn-chronous motor speed, ns.</td><td></td><td></td></tr>
<tr><td>Parameter 3-42 Ramp 1 Ramp Down Time</td><td></td><td>Set the ramp-down time with reference to syn-chronous motor speed, ns.</td><td></td><td></td></tr>
<tr><td>Parameter 3-13 Reference Site</td><td></td><td>Set the site from where the reference must work.</td><td></td><td></td></tr>
</table>
</div>

Another easy way of commissioning the drive is by using the smart application setup (SAS), which can also be found by pressing [ _Quick Menu_ ]. To set up the applications listed, follow the instructions on the successive screens.

The [ _Info_ ] key can be used throughout the SAS to see help information for various selections, settings, and messages. The following 3 applications are included:

- Mechanical brake.

- Conveyor.

- Pump/fan.

The following fieldbuses can be selected:

- PROFIBUS.

- PROFINET.

- DeviceNet.

- EtherNet/IP.

NOTE: The drive ignores any start conditions when SAS is active.

<span id="page-37"></span>

NOTE: The smart setup runs automatically on the 1st power-up of the drive or after a reset to factory settings. If no action is taken, the SAS screen automatically disappears after 10 minutes.

### 5.1.12 Main Menu Mode

Press [ _Main Menu_ ] to enter the main menu mode. The readout in the following illustration appears on the display. The middle and bottom sections in the display show a list of parameter groups, which can be selected by toggling the [▲] and [▼] keys.

|1107 RPM          3.84 A|1(1)|6.13|
|---|---|---|
|Main Menu||p06|
|0-** Operation/Display||e30b|
|1-** Load/Motor|||
|2-** Brakes|||
|3-** References/Ramps|||

**Figure 16: Main Menu Mode**

Each parameter has a name and number which remain the same regardless of the programming mode. In the main menu mode, the parameters are divided into groups. The 1st digit of the parameter number (from the left) indicates the parameter group number.

All parameters can be changed in the Main Menu. However, depending on the choice of configuration (parameter 1-00 Configuration Mode), some parameters can be hidden. For example, open loop hides all the PID parameters, and other enabled options make more parameter groups visible.

### 5.1.13 Parameter Selection

In the main menu mode, the parameters are divided into groups. Select a parameter group with the navigation keys.

After selecting a parameter group, select a parameter with the navigation keys.

The middle section on the display shows the parameter number and name, and the selected parameter value.

|740RPM|10.64A|1 [1]|7.10|
|---|---|---|---|
|Basic  Settings||0-0*|p06|
|0 -01 Language|||e30b|
|[0] English||||

**Figure 17: Parameter Selection**

### 5.1.14 Changing Data

The procedure for changing data in the quick menu mode and the main menu mode is the same. Press [ _OK_ ] to change the selected parameter.

The procedure for changing data depends on whether the selected parameter represents a numeric data value or a text value.

### 5.1.15 Changing a Text Value

If the selected parameter is a text value, change the text value with the [▲] [▼] keys.

Place the cursor on the value to save and press [ _OK_ ].

<span id="page-38"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>740RPM</td><td>10.64 A 1 [1]</td></tr>
<tr><td>Basic Settings</td><td>0-0*</td></tr>
<tr><td colspan="2">0 -01 Language<br>[0] English</td></tr>
</table>
</div>

|e30bp068.11|
|---|

**Figure 18: Changing a Text Value**

### 5.1.16 Changing a Data Value

If the selected parameter shows a numeric data value, change the selected data value with the [◄] [►] and the [▲] [▼] navigation keys. Press the [◄] [►] keys to move the cursor horizontally.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>113 RPM</td><td>1.78 A</td><td>1(1)</td></tr>
<tr><td>Load depen. setting</td><td></td><td>1- 6*</td></tr>
<tr><td>1 - 60 Low speed load</td><td></td><td></td></tr>
<tr><td>c ompensation</td><td></td><td></td></tr>
<tr><td>100%</td><td></td><td></td></tr>
</table>
</div>

|e30bp069.10|
|---|

**Figure 19: Changing a Data Value**

Press the [▲] [▼] keys to change the data value. [▲] increases the data value, and [▼] decreases the data value. Place the cursor on the value to save and press [ _OK_ ].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>729RPM</td><td>6.21A 1(1)</td></tr>
<tr><td>Load depen. setting</td><td>1- 6*</td></tr>
<tr><td colspan="2">1 - 60 Low speed load<br>co mpensation<br>16 0%</td></tr>
</table>
</div>

|e30bp070.10|
|---|

**Figure 20: Saving a Data Value**

### 5.1.17 Infinitely Variable Change of Numeric Data Value

If the selected parameter shows a numeric data value, select a digit with [◄] [►].

![](_img/p0038-15.png){width=682px}

**Figure 21: Selecting a Digit**

Change the selected digit infinitely variably with [▲] [▼]. The cursor indicates the selected digit. Place the cursor on the digit to save and press [ _OK_ ].

<span id="page-39"></span>

![](_img/p0039-01.png){width=682px}

**Figure 22: Saving**

### 5.1.18 Value, Step by Step

Certain parameters can be changed step by step. This applies to:

- Parameter 1-20 Motor Power [kW].

- Parameter 1-22 Motor Voltage.

- Parameter 1-23 Motor Frequency.

The parameters are changed both as a group of numeric data values and as numeric data values that are infinitely varying.

### 5.1.19 Readout and Programming of Indexed Parameters

Parameters are indexed when placed in a rolling stack. Parameter 15-30 Fault Log: Error Code to parameter 15-32 Alarm Log: Time contain a fault log, which can be read out. Select a parameter, press [ _OK_ ], and press the [▲] [▼] keys to scroll through the value log.

### 5.1.20 Changing Values of Indexed Parameters

Change parameter 3-10 Preset Reference as an example.

###### Procedure

1. Select the parameter, press [ _OK_ ], and press [▲] [▼] to scroll through the indexed values.

2. To change the parameter value, select the indexed value and press [ _OK_ ].

3. Change the value by pressing [▲] [▼].

4. Press [ _OK_ ] to accept the new setting.

5. Press [ _Cancel_ ] to abort. Press [ _Back_ ] to leave the parameter.

<span id="page-40"></span>

## 5.2 The Numerical Control Panel

### 5.2.1 Overview of the Numerical LCP

![](_img/p0040-03.png){width=264px}

**Figure 23: NLCP**

- 1 Numeric display. 2 Menu keys and indicator lights - changing parameters and switching between display functions.

- 3 Navigation keys and indicator lights. 4 Operation keys and indicator lights.

###### Display line

Status messages showing icons and numeric value.

###### Indicator lights

- Green LED/On: indicates if control section is on.

- Yellow LED/Wrn: indicates a warning.

- Flashing red LED/Alarm: indicates an alarm.

### 5.2.2 LCP Keys, Numerical LCP

The control keys are divided into functions. The keys below the display and indicator lights are used for parameter setup, including option of display indication during normal operation.

<span id="page-41"></span>

**Table 7: LCP Keys and Description**

![](_img/p0041-02.png){width=698px}

*Figure 24: Status Mode*

*Figure 25: Alarm*

*Figure 26: Main Menu/Quick Setup*

**Local control keys:** Local control keys are at the bottom of the control panel.

<span id="page-42"></span>

**Table 8: Local Control Keys and Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LCP keys</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[Hand On]</td><td>Enables control of the drive via the LCP.<br>[Hand On] also starts the motor, and it is now possible to enter the motor speed data with the navigation keys. The key can be se-lected as [1] Enable or [0] Disable via parameter 0-40 [Hand on] Key on LCP.<br>External stop signals activated with control signals or a fieldbus override a start command via the LCP.<br>The following control signals are still active when [Hand On] is acti-vated:<br>• [Hand On] - [Off] - [Auto On]<br>• Reset<br>• Coast stop inverse<br>• Reversing<br>• Setup select lsb - Setup select msb<br>• Stop command from serial communication<br>• Quick stop<br>• DC brake</td></tr>
<tr><td>[Off]</td><td>Stops the connected motor. The key can be selected as [1] Enable or [0] Disable via parameter 0-41 [Off] Key on LCP.<br>If the external stop function is not selected and the [Off] key is in-active, the motor can be stopped by disconnecting the voltage.</td></tr>
<tr><td>[Auto On]</td><td>Enables the drive to be controlled via the control terminals and/or serial communication.<br>When a start signal is applied on the control terminals and/or the bus, the drive starts. The key can be selected as [1] Enable or [0] Disable via parameter 0-42 [Auto on] Key on LCP.<br>NOTE: An active HAND-OFF-AUTO signal via the digital inputs has higher priority than the control keys [Hand On] – [Auto On].</td></tr>
<tr><td>[Reset]</td><td>Is used for resetting the drive after an alarm (trip). It can be se-lected as [1] Enable or [0] Disable via parameter 0-43 [Reset] key on LCP.</td></tr>
</table>
</div>

## 5.3 Restoring Factory Default Settings

### 5.3.1 Restoring Factory Default Settings Using the Recommended Initialization

**NOTICE**

- LOSS OF DATA Restoring default settings results in a loss of programming, motor data, localization, and monitoring records. l To create a backup, upload data to the LCP before initialization.

1. Press [ _Main Menu_ ] twice to access parameters.

2. Go to parameter 14-22 Operation Mode and press [ _OK_ ].

<span id="page-43"></span>

Parameter 14-22 Operation Mode does not reset the following settings:

   - ¢ Running hours.

   - ¢ Serial communication options.

   - ¢ Personal menu settings.

   - ¢ Fault log, alarm log, and other monitoring functions.

3. Scroll to _Initialization_ and press [ _OK_ ].

4. Remove power to the unit and wait for the display to turn off.

5. Apply power to the unit. Default parameter settings are restored during start-up. Start-up takes slightly longer than normal.

6. After _alarm 80, Drive initialized_ appears, press [ _Reset_ ].

### 5.3.2 Restoring Factory Default Settings Using Manual Initialization

**NOTICE**

##### LOSS OF DATA

Restoring default settings results in a loss of programming, motor data, localization, and monitoring records.

l To create a backup, upload data to the LCP before initialization.

NOTE: A manual initialization also resets serial communication, RFI filter settings, and fault log settings.

###### Procedure

1. Remove power to the unit and wait for the display to turn off.

2. Press and hold [ _Status_ ], [ _Main Menu_ ], and [ _OK_ ] simultaneously while applying power to the unit (approximately 5 s or until an audible click sounds and the fan starts).

Manually initializing does not reset the following parameter settings:

- ¢ Parameter 15-00 Operating Hours

- ¢ Parameter 15-03 Power Up's

- ¢ Parameter 15-04 Over Temp's

- ¢ Parameter 15-05 Over Volt's

Start-up takes slightly longer than normal.

### 5.3.3 Resetting all Parameters

1. Remove power to the unit and wait for the display to turn off.

2. Press [ _Hand on_ ]+[ _OK_ ]+[ _Reset_ ] simultaneously while applying power to the unit (approximately 5 s or until an audible click sounds and the fan starts).

<span id="page-44"></span>

![](_img/p0044-01.png){width=638px}

 All parameters are reset to factory setting, and the security file is deleted.

<span id="page-45"></span>
