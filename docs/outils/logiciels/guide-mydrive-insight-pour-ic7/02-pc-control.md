# 2 PC Control

## 2.1 Introduction to MyDrive® Insight

MyDrive® Insight is a software tool that supports the commissioning, engineering, and monitoring of the iC7 series.

NOTE: The guide is documented for MyDrive® Insight version 2.20.0 or above. To utilize the latest MyDrive® Insight functions, make sure to uninstall older versions of MyDrive® Insight from the workstation.

## 2.2 Getting Started with MyDrive® Insight

As a prerequisite, ensure that MyDrive® Insight is installed on the device (PC or laptop). MyDrive® Insight can be downloaded and installed from MyDrive® Suite, available here: <u>https://suite.mydrive.danfoss.com/</u>

1. To establish a point-to-point connection between the drive and the device, use the communication interface X0 and the RJ45 Ethernet port on the device by using a standard Ethernet cable.

If the device does not have an RJ45 Ethernet port or it is already in use, then a conventional adapter from USB to RJ45 can be used. To connect several drives at the same time, use an Ethernet switch between the PC and the control unit.

![](_img/p0006-09.png){width=638px}

**Figure 1: Connection to the PC**

1 Ethernet switch

2. When the drive is powered up and in _Ready_ state, open MyDrive® Insight on the device and the drive is recognized.

3. To establish the connection, select the drive from the list of live devices.

![](_img/p0006-14.png){width=638px}

**Figure 2: Establish Connection**

- Once the connection is established, the drive is marked with a green connection symbol in MyDrive® Insight.

<span id="page-7"></span>

![](_img/p0007-01.png){width=638px}

*Figure 3: Connection Established*

4. To interact with the drive, navigate to the required screen in MyDrive® Insight. The example picture shows the _Device Info_ screen.

![](_img/p0007-03.png){width=638px}

**Figure 4: Device Info**

- 2.3 Accessing Parameters and Understanding Parameter Screens in MyDrive® Insight

   1. To access the parameters of the connected drive, click _Setup and Service_ .

   2. Click _Parameters_ > _Live._

![](_img/p0007-08.png){width=638px}

*Figure 5: Setup and Service*

<span id="page-8"></span>

![](_img/p0008-01.png){width=593px}

**Figure 6: Parameters (Live)**

      - 1 Parameter group: Navigate through the different 2 Search field: Use the search function to find a parameter groups in the drive. specific parameter from the currently selected group.

      - 3 Value field: View and change a parameter value 4 _PC Control_ button: Switch to PC control to start or or selection. All the parameters for the drive are stop the drive using MyDrive® Insight. shown on the Live screen.

      - 5 Favorites: Select a parameter as a favorite by clicking the star in its row. Open the favorites panel on the right side of the screen by clicking the star at the top of the page.

3. Navigate through the parameter groups.

   - a. Click the parameter group (1) from the Live pane.

   - b. Click the parameter subgroup (2).

   - c. Repeat step b. until the right level of parameter sub group (3) is reached to find the specific parameters (4).

<span id="page-9"></span>

![](_img/p0009-01.png){width=617px}

**Figure 7: Navigating the Parameter Groups**

NOTE: When in a specific parameter group, only parameters in that parameter group and any subgroups can be accessed.

#### Searching for a specific parameter

Type the search term in the _Search_ field. The search returns all parameters in the selected group and subgroups that have the search term in the name.

In the following example, all parameters with _DC-Link_ in the name are listed in the search results.

NOTE: When in a specific parameter group, the search is limited to the parameters in that group and subgroups. When in Overview, the search is performed on all parameters.

![](_img/p0009-08.png){width=682px}

**Figure 8: Search Function**

![](_img/p0009-10.png){width=696px}

<span id="page-10"></span>

## 2.4 Viewing and Changing Parameter Settings

When in a specific parameter group, all parameters related to the parameter group are shown. Depending on the access type of the parameter, there is a possibility to view the parameter setting or change the current selection or value of the parameter.

![](_img/p0010-03.png){width=682px}

**Figure 9: Parameter Overview**

**Table 1: Legend Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th><th><strong>Further information</strong></th></tr>
<tr><td>1</td><td>Index</td><td>Based on the parameter group structure, the index defines the location of the para-meter. The index is not used as a unique identifier of a parameter.</td></tr>
<tr><td>2</td><td>Name</td><td>Name of the parameter.</td></tr>
<tr><td>3</td><td>Status parameters and parameters with no write permission</td><td>The current status or value of a parame-ter. The parameter value is shown in a light gray color and cannot be changed.</td></tr>
<tr><td>4</td><td>Selection parameters</td><td>To see all selections available for the para-meter, click the value in the Value field.</td></tr>
<tr><td>5</td><td>Range parameters</td><td>The parameter value can be modified within the defined range (maximum and minimum values).</td></tr>
<tr><td>6</td><td>Value</td><td>The current value of the parameter.</td></tr>
<tr><td>7</td><td>Default</td><td>The factory setting (default value) of the parameter.</td></tr>
<tr><td>8</td><td>Min and Max</td><td>When applicable, the minimum and maxi-mum values of the parameter are shown in the Min and Max.</td></tr>
</table>
</div>

