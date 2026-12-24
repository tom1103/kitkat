# 4 Communication Setup

## 4.1 Communication Options

Drives in the VLT® HVAC Drive FC 102, VLT® AQUA Drive FC 202, VLT® Midi Drive FC 280, and VLT® AutomationDrive FC 302 series are equipped with a USB port. Communication from a PC can be established using a standard A–B male-to-male USB cable connected to the drive. No extra hardware or bus configuration is required. If the PC is equipped with more than 1 USB port, several drives can be connected. The USB bus is automatically added to the network bus list.

Establish a hardwired connection through:

- Standard built-in RS-485, or

- USB port.

The USB interface socket allows devices to be connected and disconnected using hot swapping. When connecting a drive using USB, VLT® Motion Control Tool MCT 10 automatically adds it to the bus list.

If the Ethernet based option is mounted in the drive, for example, VLT® PROFINET MCA 120 or VLT® EtherNet/IP MCA 121, establish the connection via Ethernet based network.

If the VLT® PROFIBUS DP-V1 MCA 101 option is mounted in the drive, establish the connection via PROFIBUS master class 2 connection (MSAC 2)

NOTE: Connect soft starters either via a USB cable or via Ethernet.

**NOTICE**

##### RISK OF DAMAGE TO PC USB HOST CONTROLLER

When connecting the PC to the drive through the USB cable, there is a risk of damaging the PC USB host controller.

- Follow the recommendations for grounding described in the operating guide for the relevant drive.

- Use a USB isolator with galvanic isolation to protect the PC USB host controller from ground potential differences when connecting the PC to a drive through a USB cable.

- Do NOT use a PC power cable with a ground plug when the PC is connected to the drive through a USB cable.

Communication from a PC can be established via RS232 to RS-485 converters or via USB to RS-485 converters.

![](_img/p0019-18.png){width=682px}

**Figure 3: Communication from a PC**

## 4.2 Manual Fieldbus Configuration

After installation, configure the non-plug-and-play networks via the fieldbus configuration dialog.

1. Start the VLT® Motion Control Tool MCT 10.

2. Select _Network_ .

<span id="page-20"></span>

3. Right-click _Network_ and select _Add/Remove/Configure Buses_ .

![](_img/p0020-02.png){width=638px}

**Figure 4: Refreshing the Fieldbus List**

4. Add, remove, or configure the properties for the connected fieldbuses.

![](_img/p0020-05.png){width=638px}

*Figure 5: Fieldbus Configuration*

5. Scan the network for active drives to make MCT 10 indicate available drives on the non-plug-and-play fieldbuses.

## 4.3 Scan

### 4.3.1 Automatic Scan

Only the USB fieldbus is scanned automatically when a drive is connected to the PC. For non-plug-and-play fieldbuses, scan manually for active drives.

### 4.3.2 Scan Range Configuration

Enter the preferred scan setting by right-clicking _on Serial bus_ and then selecting _Configure Bus_ .

Adding a standard bus RS-485 or PROFIBUS to the network tree configures the scan range to scan the entire address range. The EthernetTSC bus is added using the current IP address settings.

<span id="page-21"></span>

The fieldbus scan range can be configured in several ways:

- Right-click the _Fieldbus_ icon in the network tree and select _Configure Bus_ .

- Mark the _Fieldbus_ icon in the network tree and select _Configure_ under _Communication_ in the main menu bar.

- Open the _Fieldbus Configuration_ dialog, right-click the _Network_ icon, and select _Add/Remove/Configure Buses_ .

- Open from the Windows™ panel.

![](_img/p0021-06.png){width=682px}

**Figure 6: Scan Network Icon**

### 4.3.3 Scan Network

Scan a fieldbus in 3 ways:

- Right-click the _Fieldbus_ icon in the network tree and select _Scan Bus_ for active drives.

- Mark the _Fieldbus_ icon in the network tree and select _Scan/Refresh_ under _Communication_ in the main menu bar.

- Mark the _Fieldbus_ icon in the network tree and select the _Scan_ icon on the toolbar.

The _Scanning for Drives_ window appears and indicates the progress of the scan.

![](_img/p0021-14.png){width=682px}

**Figure 7: Progress of Network Scanning**

## 4.4 RS-485 Communication

### 4.4.1 Set Up the Drive with RS-485 Data Communication

