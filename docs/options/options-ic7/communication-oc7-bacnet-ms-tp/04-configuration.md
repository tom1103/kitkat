# 4 Configuration

## 4.1 Preparing for Configuration

Before starting the configuration, check that BACnet is installed in the drive and that the drive software is up-to-date.

1. Verify that BACnet MS/TP (+BABN) is installed in the drive.

   - In MyDrive® Insight, go to _Device Info_ .

   - In the control panel, go to _About this device_ .

**Table 21: BACnet MS/TP License**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protocol</strong></th><th><strong>Model code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>BACnet MS/TP</td><td>+BABN</td><td>Enables support for BACnet MS/TP protocol over serial communication (RS-485), allowing integration with PLCs, sensors, and other field devices.</td></tr>
</table>
</div>

2. Make sure that the drive uses the latest software.

The latest software files are available on the product page on <u>[www.danfoss.com.](https://www.danfoss.com)</u>

IMPORTANT: Back up all parameters before updating drive software.

## 4.2 Configuring the RS-485 Interface

1. Configure the RS-485 settings.

   - In MyDrive® Insight, go to _Setup and Service_ > _Interface configuration_ > _RS485 Port X4_ > _RS485 Settings_ .

   - In the control panel, navigate to parameter group 10.2 Communication Interfaces.

**Table 22: RS-485 Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Port Address</td><td>00:247</td><td>The address of the device.</td></tr>
<tr><td>Baud Rate</td><td>9600 bps<br>19200 bps<br>38400 bps<br>57600 bps<br>76800 bps<br>115200 bps</td><td>Baud rate setting for the interface.</td></tr>
<tr><td>Data Frame Settings</td><td>8 data bits, no parity, 1 stop bit<br>8 data bits, no parity, 2 stop bits<br>8 data bits, odd parity, 1 stop bit<br>8 data bits, even parity, 2 stop bits</td><td>Select 8 data bits, no parity, 1 stop bit.</td></tr>
</table>
</div>

## 4.3 Configuring BACnet MS/TP Communication

1. Configure the BACnet MS/TP settings.

   - In MyDrive® Insight, go to _Setup and Service_ > _Parameter_ > _Live_ > _Connectivity_ > _Protocols_ > _BACnet_ > _Configuration_ .

<span id="page-27"></span>

### – In the control panel, navigate to parameter group 10.3.7.2 Configuration.

**Table 23: BACnet Interface Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th><th><strong>Default value</strong></th><th><strong>Minimum value</strong></th><th><strong>Maximum value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10.3.7.2.1</td><td>Device Instance</td><td>7100</td><td>1</td><td>1</td><td>4194303</td><td>Device instance for BACnet.</td></tr>
<tr><td>10.3.7.2.2</td><td>Max Masters</td><td>7101</td><td>32</td><td>0</td><td>127</td><td>The maximum number of masters that can be configured in the BACnet net-work.</td></tr>
<tr><td>10.3.7.2.3</td><td>Max Info Frames</td><td>7102</td><td>1</td><td>1</td><td>255</td><td>The maximum number of information frames that a BACnet device can send or receive in a single transmission.</td></tr>
<tr><td>10.3.7.2.6</td><td>APDU Segment Timeout</td><td>7105</td><td>5000 ms</td><td>3000 ms</td><td>10000 ms</td><td>Enter the wait time for a device to ac-knowledge the transmitted segment.</td></tr>
<tr><td>10.3.7.2.7</td><td>APDU Timeout</td><td>7106</td><td>6000 ms</td><td>5000 ms</td><td>65535 ms</td><td>Set the time to wait for a device to re-ceive a response after a message is sent.</td></tr>
</table>
</div>

Ü The BMS detects the device. Start Logic and Stop Logic are assigned automatically as Fieldbus Start and Fieldbus Stop if Fieldbus Control is selected as the control place.

If there is a problem in establishing the communication between the device and the BACnet MS/TP Master, see Troubleshooting.

<span id="page-28"></span>
