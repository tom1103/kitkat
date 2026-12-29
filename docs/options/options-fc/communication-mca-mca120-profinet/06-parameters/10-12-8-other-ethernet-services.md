# 6.10 12-8* Other Ethernet Services

### 12-80 FTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in FTP server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in FTP server.|
|[1]|Enabled|Enable the built-in FTP server.|
|[2]|Enabled with TLS||

NOTE: This option is only available in FC 102 and FC 202.

### 12-81 HTTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in HTTP (web) server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the built-in HTTP (web) server.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the built-in HTTP (web) server.</td></tr>
</table>
</div>

### 12-82 SMTP Service

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in SMTP (e-mail) service on the option.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the SMTP (e-mail) service on the option.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the SMTP (e-mail) service on the option.</td></tr>
</table>
</div>

### 12-83 SNMP Agent

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to either enable or disable the SNMP agent.

<span id="page-92"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disable the SNMP agent.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>Enable the SNMP agent.</td></tr>
</table>
</div>

### 12-84 Address Conflict Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to detect and resolve IP address conflict.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

### 12-85 ACD Last Conflict

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Comversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[35]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The name of the IP address causing the most recent address conflict.

### 12-86 NTP Host Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[48]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the IPv4/IPv6 address, the FQDN, or the hostname of the NTP server.

### 12-87 SNTP Time Sync

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 min</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 65535 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Synchronize the clock via NTP at a defined interval.

### 12-89 Transparent Socket Channel Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configures the TCP port number for the transient socket channel. This enables FC telegrams to be sent transiently on Ethernet via TCP. 0 indicates that the function is disabled.

<span id="page-93"></span>
