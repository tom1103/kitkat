# 5 BACnet Objects

## 5.1 Overview

The following objects are supported in iC7 drives with BACnet:

- <u>5.2 Device Object</u>

- <u>5.3 Network Port Object</u>

- <u>5.4 Analog Input Object</u>

- <u>5.5 Analog Output Object</u>

- <u>5.6 Analog Value Object</u>

- <u>5.7 Binary Input Object</u>

- <u>5.8 Binary Output Object</u>

- <u>5.9 Binary Value Object</u>

- <u>5.10 Event Enrollment Object</u>

- <u>5.11 Notification Class Object</u>

- <u>5.12 Schedule Object</u>

- <u>5.13 Calendar Object</u>

- <u>5.14 Trend Log Object</u>

## 5.2 Device Object

The Device object provides information about the device and its capabilities available to other devices on the networks. Before a BACnet device starts control-related communication with another device, it needs to obtain some of the information presented by the Device object of the other device.

The values in Table 28 are provided for reference only and represent a drive with the HVACR application software. Actual values depend on the drive configuration and application software.

**Table 28: Device Object Properties**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>1</td><td>ObjectIdentifier</td><td>R</td><td>Object_Device:1</td><td>Not applicable</td></tr>
<tr><td>2</td><td>ObjectName</td><td>W</td><td>iC7-HVACR_1</td><td>1–50 characters<sup>(2)</sup></td></tr>
<tr><td>3</td><td>ObjectType</td><td>R</td><td>Object Device</td><td>Not applicable</td></tr>
<tr><td>4</td><td>Description</td><td>W</td><td>The HVACR application software equips the drive with control soft-ware focused on fan, pump, and compressor applications.</td><td>0–255 characters</td></tr>
<tr><td>5</td><td>VendorName</td><td>R</td><td>Danfoss Drives A/S</td><td>Not applicable</td></tr>
<tr><td>6</td><td>VendorIdentifier</td><td>R</td><td>190</td><td>Not applicable</td></tr>
<tr><td>7</td><td>ModelName</td><td>R</td><td>iC7-HVACR</td><td>Not applicable</td></tr>
<tr><td>8</td><td>FirmwareRevision</td><td>R</td><td>5.49.0</td><td>Varies based on software version.</td></tr>
<tr><td>9</td><td>AppSoftwareVersion</td><td>R</td><td>3.1.0</td><td>Varies based on software version.</td></tr>
<tr><td>10</td><td>ProtocolVersion</td><td>R</td><td>1</td><td>Not applicable</td></tr>
<tr><td>11</td><td>ProtocolRevision</td><td>R</td><td>24</td><td>Not applicable</td></tr>
</table>
</div>

<span id="page-38"></span>

**Table 28: Device Object Properties -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>12</td><td>ProtocolServicesSupported</td><td>R</td><td>See BACnet Services.</td><td>Not applicable</td></tr>
<tr><td>13</td><td>ProtocolObjectTypesSupported</td><td>R</td><td>See BACnet Objects.</td><td>Not applicable</td></tr>
<tr><td>14</td><td>ObjectList</td><td>R</td><td>See BACnet Objects.</td><td>Not applicable</td></tr>
<tr><td>15</td><td>MaxApduLengthAccepted</td><td>R</td><td>1476</td><td>Not applicable</td></tr>
<tr><td>16</td><td>SegmentationSupported</td><td>R</td><td>Segmented Both</td><td>Not applicable</td></tr>
<tr><td>17</td><td>MaxSegmentsAccepted</td><td>R</td><td>4</td><td>Not applicable</td></tr>
<tr><td>18</td><td>ApduSegmentTimeout</td><td>W</td><td>5000 ms</td><td>3.000–10.000</td></tr>
<tr><td>19</td><td>ApduTimeout</td><td>W</td><td>6000 ms</td><td>5000–65535</td></tr>
<tr><td>20</td><td>NumberOfApduRetries</td><td>W</td><td>3</td><td>1–255</td></tr>
<tr><td>21</td><td>DeviceAddressBinding</td><td>R</td><td>Detected device addresses</td><td>Not applicable</td></tr>
<tr><td>22</td><td>DatabaseRevision</td><td>R</td><td>0</td><td>Not applicable</td></tr>
<tr><td>23</td><td>SystemStatus</td><td>R</td><td>Operational</td><td>Operational or Non-operational</td></tr>
<tr><td>24</td><td>LocalDate</td><td>R</td><td>01/01/1990</td><td>Not applicable</td></tr>
<tr><td>25</td><td>LocalTime</td><td>R</td><td>00:00:00</td><td>Not applicable</td></tr>
<tr><td>26</td><td>DaylightSavingsStatus</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>27</td><td>UtcOffset</td><td>W</td><td>0 s</td><td>-1440...1440<sup>(3)</sup></td></tr>
<tr><td>28</td><td>LastRestartReason</td><td>R</td><td>Unknown</td><td>Not applicable</td></tr>
<tr><td>29</td><td>TimeOfDeviceRestart</td><td>R</td><td>01/01/1990<br>00:00:00</td><td>Not applicable</td></tr>
<tr><td>30</td><td>SerialNumber</td><td>R</td><td>Device serial number.</td><td>Not applicable</td></tr>
<tr><td>31</td><td>Location</td><td>W</td><td>Null</td><td>1–50 characters</td></tr>
<tr><td>32</td><td>Property List</td><td>R</td><td>Device Object Property List</td><td>Not applicable</td></tr>
</table>
</div>

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

