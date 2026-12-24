# 6 Operation

## 6.1 Reading and Writing Parameters

Parameter settings can be read from or written to an online connected drive.

Most parameters are read/write and can thus be configured. Other parameters are read-only and cannot be configured. Use the filter function to view which parameters are read/write or read-only.

Select the values to be read/written and then select the _Read From Drive_ or _Write To Drive_ menu.

The following options are available:

- A single parameter in the right view.

- All parameters in the left view.

- A parameter group in the left view, for example, the Load and Motor group.

The read-from-drive and write-to-drive functions apply to the whole section.

Select _Options_ in the menu bar to access a range of functions.

![](_img/p0057-12.png){width=682px}

**Figure 53: Select Options**

## 6.2 Read From Drive Settings

Select the required options for reading from an active drive.

##### Setups

Select to read visible setups only or to read all setups.

##### Drive differences

If field device software and the MCT 10 software versions are not identical, specify the acceptable level of compatibility errors.

Select _Allow drive differences_ to ignore all compatibility errors.

Select _Allow drive version difference_ to restrict the acceptable compatibility errors to those occurring in different software versions but in the same drive series. Select _Do not allow drive differences_ not to accept differences between online devices and offline devices.

<span id="page-58"></span>

##### Save as default settings

Activate _Read From Drive_ settings for all reads from the drive.

![](_img/p0058-03.png){width=682px}

**Figure 54: Read from Drive Settings**

## 6.3 Write to Drive Settings

Select the required options for writing to an active drive, which then becomes applicable for all writing to drives.

![](_img/p0058-07.png){width=682px}

**Figure 55: Write to Drive Settings**

##### Write option

By default, _Write All Parameters_ is selected. This means that all read and write parameters are written to online drives.

If selecting _Write Changed Parameters_ , only the subset of parameters different from default is written. This selection improves performance.

## 6.4 Communication Fault Tolerance

Set an acceptable number of communication faults before disconnecting. The default number of failures is 1000.

<span id="page-59"></span>

![](_img/p0059-01.png){width=682px}

**Figure 56: Fault Tolerance**

## 6.5 Connection Properties

To read or write between online and offline drives, configure the connection properties in the offline project. If the fieldbus does not refer to an available drive in the network tree, VLT® Motion Control Tool MCT 10 is not able to identify the online drive.

Reconfigure the fieldbus by right-clicking the offline project and select _Properties_ ⇒ _Connection_ .

Configure the fieldbuses added to the network tree in the _Fieldbus_ drop-down list.

## 6.6 Read From Drive

Values can be read from an active drive by right-clicking a selection and then selecting _Read from drive_ .

![](_img/p0059-09.jpg){width=682px}

**Figure 57: Read from Drive**

Once _Read from drive_ is selected, the software accesses the online device and shows the _Drives Check_ window. This window contains a list of drives with detected compatibility issues.

<span id="page-60"></span>

![](_img/p0060-01.png){width=544px}

**Figure 58: Drives Check Window**

Select _Details_ to view details on the different properties between project device (based on database information) and online device (the connected drive).

![](_img/p0060-05.png){width=682px}

**Figure 59: Details**

The color codes indicate the level of compatibility between the project drive and the connected drive for each property.

To continue the reading process, define an action in the _Drives Check_ dialog. The default action is _Continue_ . Other available selections are:

- Skip the drive.

- None.

<span id="page-61"></span>

- Update project and continue.

The same action can be applied to all devices at a time instead of 1 by 1.

If selecting _Skip the drive_ , VLT® Motion Control Tool MCT 10 does not read that particular device, but continues reading the other devices.

_Continue_ resumes reading. Acknowledge and accept any differences found.

_Update project and continue_ activates the read-from-drive process, and it deletes the data in the project drive and replaces it with data from the connected drive.

NOTE: The _Update from connected_ selection deletes and replaces all information stored in the project drive. To retain the information entered into the project drive, select _Continue_ .

Once the read-from-drive process is completed, the display shows details of both the _Connected Drive Information_ and the _Database Information_ .

![](_img/p0061-08.png){width=682px}

**Figure 60: Read-from-drive Process Completed**

## 6.7 Changing the PROFINET Host Name

As of VLT® Motion Control Tool MCT 10 version 4.3, the domain name and host name can be changed via the _Read-from-drive Process Completed_ dialog.

###### Procedure

1. Click _Change domain or host name_ .

<span id="page-62"></span>

![](_img/p0062-01.png){width=638px}

![](_img/p0062-02.png){width=638px}

ÜThe values entered in the dialog are written to parameter 12-07 Domain Name and parameter 12-08 Host Name.

## 6.8 Write to Drive

###### Procedure

1. Right-click a parameter column title in the right view or click _Communication_ in the main menu bar.

2. Select _Write to drive_ .

<span id="page-63"></span>

![](_img/p0063-02.png){width=611px}

**Figure 61: Write to Drive**

## 6.9 Write to Multiple Drives

