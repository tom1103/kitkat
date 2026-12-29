# 3 Configuration

## 3.1 Configure the Controller

### 3.1.1 GSDML File

To configure a PROFINET controller, the configuration tool needs a GSDML file for each type of device in the network. The GSDML file is a PROFINET xml file containing the necessary communication setup data for a device. Each product in the VLT® PROFINET series has a unique GSDML file.

[Download the GSDML files for the VLT® PROFINET series from https://www.danfoss.com/en/service-and-support/downloads/dds/](https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/) <u>[fieldbus-configuration-files/. Check that the GSDML file version is compatible with the firmware version.](https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/)</u>

The following example shows how to configure the controller for VLT® PROFINET MCA 120.

**Table 2: GSDML Files**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Drive series</strong></th><th><strong>Firmware version (parameter 15-61 Option SW Version</strong></th><th><strong>GSDML file</strong></th></tr>
<tr><td rowspan="6">• VLT® HVAC Drive FC 102<br>• VLT® Refrigeration Drive FC 103<br>• VLT® AQUA Drive FC 202<br>• VLT® AutomationDrive FC 301/FC 301</td><td>1.00–1.99</td><td>GSDML-V2.2-Danfoss-FC-20090620.xml</td></tr>
<tr><td>2.00–2.15</td><td>GSDml-V2.3-Danfoss-FC-20131010.xml</td></tr>
<tr><td>4.03–5.18</td><td>GSDml-V2.31-Danfoss-FC-20160616.xml</td></tr>
<tr><td>6.11–6.21</td><td>GSDml-V2.41-Danfoss-FC-20240313.xml</td></tr>
<tr><td>7.01–7.08</td><td>GSDml-V2.41-Danfoss-FC-20241121.xml</td></tr>
<tr><td>7.20–7.22</td><td>GSDml-V2.45-Danfoss-FC-20260113.xml</td></tr>
<tr><td rowspan="5">• VLT® Decentral Drive FCD 302</td><td>1.00–1.99</td><td>GSDML-V2.2-Danfoss-FCD-20090620.xml</td></tr>
<tr><td>2.00–2.15</td><td>GSDML-V2.3-Danfoss-FCD-20131010.xml</td></tr>
<tr><td>4.03–5.18</td><td>GSDML-V2.31-Danfoss-FCD-20160616.xml</td></tr>
<tr><td>7.01–7.08</td><td>GSDML-V2.41-Danfoss-FCD-20241121.xml</td></tr>
<tr><td>7.20–7.22</td><td>GSDML-V2.2-Danfoss-FCD-20260113.xml</td></tr>
<tr><td rowspan="2">VLT® Midi Drive FC 280</td><td>4.03–5.16</td><td>GSDML-V2.33-Danfoss-FC280-20240821.xml</td></tr>
<tr><td>7.20–7.22</td><td>GSDML-V2.45-Danfoss-FC280-20260113.xml</td></tr>
<tr><td rowspan="3">VLT® AutomationDrive FC 360</td><td>4.03–5.16</td><td>GSDML-V2.3-Danfoss-FC360-20141220.xml</td></tr>
<tr><td>7.08</td><td>GSDML-V2.41-Danfoss-FC360-20241119.xml</td></tr>
<tr><td>7.20–7.22</td><td>GSDML-V2.45-Danfoss-FC360-20260113.xml</td></tr>
</table>
</div>

### 3.1.2 Importing the GSDML File

When configuring the PROFINET controller, the 1st step is to import the GSDML file in the configuration tool. The following steps show how to add a GSDML file to the TIA Portal tool. For each drive, a GSDML file is typically imported once only, following the initial installation of the software tool.

1. Open the configuration tool, select _Options_ , then select _Manage general station description file_ .

<span id="page-13"></span>

![](_img/p0013-01.jpg){width=638px}

2. Select the new GSDML file.

3. Click _Install_ .

![](_img/p0013-04.png){width=638px}

- The GSDML file is now imported and is accessible in the hardware catalog.

<span id="page-14"></span>

![](_img/p0014-01.png){width=638px}

### 3.1.3 Setting up the Hardware and Adding a PROFINET Master System

1. Open a project.

2. Set up the hardware.

3. Add a PROFINET Master system.

4. Select Danfoss FC PN and drag and drop it onto the PROFINET I/O system.

5. Open the properties for the inserted drive.

6. Enter the device name.

<span id="page-15"></span>

![](_img/p0015-02.png){width=600px}

NOTE: The name must match the name in parameter 12-08 Host Name. If the check mark _Assign IP address via the IO controller_ is set, the controller downloads the IP address to the I/O device with the corresponding device name. The IP address is stored in the non-volatile memory of the drive.

![](_img/p0015-04.png){width=638px}

### 3.1.4 Setting up the Peripheral Input and Output Data

1. Set up the peripheral input and output data.

Data set up in the peripheral area is transmitted cyclically via telegrams/PPO types. In the example below, a PPO type 6 is dragged and dropped to slot 1.

<span id="page-16"></span>

![](_img/p0016-02.png){width=601px}

-  The configuration tool automatically assigns addresses in the peripheral address area. In this example, the input and output area have the following configuration:

![](_img/p0016-04.png){width=638px}

*Table 3: FC Telegram: PCD Read (Drive to PLC)*

*Table 4: FC Telegram: PCD Write (PLC to Drive)*

   2. Assign the PCDs via parameter 9-16 PCD Read Configuration for inputs and parameter 9-15 PCD Write Configuration for outputs.

   3. Download the configuration file to the PLC.

- The PROFINET system starts the data exchange when the PLC is set to Run mode.

## 3.2 Configure the Drive

### 3.2.1 PROFINET Important Parameters for PROFINET Configuration

The following parameters are important when configuring the drive with a PROFINET interface:

- Parameter 0-40 [Hand On] Key on LCOP is activated, thus control of the drive via PROFINET is disabled.

<span id="page-17"></span>

- After an initial power-up, the drive automatically detects whether a fieldbus option is installed in slot A and sets parameter 8-02 Control Word Source to [3] Option A. When an option is added, changed, or removed from an already commissioned drive, it does not change parameter 8-02 Control Word Source but enters trip mode, and the drive shows an error.

- Parameter 8-10 Control Word Profile. Select between the Danfoss drive profile and the PROFIdrive profile.

- Parameter 8-50 Coasting Select to parameter 8-58 PROFIdrive OFF3 Select. Select how to gate PROFINET control commands with the digital input command for the control card.

NOTE: When parameter 8-01 Control Site is set to [2] Control word only, the settings from parameter 8-50 Coasting Select to parameter 8-58 PROFIdrive OFF3 Select are overruled and only act on bus control.

<span id="page-18"></span>