_3) Only multiples of 15 are accepted._

## 5.3 Network Port Object

A BACnet network port object (NPO) represents a physical or logical network port on a BACnet device and provides access to its configuration and properties. It is used to manage communication settings for each port, including addressing, data rates, and other parameters specific to the network type.

The properties of NPO objects IP Address, BACnetIpUdpPort, and IpDhcpEnable are writable through the BACnet/IP client and MyDrive® Insight.

In MyDrive® Insight, it is possible to write parameters on the fly and the changes are updated instantly. However, modifying the properties through BACnet requires additional steps to activate the changes.

After a successful write to the NPO properties, the event sets the Changes_Pending property to TRUE. A value written to the property becomes effective when the device receives a Reinitialize Device service request with a reinitialized device state of ACTIVATE_CHANGES or WARMSTART.

l When NPO updates are done using the Activate Changes service.

<span id="page-39"></span>

- The NPO Reliability property only supports the value NO_FAULT_DETECTED.

- When executing a power cycle or the Discard changes service when the Changes_Pending property is TRUE, the changes are discarded.

- The Discard Changes operation is used to cancel configuration changes made in the network port object properties which have not yet been activated. When the operation is performed, all pending changes are discarded, and the device retains the previously active configuration. The Discard Changes operation does not affect configuration parameters that have already been activated. The operation is allowed only when the motor is stopped, and the drive is in the idle state.

**Table 29: Network Port Object Properties**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>1</td><td>StatusFlags</td><td>R</td><td>IN_ALARM – False<br>FAULT – False<br>OVERRIDDEN – False OUT_OF_SERVICE - False</td><td>Not applicable</td></tr>
<tr><td>2</td><td>Reliability</td><td>R</td><td>NoFaultDetected</td><td>Not applicable</td></tr>
<tr><td>3</td><td>NetworkType</td><td>R</td><td>Ipv4</td><td>Not applicable</td></tr>
<tr><td>4</td><td>OutOfService</td><td>W</td><td>FALSE</td><td>FALSE</td></tr>
<tr><td>5</td><td>ProtocolLevel</td><td>R</td><td>BACnet Application</td><td>Not applicable</td></tr>
<tr><td>6</td><td>ChangesPending</td><td>R</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>7</td><td>Description</td><td>W</td><td>Ethernet Port for BACnet commu-nication</td><td>0–255 characters</td></tr>
<tr><td>8</td><td>NetworkNumber</td><td>R</td><td>0</td><td>Not applicable</td></tr>
<tr><td>9</td><td>NetworkNumberQuality</td><td>R</td><td>Unknown</td><td>Not applicable</td></tr>
<tr><td>10</td><td>Command</td><td>W</td><td>Idle</td><td>DiscardChanges</td></tr>
<tr><td>11</td><td>MacAddress</td><td>R</td><td>Drive X1/X2 port IP in MAC format</td><td>Not applicable</td></tr>
<tr><td>12</td><td>ApduLength</td><td>R</td><td>1476</td><td>Not applicable</td></tr>
<tr><td>13</td><td>BACnetIpMode</td><td>W</td><td>Normal</td><td>Normal, BBMD, FD</td></tr>
<tr><td>14</td><td>BACnetIpUdpPort</td><td>W</td><td>47808</td><td>Two ranges:<br>• 47808–47823<br>• 49152–65535</td></tr>
<tr><td>15</td><td>IpAddress</td><td>W</td><td>00:00:00:00</td><td>IPv4 Range</td></tr>
<tr><td>16</td><td>IpSubnetMask</td><td>W</td><td>00:00:00:00</td><td>IpSubnetMask Range</td></tr>
<tr><td>17</td><td>IpDefaultGateway</td><td>W</td><td>00:00:00:00</td><td>Not applicable</td></tr>
<tr><td>18</td><td>IpDnsServer</td><td>W</td><td>00:00:00:00</td><td>Not applicable</td></tr>
<tr><td>19</td><td>IpDhcpServer</td><td>R</td><td>00:00:00:00</td><td>Not applicable</td></tr>
<tr><td>20</td><td>IpDhcpEnable</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>21</td><td>BbmdBroadcastDistributionTable</td><td>W</td><td>NULL</td><td>Not applicable</td></tr>
<tr><td>22</td><td>BbmdAcceptFdRegistrations</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>23</td><td>BbmdForeignDeviceTable</td><td>R</td><td>NULL</td><td>Not applicable</td></tr>
<tr><td>24</td><td>FdBbmdAddress</td><td>W</td><td>NULL</td><td>Not applicable</td></tr>
<tr><td>25</td><td>FdSubscriptionLifetime</td><td>W</td><td>0</td><td>Not applicable</td></tr>
</table>
</div>

<span id="page-40"></span>

**Table 29: Network Port Object Properties -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>26</td><td>IpDhcpLeaseTime</td><td>R</td><td>0</td><td>Not applicable</td></tr>
<tr><td>27</td><td>IpDhcpLeaseTimeRemaining</td><td>R</td><td>0</td><td>Not applicable</td></tr>
<tr><td>28</td><td>ObjectIdentifier</td><td>R</td><td>Network Port,1</td><td>Not applicable</td></tr>
<tr><td>29</td><td>ObjectName</td><td>W</td><td>Network Port Object</td><td>1–50 characters<sup>(2)</sup></td></tr>
<tr><td>30</td><td>ObjectType</td><td>R</td><td>NETWORK_PORT</td><td>Not applicable</td></tr>
<tr><td>31</td><td>PropertyList</td><td>R</td><td>Network Port Object Property List</td><td>Not applicable</td></tr>
</table>
</div>

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

