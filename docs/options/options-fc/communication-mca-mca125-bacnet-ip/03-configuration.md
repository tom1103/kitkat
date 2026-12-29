# 3 Configuration

## 3.1 IP Settings

The VLT® BACnet/IP MCA 125 offers several ways of IP address assignment. All parameters related to IP assignment are in parameter group 12-** IP Settings and are as follows:

- Parameter 12-00 IP Address Assignment

- Parameter 12-01 IP Address

- Parameter 12-02 Subnet Mask

- Parameter 12-03 Default Gateway

- Parameter 12-04 DHCP Server

- Parameter 12-05 Lease Expires

- Parameter 12-06 Name Servers

- Parameter 12-07 Domain Name

- Parameter 12-08 Host Name

- Parameter 12-09 Physical Address

Setting up the drive with a manually assigned IP address

**Table 1: Parameter Settings for Manually Assigned IP Addresses**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Parameter 12-00 IP Address Assignment</td><td>[0] Manual</td></tr>
<tr><td>Parameter 12-01 IP Address</td><td>192.168.0.xxx<sup>(1)(1)</sup></td></tr>
<tr><td>Parameter 12-02 Subnet Mask</td><td>255.255.255.0<sup>(1)</sup></td></tr>
<tr><td>Parameter 12-03 Default Gateway</td><td>Optional</td></tr>
</table>
</div>

_1) Class C IP address example. Any valid IP address can be entered._

NOTE: A power cycle is required after setting the IP parameters manually.

Setting up the drive with automatically (BOOTP/DHCP) assigned IP address or via the hardware switches

The interface supports IP address assignment through DHCP, BOOTP, and manual configuration.

##### DHCP:

When a valid IP address is received from the DHCP server, the assigned IP parameters are stored in parameters 12-01 IP Address, 12-02 Subnet Mask, and 12-03 Default Gateway. All these parameters are saved in EEPROM and retained after power-off.

##### BOOTP:

When a valid IP address is received from the BOOTP server, the assigned IP parameters are stored in parameters 12-01 IP Address, 12-02 Subnet Mask, and 12-03 Default Gateway. All these parameters are saved in EEPROM and retained after power-off.

##### Manual configuration:

The IP address, subnet mask, and gateway can be configured manually via VLT® Motion Control Tool MCT 10 or LCP in parameters 12-01 IP Address, 12-02 Subnet Mask, and 12-03 Default Gateway. The manually set parameters are saved in EEPROM and retained after poweroff.

<span id="page-13"></span>

**Table 2: Parameter Settings for Automatically Assigned IP Addresses**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Parameter 12-00 IP Address Assignment</td><td>[0] Manual<br>[1] DHCP<br>[2] BOOTP<br>[3] Disable</td></tr>
<tr><td>Parameter 12-01 IP Address</td><td>If [1] DHCP or [2] BOOTP is selected in parameter 12-00 IP Address Assignment, the parameter is read-only.</td></tr>
<tr><td>Parameter 12-02 Subnet Mask</td><td>If [1] DHCP or [2] BOOTP is selected in parameter 12-00 IP Address Assignment, the parameter is read-only.</td></tr>
<tr><td>Parameter 12-03 Default Gateway</td><td>If [1] DHCP or [2] BOOTP is selected in parameter 12-00 IP Address Assignment, the parameter is read-only.</td></tr>
</table>
</div>

When assigning the IP address by DHCP/BOOTP server or hardware switches, the assigned IP address and subnet mask can be read out in parameter 12-01 IP Address and parameter 12-02 Subnet Mask. In parameter 12-04 DHCP Server, the IP address of the DHCP or BOOTP server found is shown.

For DHCP only: The remaining lease-time can be read out in parameter 12-05 Lease Expires.

Parameter 12-09 Physical Address reads out the MAC address of the option, which is also printed on the label of the option. If fixed leases are used with DHCP or BOOTP, the physical MAC address is linked with a fixed IP address.

NOTE: If no DHCP or BOOTP reply has been received after 4 attempts, for example, if the DHCP/BOOTP server has been powered off, the option returns to the last good-known IP address.

Parameter 12-03 Default Gateway is optional and only used in routed networks.

Optional parameters used with domain name server systems:

- Parameter 12-06 Name Servers

