# 9 VLT® Software Customizer

## 9.1 Introduction

### 9.1.1 Overview of the VLT® Software Customizer

The VLT® Software Customizer is available from VLT® Motion Control Tool MCT 10 version 4.00. The tool enables customization of the drive by modifying or creating unique splash screens, initial values, and SmartStart wizards.

The plug-in contains 3 independent features:

- SplashScreen: Add a custom logo that is shown during initialization of the drive. The SplashScreen supports:

   - ¢ jpeg.

   - ¢ png.

   - ¢ bmp.

   - ¢ gif.

- InitialValues: Define unique parameter default values based on application needs in a customer-specific initial values (CSIV) format. Every time the drive is initialized, it starts with the custom values.

- SmartStart: Create custom SmartStart wizards that guide through predefined application steps, which simplifies the commissioning process.

Furthermore, it is possible to write to the drive and test in the simulator. The _Write to drive_ function writes files that have been created or imported into VLT® Software Customizer. _Test in simulator_ launches the LCP simulator for simulating a connection to a drive. In the _Settings_ menu, it is possible to show or hide the disclaimer.

![](_img/p0174-14.png){width=682px}

*Figure 203: Tool Tips for Navigation and Support*

**Figure 204: A Mouse-over Highlights the Area Pointed at**

When doing a mouse-over on 1 of the 3 features, the feature is highlighted, and a button is available. Click the button to open the functions currently available for the selected feature.

**Figure 205: Button for Opening Available Functions**

<span id="page-175"></span>

![](_img/p0175-01.png){width=280px}

**Figure 206: Example of Available Options for a Feature**

### 9.1.2 Activation Key

The VLT® Software Customizer is an advanced tool that requires an activation key. To obtain the activation key, contact the local Danfoss representative.

<span id="page-176"></span>

![](_img/p0176-01.png){width=613px}

**Figure 207: Dialog Box for Entering the Activation Key**

### 9.1.3 Disclaimer

When the activation key is active, a disclaimer appears.

![](_img/p0176-06.png){width=298px}

**Figure 208: Disclaimer**

Click _OK_ to make the disclaimer disappear until the next restart of VLT® Motion Control Tool MCT 10.

To avoid seeing the disclaimer at each start-up, tick the _Do not display again_ .

### 9.1.4 Changing the Disclaimer Settings

The settings for the disclaimer can be set at a later point.

<span id="page-177"></span>

###### Procedure

1. Select _Settings_ in the top menu.

![](_img/p0177-03.png){width=532px}

- Tick and click _OK_ to show the disclaimer at each start-up.

- Remove the check mark and click _OK_ not to show the disclaimer at each start-up.

![](_img/p0177-07.png){width=638px}

## 9.2 SplashScreen

Use the SplashScreen tool to create images to be shown on the LCP while the drive initializes.

Either create a splash screen from new, import an existing SplashScreen file, or import a picture.

### 9.2.1 SplashScreen Menus

- 9.2.1.1 New from Blank

###### Procedure

1. Select _New from blank_ to open the editor with an empty project.

<span id="page-178"></span>

![](_img/p0178-01.png){width=638px}

**Figure 209: Selecting New From Blank**

![](_img/p0178-03.png){width=638px}

**Figure 210: Empty Project in Editor**

2. Use the different tools in the menu to create the drawing. _Width_ increases/decreases brush line thickness, left mouse button is for freehand line, right mouse button for straight lines.

![](_img/p0178-06.png){width=638px}

**Figure 211: Drawing Tools**

3. When finished, click _Continue_ .

4. In the dialog box, enter a file name and click _Finish_ . Clicking _Back_ returns to the editor, clicking _Cancel_ cancels saving of the file.

<span id="page-179"></span>

![](_img/p0179-01.png){width=301px}

**Figure 212: Dialog Box for Saving a SplashScreen Image**

#### 9.2.1.2 Select from Library

###### Procedure

