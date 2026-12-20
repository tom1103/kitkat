# 6.10.4 8-3* FC Port Settings

## 8-30 Protocol

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the protocol to be used. Changing protocol is not effective until after powering off the drive.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|FC||
|[1]|FC MC||
|[2]|Modbus RTU||

## 8-31 Address

|**Default value:**|1|**Parameter type:**|Range, 1 - 247|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the address for the drive (standard) port. Valid range: Depends on the selected protocol.

<span id="page-329"></span>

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

## 8-35 Minimum Response Delay

|**Default value:**|10 ms|**Parameter type:**|Range,|1 - 10000 ms|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3||
|**Data type:**|Unt16|**Change during operation:**|True||

<span id="page-330"></span>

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
