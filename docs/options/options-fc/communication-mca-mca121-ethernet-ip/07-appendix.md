# 7 Appendix

## 7.1 Supported CIP Objects

As in all implementations of CIP, EtherNet/IP shares the common object model. Objects are a common way of describing the specific application implemented in a device.

Data is structured in classes, instances, and attributes. A class is a group of objects with the same structure. These groups of objects within a class are called instances. Every instance provides the same data elements called attributes. Each class provides services to access data or to change the state of an object.

**Table 25: Instance Attributes - Class ID 0x01 Identity Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Vendor</td><td>Uint (97)</td><td>Danfoss Drives vendor code</td></tr>
<tr><td>2</td><td>Get</td><td>Device type</td><td>Uint (2)</td><td>Drive</td></tr>
<tr><td>3</td><td>Get</td><td>Product code</td><td>Uint</td><td>Value of parameter 12-34 CIP Product Code</td></tr>
<tr><td>4</td><td>Get</td><td>Revision</td><td>Struct</td><td>Value of parameter 12-33 CIP Revision</td></tr>
<tr><td>5</td><td>Get</td><td>Status</td><td>WORD</td><td>EIP status word (parameter 12-30 Warning Parameter)</td></tr>
<tr><td>6</td><td>Get</td><td>Serial number</td><td>UDINT</td><td>Serial number</td></tr>
<tr><td>7</td><td>Get</td><td>Product name</td><td>String</td><td>Value of parameter 15-40 FC Type</td></tr>
<tr><td>8</td><td>Get</td><td>State</td><td>Uint</td><td>0 = Non-existing<br>1 = Device self-testing<br>2 = Standby<br>3 = Operational<br>4 = Major recoverable fault<br>5 = Major unrecoverable fault 6–254 = Reserved<br>255 = Default for get attribute all</td></tr>
<tr><td>9</td><td>Get</td><td>Conf. consistency value</td><td>Uint</td><td>–</td></tr>
<tr><td>10</td><td>Get</td><td>Heartbeat interval</td><td>Uint</td><td>–</td></tr>
</table>
</div>

**Table 26: Instance Attributes - Class ID 0x04 Assembly Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Instance</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Size</strong></th><th><strong>Description</strong></th></tr>
<tr><td>20</td><td>Set</td><td>ODVA basic speed con-trol output</td><td>2 words</td><td>–</td></tr>
<tr><td>21</td><td>Set</td><td>ODVA extended speed control output</td><td>2 words</td><td>–</td></tr>
<tr><td>70</td><td>Get</td><td>ODVA basic speed con-trol input</td><td>2 words</td><td>–</td></tr>
<tr><td>71</td><td>Get</td><td>ODVA extended speed control input</td><td>2 words</td><td>–</td></tr>
<tr><td>100</td><td>Set</td><td>Danfoss basic control output</td><td>2 words</td><td>–</td></tr>
</table>
</div>

<span id="page-111"></span>

**Table 26: Instance Attributes - Class ID 0x04 Assembly Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Instance</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Size</strong></th><th><strong>Description</strong></th></tr>
<tr><td>101</td><td>Set</td><td>Danfoss extended con-trol output</td><td>4 words</td><td>–</td></tr>
<tr><td>103</td><td>Set</td><td>Danfoss extended con-trol output</td><td>10 words</td><td>–</td></tr>
<tr><td>150</td><td>Get</td><td>Danfoss basic control in-put</td><td>2 words</td><td>–</td></tr>
<tr><td>151</td><td>Get</td><td>Danfoss extended con-trol input</td><td>4 words</td><td>–</td></tr>
<tr><td>153</td><td>Get</td><td>Danfoss extended con-trol input</td><td>10 words</td><td>–</td></tr>
</table>
</div>

**Table 27: Instance Attributes - Class ID 0x06 Connection Manager**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attributes</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Open requests</td><td>Uint</td><td>Number of forward open re-quests received.</td></tr>
<tr><td>2</td><td>Get</td><td>Open format rejects</td><td>Uint</td><td>Number of forward open re-quests rejected due to bad for-mat.</td></tr>
<tr><td>3</td><td>Get</td><td>Open resource rejects</td><td>Uint</td><td>Number of forward open re-quests rejected due to lack of re-sources.</td></tr>
<tr><td>4</td><td>Get</td><td>Other open rejects</td><td>Uint</td><td>Number of forward open re-quests rejected due to other rea-sons.</td></tr>
<tr><td>5</td><td>Get</td><td>Close requests</td><td>Uint</td><td>Number of forward close re-quests received.</td></tr>
<tr><td>6</td><td>Get</td><td>Close format requests</td><td>Uint</td><td>Number of forward close re-quests rejected due to bad for-mat.</td></tr>
<tr><td>7</td><td>Get</td><td>Close other requests</td><td>Uint</td><td>Number of forward close re-quests rejected due to other rea-sons.</td></tr>
<tr><td>8</td><td>Get</td><td>Connection timeouts</td><td>Uint</td><td>Number of connection timeouts.</td></tr>
<tr><td>9</td><td>Get</td><td>Connection entry list</td><td>INT</td><td>Number of connection entries ConnOpenBits ARRAY of BOOL List of connection data.</td></tr>
</table>
</div>

**Table 28: Instance Attribute - Class ID 0x28 Motor Data Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Parameter</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Number of attrib-utes supported</td><td>USINT</td><td>–</td><td>7</td></tr>
<tr><td>2</td><td>Get</td><td>List of attributes supported</td><td>Array of USINT</td><td>–</td><td>3,6,7,8,9,12,15</td></tr>
</table>
</div>

