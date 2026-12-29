# 3 User Interfaces and How to Configure

## 3.1 Overview of User Interfaces

To interact with a Danfoss iC7 Series converter, use either the control panel as a simple and direct interface, or the software tool MyDrive® Insight for more advanced interaction with the converter. The control panel can be mounted directly on the converter, or close to the converter by using a control panel mounting kit.

With MyDrive® Insight, the converter can be accessed from a remote place if the infrastructure is in place and the network provides the required access rights.

## 3.2 Control Panel

The chapter provides an overview about the different control panel options, the related elements, important features and functionalities, and quick guidance on how to use the control panel.

### 3.2.1 iC7 Control Panel Options

The iC7 series offers a broad range of interfaces which suit different connectivity requirements to support wireless regulations.

The iC7 Series offers the following 2 different control panel options. Refer to the relevant Design Guide for information on which control panels are available to your product.

![](_img/p0024-12.png){width=360px}

*Figure 11: Control Panel Options.*

- **Blind Panel OPX00:** This panel shows the basic status of the converter and fieldbus indicators. The panel is typically used when only limited interaction with the converter is required after installation and commissioning, or when the converters are controlled by fieldbus.

- **Control Panel 2.8 OPX20:** This panel is the standard user interface, and used when frequent interaction with the converter is required. The panel enables easy setup of the converter via parameters, monitoring the converter status, and shows event notifications.

<span id="page-25"></span>

![](_img/p0025-02.png){width=92px}

Control Panel 2.8 0PX20 has the following features:

- 2.8” monochromatic user interface with a display resolution of 240 x 160 pixels.

- Visual LEDs to illustrate converter status and fieldbus communication.

- Halo indicator with 3 colors to illustrate converter status at a glance.

- A display which can be customized to show required or essential information.

- Buttons to control the converter locally, including a toggle button to easily switch between local and remote control.

- Parameter widgets which support alphanumeric and special characters, integers, floating points, date time formats, selection lists, and commands to configure application data.

- Help texts to support in operating the system.

### 3.2.2 Control Panel Elements

The control panel provides an interface for configuring and controlling the converter easily. The section describes the elements for all control panel options.

![](_img/p0025-13.png){width=463px}

Figure 12: Control Panel elements.

<span id="page-26"></span>

