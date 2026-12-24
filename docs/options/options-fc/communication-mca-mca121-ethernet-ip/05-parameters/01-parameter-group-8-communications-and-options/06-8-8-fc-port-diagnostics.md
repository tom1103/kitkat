# 5.1.6 8-8* FC Port Diagnostics

Use the parameters in this group for monitoring the bus communication via the drive port.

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

<span id="page-80"></span>

## 8-84 Slave Messages Sent

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter is only available in VLT® HVAC Drive FC 102.

This parameter shows the number of messages sent from this drive.

## 8-85 Slave Timeout Errors

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter is only available in VLT® HVAC Drive FC 102.

This parameter shows the number of messages suppressed due to timeout.

## 8-89 Diagnostics Count

|**Default value:**|0|**Parameter type:**|Array [10]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter is only available in VLT® HVAC Drive FC 102.

This parameter shows the number of messages detected on the bus.
