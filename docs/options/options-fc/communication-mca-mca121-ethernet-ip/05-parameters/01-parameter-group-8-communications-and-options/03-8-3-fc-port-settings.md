# 5.1.3 8-3* FC Port Settings

## 8-30 Protocol

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the protocol to be used. Changing protocol is not effective until after powering off the drive.

<span id="page-61"></span>

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[0]|FC|Communication according to the FC Protocol.|||
|[1]|FC MC|Same as [0] FC but to be used when downloading SW to the<br>drive or uploading a DLL file (covering information regarding<br>parameters available in the drive and their inter-dependencies) to<br>MCT 10 Setup software.|||
|[2]|Modbus RTU|Communication according to the Modbus RTU protocol.|||
|[3]|Metasys N2|VLT® AQUA Drive FC 202.<br>Communication protocol. The N2 software protocol is general in<br>nature to accommodate the unique properties each device may<br>have. See VLT® HVAC Drive Metasys Operating Instructions .|NOTE: This option is only available in VLT® HVAC Drive FC 102 and||
|[4]|FLN|Communication according to the Apogee FLN P1 protocol.|NOTE: This option is only available in VLT® HVAC Drive FC 102.||
|[5]|BACnet|Communication according to an open data communications<br>protocol (building automation and control network), American<br>National Standard (ANSI/ASHRAE 135-1995).|NOTE: This option is only available in VLT® HVAC Drive FC 102.||
|[9]|FC option|VLT® AQUA Drive FC 202.<br>To be used when a gateway is connected to the integrated RS-485<br>port, for example the BACnet gateway. The following changes take<br>place:<br>l<br>l|NOTE: This option is only available in VLT® HVAC Drive FC 102 and<br>Address for the FC port is set to 1, and parameter 8-31 Address<br>is now used to set the address for the gateway on the network,<br>for example BACnet. See VLT® HVAC Drive BACnet Operating<br>Instruction .<br>Baud rate for the FC port is set to a fixed value (115.200<br>Baud), and parameter 8-32 Baud Rate is now used to set the<br>baud rate for the network port (for example, BACnet) on the<br>gateway.||
|[20]|LEN||NOTE: This option is only available in VLT® HVAC Drive FC 102.||
|[23]|Modbus Multi Master||NOTE: This option is only available in VLT® AQUA Drive FC 202.||
|[25]|Modbus RTU master||NOTE: This option is only available in VLT® HVAC Drive FC 102.||

## 8-31 Address

|**Default value:**|Size related (1) (1)|**Parameter type:**||Range, 1 - 255 (2) (2)|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**||0|

<span id="page-62"></span>

|**Data type:**<br>Uint8|**Change during operation:**<br>True|
|---|---|

_1) For VLT® AutomationDrive FC 301/FC 302, the default value is 1._

_2) For VLT® AutomationDrive FC 301/FC 302, the range is 1–247._

Enter the address for the drive (standard) port. Valid range: Depends on the selected protocol.

## 8-32 FC Port Baud Rate

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|2400 Baud|Baud rate selection for the FC (|standard) port.|
|[1]|4800 Baud|||
|[2]|9600 Baud|||
|[3]|19200 Baud|||
|[4]|38400 Baud|||
|[5]|57600 Baud|||
|[6]|76800 Baud|||
|[7]|115200 Baud|||

## 8-33 Parity/Stop Bits

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Even parity, 1 stop bit|||
|[1]|Odd parity, 1 stop bit|||
|[2]|No parity, 1 stop bit|||
|[3]|No parity, 2 stop bits|||

## 8-34 Estimated Cycle Time

|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 1000000 ms|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

In noisy environments, the interface may be blocked due to overload or bad frames. This parameter specifies the time between 2 consecutive frames on the network. If the interface does not detect valid frames in that time, it flushes the receive buffer.

<span id="page-63"></span>

## 8-35 Minimum Response Delay

|**Default value:**|10 ms<sup>(1)(1)</sup>|**Parameter type:**|Range, 1 - 10000 ms<sup>(2)(2)</sup>|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3|
|**Data type:**|Unt16|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102, the default value is size related._

_2) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the range is 5–10000 ms._

Specify the minimum delay time between receiving a request and transmitting a response. This is used for overcoming modem turnaround delays.

## 8-36 Max Response Delay

|**Default value:**|Size related|**Parameter type:**|Range, 1|1 - 10001 ms|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3||
|**Data type:**|Uint16|**Change during operation:**|True||

Specify the maximum allowed delay time between transmitting a request and receiving a response. If a response from the drive exceeds the time setting, it is discarded.

## 8-37 Max Inter-Char Delay

|**Default value:**|Size related|**Parameter type:**|Range, 0.00 - 35.00 ms|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-5|
|**Data type:**|Uint16|**Change during operation:**|True|

Specify the maximum allowed time interval between receipt of 2 bytes. This parameter activates timeout if transmission is interrupted. This parameter is active only when parameter 8-30 Protocol is set to [1] FC MC protocol.

## 8-39 Protocol/Profile Firmware Version

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr [10]|**Change during operation:**|False|

This parameter shows the firmware revision as follows:

|**Index**|**Name**|
|---|---|
|[0]|FC|
|[1]|Modbus|
|[2]|Metasys N2|
|[3]|FLN|
|[4]|BACnet|
|[5]|Future native protocol|
|[6]|PROFIdrive profile|
|[7]|DS402 profile|

<span id="page-64"></span>
