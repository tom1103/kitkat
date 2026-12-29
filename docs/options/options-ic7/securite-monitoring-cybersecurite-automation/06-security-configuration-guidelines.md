# 6 Security Configuration Guidelines

## 6.1 Overview

Security hardening guidelines describe a number of common methods for improving the security of a system. This chapter provides general examples and recommendations. Users are responsible for determining which security measures are appropriate for their environment and application.

## 6.2 General Principles

### 6.2.1 General Security Principles

#### Restrict physical access

Place the device in a physically secure area, or in a physically secure enclosure. Ensure that only authorized personnel have access.

#### Restrict network access

Monitor and restrict data transmitted to and from the device on networks and interfaces.

#### Reduce the attack surface

Turn off and disable unused ports, interfaces, services, protocols, applications, features, and other functionality that is not necessary for the correct operation of the device.

#### Set up user management and access control

Enable human user interfaces to distinguish between authorized and unauthorized personnel by setting up authentication and access control.

#### Perform regular maintenance

Monitor logs regularly or automatically to detect irregularities. Keep the device up to date with the newest software versions. Perform regular backups and restore operations as part of business continuity policies. Follow the Danfoss website for news bulletins and disclosures on vulnerabilities.

#### Create a threat model of the system

Assess the threats against the system in which the iC7-Automation is a component. Examine the unmitigated risks that are identified in chapter <u>5.2 General Principles</u> and <u>6.3 Security Limitations and Non-Mitigated Threats. Deploy compensating countermeasures in the</u> system as needed.

### 6.2.2 Restrict Physical Access

The iC7-Automation is intended to be installed either in a physically secure enclosure, such as a lockable control cabinet, or in a physically secure area, such as a switching room or access-controlled area. Protect the device and its control interfaces against physical access by unauthorized personnel.

For additional physical protection, cabinet opening mechanisms can be connected to grid power to ensure that the device is electrically shut off if the enclosure is opened.

The control panel can be removed, and the device interfaces should be protected to prevent unauthorized access. For service cases, the Ethernet port X0 can be used, or a control panel can be given to trusted personnel.

### 6.2.3 Restricted Network Access

Organize communication networks according to security best practice guidelines using techniques such as network segregation, virtual networks, or deep packet inspection.

<span id="page-56"></span>

Ensure that Operational Technology (OT) and Information Technology (IT) networks are separated, and only exchange data in controlled and restricted manners. The IEC 62443 standard uses the “Zone” and “Conduit” concepts to organize network communication.

The iC7-Automation is intended to be used only on trusted networks, meaning subnets that are monitored and preferably also physically access restricted. The iC7-Automation is not suitable for connecting to untrusted networks such as the Internet, without additional compensating countermeasures.

Most industrial fieldbus technologies and IP services do not support security features and should only be connected to a trusted subnet that is monitored, restricted, and isolated.

Fieldbus communication based on serial protocols has no security features and rely on the physical security of the wires. These are usually point-to-point or bus topologies and visual inspection can be used to verify the integrity of the connections.

The device does not support wireless connectivity, but if wireless access points are part of the network, drive data could be sent over wireless links. In this case, the wireless links should use state-of-the-art security protection.

### 6.2.4 Reduce the Attack Surface

To help reduce risk, the number of services or interfaces that accept commands should be kept at a minimum. This is also known as reducing the attack surface.

Disable all services, ports, and features on the device that are not necessary for the operational function of the system. Some services are enabled by default, or are enabled due to configuration selections that depend on them.

Some low-level network services are used for troubleshooting, service discovery, network health monitoring, and so forth. They are enabled by default and cannot be disabled, and it is good practice to use them, since the information they provide is helpful for system monitoring and maintenance.

Examples of these services are: ICMP (Ping), IGMP, LLDP, mDNS, and ARP. These services are only active if an IP address is assigned to the port.

The device has a link local IP address on Ethernet port X0 that cannot be disabled. This is a special IP address that is not routable and is only valid in the local subnet. It is used to enable IP-based communication in environments without DHCP or manual IP configuration.