![](_img/p0026-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Name of Element</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Fieldbus Indicators</td><td>The LEDs indicate the status of the communication interface X1 and X2.<br>• <strong>[ST]</strong><br>o Green blinking LED indicates that the communication interfaces are in normal operating state.<br>o Red blinking LED indicates that an error has occurred, and communication is not possible.<br>• <strong>[X1]</strong><br>o Green blinking LED indicates data exchange on communication interface X1.<br>o Red blinking LED indicates an error during data exchange on communication interface X1.<br>• <strong>[X2]</strong><br>o Green blinking LED indicates data exchange on communication interface X2.<br>o Red blinking LED indicates an error during data exchange on communication interface X2.</td></tr>
<tr><td>2</td><td>Display</td><td>Enables access to content and settings. The display provides detailed information about the status of the converter.</td></tr>
<tr><td>3</td><td>Converter Status Indicators</td><td>The LEDs indicate the status of the converter.<br>• <strong>[WARN]</strong><br>o When this text is lit in yellow, it indicates a warning-level event.<br>• <strong>[READY]</strong><br>o When this text is lit in white, it indicates that the converter is ready for operation.<br>o When this text is blinking white (1 Hz), it indicates that the converter is powered on but is not ready.<br>• <strong>[FAULT]</strong><br>o When this text is lit in red, it indicates a fault.<br>The status of the converter is also indicated by the Halo, which has the same color indicators as the converter status texts on the control panel.</td></tr>
<tr><td>4</td><td>Back button</td><td>Navigates to the previously viewed screen or a menu level above the current menu.</td></tr>
<tr><td>5</td><td>REM/LOC</td><td>Toggles the converter between remote and local operation.</td></tr>
<tr><td>6</td><td>Run button</td><td>Starts the operation of the converter.</td></tr>
<tr><td>7</td><td>RUN LED</td><td>The indicator has the following states:<br>• <strong>On:</strong> Start command is applied and the converter is modulating.<br>• <strong>Off:</strong> The converter has stopped, and the start command is not applied.</td></tr>
</table>
</div>

<span id="page-27"></span>

![](_img/p0027-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Name of Element</strong></th><th><strong>Description</strong></th></tr>
<tr><td>8</td><td>OFF LED</td><td>The indicator has the following states:<br>• <strong>Steadily on:</strong> The indicator is in this state because of either of the following two reasons:<br>o The converter is not modulating and is coasted.<br>o The stop signal is applied, output is active, and the converter is ramping down until coast or restart. Ramp times, protections, and stopping functions prolong this state.<br>• <strong>Flashes for 3 seconds</strong>: Indicates that the start command is initiated, but the converter is not able to start.<br>• <strong>Off:</strong> The converter is in operation, a start signal is applied, and the output is active. This also includes ramping, running on reference, and AMA. <strong>Note:</strong> When a fault has occurred in the converter, the LED is on though the start command is available. If there is a fault event, and the start command is disabled and reinitiated again, the Off LED blinks.</td></tr>
<tr><td>10</td><td>Info button</td><td>Provides more detailed information about an event that has occurred in the converter. Pressing Info also shows a context sensitive help for parameters.</td></tr>
<tr><td>11</td><td>Arrow buttons</td><td>• <strong>Arrow buttons:</strong> Used to navigate within the different screens and menus.<br>• <strong>[OK]:</strong> Primarily used to confirm selections and data in the control panel display.</td></tr>
<tr><td>12</td><td>Home/Menu button</td><td>Toggles between Home screen and the current parameter menu, to allow quick access to key status information during parameter setup.</td></tr>
</table>
</div>

### 3.2.3 Control Panel Basic Configurations

The basic configurations of the control panel include:

- A readout of the status of the motor and the converter, including warnings and faults.

- Navigable menus, where the parameter settings of the converter can be viewed and changed.

#### 3.2.3.1 Starting the Converter and Control Panel Display

While the converter is powering up until it is ready to operate, the control panel display shows the following:

![](_img/p0027-10.png){width=243px}

Figure 13: Control Panel display on startup.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>1</td><td>The panel software version</td></tr>
</table>
</div>

![](_img/p0027-13.png){width=617px}

When the converter is started, it takes 25–30 s for the converter to be in ready state and for the control panel display to change to the Home screen (default).

<span id="page-28"></span>

![](_img/p0028-02.png){width=92px}

#### 3.2.3.2 Understanding Readout Screens

When the converter is in ready state, the control panel display shows the Home screen. By default, the Home screen is shown as follows, however the Home screen can be customized.

![](_img/p0028-05.png){width=363px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="2">Active Front End LOC</td></tr>
<tr><td colspan="2">105.0%</td></tr>
<tr><td colspan="2"></td></tr>
<tr><td rowspan="3">DC-Link Voltage 1024.6 V Grid Voltage 690.0 V Grid Frequency 50.0 Hz Heat Sink Temperature 93.1 °C Control Unit Temperature 45.7 °C</td><td></td></tr>
<tr><td></td></tr>
<tr><td></td></tr>
</table>
</div>

Figure 14: Home screen (Donut View vs. Line view)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>1</td><td>The name of the application software</td></tr>
<tr><td>2</td><td>The current control place of the converter. REM indicates remote control and LOC indicates local control. The</td></tr>
<tr><td></td><td>visible arrow indicates that the converter is in running state.</td></tr>
<tr><td>3</td><td>The DC-voltage reference. The local reference can only be changed when the converter is in local control.</td></tr>
<tr><td>4</td><td>The scroll bar. The scroll bar indicates whether the screen is in the upper Readout Screen 1 or lower Readout</td></tr>
<tr><td></td><td>Screen 2 position, when in the menu structure or parameters</td></tr>
<tr><td>5</td><td>The readout value as a donut infographic view. It is possible to show only a single readout in a donut view.</td></tr>
<tr><td></td><td>When more than 1 readout is configured, the screen changes to a line view. A minimum of 2 and a maximum of 5 readouts are shown in the line view.</td></tr>
</table>
</div>

Press the down arrow on the control panel when in Readout Screen 1, and the control panel screen navigates to Readout Screen 2. As a factory default setting, the control panel shows 5 readout values, as shown in the preceding image.

#### 3.2.3.3 Changing the Content of the Readout Screens

This chapter outlines an example procedure for changing or customizing the content of Readout Screen 1. The same procedure is applicable for Readout Screen 2.

1. To start the screen content editing mode, press [OK] for a minimum of 5 seconds. The screen changes as shown in the following image.

![](_img/p0028-13.png){width=604px}

Figure 15: Typical Readout Screen

2. Remove an existing readout by pressing the up-arrow button on the control panel and navigating to the Remove readout button (-) on the UI and pressing it.

<span id="page-29"></span>

![](_img/p0029-01.png){width=92px}

### Application Guide

![](_img/p0029-03.png){width=258px}

Figure 16: Add and remove readout buttons

**NOTICE**

When the remove readout button is pressed, the last readout on the list is removed.

3. Add a readout to the screen by navigating to the Add readout button (+) on the UI and pressing it. To move between the Add readout and Remove readout buttons, press the left or right arrow buttons on the control panel.

4. After pressing the Add readout button, select the readout to be added.

![](_img/p0029-09.png){width=214px}

Figure 17: Updating the readout screen

5. Add more readouts by pressing the Add readout button and selecting a readout.

6. After selecting the readouts to be added or removed from the list, press [OK].

7. To exit the screen content editing mode, press the [Home] or [Back] button.

![](_img/p0029-14.png){width=213px}

Figure 18: Updated readout screen

**NOTICE**

The readout screens can also be adjusted using parameter group **5.2 Control Panel** . For more information, see Device Settings (Menu Index 5).

#### 3.2.3.4 Adjusting Display Backlight and Contrast

When in Readout Screen 1 or Readout Screen 2, it is possible to adjust the backlight intensity and contrast of the display.

To adjust the display backlight and contrast settings, press the [Info] button and any of the arrow buttons of the control panel. The settings are shown on the screen:

<span id="page-30"></span>

![](_img/p0030-01.png){width=92px}

### Application Guide

![](_img/p0030-03.png){width=218px}

Figure 19: Intensity change of backlight and contrast

- To change the intensity of the backlight, keep pressing the [Info] button along with either the up or down arrow buttons of the control panel.

- To change the contrast, keep pressing the [Info] button along with either the left or right arrow buttons of the control panel.

#### 3.2.3.5 Parameter Group Screen and Overall Navigation

Pressing the [Home/Menu] button toggles between the readout screens and the parameter group screen. The content of the parameter group screen can vary depending on the current level of the parameter group. A typical parameter group screen is shown in the following image.

![](_img/p0030-09.png){width=236px}

Figure 20: Parameter group screen

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>1</td><td>Name and control state of the converter.</td></tr>
<tr><td>2</td><td>The menu readout header. It shows the DC-link Voltage, Grid Voltage, and Grid Frequency (left-to-right)</td></tr>
<tr><td>3</td><td>Previous and Next arrow icons. Press the icons to navigate 1 level above or below in the parameter group</td></tr>
<tr><td></td><td>structure. When the Previous or Next arrow is not shown, it indicates that the view is at the top or bottom of the menu structure, respectively.</td></tr>
<tr><td>4</td><td>Name of the application software that is active in the converter.</td></tr>
</table>
</div>

## Basic navigation techniques

To navigate through and within the different parameter groups, use the navigation buttons of the control panel.

- To navigate to different parameter groups, press the up or down arrows of the control panel.

- • To navigate to parameter subgroups or parameters within a parameter group, press the left or right arrows of the control panel.

- To navigate to a higher level in the parameter/parameter group screens press the Back button, and to navigate to a lower level press the OK button.

<span id="page-31"></span>

![](_img/p0031-01.png){width=92px}

### Application Guide

![](_img/p0031-03.png){width=219px}

Figure 21: Parameter navigation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>1</td><td>Previous button when in a parameter group.</td></tr>
<tr><td>2</td><td>When parameters are defined as readout only, the current value is shown below the parameter name. A black</td></tr>
<tr><td></td><td>outline around the parameter without any highlighting indicates that the value of the parameter cannot be changed.</td></tr>
</table>
</div>

#### 3.2.3.6 Changing the Selections of a Parameter

When a parameter has selections, the parameter index and name are highlighted in black. The example parameter in this procedure is **P2.1.6 Unit Voltage Class** .

![](_img/p0031-08.png){width=210px}

Figure 22: Changing selection in a Parameter

1. To view the selections of the parameter, press the right arrow button or [OK] on the control panel. The selections available for the parameter are shown on the screen.

![](_img/p0031-11.png){width=210px}

*Figure 23: Selections for a Parameter*

2. To browse through the selections, press the up or down arrow buttons.

3. To select a selection, press [OK].

#### 3.2.3.7 Changing a Parameter Value

The example parameter in this procedure is **P2.1.1 Grid Nominal Frequency** .

1. Go to parameter **P2.1.1 Grid Nominal Frequency** and press [OK].

2. To go to the values before or after the decimals, use the left and right arrow buttons. A black highlight on the digit indicates the location where the cursor is active.

<span id="page-32"></span>

![](_img/p0032-02.png){width=92px}

3. To increase or decrease the value, press the up and down arrow buttons. 4. Confirm the changes by pressing [OK].

The following illustration shows the process of changing the value of a parameter.

![](_img/p0032-05.png){width=642px}

Figure 24: Changing value in a parameter

#### 3.2.3.8 Locking the Control Panel Display

To avoid unintended interaction via the control panel, the control panel display can be locked.

To lock the control panel, press the [Back] button for 3 s. After 3 s, the following screen is shown.

![](_img/p0032-10.png){width=216px}

*Figure 25: Control Panel lock screen*

When the control panel is locked, pressing the control panel buttons has no effect. To unlock the control panel, press the [Back] button for 3 s.

### 3.2.4 Control Panel Shortcuts

The following table lists shortcuts in navigating in the control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Action</strong></th><th><strong>Precondition</strong></th><th><strong>Buttons</strong></th><th><strong>Activation Time</strong></th></tr>
<tr><td></td><td></td><td></td><td></td></tr>
<tr><td>Fast scroll</td><td>When in a menu or list of</td><td>Up and down arrows</td><td>1 s to activate</td></tr>
<tr><td></td><td>selections</td><td></td><td></td></tr>
<tr><td>Factory reset</td><td></td><td>Home + Back + down arrow</td><td>3 s to activate</td></tr>
<tr><td>Keypad lock</td><td></td><td>Back</td><td>3 s to activate or deactivate</td></tr>
<tr><td>Accessing DC-Link Voltage</td><td>Local Control Active</td><td>[OK]</td><td>&lt;1 s to activate</td></tr>
<tr><td>Reference editor</td><td>Home screen active</td><td></td><td></td></tr>
<tr><td>Editing Home screen readouts</td><td>Home screen active</td><td>[OK]</td><td>5 s to activate</td></tr>
<tr><td>Editing the Menu Readout</td><td>Any menu is active</td><td>[OK]</td><td>5 s to activate</td></tr>
<tr><td>header</td><td></td><td></td><td></td></tr>
<tr><td>Show active events</td><td>Home screen is active</td><td>Info</td><td>Single press</td></tr>
<tr><td>Adjusting screen contrast and</td><td>Home screen is active</td><td>Info + arrows</td><td>Continuous simultaneous</td></tr>
<tr><td>brightness</td><td></td><td></td><td>press</td></tr>
</table>
</div>

<span id="page-33"></span>

![](_img/p0033-02.png){width=92px}

## 3.3 MyDrive® Insight

MyDrive® Insight is a platform-independent software tool that supports the commissioning, engineering, and monitoring of the iC7 series. Some of the key features include:

- Fast and easy configuration and commissioning.

- Monitor the converters as part of daily operations or any others.

- Collect data and information for troubleshooting, maintenance, and service.

- Discovery and access to multiple converters in a network.

- Intuitive user interface.

- Notifications and visualizations on real-time information and events about the converter.

- PC control to perform operations such as starting or stopping the converter, set references, set direction, reset, and coast of the converter.

- Perform updates on single or multiple converters.

- Backup and restore of parameter settings.

- Data logging and analyzing for troubleshooting.

**NOTICE**

The section is documented for MyDrive® Insight version 2.8.0 or above. Make sure to uninstall earlier versions of MyDrive® Insight from the workstation to utilize the latest MyDrive® Insight functions.

**NOTICE**

The section MyDrive® Insight in the application guide covers basic information such as getting started with MyDrive® Insight, accessing and viewing or changing the parameters, and PC control to operate the converter using MyDrive® Insight. For further information on the different MyDrive® screens, see MyDrive® Insight for iC7 Application Guide.

**NOTICE**

The following figures and examples are from the iC7-Automation product. Thus, there are mentions of “iC7 Industry” and <u>parameter and index references that do not apply in this application. However, all the principles do apply.</u>

### 3.3.1 Getting Started with MyDrive® Insight

As a prerequisite, ensure that MyDrive® Insight is installed on the device (PC or laptop). MyDrive® Insight can be downloaded and installed from MyDrive® Suite, available here: <u>[https://suite.mydrive.danfoss.com/.](https://suite.mydrive.danfoss.com/)</u>

## Procedure:

1. To establish a point-to-point connection between the converter and the device, use the communication interface X0 and the RJ45 Ethernet port on the device by using a standard Ethernet cable.

<span id="page-34"></span>

![](_img/p0034-02.png){width=92px}

![](_img/p0034-03.png){width=568px}

Figure 26: Connection between PC and power converter.

2. When the converter is powered up and in Ready state, open MyDrive® Insight on the device and the converter is recognized.

![](_img/p0034-06.png){width=512px}

Figure 27: Confirm connection in MyDrive® Insight.

   3. To establish or confirm the connection, click the recognized converters.

- Once the connection is established, the drive is marked with a connection symbol (green color) in MyDrive® Insight, as shown.

<span id="page-35"></span>

![](_img/p0035-02.png){width=92px}

![](_img/p0035-03.png){width=641px}

![](_img/p0035-04.png){width=248px}

*Figure 28: Establish connection in MyDrive® Insight.*

4. Select the required interaction for the converter. In this example, the Device Info (About this device) screen is shown.

<span id="page-36"></span>

![](_img/p0036-01.png){width=92px}

### Application Guide

![](_img/p0036-03.png){width=640px}

Figure 29: Device info screen in MyDrive® Insight.

![](_img/p0036-05.png){width=617px}

The application guide covers basic information such as accessing <u>parameters and using the PC control in MyDrive® Insight.</u>

### 3.3.2 Accessing Parameters and Understanding Parameter Screens in MyDrive® Insight Viewing and Changing Parameters

1. To access the parameters of the connected converter, click Setup and Service.

2. Click Parameters → Live, as shown.

![](_img/p0036-10.png){width=361px}

*Figure 30: Setup and Service tab in MyDrive® Insight.*

## Parameter Screen Overview

The following is an overview of the Parameters (Live) screen in MyDrive® Insight. The parameters and groups from the following examples are from the iC7 Industry application and they do not exist in the Active Front End application.

<span id="page-37"></span>

![](_img/p0037-01.png){width=92px}

### Application Guide

![](_img/p0037-03.png){width=640px}

Figure 31: Parameters in the Live view in MyDrive® Insight.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td></td></tr>
<tr><td>1</td><td>Parameter group</td><td>Navigate through the different parameter groups in the converter.</td></tr>
<tr><td>2</td><td>Search field</td><td>Use the search function to find a specific parameter.</td></tr>
<tr><td>3</td><td>Value field</td><td>View and change a parameter value or selection. All the parameters for the</td></tr>
<tr><td></td><td></td><td>converter are shown on the Live screen.</td></tr>
<tr><td>4</td><td>PC Control button</td><td>Switch to PC control to start or stop the converter using MyDrive® Insight.</td></tr>
<tr><td>5</td><td>Favorites</td><td>Select a parameter as a favorite by clicking the star in its row.</td></tr>
</table>
</div>

## Navigate through different parameter groups

In the following figure, navigating to parameter subgroup 2.2.2 DC-Link Voltage Reference is shown as an example.

![](_img/p0037-08.png){width=643px}

Figure 32: Parameter group navigation in MyDrive® Insight.

1. Click the parameter group (1) from the Live panel.

2. Click the parameter subgroup (2).

<span id="page-38"></span>

![](_img/p0038-02.png){width=92px}

3. Repeat step 2, until the right level of parameter subgroup (3) is reached to find the specific parameters (4).

**NOTICE**

When in a specific parameter subgroup, only <u>parameters relevant to the parameter subgroup can be accessed.</u>

## Searching for a specific parameter

In the Search field, type the search term. The search returns all parameters that have the search term in the name, index, or number. In the following example, all parameters with DC-Link (1) in the name are listed in the search results (2). In the example the Overview tab is activated, which leads the search to be conducted within all parameter groups. The search can also be conducted inside a specific group or subgroup by activating the wanted group.

![](_img/p0038-08.png){width=637px}

Figure 33: Parameter search in MyDrive® Insight.

## Viewing and Changing Parameter Settings

When in a specific parameter group, all parameters related to the parameter group are shown. Depending on the access type of the parameter, there is a possibility to view the parameter setting or change the current selection or value of the parameter.

In the following picture, parameter group 4 Motor is shown as an example.

<span id="page-39"></span>

![](_img/p0039-02.png){width=92px}

![](_img/p0039-03.png){width=650px}

Figure 34: Parameter overview in MyDrive® Insight.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td></td></tr>
<tr><td>1</td><td>Index</td><td>Based on the parameter group structure, the index defines the location of the</td></tr>
<tr><td></td><td></td><td>parameter. The index is not used as a unique identifier of a parameter.</td></tr>
<tr><td>2</td><td>Name</td><td>Name of the parameter.</td></tr>
<tr><td>3</td><td>Value</td><td>The current values of the parameters. The values can be edited by clicking the</td></tr>
<tr><td></td><td></td><td>values in the value field.</td></tr>
<tr><td>4</td><td>Default</td><td>The factory setting (default value) of the parameter.</td></tr>
<tr><td>5</td><td>Min and Max</td><td>When applicable, the minimum and maximum values of the parameter are</td></tr>
<tr><td></td><td></td><td>shown in the Min and Max fields.</td></tr>
<tr><td>6</td><td>Unit</td><td>When applicable, the unit of the parameter is shown in the Unit field.</td></tr>
<tr><td>7</td><td>Number</td><td>The unique identifier for each parameter. The identifier is independent and</td></tr>
<tr><td></td><td></td><td>decoupled from the parameter index values.</td></tr>
<tr><td>8</td><td>Help</td><td>Click the “?” button to see a description about the parameter. For more</td></tr>
<tr><td></td><td></td><td>detailed descriptions, see chapter 7 Parameter Descriptions of this guide.</td></tr>
<tr><td>9</td><td>Favorites (star)</td><td>Clicking the Favorites icon adds the parameter to the Favorites tab.</td></tr>
</table>
</div>

### 3.3.3 PC Control to Operate the Converter Using MyDrive® Insight

To operate the converter using PC control, click the Control Panel button in MyDrive® Insight. The following illustration shows the different screens to operate the converter via MyDrive® Insight.

<span id="page-40"></span>

![](_img/p0040-02.png){width=92px}

![](_img/p0040-03.png){width=594px}

Figure 35: Operating the converter with MyDrive® Insight.

To access PC Control in MyDrive® Insight and operate the converter, perform the following:

1. Activate the PC control window by pressing the icon in the task bar (1).

2. Click the REQUEST CONTROL button (2).

3. Click Continue (3) to confirm secure operational conditions while controlling the converter using MyDrive® Insight.

4. Use the RUN button (4) to request a converter start. Use the STOP or COAST STOP buttons (5) to request the converter to stop. Note! If COAST STOP is performed, PC control must be released, or the main circuit breaker must be opened, to restart the converter in PC control.

5. Use the REF field (6) or the reference slider (7) to adjust the DC-Link Voltage reference. The actual value of the DC-Link Voltage can be monitored from the ACTUAL field (8) or from the blue indicator bar next to the reference slider.

6. To perform a fault reset, click RESET FAULTS (9).

7. For ease of access, click the Pin button (10) to make the control panel be constantly visible on the screen.

### 3.3.4 Datalogger

The datalogger in MyDrive® Insight enables the monitoring of signals and related information for the selected signals. To access the Datalogger feature, select the converter (1), then go to Graphs and Reports (2) → Datalogger (3).

<span id="page-41"></span>

![](_img/p0041-01.png){width=92px}

### Application Guide

![](_img/p0041-03.png){width=36px}

Figure 36: Navigation to the Datalogger in MyDrive® Insight.

The following figure shows the Datalogger main controls.

![](_img/p0041-06.png){width=624px}

Figure 37: Datalogger screen in MyDrive® Insight.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>1</td><td>Opens the window to select available Datalogger files for viewing.</td></tr>
<tr><td>2</td><td>Shows the list of Datalogger settings.</td></tr>
<tr><td>3</td><td>Shows the Datalogger status.</td></tr>
<tr><td>4</td><td>Enables or disables Datalogger. When disabled, all Datalogger configuration settings are inactive. When</td></tr>
<tr><td></td><td>enabled, Datalogger is active and operates based on the configuration settings.</td></tr>
<tr><td>5</td><td>Activates the force trigger. The 0 – 1 transition (rising edge) triggers Datalogger manually. This function is</td></tr>
<tr><td></td><td>typically used with automatic triggers.</td></tr>
<tr><td>6</td><td>Arms Datalogger. The 0 – 1 transition (rising edge) readies Datalogger for triggering.</td></tr>
<tr><td>7</td><td>Applies any changed settings.</td></tr>
</table>
</div>

#### 3.3.4.1 Configuring Datalogger

To configure the datalogger, the following are the 2 main steps:

- Configure the signals to be recorded using the datalogger.

- Configure the datalogger settings.

<span id="page-42"></span>

![](_img/p0042-02.png){width=92px}

## Procedure:

## 1. Open Datalogger.

![](_img/p0042-05.png){width=602px}

Figure 38: Datalogger settings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Field Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>Sample time</td><td>Enter a sample time in ms. The actual sample time depends on the switching frequency. Fast sample rate</td></tr>
<tr><td>(ms)</td><td>settings result in data changing slowly in the resulting log.</td></tr>
<tr><td>Window time (s)</td><td>Defines the size of the capture window. Enter the window time in seconds.</td></tr>
<tr><td></td><td>High sample rates and large capture times that result in large capture files may be rejected when the configuration is applied.</td></tr>
<tr><td>Storage</td><td>Select the location to which datalogger files are stored. Available selections are:</td></tr>
<tr><td></td><td>• RAM: Settings are stored to the RAM of the converter.<br>• Flash: Settings are stored to the flash of the converter.<br>• SD card: Data is stored on the (optional) microSD card.<br>The microSD cards supported are SD, SDHC, or SDXC which must be formatted for the FAT32 file system. SDHC is the recommended type, as they are delivered preformatted to FAT32.</td></tr>
<tr><td>Trigger position</td><td>Adjust the slider to position the trigger. Setting the trigger position to 0 indicates the datalogger</td></tr>
<tr><td>(s)</td><td>recording starts at the time of the trigger. Setting a negative value indicates that the datalogger recording</td></tr>
<tr><td></td><td>starts after the trigger has occurred. Setting a positive value indicates that the datalogger recording starts before the trigger has occurred.</td></tr>
</table>
</div>

<span id="page-43"></span>

![](_img/p0043-01.png){width=92px}

### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Field Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>Trigger type</td><td>Following are the trigger types:</td></tr>
<tr><td></td><td>• No trigger (manual trigger only)<br>• Equal triggers when the value of the trigger source variable is equal to trigger level 1.<br>• Not equal triggers when the value of the trigger source variable is not equal to trigger level 1.<br>• Greater than triggers when the value of the trigger source variable is greater than trigger level 1.<br>• Greater than or equal to triggers when the value of the trigger source variable is greater than or equal to trigger level 1.<br>• Less than triggers when the value of the trigger source variable is less than trigger level 1.<br>• Less than or equal to triggers when the value of the trigger source variable is less than or equal to trigger level 1.<br>• Rising edge triggers when the value of the trigger source variable rises above trigger level 1. If the trigger source is already above trigger level 1, the trigger must first drop below the trigger level.<br>• Falling edge triggers when the value of the trigger source variable falls below trigger level 1. If the trigger source is already below trigger level 1, the trigger must first rise above the trigger level.</td></tr>
<tr><td>Trigger level 1</td><td>Defines the trigger level associated with the defined trigger type. This level is used for all single-level</td></tr>
<tr><td></td><td>trigger types. The entry in the field defines the lower trigger level for window trigger types, such as bounds and out of bounds.</td></tr>
<tr><td>File name</td><td>Name of the file for datalogger recording.</td></tr>
<tr><td>Overwrite</td><td>Click the toggle button to turn the overwrite function on or off.</td></tr>
<tr><td></td><td>• On: Overwrite is enabled. A file number is not appended to the data log file. The datalogger overwrites a previous datalog file.<br>• Off: Overwrite is disabled. A file number is appended to the log file. For each datalog, the datalog file is Incremented and the previous datalog file is not overwritten.</td></tr>
<tr><td>Next file number</td><td>The number entered in this field is appended to the initial datalog file. Entry in the field is useful when</td></tr>
<tr><td></td><td>data- logs are previously available in the converter. The number is auto incremented with each datalog recording when the entry in Next file number is enabled.</td></tr>
<tr><td>Trigger mode</td><td>Select 1 of the following trigger modes.</td></tr>
<tr><td></td><td>• Single trigger mode: After a datalog recording, the datalogger must be rearmed before another trigger is allowed.<br>• Auto trigger mode: After a datalog recording, the datalogger automatically rearms and starts to accept triggers.</td></tr>
<tr><td>Trigger source</td><td>Click the Add signal button under the Trigger source heading. A Trigger source field appears. Click the</td></tr>
<tr><td></td><td>Trigger source field to select the signal source which is used for triggering the datalogger recording. The trigger source list opens in a new window:</td></tr>
<tr><td>Signals</td><td>Click the Add signal button under the Signals heading. A Signal field appears. Click the Signal field to</td></tr>
<tr><td></td><td>select the signals that are logged. The signal list opens in a new window.<br>Add more signals as necessary by clicking the Add signal button again.</td></tr>
</table>
</div>

## 2. Click Apply Settings.

![](_img/p0043-05.png){width=390px}

<span id="page-44"></span>

![](_img/p0044-01.png){width=92px}

### Application Guide

After the signal selection and the datalogger settings, the datalogger is ready to record the logs. To view a recorded datalog file, click either one of the icons shown in the figure. The file can be selected from the Captures tab or from the selected file system.

![](_img/p0044-04.png){width=624px}

Figure 39: Datalogger log file viewing possibilities.

### 3.3.5 Backup and Restore

The Backup feature in MyDrive® Insight allows to store the parameter settings of the converter into a new or existing project file, RAM, or Flash memory of the converter, or to an optional microSD card.

To use the microSD card as a storage device, the microSD card must be inserted in the slot on the interface module located behind the control panel, as shown in the following image.

![](_img/p0044-09.png){width=50px}

Figure 40: MicroSD card slot.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td></tr>
<tr><td>1</td><td>The microSD card slot</td></tr>
</table>
</div>

Following are the types of microSD card supported by the interface module, which must be formatted for the file system FAT32.

- Secure Digital (SD) card

- Secure Digital High Capacity (SDHC)

- Secure Digital Extended Capacity (SDXC)

**NOTICE**

<span id="page-45"></span>

![](_img/p0045-02.png){width=92px}

SDHC cards are recommended, as they are delivered preformatted to FAT32.

#### 3.3.5.1 Backing up the Converter

## Procedure

1. To back up the converter, select a converter, go to Setup & Services → Parameters → Live. 2. Click the icon as shown in the figure.

![](_img/p0045-07.png){width=624px}

Figure 41: Backup icon.

- This opens a screen to select the backup destination. The destinations to back up are:

   - **Project:** The user can back up an existing project or a new project.

   - **Device file system:** The user can back up to 1 of the available memory devices of the drive.

   3. Click Next.

   4. If Project was selected, give the backup file a name and description.

   - If Device file system was selected, select where to save the backup. The selections are flash, RAM, or an (optional) microSD card. It is possible to specify a name for the backup file as well.

   5. Click Backup to begin backup.

- Once backup is completed, a notification screen about it appears. If a project file was created, the backup is shown in the device menu under Parameters.

<span id="page-46"></span>

![](_img/p0046-02.png){width=92px}

![](_img/p0046-03.png){width=163px}

Figure 42: Backup file.

#### 3.3.5.2 Restoring the data into the Converter Procedure

1. To restore data to the converter, select a converter, go to Setup & Service → Parameters → Live.

2. Click the icon as shown in the following figure.

![](_img/p0046-08.png){width=624px}

Figure 43: Restore data icon.

3. Select the source of the data which must be restored to the converter.

<span id="page-47"></span>

![](_img/p0047-02.png){width=92px}

![](_img/p0047-03.png){width=330px}

Figure 44: Source of data to be restored.

4. Click Next to select the backup source device and view the available backup files. 5. If Project is the restore source, select the correct backup to restore. Click Next.

![](_img/p0047-06.png){width=328px}

Figure 45: Backup file selection.

6. Select the files for restoring data into the converter, as shown in the following figure, and click Next.

**NOTICE**

<span id="page-48"></span>

![](_img/p0048-02.png){width=92px}

It is possible to exclude Ethernet port settings when restoring data.

![](_img/p0048-04.png){width=292px}

Figure 46: Restore content selection.

7. The system asks for confirmation of the restore action. Click Restore.

![](_img/p0048-07.png){width=330px}

Figure 47: Restore confirmation.

 On successful restore of data, a message is showed.

<span id="page-49"></span>

![](_img/p0049-02.png){width=92px}