<span id="page-112"></span>

**Table 28: Instance Attribute - Class ID 0x28 Motor Data Object -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Parameter</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Get/Set</td><td>Motor type</td><td>USINT</td><td>1-10 Motor Construction</td><td>3: PM sync. motor<br>7: Squirrel cage induction motor</td></tr>
<tr><td>6</td><td>Get/Set</td><td>Rated current</td><td>Uint</td><td>1-24 Motor Current</td><td>Unit: 100 mA</td></tr>
<tr><td>7</td><td>Get/Set</td><td>Rated voltage</td><td>Uint</td><td>1-22 Motor Voltage</td><td>Unit: V</td></tr>
<tr><td>8</td><td>Get/Set</td><td>Rated power</td><td>UDINT</td><td>1-20 Motor Power [kW]</td><td>Unit: W</td></tr>
<tr><td>9</td><td>Get/Set</td><td>Rated frequency</td><td>Uint</td><td>1-23 Motor Frequency</td><td>Unit: Hz</td></tr>
<tr><td>12</td><td>Get/Set</td><td>Pole count</td><td>Uint</td><td>1-39 Motor Poles</td><td>Number of poles in the mo-tor</td></tr>
<tr><td>15</td><td>Get/Set</td><td>Base speed</td><td>Uint</td><td>1-25 Nominal Motor Speed</td><td>Unit: RPM</td></tr>
</table>
</div>

NOTE: Class ID 0x28 is only available when [5] ODVA is selected in parameter 8-10 Control Word Profile.

**Table 29: Instance Attributes - Class ID 0x29 Control Supervisor Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attributes</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Number of attributes supported</td><td>USINT</td><td>12</td></tr>
<tr><td>2</td><td>Get</td><td>List of supported attrib-utes</td><td>Array of USINT</td><td>3,4,5,6,7,8,9,10,11,12,13,15</td></tr>
<tr><td>3</td><td>Get/Set</td><td>Run 1 (forward)</td><td>Boolean</td><td>Drive CTW bit 6=Run 1 XOR Run 2<br>Drive CTW bit 15=0</td></tr>
<tr><td>4</td><td>Get/Set</td><td>Run 2 (reverse)</td><td>Boolean</td><td>Drive CTW bit 6=Run 1 XOR Run 2<br>Drive CTW bit 15=1</td></tr>
<tr><td>5</td><td>Get/Set</td><td>Network control</td><td>Boolean</td><td>Parameter 12-32 Net Control value written from option</td></tr>
<tr><td>6</td><td>Get</td><td>State</td><td>USINT</td><td>The state of the CIP state ma-chine</td></tr>
<tr><td>7</td><td>Get</td><td>Running 1</td><td>Boolean</td><td>Run 1 AND bit 11 in drive STW</td></tr>
<tr><td>8</td><td>Get</td><td>Running 2</td><td>Boolean</td><td>Run 2 AND bit 11 in drive STW</td></tr>
<tr><td>9</td><td>Get</td><td>Ready</td><td>Boolean</td><td>STATE_ENABLED or STATE_STOPPING or STATE_FAULT_STOP from state machine</td></tr>
<tr><td>10</td><td>Get</td><td>Faulted</td><td>Boolean</td><td>Bit 3 in drive STW</td></tr>
<tr><td>11</td><td>Get</td><td>Warning</td><td>Boolean</td><td>Bit 7 in drive STW</td></tr>
<tr><td>12</td><td>Get/Set</td><td>Fault reset</td><td>Boolean</td><td>Bit 7 in drive CTW</td></tr>
</table>
</div>

<span id="page-113"></span>

**Table 29: Instance Attributes - Class ID 0x29 Control Supervisor Object -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attributes</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>13</td><td>Get</td><td>Fault code</td><td>Uint</td><td>Mapping of parameter 16-90 Alarm Word to CIP-specific fault codes.</td></tr>
<tr><td>15</td><td>Get</td><td>Control from net</td><td>Boolean</td><td>Parameter 12-31 Net Reference value written from option</td></tr>
</table>
</div>

NOTE: Class ID 0x29 is only available when [5] ODVA is selected in parameter 8-10 Control Word Profile.