## 5.4 Analog Input Object

**Table 30: Analog Input Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Cus-tom unit</strong><sup>(1)</sup></th><th><strong>Present value access</strong><sup>(</sup> 2)</th><th><strong>Para-meter num-ber</strong></th><th><strong>Index</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>AI:20</td><td>T33 Analog Input Value</td><td>V</td><td>Y</td><td>R</td><td>1611</td><td>9.3.4</td><td>Integrated I/O</td></tr>
<tr><td>AI:21</td><td>T34 Analog Input Value</td><td>V</td><td>Y</td><td>R</td><td>1612</td><td>9.3.5</td><td>Integrated I/O</td></tr>
<tr><td>AI:24</td><td>Integrated I/O T34 Temper-ature Input</td><td>°C</td><td>N</td><td>R</td><td>1616</td><td>9.3.6</td><td>Integrated I/O</td></tr>
<tr><td>AI:2010 08</td><td>OC7T0: Temperature Input T4</td><td>°C</td><td>N</td><td>R</td><td>4040</td><td>[201] 9.3.2</td><td>Temperature Measurement I/O</td></tr>
<tr><td>AI:2010 09</td><td>OC7T0: Temperature Input T8</td><td>°C</td><td>N</td><td>R</td><td>4041</td><td>[201] 9.3.3</td><td>Temperature Measurement I/O</td></tr>
<tr><td>AI:2010 10</td><td>OC7T0: Temperature Input T12</td><td>°C</td><td>N</td><td>R</td><td>4042</td><td>[201] 9.3.4</td><td>Temperature Measurement I/O</td></tr>
<tr><td>AI:2010 27</td><td>OC7T0: Temperature Input T16</td><td>°C</td><td>N</td><td>R</td><td>4043</td><td>[201] 9.3.5</td><td>Temperature Measurement I/O</td></tr>
<tr><td>AI:2010 28</td><td>OC7T0: Temperature Input T20</td><td>°C</td><td>N</td><td>R</td><td>4044</td><td>[201] 9.3.6</td><td>Temperature Measurement I/O</td></tr>
<tr><td>AI:2010 22</td><td>OC7C0: T2 Analog Input Value</td><td>V</td><td>Y</td><td>R</td><td>1620</td><td>[201] 9.3.3</td><td>General Purpose I/O</td></tr>
<tr><td>AI:2010 23</td><td>OC7C0: T3 Analog Input Value</td><td>V</td><td>Y</td><td>R</td><td>1621</td><td>[201] 9.3.4</td><td>General Purpose I/O</td></tr>
<tr><td>AI:2010 25</td><td>OC7C0: T2 Temperature Value</td><td>°C</td><td>N</td><td>R</td><td>4966</td><td>[201] 9.3.6</td><td>General Purpose I/O</td></tr>
<tr><td>AI:2010 26</td><td>OC7C0: T3 Temperature Value</td><td>°C</td><td>N</td><td>R</td><td>4967</td><td>[201] 9.3.7</td><td>General Purpose I/O</td></tr>
<tr><td>AI:2010 09</td><td>OC7T2: Temperature Input T8</td><td>°C</td><td>N</td><td>R</td><td>4041</td><td>[201] 9.3.7</td><td>Temperature Analog I/O</td></tr>
</table>
</div>

![](_img/p0040-09.png){width=701px}

<span id="page-41"></span>

iC7 Series BACnet/IP > Operating Guide > BACnet Objects

**Table 30: Analog Input Object Instances -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Cus-tom unit</strong><sup>(1)</sup></th><th><strong>Present value access</strong><sup>(</sup> 2)</th><th><strong>Para-meter num-ber</strong></th><th><strong>Index</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>AI:2010 10</td><td>OC7T2: Temperature Input T12</td><td>°C</td><td>N</td><td>R</td><td>4042</td><td>[201] 9.3.9</td><td>Temperature Analog I/O</td></tr>
<tr><td>AI:2010 29</td><td>OC7T2: Temperature Input T10</td><td>°C</td><td>N</td><td>R</td><td>8076</td><td>[201] 9.3.8</td><td>Temperature Analog I/O</td></tr>
<tr><td>AI:2010 30</td><td>OC7T2: T2 Analog Input Value</td><td>V</td><td>Y</td><td>R</td><td>1620</td><td>201[9.3.1]</td><td>Temperature Analog I/O</td></tr>
<tr><td>AI:2010 31</td><td>OC7T2: T4 Analog Input Value</td><td>V</td><td>Y</td><td>R</td><td>8055</td><td>[201] 9.3.2</td><td>Temperature Analog I/O</td></tr>
<tr><td>AI:2010 32</td><td>OC7T2: T6 Analog Input Value</td><td>V</td><td>Y</td><td>R</td><td>8056</td><td>[201] 9.3.3</td><td>Temperature Analog I/O</td></tr>
</table>
</div>

_1)_ • . _Y: Yes_

• . _N: No_

_2)_ • . _R: Read-only_

• . _W: Writable_

## 5.5 Analog Output Object

