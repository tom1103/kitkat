# 7 Diagnostics

## 7.1 Alarm, Warning, and Fault Log Readout

Features from version 2.0 support:

- Reading out alarms, warnings, and fault logs of the online drives.

- Quick location of alarms and warnings in the connected drive system.

- Investigation of the fault log for previous trips.

- Gathering and storing events in the project file for later evaluation.

- Sending the project file to a remote specialist for further investigation.

## 7.2 Localization of Alarms and Warnings

After a complete scanning of a drive network, VLT® Motion Control Tool MCT 10 indicates if the connected drives have active warnings and alarms. An exclamation mark in front of the drive icon indicates a warning or an alarm.

![](_img/p0079-11.png){width=703px}

*Figure 84: Drive with Active Alarm or Warning*

**Figure 85: Fault Log View for Control Cards Marked MKI**

<span id="page-80"></span>

![](_img/p0080-01.png){width=575px}

**Figure 86: Fault Log View for Control Cards Marked MKII**

For a more detailed description of the code, refer to the operating guide for the particular drive. If the drive trips, it stores the cause for the trip in a fault log buffer. The log consists of 3 values:

- Code.

l Value.

- Time.

When MCT 10 reads the fault log, it shows the time and date when the log was read.

NOTE: The actual time when a fault occurs is not indicated.

## 7.3 Storing Alarms/Warnings in Project Files

Alarms/warnings and the fault loggings are stored into the Project file. VLT® Motion Control Tool MCT 10 automatically reads alarms, warnings, and fault loggings at every read from/write to the drive.

## 7.4 Handling the Alarms and Warnings Loggings

VLT® Motion Control Tool MCT 10 allows more than 200 alarms and warnings for each drive in the project. The loggings can be cleared individually. This is done by entering the loggings to clear and then right-clicking. Clearing the log only clears the PC log while the information in the drive is unaffected by this handling.

NOTE: There are redundant alarm entries in the log.

MCT 10 stores active alarms and warnings in the Project file at each read/write command. No alarm is lost, but an alarm can have multiple entries in the log.

![](_img/p0080-16.png){width=596px}

**Figure 87: Loggings**

<span id="page-81"></span>

## 7.5 Scope

### 7.5.1 The Scope Function

The scope function supports monitoring and diagnosing of parameters. The function polls parameter data and dynamically shows the polled data as a curve graph.

The scope function provides 2 different channel types to sample parameters:

- PC polling channel - Channel selected when the PC SW requests the parameters from the drive. The channel does not have any time limitation, the buffer size is user-configurable and corresponds to the number of samples. Fast sampling with an accurate sampling rate cannot be obtained because the Windows operating system does not support real-time extension.

- Drive real-time channel - Only available in the FC 102, FC 202, and FC 300 series - uses an internal 16-kByte buffer in the drive. Recommended for continuously monitored applications requiring high and precise sampling rates. It is required to set up a trigger event for the drive to start filling up the buffer with samples.

### 7.5.2 Activating the Scope

Insert a new scope from the _Insert_ menu or by right-clicking the Project folder, Drive folder, Regular folder, or Drive.

![](_img/p0081-09.png){width=282px}

**Figure 88: New Scope**

Rename the Scope folder via the _Edit_ menu or by right-clicking the icon and select _Rename_ .

The 1st time that the Scope folder is selected, the _Add Channel_ dialog pops up. From this dialog, select the drive to monitor. Then, depending on the drive series, select the type of channel to collect samples from.

<span id="page-82"></span>

![](_img/p0082-01.png){width=682px}

**Figure 89: Add Channel**

##### Adding text notes

Insert additional text for later usage to each scope folder such as the type of drive monitored and diagnostic help text. Text notes are added by right-clicking the Scope folder and selecting _New_ ⇒ _Text note_ . The default text can be changed by right-clicking the text note and selecting _Rename_ . Several text notes can be added to the same Scope folder.

![](_img/p0082-05.png){width=682px}

**Figure 90: Text Notes**

### 7.5.3 Configuring the PC Polling Channel

PC polling channel is enabled by default when a drive is selected within the Network folder or Project folder. All parameters available in the list are visible by ID name and are automatically updated according to the product.

<span id="page-83"></span>

![](_img/p0083-01.png){width=682px}

**Figure 91: Parameter ID and Name**

###### Procedure

1. Select a parameter in the parameter list and click _Next_ to update the _Add Channel_ dialog.

2. Configure A/div (value/division).

![](_img/p0083-06.png){width=638px}

*Figure 92: Storing Values*

3. Define the position number (vertical zero line on the Y axis). If there are several signals on top of each other, it is useful to have them plotted apart.

4. Set color and tick _Marker_ to differentiate the different curves in a black and white printout. Each curve gets a marker as box, triangle, cross, and so on.

5. Click _OK_ to generate the curve graph.

<span id="page-84"></span>

![](_img/p0084-01.png){width=638px}

**Figure 93: Generate Curve Graph**

6. Right-click the channel box to open the _Add Channel_ dialog and add extra channels.

![](_img/p0084-04.png){width=638px}

