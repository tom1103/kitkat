# 5 User Interfaces

## 5.1 Overview of User Interfaces

To interact with a Danfoss iC7 Series drive, use either the control panel as a simple and direct interface, or the software tool MyDrive® Insight for more advanced interaction with the drive. The control panel can be mounted directly on the drive, or close to the drive by using a control panel mounting kit.

With MyDrive® Insight, the drive can be accessed from a remote place, if the infrastructure is in place and the network provides the required access rights.

## 5.2 Control Panel

### 5.2.1 iC7 Control Panel Options

The iC7 series offers a broad range of interfaces which suit different connectivity requirements to support wireless regulations.

The iC7 Series offers the following 2 different control panel options. Refer to the relevant design guide for information on which control panels are available to your product.

![](_img/p0024-09.png){width=682px}

**Figure 7: Control Panel Options**

- **Blind Panel OPX00** : This panel shows the basic status of the drive and fieldbus indicators. The panel is typically used when only limited interaction with the drive is required after installation and commissioning, or when the drives are controlled by fieldbus.

- **Control Panel 2.8 OPX20** : This panel is the standard user interface, and used when frequent interaction with the drive is required. The panel enables easy setup of the drive via parameters, monitoring the drive status, and also shows event notifications.

Control Panel 2.8 0PX20 has the following features:

- 2.8” monochromatic user interface with a display resolution of 240 x 160 pixels.

- Visual LEDs to illustrate drive status and fieldbus communication.

- Halo indicator with 3 colors to illustrate drive status at a glance.

- A display which can be customized to show required or essential information.

- Buttons to control the drive locally, including a toggle button to easily switch between local and remote control.

- Parameter widgets which support alphanumeric and special characters, integers, floating points, date time formats, choice lists, and commands to configure application data.

- Help texts to support operation.

<span id="page-25"></span>

### 5.2.2 Control Panel Elements

The control panel provides an interface for configuring and controlling the converter easily. The section describes the elements for all control panel options.

![](_img/p0025-03.png){width=574px}

![](_img/p0025-04.png){width=10px}

**Figure 8: Control Panel Elements**

The following table describes the control panel elements:

**Table 3: Control Panel Elements Description**

|**Legend**|**Name of Element**|**Description**|
|---|---|---|
|1|Fieldbus Indicators|The LEDs indicate the status of the communication interface X1 and X2.<br>l<br>**[ST]**|
|||<br>Green blinking LED indicates that the communication interfaces are in normal operating<br>state.<br><br>Red blinking LED indicates that an error has occurred and communication is not possible.<br>l<br>**[X1]**|
|||<br>Green blinking LED indicates data exchange on communication interface X1.<br><br>Red blinking LED indicates an error during data exchange on communication interface<br>X1.|
|||l<br>**[X2]**|
|||<br>Green blinking LED indicates data exchange on communication interface X2.<br><br>Red blinking LED indicates an error during data exchange on communication interface<br>X2.|
|2|Display|Enables access to content and settings. The display provides detailed information about the sta-<br>tus of the converter.|

<span id="page-26"></span>

**Table 3: Control Panel Elements Description -** (continued)

|**Legend**|**Name of Element**|**Description**|
|---|---|---|
|3|Converter Status Indi-<br>cators|The LEDs indicate the status of the converter.<br>l<br>**[WARN]**<br><br>When this text is lit in yellow, it indicates a warning-level event.<br>l<br>**[READY]**<br><br>When this text is lit in white, it indicates that the converter is ready for operation.<br><br>When this text is blinking white (1 Hz), it indicates that the converter is powered on but is<br>not ready.<br>l<br>**[FAULT]**<br><br>When this text is lit in red, it indicates a fault.<br>The status of the converter is also indicated by the Halo, which has the same color indicators as<br>the converter status texts on the control panel.|
|4|Back button|Navigates to the previously viewed screen or a menu level above the current menu.|
|5|REM/LOC|Toggles the converter between remote and local operation.|
|6|Run button|Starts the operation of the converter.|
|7|RUN LED|The indicator has the following states:<br>l<br>**On**: Start command is applied and the converter is modulating.<br>l<br>**Off**: The converter has stopped and the start command is not applied.|
|8|OFF LED|The indicator has the following states:<br>l<br>**Steadily on**: The indicator is in this state because of either of the following 2 reasons:<br><br>The converter is not modulating and is coasted.<br><br>The stop signal is applied, output is active, and the converter is ramping down until coast<br>or restart. Ramp times, protections, and stopping functions prolong this state.<br>l<br>**Flashes for 3 s**: The start command is initiated, but the converter is not able to start.<br>l<br>**Off**: The converter is in operation, a start signal is applied, and the output is active. This also<br>includes ramping, running on reference, and AMA.|
|||NOTE:When a fault has occurred in the converter, the LED is on though the start command is<br>available. If there is a fault event, and the start command is disabled and reinitiated again, the Off LED<br>blinks.|
|9|Stop button|Stops the operation of the converter.|
|10|Info button|Provides more detailed information about an event that has occurred in the converter. Pressing<br>[_Info_] also shows a context sensitive help for parameters.|
|11|Arrow buttons and OK<br>button|l<br>**Arrow buttons**: Used to navigate within the different screens and menus.<br>l<br>[_OK_]: Primarily used to confirm selections and data in the control panel display.|
|12|Home/Menu button|Toggles between Home screen and the current parameter menu to allow quick access to key sta-<br>tus information during parameter setup.|