**Table 31: Analog Output Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Custom unit</strong><sup>(1)</sup></th><th><strong>Present value access</strong><sup>(2)</sup></th><th><strong>Para-meter number</strong></th><th><strong>Index</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>AO:0</td><td>Integrated I/O T31 Analog Output</td><td>%</td><td>N</td><td>C</td><td>1613</td><td>9.3.3</td><td>Integrated I/O</td></tr>
<tr><td>AO:2010 03</td><td>OC7C0: T4 Analog Output Value</td><td>–</td><td>N</td><td>C</td><td>1622</td><td>[201] 9.3.5</td><td>General Purpose I/O</td></tr>
<tr><td>AO:2010 04</td><td>OC7T2: T14 Analog Output Value</td><td>–</td><td>N</td><td>C</td><td>8067</td><td>[201] 9.3.4</td><td>Temperature Analog I/O</td></tr>
<tr><td>AO:2010 05</td><td>OC7T2: T16 Analog Output Value</td><td>–</td><td>N</td><td>C</td><td>8068</td><td>[201] 9.3.5</td><td>Temperature Analog I/O</td></tr>
<tr><td>AO:2010 06</td><td>OC7T2: T18 Analog Output Value</td><td>–</td><td>N</td><td>C</td><td>8073</td><td>[201] 9.3.6</td><td>Temperature Analog I/O</td></tr>
</table>
</div>

_1)_ • . _Y: Yes_

• . _N: No_

_2)_ • . _R: Read-only_

• . _W: Writable_

• . _C: Commandable through the BACnet priority array_

## 5.6 Analog Value Object

All analog value objects are available from the iC7 drive integrated control board.

<span id="page-42"></span>

**Table 32: Analog Value Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Custom unit</strong><sup>(1)</sup></th><th><strong>Present value access</strong><sup>(2)</sup></th><th><strong>Parameter number</strong></th><th><strong>Index</strong></th></tr>
<tr><td>AV:1</td><td>Fieldbus Speed Reference 1</td><td>%</td><td>N</td><td>C</td><td>1611</td><td>9.3.4</td></tr>
<tr><td>AV:3</td><td>Actual Motor Speed</td><td>%</td><td>N</td><td>R</td><td>1612</td><td>9.3.5</td></tr>
<tr><td>AV:5</td><td>Motor Current</td><td>A</td><td>N</td><td>R</td><td>1620</td><td>9.3.3</td></tr>
<tr><td>AV:6</td><td>Motor Shaft Power</td><td>kW</td><td>N</td><td>R</td><td>1621</td><td>9.3.4</td></tr>
<tr><td>AV:7</td><td>Fieldbus Process Reference</td><td>%</td><td>N</td><td>C</td><td>1616</td><td>9.3.6</td></tr>
<tr><td>AV:15</td><td>Motor Thermal Load (ETR)</td><td>%</td><td>N</td><td>R</td><td>2951</td><td>4.1.16</td></tr>
<tr><td>AV:16</td><td>Line-To-Line Voltage (RMS)</td><td>V</td><td>N</td><td>R</td><td>9040</td><td>1.1.2</td></tr>
<tr><td>AV:17</td><td>L1-L2 Line Voltage (RMS)</td><td>V</td><td>N</td><td>R</td><td>9048</td><td>1.1.3</td></tr>
<tr><td>AV:18</td><td>L2-L3 Line Voltage (RMS)</td><td>V</td><td>N</td><td>R</td><td>9049</td><td>1.1.4</td></tr>
<tr><td>AV:19</td><td>L3-L1 Line Voltage (RMS)</td><td>V</td><td>N</td><td>R</td><td>9050</td><td>1.1.5</td></tr>
<tr><td>AV:20</td><td>Control Unit On Time</td><td>h</td><td>N</td><td>R</td><td>2000</td><td>6.5.1</td></tr>
<tr><td>AV:21</td><td>Power Unit On Time</td><td>h</td><td>N</td><td>R</td><td>2001</td><td>6.5.2</td></tr>
<tr><td>AV:22</td><td>Active Running Hours</td><td>h</td><td>N</td><td>R</td><td>2009</td><td>6.5.9</td></tr>
<tr><td>AV:23</td><td>Energy Consumption</td><td>kWH</td><td>N</td><td>R</td><td>2002</td><td>6.5.3</td></tr>
<tr><td>AV:24</td><td>Motor Voltage</td><td>V</td><td>N</td><td>R</td><td>9005</td><td>4.1.6</td></tr>
<tr><td>AV:25</td><td>Output Frequency</td><td>Hz</td><td>N</td><td>R</td><td>9015</td><td>5.8.1.3</td></tr>
<tr><td>AV:26</td><td>Relative Motor Torque</td><td>%</td><td>N</td><td>R</td><td>1708</td><td>4.1.12</td></tr>
<tr><td>AV:27</td><td>DC-link Voltage</td><td>V</td><td>N</td><td>R</td><td>9044</td><td>2.1.3</td></tr>
<tr><td>AV:28</td><td>Heat Sink Temperature</td><td>°C</td><td>N</td><td>R</td><td>2950</td><td>2.1.15</td></tr>
<tr><td>AV:29</td><td>Drive Thermal Load</td><td>%</td><td>N</td><td>R</td><td>2.1.21</td><td>6547</td></tr>
<tr><td>AV:30</td><td>Multi Zone Reference 1</td><td>–</td><td>N</td><td>W</td><td>6383</td><td>5.10.8.1</td></tr>
<tr><td>AV:32</td><td>Feedback 1 Value</td><td>–</td><td>N</td><td>R</td><td>6080</td><td>5.10.1.6</td></tr>
<tr><td>AV:33</td><td>Wet Bulb Temperature</td><td>°C</td><td>N</td><td>R</td><td>6427</td><td>5.10.1.15</td></tr>
<tr><td>AV:34</td><td>Dew Point</td><td>°C</td><td>N</td><td>R</td><td>6431</td><td>5.10.1.16</td></tr>
<tr><td>AV:35</td><td>Multi Zone Reference 2</td><td>–</td><td>N</td><td>W</td><td>6384</td><td>5.10.8.2</td></tr>
<tr><td>AV:37</td><td>Feedback 2 Value</td><td>–</td><td>N</td><td>R</td><td>6085</td><td>5.10.1.7</td></tr>
<tr><td>AV:40</td><td>Multi Zone Reference 3</td><td>–</td><td>N</td><td>W</td><td>6285</td><td>5.10.8.3</td></tr>
<tr><td>AV:42</td><td>Feedback 3 Value</td><td>–</td><td>N</td><td>R</td><td>6104</td><td>5.10.1.8</td></tr>
<tr><td>AV:47</td><td>Control Unit Temperature</td><td>°C</td><td>N</td><td>R</td><td>2952</td><td>6.1.1.3</td></tr>
<tr><td>AV:49</td><td>Control Place Selection</td><td>–</td><td>N</td><td>W</td><td>114</td><td>5.5.2.1</td></tr>
<tr><td>AV:51</td><td>Last Fault Number</td><td>–</td><td>N</td><td>R</td><td>1610</td><td>6.1.1.1</td></tr>
<tr><td>AV:52</td><td>Process Controller Start Speed</td><td>Hz</td><td>N</td><td>W</td><td>6056</td><td>5.10.3.24</td></tr>
<tr><td>AV:53</td><td>On Reference Tolerance</td><td>%</td><td>N</td><td>W</td><td>6050</td><td>5.10.2.1</td></tr>
<tr><td>AV:54</td><td>Proportional Gain</td><td>–</td><td>N</td><td>W</td><td>6065</td><td>5.10.5.1</td></tr>
<tr><td>AV:55</td><td>Integral Time</td><td>s</td><td>N</td><td>W</td><td>6058</td><td>5.10.5.2</td></tr>
</table>
</div>

