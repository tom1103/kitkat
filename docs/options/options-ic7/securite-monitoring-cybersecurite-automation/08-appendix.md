# 8 Appendix

## 8.1 Security Levels Capabilities

The following table shows the capabilities of the iC7-Automation, using the terminology of the IEC 62443-4-2:2019 standard. Configure the component appropriately as described in this user guide. This can help determine the level of compensating countermeasures required in the system and identify which specific features require them.

**Table 12: Component Security Level Capability**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Component requirement</strong></th><th><strong>Capability</strong></th><th><strong>Comment</strong></th></tr>
<tr><td>CR 1.1</td><td>Human user identification and authentication</td><td>SL-C 2</td><td></td></tr>
<tr><td>CR 1.2</td><td>Software process and device identification and au-thentication</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.3</td><td>Account management</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.4</td><td>Identifier management</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.5</td><td>Authenticator management</td><td>SL-C 2</td><td></td></tr>
<tr><td>CR 1.6</td><td>Wireless access management</td><td>N/A</td><td>The product supports no wireless com-munication.</td></tr>
<tr><td>CR 1.7</td><td>Strength of the password-based authentication</td><td>SL-C 2</td><td></td></tr>
<tr><td>CR 1.8</td><td>Public key infrastructure certificates</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.9</td><td>Strength of public key authentication</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.10</td><td>Authenticator feedback</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.11</td><td>Unsuccessful login attempts</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.12</td><td>System use notification</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 1.13</td><td>Access via untrusted networks</td><td>N/A</td><td>The product should not be connected to untrusted networks.</td></tr>
<tr><td>CR 1.14</td><td>Strength of symmetric key-based authentication</td><td>N/A</td><td>The product does not support symmet-ric key-based authentication.</td></tr>
<tr><td>CR 2.1</td><td>Authorization enforcement</td><td>SL-C 3</td><td></td></tr>
<tr><td>CR 2.2</td><td>Wireless use control</td><td>N/A</td><td>The product supports no wireless com-munication.</td></tr>
<tr><td>CR/EDR 2.4</td><td>Mobile Code</td><td>N/A</td><td>The product only supports loading soft-ware that is signed by Danfoss.</td></tr>
<tr><td>CR 2.5</td><td>Session lock</td><td>N/A</td><td>Sessions can only be terminated (see CR 2.6), or users can log out.</td></tr>
<tr><td>CR 2.6</td><td>Remote session termination</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 2.7</td><td>Concurrent session control</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 2.8</td><td>Auditable events</td><td>SL-C 4</td><td>Audit logging is supported with an ex-ternal Syslog server, see section 4.6 Au-dit Logging Using Syslog.</td></tr>
<tr><td>CR 2.9</td><td>Audit storage capacity</td><td>SL-C 4</td><td>Audit logging is supported with an ex-ternal Syslog server, see section 4.6 Au-dit Logging Using Syslog.</td></tr>
<tr><td>CR 2.10</td><td>Response to audit processing failures</td><td>SL-C 4</td><td></td></tr>
</table>
</div>

<span id="page-76"></span>

**Table 12: Component Security Level Capability -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Component requirement</strong></th><th><strong>Capability</strong></th><th><strong>Comment</strong></th></tr>
<tr><td>CR 2.11</td><td>Timestamps</td><td>SL-C 3</td><td></td></tr>
<tr><td>CR 2.12</td><td>Non-repudiation</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR/EDR 2.13</td><td>Use of physical diagnostics and test interfaces</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 3.1</td><td>Communication integrity</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR/EDR 3.2</td><td>Protection from malicious code</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 3.3</td><td>Security functionality verification</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 3.4</td><td>Software information integrity</td><td>SL-C 2</td><td></td></tr>
<tr><td>CR 3.5</td><td>Input validation</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 3.6</td><td>Deterministic output</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 3.7</td><td>Error handling</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 3.8</td><td>Session integrity</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 3.9</td><td>Protection of audit information</td><td>SL-C 4</td><td>Audit logging is supported with an ex-ternal Syslog server, see section 4.6 Au-dit Logging Using Syslog.</td></tr>
<tr><td>CR/EDR 3.10</td><td>Support for updates</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR/EDR 3.11</td><td>Physical tamper resistance and detection</td><td>SL-C 2</td><td></td></tr>
<tr><td>CR/EDR 3.12</td><td>Provisioning product supplier roots of trust</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR/EDR 3.13</td><td>Provisioning asset owner root of trust</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR/EDR 3.14</td><td>Integrity of the boot process</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 4.1</td><td>Information confidentiality</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 4.2</td><td>Information persistence</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 4.3</td><td>Use of cryptography</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 5.1</td><td>Network segmentation</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 6.1</td><td>Audit log accessibility</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 6.2</td><td>Continuous monitoring</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 7.1</td><td>Denial of service protection</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 7.2</td><td>Resource management</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 7.3</td><td>Control system backup</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 7.4</td><td>Control system recovery and reconstitution</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 7.6</td><td>Network and security configuration settings</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 7.7</td><td>Least Functionality</td><td>SL-C 4</td><td></td></tr>
<tr><td>CR 7.8</td><td>Control system component inventory</td><td>SL-C 4</td><td></td></tr>
</table>
</div>