**Table 30: Attribute 13 Fault Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>CIP malfunction code</strong></th><th><strong>Meaning</strong></th><th><strong>Drive code alarm word</strong></th><th><strong>CIP malfunction mean-ing</strong></th><th><strong>CIP classification</strong></th></tr>
<tr><td>0</td><td>No alarm</td><td>0000 0000</td><td>No fault</td><td>–</td></tr>
<tr><td>0</td><td>Unused</td><td>0000 0001</td><td>No fault</td><td>–</td></tr>
<tr><td>4210</td><td>Drive overtemperature</td><td>0000 0002</td><td>Excessive device temper-ature</td><td>MAR</td></tr>
<tr><td>2240</td><td>Ground fault</td><td>0000 0004</td><td>Short to ground</td><td>MAU</td></tr>
<tr><td>0</td><td>Unused</td><td>0000 0008</td><td>No fault</td><td>–</td></tr>
<tr><td>8100</td><td>Control word timeout</td><td>0000 0010</td><td>Communication</td><td>MIR</td></tr>
<tr><td>2310</td><td>Overcurrent</td><td>0000 0020</td><td>Continuous overcurrent</td><td>MAU</td></tr>
<tr><td>8302</td><td>Torque limit</td><td>0000 0040</td><td>Torque limiting</td><td>MAR</td></tr>
<tr><td>4310</td><td>Motor thermistor</td><td>0000 0080</td><td>Excess drive temperature</td><td>MAR</td></tr>
<tr><td>4310</td><td>Motor ETR overtempera-ture</td><td>0000 0100</td><td>Excess drive temperature</td><td>MAR</td></tr>
<tr><td>2311</td><td>Inverted overloaded</td><td>0000 0200</td><td>Current inside the device, No. 1</td><td>MAR</td></tr>
<tr><td>3220</td><td>DC-link undervoltage</td><td>0000 0400</td><td>Undervoltage inside the device</td><td>MAR</td></tr>
<tr><td>3210</td><td>DC-link overvoltage</td><td>0000 0800</td><td>Overvoltage inside the device</td><td>MAR</td></tr>
<tr><td>2130</td><td>Short circuiting</td><td>0000 1000</td><td>Short circuit</td><td>MAU</td></tr>
<tr><td>2213</td><td>Inrush fault</td><td>0000 2000</td><td>Overcurr. during start-up</td><td>MAR</td></tr>
<tr><td>3130</td><td>Mains phase loss</td><td>0000 4000</td><td>Phase failure</td><td>MAU</td></tr>
<tr><td>5210</td><td>AMT fail</td><td>0000 8000</td><td>Measurement circuit</td><td>MIR</td></tr>
<tr><td>1000</td><td>Live zero fault</td><td>0001 0000</td><td>General fault</td><td>MAR</td></tr>
<tr><td>6100</td><td>Internal fault</td><td>0002 0000</td><td>Internal software fault</td><td>MAU</td></tr>
<tr><td>7110</td><td>Brake resistor power limit</td><td>0004 0000</td><td>Brake chopper</td><td>MAU</td></tr>
<tr><td>3300</td><td>Motor phase U missing</td><td>0008 0000</td><td>Output voltage</td><td>MAU</td></tr>
<tr><td>3300</td><td>Motor phase V missing</td><td>0010 0000</td><td>Output voltage</td><td>MAU</td></tr>
<tr><td>3300</td><td>Motor phase W missing</td><td>0020 0000</td><td>Output voltage</td><td>MAU</td></tr>
</table>
</div>

<span id="page-114"></span>

**Table 30: Attribute 13 Fault Code -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>CIP malfunction code</strong></th><th><strong>Meaning</strong></th><th><strong>Drive code alarm word</strong></th><th><strong>CIP malfunction mean-ing</strong></th><th><strong>CIP classification</strong></th></tr>
<tr><td>8100</td><td>Fieldbus fault</td><td>0040 0000</td><td>Communication</td><td>MIR</td></tr>
<tr><td>5112</td><td>24 V supply fault</td><td>0080 0000</td><td>+24 V power supply</td><td>MAU</td></tr>
<tr><td>3100</td><td>Mains failure</td><td>0100 0000</td><td>Mains voltage</td><td>MAR</td></tr>
<tr><td>5110</td><td>1.8 V supply fault</td><td>0200 0000</td><td>Low-voltage power sup-ply</td><td>MAU</td></tr>
<tr><td>7110</td><td>Brake resist. short circ.</td><td>0400 0000</td><td>Brake chopper</td><td>MAR</td></tr>
<tr><td>7110</td><td>Brake chopper fault</td><td>0800 0000</td><td>Brake chopper</td><td>MAR</td></tr>
<tr><td>0</td><td>Unused</td><td>1000 0000</td><td>No fault</td><td>–</td></tr>
<tr><td>0</td><td>Unused</td><td>2000 0000</td><td>No fault</td><td>–</td></tr>
<tr><td>0</td><td>Unused</td><td>4000 0000</td><td>No fault</td><td>–</td></tr>
<tr><td>0</td><td>Unused</td><td>8000 0000</td><td>No fault</td><td>–</td></tr>
</table>
</div>

**Table 31: Services Supported**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Service code</strong></th><th><strong>Service name</strong></th><th><strong>Service description</strong></th></tr>
<tr><td>0Eh</td><td>Get_attribute_single</td><td>Returns contents of the specified attribute.</td></tr>
<tr><td>10h</td><td>Set_attribute_single</td><td>Sets the contents of the specified attribute.</td></tr>
<tr><td>05h</td><td>Reset</td><td>Resets the drive to its start-up state.</td></tr>
</table>
</div>

**Table 32: Instance Attributes - Class ID 0x2A AC/DC Drive Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Information</strong></th><th><strong>Data type</strong></th><th><strong>Content</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Number of attributes supported</td><td>USINT</td><td>12.</td></tr>
<tr><td>2</td><td>Get</td><td>List of attributes sup-ported</td><td>USINT</td><td>3,4,6,7,8,18,19,20,21,22,28,29.</td></tr>
<tr><td>3</td><td>Get</td><td>At reference</td><td>Boolean</td><td>Bit 8 of drive STW.</td></tr>
<tr><td>4</td><td>Get/Set</td><td>Network reference</td><td>Boolean</td><td>Value written to parameter 10-14 Net Reference.</td></tr>
<tr><td>6</td><td>Get/Set</td><td>Drive mode</td><td>USINT</td><td>Mapping of values from parame-ter 1-00 Configuration Mode.</td></tr>
<tr><td>7</td><td>Get</td><td>Actual speed</td><td>INT</td><td>See attribute 22.</td></tr>
<tr><td>8</td><td>Get/Set</td><td>Reference speed</td><td>INT</td><td>See attribute 22.</td></tr>
<tr><td>18</td><td>Get/Set</td><td>Acceleration time</td><td>Uint</td><td>Scaled with attribute 28 and writ-ten to parameter 3-41 Ramp 1 Ramp Up Time.</td></tr>
<tr><td>19</td><td>Get/Set</td><td>Deceleration time</td><td>Uint</td><td>Scaled with attribute 28 and writ-ten to parameter 3-42 Ramp 1 Ramp Down Time.</td></tr>
</table>
</div>