<span id="page-43"></span>

**Table 32: Analog Value Object Instances -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Custom unit</strong><sup>(1)</sup></th><th><strong>Present value access</strong><sup>(2)</sup></th><th><strong>Parameter number</strong></th><th><strong>Index</strong></th></tr>
<tr><td>AV:56</td><td>Derivative Time</td><td>s</td><td>N</td><td>W</td><td>6068</td><td>5.10.5.5</td></tr>
<tr><td>AV:57</td><td>Derivative Gain</td><td>–</td><td>N</td><td>W</td><td>6069</td><td>5.10.5.6</td></tr>
<tr><td>AV:59</td><td>Process Controller Output</td><td>–</td><td>N</td><td>R</td><td>6075</td><td>5.10.1.2</td></tr>
<tr><td>AV:61</td><td>Fault Status Word 1</td><td>–</td><td>N</td><td>R</td><td>6203</td><td>5.1.5</td></tr>
<tr><td>AV:66</td><td>Warning Status Word 1</td><td>–</td><td>N</td><td>R</td><td>6205</td><td>5.1.8</td></tr>
<tr><td>AV:70</td><td>Feedback Value</td><td>–</td><td>N</td><td>R</td><td>6090</td><td>5.10.1.4</td></tr>
<tr><td>AV:71</td><td>Converted Signal 1</td><td>m<sup>3</sup>/h</td><td>Y</td><td>R</td><td>6700</td><td>5.35.1.1</td></tr>
<tr><td>AV:76</td><td>Converted Signal 2</td><td>m<sup>3</sup>/h</td><td>Y</td><td>R</td><td>6701</td><td>5.35.1.2</td></tr>
<tr><td>AV:77</td><td>Converted Signal 3</td><td>m<sup>3</sup>/h</td><td>Y</td><td>R</td><td>6702</td><td>5.35.1.3</td></tr>
<tr><td>AV:153</td><td>MPC Status</td><td>–</td><td>N</td><td>R</td><td>5367</td><td>5.31.2.1.1</td></tr>
<tr><td>AV:154</td><td>Number of Fixed-Speed Pumps Running</td><td>–</td><td>N</td><td>R</td><td>5331</td><td>5.31.2.1.2</td></tr>
<tr><td>AV:155</td><td>Fixed-Speed Pump 1 Status</td><td>–</td><td>N</td><td>R</td><td>5340</td><td>5.31.2.1.3</td></tr>
<tr><td>AV:156</td><td>Fixed-Speed Pump 2 Status</td><td>–</td><td>N</td><td>R</td><td>5341</td><td>5.31.2.1.4</td></tr>
<tr><td>AV:157</td><td>Fixed-Speed Pump 3 Status</td><td>–</td><td>N</td><td>R</td><td>5342</td><td>5.31.2.1.5</td></tr>
<tr><td>AV:158</td><td>Fixed-Speed Pump 4 Status</td><td>–</td><td>N</td><td>R</td><td>5343</td><td>5.31.2.1.6</td></tr>
<tr><td>AV:159</td><td>Fixed-Speed Pump 5 Status</td><td>–</td><td>N</td><td>R</td><td>5344</td><td>5.31.2.1.7</td></tr>
<tr><td>AV:163</td><td>Fixed-Speed Pump 1 Running Hours</td><td>–</td><td>N</td><td>W</td><td>5350</td><td>5.31.2.1.8</td></tr>
<tr><td>AV:164</td><td>Fixed-Speed Pump 2 Running Hours</td><td>–</td><td>N</td><td>W</td><td>5351</td><td>5.31.2.1.9</td></tr>
<tr><td>AV:165</td><td>Fixed-Speed Pump 3 Running Hours</td><td>–</td><td>N</td><td>W</td><td>5352</td><td>5.31.2.1.10</td></tr>
<tr><td>AV:166</td><td>Fixed-Speed Pump 4 Running Hours</td><td>–</td><td>N</td><td>W</td><td>5353</td><td>5.31.2.1.11</td></tr>
<tr><td>AV:167</td><td>Fixed-Speed Pump 5 Running Hours</td><td>–</td><td>N</td><td>W</td><td>5354</td><td>5.31.2.1.12</td></tr>
<tr><td>AV:171</td><td>Fixed-Speed Pump 1 Number of Starts</td><td>–</td><td>N</td><td>R</td><td>5357</td><td>5.31.2.1.13</td></tr>
<tr><td>AV:172</td><td>Fixed-Speed Pump 2 Number of Starts</td><td>–</td><td>N</td><td>R</td><td>5358</td><td>5.31.2.1.14</td></tr>
<tr><td>AV:173</td><td>Fixed-Speed Pump 3 Number of Starts</td><td>–</td><td>N</td><td>R</td><td>5359</td><td>5.31.2.1.15</td></tr>
<tr><td>AV:174</td><td>Fixed-Speed Pump 4 Number of Starts</td><td>–</td><td>N</td><td>R</td><td>5360</td><td>5.31.2.1.16</td></tr>
<tr><td>AV:175</td><td>Fixed-Speed Pump 5 Number of Starts</td><td>–</td><td>N</td><td>R</td><td>5361</td><td>5.31.2.1.17</td></tr>
</table>
</div>