1. Click _Select from Library_ to open an already saved SplashScreen file (*.spla).

_Select from Library_ is also used for editing already saved SplashScreen files.

#### 9.2.1.3 Import

Use the import function for importing pictures to the SplashScreen.

The import function allows import of:

- jpeg.

- jpg.

- bmp.

- png.

- tif.

- gif.

- spla.

- splash.

At import, the picture resizes to fit the LCP. If the entire picture is not visible, set the threshold value of the imported image.

<span id="page-180"></span>

![](_img/p0180-01.jpg){width=682px}

**Figure 213: SplashScreen with Original Threshold Value**

![](_img/p0180-03.jpg){width=682px}

**Figure 214: SplashScreen Improved with Higher Threshold Values**

The quality of the picture can be improved further by using the brush.

<span id="page-181"></span>

![](_img/p0181-01.jpg){width=682px}

**Figure 215: SplashScreen Improved with the Brush Tool**

When the picture is saved, the SplashScreen is added into the VLT® Software Customizer project along with a date and time stamp. It is possible to edit and save more SplashScreen files, but only 1 appears in the project.

![](_img/p0181-04.png){width=682px}

**Figure 216: SplashScreen and Preview Added to Project**

Adding a SplashScreen to the project, changes the menu to offer the functions in Figure 217.

<span id="page-182"></span>

![](_img/p0182-01.png){width=278px}

**Figure 217: Functions in the SplashScreen Menu**

## 9.3 LanguageChanger

The LanguageChanger enables editing or creating a language by translating group names, subgroup names, help texts, and parameter names.

When there is no file in the project, the menu is the same as in SplashScreen.

<span id="page-183"></span>

![](_img/p0183-02.png){width=604px}

**Figure 218: Overview of the LanguageChanger Menu**

### 9.3.1 LanguageChanger Functions

#### 9.3.1.1 New from Blank

Selecting _New from Blank_ opens the editor.

The editor contains tooltips about the _Base Dictionary_ and the _Base Dictionary Function_ .

<span id="page-184"></span>

![](_img/p0184-01.png){width=682px}

**Figure 219: Tooltips in the Editor**

##### Base Dictionary

Use the _Base Dictionary_ for selecting which dictionary (LNG file) the LanguageChanger should load. For example, for translating into Spanish, select Spanish in the _Base Dictionary_ . The LanguageChanger then loads parameter names, help texts, and other texts in Spanish.

##### Base Dictionary Function

Use the _Base Dictionary Function_ for defining if the LanguageChanger should prefill the translations with texts from the _Base Dictionary_ . If selecting _Blanks fall back to base_ , the LanguageChanger leaves the translation field empty.

![](_img/p0184-07.png){width=682px}

*Figure 220: Example of Base Dictionary set to English*

*Figure 221: Example of Base Dictionary set to German*

**Figure 222: Example of Prefilled Translation Field with English Base**

<span id="page-185"></span>

![](_img/p0185-01.png){width=682px}

**Figure 223: Example of Prefilled Translation Field with German Base**

After selecting _Base Dictionary_ and _Base Dictionary Function_ , and after pressing _Start_ , the LanguageChanger opens.

![](_img/p0185-04.png){width=682px}

**Figure 224: Overview of the LanguageChanger**

NOTE: _Language name on LCP_ comes from _Base Dictionary_ . The name _English_ is reserved for Danfoss. The name can be changed, for example to _English_Australia_ . This name is then shown in the LCP.

![](_img/p0185-07.png){width=682px}

**Figure 225: Language Name on LCP**

<span id="page-186"></span>

![](_img/p0186-01.png){width=304px}

**Figure 226: Language Name Shown on the LCP**

Once _Language Name on LCP_ is set, it is possible to start modifying and translating.

NOTE: Not all parameters can be modified/translated. Parameters shown are the ones that can be modified or translated.

If clicking _Cancel_ , a dialog appears.

![](_img/p0186-07.png){width=682px}