### 5.2.3 Logging In to the Control Panel

If a PIN code has been defined for a user account, the user can log in to the drive in the control panel with the PIN code.

1. Press the [ _Home/Menu_ ] button to enter the main menu.

<span id="page-27"></span>

![](_img/p0027-01.png){width=638px}

**Figure 9: Main Menu**

2. Navigate to _Log in_ and press [ _OK_ ].

3. Select the user account to log in.

![](_img/p0027-05.png){width=638px}

**Figure 10: Select the Account**

4. Enter the PIN code and press [ _OK_ ].

![](_img/p0027-08.png){width=638px}

**Figure 11: Enter the PIN Code**

5. The drive confirms the successful login. Press [ _OK_ ].

![](_img/p0027-11.png){width=638px}

**Figure 12: Login Confirmation**

To maintain cybersecurity, log out after finishing work on the drive.

To log out:

<span id="page-28"></span>

1. In the main menu, navigate to _Log out_ and press [ _OK_ ].

![](_img/p0028-02.png){width=661px}

**Figure 13: Navigate to Log Out**

2. Select _Log out_ and press [ _OK_ ].

![](_img/p0028-05.png){width=661px}

**Figure 14: Log Out**

### 5.2.4 Control Panel Basic Configurations

The basic configurations of the control panel include:

- A readout of the status of the motor and the drive, including warnings and faults.

- Navigable menus, where the parameter settings of the drive can be viewed and changed.

### 5.2.5 Starting the Drive and Control Panel Display

While the drive is powering up until it is ready to operate, the display of the control panel shows the iC7 logo.

NOTE: When the drive is started, it takes 25–30 s. for the drive to be in ready state and for the control panel display to change to the Status screen (default).

### 5.2.6 Understanding Status Screens

When the drive is in ready state, the control panel display shows the _Status_ screen. The _Status_ screen can be customized.

![](_img/p0028-16.png){width=682px}

**Figure 15: Status Screen (Donut View vs. Line View)**

<span id="page-29"></span>

- 1 The name of the drive, which can be changed with parameter 8.7.1 Asset Name. Shows the name of the application software by default.

- 3 The current control of the drive. REM indicates remote control and LOC indicates local control. The arrow shows the direction of the motor.

   - 2 The status of the drive (see the following table).

   - 4 Shows the value selected with parameter 8.3.2.2 Status Line Right.

- 5 The status signal value as a donut infographic view. 6 A warning pops up in the bottom of the screen when a It is possible to show only a single signal in a donut warning event occurs, and disappears automatically when view. When more than 1 signal is configured, the screen the triggering condition has been removed. changes to a line view. A minimum of 2 and a maximum of 5 signals are shown in the line view.

To navigate between _Status Screen 1_ and _Status Screen 2_ , press the left and right arrows on the control panel.

The status line of the control panel shows the status of the drive. The status line texts are dynamically generated, based on the configuration of the system. The following are some examples of basic operation:

**Table 4: Drive Status Texts**

|**Drive status in the panel**|**Description**|
|---|---|
|Drive Ready|The drive is powered and ready to start.|
|Running at Reference|The drive is running at the selected reference.|
|Running at Standstill|The drive is running with 0 reference.|
|Stopping|The drive is running towards stop.|
|Stopped|The drive is stopped due to an active stop command.|
|Coasted|The drive is coasting due to an active coast command.|
|Quick Stop|The drive is stopped due to an active quick stop command.|
|Start Interlock|The drive is stopped while a start command is active. To restart after the block is re-<br>moved, the start command must be removed and given again.|
|Start Blocked|The drive is in a state that is preventing start. All start commands are ignored.|
|Disabled Reference|The drive setpoint has been disabled with the PROFIdrive Control Word (see10.1.2<br>Con-<br>trol Word<br>).|
|Reversing|The drive is reversing due to an active reverse command.|
|Reversing at Reference|The drive is reversing at the selected reference.|
|Motor Disconnected|The drive has detected a disconnected motor (see parameter4.5.3 Disconnected Motor<br>Responsein8.6.5<br>Group 4.5 Protection<br>).|
|Fault !|The drive has detected a fault. The fault condition is no longer present, and the fault can<br>be reset.|
|Fault Active !|The drive has detected an active fault. The fault cannot be reset while the fault condition<br>remains present.|
|Protected Fault !|The drive has detected a fault that requires human interaction. Resetting the fault re-<br>quires a power cycle before the drive is operational again.|
|Fault ! Stopping|The drive has detected a fault and is running towards stop.|
|Fault ! Derating|The drive is derating its output to thermally protect the Advanced Harmonic Filter (see<br>parameter3.4.3 Thermal Switch Responsein8.5.5<br>Group 3.4 Advanced Harmonic Filter<br>).|
|Safe Torque Off (STO)|The drive is coasting due to an active STO command.|