_1)_ • . _Y: Yes_

• . _N: No_

_2)_ • . _R: Read-only_

- . _W: Writable_

• . _C: Commandable through the BACnet priority array_

IMPORTANT: The properties Reliability, Fault High Limit, Fault Low Limit, and Reliability Evaluation Inhibit are available for analog value instances AV1, AV3, AV7, AV15, AV26, AV28, AV30, AV32, AV33, AV34, AV35, AV37, AV40, AV42, AV47, AV49, AV52, AV53, AV54, AV55, AV56, AV57, AV59, and AV70.

- The supported reliability values are NO_FAULT_DETECTED, UNDER_RANGE, and OVER_RANGE.

- The event state property always shows the value as Normal.

<span id="page-44"></span>

## 5.7 Binary Input Object

**Table 33: Binary Input Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Present value access</strong><sup>(1)</sup></th><th><strong>Parameter number</strong></th><th><strong>Index</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>BI:0</td><td>Integrated I/O T13 Digital Input</td><td>R</td><td>1614</td><td>9.3.1</td><td>Integrated I/O</td></tr>
<tr><td>BI:1</td><td>Integrated I/O T14 Digital Input</td><td>R</td><td>1614</td><td>9.3.1</td><td>Integrated I/O</td></tr>
<tr><td>BI:2</td><td>Integrated I/O T15 Digital Input</td><td>R</td><td>1614</td><td>9.3.1</td><td>Integrated I/O</td></tr>
<tr><td>BI:3</td><td>Integrated I/O T16 Digital Input</td><td>R</td><td>1614</td><td>9.3.1</td><td>Integrated I/O</td></tr>
<tr><td>BI:4</td><td>Integrated I/O T17 Digital Input</td><td>R</td><td>1614</td><td>9.3.1</td><td>Integrated I/O</td></tr>
<tr><td>BI:5</td><td>Integrated I/O T18 Digital Input</td><td>R</td><td>1614</td><td>9.3.1</td><td>Integrated I/O</td></tr>
<tr><td>BI:201007</td><td>OC7C0: T11 Digital Input</td><td>R</td><td>1614</td><td>[201] 9.3.1</td><td>General Purpose I/O</td></tr>
<tr><td>BI:201008</td><td>OC7C0: T12 Digital Input</td><td>R</td><td>1614</td><td>[201] 9.3.1</td><td>General Purpose I/O</td></tr>
<tr><td>BI:201009</td><td>OC7C0: T13 Digital Input</td><td>R</td><td>1614</td><td>[201] 9.3.1</td><td>General Purpose I/O</td></tr>
</table>
</div>

_1) R: Read-only_

## 5.8 Binary Output Object