<span id="page-77"></span>

## 8.2 How to Set Up an Audit Log Server

### 8.2.1 Example of TLS Syslog Server Setup for Windows® 11

The iC7-Automation connects to a standard syslog server via TLS. This chapter describes how to set up an example syslog server using a freely available implementation of a syslog server that supports Windows® 11. The example does not cover protecting the integrity of the log files once created.

### 8.2.2 Using NXLog

The following is provided as an example guideline. Danfoss has no affiliation with the NXLog project. Ensure to comply with the license agreement of NXLog if this software is selected.

### Audit log quick guide

Audit logs provide a record of events which can be used for security, compliance, and troubleshooting.

**Table 13: Steps to Set Up an NXLog Server**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Step</strong></th><th><strong>Description</strong></th><th><strong>Action</strong></th></tr>
<tr><td>1. Server Installation</td><td>Install the central log management software that acts as the syslog server.</td><td>• Download NXLog Community Edition.</td></tr>
<tr><td>2. Secure Communica-tion (TLS)</td><td>Generate and configure TLS certificates to ensure that log data is encrypted during transit.</td><td>• Create or generate dummycert.pem (certificate) and dummykey.pem (private key). Place them in the NXLog configuration folder (C:\Program Files \nxlog\conf\).</td></tr>
<tr><td>3. Server Configuration</td><td>Configure the log server to listen for incoming log messages, understand their format, and know where to store them. Edit the server's configuration file to define how it listens, processes, and stores logs.</td><td>• Edit nxlog.conf stored in C:\Program Files\nxlog \conf\. Configure the <strong>Input</strong> (&lt;Input syslog_tls&gt;) to use SSL on port 6514.<br>a. Configure the <strong>Output</strong> (&lt;Output file_output&gt;) to save logs to a file.<br>b. Define a <strong>Route</strong> (&lt;Route main_route&gt;) to connect the input to the output.</td></tr>
<tr><td>4. Network &amp; Firewall</td><td>Create a firewall rule to allow incoming network traf-fic on the port the server is listening on.</td><td>• Run PowerShell as administrator.<br>• Execute: New-NetFirewallRule -DisplayName "NXLog Syslog TLS Server" -Direction Inbound -Protocol TCP -LocalPort 6514 -Action Allow.</td></tr>
<tr><td>5. Service Activation</td><td>Start the log server service and verify that it is run-ning and listening on the correct port.</td><td>• Start the service: Start-Service nxlog.<br>• Verify it is running: Get-Service nxlog.<br>• Check if it is listening: netstat -an.</td></tr>
<tr><td>6. Client Configuration</td><td>Configure the source device (the "client") to send its audit logs to the newly configured server.</td><td>• Connect to the device over MyDrive® Insight and in the Parameters menu set Security Event Log IP: IP address of the NXLog server, and in Security Event Log Port: 6514.</td></tr>
</table>
</div>

<span id="page-78"></span>