**Figure 227: Cancel Dialog**

Clicking _OK_ closes the LanguageChanger without saving any changes.

Clicking _Back_ goes back to the LanguageChanger editor.

When editing is done, press _Continue_ and assign a name to the new dictionary file.

![](_img/p0186-12.png){width=158px}

![](_img/p0186-13.png){width=682px}

**Figure 228: LanguageChanger Project Name**

The name is for the specific LanguageChanger project and is shown on the dashboard.

<span id="page-187"></span>

![](_img/p0187-01.png){width=604px}

**Figure 229: LanguageChanger Dashboard with Project Name**

#### 9.3.1.2 Search Filter

To easily find parameter names or texts to be translated, click the _Search filter_ button.

![](_img/p0187-06.png){width=308px}

**Figure 230: Search Filter**

Select to search in:

- Original texts and new dictionary,

- Original texts only, or

- New dictionary only.

For example, searching for _motor power_ only shows the parameters that contain _motor power_ in the name or in the help text.

![](_img/p0187-14.png){width=682px}

**Figure 231: Search Result for Motor Power**

#### 9.3.1.3 Advanced Settings

_Advanced settings_ contains tooltips for each possible setting and is helpful when creating a dictionary.

<span id="page-188"></span>

![](_img/p0188-01.png){width=682px}

*Figure 232: Overview of the Advanced Settings*

**Figure 233: Tooltip Example**

#### 9.3.1.4 Audit

Clicking _Audit_ accepts the original text as it is and marks it completed without modifications or translations.

#### 9.3.1.5 Markings

To visualize the progress of translation or creation of a dictionary, LanguageChanger shows different markups.

|Text has not been modified or translated.|
|---|
|Text has been modified or translated.|
|Text has been accepted as is via the_Audit_function.|

If _Markings ignore audit_ is selected in the advanced settings, the marking only shows modified texts. All other texts are shown as

![](_img/p0188-09.png){width=701px}

<span id="page-189"></span>

## 9.4 InitialValues

Use _InitialValues_ to create CSIV files. Without a CSIV file, all parameters are reset to default values during initialization of the drive. With a CSIV file, parameter values are initialized with the values defined in the CSIV file.

![](_img/p0189-03.png){width=594px}

**Figure 234: InitialValues Menu**

### 9.4.1 InitialValues Functions

#### 9.4.1.1 New from Blank

###### Procedure

1. Select _New from Blank_ to open an empty project in the editor.

<span id="page-190"></span>

![](_img/p0190-01.png){width=638px}

**Figure 235: Example of Empty Project**

2. To add parameters, double-click in a parameter and change a value. For example, add German to the CSIV.

![](_img/p0190-04.png){width=638px}

**Figure 236: Setting a Value for the CSIV File**

3. Click _OK_ to add the value to the CSIV file.

![](_img/p0190-07.png){width=638px}

**Figure 237: Value Added to CSIV File**

Alternatively, use filters to easily find parameters to add to the CSIV file. Search by the parameter name or ID.

<span id="page-191"></span>

![](_img/p0191-01.jpg){width=615px}

![](_img/p0191-02.png){width=275px}

*Figure 238: Example of Using Filters for Finding Parameters*

To import a parameter available in the offline VLT® Motion Control Tool MCT 10 project, click _Apply project values_ .

![](_img/p0191-04.png){width=638px}

*Figure 239: Apply Project Values Button*

#### 9.4.1.2 Removing Parameters

###### Procedure

1. Select the parameter to be removed.

2. Click _Reset selected parameter values to default_ .

![](_img/p0191-09.png){width=638px}

**Figure 240: Removing a Parameter**

<span id="page-192"></span>

NOTE: When resetting a parameter, other parameters may disappear from the CSIV file or change their values due to dependencies.

#### 9.4.1.3 Saving the CSIV File

###### Prerequisites:

All values must be entered in the InitialValues editor before saving the CSIV file.

###### Procedure