Add addresses in the _Address_ field and in the _Secondary Addresses_ field. _Secondary Addresses_ in the right view is enabled for DP-V1, Ethernet, Serial, and Dummy.

![](_img/p0063-06.png){width=682px}

**Figure 62: New Drive Dialog**

Write parameter values to the main address and to secondary addresses. If the drive is not available on the configured address, it must be skipped.

If a drive is configured with secondary addresses, the _Write to Multiple Drives_ context menu is enabled on the right-view parameters, on the parameter headers context menu on the left-view group, and on the drive menu.

<span id="page-64"></span>

![](_img/p0064-01.png){width=682px}

**Figure 63: Examples, Write to Multiple Drives, Right-View Parameters**

<span id="page-65"></span>

![](_img/p0065-01.png){width=682px}

**Figure 64: Examples, Write to Multiple Drives, Parameter Headers Context Menu, and Drive Menu**

## 6.10 Polling

### 6.10.1 The Polling Function

When in network mode, MCT 10 automatically polls the parameters in the right view to update their status continuously to reflect live operation.

### 6.10.2 Stop Polling

To stop polling, for example, to freeze and analyze a particular moment:

<span id="page-66"></span>

###### Procedure

1. Click _Communication_ in the main menu bar.

2. Select _Stop polling_ .

Alternatively, click the _Stop polling_ icon in the toolbar. **Figure 65: Stop Polling Icon**

### 6.10.3 Resume Polling

###### Procedure

1. Click _Communication_ in the main menu bar.

2. Click _Resume polling_ .

Alternatively, click the _Resume polling_ icon in the toolbar. **Figure 66: Resume Polling Icon**

### 6.10.4 Using Smart Polling (Intelligent Scan Frequency)

While VLT® Motion Control Tool MCT 10 is polling the parameter grid, the LCP becomes slow. To improve LCP usability, configure MCT 10 to enable smart polling. Enabling smart polling slows down the polling when the LCP is connected.

###### Procedure

1. Click _Options_ in the main menu bar.

2. Select _Online Parameter Grid Settings_ .

<span id="page-67"></span>

![](_img/p0067-01.png){width=638px}

**Figure 67: Selecting Online Parameter Grid Settings**

3. Tick the checkbox _Enable Smart Polling (slow down the polling when the LCP is connected_ ).

![](_img/p0067-04.png){width=638px}

**Figure 68: Ticking the Checkbox**

## 6.11 Changing the Setup of a Field Device

###### Procedure

1. Open the Network folder.

2. Select the relevant device.

3. Select _Stop_ on the toolbar to stop polling.

4. Change the settings in the setup columns in the right view.

<span id="page-68"></span>

ÜThe changes are implemented online in the field device, but are not recorded.

## 6.12 Save Changes to a Hard Disk

### 6.12.1 Record Online Changes

###### Procedure

1. Select the relevant device in the Network folder.

2. Right-click the device and select _Copy_ .

3. Select the Project folder.

4. Right-click and select _Paste_ .

5. Select _File_ from the main menu bar.

6. Select _Save As_ .

7. Save the device file into a directory in the storage location.

### 6.12.2 Saving a Project

###### Procedure

1. Click _File_ in the main menu bar.

2. Select _Save_ .

Alternatively, click the _Save_ icon in the toolbar.

### 6.12.3 Including Drive Information

It is not possible to open a project file including a firmware version not supported by VLT® Motion Control Tool MCT 10. Including the drive information in the project file makes it possible to open in other installations with MCT 10 without having the firmware installed.

By opening the project file, the drive information is updated similarly to:

- Selecting _Update Drive Support_ under _Tools_ in the main menu bar.

- Downloading the drive information from an online drive.

The drive information is saved in the project file.

### 6.12.4 Exclude Drive Information

###### Procedure

1. Click _Options_ in the main menu bar.

2. Select _Project properties_ .

3. Click _Include drive support in project_ .

<span id="page-69"></span>

![](_img/p0069-01.png){width=638px}

**Figure 69: Save Drive Information**

## 6.13 Import of Older Dialog Files

For users working with VLT set-up software dialog, the files generated with these software packages can be imported into the VLT® Motion Control Tool MCT 10.

Files from DOS versions and Windows versions can be imported to the MCT 10 software. Following a successful import, the MCT 10 places the imported files in an imported files folder.

![](_img/p0069-06.png){width=682px}

**Figure 70: Import Older Dialogs**

Due to limitations in some of the former PC tools, some functionalities cannot be imported, for example, functions such as showing changed values only.

<span id="page-70"></span>

## 6.14 Printing

There are 2 print options in VLT® Motion Control Tool MCT 10:

- Print project.

- Print selected folders.

Both options are in the _File_ menu in the main menu bar. Alternatively, right-click the _Project_ icon and select _Print project_ .

To print a folder, right-click a folder icon within the project and select _Print selected folders_ .

Select _Print project_ to print parameter settings for an entire project. Select _Print selected folders_ to print parameter settings for part of a project.