**Figure 94: Open Add Channel Dialog**

### 7.5.4 PC Polling Channel Properties

More settings can be configured by right-clicking the _Scope_ window and selecting _Properties_ . It is possible to specify:

- General parameter sample settings.

- Sample trigger settings.

- Cursor settings.

<span id="page-85"></span>

##### General parameter sample settings

The _General_ tab holds 4 basic settings for the _Scope Properties_ :

- Seconds per division (SEC/DIV).

- Time format.

- Buffer size in samples.

- Polling rate in milliseconds.

![](_img/p0085-07.png){width=682px}

**Figure 95: Basic Scope Settings**

**Table 2: Format and Range of the Basic Scope Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Format</strong></th><th><strong>Value range</strong></th></tr>
<tr><td>SEC/DIV</td><td>Time base on the X-axis</td><td>0.0001–1.000.000.000 s</td></tr>
<tr><td>Time format</td><td>Year, month, date, hour, seconds, and mil-liseconds</td><td>–</td></tr>
<tr><td>Buffer size</td><td>Number of data sets in the buffer</td><td>0–1.000.000</td></tr>
<tr><td>Polling rate</td><td>Time in milliseconds between 2 samples</td><td>–</td></tr>
</table>
</div>

NOTE: For systems with large inertia, a low sampling rate may be used since the value changes slowly. For systems with low inertia, a high sampling rate is needed.

NOTE: Setting _Polling Rate_ to _As fast as possible_ means that VLT® Motion Control Tool MCT 10 does not control the actual time between each sample. This can lead to a high jitter between 2 samples.

##### Trigger

The trigger function starts the sampling of values only when a certain value is reached. This reduces the need for large buffer sizes. A trigger is also a valuable tool to see if values cross borders where the drive does not store any warnings.

<span id="page-86"></span>

![](_img/p0086-01.png){width=682px}

**Figure 96: Trigger Functions**

**Table 3: Descriptions of the Trigger Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Trigger functions</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Source</td><td>Source channel.</td></tr>
<tr><td>Level</td><td>Level where the trigger has to be activated.</td></tr>
<tr><td>Mode</td><td>Auto starts the trigger automatically when Resume All is pressed. The trigger line is set to the time when Resume was pressed. Nor-mal (Norm) activates the trigger when level and slope settings are fulfilled.</td></tr>
<tr><td>Slope</td><td>Sets if the value must rise (source value goes from low values to high values) or the slope must fall (source value goes from high values to low values).</td></tr>
</table>
</div>

##### Cursor

Style defines the functionality of the cursor. The style contains 5 different possibilities:

- Value XY - Shows the time and value of each signal at the cursor location.

- Value X - Shows the time only.

- Value Y - Shows the value only.

- Delta X - Shows 2 cursors, and the time between the 2 cursors is calculated.

- Delta Y - Works like Delta X, but this time the difference between the 2 levels is calculated.

The pointer position defines the default position when a cursor is inserted in Scope.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Cursor</td><td>e30bu985.10</td><td>Inserts cursor in scope</td></tr>
</table>
</div>

### 7.5.5 Reuse of PC Polling Channel Settings

Often, the same settings are used when measuring with the PC polling channel on more than 1 drive. These settings can be reused either by copying an existing scope folder or by reusing an existing one.

Reconfigure the scope folder connection properties for another drive in the network by double-clicking an added channel. In the _Reconfigure Channel_ dialog, another drive on the same or a different fieldbus can be selected.

<span id="page-87"></span>

![](_img/p0087-01.png){width=682px}

**Figure 97: Reconfigure Channel**

### 7.5.6 Configuring the Drive Real-time Channel

_Drive real-time channel_ can be selected if the selected drive supports this functionality.

###### Procedure

1. Select the relevant drive.

   -Ü_Drive Real-time Channel_ opens the _Scope Properties_ dialog.

2. Configure the channels depending on what the actual drive supports.

<span id="page-88"></span>

![](_img/p0088-01.png){width=638px}

**Figure 98: Select Drive Real-time Channel**

All available parameters are listed by parameter name.

3. Configure the sample rate for each channel using the time format HH:MM:SS:zzz.

4. Configure the sampling mode through:

   - The trigger event.

   - Logging mode.

   - Samples before trigger options.

<span id="page-89"></span>

![](_img/p0089-01.png){width=638px}

**Figure 99: Configure Sampling Mode**

### 7.5.7 Using Advanced Triggers

The following example explains the setup of a trigger, which triggers the collection of data in the drive when the motor speed exceeds a certain limit.

Set up a comparator in the smart logic control to get a trigger signal when the motor speed exceeds a certain limit:

###### Procedure

1. Select the smart logic group.

2. Select a comparator not in use, 1310.0, and set it up to motor speed.

3. Set _Comparator Operator_ 13.11.0 greater than >.

<span id="page-90"></span>

![](_img/p0090-01.jpg){width=638px}

**Figure 100: Smart Logic View**

4. Set _Comparator Value_ 1312.0 to the required value.

5. Set up the trigger event in the _Drive Real-time Channel Properties_ dialog to comparator 0.

