# 5 Parameter Setup

## 5.1 Introduction

This chapter explains how to control a drive using the VLT® Motion Control Tool MCT 10. After starting the MCT 10, the main window looks like the example shown in <u>Figure 24.</u>

![](_img/p0037-04.png){width=612px}

**Figure 24: MCT 10 Main Window**

## 5.2 User Interface

### 5.2.1 Display

The VLT® Motion Control Tool MCT 10 has 2 views:

- Left view.

- Right view.

#### Left view

The left view shows the network view (real, online) and the project view (simulated, offline) of the drive network.

Use the left view to:

- Add or delete folders and elements.

- Store changes into the Project folder.

Store changes made to the real online set-up into the Project folder in the simulated, offline setup for later use.

For more information on saving data, refer to <u>6.12.2 Saving a Project.</u>

The left view is organized in a tree structure and contents can be expanded or collapsed as required. Click +/- to expand/collapse the folder.

#### Right view

The right view shows details of the element highlighted in the left view. In the right view, the elements of the drive network can be programmed.

<span id="page-38"></span>

![](_img/p0038-01.jpg){width=682px}

**Figure 25: Details Shown in the Right View**

#### Toolbar

A toolbar shows icons for the most commonly used functions.

![](_img/p0038-05.png){width=396px}

**Figure 26: Toolbar**

Activate the toolbar under _View_ in the main menu bar, where the toolbar is tick-marked when it is active. To deactivate the toolbar, select _View_ ⇒ _Toolbar_ . Check that the toolbar is no longer tick-marked.

### 5.2.2 Network and Project Folders

The Network folder gives access to physical devices operating in the field. Use Network to configure the physical drive as with the LCP. Configuration changes made in the Network folder are therefore saved only in the physical device in the field. The Network folder contains online data.

The Project folder contains offline data.

NOTE: Changes made in the Network folder are not saved automatically to the Project folder.

#### Network mode - online

The Network folder contains the drives, low harmonic drives, active filters, and/or soft starters online connected to the PC. Monitor and change the parameter settings exactly as if operating on the control panel.

Data entered online is stored in the drive, low harmonic drive, active filter, or soft starter only, not on the hard disk. For information on saving data to the hard disk, refer to <u>6.12.2 Saving a Project.</u>

<span id="page-39"></span>

#### Project mode - offline

The Project folder contains the user-defined network of drive, low harmonic drive, active filter, and/or soft starter.

Data entered offline is stored on hard disk.

Use the Project folder to:

- Open a project file.

- Insert folders.

- Store project-related files in any format, for example, Word or PDF.

## 5.3 Setting Up Drives and Folders

### 5.3.1 Inserting a New Folder

1. Right-click the Project folder or select _Insert_ in the main menu bar.

2. Select _New_ .

3. Select _Folder_ or _File Folder_ .

### 5.3.2 Setting Up Drives, Active Filters, or Soft Starters

Insert the drive, the active filter, or the soft starter in a project folder as follows:

   1. Right-click in the left view or click _Insert_ in the main menu bar.

   2. Select _New_ .

   3. Select the appropriate device type.

-ÜInserting a drive opens the _New Drive_ window.

<span id="page-40"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > Parameter Setup

![](_img/p0040-01.png){width=690px}

*Figure 27: New Drive Window*

The _New Drive_ window consists of 4 sections:

![](_img/p0040-03.png){width=690px}

It is mandatory to fill in all fields. The different selections are available from the drop-down menus. Once the new drive is added to the Project folder, the drive data is stored in the offline Project folder. To view the data, click the drive icon.

<span id="page-41"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > Parameter Setup

![](_img/p0041-01.png){width=690px}

*Figure 28: View the Drive Data*

To change the stored drive data, right-click the specific drive icon and select _Properties_ .

### 5.3.3 Setting Up Low Harmonic Drives

Insert a low harmonic drive in a project folder as follows:

1. Right-click the left window or select _Insert_ in the main menu bar.

2. Select _New_ .

3. Select _Drive_ .

4. Enter all relevant data in the _New Drive_ dialog and click _Make LHD_ .

<span id="page-42"></span>

![](_img/p0042-01.png){width=638px}

**Figure 29: Entering Data for a New Low Harmonic Drive**

NOTE: The _Make LHD_ option is only available when the power size and voltage ranges of the drive correspond to the supported low harmonic drive.

5. Enter all active filter data in the _New Filter_ dialog. Ensure that the fieldbus address used for the active filter is not used for other components.
ÜThe low harmonic drive is visible in the project as a composition of the drive and the active filter.

![](_img/p0042-06.png){width=690px}

*Figure 30: Low Harmonic Drive Shown in the Project Folder*

<span id="page-43"></span>

### 5.3.4 All Parameters Folders

