# 5.1.3 8-3* FC Port Settings

## 8-30 Protocol

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the protocol to be used. Changing protocol is not effective until after powering off the drive.

<span id="page-61"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|FC|Communication according to the FC Protocol.||
|[1]|FC MC|Same as [0] FC but to be used when downloading SW to the<br>drive or uploading a DLL file (covering information regarding<br>parameters available in the drive and their inter-dependencies) to<br>MCT 10 Setup software.||
|[2]|Modbus RTU|Communication according to the Modbus RTU protocol.||
|[3]|Metasys N2|VLT® AQUA Drive FC 202.<br>Communication protocol. The N2 software protocol is general in<br>nature to accommodate the unique properties each device may<br>have. See VLT® HVAC Drive Metasys Operating Instructions .|NOTE: This option is only available in VLT® HVAC Drive FC 102 and|
|[4]|FLN|Communication according to the Apogee FLN P1 protocol.|NOTE: This option is only available in VLT® HVAC Drive FC 102.|
|[5]|BACnet|Communication according to an open data communications<br>protocol (building automation and control network), American<br>National Standard (ANSI/ASHRAE 135-1995).|NOTE: This option is only available in VLT® HVAC Drive FC 102.|
|[9]|FC option|VLT® AQUA Drive FC 202.<br>To be used when a gateway is connected to the integrated RS-485<br>port, for example the BACnet gateway. The following changes take<br>place:<br>l<br>l|NOTE: This option is only available in VLT® HVAC Drive FC 102 and<br>Address for the FC port is set to 1, and parameter 8-31 Address<br>is now used to set the address for the gateway on the network,<br>for example BACnet. See VLT® HVAC Drive BACnet Operating<br>Instruction .<br>Baud rate for the FC port is set to a fixed value (115.200<br>Baud), and parameter 8-32 Baud Rate is now used to set the<br>baud rate for the network port (for example, BACnet) on the<br>gateway.|
|[20]|LEN||NOTE: This option is only available in VLT® HVAC Drive FC 102.|
|[23]|Modbus Multi Master||NOTE: This option is only available in VLT® AQUA Drive FC 202.|
|[25]|Modbus RTU master||NOTE: This option is only available in VLT® HVAC Drive FC 102.|

## 8-31 Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Range, 1 - 255<sup>(2)(2)</sup></td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-62"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® AutomationDrive FC 301/FC 302, the default value is 1._

_2) For VLT® AutomationDrive FC 301/FC 302, the range is 1–247._

Enter the address for the drive (standard) port. Valid range: Depends on the selected protocol.

## 8-32 FC Port Baud Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>2400 Baud</td><td>Baud rate selection for the FC (standard) port.</td></tr>
<tr><td>[1]</td><td>4800 Baud</td><td></td></tr>
<tr><td>[2]</td><td>9600 Baud</td><td></td></tr>
<tr><td>[3]</td><td>19200 Baud</td><td></td></tr>
<tr><td>[4]</td><td>38400 Baud</td><td></td></tr>
<tr><td>[5]</td><td>57600 Baud</td><td></td></tr>
<tr><td>[6]</td><td>76800 Baud</td><td></td></tr>
<tr><td>[7]</td><td>115200 Baud</td><td></td></tr>
</table>
</div>

## 8-33 Parity/Stop Bits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Even parity, 1 stop bit</td><td></td></tr>
<tr><td>[1]</td><td>Odd parity, 1 stop bit</td><td></td></tr>
<tr><td>[2]</td><td>No parity, 1 stop bit</td><td></td></tr>
<tr><td>[3]</td><td>No parity, 2 stop bits</td><td></td></tr>
</table>
</div>

## 8-34 Estimated Cycle Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

In noisy environments, the interface may be blocked due to overload or bad frames. This parameter specifies the time between 2 consecutive frames on the network. If the interface does not detect valid frames in that time, it flushes the receive buffer.

<span id="page-63"></span>

## 8-35 Minimum Response Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 ms<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Range, 1 - 10000 ms<sup>(2)(2)</sup></td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Unt16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102, the default value is size related._

_2) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the range is 5–10000 ms._

Specify the minimum delay time between receiving a request and transmitting a response. This is used for overcoming modem turnaround delays.

## 8-36 Max Response Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 11 - 10001 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the maximum allowed delay time between transmitting a request and receiving a response. If a response from the drive exceeds the time setting, it is discarded.

## 8-37 Max Inter-Char Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.00 - 35.00 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-5</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specify the maximum allowed time interval between receipt of 2 bytes. This parameter activates timeout if transmission is interrupted. This parameter is active only when parameter 8-30 Protocol is set to [1] FC MC protocol.

## 8-39 Protocol/Profile Firmware Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr [10]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the firmware revision as follows:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>FC</td></tr>
<tr><td>[1]</td><td>Modbus</td></tr>
<tr><td>[2]</td><td>Metasys N2</td></tr>
<tr><td>[3]</td><td>FLN</td></tr>
<tr><td>[4]</td><td>BACnet</td></tr>
<tr><td>[5]</td><td>Future native protocol</td></tr>
<tr><td>[6]</td><td>PROFIdrive profile</td></tr>
<tr><td>[7]</td><td>DS402 profile</td></tr>
</table>
</div>

<span id="page-64"></span>
