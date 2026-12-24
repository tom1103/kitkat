# 11 SyncPos

## 11.1 SyncPos Handling

The VLT® 5000 and VLT® 5000 FLUX series have a SyncPos application option, which consists of a print card with a processor. For detailed information, refer to _Programmable SyncPos Motion Controller Operating Instructions_ .

VLT® Motion Control Tool MCT 10 can directly modify, read from, and write to SyncPos files. SyncPos files are stored within the MCT 10 files and do not require separate handling.

When a VLT® 5000 has a SyncPos option installed, the MCT 10 shows 2 icons after the drive has been selected:

- An _All parameters folder_ icon.

- A separate _SyncPos_ icon.

_Parameter group 7-** Controllers_ is incorporated under _All Parameters_ and applies to SyncPos.

NOTE: VLT® Motion Control Tool MCT 10 does not fully support the SyncPos application versions 1.xx and 2.xx. The SyncPos folder is available due to the lack of functionality in these initial versions.

## 11.2 Programs and Configuration File

### 11.2.1 Introduction to the SyncPos Programs

The SyncPos program consists of 2 main parts:

- Configuration file (*.cnf).

- Program files (*.m).

A configuration file consists of a series of SyncPos parameters which can be programmed. VLT® Motion Control Tool MCT 10 allows importing, exporting, and setting up SyncPos configuration files.

### 11.2.2 Programs

Programs can be inserted in the VLT® Motion Control Tool MCT 10 Project folder. When a new SyncPos program is selected, an untitled program is inserted in the SyncPos folder. The program can be edited, written, and exported as in the standalone SyncPos program. If a SyncPos program exists, it can be imported into the MCT 10 project.

### 11.2.3 Viewing the Configuration File

##### Procedure

1. Select _Configuration_ to view the drive configuration file in the right view of the screen.

2. To change the SyncPos settings, select the relevant drive in the right view to open a new editor (Cam Editor).

Refer to the Programmable SyncPos Motion Controller Operating Instructions for details on using the editor.

3. Change the settings.

4. Select _Compile_ (in _Settings_ in the main menu) or _Exit Program_ (in _File_ in the main menu).

5. When selecting _Exit Program_ , select _Read_ or _Write_ .

   -ÜThe _Confirm SyncPos write_ (or read) window pops up with 2 options for saving the SyncPos card.

6. Select the wanted option and select _Yes_ or _No_ .

When selecting _Yes_ , the information is written to the drive.

<span id="page-205"></span>

NOTE: If _Write to Drive_ is selected at the root of the drive, VLT® Motion Control Tool MCT 10 also writes the SyncPos files to the SyncPos options. This can lead to an unattended stop of the SyncPos card.

### 11.2.4 Importing and Exporting a Configuration File

This procedure describes how to import a configuration file to a SyncPos card. Exporting a file is done in the same way, but select _Export_ instead of _Import_ .

##### Procedure

1. Click the configuration file shown in the right view.

![](_img/p0205-06.png){width=605px}

**Figure 258: Import Configuration File**

![](_img/p0205-09.png){width=638px}

**Figure 259: Import Configuration File**

<span id="page-206"></span>

2. Select a configuration file for import from the computer directory.

3. Select the desired file and click _Open_ to import the file to the Configuration folder.

### 11.2.5 Editing and Saving a Configuration File

##### Procedure

1. Select the configuration file to view and edit.

   -ÜThe configuration editor opens.

2. Make the required changes to the configuration file.

3. Close the SyncPos application.

   -ÜThe _SyncPos Application Closed_ dialog appears.

![](_img/p0206-10.png){width=638px}

*Figure 260: SyncPos Application Closed*

4. Select

   - _Read_ to save changes to VLT® Motion Control Tool MCT 10.

   - _Write_ to save changes to the drive.

Reading or writing can take some time.

### 11.2.6 Importing Program Files

##### Procedure

1. Click a program shown in the right view.

<span id="page-207"></span>

![](_img/p0207-02.png){width=614px}

**Figure 261: Import Program to SyncPos Card**

2. Browse the computer to find the program to import.

![](_img/p0207-05.png){width=638px}

**Figure 262: Browse**

   3. Select the wanted program.

   4. Click _Open_ to import the program in the Programs folder.

-ÜThe import is now complete.

### 11.2.7 Setting a Program to Auto Start

If more than 1 program is stored in the Programs folder, it is possible to set 1 of them to start automatically when the device is turned on.

<span id="page-208"></span>

##### Procedure

1. Select the start-up program in the right view of the screen.

2. Right-click and select _Set As Auto Start_ .

![](_img/p0208-04.png){width=638px}

**Figure 263: Auto Start**
ÜThe program selected is then indicated with _Yes_ in the _Auto Start_ column.

### 11.2.8 Editing Source Code

For detailed information about the source code, refer to Programmable SyncPos Motion Controller Operating Instructions. To view or edit the source code, follow this procedure:

##### Procedure

1. Double-click _Program_ in the right view.

![](_img/p0208-11.png){width=615px}

![](_img/p0208-12.png){width=162px}

*Figure 264: View/Edit Source Code*

<span id="page-209"></span>

A range of editing operations are possible, described in detail in the Programmable SyncPos Motion Controller Operating Instructions.

### 11.2.9 Saving and Exiting Program

When editing a configuration file, a _SyncPos Application Closed_ dialog box pops up. Select _Read_ or _Write_ according to the instructions in the box.

NOTE: If there are programs in the SyncPos card, they are deleted without further warning.

![](_img/p0209-05.png){width=413px}

**Figure 265: Confirm SyncPos Write**

##### Procedure

1. Select _File_ ⇒ _Save_ in the menu bar to save the changes to the program file opened from the VLT® Motion Control Tool MCT 10 project.

2. Select _File_ ⇒ _Exit program_ in the menu bar to exit SyncPos.

<span id="page-210"></span>

![](_img/p0210-01.png){width=638px}

**Figure 266: Exit Program**

## 11.3 SyncPos Read from Drive

Parameters and SyncPos files can be read from a drive to a project.

##### Procedure

1. Right-click the root drive.

2. Select _Read from Drive_ .

<span id="page-211"></span>

![](_img/p0211-01.png){width=638px}

**Figure 267: SyncPos Read From Drive**

![](_img/p0211-03.png){width=638px}

*Figure 268: Files Overwritten*

3. Select _Yes_ to start reading and saving the configuration files and programs from the drive to the project.

## 11.4 SyncPos Write to Drive

All parameters and SyncPos files can be written to a drive.

##### Procedure

1. Right-click the root drive.

2. Select _Write to Drive_ .

<span id="page-212"></span>

![](_img/p0212-01.png){width=638px}

**Figure 269: Write to Drive**

![](_img/p0212-03.png){width=638px}

*Figure 270: Warning Files Overwritten*

   3. Select the required settings.

   4. Select _Yes_ to start writing.

- Ü For the preceding settings, the existing programs are deleted. Then the SyncPos program source files are written to the drive. Once the write is complete, check the contents of the Network folder to confirm that the write to drive was successful.

<span id="page-213"></span>