**Table 13: Steps to Set Up an NXLog Server -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Step</strong></th><th><strong>Description</strong></th><th><strong>Action</strong></th></tr>
<tr><td>7. Testing &amp; Validation</td><td>Monitor the output log file or use a dedicated tool to confirm that logs are being received and stored cor-rectly.</td><td>• Tail the log file to see live messages (for example, in PowerShell: Get-Content "C:\temp \security_events.log" -Wait)<br>Optionally, use a GUI tool like Syslog Watcher for real-time visualization.<sup>(1)</sup></td></tr>
<tr><td>8. Troubleshooting</td><td>Diagnose and resolve common issues like service failures or connection problems.</td><td>• Check NXLogs error log: C:\Program Files\nxlog \data\nxlog.log.<br>• Verify firewall configuration in PowerShell: Get-NetFirewallRule -DisplayName "NXLog Syslog TLS Server".<br>• Test network connectivity in PowerShell: Test-NetConnection -ComputerName &lt;SERVER_IP&gt; -Port 6514.</td></tr>
</table>
</div>

_1) See chapter Syslog Watcher._

### 8.2.3 Detailed Setup of Syslog Server

### Prerequisites

- PC with Windows® 11

- Administrator privileges

- NXLog requires TLS certificates for secure communication

### Install NXLog

