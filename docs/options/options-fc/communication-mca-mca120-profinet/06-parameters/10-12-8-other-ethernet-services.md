# 6.10 12-8* Other Ethernet Services

### 12-80 FTP Server

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables the built-in FTP server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in FTP server.|
|[1]|Enabled|Enable the built-in FTP server.|
|[2]|Enabled with TLS||

NOTE: This option is only available in FC 102 and FC 202.

### 12-81 HTTP Server

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables the built-in HTTP (web) server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in HTTP (web) server.|
|[1]|Enabled|Enable the built-in HTTP (web) server.|

### 12-82 SMTP Service

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables the built-in SMTP (e-mail) service on the option.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the SMTP (e-mail) service on the option.|
|[1]|Enabled|Enable the SMTP (e-mail) service on the option.|

### 12-83 SNMP Agent

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter to either enable or disable the SNMP agent.

<span id="page-92"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Disabled|Disable the SNMP agent.||
|[1]*|Enabled|Enable the SNMP agent.||
|2-84 Address Co<br>**Default value:**|nflict Detection<br>[1] Enabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 12-84 Address Conflict Detection

Use this parameter to detect and resolve IP address conflict.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

### 12-85 ACD Last Conflict

|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
|**Setup:**|2 setups|**Comversion index:**|0|
|**Data type:**|OctStr[35]|**Change during operation:**|True|

The name of the IP address causing the most recent address conflict.

### 12-86 NTP Host Server

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

Enter the IPv4/IPv6 address, the FQDN, or the hostname of the NTP server.

### 12-87 SNTP Time Sync

|**Default value:**|60 min|**Parameter type:**|Range,|1 - 65535 min|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|True||

Synchronize the clock via NTP at a defined interval.

### 12-89 Transparent Socket Channel Port

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Configures the TCP port number for the transient socket channel. This enables FC telegrams to be sent transiently on Ethernet via TCP. 0 indicates that the function is disabled.

<span id="page-93"></span>