<span id="page-30"></span>

**Table 4: Drive Status Texts -** (continued)

|**Drive status in the panel**|**Description**|
|---|---|
|Safe Stop (SS1/SS2)|The drive is stopping on a safe stop command.|
|Jogging|The drive is jogging.|
|Jogging at Standstill|The drive is jogging with 0 reference.|
|Jogging at Reference|The drive is jogging with the selected jogging reference.|
|Running Frozen Reference|The drive is running at frozen reference due to an active frozen reference command.|
|Stopping Frozen Reference|The drive is running towards stop due to an active stop command with a frozen reference<br>command.|
|Running/Stopping/Jogging with:<br>l<br>Power Limit|The drive is running, stopping, or jogging, and has exceeded the limit that is shown. For<br>example,_Running - Power Limit_.|
|l<br>Undervoltage Limit<br>l<br>Overvoltage Limit<br>l<br>Torque Limit|Some possible limits are listed in the cell on the left.|
|l<br>Current Limit<br>l<br>Speed Limit||
|AMA Ready|Advanced Motor Adaptation is activated and is waiting for the start command.|
|AMA in Progress|Advanced Motor Adaptation is running, measuring motor data.|
|AMA Finished|Advanced Motor Adaptation is finished. To restart the drive, remove and then reapply the<br>start command.|
|Inertia Est. Ready|Inertia Estimation is activated and is waiting for the start command.|
|Inertia Est. in Progress|Inertia Estimation is running, measuring system inertia.|
|Inertia Est. Finished|Inertia Estimation is finished. To restart the drive, remove and them reapply the start<br>command.|
|24V Backup Mode|The drive is powered with the 24 V backup supply. The power unit of the drive is disabled.|
|Motor Feedback Test Ready|Motor Feedback Test is activated and is waiting for the start command.|
|Motor Feedback Test Running|Motor Feedback Test is running, checking feedback settings.|
|Auto Tuning in Progress|The Autotuning of the Process Controller is running, measuring the plant characteristics.|

### 5.2.7 Adjusting Display Backlight and Contrast

When in _Status Screen 1_ or _Status Screen 2_ , it is possible to adjust the backlight intensity and contrast of the display.

To adjust the display backlight and contrast settings, press the [ _Info_ ] button and any of the arrow buttons of the control panel. The settings are shown on the screen:

![](_img/p0030-06.png){width=682px}

**Figure 16: Intensity Change in Backlight and Contrast**

- To change the intensity of the backlight, keep pressing the [ _Info_ ] button along with either the up or down arrow buttons of the control panel.

- To change the contrast, keep pressing the [ _Info_ ] button along with either the left or right arrow buttons of the control panel.

<span id="page-31"></span>

### 5.2.8 Changing the Content of the Status Screens

The content of the status screens can be changed with parameters in the parameter groups 8.3.3 Status Screen 1 and 8.3.4 Status Screen 2. Up to 5 status signals can be selected for each screen. By default, _Status Screen 1_ shows the actual value of the selected control mode, for example, speed, and _Status Screen 2_ shows 3 signals:

- Motor shaft speed

- Motor torque

- Motor shaft power

If the screen shows only 1 signal, it is shown as a donut graph. If the screen shows more than 1 signal, they are shown as a list.

### 5.2.9 Main Menu and Overall Navigation

Pressing the [ _Home/Menu_ ] button toggles between the status screens and the main menu screen.

![](_img/p0031-09.png){width=682px}

**Figure 17: Main Menu Screen**

### Basic navigation techniques

To navigate through and within the main menu, use the navigation buttons of the control panel.

- To navigate to different entries of the menu, press the up or down arrows of the control panel.

- To navigate to a lower level in the menu press the [ _OK_ ] button, and to navigate to a higher level press the [ _Back_ ] button.

### Contents of the menu

The main menu has 4 selections

<span id="page-32"></span>

**Table 5: Main Menu Contents**

