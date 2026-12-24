# 10 Tool Calling Interface (TCI)

## 10.1 Introduction

The TCI is an interface between the programming tool (TIA/Step 7) for the PLC and the VLT® Motion Control Tool MCT 10 and it supports fieldbus communication over network boundaries.

The TCI is available in MCT 10 from version 4.20.

When installing the MCT 10, a program interface description (PID) file is created. This file acts as an interface between the TIA portal and MCT 10. When MCT 10 is opened via the PLC, information about the drive and the parameter database is placed in a temporary parameter (TPF) file.

##### Benefits

- Data is inside the programming file of the PLC.

- There is no risk of selecting the wrong MCT 10 project file.

- Exact match between the controller hardware configuration and MCT 10.

- The PLC calls MCT 10.

- Reduction of faults.

## 10.2 Installing the GSD/GSDML File

The GSD/GSDML file is required for the TCI interface to work. Danfoss provides the file.

###### Procedure

1. Unzip the file.

2. Open the TIA portal.

3. Click the _Options_ menu.

4. Click _Manage_ .

5. Select the file and install it.

<span id="page-199"></span>

![](_img/p0199-02.png){width=621px}

**Figure 252: Installing the GSD/GSDML File**

## 10.3 Creating a Project in TIA

###### Prerequisites:

The following files must be installed before creating projects:

- TIA Portal tool version 14 or higher, or Step 7 version 5.6 or higher.

- VLT® Motion Control Tool MCT 10 version 4.20 or higher.

- GSD/GSDML file provided by Danfoss.

###### Procedure

1. Click _Create project_ .

2. Expand the project in the project tree.

3. Click _Devices & Networks_ .

4. Click _Add new device_ .

5. Select the PLC.

<span id="page-200"></span>

![](_img/p0200-01.png){width=638px}

**Figure 253: Add New Device**

## 10.4 Use Cases

### 10.4.1 Doing the Initial Connection

###### Prerequisites:

Add the PLC before the initial connection can be established.

###### Procedure

1. Click the _Network_ icon at the top left corner of the right view.

2. Enter Danfoss in the search field.

   -ÜThe GSD file appears.

3. Build the drive network in the PLC via drag and drop.

<span id="page-201"></span>

![](_img/p0201-01.png){width=638px}

**Figure 254: Initial Connection**

### 10.4.2 Configuring the TCI

##### Prerequisites:

Program the PLC before starting the configuration.

##### Procedure

1. Right-click the drive icon and start the device tool.

   -ÜA dialog box shows for opening VLT® Motion Control Tool MCT 10.

<span id="page-202"></span>

![](_img/p0202-01.png){width=593px}

*Figure 255: Start Device Tool*

*Figure 256: Configuration*

2. **For online network** : Select the network, for example TCI_Profinet.

   -ÜThe tool scans drives which are mapped to the TCI interface. A drive appears if it is connected to the PLC.

3. **For offline project** : Identify all drives in offline mode.

This step is applicable for creating a project with drives that are not physically connected.

<span id="page-203"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > Tool Calling Interface (TCI)

![](_img/p0203-01.png){width=638px}

*Figure 257: Set Drive Manually*

- Ü Once the MCT 10 parameters are configured, and the tool is closed without saving the MCT 10 project, data goes to the TIA portal and is saved as a TIA project.

When opening the drive from TIA, MCT 10 opens with the saved data and appears in MCT 10.

<span id="page-204"></span>
