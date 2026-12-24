# 6.8 12-1* Ethernet Link Parameters

The following applies for the whole parameter group:

- Index [0] is used for port 1, and index [1] is used for port 2.

- For EtherCat, index [0] is for the in-port, and index [1] is for the out-port.

### 12-10 Link Status

|**Default value:**|[0] No link|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is read-only. It shows the link status of the Ethernet ports. Index [0] is used for port 1, and index [1] is used for port 2. For EtherCAT, index [0] is for the in-port, and index [1] is for the out-port.

|**Index**|**Description**|
|---|---|
|[0]*|No link|
|[1]|Link|

### 12-11 Link Duration

|**Default value:**|Size related|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeDifferenceWithDateIndication|**Change during operation:**|True|

Shows the duration of the present link on each port in dd:hh:mm:ss.

<span id="page-89"></span>

### 12-12 Auto Negotiation

|**Default value:**|[1] On<sup>(1)(1)</sup>|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) VLT® AutomationDrive FC 301/FC 302 has no default value._

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[1]*|On||

### 12-13 Link Speed

|**Default value:**|[0] None<sup>(1)(1)</sup>|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) VLT® AutomationDrive F 301/FC 302 has not default value._

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, [0] None is shown.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|10 Mbps||
|[2]|100 Mbps||

### 12-14 Link Duplex

|**Default value:**|[1] Full duplex<sup>(1)(1)</sup>|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) VLT® AutomationDrive FC 301/FC 302 does not have a default value._

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Half duplex||
|[1]*|Full duplex||

### 12-18 Supervisor MAC

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[6]|**Change during operation:**|True|

![](../_img/p0089-18.png){width=720px}

<span id="page-90"></span>

MAC addresses of currently active supervisors.

### 12-19 Supervisor IP Addr.

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

IP addresses of currently active supervisors.