**Figure 71: Print Options**

Select the wanted print language from the drop-down list.

![](_img/p0070-10.png){width=296px}

##### Changed parameters

Print either parameters that have been changed from factory setting or all parameters.

##### Options

Select which setup to print.

##### More

Click _More_ to be able to print selected parameter groups only.

<span id="page-71"></span>

![](_img/p0071-01.png){width=682px}

**Figure 72: Example of Print Selection**

## 6.15 Update Database Information

If the VLT® Motion Control Tool MCT 10 database information is outdated, updates are available either in <u>[https://](https://suite.mydrive.danfoss.com) [suite.mydrive.danfoss.com](https://suite.mydrive.danfoss.com) or, when this is not possible, by reading from the drive itself.

When the MCT 10 database for a drive is outdated, the drive icon is shown with a red line through it and the _Database information_ fields show the message _Not supported_ .

<span id="page-72"></span>

![](_img/p0072-01.png){width=682px}

**Figure 73: Drive not Supported**

Update the database either by right-clicking the drive icon and selecting _Download drive info_ , or by clicking _Download drive info_ .

![](_img/p0072-04.png){width=682px}

**Figure 74: Database Update**

To start reading from the drive, select _Yes_ .

<span id="page-73"></span>

When reading from the drive is complete, the drive icon no longer has a red line through it, and the _Database information_ shows settings identical to the _Connected drive information_ .

Also, the parameter settings are shown in capital letters.

## 6.16 Update Drives Firmware Support in MCT 10

The VLT® Motion Control Tool MCT 10 can be updated regardless of the firmware of the drive.

Download upgrades from the Danfoss website <u>[www.danfoss.com.](https://suite.mydrive.danfoss.com/content/tools)</u>

![](_img/p0073-06.png){width=682px}

**Figure 75: Update the MCT 10 Software**

NOTE: The update files can be installed without administrator rights in Microsoft operating systems.

## 6.17 Software Compatibility

The VLT® Motion Control Tool MCT 10 project files can open legacy version project files.

For project files older than version 3.17, use a separate conversion tool for opening these files.

![](_img/p0073-12.png){width=682px}

**Figure 76: Select Conversion Tool**

<span id="page-74"></span>

![](_img/p0074-01.png){width=426px}

**Figure 77: Convert Old Files**

When MCT 10 has been updated, project files saved with a newer firmware version can be opened and used. Refer to <u>Figure 78</u> for an example.

![](_img/p0074-05.png){width=682px}

**Figure 78: Use Updated MCT Software**

## 6.18 Actual Software Version

Open the _About_ box to see the actual software version of VLT® Motion Control Tool MCT 10

NOTE: System information can be copied directly to the Windows clipboard.

<span id="page-75"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > Operation

![](_img/p0075-01.png){width=682px}

**Figure 79: Copy System Information**

## 6.19 Conversion Wizard

### 6.19.1 Conversion

It is required that database versions, power size, voltage range, and option configuration of the source match the destination drive. Differences can be converted using 1 of the conversion wizards available in VLT® Motion Control Tool MCT 10:

- VLT to FC series conversion.

- FC series to FC series conversion.

NOTE: If the parameter database of a source drive is different from the database on the destination drive, it cannot be written without errors signaled during write to drive.

### 6.19.2 VLT to FC Series

#### 6.19.2.1 VLT to FC Series Converter Function

It is possible to convert, for example, a VLT® 5000 drive to a VLT® AutomationDrive FC 302 via the conversion matrix VLT® Motion Control Tool MCT 10.

<span id="page-76"></span>

![](_img/p0076-01.png){width=682px}

**Figure 80: Conversion**

#### 6.19.2.2 Converting Multiple Drives

###### Procedure

   1. Select the _Tools_ menu and activate _Drive Conversion Wizard_ .

   2. In the subsequent dialogs, select the drives for conversion.

-ÜWhen converted, a new VLT® AutomationDrive FC 302 drive is created in the Project folder.

![](_img/p0076-08.png){width=690px}

*Figure 81: Conversion of Multiple Drives*

#### 6.19.2.3 Import Drive from Excel

Use this function to create a VLT® AutomationDrive project based on an Excel sheet. For example, import of VLT® 3000 settings from an Excel sheet into a new FC 302.

An example file is attached in VLT® Motion Control Tool MCT 10 (vlt3000conversion.xls). This example file can be edited and used for converting from VLT® 3000 to FC 302.

<span id="page-77"></span>

NOTE: Detailed knowledge of Microsoft Excel formula editing is required.

### 6.19.3 FC Series to FC Series Conversion

1. Right-click the drive to be converted.

2. Select _Convert Drive..._ from the context menu.

![](_img/p0077-05.png){width=638px}

**Figure 82: Convert Drive**

3. Select the target drive.

4. Add a name to the drive in the field _Drive Name_ .

<span id="page-78"></span>

![](_img/p0078-01.png){width=638px}

**Figure 83: Assign Name to Drive**

<span id="page-79"></span>