- Parameter 12-07 Domain Name

- Parameter 12-08 Host Name

If DHCP or BOOTP is selected as IP address assignment, these parameters are read-only.

## 3.2 Ethernet Link Parameters

The following parameters provide Ethernet link information:

- Parameter 12-10 Link Status

- Parameter 12-11 Link Duration

- Parameter 12-12 Auto Negotiation

- Parameter 12-13 Link Speed

- Parameter 12-14 Link Duplex

NOTE: The Ethernet link parameters are unique per port.

Parameter 12-10 Link Status and parameter 12-11 Link Duration show information on the link status per port. Parameter 12-10 Link Status shows [0] No Link or [1] Link according to the status of the present port.

Parameter 12-11 Link Duration shows the duration of the link on the present port. If the link is broken, the counter resets.

<span id="page-14"></span>

Parameter 12-12 Auto Negotiation is a feature that enables 2 connected Ethernet devices to select a common transmission parameter, such as speed and duplex mode. In this process, the connected devices first share their capabilities for these parameters and then select the fastest transmission mode that they both support. By default, this function is enabled. Incapability between the connected devices may lead to decreased communication performance. To avoid decreased performance, disable auto negotiation.

If parameter 12-12 Auto Negotiation is set to [0] Off, link speed and duplex mode can be configured manually in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

Parameter 12-13 Link Speed shows/sets the link speed per port. If no link is present, none is shown.

Parameter 12-14 Link Duplex shows/sets the duplex mode per port:

- Half duplex provides communication in both directions, but only in 1 direction at a time (not simultaneously).

- Full duplex allows communication in both directions, and unlike half duplex, it allows simultaneous communication in both directions.

## 3.3 IP Traffic

The use of Ethernet-based network for industrial automation purposes calls for careful and thorough network design. Especially the use of active network components like switches and routers requires detailed know-how about the behavior of IP traffic.

## 3.4 BACnet Settings

All BACnet-related parameters are available in parameter groups 8-7* BACnet and 12-7* BACnet.

Relevant parameters for parameter group 8-7* BACnet

- Parameter 8-70 BACnet Device Instance.

- Parameter 8-74 "I-AM" Service.

- Parameter 8-75 Initialization Password.

- Parameter 8-76 VFD Fault Code Mapping New.

- Parameter 8-77 Custom Object List.

The VLT® BACnet/IP MCA 125 shares these parameters with the built-in BACnet MS/TP interface. This means that if the BACnet MS/TP and the MCA 125 interfaces are connected at the same time, the settings affect both interfaces. It is not possible to assign a unique device instance to each interface. Therefore, the drive should only be connected to 1 network at a time for proper function of the BACnet.

Parameter 8-70 BACnet Device Instance sets the device instance of the drive. Each device connected to the BACnet network must have a unique device instance. If 2 devices have the same device instance, the BACnet network goes into failure mode. When the DIP switches on the MCA 125 are set to On or Off, the option uses the value set in parameter 8-70 BACnet Device Instance. In all other cases, the option uses the values set by the DIP switches as device instance. If BACnet MS/TP is enabled on the RS-485 port of the control card, the BACnet MS/TP protocol uses parameter 8-70 BACnet Device Instance. By doing so, the drive can have 2 device instances.

Parameter 8-74 "I-AM" Service sets the time interval for sending the "I-AM" telegram to the BACnet network. Select whether the device should send the "I-AM" message only at power-up, or continuously with an interval of approximately 1 minute.

In parameter 8-75 Initialization Password, enter the password needed for execution of drive reinitialization from BACnet. The default password is _admin_ .

If parameter 8-76 VFD Fault Code Mapping New is enabled, a new mapping method of the p-VFD fault codes according to the ASHRAE BACnet standard is used.