<span id="page-115"></span>

**Table 32: Instance Attributes - Class ID 0x2A AC/DC Drive Object -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Information</strong></th><th><strong>Data type</strong></th><th><strong>Content</strong></th></tr>
<tr><td>20</td><td>Get/Set</td><td>Low speed limit</td><td>Uint</td><td>Scaled with attribute 22 and writ-ten to parameter 4-11 Motor Speed High Limit [RPM].</td></tr>
<tr><td>21</td><td>Get/Set</td><td>High speed limit</td><td>Uint</td><td>Scaled with attribute 22 and writ-ten to parameter 4-13 Motor Speed Low Limit [RPM].</td></tr>
<tr><td>22</td><td>Get/Set</td><td>Speed scale</td><td>SINT</td><td>Forms the speed reference and main actual value for the drive to-gether with attributes 7 and 8.</td></tr>
<tr><td>28</td><td>Get/Set</td><td>Time scale</td><td>SINT</td><td>Scaling factor for all time attrib-utes.</td></tr>
<tr><td>29</td><td>Get</td><td>Ref from net</td><td>Boolean</td><td>Value of parameter 10-14 Net Reference.</td></tr>
</table>
</div>

NOTE: Class ID 0x2A is only available when [5] ODVA is selected in parameter 8-10 Control Word Profile.

**Table 33: Attribute 6 Drive Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value of attribute 6</strong></th><th><strong>ODVA text</strong></th><th><strong>Value of parameter</strong> 1-00 Configuration Mode</th><th><strong>Drive text</strong></th></tr>
<tr><td>0</td><td>Vendor specific</td><td>Remaining values not listed be-low.</td><td>N/A</td></tr>
<tr><td>1</td><td>Open-loop speed ctr.</td><td>0</td><td>Speed open loop</td></tr>
<tr><td>2</td><td>Closed-loop speed ctr.</td><td>1</td><td>Speed closed loop</td></tr>
<tr><td>3</td><td>Torque control</td><td>N/A</td><td>N/A</td></tr>
<tr><td>4</td><td>Process control</td><td>N/A</td><td>N/A</td></tr>
<tr><td>5</td><td>Position control</td><td>N/A</td><td>N/A</td></tr>
</table>
</div>

**Table 34: Instance Attributes - Class ID 0xF5 Interface Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description of attribute</strong></th><th><strong>Parameter</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Status</td><td>DWORD</td><td>Interface status</td><td>–</td></tr>
<tr><td>2</td><td>Get</td><td>Configuration capa-bility</td><td>DWORD</td><td>Interface capability flags</td><td>–</td></tr>
<tr><td>3</td><td>Get/Set</td><td>Configuration con-trol</td><td>DWORD</td><td>Interface control flags</td><td>–</td></tr>
<tr><td rowspan="3">4</td><td rowspan="3">Get</td><td>Physical link object</td><td>STRUCT of:</td><td>Path to physical link object</td><td>–</td></tr>
<tr><td>Path size</td><td>Uint</td><td>Size of path</td><td>–</td></tr>
<tr><td>Path</td><td>Padded EPATH</td><td>Logical segments identify-ing the physical link object</td><td>–</td></tr>
</table>
</div>

<span id="page-116"></span>

**Table 34: Instance Attributes - Class ID 0xF5 Interface Object -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description of attribute</strong></th><th><strong>Parameter</strong></th></tr>
<tr><td rowspan="7">5</td><td rowspan="7">Get/Set</td><td>Interface configura-tion</td><td>STRUCT of:</td><td>TCP/IP network interface configuration</td><td>–</td></tr>
<tr><td>IP address</td><td>UDINT</td><td>The device IP address</td><td>12-01 IP Address</td></tr>
<tr><td>Network mask</td><td>UDINT</td><td>The device network mask</td><td>12-02 Subnet Mask</td></tr>
<tr><td>Gateway address</td><td>UDINT</td><td>Default gateway address</td><td>12-03 Default Gateway</td></tr>
<tr><td>Name server</td><td>UDINT</td><td>Primary name server</td><td>12-06 Name Servers, index [0]</td></tr>
<tr><td>Name server 2</td><td>UDINT</td><td>Secondary name server</td><td>12-06 Name Servers, index [1]</td></tr>
<tr><td>Domain name</td><td>STRING</td><td>Default domain name</td><td>12-07 Domain Name</td></tr>
<tr><td>6</td><td>Get/Set</td><td>Host name</td><td>STRING</td><td>Host name</td><td>12-08 Host Name</td></tr>
<tr><td>7</td><td>Get</td><td>–</td><td>UDINT</td><td>Safety network</td><td>–</td></tr>
<tr><td>8</td><td>Get</td><td>–</td><td>UDINT</td><td>TTL value</td><td>–</td></tr>
<tr><td>9</td><td>Get</td><td>–</td><td>UDINT</td><td>Multicast configuration</td><td>–</td></tr>
<tr><td>10</td><td>Get/Set</td><td>–</td><td>BOOL</td><td>Select ACD</td><td>–</td></tr>
<tr><td>11</td><td>Get</td><td>–</td><td>USINT</td><td>Last conflict detected</td><td>–</td></tr>
<tr><td>12</td><td>Get</td><td>–</td><td>BOOL</td><td>EtherNet/IP quick connect</td><td>–</td></tr>
<tr><td>13</td><td>Get/Set</td><td>–</td><td>UINT</td><td>Encapsulation inactivity timeout</td><td>–</td></tr>
</table>
</div>