|**Selection**|**Function**|||
|---|---|---|---|
|Status|Returns to_Status Screen 1_|||
|Events|Access event-related content.|||
||0.0 rpm<br>iC7_Application<br>0.0 rpm|REM<br>0.00 A|30bl737.11|
||**Events**||e|
||Active Events<br>All Events<br>Auto Reset<br>**Figure 18: Events Screen**|||
||Active Events||View active events and reset them.|
||All Events||View all events, including the history of<br>events.|
||Auto Reset||Configure the automatic reset behavior<br>(see parameter group6.4.4 Auto Reset).|
|Setup & Service|Access parameters, backup and re|store, and t|he motor setup wizard.|
||Setup and Service Screen|||
||iC7_Application|REM|38.11|
||0.0 rpm<br>0.0 rpm|0.00 A|0bl7|
||**Setup & Service**||e3|
||Guided Setup|||
||All Parameters|||
||Backup & Restore|||
||Guided Setup||Perform a guided setup of the drive.|
||Smart Setups||Access the Smart Setups of the drive (see<br>).|
||All Parameters||Access all the parameters of the drive.|
||Backup & Restore||Back up the system or restore a previous<br>backup (see 5.2.14.1<br>Making a System<br>Backup Using the Control Panel<br>, 5.2.14.2<br>Restoring the System Configuration Using|
||||the Control Panel<br>,and5.2.14.3<br>Managing<br>Backups with the Control Panel<br>).|

<span id="page-33"></span>

**Table 5: Main Menu Contents -** (continued)

|**Selection**|**Function**|||
|---|---|---|---|
|Control Panel|iC7_Application|REM|87.10|
||0.0 rpm<br>0.0 rpm|0.00 A|0bn3|
||**Control Panel**||e3|
||Language|||
||Brightness & Contrast<br>Time & Date Settings<br>Status Line<br>Status Screen 1|||
||**Figure 19: Control Panel Screen**|||
||Language||Select the language of the control panel|
||Brightness & Contrast||Configure the brightness and contrast set-<br>tings of the control panel screen.|
||Time & Date Settings||Configure the time zone and the format in<br>which the time and date are shown.|
||Status Line||Configure the 3 status values on the status<br>line.|
||Status Screen 1||Configure status screen 1 with up to 5 sta-<br>tus values.|
||Status Screen 2||Configure status screen 2 with up to 5 sta-<br>tus values.|
||NOTE:These settings are also a|ccessible thro|ugh parameter group8.3 Control Panel.|
|About this Device|View the device information, incl|uding the co|ntrol panel software version.|

### 5.2.10 Changing the Selections of a Parameter

When a parameter has selections, the parameter index and name are highlighted in black. The example parameter in this procedure is P 5.8.6.2.1 Ramp 1 Type.

![](_img/p0033-05.png){width=682px}

**Figure 20: A Parameter with Selections**

1. Press the [ _Home/Menu_ ] button to enter the main menu.

2. Navigate to _Setup & Service_ and press [ _OK_ ].

3. Navigate to _All Parameters_ and press [ _OK_ ].

4. To view the selections of a parameter, navigate to the parameter in the parameter structure and press [ _OK_ ] on the control panel. The selections available for the parameter are shown on the screen.

<span id="page-34"></span>

![](_img/p0034-01.png){width=638px}

**Figure 21: The Selections of a Parameter**

5. To browse through the selections, press the up or down arrow buttons.

6. To select a selection, press [ _OK_ ].

### 5.2.11 Changing a Parameter Value

The example parameter in this procedure is P 5.8.6.2.2 Ramp 1 Accel. Time.

1. Press the [ _Home/Menu_ ] button to enter the main menu.

2. Navigate to _Setup & Service_ and press [ _OK_ ].

3. Navigate to _All Parameters_ and press [ _OK_ ].

4. Navigate to parameter 5.8.6.2.2 Ramp 1 Accel. Time and press [ _OK_ ].

The range of the parameter (minimum to maximum values) is shown at the bottom of the control panel display.

5. To go to the values before or after the decimals, use the left and right arrow buttons. A black highlight on the digit indicates the location where the cursor is active.

6. To increase or decrease the value, press the up and down arrow buttons.

7. Confirm the changes by pressing [ _OK_ ].

The following illustration shows the process of changing the value of the parameter.

![](_img/p0034-16.png){width=638px}

**Figure 22: Changing the Value of a Parameter**

### 5.2.12 Locking the Control Panel Display

To avoid unintended interaction via the control panel, the control panel display can be locked.

To lock the control panel, press the _[Back]_ button for 3 s. After 3 s, the following screen is shown.

![](_img/p0034-21.png){width=682px}

**Figure 23: Control Panel Lock Screen**

When the control panel is locked, pressing the control panel buttons has no effect.

To unlock the control panel, press the _[Back]_ button for 3 s.

<span id="page-35"></span>

### 5.2.13 Control Panel Shortcuts

The following table lists the navigation shortcuts in the control panel.

**Table 6: Control Panel Shortcuts**

|**Action**|**Precondition**|**Buttons**|**Activation time**|
|---|---|---|---|
|Fast scroll|When in a menu or list of<br>choices|Up and down arrows|1 s to activate|
|Keypad lock||[_Back_]|3 s to activate or deactivate|
|Reference set point editing|l<br>_Home_screen is active<br>l<br>LOC mode is active<br>l<br>Control is allowed|[_OK_]|Single press|
|Adjusting screen contrast and<br>brightness|_Home_screen is active|[_Info_] + arrows|Continuous simultaneous press|
|Change the language of the<br>control panel|_Home_screen is active|[_Info_]+[_Back_]|Single press|