DHCP is disabled by default but enabled when the EtherNet/IP fieldbus protocol is selected.

Address Conflict Detection is a feature of ARP that is used to ensure that multiple devices do not use the same IP address. The feature is enabled by default, but can be disabled. Some fieldbuses may disable this by default.

The Ethernet interface ports X0, X1, X2 can be selectively disabled, and the services they run can be configured. If further hardening is required, use physical security methods to disable unused ports, for example, locks. Using destructive methods such as glue voids the warranty.

There is a Service Access service on TCP port 23 that can be used for debugging by Danfoss personnel only, as it requires special credentials to activate. It is disabled by default during every startup and users cannot enable it, but it can be access controlled since the Configurator role is required to enable it.

**Table 11: List of Services, Ports, and Interfaces**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Service/port/interface</strong></th><th><strong>Ports</strong></th><th><strong>Default setting</strong></th><th><strong>Can be disabled</strong></th></tr>
<tr><td>DHCP</td><td>UDP 67, 68</td><td>Disabled (Enabled with EIP)</td><td>Yes</td></tr>
<tr><td>Audit Log (Syslog)</td><td>TCP 6514</td><td>Disabled</td><td>Yes</td></tr>
<tr><td>DNS</td><td>UDP 53</td><td>Disabled</td><td>Yes</td></tr>
<tr><td>NTP</td><td>UDP 123</td><td>Disabled</td><td>Yes</td></tr>
<tr><td>SNMP v2</td><td>UDP 161</td><td>Enabled</td><td>Yes</td></tr>
<tr><td>Device Recovery (netboot)<sup>(1)</sup></td><td>TCP 30201, UDP 9951</td><td>Enabled</td><td>No</td></tr>
<tr><td>HMI</td><td>TCP/TLS 2021</td><td>Enabled</td><td>No</td></tr>
<tr><td>ARP</td><td>–</td><td>Enabled</td><td>No</td></tr>
</table>
</div>

<span id="page-57"></span>

**Table 11: List of Services, Ports, and Interfaces  -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Service/port/interface</strong></th><th><strong>Ports</strong></th><th><strong>Default setting</strong></th><th><strong>Can be disabled</strong></th></tr>
<tr><td>ICMP</td><td>–</td><td>Enabled</td><td>No</td></tr>
<tr><td>IGMP</td><td>–</td><td>Enabled</td><td>No</td></tr>
<tr><td>LLDP</td><td>–</td><td>Enabled</td><td>No</td></tr>
<tr><td>mDNS</td><td>–</td><td>Enabled</td><td>No</td></tr>
<tr><td>Fieldbus protocol on X1, X2</td><td>–</td><td>Enabled</td><td>No</td></tr>
<tr><td>Physical Ports X0, X1, X2</td><td>–</td><td>Enabled</td><td>Yes</td></tr>
<tr><td>Control Panel serial port</td><td>–</td><td>Enabled</td><td>No</td></tr>
</table>
</div>

_1) Netboot is only active during boot-up, it is not active when the drive firmware is running._

### 6.2.5 Set Up User Management and Access Control

Configure user accounts with the least roles necessary to perform their function, as described in chapter 4.4 User Management.

Passwords are inherently insecure because they are revealed every time they are used, and it is not possible to control or verify who knows a password. Ensure that passwords are changed or accounts are removed when authorized personnel leave their roles.

The strength of passwords is mostly related to length and not complexity, therefore the minimum password length is 10 characters. However, it is still recommended to define an internal security policy that requires this to be longer. The maximum password length is 64 characters, and whitespaces are not allowed at the beginning or end.

During commissioning, set up additional accounts with administrator roles and store their credentials in a protected manner. This ensures that it is always possible for someone to log in and recover or reconfigure the device.

Consider what level of access is needed for unauthenticated access to the device and set this up on the anonymous non-account.

If access via the control panel is needed, set up PIN codes for user-friendly access control. The ease of entering a PIN is meant to encourage that the anonymous unauthenticated access can be minimized or fully removed.