Parameter 8-77 Custom Object List is used for configuring custom analog value objects. Custom objects are drive parameters which have been made accessible over BACnet. Custom objects are configured by entering parameter number into parameter 8-77 Custom Object List. This is an array parameter with 30 indices. Each array index corresponds to 1 BACnet object. Both standard drive parameters and user-defined parameters (parameter group 19-**are supported. Custom objects may use drive parameters which data type is integer. Parameters with complex data types such as strings, dates, and other non-integer data types are not supported. Parameter 8-77 Custom Object List consists of 8 digits. The first 4 digits indicate the parameter number, and the last 4 digits indicate the array index. In cases

<span id="page-15"></span>

where an array index should not be indicated, enter 0000 in the first 4 digits followed by the parameter number in the last 4 digits. The user-defined objects are located in the analog value map of BACnet from address 0x66 to address 0x83. If an object is undefined (corresponding index in parameter 8-77 Custom Object List is 0), then it is either not visible in BACnet or it is named "Not Configured", and the object is out of service. An object's name is “parameter XXXX.YY NNNN” where XXXX is the parameter number, YY is the array index, and NNNN is the parameter name in the LCP. The array index is shown for array parameters only. Long names may be cut off from the end. The properties of an object are the same as parameter properties in the drive. This means that data type, scaling, unit, and so on are the same as in the drive. If a parameter is editable in the drive, it is also possible to change its value in BACnet.

##### Relevant parameters for parameter group 12-7* BACnet

- Parameter 12-70 BACnet Status.

- Parameter 12-71 BACnet Datalink.

- Parameter 12-72 BACnet UDP Port.

- Parameter 12-75 BBMD IP Address.

- Parameter 12-76 BBMD Port.

- Parameter 12-77 BBMD Reg. Interval.

- Parameter 12-78 Device ID Conflict.

- Parameter 12-79 Message Counter.

Parameter group 12-7* BACnet is only available if the drive has a BACnet/IP interface installed. Setting up this parameter group is only possible in the BACnet/IP MCA 125 interface. If the BACnet/IP has to run via IP network (UDP), this parameter group has a default setting which usually allows it to be omitted.

Parameter 12-70 BACnet Status shows the status of the BACnet/IP MCA 125 interface. For detailed information, see 6.2.4 <u>12-7* BACnet.</u>

Parameter 12-71 BACnet Datalink selects if the BACnet/IP MCA 125 interface uses the BACnet Ethernet, BACnet/IP, or all datalink layers. If all datalinks are selected, the BACnet/IP autodetects which BACnet layer to use.

Parameter 12-72 BACnet UDP Port sets the port number used for UDP connection. It is recommended to use a port number within the ranges of 47808–47826 and 49752–65535.

Parameter 12-75 BBMD IP Address sets the IP address of the remote BBMD management device. If set to 0.0.0.0, the foreign device function is disabled.

Parameter 12-76 BBMD Port set the port number in the BBMD management device that handles the broadcast messages.

Parameter 12-77 BBMD Reg. Interval sets the registration interval in seconds at which the drive re-registers itself in the remote BBMD managing device.

Parameter 12-78 Device ID Conflict Detection specifies the time interval in minutes where the MCA 125 sends a "Who has" with its own device instance. This detects if a device has been programmed to use the same device instance (faulty configuration). _Warning 34, Fieldbus Fault_ is issued until next detection.

Parameter 12-79 Message Counter contains an array of 6 indices. They can be used to verify that the BMS controller sends data to the drive. Table 3 explains the indices.

**Table 3: Index Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Total bus messages</td><td>Total number of received and sent messages</td></tr>
<tr><td>[1]</td><td>Received messages</td><td>Total number of received bus messages</td></tr>
<tr><td>[2]</td><td>Sent messages</td><td>Total number of sent messages</td></tr>
<tr><td>[3]</td><td>Error messages</td><td>Total number of error messages</td></tr>
</table>
</div>

<span id="page-16"></span>

**Table 3: Index Descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Retried messages</td><td>Total number of retried (timed out) messages</td></tr>
<tr><td>[5]</td><td>Control word timeout messages</td><td>Total number of control word timeout error messages on an object.</td></tr>
</table>
</div>

For information about the BACnet broadcast management device (BBMD), see 5.5 <u>Foreign Device.</u>

## 3.5 Network Monitoring

In control systems, it is of the highest priority that the controller and the network work correctly. The VLT® BACnet/IP MCA 125 is designed to monitor that controller and network are available to the system.

##### Typical faults detected by the MCA 125

- Power loss (controller or network components).

- Cable faults (broken cable).

- Malfunction of network components (partly).

- Controller program stopped execution.

For indication of fieldbus faults detected by the fieldbus option directly, the option can activate _warning 34, Fieldbus fault_ (W34). _Warning 34, Fieldbus fault_ is suppressed for 60 s after power-up to allow the controller to establish connection to the MCA 125.

For monitoring the communication to the controller, the drive has a timer which can be set to a value from 0.5–18.000 s (5 hrs). The timer starts the countdown when it receives a valid write command to 1 of the objects listed in Table 4.

**Table 4: Objects to Trigger Countdown**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object type</strong></th><th><strong>Short name</strong></th><th><strong>Object number</strong></th></tr>
<tr><td>Analog output</td><td>AO</td><td>All</td></tr>
<tr><td>Analog value</td><td>AV</td><td>1, 2, 31, 36, 41</td></tr>
<tr><td>Binary value</td><td>BV</td><td>1, 2, 25, 26, 27</td></tr>
<tr><td>Multistage value</td><td>MS</td><td>1</td></tr>
</table>
</div>

The controller has to re-trigger the timer within the time set in parameter 8-03 Control Timeout Time. If the controller fails to re-trigger the timer within the time frame, the drive issues _alarm 17, Ctrl.word TO_ , and executes 1 or more of the following commands:

- Sets the motor into a well-defined state, for example, parameter 8-04 Control Timeout Function[5] Stop and trip.

- Sets digital outputs to a well-defined state, for example, On, Off, No change.

- Sets analog outputs to a well-defined state, for example, 0–100%, No change.

By this, the drive reacts in a known way when communication faults occur. When communication is re-established, the function selected in parameter 8-05 End-of-Timeout Function defines how the drive acts when communication is restored.

**Table 5: Parameters for Monitoring Communication**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Name</strong></th><th><strong>Factory setup</strong></th><th><strong>Note</strong></th></tr>
<tr><td>8-03</td><td>Control Timeout Time</td><td>60.0 s</td><td>Application dependent.</td></tr>
<tr><td>8-04</td><td>Control Timeout Function</td><td>Off</td><td>Application dependent.</td></tr>
<tr><td>8-05</td><td>End-of-Timeout Function</td><td>Resume setup</td><td>If the setup changes in parameter 8-04 Control Timeout Function.</td></tr>
<tr><td>8-06</td><td>Reset Control Timeout</td><td>Do not reset</td><td>No BACnet access.</td></tr>
</table>
</div>

<span id="page-17"></span>

**Table 5: Parameters for Monitoring Communication -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Name</strong></th><th><strong>Factory setup</strong></th><th><strong>Note</strong></th></tr>
<tr><td>5-30</td><td>Terminal 27, D Output</td><td>No operation</td><td>Application dependent.</td></tr>
<tr><td>5-31</td><td>Terminal 29, D Output</td><td>No operation</td><td>Application dependent.</td></tr>
<tr><td>5-40</td><td>Function Relay 1 &amp; 2</td><td>Alarm; running</td><td>Application dependent.</td></tr>
<tr><td>6-51</td><td>Terminal 42 Output</td><td>No operation</td><td>Application dependent.</td></tr>
</table>
</div>

##### The monitoring feature

The monitoring feature works from the simple state machine as shown in <u>Figure 1.</u>

![](_img/p0017-05.png){width=684px}

**Figure 1: Simple State Machine**

Parameter 8-03 Control Timeout Timedefines the maximum time frame between writing to the present value of 1 of the objects that keeps _alarm 17, Ctrl.word TO_ suppressed. The value set in parameter 8-03 Control Timeout Time should not exceed the time frame which the application tolerates without failing or leading to faults. It has been proven that sending 3 write commands within the time set in parameter 8-03 Control Timeout Time gives a stable system. In noisy environments, the numbers can be set higher, but as a 1st step, improve the installation.

##### Example

A cooling tower can accept loss of communication for up to 3 minutes. Parameter 8-03 Control Timeout Time is therefore set to 180 s. The controller is programmed to send a write command every 60 s and allows 2 commands to be lost before issuing _alarm 17, Ctrl.word TO_ . When the fault occurs, the drive is set to [4] Max. speed in parameter 8-04 Control Timeout Function. This setting generates maximum cooling, which is the best action for the application. The default value of parameter 8-05 End-of-Timeout Function is [1] Resume setup, since no setup change is selected in parameter 8-04 Control Timeout Function.

<span id="page-18"></span>