All drives can be configured to 9600 (default), 19200, 38400, 57600, or 115200 baud. The serial configuration is always configured with:

- 8 data bits.

- 1 stop bit.

<span id="page-22"></span>

##### Even parity.

### 4.4.2 Configuring the Fieldbus

When using an RS-485 converter as the Advantech ADAM converter, VLT® Motion Control Tool MCT 10 indicates online drives available on the fieldbus after scanning.

NOTE: Protocol and advanced settings are for performance optimization and should normally not be changed.

1. Open the _Serial Fieldbus Configuration_ dialog box or right-click the appropriate fieldbus.

![](_img/p0022-06.png){width=638px}

**Figure 8: Serial Fieldbus Configuration**

2. Set the COM port number.

When using USB to RS-485 converters, the actual COM port number can be identified from the device manager part of the Windows™ control panel.

3. Set the baud rate, parity, and the number of stop bits (must match the settings in the drive).

4. Set the fieldbus scanning range to the available address to limit the time scanning for active drives.

5. Press _OK_ to activate settings or select to restore the default settings.

<span id="page-23"></span>

### 4.4.3 USB Data Communication

![](_img/p0023-02.png){width=682px}

**Figure 9: Network Bus List**

When the USB cable is disconnected, the drive connected via the USB port is removed from the network bus list.

## 4.5 MCT 10 with Soft Starters

### 4.5.1 Setup of Soft Starter

Setting up connectivity to the VLT® Soft Starter MCD 500 and VLT® Soft Starter MCD 600 requires that the USB communication module is mounted on the soft starter. Communication from a PC can be established using a standard A–B male-to-male USB cable connected to the USB communication module. If the PC is equipped with more than 1 USB port or a USB HUB, several soft starters can be connected.

### 4.5.2 Serial Configuration

All soft starters can be configured to 300, 1200, 4800, 9600 (default), 19200, 38400, 57600, or 115200 baud. The serial configuration is always configured with:

- 8 data bits.

- 1 stop bit.

- No parity.

![](_img/p0023-13.png){width=682px}

**Figure 10: Serial Configuration of Soft Starters**

<span id="page-24"></span>

### 4.5.3 Configuring the Fieldbus

1. Add and configure the fieldbus from the _Fieldbus Configuration_ dialog.

If the fieldbus is already added to the network, it can be reconfigured by right-clicking on the appropriate soft starter fieldbus.

2. Set the COM port number. The actual COM port number can be identified from the device manager part of the control panel.

3. Set the baud rate, parity, and the number of stop bits (must match the setting in the soft starter).

4. _Reset to Default_ restores the general settings and fieldbus scanning to factory configuration values.

### 4.5.4 Using the Hilscher NetIdent Protocol

Use the tool for searching for devices and for identifying and changing IP addresses. The tool also has a filtering function.

1. Click the _Tools_ menu.

2. Select _Soft Starter Discover and Configuration Tool_ .

![](_img/p0024-11.png){width=328px}

**Figure 11: Selecting the Hilscher NetIdent Protocol**

3. Select the soft starter for which the IP address should be configured.

4. Click _Configure_ .

<span id="page-25"></span>

### 4.5.5 Importing/Exporting Parameter Files, MCD 600

With the VLT® Soft Starter MCD 600, a parameter file, (PAR file) can be exported from the soft starter to a USB stick and copied into VLT® Motion Control Tool MCT 10. After changing the file in MCT 10, the PAR file can be copied back to the USB stick and applied to the soft starter.

1. Create an MCD 600 project soft starter.

2. Right-click the project folder.

3. Select _Import Parameters_ .

4. From the dialog, select the file to import.

![](_img/p0025-07.png){width=638px}

If the soft starter differs from the project, it shows up as an error or warning in this view, depending on the difference.

5. Press _Continue_ to apply the file.

![](_img/p0025-10.png){width=638px}

6. Click _OK_ to close the window.

7. Right-click the project to export from MCT 10.

8. Select the parameters to export.

<span id="page-26"></span>

9. In the file selection dialog, select where to export the file to.

![](_img/p0026-02.png){width=684px}

**Figure 12: PROFIBUS DP-V1 Communication**