### 5.2.14 Backup and Restore

#### 5.2.14.1 Making a System Backup Using the Control Panel

Back up the current system configuration using the control panel

1. Press the [ _Home/Menu_ ] button to enter the main menu.

2. Navigate to _Setup & Service_ > _Backup & Restore_ .

3. Select _Backup_ .

![](_img/p0035-11.png){width=638px}

*Figure 24: Backup and Restore Menu*

**Figure 25: Start Backup**

4. Press the right arrow button to start the backup process.

5. Select the storage place for the backup file.

<span id="page-36"></span>

The available backup destinations depend on the hardware configuration.

![](_img/p0036-02.png){width=638px}

**Figure 26: Select Backup Destination**

NOTE: The selections depend on the hardware configuration.

NOTE: Storing a backup in RAM is intended for temporary use only.

6. Press the right arrow button and wait until the operation is completed.

![](_img/p0036-07.png){width=638px}

**Figure 27: Backup Completed**

7. To exit press [ _OK_ ].

#### 5.2.14.2 Restoring the System Configuration Using the Control Panel

Restore the system configuration from a backup file or to default factory settings using the control panel

1. Press the [ _Home/Menu_ ] button to enter the main menu.

2. Navigate to _Setup & Service_ > _Backup & Restore_ .

3. Select _Restore_ .

![](_img/p0036-15.png){width=638px}

**Figure 28: Backup and Restore Menu**

The backup wizard starts.

<span id="page-37"></span>

![](_img/p0037-01.png){width=638px}

**Figure 29: Start Restore**

4. Press the right arrow button to start the restore process.

5. Select whether to restore the system configuration from a backup file or to return the system to default factory settings.

![](_img/p0037-05.png){width=227px}

**Figure 30: Select Restore Type**

6. If _Restore from backup_ is selected, select the backup file to restore.

![](_img/p0037-09.png){width=638px}

**Figure 31: Select File**

7. If _Restore from backup_ is selected, select the content to restore, and the details of the parameter settings to restore.

![](_img/p0037-12.png){width=638px}

**Figure 32: Select Content and Parameter Details to Restore**

The _Parameter Settings_ menu contains the following selections:

- ¢ Device Identity

- ¢ Required Parameters (cannot be deselected)

- ¢ Port X0 Interface

<span id="page-38"></span>

- ¢ Port X1/X2 Interface

- ¢ Power and Motor Dependent Parameters

For a full list of all the parameters contained in the selections, see 5.3.3.4 <u>Parameter Restore Selections.</u>

8. Press [ _OK_ ] to acknowledge that the current settings will be overridden, and wait until the operation is completed.

![](_img/p0038-05.png){width=638px}

**Figure 33: Confirm the Restore Operation**

![](_img/p0038-07.png){width=638px}

**Figure 34: Backup Completed**

9. To exit press [ _OK_ ].

#### 5.2.14.3 Managing Backups with the Control Panel

In the _Existing Backups_ view you can delete or restore a backup that exists on the drive.

1. Press the _[Home/Menu]_ button to enter the main menu.

2. Navigate to _Setup & Service_ > _Backup & Restore_ .

3. Select _Existing Backups_ .

![](_img/p0038-15.png){width=638px}

**Figure 35: Backup and Restore Menu**

4. Select a backup from the list.

<span id="page-39"></span>

![](_img/p0039-01.png){width=638px}

**Figure 36: Existing Backups List**

5. Select to either _Delete_ the backup or _Restore_ it.

This view also shows details about the selected backup.

![](_img/p0039-05.png){width=638px}

**Figure 37: Backup Details**

## 5.3 MyDrive® Insight

### 5.3.1 Introduction to MyDrive® Insight

MyDrive® Insight is a platform-independent software tool that supports the commissioning, engineering, and monitoring of the iC7 series. Some of the key features include:

- Fast and easy configuration and commissioning

- Monitoring the drives as part of daily operations

- Collecting data and information for troubleshooting, maintenance, and service

- Discovering and accessing multiple drives in a network

- Intuitive user interface with notifications and visualizations on real-time converter information and events

- PC control to perform operations such as starting or stopping the drive, set references, set direction, reset, and coast of the drive

- Performing updates on single or multiple drives

- Backing up and restoring parameter settings

- Data logging and analyzing for troubleshooting

NOTE: The section MyDrive® Insight in the application guide covers basic information for getting started with MyDrive® Insight. For more comprehensive user instructions, see _MyDrive® Insight Application Guide_ .

### 5.3.2 Getting Started with MyDrive® Insight