Three instances of the link object are implemented:

- Instances 1 and 2 relate to the physical ports 1 and 2 of the option.

- Instance 3 relates to the internal interface of the option, after the built-in switch.

**Table 35: Instance Attribute - Class ID 0xF6 Link Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description of attribute</strong></th><th><strong>Parameter</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Interface speed</td><td>UDINT</td><td>Interface speed in Mbps, that is, 0, 10, 100, 1000, and so on.</td><td>12-13 Link Speed</td></tr>
<tr><td>2</td><td>Get</td><td>Interface flags</td><td>DWORD</td><td>Interface status flags.</td><td>–</td></tr>
<tr><td>3</td><td>Get</td><td>Physical address</td><td>ARRAY of 6 USINTs</td><td>MAC layer address.</td><td>12-09 Physical Address</td></tr>
</table>
</div>

<span id="page-117"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description of attribute</strong></th><th><strong>Parameter</strong></th></tr>
<tr><td rowspan="12">4</td><td rowspan="12">Get</td><td>Interface counters</td><td>STRUCT of:</td><td>–</td><td>–</td></tr>
<tr><td>In octets</td><td>UDINT</td><td>Octets received on the in-terface.</td><td>12-98 Interface Counters, index [0]</td></tr>
<tr><td>In Ucast packets</td><td>UDINT</td><td>Unicast packets received on the interface.</td><td>12-98 Interface Counters, Index [1]</td></tr>
<tr><td>In NUcast packets</td><td>UDINT</td><td>Non-unicast packets re-ceived on the interface.</td><td>12-98 Interface Counters, Index [2]</td></tr>
<tr><td>In discards</td><td>UDINT</td><td>Inbound packets received on the interface but dis-carded.</td><td>12-98 Interface Counters, Index [3]</td></tr>
<tr><td>In errors</td><td>UDINT</td><td>Inbound packets that con-tain errors (does not in-clude In discards).</td><td>12-98 Interface Counters, Index [4]</td></tr>
<tr><td>In unknown protos</td><td>UDINT</td><td>Inbound packets with un-known protocol.</td><td>12-98 Interface Counters, Index [5]</td></tr>
<tr><td>Out octets</td><td>UDINT</td><td>Octets sent on the inter-face.</td><td>12-98 Interface Counters, Index [6]</td></tr>
<tr><td>Out Ucast packets</td><td>UDINT</td><td>Unicast packets sent on the interface.</td><td>12-98 Interface Counters, Index [7]</td></tr>
<tr><td>Out NUcast packets</td><td>UDINT</td><td>Non-unicast packets sent on the interface.</td><td>12-98 Interface Counters, Index [8]</td></tr>
<tr><td>Out discards</td><td>UDINT</td><td>Outbound packets dis-carded.</td><td>12-98 Interface Counters, Index [9]</td></tr>
<tr><td>Out errors</td><td>UDINT</td><td>Outbound packets that contain errors.</td><td>12-98 Interface Counters, Index [10]</td></tr>
</table>
</div>

<span id="page-118"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description of attribute</strong></th><th><strong>Parameter</strong></th></tr>
<tr><td rowspan="13">5</td><td rowspan="13">Get</td><td>Media counters</td><td>STRUCT:</td><td>Media-specific</td><td>–</td></tr>
<tr><td>Alignment errors</td><td>UDINT</td><td>Frames received that are not an integral number of octets in length.</td><td>12-99 Media Counters, index [0]</td></tr>
<tr><td>FCS errors</td><td>UDINT</td><td>Frames received that do not pass the FCS check.</td><td>12-99 Media Counters, index [1]</td></tr>
<tr><td>Single collision</td><td>UDINT</td><td>Successfully sent frames which experienced exactly 1 collision.</td><td>12-99 Media Counters, index [2]</td></tr>
<tr><td>Multiple collisions</td><td>UDINT</td><td>Successfully sent frames which experienced more than 1 collision.</td><td>12-99 Media Counters, index [3]</td></tr>
<tr><td>SQE test errors</td><td>UDINT</td><td>Number of times the SQE test error message is gener-ated.</td><td>12-99 Media Counters, index [4]</td></tr>
<tr><td>Deferred transmis-sions</td><td>UDINT</td><td>Frame for which the 1st transmission attempt is de-layed because the medium is busy.</td><td>12-99 Media Counters12-99 Media Counters, index [5]</td></tr>
<tr><td>Late collisions</td><td>UDINT</td><td>Number of times a colli-sion is detected later than 512 bit times into the trans-mission of a packet.</td><td>12-99 Media Counters, index [6]</td></tr>
<tr><td>Excessive collisions</td><td>UDINT</td><td>Frames for which transmis-sion fails due to excessive collisions.</td><td>12-99 Media Counters, index [7]</td></tr>
<tr><td>MAC transmit errors</td><td>UDINT</td><td>Frames for which transmis-sion fails due to an internal MAC sub layer transmit er-ror.</td><td>12-99 Media Counters, index [8]</td></tr>
<tr><td>Carrier sense errors</td><td>UDINT</td><td>Times that the carrier sense condition was lost or never asserted when attempting to send a frame.</td><td>12-99 Media Counters, index [9]</td></tr>
<tr><td>Frame too long</td><td>UDINT</td><td>Frames received that ex-ceed the maximum al-lowed frame.</td><td>12-99 Media Counters, index [10]</td></tr>
<tr><td>MAC receive errors</td><td>UDINT</td><td>Frame for which reception on an interface fails due to an internal MAC sub layer receive error.</td><td>12-99 Media Counters, index [11]</td></tr>
</table>
</div>

