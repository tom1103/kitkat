# 5.6 Audit Logging Using Syslog

## 5.6.1 Secure External Syslog Configuration

Security-relevant events can be logged to an external standard syslog server over a secure TLS connection. This is configured in the iC7Automation and allows an external server to capture and protect the syslog files automatically as events occur. Log entries are formatted according to the syslog standard RFC 5425.

For security hardening of non-repudiation, set up the external server to write audit log entries to Write-Once-Read-Many (WORM) media. For example, magneto-optical discs, special hard drives, special secure digital cards (SD).

For information on configuring an external syslog server, see chapter <u>7.2 How to Set Up an Audit Log Server.</u>

## 5.6.2 Configuring IP Address and Syslog Server Using MyDrive® Insight

MyDrive® Insight can be used to configure the IP address and TCP Port of the external syslog server. The iC7-Automation connect to this server and transfer the syslog entries when they are created.

Go to _Setup & Service_ > _Parameters_ .

Open the parameter group  6 Maintenance & Service > 6.10 Expert tools > 6.10.2 Cyber Security.

<span id="page-40"></span>

![](../_img/p0040-01.png){width=614px}

**Figure 46: Audit Log External Syslog Server Configuration Parameters**

The 2 parameters to configure are 6.10.2.3 Security Event Log IP and 6.10.2.4 Security Event Log Port.

**Table 9: Audit Log Configuration Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter name</strong></th><th><strong>Default</strong></th><th><strong>Minimum</strong></th><th><strong>Maximum</strong></th><th><strong>Description</strong></th></tr>
<tr><td>6.10.2.3</td><td>Security Event Log IP</td><td>–</td><td>–</td><td>–</td><td>IP address of the server to which the security event is sent and logged.</td></tr>
<tr><td>6.10.2.4</td><td>Security Event Log Port</td><td>6514</td><td>0</td><td>65535</td><td>Server port used for security event log transmission.</td></tr>
</table>
</div>

Ensure that firewall rules or other network restrictions allow the selected connection.

**Table 10: Examples of Audit Log Events**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Service</strong></th><th><strong>Events</strong></th></tr>
<tr><td rowspan="2">Node commission</td><td>Node commissioning failed.</td></tr>
<tr><td>Node commissioning is complete.</td></tr>
<tr><td rowspan="2">Firmware Update</td><td>Software update failed.</td></tr>
<tr><td>Software update completed successfully.</td></tr>
<tr><td rowspan="3">Backup and Restore</td><td>Restore completed partially.</td></tr>
<tr><td>Restore completed successfully.</td></tr>
<tr><td>Restore operation failed.</td></tr>
</table>
</div>

<span id="page-41"></span>

**Table 10: Examples of Audit Log Events -** (continued)

|**Service**|**Events**|
|---|---|
|User Management|Credential: <credential> assigned to identity <certificate> (<fingerprint>)|
||Cool-down for user login is activated.|
||User <username> added with roles: [<roles>]. PIN enabled.|
||User <username> removed.|
||Roles of user <username> modified. New roles: [<roles>].|
||User <username> logged in with <password/pin> authentication via <icp0/X0/X1X2/X71>.|
||User <username> logged out.|
||Password changed for user <username>.|
||PIN disabled for user <username>.|
||PIN changed for user <username>.|
|Address|Developer shell connected from IP address: <ip address>|

Events are divided into the following categories of severity:

- Trace

- Debug

- Informational

- Notice

- Warn

- Error

- Critical

- Alert

- Emergency

On the server side, an audit log may appear as shown in the example in Figure 47.

![](../_img/p0041-14.png){width=658px}

**Figure 47: Audit Log (Example)**

## 5.6.3 Syslog Fields and Audit Log Interruption Handling

A log entry consists of several standard syslog fields:

- Server reception timestamp

- Originator ID and name

- Severity rating

- Facility rating

- Device event timestamp

- Hostname of the device

- AppName of the originating service

<span id="page-42"></span>

- Process ID of the service or user account name

- Log entry information

The Message ID and Sequence Number fields are not in use.

If the device fails to send a log entry to the external syslog server, for example, if the connection is broken or the server is unreachable, an occurrence id is raised to notify the user of the issue. This information is available in the _Events_ list of MyDrive® Insight.

Connect to the device and go to the _Events_ menu item. The description _NAME_ of the event will be _AuditLogStopped_ . In this case, investigate whether the syslog server is working and that the device can establish a connection to it.

![](../_img/p0042-06.png){width=682px}

**Figure 48: Example of the Audit Log Failing to Transmit, and a Log Entry Being Created in the Events Log to Record the Situation**

## 5.6.4 Risks Associated with Audit Logging

Once a log entry is received by the syslog server, it is the responsibility of the server to protect the data, for example, by encrypting or signing the log files it stores.

The Audit log is transmitted over a secure TLS connection, which ensures confidentiality and integrity in transit. However, authentication is not yet implemented and is planned for a future release. To mitigate this risk, it is recommended that the local network is monitored to ensure that the device establishes a connection to the correct syslog server.