As a prerequisite, ensure that MyDrive® Insight is installed on the device (PC or laptop). MyDrive® Insight can be downloaded and installed from MyDrive® Suite, available here: <u>https://suite.mydrive.danfoss.com/</u>

1. To establish a point-to-point connection between the drive and the device, use the communication interface X0 and the RJ45 Ethernet port on the device by using a standard Ethernet cable.

<span id="page-40"></span>

If the device does not have an RJ45 Ethernet port or it is already in use, a conventional adapter from USB to RJ45 can be used. To connect several drives at the same time, use an Ethernet switch between the PC and the control unit.

![](_img/p0040-02.png){width=638px}

**Figure 38: Connection to the PC**

![](_img/p0040-04.png){width=652px}

2. When the drive is powered up and in _Ready_ state, open MyDrive® Insight on the device and the drive is recognized.

3. To establish or confirm the connection, click the arrow button.

![](_img/p0040-07.png){width=638px}

**Figure 39: Confirm Connection**

![](_img/p0040-09.png){width=638px}

*Figure 40: Connection Established*

<span id="page-41"></span>

4. To interact with the drive, navigate to the required screen in MyDrive® Insight. The example picture shows the _Device Info_ screen.

![](_img/p0041-02.png){width=638px}

**Figure 41: Device Info**

NOTE: For more comprehensive MyDrive® Insight user instructions, see _MyDrive® Insight Application Guide_ .

### 5.3.3 Backup and Restore

#### 5.3.3.1 MyDrive® Insight Backup

The Backup feature in MyDrive® Insight allows storing the parameter settings of the drive into a MyDrive® Insight project file or into storage on the drive (control panel, control card Flash memory, or an optional microSD card).

To use the microSD card as a storage device, the microSD card must be inserted in the slot on the interface module located behind the control panel, as shown in the following illustration.

![](_img/p0041-09.png){width=682px}

**Figure 42: MicroSD Card Slot**

- 1 The microSD card slot

<span id="page-42"></span>

The following are the types of microSD card supported by the interface module. The card must be formatted for the file system FAT32.

- Secure Digital (SD) card

- Secure Digital High Capacity (SDHC)

- Secure Digital Extended Capacity (SDXC)

NOTE: SDHC cards are recommended as they are delivered preformatted to FAT32.

#### 5.3.3.2 Backing up the Drive

1. To back up a drive, select the drive and navegate to _Setup & Service_ > _Parameters_ > _Live_ .

2. Click the _Create Backup_ icon shown in the following figure.

![](_img/p0042-09.png){width=625px}

**Figure 43: Create Backup icon**

      -  A screen to select the backup destination opens. The destinations for creting a backup file are:

         - ¢ **Project:** Back up into an existing project or a new project.

         - ¢ **Device file system:** Create a backup to 1 of the available memory devices of the drive.

   3. Click _Next_ .

   4. This step depends on the backup destination selection:

      - a. If _Project_ was selected, give the backup file a name and description.

      - b. If _Device file system_ was selected, select where to save the backup. The selections are control panel, flash, RAM, or an (optional) microSD card. It is possible to specify a name for the backup file as well.

   5. Click _Backup_ .

-  Once backup is completed, a notification screen about it appears. If a _Project_ backup was created, the backup is shown in the project menu under _Parameters_ .

<span id="page-43"></span>

![](_img/p0043-01.png){width=690px}

*Figure 44: Backup File in the Menu*

#### 5.3.3.3 Restoring the Backup to the Drive

1. To restore backed-up data to a drive, select the drive and navigate to _Setup & Service_ > _Parameters_ > _Live_ .

2. Click the _Restore_ icon shown in the following image.

![](_img/p0043-05.png){width=638px}

**Figure 45: Restore Data Icon**

3. Select the source of the backup which is to be restored to the drive.

<span id="page-44"></span>

![](_img/p0044-01.png){width=320px}

**Figure 46: Source of Backup to Restore**

4. If _Project_ is the restore source, select the backup source device and view the available backup files.

![](_img/p0044-05.png){width=637px}

**Figure 47: Select the Backup**

5. Select the correct backup to restore.

6. The system shows a summary of the project to be restored and the device it will be restored to. Click _Compare_ to compare contents of the backup to the current data on the target device.

<span id="page-45"></span>

![](_img/p0045-01.png){width=638px}

**Figure 48: Restore summary**

Click _Next_ to proceed.

7. Restoring drive settings from a back up can be complete or partial. Select the files for restoring data into the drive, as shown in the following image, and click _Next_ .

NOTE: To restore functional safety related values, log in as a Safety Admin user.

![](_img/p0045-06.png){width=638px}

**Figure 49: Restore Data**

It is possible to restore customizations, such as Modbus interface mappings and customized event texts.

Required parameters must be restored, but the other groups of parameters can be deselected. For a full list of all the parameters contained in the selections, see <u>5.3.3.4 Parameter Restore Selections.</u>

<span id="page-46"></span>

![](_img/p0046-01.png){width=638px}