1. Click _Continue_ .

2. In the dialog box, enter a file name.

![](_img/p0192-08.png){width=638px}

3. Click _Finish_ .

Clicking _Back_ returns to the editor, clicking _Cancel_ cancels saving of the CSIV file.
ÜWhen saving the CSIV file has completed, a preview of the file is shown in the project along with a date and time stamp.

![](_img/p0192-12.png){width=643px}

**Figure 241: Preview of CSIV File in Project**

#### 9.4.1.4 Validation of Parameters During Import

Parameters are validated during import of a CSIV file. Incompatible parameters cannot be imported and are highlighted. Incompatibilities can be caused by, for example, missing parameters or a CSIV file created for a different product series.

<span id="page-193"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > VLT® Software Customizer

![](_img/p0193-01.png){width=682px}

**Figure 242: Example of Incompatible Parameter**

To copy the shown incompatibilities into Word or Notepad, click _Copy incompatibilities_ .

To remove the incompatible parameters, click _Remove incompatibilities_ .

It is possible to check the content of multiple CSIV files at import. Click _Select other_ in the top left corner to open a Windows folder for selecting other CSIV files.

## 9.5 Writing to Drive

### 9.5.1 Overview of the Writing to Drive Function

IMPORTANT: _Writing to drive_ puts the drive in test monitor mode. This is a special mode where it is possible to write files to flash the file system. It is important to turn off the drive.

_Writing to drive_ writes files from the VLT® Software Customizer.

If a file is already in the drive, it is overwritten by the new file.

### 9.5.2 Preserve Original vs. Wipe Original

_Write to drive_ writes all files. If a feature does not contain any files, select either to keep the original file in the drive, or to delete it ( _Wipe Original_ ). By default, _Preserve Original_ is selected. To change this setting, select it from the menu of the given feature.

![](_img/p0193-13.png){width=301px}

**Figure 243: Menu for SplashScreen**

Changing from _Preserve Original_ to _Wipe Original_ issues a notification.

<span id="page-194"></span>

![](_img/p0194-01.png){width=299px}

**Figure 244: Notification when Changing Setting**

After clicking _OK_ , the new setting is shown in the project.

![](_img/p0194-05.png){width=298px}

**Figure 245: New Setting Shown in Project**

The settings are individual for each feature. If a feature has a file in the project, this setting is irrelevant and therefore grayed out.

![](_img/p0194-09.png){width=621px}

**Figure 246: Example of Grayed-out Setting**

NOTE: To make backup of files in the file system, use the Drive File System and the Drive File Manager.

### 9.5.3 Removing Files

###### Procedure

1. Select _Remove_ from the given feature menu in the project.

<span id="page-195"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > VLT® Software Customizer

![](_img/p0195-01.png){width=638px}

**Figure 247: Removing a File**

## 9.6 Testing in Simaltor

### 9.6.1 Overview of the Simulator

Use the simulator to test created files without being connected to a real drive and a real LCP. The simulator is an app that emulates LCP behavior.

![](_img/p0195-06.png){width=609px}

**Figure 248: Select Test in Simulator in the Top Menu**

Each drive series and each software version have different simulators.

If the simulator is not available when selecting _Test in Simulator_ , a message is shown.

![](_img/p0195-11.png){width=296px}

**Figure 249: Warning Message - Simulator is not Installed**

If the simulator is not available, contact a local Danfoss representative who can provide a zip file.

### 9.6.2 Installing the Simulator

###### Procedure

1. Save the zip file locally on a PC.

2. Open the _Tools_ menu in VLT® Motion Control Tool MCT 10.

3. Select _Update VLT Software Customizer support..._ .

<span id="page-196"></span>

![](_img/p0196-01.png){width=638px}

**Figure 250: Selecting the Update VLT Software Customizer Support**

<span id="page-197"></span>

![](_img/p0197-01.png){width=682px}

**Figure 251: LCP Simulator**

<span id="page-198"></span>