6. Set the logging mode to log once on trigger.

7. Press _OK_ to enable the setup.

![](_img/p0090-07.png){width=638px}

**Figure 101: Trigger Event**

8. Press _Start (resume) poll_ to start logging.

   -ÜThe dialog for defining the real-time log style opens.

<span id="page-91"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > Diagnostics

![](_img/p0091-01.png){width=638px}

*Figure 102: Real-time Log Style*

### 7.5.8 Drive Real-time Channel Properties

More settings can be configured by right-clicking the _Scope_ window and selecting _Properties_ .

It is possible to reconfigure all drive real-time channel settings and also to configure:

- SEC/DIV and time format.

- Appearance settings.

- Cursor settings.

![](_img/p0091-08.png){width=682px}

**Figure 103: Reconfigure Drive Real-time Channel Settings**

Besides being able to reconfigure the settings made from the _Drive Real-time Channel Properties_ dialog, SEC/DIV and the time format are configurable.

##### SEC/DIV

The SEC/DIV and Time format functionalities are similar to the PC polling channel functionality, see 7.5.3 <u>Configuring the PC Polling Channel.</u>

<span id="page-92"></span>

##### Appearance

Each channel name can be renamed.

The Units/Div, Position, Marker, and Color functionalities are similar to the PC polling channel functionality.

##### Cursor

The functionality is similar to the PC polling channel functionality.

### 7.5.9 Communication Control

The _Scope_ toolbar has 4 main buttons for communication control.

**Table 4: Functions of the Control Buttons**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Control button</strong></th><th></th><th><strong>Function</strong></th></tr>
<tr><td>Start Data Acquisition</td><td>e30bt560.12</td><td>MCT 10 scope starts collecting the re-quested data from the drive network.</td></tr>
<tr><td>Stop Data Acquisition</td><td>e30bt561.12</td><td>MCT 10 stops collecting data and there is no communication to the drive network while the scope part is active on the screen.</td></tr>
<tr><td>Resume All (Tracking)</td><td>e30bt562.12</td><td>Activates the tracking mechanism. MCT 10 starts the readout of variables to the screen and to the buffer. Variables are checked against the trigger settings. If the buffer has been partially filled (use of the Pause All Tracking function), MCT 10 continues to fill data into the buffer.</td></tr>
<tr><td>Pause All (Tracking)</td><td>e30bu986.10</td><td>Deactivates the tracking. The buffer re-mains at its current state, no new data is shown. The buffer pointer keeps its current position.</td></tr>
</table>
</div>

### 7.5.10 Additional Functionality

Select _Resume_ poll to start tracking. To stop tracking, click _Stop poll_ or _Pause all tracking_ . The tracking continues until the buffer is filled (default 1000 samples). If the tracking stops due to a filled buffer, the buffer has to be emptied before a new track can be activated. Clear the buffer and reset the scope in 1 step by clicking the icon shown in Figure 104.

**Figure 104: Clear all Buffer for the Channel**

Alternatively, the buffer can be cleared individually.

![](_img/p0092-14.png){width=82px}

<span id="page-93"></span>

![](_img/p0093-02.png){width=294px}

**Figure 105: Individually Clearing the Buffer**

**Table 5: Functions of the Main Buttons**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Name</strong></th><th></th><th><strong>Description</strong></th></tr>
<tr><td>Reset Scope</td><td>e30bt567.12</td><td>Clears all buffers for the channel at once. This is more convenient if many channels are activated at the same time, or if a new channel is added to an existing track. Be-fore new values can be added to a track,<br>all channel buffers must be emptied, since MCT 10 requires that all buffers have the same amount of data.</td></tr>
<tr><td>Export to Excel</td><td>e30bt568.12</td><td>Enables storing scope data in a file which Microsoft Excel can open. A Save file dialog appears, making it possible to store the file in an appropriate location.</td></tr>
<tr><td>Scope Storage</td><td>e30bt858.11</td><td>Enables storing scope data in a file on the hard disk. Save to the hard disk to avoid the limitation of 1 million points in the project file.</td></tr>
<tr><td>Open Scope History Viewer</td><td>e30bt859.11</td><td>Open scope data saved on the hard disk.</td></tr>
</table>
</div>

### 7.5.11 Scope Storage

Enable scope storage or persistent data storage in _Scope Properties_ . In _Scope Properties_ , it is also possible to change and select where data should be saved.

<span id="page-94"></span>

![](_img/p0094-01.png){width=682px}

**Figure 106: Scope Properties**

If polling data in scope when scope storage is selected, data is saved in both the project file and on the hard disk. However, the project file is limited to 1 million points. When the limit is exceeded, VLT® Motion Control Tool MCT 10 replaces the oldest point with the latest point.

## 7.6 Export Log Files

All log files can be exported to the desktop in 1 compressed .zip file.

###### Procedure

1. Select _Help_ ⇒ _About_ .

![](_img/p0094-08.png){width=638px}

2. Click _Export log files_ .

![](_img/p0094-10.png){width=638px}

<span id="page-95"></span>

![](_img/p0095-01.png){width=638px}

<span id="page-96"></span>