**Figure 50: Parameter Restore Selection**

8. To confirm the restore action, click _Restore_ .

![](_img/p0046-04.png){width=638px}

**Figure 51: Confirm the Restore**

-  After the data restore is successful, the system shows a summary of the results. The restore operation can be successful even if all the data was not restored.

<span id="page-47"></span>

![](_img/p0047-01.png){width=643px}

![](_img/p0047-02.png){width=147px}

*Figure 52: Data Restore Results*

#### 5.3.3.4 Parameter Restore Selections

It is possible to exclude restoring various parameters when restoring data to the drive. Here is a list of parameter restore selections and all the affected parameter groups and individual parameters:

### Required Parameters

Cannot be deselected. This selection covers all writable parameters not mentioned in the following sections.

### Drive Identity

#### 10.2.1.1 Fully Qualified Domain Name

**Table 7: Drive Identity Parameter**

|**Parameter index**|**Parameter name**|**Parameter number**|
|---|---|---|
|10.2.1.1|Fully Qualified Domain Name|7036|

Port X0 Interface

<span id="page-48"></span>

**Table 8: Port X0 Interface Parameters**

![](_img/p0048-02.png){width=698px}

All X0 IPv4 Settings except the MAC address:

![](_img/p0048-04.png){width=682px}

**Figure 53: X0 IPv4 Settings**

### Port X1/X2 Interface

**Table 9: Port X1/X2 Interface Parameters**

|**Parame-**|**Parameter name**|**Parameter number**|**Parame-**|**Parameter name**|**Parameter number**|
|---|---|---|---|---|---|
|**ter index**|||**ter index**|||
|10.2.5.2.5|Link Configuration X1|7048|10.2.5.2.6|Enable Ethernet Port X1|7054|
|10.2.6.2.5|Link ConfigurationX2|7049|10.2.6.2.6|Enable Ethernet Port X2|7055|

All X1/X2 IPv4 Settings except the MAC address:

<span id="page-49"></span>

![](_img/p0049-01.png){width=682px}

**Figure 54: X1/X2 IPv4 Settings**

Power and Motor Dependent Parameters

**Table 10: Power and Motor Dependent Parameters**

|**Para-**<br>**meter**<br>**index**|**Parameter name**|**Parameter number**|**Para-**<br>**meter**<br>**index**|**Parameter name**|**Parameter number**|
|---|---|---|---|---|---|
|G3.5|Output Filter|5501, 5502, 5503, 5499|4.3.3.7|I/f Control Speed Thresh-<br>old|2818|
|G4.2|Motor Data|407, 406, 432, 425, 431,<br>405, 400, 402, 403, 401,<br>9951, 408, 409, 413, 440,<br>441, 442, 415, 417, 418,<br>426, 427, 422, 424|4.3.3.8|I/f Control Slip Compensa-<br>tion|2885|
|G4.3.1|Motor Control General Set-<br>tings|2503, 2930, 2502, 421,<br>5433, 4620|4.5.12|Demagnetization Protec-<br>tion|2368|
|G4.3.2|U/f Settings|2600, 2601, 2602, 2603,<br>2604, 2605, 2610, 2611,<br>2612, 2613, 2614, 2615|5.3.3.3|AEO Minimum Magnetiza-<br>tion|2811|
|G4.3.4|VVC+ & U/f Settings|2804, 2820, 2844, 2845,<br>3193, 3194, 2805, 2803,<br>2802, 2806, 2807, 2808,<br>2819|5.6.3.1|Sync. Motor Start Mode|2322|
|G5.3.2|Inertia|668, 669, 667|5.7.2.3|DC-brake Speed|2268|
|G5.8.2|Speed Controller|5005, 4020, 4021, 4022,<br>4039, 4080, 4081, 4549,<br>4079, 5434, 5020, 4070,<br>4071, 4072, 4073, 4074,<br>4075, 4077, 4078|5.8.1.11|Control Panel Speed Refer-<br>ence|6153|

<span id="page-50"></span>

**Table 10: Power and Motor Dependent Parameters -** (continued)

