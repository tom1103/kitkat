# 6.7 12-0* IP Settings

### 12-00 IP Address Assignment

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type: Uint8**|Change during operation: True|||

Select the method for assigning the IP address.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Manual|Set the IP address in parameter12-01 IP Address.|
|[1]|DHCP|Assign the IP address via DHCP server.|
|[2]|BOOTP|Assign the IP address via BOOTP server.|
|[3]|Disable||

NOTE: This option is only available in FC 102 and FC 202.

### 12-01 IP Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

Configure the IP address of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP, [2] BOOTP, or via DIP switches.

### 12-02 Subnet Mask

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

Configure the IP subnet mask of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP or [2] BOOTP.

<span id="page-87"></span>

### 12-03 Default Gateway

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|1 setup<sup>(1)(1)</sup>|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

_1) VLT® AQUA Drive FC 202 has 2 setups._

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

### 12-04 DHCP Server

|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

NOTE: This parameter is only available for VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

NOTE: A power cycle is necessary after setting the IP parameters manually.

This parameter is read-only. It shows the IP address of the found DHCP or BOOTP server.

### 12-05 Lease Expires

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeDifferenceWithDateIndication|**Change during operation:**|True|

NOTE: This parameter is only available for VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter is read-only. It shows the lease time for the current DHCP-assigned IP address.

### 12-06 Name Servers

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

IP addresses of the domain name servers. Can be automatically assigned when using DHCP.

### 12-07 Domain Name

|**Default value:**|0|**Parameter type:**|Range, 0 - 48|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

<span id="page-88"></span>

Domain name of the attached network. Can be automatically assigned when using DHCP network.

### 12-08 Host Name

|**Default value:**|0|**Parameter type:**|Range, 0 - 48|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

NOTE: The display of the drive only shows the 1st 19 characters, but the remaining characters are stored in the drive.

Logical (given) name of the option.

### 12-09 Physical Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 17|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[17]|**Change during operation:**|True|

This parameter is read-only. It shows the physical (MAC) address of the option.