A new _Drive_ folder contains an _All Parameters_ folder. This folder comprises a series of subfolders with generic names. There is no rename function for these folders. The generic folders within most drives consist of the following subfolders:

- Operation and display.

- Load and motor.

- References and limits.

- Inputs and outputs.

- Special functions.

- Serial communication.

- Technical functions.

The generic folders can vary according to the type of drive selected.

![](_img/p0043-11.png){width=285px}

**Figure 31: Subfolders in the All Parameters Folder**

The generic folders comprise parameters relevant to the drive type selected.

### 5.3.5 Array Parameters

Parameters containing array data are shown as a matrix in the right view, where the rows of the matrix are defined as ID.1, ID.2, and so

on. For example, array parameters parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration are shown over several entries as 915.1, 915.2, 915.3, and 916.1, 916.2, 916.3 in the right view.

![](_img/p0043-18.png){width=682px}

**Figure 32: Array Parameters**

<span id="page-44"></span>

### 5.3.6 Sorting

The Danfoss products listed under _Network_ or _Project_ can be sorted according to:

- Folder name.

- Series.

- Software version.

- Address (communication address).

- Power size.

- Voltage.

Click the sorting bar and select the relevant sorting option.

**Figure 33: Sorting Options**

## 5.4 Customizations

### 5.4.1 Customized Views

Select _View_ in the main menu bar to see the display options. The following options are available:

- Show or hide the toolbar.

- Show or hide the status bar.

- Large icons/small icons view.

- View as list of folders and elements.

- View with details of network and project elements.

<span id="page-45"></span>

![](_img/p0045-01.png){width=614px}

**Figure 34: The View Menu**

### 5.4.2 Customize Parameter View Settings

Apply the selected parameter view settings to subfolders, to an entire project, or to the entire application, that is, all VLT® Motion Control Tool MCT 10 folders in network or project mode.

1. Right-click the parameter cell or setup column.

2. Select _Apply Parameter View Settings_ .

![](_img/p0045-08.png){width=638px}

**Figure 35: Applying Parameter View Settings**

3. Select the relevant option and click _OK_ .

### 5.4.3 Customize Background Color

To customize the background color of the views, go to _Options_ ⇒ _Online Parameter Grid Settings_ .

<span id="page-46"></span>

![](_img/p0046-01.png){width=296px}

![](_img/p0046-02.png){width=223px}

**Figure 36: Customizing Background Color**

1. Select _Restore Default_ to restore factory default background color for online environment.

2. Click _[…]_ to open a standard true color picker.

3. Select _Add to Custom Colors_ for customizing colors for later usage.

### 5.4.4 Customize Parameter View

The parameters shown in the right view are presented in a series of columns, containing ID, parameter name, 4 setups, units, and factory setup.

Select _Parameter view_ ⇒ _Set-up_ ⇒ _Remove Menu_ .

NOTE: Changes made to the removed setup are still stored in VLT® Motion Control Tool MCT 10 and can be shown by selecting _Customize Columns_ .

1. Right-click a column.

2. Select _Customize Columns_ .

3. In the left view of the _Customize Columns_ dialog, select the field to be added or removed.

![](_img/p0046-15.png){width=296px}

![](_img/p0046-16.png){width=254px}

**Figure 37: Customize Columns Dialog**

4. Click either _Add_ or _Remove_ .

5. Change the order of the fields in the right view by clicking _Move Up_ or _Move Down_ .

6. Right-click a column and select _Apply Parameter View Settings_ .

<span id="page-47"></span>

![](_img/p0047-01.png){width=638px}

**Figure 38: Apply Parameter View Settings**

7. Select if the settings should apply to the subfolders, the entire project, or the entire application.

### 5.4.5 Filtering Parameters

Filter the parameters in the right view according to the following settings:

**Table 1: Available Filter Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Setting</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Read only</td><td>Only read-only parameters are shown.</td></tr>
<tr><td>Read &amp; Write</td><td>Only read &amp; write parameters are shown.</td></tr>
<tr><td>Changed parameters</td><td>Only parameters that have been changed in the current session are shown.</td></tr>
<tr><td>All</td><td>All parameter groups are shown.</td></tr>
<tr><td>Group</td><td>One or more parameter groups are shown according to selection.</td></tr>
</table>
</div>

1. Right-click any column in the right view.

2. Select the appropriate filtering setting or the appropriate filtering group.

![](_img/p0047-10.png){width=638px}

**Figure 39: Filtering Columns**

### 5.4.6 Customize Columns

1. Right-click any column.

2. Select _Customize Columns_ .

<span id="page-48"></span>

![](_img/p0048-01.png){width=638px}

**Figure 40: Customize Columns Menu**

3. Highlight a field to change the order.

![](_img/p0048-04.png){width=638px}