|**Para-**<br>**meter**<br>**index**|**Parameter name**|**Parameter number**|**Para-**<br>**meter**<br>**index**|**Parameter name**|**Parameter number**|
|---|---|---|---|---|---|
|G5.8.8|Speed Bypass|4520, 4521, 4522, 4523,<br>4524, 4525, 4526, 4527|5.8.3.1|Positive Speed Limit|1729|
|2.1.1|Unit Nominal Voltage|2830|5.8.3.2|Negative Speed Limit|1728|
|2.1.2|Unit Nominal Current|2831|5.8.3.3|Minimum Speed Limit|1722|
|2.2.1.1|Unit Voltage Class|2832|5.8.3.4|High Speed Warning|1200|
|2.2.1.2|Overload Mode|2833|5.8.3.9|Low Speed Monitor Limit|1205|
|2.3.1.2|Smart Derate Mode|2345|5.8.4.3|Speed Reference 1 Max.|1724|
|2.3.2.5|Overvoltage Control Upper<br>limit|1816|5.8.4.4|Speed Reference 1 Min.|1725|
|2.3.3.5|Undervoltage Control Kp|1806|5.8.4.5|Speed Reference 2 Max.|1726|
|2.3.3.6|Undervoltage Control Ti|1807|5.8.4.6|Speed Reference 2 Min.|1727|
|2.3.3.8|Undervoltage Control Acti-<br>vation Level|1817|5.8.7.1|Speed Feedback Filter Tc|4544|
|2.4.1|Max. Switching Frequency|2924|5.8.7.2|Estimated Speed Filter Tc|4545|
|2.4.2|Min. Switching Frequency|2925|5.8.9.16|Enhanced Lower Transition<br>Speed|676|
|2.4.3|Switching Frequency|2920|5.8.9.17|Enhanced Higher Transi-<br>tion Speed|677|
|2.4.4|Control Frequency Request|2921|5.9.2.26|Speed Limit Setpoint|1336|
|3.2.1|Brake Chopper|2935|5.9.3.3|Torque Reference 1 Max.|4530|
|3.3.2|Brake Resistor Resistance|2936|5.9.3.4|Torque Reference 1 Min.|4531|
|3.3.3|Brake Resistor Power Limit|2937|5.9.3.5|Torque Reference 2 Max.|4532|
|4.3.3.11|Minimum Current Speed<br>Threshold|2838|5.9.3.6|Torque Reference 2 Min.|4533|

## 5.4 Using the Logic Feature in MyDrive® Insight

### Introduction to Logic

Logic is a versatile feature that allows customization and control of the operation of the drive without the need for a separate programming tool or language. With Logic, the operation of the drive can be customized using a limited number of programmable function blocks and a limited number of states.

Logic in MyDrive® Insight extends the features of the drive and provides increased flexibility. Logic enables applying conditional controls, implementing fault detection and diagnostics, creating sequencing, modes, states, and interlocking logic.

Each function block has 3 inputs and 1 output, the functionality of these blocks can be selected from a comprehensive list. These function blocks are executed sequentially on every application cycle.

<span id="page-51"></span>

Any monitoring value or parameter can be connected to the block inputs. The output signal of each programmable function block can be used as an input to another function block or to control the digital or analog outputs of the drive. Moreover, the value of most parameters can be freely set with Logic. The drive can be directly controlled by the function block outputs through setting references and control signals.

Function blocks can initiate state changes; after entering a state, a user-defined list of actions (similar to function block outputs but with fixed values) executes. This allows flexible drive reconfiguration based on the selected state. Function blocks can be assigned to operate within specific states only.

Logic can be easily configured using the graphical configuration tool integrated into MyDrive® Insight.

#### Why use Logic?

Logic can be used for a wide range of applications and purposes, providing enhanced flexibility and customization options. Here are some common use cases for Logic:

- Conditional Controls: Logic allows for the implementation of conditional controls based on various inputs or parameters. Logic can adjust system behavior based on specific conditions, such as drive run-time, external events, or other defined criteria.

- Fault Detection and Diagnostics: Logic can be used to implement fault detection and diagnostics algorithms. By monitoring various parameters and inputs, logic can be created that detects abnormal conditions or faults in the system, enabling preventive maintenance and troubleshooting.

- Conditional control modes: Logic can change the motor configuration, enabling multi-motor functionality. Logic can provide a backup operation during service, fieldbus fault, and so on.

These are just a few examples of what Logic can be used for. The versatility and flexibility of Logic make it a powerful tool for implementing customized functionality and adapting the behavior of the system to meet specific requirements.

#### Configuration

Logic can be configured inside MyDrive Insight. However, the feature is only accessible if the drive supports Logic and a connection to the drive has been established.

#### Running mode

NOTE:

Before using Logic, it is important to evaluate whether the installation is in a suitable state for making changes to parameters, digital outputs, and analog outputs. Logic can be in the following modes:

- _Disabled_ : Logic is not executed. Outputs and parameters are not affected by Logic.

- _Programming_ : Logic is running in debug mode: function blocks and state handling is executed, but outputs and parameters are not changed by Logic.

- _Executing_ : The outputs are actively driven and reflect the configured Logic behavior.

To configure Logic, click the _Logic settings_ button and from the _Logic Running Mode_ menu select _Programming_ mode (stopping execution). To activate the configuration, select _Executing_ . To reduce processing load when Logic is unnecessary, select _Disabled_ .

Internal data resets to defaults on mode changes and is not retained across power cycles.

<span id="page-52"></span>

![](_img/p0052-01.png){width=702px}

**Figure 55: Running Mode Selection in MyDrive® Insight**

For more information, see _MyDrive® Insight Logic Feature Application Guide_ .

<span id="page-53"></span>