<span id="page-119"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description of attribute</strong></th><th><strong>Parameter</strong></th></tr>
<tr><td rowspan="3">6</td><td rowspan="3">Set</td><td>Interface control</td><td>STRUCT of:</td><td>Configuration for physical interface.</td><td>–</td></tr>
<tr><td>Control bits</td><td>WORD</td><td>Interface control bits.</td><td>–</td></tr>
<tr><td>Forced interface speed</td><td>Uint</td><td>Speed at which the inter-face shall be forced to op-erate speed in Mbps (10, 100, 1000, and so on).</td><td>–</td></tr>
<tr><td>7</td><td>Get</td><td>Interface type</td><td>SHORT_STRING</td><td>Human-readable identifica-tion.</td><td>–</td></tr>
<tr><td>8</td><td>Get</td><td>Interface state</td><td>USINT</td><td>Number of member in the link list.</td><td>–</td></tr>
<tr><td>9</td><td>Get</td><td>Admin state</td><td>ARRAY OF Uint</td><td>Link list between internal and all corresponding ex-ternal interfaces.</td><td>–</td></tr>
<tr><td>10</td><td>Get</td><td>Interface label</td><td>STRING</td><td>–</td><td>–</td></tr>
<tr><td>11</td><td>Get</td><td>Interface capability</td><td>UINT</td><td>–</td><td>–</td></tr>
</table>
</div>

**Table 36: Services Supported**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Service code</strong></th><th colspan="2"><strong>Supported</strong></th><th rowspan="2"><strong>Service name</strong></th><th rowspan="2"><strong>Description of service</strong></th></tr>
<tr><td><strong>Class</strong></td><td><strong>Instance</strong></td></tr>
<tr><td>01h</td><td>Yes</td><td>Yes</td><td>Get_attribute_all</td><td>Returns a predefined listing of the object attributes.</td></tr>
<tr><td>0Eh</td><td>Yes</td><td>Yes</td><td>Get_attribute_single</td><td>Returns the contents of the specified attribute.</td></tr>
<tr><td>10h</td><td>–</td><td>Yes</td><td>Set_attribute_single</td><td>Modifies a single attribute.</td></tr>
<tr><td>43h</td><td>–</td><td>Yes</td><td>Get_and_clear</td><td>Gets, then clears the specified attribute (interface counters or media counters).</td></tr>
</table>
</div>

**Table 37: Class Attribute - Class ID 0x0F Parameter Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description of attribute</strong></th><th><strong>Content</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Revision</td><td>Uint</td><td>Revision of object</td><td>01</td></tr>
<tr><td>2</td><td>Get</td><td>Maximum instance</td><td>Uint</td><td>Maximum instance number</td><td>Variable</td></tr>
<tr><td>3</td><td>Get</td><td>Number of instances</td><td>Uint</td><td>Number of instances</td><td>Variable</td></tr>
<tr><td>8</td><td>Get</td><td>Parameter class de-scriptor</td><td>WORD</td><td>Parameter description</td><td>0x03</td></tr>
<tr><td>9</td><td>Get</td><td>Configuration as-sembly instance</td><td>Uint</td><td>Instance number of the configuration assembly</td><td>0</td></tr>
<tr><td>10</td><td>Get/Set</td><td>Native language</td><td>USINT</td><td>Language ID for all charac-ter array accesses</td><td>Variable</td></tr>
</table>
</div>

<span id="page-120"></span>