**Figure 41: Change Order of Fields**

4. Select _Move Up_ , _Move Down_ , or _Remove_ .

Removed columns are still stored in the memory and can be retrieved into the right view by highlighting the relevant field name and selecting _Add_ .

## 5.5 Parameter Edit

The parameter structures in VLT® Motion Control Tool MCT 10 and in the drive are the same. Modify the parameter by double-clicking the relevant parameter entry. If an entry cell is shaded, the parameter is read-only and cannot be modified.

<span id="page-49"></span>

![](_img/p0049-01.png){width=682px}

**Figure 42: Editing Parameters**

Change the parameter setup by manually entering new values in the cells in the right view. Alternatively, change the parameter setup by importing values from an active drive using the _Read From Drive_ function.

If a parameter value is set to an illegal value, an error is shown. Parameters can be edited in 2 different modes:

- Inline.

- Dialog-based.

![](_img/p0049-07.png){width=682px}

**Figure 43: Edit Parameter View**

<span id="page-50"></span>

#### Inline edit

In inline edit mode, the available setting options are shown without any detailed descriptions of the options. Inline edit is only recommended for experienced users.

#### Dialog-based edit

To have details of parameters available while editing, use dialog-based edit. The parameter details are:

- Parameter options.

- Ranges.

- Functions.

Enter dialog-based edit by deselecting inline edit.

## 5.6 Comparison of Parameters

Parameter settings can be compared to the parameter settings in another drive. Comparisons can be made either to another drive inside the project or to an online drive. The comparison function evaluates whether settings inside the drive have been changed, or checks if 2 or more drives have the same settings.

##### Procedure

1. Activate the function by highlighting the base drive for comparison and select _Compare_ .

![](_img/p0050-13.png){width=638px}

**Figure 44: Comparison**

2. Select the drive to compare with.

<span id="page-51"></span>

This drive can be an online drive from the network, or it can be a drive in the offline folder (Project folder).
ÜThe result of a comparison can be stored in an ASCII text file for documentation or for subsequent import into a spreadsheet.

It is possible to compare all setups, or to compare 1 setup to another.

![](_img/p0051-04.png){width=690px}

*Figure 45: Comparison Result*

## 5.7 Compare Multiple Drives

Comparing multiple drives is done via the menu. The project drive has to have the correct addresses. If necessary, the addresses can be changed in the project properties by right-clicking the project and selecting _Drive's Properties_ .

<span id="page-52"></span>

![](_img/p0052-01.png){width=682px}

**Figure 46: Drive's Properties**

Only drives from the same product series can be compared and written. If the series do not match, a status message is shown.

![](_img/p0052-04.png){width=682px}

**Figure 47: Drive Series Mismatch**

To start the comparison, right-click the project drive and select _Compare Multiple Drives._

<span id="page-53"></span>

![](_img/p0053-01.png){width=682px}

**Figure 48: Selecting Compare Multiple Drives**

A window appears which shows the relevant drives being read.

![](_img/p0053-04.png){width=682px}

**Figure 49: Drives Being Read**

When the read is complete, the comparison window appears.

<span id="page-54"></span>

![](_img/p0054-01.png){width=682px}

**Figure 50: Comparison Window**

The parameters in the red block are those which are set differently in the compared drives.

The parameters in the yellow block have not been compared.

The parameters in the green block have the same settings in the compared drives.

For common setup parameters, only setup 1 is compared. The result is shown as _All Setups_ .

##### Exceptions

There are some parameters that, for technical reasons, are not written/compared. These parameters include some communication parameters (8-31 Address, 9-18 Node Address, and 12-01 IP Address). Trying to write these parameters would cause loss of communication.

Furthermore, safety parameters are not written.

## 5.8 View Change Log

When configuring a drive, active filter, or soft starter from the project, it is possible to view the change log containing the changes made by the user only, or the changes made including the dependent parameters.

User-defined changes can be read out by right-clicking _All Parameters_ and selecting _Minimal Changeset_ .

<span id="page-55"></span>

![](_img/p0055-01.png){width=682px}

**Figure 51: Minimal Changeset**

Changes made including the dependent parameters can be read out by right-clicking _All Parameters_ and selecting _Compare parameters with default values_ .

<span id="page-56"></span>

![](_img/p0056-01.png){width=682px}

**Figure 52: Compare Parameters with Default Values**

## 5.9 Read Drive Operation Status

The drive can be in 2 different operating conditions:

- Auto On

- Off

The operation status can be monitored via the LCP or VLT® Motion Control Tool MCT 10. Use MCT 10 to monitor the actual operation status by clicking a drive in the network. Select _Refresh Status_ to update the status information. Parameters can only be written to drives in operation status _Off_ .

<span id="page-57"></span>