**Table 34: Binary Output Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Present value access</strong><sup>(1)</sup></th><th><strong>Parameter number</strong></th><th><strong>Index</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>BO:0</td><td>Integrated I/O T15 Digital Output</td><td>C</td><td>1615</td><td>9.3.2</td><td>Integrated I/O</td></tr>
<tr><td>BO:1</td><td>Integrated I/O T16 Digital Output</td><td>C</td><td>1615</td><td>9.3.2</td><td>Integrated I/O</td></tr>
<tr><td>BO:4</td><td>Integrated I/O Relay T2</td><td>C</td><td>1615</td><td>[201] 9.3.2</td><td>Integrated I/O</td></tr>
<tr><td>BO:5</td><td>Integrated I/O Relay T5</td><td>C</td><td>1615</td><td>9.3.2 [201]</td><td>Integrated I/O</td></tr>
<tr><td>BO:201002</td><td>OC7C0: T7 Digital Output</td><td>C</td><td>1615</td><td>9.3.2 [201]</td><td>General Purpose I/O</td></tr>
<tr><td>BO:201003</td><td>OC7C0: T8 Digital Output</td><td>C</td><td>1615</td><td>9.3.2 [201]</td><td>General Purpose I/O</td></tr>
<tr><td>BO:201006</td><td>OC7R0: Relay Terminal 2</td><td>C</td><td>4909</td><td>9.3.1 [201]</td><td>Relay</td></tr>
<tr><td>BO:201007</td><td>OC7R0: Relay Terminal 5</td><td>C</td><td>4909</td><td>9.3.1 [201]</td><td>Relay</td></tr>
<tr><td>BO:201008</td><td>OC7R0: Relay Terminal 8</td><td>C</td><td>4909</td><td>9.3.1 [201]</td><td>Relay</td></tr>
</table>
</div>

_1) C: Commandable through BACnet priority array_

## 5.9 Binary Value Object

All Binary Value objects are available from the integrated control board of the drive.

**Table 35: Binary Value Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Present value access</strong><sup>(1)</sup></th><th><strong>Parameter number</strong></th><th><strong>Index</strong></th></tr>
<tr><td>BV:1</td><td>Fieldbus Start</td><td>C</td><td>1335</td><td>5.27.1.42</td></tr>
<tr><td>BV:3</td><td>Fault Acknowledge</td><td>C</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:5</td><td>Drive Ready Status</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
</table>
</div>

![](_img/p0044-13.png){width=701px}

<span id="page-45"></span>

**Table 35: Binary Value Object Instances -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Present value access</strong><sup>(1)</sup></th><th><strong>Parameter number</strong></th><th><strong>Index</strong></th></tr>
<tr><td>BV:6</td><td>Local/Remote Control</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:21</td><td>Warning Active</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:22</td><td>Active Faults</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:24</td><td>Coast</td><td>C</td><td>1335</td><td>5.27.1.42</td></tr>
<tr><td>BV:25</td><td>Fieldbus Reverse</td><td>W</td><td>1335</td><td>5.27.1.42</td></tr>
<tr><td>BV:31</td><td>On Reference</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:32</td><td>Fieldbus Control</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:33</td><td>Running</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:34</td><td>Ramp Select</td><td>C</td><td>1335</td><td>5.27.1.42</td></tr>
<tr><td>BV:41</td><td>Sleep Mode Status</td><td>R</td><td>–</td><td>–</td></tr>
<tr><td>BV:44</td><td>Drive Interlocked</td><td>R</td><td>–</td><td>–</td></tr>
<tr><td>BV:47</td><td>End of Curve Status</td><td>R</td><td>–</td><td>–</td></tr>
<tr><td>BV:49</td><td>No-Flow Status</td><td>R</td><td>–</td><td>–</td></tr>
<tr><td>BV:50</td><td>Dry-Run Status</td><td>R</td><td>–</td><td>–</td></tr>
<tr><td>BV:51</td><td>Fire Mode Activation</td><td>C</td><td>–</td><td>–</td></tr>
<tr><td>BV:52</td><td>Fire Mode Active</td><td>R</td><td>5.37.1.1</td><td>6810</td></tr>
<tr><td>BV:53</td><td>Fire Mode Was Active</td><td>R</td><td>-</td><td>-</td></tr>
<tr><td>BV:62</td><td>STW1 Bit 14</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:63</td><td>STW1 Bit 15</td><td>R</td><td>1307</td><td>5.27.1.50</td></tr>
<tr><td>BV:64</td><td>STW2 Bit 0</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:65</td><td>STW2 Bit 1</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:66</td><td>STW2 Bit 2</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:67</td><td>STW2 Bit 3</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:68</td><td>STW2 Bit 4</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:69</td><td>STW2 Bit 5</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:70</td><td>STW2 Bit 6</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:71</td><td>STW2 Bit 7</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:72</td><td>STW2 Bit 8</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:73</td><td>STW2 Bit 9</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:74</td><td>STW2 Bit 10</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:75</td><td>STW2 Bit 11</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:76</td><td>STW2 Bit 12</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:77</td><td>STW2 Bit 13</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:78</td><td>STW2 Bit 14</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:79</td><td>STW2 Bit 15</td><td>R</td><td>1344</td><td>5.27.1.90</td></tr>
<tr><td>BV:80</td><td>Control Word 1 Bit 12</td><td>W</td><td>1335</td><td>5.27.1.42</td></tr>
</table>
</div>

<span id="page-46"></span>

