# 6.10.4 8-3* FC Port Settings

## 8-30 Protocol

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the protocol to be used. Changing protocol is not effective until after powering off the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>FC</td><td></td></tr>
<tr><td>[1]</td><td>FC MC</td><td></td></tr>
<tr><td>[2]</td><td>Modbus RTU</td><td></td></tr>
</table>
</div>

## 8-31 Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 247</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the address for the drive (standard) port. Valid range: Depends on the selected protocol.

<span id="page-329"></span>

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

## 8-35 Minimum Response Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 10000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Unt16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-330"></span>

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
