# 6.10.7 8-8* FC Port Diagnostics

This parameter group contains parameters for monitoring the bus communication via the drive RS-485 port terminals 68 and 69.

## 8-80 Bus Message Count

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the number of valid telegrams detected on the bus.

## 8-81 Bus Error Count

|**Default value:**|0|**Parameter type:**|Readout, Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the number of telegrams with faults (for example, CRC fault) detected on the bus.

## 8-82 Slave Messages Rcvd

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the number of valid telegrams addressed to the slave sent by the drive.

## 8-83 Slave Error Count

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the number of error telegrams which are not executed by the drive.