NOTE: Connectivity via PROFIBUS DP-V1 to a VLT® AutomationDrive FC 302 using the VLT® PROFIBUS Converter MCA 114 with option firmware version 2.03 is not possible via MCT 10. Use the fieldbus or USB bus instead.

### 4.6.2 Configuring PROFIBUS DP-V1

When using a PROFIBUS interface card with the associated driver installed, VLT® Motion Control Tool MCT 10 indicates online drives available on the specific PROFIBUS after scanning the bus for active drives.

1. Configure the bus from the _Fieldbus Configuration_ dialog or by right-clicking the appropriate PROFIBUS bus.

<span id="page-27"></span>

![](_img/p0027-01.png){width=638px}

**Figure 13: PROFIBUS Fieldbus Configuration**

2. Set the board number.

3. Set the fieldbus scanning range to the available addresses only to limit the time used for scanning active drives.

4. Click _OK_ to activate or click _Reset to default_ to restore factory settings.

### 4.6.3 DP-V1 Connection and PG/PC Interface

The VLT® Motion Control Tool MCT 10 PROFIBUS DP-V1 fieldbus plug-in uses the Siemens SoftNet driver available from Step7, or alternatively Simatic NET, to establish connectivity via the supported master class 2 cards such as CP5511 or CP5512.

NOTE: STEP7 Lite version does not support the SoftNet driver.

### 4.6.4 Setting Up the PG/PC Interface

This procedure explains how to set up the PG/PC Interface from default configuration to open the PROFIBUS connection from VLT® Motion Control Tool MCT 10. Cabling and terminations must be in accordance with wiring and cabling requirements for PROFIBUS.

1. Open the PG/PC Interface.

<span id="page-28"></span>

![](_img/p0028-01.png){width=638px}

**Figure 14: Set PG/PC Interface**

2. Configure _Access Point of the Application_ to CP-L2_1 pointing to the master class 2 card used.

3. Set _Interface Parameter Assignment Used_ corresponding to the master class 2 card used.

4. Select _Properties_ to configure the station- and network parameters.

   - ¢ Station parameters:

      - Set _PG/PC is the only master on the bus_ to _Active_ if no PLC is active on the bus. Use the _Diagnostics_ described later to select a valid PROFIBUS address.

   - ¢ Network parameters:

      - Set the _Transmission rate_ to the same baud rate as the PLC if it is active.

5. Select _DP_ in _Profile_ and click _OK_ to close the _Properties_ dialog.

6. Select _Diagnostics_ in the _Set PG/PC Interface_ to verify network- and bus communication.

<span id="page-29"></span>

![](_img/p0029-01.png){width=638px}

**Figure 15: Properties Dialog**

![](_img/p0029-03.png){width=638px}

**Figure 16: Simatic Network Diagnostics Dialog**

7. Select _Test_ to verify the access path and network configuration. If a sharing violation is detected, the test results in an error message. When the test result is successful, select _Read_ to identify the active PROFIBUS nodes available on the network. Make sure that the address defined for the PG/PC interface does not conflict with an active node.

8. Close the PG/PC interface and start MCT 10.

9. Right-click a PROFIBUS and select _Scan_ for active drives. MCT 10 identifies the same node IDs, except PLCs.

<span id="page-30"></span>

### 4.6.5 PROFIBUS Multitelegrams

With the _Parameters allowed per telegram_ drop-down list, it is possible to configure the number of requests to be associated within a multitelegram. The standard allows up to 40 telegrams to be associated.

The following options are available:

- _Maximum speed_ (default configuration). Handles the association automatically and adapts the number of telegrams for each drive according to the series. Can be used in PROFIBUS networks containing both old and new Danfoss drives.

- _Conservative_ . Always associates 10 telegrams within a multitelegram. This option is useful when communicating only with old products such as the VLT® Decentral Drives FCD 300, VLT® DriveMotor FCM 300, series derived from VLT® HVAC Drive FC 102, VLT® AQUA Drive FC 202, and VLT® AutomationDrive FC 302.

- _Single request_ . Only 1 request per telegram.

## 4.7 Ethernet-TSC Data Communication

### 4.7.1 Requirements for Ethernet-TSC Communication

To set up an Ethernet-TSC (transparent socket channel) communication, the VLT® EtherNet/IP MCA 121 option module is required within the drive. Communication from a PC can be established using a standard Ethernet cable connected to the drive.