**Table 38: Instance Attributes - Class ID 0x0F Parameter Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th><th><strong>Value</strong></th></tr>
<tr><td>1</td><td>Set/Get</td><td>Parameter value</td><td>Data type described in attribute 5</td><td>Actual value of parameter.</td><td>Value of parameter from drive.</td></tr>
<tr><td>2</td><td>Get</td><td>Link path size</td><td>USINT</td><td>Size of link path.</td><td>Variable.</td></tr>
<tr><td rowspan="3">3</td><td rowspan="3">Get</td><td>Link path</td><td>ARRAY:</td><td>CIP path of the origin of the parameter.</td><td>Variable.</td></tr>
<tr><td>Segment type/port</td><td>BYTE</td><td>–</td><td>–</td></tr>
<tr><td>Segment address</td><td>Path</td><td>–</td><td>–</td></tr>
<tr><td>4</td><td>Get</td><td>Descriptor</td><td>WORD</td><td>Description of parameter.</td><td>See standard.</td></tr>
<tr><td>5</td><td>Get</td><td>Data type</td><td>EPATH</td><td>Data type code.</td><td>–</td></tr>
<tr><td>6</td><td>Get</td><td>Data size</td><td>USINT</td><td>Number of bytes in para-meter value.</td><td>Variable.</td></tr>
<tr><td>7</td><td>Get</td><td>Parameter name string</td><td>SHORT STRING</td><td>Human-readable text string showing the parameter name.</td><td>Parameter attribute from the drive.</td></tr>
<tr><td>8</td><td>Get</td><td>Unit string</td><td>SHORT STRING</td><td>Human-readable text string showing the parameter unit.</td><td>Parameter attribute from the drive.</td></tr>
<tr><td>9</td><td>Get</td><td>Help string</td><td>SHORT STRING</td><td>Human-readable text string showing short online help.</td><td>Parameter attribute from the drive.</td></tr>
<tr><td>10</td><td>Get</td><td>Minimum value</td><td>Data type described in attribute 5</td><td>Generic minimum valid value.</td><td>Parameter attribute from the drive.</td></tr>
<tr><td>11</td><td>Get</td><td>Maximum value</td><td>Data type described in attribute 5</td><td>Generic maximum valid value.</td><td>Parameter attribute from the drive.</td></tr>
<tr><td>12</td><td>Get</td><td>Default value</td><td>Data type described in attribute 5</td><td>Default value of generic pa-rameter.</td><td>Parameter attribute from the drive.</td></tr>
<tr><td>13</td><td>Get</td><td>Scaling multiplier</td><td>Uint</td><td>Multiplier form scaling fac-tor.</td><td>1</td></tr>
<tr><td>14</td><td>Get</td><td>Scaling divisor</td><td>Uint</td><td>Divisor for scaling factor.</td><td>1</td></tr>
<tr><td>15</td><td>Get</td><td>Scaling base</td><td>Uint</td><td>Base for scaling formula.</td><td>0</td></tr>
<tr><td>16</td><td>Get</td><td>Scaling offset</td><td>INT</td><td>Offset for scaling formula.</td><td>0</td></tr>
<tr><td>17</td><td>Get</td><td>Multiplier link</td><td>Uint</td><td>Parameter instance of mul-tiplier source.</td><td>0</td></tr>
<tr><td>18</td><td>Get</td><td>Divisor link</td><td>Uint</td><td>Parameter instance of divi-sor source.</td><td>0</td></tr>
<tr><td>19</td><td>Get</td><td>Base link</td><td>Uint</td><td>Parameter instance of base source.</td><td>0</td></tr>
<tr><td>20</td><td>Get</td><td>Offset link</td><td>Uint</td><td>Parameter instance of off-set source.</td><td>0</td></tr>
<tr><td>21</td><td>Get</td><td>Decimal precision</td><td>USINT</td><td>Specifies the parameter value format.</td><td>Variable.</td></tr>
</table>
</div>

<span id="page-121"></span>

**Table 39: Services Supported**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Service code</strong></th><th colspan="2"><strong>Supported</strong></th><th rowspan="2"><strong>Service name</strong></th><th rowspan="2"><strong>Description of service</strong></th></tr>
<tr><td><strong>Class</strong></td><td><strong>Instance</strong></td></tr>
<tr><td>0Eh</td><td>Yes</td><td>Yes</td><td>Get_attribute_single</td><td>Returns contents of specified attribute.</td></tr>
<tr><td>01h</td><td>Yes</td><td>Yes</td><td>Get_attribute_all</td><td>Returns predefined listing of object attributes.</td></tr>
<tr><td>10h</td><td>No</td><td>Yes</td><td>Set_attriute_single</td><td>Modifies attribute.</td></tr>
<tr><td>4Bh</td><td>No</td><td>Yes</td><td>Get_Enum_string</td><td>Read enumerated string from the parameter in-stance.</td></tr>
</table>
</div>

**Table 40: Instance Attributes - Class ID 0x10 Parameter Group Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access rule</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th><th><strong>Contents</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Group name string</td><td>SHORT_STRIN G</td><td>Shows group name.</td><td>Name of group from the drive.</td></tr>
<tr><td>2</td><td>Get</td><td>Number of group members</td><td>Uint</td><td>Number of parameters in the group.</td><td>Value of n.</td></tr>
<tr><td>3</td><td>Get</td><td>First group parameter (000–099)</td><td>Uint</td><td>Instance number of para-meter object.</td><td>Variable.</td></tr>
<tr><td>4</td><td>Get</td><td>Second group parameter (100–199)</td><td>Uint</td><td>Instance number of para-meter object.</td><td>Variable.</td></tr>
<tr><td>...</td><td>Get</td><td>...</td><td>Uint</td><td>...</td><td>Variable.</td></tr>
<tr><td>n+2</td><td>Get</td><td>n<sup>th</sup> group parameter</td><td>Uint</td><td>Instance number of para-meter object.</td><td>Variable.</td></tr>
</table>
</div>

The CIP class ID 100–199 (0x64 to 0xC7) gives access to all parameters.