<span id="page-11"></span>

**Table 1: Legend Table -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Legend</strong></th><th><strong>Description</strong></th><th><strong>Further information</strong></th></tr>
<tr><td>9</td><td>Unit</td><td>When applicable, the unit of the parameter is shown in the Unit field.</td></tr>
<tr><td>10</td><td>Number</td><td>The identifier for each parameter. The iden-tifier is independent and decoupled from the parameter index values, and is unique per option.</td></tr>
<tr><td>11</td><td>Help</td><td>Click the ? button to see a description about the parameter.</td></tr>
<tr><td>12</td><td>Favorites (star)</td><td>Clicking the Favorites icon adds the para-meter to Favorites.</td></tr>
</table>
</div>

## 2.5 PC Control: Operating the Drive Using MyDrive® Insight

To operate the drive using PC control, click the _Control Panel_ button in MyDrive® Insight. The following illustration shows the required steps to operate the drive via MyDrive® Insight.

![](_img/p0011-05.png){width=682px}

**Figure 10: Operate the Drive Using MyDrive® Insight**

1. Click the _REQUEST CONTROL_ button (1).

2. To confirm secure operational conditions while controlling the drive using MyDrive® Insight, click _Continue_ (2).

3. Use the _START_ , _STOP_ , and _COAST STOP_ buttons (3) to perform drive operations. Use the sliders (4) to increase or decrease the reference speed.

4. To reset active faults whose triggering conditions have been removed, click _RESET FAULTS_ (5).

<span id="page-12"></span>

NOTE: For protected faults, a reset requires power cycling the drive.

5. For ease of access, click the Pin button (6) to make the control panel be constantly visible on the screen.

## 2.6 Datalogger

The Datalogger feature in MyDrive® Insight enables the monitoring and recording of various signals and related data for selected drives.

1. Open Datalogger.

   - a. Select the drive (1).

   - b. Navigate to _Logs & Reports_ > _Datalogger_ > _Parameter datalogger_ (2).

![](_img/p0012-08.png){width=638px}

**Figure 11: Navigating to Datalogger**

The following image shows the Datalogger main controls:

![](_img/p0012-11.png){width=638px}

**Figure 12: Datalogger Screen**

   - 1 Open the window to select available Datalogger files 2 The list of Datalogger settings. for viewing.

   - 3 Datalogger status. 4 Enable or disable Datalogger. When disabled, all Datalogger configuration settings are inactive. When enabled, Datalogger is active and operates based on the configuration settings.

   - 5 Force the trigger. This button triggers Datalogger 6 Arm Datalogger. After clicking this button, Datalogger manually. is ready for triggering.

   - 7 Apply any changed settings.

2. Select signals to monitor.

<span id="page-13"></span>

Click the _Add signal_ button under the _Signals_ heading. A _Signal_ field appears. Click the _Signal_ field to select the signals that are logged. The signal list opens in a new window:

![](_img/p0013-02.png){width=638px}

**Figure 13: Signals List**

3. Enter the required settings.

![](_img/p0013-05.png){width=638px}

**Figure 14: Datalogger Settings**

The following table describes the Datalogger settings:

<span id="page-14"></span>

**Table 2: Datalogger Settings Fields**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Field description</strong></th></tr>
<tr><td>Sample time (ms)</td><td>Set the frequency of the datalogger captures. Enter a sample time in ms.</td></tr>
<tr><td>Window time (s)</td><td>Define the length of a capture, or the size of the capture win-dow. Enter the window time in seconds.<br>High sample rates and large capture times that result in large capture files may be rejected when the configuration is ap-plied.</td></tr>
<tr><td>Storage</td><td>Select the location to which datalogger capture files are stored. Available selections are:<br>• <strong>RAM</strong>: Files are stored to the RAM of the drive.<br>• <strong>Flash</strong>: Files are stored to the flash of the drive.</td></tr>
<tr><td>Trigger position (s)</td><td>Adjust the slider to set the position of the trigger in the cap-ture window. Setting the trigger position to 0 means the dat-alogger capture starts at the time of the trigger. Setting a larger value means that the datalogger capture starts before the trigger has occurred.</td></tr>
<tr><td>Trigger type</td><td>Following are the trigger types:<br>• <strong>No trigger</strong>(manual trigger only).<br>• <strong>Equal</strong>triggers when the value of the trigger source variable is equal to trigger level 1.<br>• <strong>Not equal</strong> triggers when the value of the trigger source variable is not equal to trigger level 1.<br>• <strong>Greater than</strong>triggers when the value of the trigger source variable is greater than trigger level 1.<br>• <strong>Greater than or equal to</strong> triggers when the value of the trigger source variable is greater than or equal to trigger level 1.<br>• <strong>Less than</strong>triggers when the value of the trigger source variable is less than trigger level 1.<br>• <strong>Less than or equal to</strong> triggers when the value of the trigger source variable is less than or equal to trigger level 1.<br>• <strong>Rising edge</strong>triggers when the value of the trigger source variable rises above trigger level 1. If the trigger source is already above trigger level 1, the trigger must first drop below the trigger level.<br>• <strong>Falling edge</strong>triggers when the value of the trigger source variable falls below trigger level 1. If the trigger source<br>is already below trigger level 1, the trigger must first rise above the trigger level.</td></tr>
<tr><td>Trigger level 1</td><td>Defines the trigger level associated with the defined trigger type.</td></tr>
<tr><td>File name</td><td>Name of the file for datalogger capture.</td></tr>
</table>
</div>