### 4.7.2 Ethernet-TSC Configuration

An Ethernet-TSC bus is scanned using DDP (drive discovery protocol). The protocol does not require an IP port number and IP scan range. It identifies drives based on the MAC addresses.

NOTE: When scanning through different subnets or remotely via a VPN tunnel, it is advised not to utilize the ADDP protocol but to use an IP range.

Click _Refresh_ to generate a list of all active drives in the Ethernet. The list appears in the _Ethernet Fieldbus Settings_ dialog when the scan is complete.

![](_img/p0030-14.png){width=598px}

**Figure 17: ADDP Configuration**

<span id="page-31"></span>

Drive types without any IP configuration use their Auto IP Class B address, which is 169.254.yy.xx, with yy.xx corresponding to the last 2 segments in the MAC address. Several uncommissioned drives without any IP configuration can be scanned on the same network.

Select a device from the _Discovered Drives_ list to;

- Get more information about the device.

- Assign a static IP address, a subnet mask, or default value to the drive.

- Set up DHCP (dynamic host configuration protocol) look-up.

![](_img/p0031-06.png){width=682px}

**Figure 18: TSC Configure**

<span id="page-32"></span>

### 4.7.3 PROFINET DCP Scan

![](_img/p0032-02.jpg){width=671px}

**Figure 19: PROFINET DCP View**

### 4.7.4 Scanning with IP Range

When scanning using an IP range, the Ethernet telegrams are transmitted as traditional TCP/IP packages routed out in a router, switch, or manage switch without requiring any changes. The disadvantage is an increased scanning time, and drives without IP address configured are not identified.

NOTE: Identification of drives using the VLT® EtherNet/IP MCA 121 option is possible only from option firmware version 1.03 or newer. If using options with firmware versions earlier than 1.03, configure parameter 12-89 Transparent Socket Channel Power to 0 to prevent the option from failing to operate.

1. Configure the IP start address and the transparent socket channel port (parameter 12-89 Transparent Socket Channel Port), which is factory setting 4000 in the drive.

<span id="page-33"></span>

![](_img/p0033-01.png){width=602px}

**Figure 20: Scan Range**

   -ÜAfter the scan, all active drives are identified.

2. Use a corresponding drive to read or write to a single drive instead of waiting for MCT 10 to scan and identify all drives.

   - a. Open the project file and create offline drives manually.

   - b. Configure the connection properties.

   - c. Right-click the offline drive.

   - d. Read and write to the drive without scanning the bus.

### 4.7.5 Filtering

When using multicast, it is possible to filter a range of IP addresses.

Also, use filtering for boosting scan performance.

<span id="page-34"></span>

![](_img/p0034-01.png){width=682px}

**Figure 21: Filtering**

### 4.7.6 Wink Drive

During a commissioning process of a system containing several drives, it can be time-consuming physically to locate a drive based on the VLT® Motion Control Tool MCT 10 project. This is especially the case if the drive is not equipped with an LCP.

Through the Ethernet_TSC fieldbus, it is possible via MCT 10 to use a wink function. This function blinks with the MS, NS1, and NS2 LEDs on all Danfoss Ethernet-based fieldbus options.

On the Ethernet-based fieldbus option, the winking is recognized with all 3 LEDs blinking orange with 1-Hz interval. There is no limit to the number of drives winking and the duration of winking.

### 4.7.7 Start Winking

NOTE: It can take up to 30 s from starting or stopping the winking, until the option responds.

1. Right-click a drive from the Ethernet network.

2. Select _Start winking_ or _Stop winking_ .

<span id="page-35"></span>

VLT® Motion Control Tool MCT 10 > Operating Guide > Communication Setup

![](_img/p0035-01.png){width=638px}

**Figure 22: Start Winking**

### 4.7.8 Advanced

Use the _Advanced_ tab:

- To configure _Port Number For Range Scan_ . The default value is 4000.

- To define the _TSC Connection Allocation/Sharing_ .

The drive has limited simultaneous connections, and with this function it is possible to define if the connections should be released or not. If selecting _Release Idling Connections_ , the VLT® Motion Control Tool MCT 10 releases unused connections and makes them available to other users in the network after idle timeout.

<span id="page-36"></span>

![](_img/p0036-01.png){width=682px}

**Figure 23: The Advanced Tab**

<span id="page-37"></span>