**Table 41: Class ID 0x64 to 0xC7 Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Class (decimal)</strong></th><th><strong>Parameter range</strong></th></tr>
<tr><td>100</td><td>0-01 to 0-99</td></tr>
<tr><td>101</td><td>1-00 to 1-99</td></tr>
<tr><td>102</td><td>2-00 to 2-99</td></tr>
<tr><td>103</td><td>3-00 to 3-99</td></tr>
<tr><td>104</td><td>4-00 to 4-99</td></tr>
<tr><td>105</td><td>5-00 to 5-99</td></tr>
<tr><td>106</td><td>6-00 to 6-99</td></tr>
<tr><td>107</td><td>7-00 to 7-99</td></tr>
<tr><td>108</td><td>8-00 to 8-99</td></tr>
<tr><td>109</td><td>9-00 to 9-99</td></tr>
<tr><td>110</td><td>10-00 to 10-99</td></tr>
<tr><td>111</td><td>11-00 to 11-99</td></tr>
<tr><td>...</td><td>...</td></tr>
<tr><td>199</td><td>99-00 to 99-99</td></tr>
</table>
</div>

<span id="page-122"></span>

The class instance and attribute act in the following way:

- 100 added to the parameter group = the value for the class.

- 100 added to the remaining parameter number = the value for the instance.

- 100 added to the array index of the parameter = the value for the attribute.

#### Examples:

- Parameter 0-01, index [0] = class 100, instance 101, attribute 100.

- Parameter 1-00, index [0] = class 101, instance 100, attribute 100.

- Parameter 2-59, index [0] = class 102, instance 159, attribute 100.

- Parameter 5-34, index [3] = class 105, instance 134, attribute 103.

- Parameter 6-54, index [9] = class 106, instance 154, attribute 109.

- Parameter 10-01, index [0] = class 110, instance 101, attribute 100.

All values are in decimal.

All parameters are accessed in the active setup (parameter 0-10 Active Set-up).

**Table 42: Services Supported**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Service code</strong></th><th colspan="2"><strong>Supported</strong></th><th rowspan="2"><strong>Service name</strong></th><th rowspan="2"><strong>Description of service</strong></th></tr>
<tr><td><strong>Class</strong></td><td><strong>Instance</strong></td></tr>
<tr><td>0Eh</td><td>Yes</td><td>Yes</td><td>Get_attribute_single</td><td>Returns content of the specified attribute.</td></tr>
<tr><td>10h</td><td>No</td><td>Yes</td><td>Set_attribute_single</td><td>Modifies attribute.</td></tr>
<tr><td>4Bh</td><td>No</td><td>Yes</td><td>Get_att_scattered</td><td>Returns specified parameter values.</td></tr>
<tr><td>4Ch</td><td>No</td><td>Yes</td><td>Set_att_scattered</td><td>Set specified parameter values.</td></tr>
</table>
</div>

## 7.2 Abbreviations

**Table 43: Definitions of Abbreviations**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>API</td><td>Actual packet interval</td></tr>
<tr><td>CC</td><td>Control card</td></tr>
<tr><td>CIP™</td><td>Common industrial protocol</td></tr>
<tr><td>COS</td><td>Change of state</td></tr>
<tr><td>CTW</td><td>Control word</td></tr>
<tr><td>DHCP</td><td>Dynamic host configuration protocol</td></tr>
<tr><td>EIP</td><td>EtherNet/IP</td></tr>
<tr><td>EMC</td><td>Electromagnetic compatibility</td></tr>
<tr><td>FC</td><td>Frequency converter</td></tr>
<tr><td>I/O</td><td>Input/output</td></tr>
<tr><td>IP</td><td>Internet protocol</td></tr>
<tr><td>LCP</td><td>Local control panel</td></tr>
<tr><td>LED</td><td>Light-emitting diode</td></tr>
<tr><td>LSB</td><td>Least significant bit</td></tr>
</table>
</div>

<span id="page-123"></span>

**Table 43: Definitions of Abbreviations -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>MAR</td><td>Major recoverable fault</td></tr>
<tr><td>MAU</td><td>Major unrecoverable fault</td></tr>
<tr><td>MAV</td><td>Main actual value (actual output)</td></tr>
<tr><td>MIR</td><td>Minor recoverable fault</td></tr>
<tr><td>MRV</td><td>Main reference value</td></tr>
<tr><td>MSB</td><td>Most significant bit</td></tr>
<tr><td>Msg</td><td>Message</td></tr>
<tr><td>N/A</td><td>Not applicable</td></tr>
<tr><td>ODVA</td><td>Open DeviceNet Vendors Association</td></tr>
<tr><td>PC</td><td>Personal computer</td></tr>
<tr><td>PLC</td><td>Programmable logic controller</td></tr>
<tr><td>PNU</td><td>Parameter numbre</td></tr>
<tr><td>REF</td><td>Reference (=MRV)</td></tr>
<tr><td>RTC</td><td>Real-time clock</td></tr>
<tr><td>STP</td><td>Spanning tree control</td></tr>
<tr><td>STW</td><td>Status word</td></tr>
</table>
</div>

## 7.3 Conventions

- Numbered lists indicate procedures.

- Bulleted and dashed lists indicate listings of other information where the order of the information is not relevant.

- Bolded text indicates important information and section headings.

- Italicized text indicates the following:

   - ¢ Cross-reference.

   - ¢ Link.

   - ¢ Footnote.

   - ¢ Alarms/warnings

- Bolded and italicized text indicates the following:

   - ¢ Parameter name.

   - ¢ Parameter option.

   - ¢ Parameter group name.

- All dimensions in drawings are in metric values (imperial values in brackets).

- An asterisk (*) indicates the default setting of a parameter.

<span id="page-124"></span>

<span id="page-125"></span>

<span id="page-126"></span>

![](_img/p0126-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