**Table 35: Binary Value Object Instances -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Present value access</strong><sup>(1)</sup></th><th><strong>Parameter number</strong></th><th><strong>Index</strong></th></tr>
<tr><td>BV:81</td><td>Control Word 1 Bit 13</td><td>W</td><td>1335</td><td>5.27.1.42</td></tr>
<tr><td>BV:82</td><td>Control Word 1 Bit 14</td><td>W</td><td>1335</td><td>5.27.1.42</td></tr>
<tr><td>BV:83</td><td>Control Word 1 Bit 15</td><td>W</td><td>1335</td><td>5.27.1.42</td></tr>
<tr><td>BV:84</td><td>Control Word 2 Bit 0</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:85</td><td>Control Word 2 Bit 1</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:86</td><td>Control Word 2 Bit 2</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:87</td><td>Control Word 2 Bit 3</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:88</td><td>Control Word 2 Bit 4</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:89</td><td>Control Word 2 Bit 5</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:90</td><td>Control Word 2 Bit 6</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:91</td><td>Control Word 2 Bit 7</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:92</td><td>Control Word 2 Bit 8</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:93</td><td>Control Word 2 Bit 9</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:94</td><td>Control Word 2 Bit 10</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:95</td><td>Control Word 2 Bit 11</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:96</td><td>Control Word 2 Bit 12</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:97</td><td>Control Word 2 Bit 13</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:98</td><td>Control Word 2 Bit 14</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
<tr><td>BV:99</td><td>Control Word 2 Bit 15</td><td>W</td><td>1347</td><td>5.27.1.89</td></tr>
</table>
</div>

_1)_ • . _R: Read-only_

• . _W: Writable_

• . _C: Commandable through BACnet priority array_

## 5.10 Event Enrollment Object

**Table 36: Event Enrollment Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object ID</strong></th><th><strong>Object name</strong></th></tr>
<tr><td>EE:0</td><td>Event Enrollment Object 0</td></tr>
<tr><td>EE:1</td><td>Event Enrollment Object 1</td></tr>
<tr><td>EE:2</td><td>Event Enrollment Object 2</td></tr>
<tr><td>EE:3</td><td>Event Enrollment Object 3</td></tr>
<tr><td>EE:4</td><td>Event Enrollment Object 4</td></tr>
<tr><td>EE:5</td><td>Event Enrollment Object 5</td></tr>
<tr><td>EE:6</td><td>Event Enrollment Object 6</td></tr>
<tr><td>EE:7</td><td>Event Enrollment Object 7</td></tr>
<tr><td>EE:8</td><td>Event Enrollment Object 8</td></tr>
<tr><td>EE:9</td><td>Event Enrollment Object 9</td></tr>
<tr><td>EE:10</td><td>Event Enrollment Object 10</td></tr>
</table>
</div>

<span id="page-47"></span>

**Table 36: Event Enrollment Object Instances -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object ID</strong></th><th><strong>Object name</strong></th></tr>
<tr><td>EE:11</td><td>Event Enrollment Object 11</td></tr>
<tr><td>EE:12</td><td>Event Enrollment Object 12</td></tr>
<tr><td>EE:13</td><td>Event Enrollment Object 13</td></tr>
</table>
</div>

## 5.11 Notification Class Object

**Table 37: Notification Class Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object ID</strong></th><th><strong>Object name</strong></th></tr>
<tr><td>NC:0</td><td>Notification Class Object 0</td></tr>
<tr><td>NC:1</td><td>Notification Class Object 1</td></tr>
<tr><td>NC:2</td><td>Notification Class Object 2</td></tr>
<tr><td>NC:3</td><td>Notification Class Object 3</td></tr>
<tr><td>NC:4</td><td>Notification Class Object 4</td></tr>
<tr><td>NC:5</td><td>Notification Class Object 5</td></tr>
<tr><td>NC:6</td><td>Notification Class Object 6</td></tr>
</table>
</div>

## 5.12 Schedule Object

**Table 38: Schedule Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object ID</strong></th><th><strong>Object name</strong></th></tr>
<tr><td>SO:0</td><td>Schedule Object 0</td></tr>
<tr><td>SO:1</td><td>Schedule Object 1</td></tr>
<tr><td>SO:2</td><td>Schedule Object 2</td></tr>
<tr><td>SO:3</td><td>Schedule Object 3</td></tr>
<tr><td>SO:4</td><td>Schedule Object 4</td></tr>
<tr><td>SO:5</td><td>Schedule Object 5</td></tr>
</table>
</div>

## 5.13 Calendar Object

**Table 39: Calendar Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object ID</strong></th><th><strong>Object name</strong></th></tr>
<tr><td>CO:0</td><td>Calendar Object 0</td></tr>
<tr><td>CO:1</td><td>Calendar Object 1</td></tr>
<tr><td>CO:2</td><td>Calendar Object 2</td></tr>
<tr><td>CO:3</td><td>Calendar Object 3</td></tr>
<tr><td>CO:4</td><td>Calendar Object 4</td></tr>
<tr><td>CO:5</td><td>Calendar Object 5</td></tr>
</table>
</div>

<span id="page-48"></span>

## 5.14 Trend Log Object

**Table 40: Trend Log Object Instances**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object ID</strong></th><th><strong>Object name</strong></th></tr>
<tr><td>TL:0</td><td>Trend Log Object 0</td></tr>
<tr><td>TL:1</td><td>Trend Log Object 1</td></tr>
<tr><td>TL:2</td><td>Trend Log Object 2</td></tr>
<tr><td>TL:3</td><td>Trend Log Object 3</td></tr>
<tr><td>TL:4</td><td>Trend Log Object 4</td></tr>
<tr><td>TL:5</td><td>Trend Log Object 5</td></tr>
<tr><td>TL:6</td><td>Trend Log Object 6</td></tr>
</table>
</div>

<span id="page-49"></span>