<span id="page-15"></span>

**Table 2: Datalogger Settings Fields -** (continued)

![](_img/p0015-02.png){width=653px}

*Figure 15: Trigger Source List*

4. Click _Apply Settings_ .

![](_img/p0015-04.png){width=637px}

**Figure 16: Apply settings**

5. Click _Arm Device_ to arm the datalogger.

<span id="page-16"></span>

Datalogger is now ready to capture the selected signals according to the settings.

![](_img/p0016-02.png){width=690px}

*Figure 17: Captures*

Alternatively, to view a captured datalog file, click the _Select Record_ button shown in the following figure.

![](_img/p0016-04.png){width=643px}

**Figure 18: Select Record Button**

## 2.7 Backup and Restore

### 2.7.1 MyDrive® Insight Backup

The Backup feature in MyDrive® Insight allows storing the parameter settings of the drive into a MyDrive® Insight project file or into storage on the drive (control panel, control card Flash memory, or an optional microSD card).

To use the microSD card as a storage device, the microSD card must be inserted in the slot on the interface module located behind the control panel, as shown in the following illustration.

![](_img/p0016-10.png){width=682px}

**Figure 19: MicroSD Card Slot**

<span id="page-17"></span>

The following are the types of microSD card supported by the interface module. The card must be formatted for the file system FAT32.

- Secure Digital (SD) card

- Secure Digital High Capacity (SDHC)

- Secure Digital Extended Capacity (SDXC)

NOTE: SDHC cards are recommended as they are delivered preformatted to FAT32.

### 2.7.2 Backing up the Drive

1. To back up a drive, select the drive and navegate to _Setup & Service_ > _Parameters_ > _Live_ .

2. Click the _Create Backup_ icon shown in the following figure.

![](_img/p0017-10.png){width=638px}

**Figure 20: Create Backup icon**

      -  A screen to select the backup destination opens. The destinations for creting a backup file are:

         - ¢ **Project:** Back up into an existing project or a new project.

         - ¢ **Device file system:** Create a backup to 1 of the available memory devices of the drive.

   3. Click _Next_ .

   4. This step depends on the backup destination selection:

      - a. If _Project_ was selected, give the backup file a name and description.

      - b. If _Device file system_ was selected, select where to save the backup. The selections are control panel, flash, RAM, or an (optional) microSD card. It is possible to specify a name for the backup file as well.

   5. Click _Backup_ .

-  Once backup is completed, a notification screen about it appears. If a _Project_ backup was created, the backup is shown in the project menu under _Parameters_ .

<span id="page-18"></span>

![](_img/p0018-01.png){width=690px}

*Figure 21: Backup File in the Menu*

### 2.7.3 Restoring the Backup to the Drive

1. To restore backed-up data to a drive, select the drive and navigate to _Setup & Service_ > _Parameters_ > _Live_ .

2. Click the _Restore_ icon shown in the following image.

![](_img/p0018-05.png){width=638px}

**Figure 22: Restore Data Icon**

3. Select the source of the backup which is to be restored to the drive.

<span id="page-19"></span>

![](_img/p0019-01.png){width=320px}

**Figure 23: Source of Backup to Restore**

4. If _Project_ is the restore source, select the backup source device and view the available backup files.

![](_img/p0019-05.png){width=637px}

**Figure 24: Select the Backup**

5. Select the correct backup to restore.

6. The system shows a summary of the project to be restored and the device it will be restored to. Click _Compare_ to compare contents of the backup to the current data on the target device.

<span id="page-20"></span>

![](_img/p0020-01.png){width=638px}

**Figure 25: Restore summary**

Click _Next_ to proceed.

7. Select the files for restoring data into the drive, as shown in the following image, and click _Next_ .

   - It is possible to include or exclude Ethernet port settings when restoring the data. It is also possible to restore customizations, such as Modbus interface mappings.

NOTE: To restore functional safety related values, log in as a Safety Admin user.

![](_img/p0020-07.png){width=292px}

**Figure 26: Restore Data**

8. To confirm the restore action, click _Restore_ .

<span id="page-21"></span>

![](_img/p0021-01.png){width=701px}

**Figure 27: Confirm the Restore**

-  After the data restore is successful, the system shows a summary of the results. The restore operation can be successful even if all the data was not restored.

<span id="page-22"></span>

![](_img/p0022-01.png){width=690px}

*Figure 28: Data Restore Results*

<span id="page-23"></span>

<span id="page-24"></span>

![](_img/p0024-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