1. Download NXLog Community Edition:

   - ¢ Website:

      - i. <u>[NXLog Community Edition](https://nxlog.co/products/nxlog-community-edition)</u>

      - ii. https://nxlog.co/products/nxlog-community-edition

2. Run the installer with administrator privileges.

Default installation path: C:\Program Files\nxlog.

### Configure NXLog

Create or edit the NXLog configuration file C:\Program Files\nxlog\conf\nxlog.conf

```
## NXLog TLS Syslog Server Configuration
## This configuration sets up NXLog to receive RFC 5424 syslog messages over TLS
```

```
define ROOT C:\Program Files\nxlog
```

```
## Input: TLS-enabled syslog receiver (RFC 5424 with TLS)
<Input syslog_tls>
    Module      im_ssl
    CertFile      "C:\\Program Files\\nxlog\\conf\\dummycert.pem"
    CertKeyFile   "C:\\Program Files\\nxlog\\conf\\dummykey.pem"
    Host        0.0.0.0
    Port        6514
    AllowUntrusted TRUE
```

<span id="page-79"></span>

```
</Input>
## Output: Write received messages to file
<Output file_output>
    Module      om_file
    File        "C:\\temp\\security_events.log"
    CreateDir   TRUE
</Output>
```

```
## Route: Connect input to output
<Route main_route>
    Path        syslog_tls => file_output
</Route>
```

**Table 14: Explanation of Values in the Configuration Script**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th><th><strong>Explanation</strong></th></tr>
<tr><td>Host</td><td>0.0.0.0</td><td>Listen on all interfaces</td></tr>
<tr><td>Port</td><td>6514</td><td>Standard syslog-TLS port (RFC 5425)</td></tr>
<tr><td>AllowUntrusted</td><td>TRUE</td><td>Allow self-signed certificates (testing only)</td></tr>
</table>
</div>

### Create log directory

Create the log directory if it does not exist. Use the same directory as assigned in the NXLog configuration file. In this example, the log directory is C:\temp.

### Configure Windows® Firewall

Before starting the service, configure the Windows® Firewall to allow incoming connections on the port specified in the configuration file. In this example, the port is 6514.

**Option 1** . Using PowerShell (Recommended - Run as Administrator) - Add a firewall rule to allow inbound TCP connections on port 6514: New-NetFirewallRule

- DisplayName _NXLog Syslog TLS Server_

- Direction Inbound

- Protocol TCP

- LocalPort 6514

- Action Allow

- Profile Domain, Private, Public

- Description "Allow incoming syslog messages over TLS (RFC 5425)"

**Option 2** . Using Windows® Defender Firewall GUI

1. Open Windows® Defender Firewall with Advanced Security:

   - ¢ Press: [ _Windows key + R_ ].

   - ¢ Type: _wf.msc_ .

   - ¢ Press: [ _Enter_ ].

2. Select _Inbound Rules_ in the left pane.

3. Select _New Rule..._ in the right pane.

<span id="page-80"></span>

4. Follow the wizard:

   - ¢ Rule Type: _Select Port_ , select _Next_ .

   - ¢ Protocol and Ports:

      - Select: _TCP_ .

      - Select Specific local ports: Enter: _6514_ .

      - Select _Next_ .

   - ¢ Action: Select _Allow the connection_ , select _Next_ .

   - ¢ Profile: Check all 3 options:

      - ☑ Domain

      - ☑ Private

      - ☑ Public

      - Select _Next_ .

   - ¢ Name:

      - Name: _NXLog Syslog TLS Server_ .

      - Description: _Allow incoming syslog messages over TLS on port 6514_ .

      - Select _Finish_ .

**Option 3** . Using the Windows® command line. Should output Ok.

_netsh advfirewall firewall add rule name="NXLog Syslog TLS Server" dir=in action=allow protocol=TCP localport=6514 profile=any description="Allow incoming syslog messages over TLS (RFC 5425)"_

Verify Firewall Rule in PowerShell

- Check if the rule exists and is enabled:

Get-NetFirewallRule -DisplayName "NXLog Syslog TLS Server" | Select-Object DisplayName, Enabled, Direction, Action

- View detailed rule configuration:

Get-NetFirewallRule -DisplayName "NXLog Syslog TLS Server" | Get-NetFirewallPortFilter

Expected Output:

- ¢ Protocol: _TCP_

- ¢ LocalPort: _6514_

- ¢ RemotePort: _Any_

- ¢ IcmpType: _Any_

- ¢ DynamicTarget: _Any_

Start NXLog service from Windows®

1. Open _Services_ (Press [ _Windows key + R_ ] and type: _services.msc_ ).

2. Find _nxlog service_ .

3. Right-click and select _Start_ .

Verify that the server is listening using Command Line _Run as Administrator_ .

- Check if NXLog is listening on port 6514:

   - netstat -an | findstr "6514"

<span id="page-81"></span>

Expected output:

- ¢ TCP 0.0.0.0:6514 0.0.0.0:0 LISTENING

Verify Firewall and Network Connectivity.

- In PowerShell test if port 6514 is accessible from the network:

Test-NetConnection -ComputerName localhost -Port 6514

Expected output if the test was successful:

   - ¢ ComputerName: _localhost_

   - ¢ RemoteAddress: _127.0.0.1_

   - ¢ RemotePort: _6514_

   - ¢ InterfaceAlias: _Loopback Pseudo-Interface 1_

   - ¢ SourceAddress: _127.0.0.1_

   - ¢ TcpTestSucceeded: _True_

- Check firewall rule status:

Get-NetFirewallRule -DisplayName "NXLog Syslog TLS Server" | Format-Table DisplayName, Enabled, Direction, Action

- List all active connections on port 6514:

Get-NetTCPConnection -LocalPort 6514 | Format-Table LocalAddress, LocalPort, State, OwningProcess

### 8.2.4 Configure Audit Log Server in MyDrive® Insight

Configure the audit log server in iC7-Automation using MyDrive®Insight. Connect and set the corresponding IP address of the NXLog server and port in the 2 parameters 6.10.2.3 Security Event Log IP and 6.10.2.4 Security Event Log Port.

![](_img/p0081-19.png){width=682px}

**Figure 97: Audit Logging Parameters**

Check the log file to see incoming messages in PowerShell:

<span id="page-82"></span>

Get-Content "C:\temp\security_events.log" -Wait -Tail 10

![](_img/p0082-03.png){width=664px}

**Figure 98: Events Being Written to Log (Example)**

Perform an action that is written to the log, for example, create a new user or change the roles of an existing user. Verify that log entries are created and sent to the NXLog server correctly.

## 8.3 Syslog Watcher

This is provided as an example guideline Danfoss has no affiliation with the Syslog Watcher project. Comply with the software licensing agreement if this software is selected.

Syslog Watcher can be used for visualization and verification during testing. It provides a real-time GUI for viewing syslog messages.

### Installation

1. [Download Syslog Watcher Syslog Watcher (ezfive.com).](https://ezfive.com/)

2. Install and run the application

### Configuration

1. Open Syslog Watcher.

2. Go to _Configure_ > _Interfaces_ .

3. Add TLS interface and enter:

   - ¢ Local IPv4/IPv6 address: _0.0.0.0_ .

   - ¢ Syslog port: _6514_ .

   - ¢ Select _Apply_ .

      - When prompted to generate a certificate, select _Yes_ .

      - Enter a common name (CN): SWM certificate.

   - ¢ Select _Generate_ .

4. Start the server.

5. Select _View_ in the upper pane and then _View/Search Messages..._

6. Messages appear in real-time.

<span id="page-83"></span>

<span id="page-84"></span>

![](_img/p0084-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