### 6.2.6 Perform Regular Maintenance

Monitor log files regularly and set up the Audit log to transmit to a local Syslog server. Logs can be used to detect irregularities or unexpected activity, faults, and warnings.

Perform regular backups of the system and devices, and test the backups to ensure they work as expected. This should be part of a business continuity policy and operational exercise.

Stay informed about vulnerabilities that may impact Danfoss products and services:

- Website:

   - a. <u>[Security advisories (danfoss.com)](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/)</u>

   - b. https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/

Maintain the firmware of the iC7-Automation and the PC Tool MyDrive® Insight at the latest version:

- Website:

   - a. <u>[Service and support (danfoss.com)](https://www.danfoss.com/en/service-and-support/)</u>

   - b. https://www.danfoss.com/en/service-and-support/

When performing service or maintenance, only use trusted devices to connect to the iC7-Automation products.

<span id="page-58"></span>

## 6.3 Security Limitations and Non-Mitigated Threats

Based on a threat model of the iC7-Automation, some threats are considered not fully mitigated by security measures in the frequency converter or system modules. This may be due to technical limitations or because the frequency converter or system modules cannot mitigate these without support from the system environment. It is also not feasible to threat model every possible system and environment that the device can be installed into. To ensure the security of the target system users are required to carry out a threat model and security risk assessment on system level.

The threats have been broadly categorized according to MITRE® Common Attack Pattern Enumeration and Classification (CAPEC<sup>™</sup> ):

- Website:

   - a. <u>[Common Attack Pattern Enumeration and Classification (capec.mitre.org)](https://capec.mitre.org/)</u>

   - b. https://capec.mitre.org/

Similar to the CAPEC<sup>™</sup> framework, some common mitigations are listed below as suggestions. Users are responsible for identifying and implementing appropriate mitigations according to their own risk assessment.

#### CAPEC-173: Action Spoofing and CAPEC-416: Manipulate Human Behavior

Threat: An authorized user can be tricked into changing configurations or performing actions on behalf of an adversary, for example, installing outdated software with known vulnerabilities.

Common mitigations: Be aware of phishing attempts and only follow instructions from authorized sources. Validate the authenticity of software before installing.

#### CAPEC-94: Adversary in the Middle (AitM)

Threat: Communication channels and external interfaces are generally vulnerable to interception, alteration, and integrity and authentication violations, since they do not use secure protocols with mutual authentication. This includes the control panel and most fieldbuses, especially protocols using serial connections. An adversary with physical access to these external interfaces of the device can sniff traffic and spoof identities.

Common mitigations: Protect access to the device, both physically and over the network. Protect access to the environment/system. Monitor and intercept malicious network communication. Set up access control to restrict access over the network.

Use secure protocols where possible, use certificates, or tokens for authentication instead of passwords. Use packet inspection or other intrusion monitoring mechanisms on insecure networks and use network segmentation/isolation with strict control of data flows between networks and devices. For serial communications, ensure that connections are point-to-point and cabling is visible for easy inspection, or is physically secured. Set up logs to be sent to an external device, or regularly fetch logs from the device.

#### CAPEC-176: Configuration/Environment Manipulation and CAPEC-165: File Manipulation

Threat: Files or settings are altered, either locally in the device or in other connected devices that the device relies on. Files in EEPROM or flash memory have basic integrity checks, but are not protected against malicious alteration. Option boards have no protection against configuration changes. External backup files can be maliciously altered. Log files can be altered.

Common mitigations: Protect access to the device, both physically and over the network, to prevent malicious data or commands. Set up access control to prevent unauthorized configuration changes or restoring of malicious backup configurations. Set up logs to be sent to an external device, or regularly fetch logs from the device. Protect backup files and log files on external devices, for example, PCs, to ensure their integrity and authenticity.

#### CAPEC-116: Excavation

Threat: An adversary probes the device to solicit information that can be used for malicious purposes. If certain configuration values or production numbers are business sensitive, the adversary can read or infer these via side-channel attacks. Sensitive information can be disclosed on internal communication buses, on I/O connections, in log files, node status information, service lists, and configuration values. Side-channel attacks can measure temperature or volumes of coolant flows and infer production volumes.

<span id="page-59"></span>

Common mitigations: Protect access to the device, both physically and over the network. Protect access to the environment/system. Set up access control to restrict access to configuration values.

#### CAPEC-130: Excessive Allocation

Threat: The device is degraded or its availability is impacted by exhausting resources via crafted malicious inputs (as opposed to Denial of Service via flooding attacks).

Common mitigations: Protect access to the device, both physically and over the network. Protect access to the environment/system. Monitor and intercept malicious network communication that attempts to crash or cause unexpected behavior, especially on fieldbuses or other insecure protocols.

#### CAPEC-21: Exploitation of Trusted Identifiers

Threat: Shared login credentials are compromised. Network identities are spoofed. Most fieldbuses do not authenticate communications and are vulnerable to DNS/ARP/IP spoofing.

Common mitigations:

- Use unique login credentials for each device.

- Do not reuse passwords.

- Do not share passwords.

- Do not use passwords. Use credentials or other proofs of authentication that do not rely on shared secrets.

- Monitor and intercept malicious network communication.

#### CAPEC-22: Exploiting Trust in Client

Threat: An adversary exploits the implicit trust that the device has in an internal or external interface, trust in external devices, and so forth.

The device has a trust boundary for the physical hardware: Anything internal in the enclosure of the device is implicitly trusted. For example, internal buses, I/O connectors, hardware slots, RAM memory bus, flash storage memory bus, SD card interface, option boards, power boards, isolator boards, integrated AFE, fan controller boards, AuxBus boards, inrush boards.

Similarly, all internal API calls between software components are also trusted, as is all communication between software in different internal hardware components. For example, communication between the Control Board, Star Coupler Board, and Power Board. There is no authentication of signal sources.

Some external interfaces are also implicitly trusted, for example, I/O connectors, serial interfaces, most Ethernet-based fieldbus protocols that have no security features, and the control panel connector.

Common mitigations:

- Protect access to the device.

- Protect physically and over the network.

- Protect access to the environment/system.

- Monitor and intercept malicious network communication.

- Set up access control to restrict access over the network and via the control panel.

- Set up logs to be sent to an external device, or regularly fetch logs from the device.

#### CAPEC-554: Functionality Bypass and CAPEC-212: Functionality Misuse

Threat: An adversary bypasses functionality intended to protect the device, or uses a legitimate function to achieve a negative technical impact.

<span id="page-60"></span>

The device can have outdated software with known vulnerabilities, or can be downgraded to a version with known vulnerabilities. Outdated vulnerable software packages still have valid signatures, because they were valid when they were created. Invalid or manipulated backup files are restored.

Common mitigations:

- Set up access control to protect the software update function of the device from unauthorized use.

- Keep up to date on new software versions and bulletins for vulnerabilities found in existing devices.

- Implement processes for timely updates of devices when new software is released.

- Regularly audit devices to ensure that they are using the newest version of software.

#### CAPEC-624: Hardware Fault Injection and CAPEC-607: Obstruction and CAPEC-507: Physical Theft

Threat: Signals, events, or the environment are disrupted to cause faulty behavior in the device.

Fiber optic or I/O cables are intentionally connected to the wrong place.

The power grid, phase/voltage, or power supply is manipulated which causes the device to restart or fail.

Motor outputs are manipulated with an external device, or motor cables are tampered with.

Other devices cause disturbances on the connected network or power grid.

External cooling systems are manipulated to cause malfunctions.

The SD card physical slider is set to read-only, or the SD card is damaged to prevent logging. The SD card is full or invalid.

Flash memory is worn out by provoking repeated write operations that cause bad sectors or read errors. Necessary configurations or settings are deleted.

Denial of Service via resource depletion, flooding attacks, and so forth, on network interfaces.

The device can be stolen, or parts of it can be stolen that contain sensitive data or affect the availability of the system. The device is commonly in an enclosure or a cabinet, and some disassembly is required to remove hardware extension cards, the control panel, the control board, the SD card, and so forth.

External components may be stolen, such as cables and wires, which cause a denial of service until replaced. Common mitigations:

- Protect access to the device, both physically and over the network.

- Protect access to the environment/system.

- Monitor networks for intrusion and Denial of Service attacks.

- Set up logs to be sent to an external device, or regularly fetch logs from the device.

#### CAPEC-161: Infrastructure Manipulation

Threat: An adversary affects the flow of data between devices in the network. Devices are vulnerable to credential stuffing attacks or brute-force logins if weak or compromised passwords are used, or the network is unmonitored. Fieldbuses generally have no authentication or security features.

Common mitigations:

- Protect network access to the device.

- Protect access to the environment/system.

- Monitor the network for malicious activity.

- Enforce a policy that users make long passwords.

<span id="page-61"></span>

#### CAPEC-153: Input Data Manipulation

Threat: Lack of input validation of the format, structure, or composition of data leads to exploits. Applications can receive altered data from the network. Fieldbuses generally have no security features and altered, invalid, or malicious data from the network will be processed.

Common mitigations: .

- Monitor the network for malicious activity.

- Detect network intrusions.

- Use deep packet inspection to reject incorrectly formatted data on the network.

#### CAPEC-117: Interception

Threat: An adversary monitors data streams for information gathering purposes, but does not alter the contents of data. They can

eavesdrop in many places to disclose information about production volumes, for example, by monitoring harmonics, currents, or power consumption.

I/O signals, insecure fieldbuses, and other network communication are also vulnerable to eavesdropping.

Common mitigations:

- Protect networks that transmit sensitive data in plaintext, segregate, and monitor them.

- Protect against physical side-channel eavesdropping attacks by masking the relationship between inputs and outputs of production.

#### CAPEC-438: Modification During Manufacture

Threat: The Danfoss supply chain can be attacked. Malicious logic can be inserted by insiders or included via third-party software components. Malicious code can be added during the manufacturing process.

Common mitigations: Danfoss takes several precautions against supply chain attacks.

#### CAPEC-122: Privilege Abuse

Threat: Authorized personnel can access functions they were not supposed to. This allows an adversary to exploit incorrectly configured access control, or move laterally in a system. The control panel and PC tools allow full access by default.

There is no authentication or confidentiality on the physical interface of the control panel, an adversary with physical access can sniff credentials and spoof identities.

An authorized user may be able to gain access to the device file system and copy the Keystore that contains all secret material and trusted identities. This is uniquely encrypted to the device and cannot be altered without becoming invalid. But old copies of Keystores with known material captured from the same device may replace newer versions. This brings the security state of the device back to a previously known state.

Common mitigations:

- Set up access control to restrict access to functions and settings that are not necessary for users.

- Protect access to the device, both physically and over the network.

- Protect access to the environment/system.

- Monitor the network for malicious activity.

- Monitor log files regularly, set up log files to be sent to an external device.

- Keep the device up to date with the newest software versions.

<span id="page-62"></span>

#### CAPEC-233: Privilege Escalation

Threat: The device contains an engineering and debugging interface that is intended to be accessible only by authorized Danfoss personnel. The interface is protected by signed credentials that can only be issued by Danfoss. Once the credentials are used to activate the interface, there is no authentication or confidentiality on the network connection that uses the interface.

The debug interface performs no logging of actions. It has full access privileges to all settings and functions of the device, including functions that are not accessible to customers.

The credential-issuing signing servers are protected by unauthorized access and there is a controlled process for anyone to be issued a credential.

Common mitigations:

- Activating the debugging interface requires network access to the device.

- Protect access to the device, both physically and over the network.

- Protect access to the environment/system.

- Monitor and intercept malicious network communication.

- Set up access control to restrict access over the network.

<span id="page-63"></span>
