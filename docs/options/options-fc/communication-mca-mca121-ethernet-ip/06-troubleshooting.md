# 6 Troubleshooting

## 6.1 LED Status

The EtherNet/IP interface has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the EtherNet/IP interface, see Table 16.

**Table 16: LED Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Description</strong></th></tr>
<tr><td>MS</td><td>Module status, reflects the activity on the EtherNet/IP stack.</td></tr>
<tr><td>NS1</td><td>Network status 1, reflects the activity on port 1.</td></tr>
<tr><td>NS2</td><td>Network status 2, reflects the activity on port 2.</td></tr>
</table>
</div>

![](_img/p0102-06.png){width=682px}

**Figure 20: Overview of the EtherNet/IP Module**

**Table 17: MS: Module Status**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Standby</td><td></td><td>Flashing green</td><td>The device needs commission-ing.</td></tr>
<tr><td>Device operational</td><td></td><td>Solid green</td><td>The device is operational.</td></tr>
<tr><td>Major recoverable fault</td><td></td><td>Flashing red</td><td>The device has detected a re-coverable fault (MAR).</td></tr>
<tr><td>Major unrecoverable fault</td><td></td><td>Solid red</td><td>The device has detected an un-recoverable fault (MAU).</td></tr>
<tr><td rowspan="2">Self-test</td><td></td><td rowspan="2">Flashing red/green</td><td rowspan="2">The EIP option is in self-test mode.</td></tr>
<tr><td></td></tr>
</table>
</div>

<span id="page-103"></span>

**Table 18: NS1 + NS2: Network Status (1 per Port)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>No connections</td><td></td><td>Flashing green</td><td>There are no established CIP connections to the device.</td></tr>
<tr><td>Connected</td><td></td><td>Solid green</td><td>There is at least 1 established CIP connection to the device.</td></tr>
<tr><td>Connection timeout</td><td></td><td>Flashing red</td><td>1 or more CIP connections have timed out.</td></tr>
<tr><td>Duplicate IP</td><td></td><td>Solid red</td><td>The IP address assigned to the device is already in use.</td></tr>
<tr><td rowspan="2">Self-test</td><td></td><td rowspan="2">Flashing red/green</td><td rowspan="2">The EIP option is in self-test mode.</td></tr>
<tr><td></td></tr>
</table>
</div>

## 6.2 No Communication with the Drive

If there is no communication with the drive, proceed with the following checks:

### Check the link status

If CIP connection is not established, the status of the Ethernet link cannot be directly identified using the LEDs. Verify presence of the link in parameter 12-10 Link Status.

Verify that the link is steadily present in parameter 12-11 Link Duration. The parameter shows the duration of the present link and is preset to 00:00:00:00 when the link is broken.

### Check the cabling

In rare cases of cabling misconfiguration, the option may show the presence of a link even if no communication is running. Exchange the cable if in doubt.

### Check the IP address

Verify that the option has a valid IP address in parameter 12-01 IP Address. If the option has identified a duplicate IP address, the NS LEDs are solid red. If the option is set up for BOOTP or DHCP, verify that a BOOTP or DHCP server is connected in parameter 12-04 DHCP Server. If no server is connected, the parameter shows 000.000.000.000.

## 6.3 Warnings and Alarms

NOTE: Refer to the drive-specific operating guide for an overview of warning and alarm types, and for the full list of warnings and alarms.

Alarm words and warning words are shown in the display in hex format. When there is more than 1 warning or alarm, the sum of all warnings and alarms is shown. Warning words and alarm words are shown in parameter 16-90 Alarm Word to parameter 16-99 Ext. Status Word 3 and in parameter 18-67 Alarm Word 4 to parameter 18-68 Warning Word 4.

**Table 19: Parameter 16-90 Alarm Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-90 Alarm Word)</strong></th><th><strong>CIP classification</strong></th></tr>
<tr><td>00000001</td><td>Brake check</td><td>–</td></tr>
<tr><td>00000002</td><td>Power card overtemperature</td><td>MAR</td></tr>
<tr><td>00000004</td><td>Ground fault</td><td>MAU</td></tr>
</table>
</div>

<span id="page-104"></span>

**Table 19: Parameter 16-90 Alarm Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-90 Alarm Word)</strong></th><th><strong>CIP classification</strong></th></tr>
<tr><td>00000008</td><td>Control card overtemperature</td><td>–</td></tr>
<tr><td>00000010</td><td>Control word timeout</td><td>MAR</td></tr>
<tr><td>00000020</td><td>Torque limit</td><td>MAU</td></tr>
<tr><td>00000040</td><td>Overcurrent</td><td>MAR</td></tr>
<tr><td>00000080</td><td>Motor thermistor overtemperature</td><td>MAR</td></tr>
<tr><td>00000100</td><td>Motor ETR overtemperature</td><td>MAR</td></tr>
<tr><td>00000200</td><td>Inverter overloaded</td><td>MAR</td></tr>
<tr><td>00000400</td><td>DC-link undervoltage</td><td>MAR</td></tr>
<tr><td>00000800</td><td>DC-link overvoltage</td><td>MAR</td></tr>
<tr><td>00001000</td><td>Short circuit</td><td>MAU</td></tr>
<tr><td>00002000</td><td>Inrush fault</td><td>MAR</td></tr>
<tr><td>00004000</td><td>Mains phase loss</td><td>MAU</td></tr>
<tr><td>00008000</td><td>AMA not OK</td><td>MAR</td></tr>
<tr><td>00010000</td><td>Live zero error</td><td>MAR</td></tr>
<tr><td>00020000</td><td>Internal fault</td><td>MAU</td></tr>
<tr><td>00040000</td><td>Brake overload</td><td>MAU</td></tr>
<tr><td>00080000</td><td>Motor phase U is missing</td><td>MAU</td></tr>
<tr><td>00100000</td><td>Motor phase V is missing</td><td>MAU</td></tr>
<tr><td>00200000</td><td>Motor phase W is missing</td><td>MAU</td></tr>
<tr><td>00400000</td><td>Fieldbus fault</td><td>MAR</td></tr>
<tr><td>00800000</td><td>24 V supply fault</td><td>MAU</td></tr>
<tr><td>01000000</td><td>Mains failure</td><td>MAR</td></tr>
<tr><td>02000000</td><td>1.8 V supply fault</td><td>MAU</td></tr>
<tr><td>04000000</td><td>Brake resistor short circuit</td><td>MAR</td></tr>
<tr><td>08000000</td><td>Brake chopper fault</td><td>MAR</td></tr>
<tr><td>10000000</td><td>Option change</td><td>–</td></tr>
<tr><td>20000000</td><td>Drive initialized</td><td>–</td></tr>
<tr><td>40000000</td><td>Safe stop</td><td>MAR</td></tr>
<tr><td>80000000</td><td>Mech. brake low</td><td>–</td></tr>
</table>
</div>

**Table 20: Parameter 16-91 Alarm Word 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-91 Alarm Word 2)</strong></th></tr>
<tr><td>00000001</td><td>Service trip, read/write</td></tr>
<tr><td>00000002</td><td>Gate drive voltage fault</td></tr>
<tr><td>00000004</td><td>Service trip, type code/spare part</td></tr>
<tr><td>00000008</td><td>Service trip (reserved)</td></tr>
</table>
</div>

<span id="page-105"></span>

**Table 20: Parameter 16-91 Alarm Word 2 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-91 Alarm Word 2)</strong></th></tr>
<tr><td>00000010</td><td>Service trip (reserved)</td></tr>
<tr><td>00000020</td><td>No flow</td></tr>
<tr><td>00000040</td><td>Dry pump</td></tr>
<tr><td>00000080</td><td>End-of-curve</td></tr>
<tr><td>00000100</td><td>Broken belt</td></tr>
<tr><td>00000200</td><td>Discharge high</td></tr>
<tr><td>00000400</td><td>Start failed</td></tr>
<tr><td>00000800</td><td>Speed limit</td></tr>
<tr><td>00001000</td><td>External interlock</td></tr>
<tr><td>00002000</td><td>Illegal option combi.</td></tr>
<tr><td>00004000</td><td>No safety option</td></tr>
<tr><td>00008000</td><td>Flow/pressure infor missing</td></tr>
<tr><td>00010000</td><td>Earth fault DESAT/Hoist mech. brake</td></tr>
<tr><td>00020000</td><td>KTY error</td></tr>
<tr><td>00040000</td><td>Fans error</td></tr>
<tr><td>00080000</td><td>ECB error</td></tr>
<tr><td>00100000</td><td>Option detection</td></tr>
<tr><td>00200000</td><td>Option fault</td></tr>
<tr><td>00400000</td><td>Locked rotor</td></tr>
<tr><td>00800000</td><td>Position ctrl. fault</td></tr>
<tr><td>01000000</td><td>Tension limit/Overspeed</td></tr>
<tr><td>02000000</td><td>Current limit</td></tr>
<tr><td>04000000</td><td>Motor not at standstill</td></tr>
<tr><td>08000000</td><td>AIC fault</td></tr>
<tr><td>10000000</td><td>Feedback fault</td></tr>
<tr><td>20000000</td><td>Feedback error/monitor, locked rotor</td></tr>
<tr><td>40000000</td><td>PTC thermistor</td></tr>
<tr><td>80000000</td><td>Dangerous failure</td></tr>
</table>
</div>

**Table 21: Parameter 16-92 Warning Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-92 Warning Word)</strong></th></tr>
<tr><td>00000001</td><td>Brake check</td></tr>
<tr><td>00000002</td><td>Power card overtemperature</td></tr>
<tr><td>00000004</td><td>Ground fault</td></tr>
<tr><td>00000008</td><td>Control card overtemperature</td></tr>
<tr><td>00000010</td><td>Control word timeout</td></tr>
<tr><td>00000020</td><td>Overcurrent</td></tr>
</table>
</div>

<span id="page-106"></span>

**Table 21: Parameter 16-92 Warning Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-92 Warning Word)</strong></th></tr>
<tr><td>00000040</td><td>Torque limit</td></tr>
<tr><td>00000080</td><td>Motor thermistor overtemperature</td></tr>
<tr><td>00000100</td><td>Motor ETR overtemperature</td></tr>
<tr><td>00000200</td><td>Inverter overloaded</td></tr>
<tr><td>00000400</td><td>DC-link undervoltage</td></tr>
<tr><td>00000800</td><td>DC-link overvoltage</td></tr>
<tr><td>00001000</td><td>DC-link voltage low</td></tr>
<tr><td>00002000</td><td>DC-link voltage high</td></tr>
<tr><td>00004000</td><td>Mains phase loss</td></tr>
<tr><td>00008000</td><td>No motor</td></tr>
<tr><td>00010000</td><td>Live zero error</td></tr>
<tr><td>00020000</td><td>10 V low</td></tr>
<tr><td>00040000</td><td>Brake resistor power limit</td></tr>
<tr><td>00080000</td><td>Brake resistor short circuit</td></tr>
<tr><td>00100000</td><td>Brake chopper fault</td></tr>
<tr><td>00200000</td><td>Speed limit</td></tr>
<tr><td>00400000</td><td>Fieldbus communication fault</td></tr>
<tr><td>00800000</td><td>24 V supply fault</td></tr>
<tr><td>01000000</td><td>Mains failure</td></tr>
<tr><td>02000000</td><td>Current limit</td></tr>
<tr><td>04000000</td><td>Low temperature</td></tr>
<tr><td>08000000</td><td>Voltage limit</td></tr>
<tr><td>10000000</td><td>Encoder loss</td></tr>
<tr><td>20000000</td><td>Output frequency limit</td></tr>
<tr><td>40000000</td><td>Safe stop</td></tr>
<tr><td>80000000</td><td>Extended status word</td></tr>
</table>
</div>

**Table 22: Parameter 16-93 Warning Word 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-93 Warning Word 2)</strong></th></tr>
<tr><td>00000001</td><td>Start delayed</td></tr>
<tr><td>00000002</td><td>Stop delayed</td></tr>
<tr><td>00000004</td><td>Clock failure</td></tr>
<tr><td>00000008</td><td>Fire mode/emergency mode was active</td></tr>
<tr><td>00000010</td><td>Check valve failure</td></tr>
<tr><td>00000020</td><td>No flow</td></tr>
<tr><td>00000040</td><td>Dry pump</td></tr>
<tr><td>00000080</td><td>End-of-curve</td></tr>
</table>
</div>

<span id="page-107"></span>

**Table 22: Parameter 16-93 Warning Word 2 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-93 Warning Word 2)</strong></th></tr>
<tr><td>00000100</td><td>Broken belt</td></tr>
<tr><td>00000200</td><td>Discharge high</td></tr>
<tr><td>00000400</td><td>Multi-monitor underload</td></tr>
<tr><td>00000800</td><td>Multi-monitor overload</td></tr>
<tr><td>00001000</td><td>Compressor interlock</td></tr>
<tr><td>00002000</td><td>Mechanical brake sliding</td></tr>
<tr><td>00004000</td><td>Safe option warning</td></tr>
<tr><td>00008000</td><td>Auto DC braking</td></tr>
<tr><td>00010000</td><td>Hoist mech. brake</td></tr>
<tr><td>00020000</td><td>KTY warning</td></tr>
<tr><td>00040000</td><td>Fans warning</td></tr>
<tr><td>00080000</td><td>ECB warning</td></tr>
<tr><td>00100000</td><td>Terminal 27 overload</td></tr>
<tr><td>00200000</td><td>Terminal 29 overload</td></tr>
<tr><td>00400000</td><td>Memory module</td></tr>
<tr><td>00800000</td><td>Reserved</td></tr>
<tr><td>01000000</td><td>Overspeed</td></tr>
<tr><td>02000000</td><td>Power limit motor</td></tr>
<tr><td>04000000</td><td>Power limit generator</td></tr>
<tr><td>08000000</td><td>AIC fault</td></tr>
<tr><td>10000000</td><td>Feedback fault</td></tr>
<tr><td>20000000</td><td>Back EMF too high</td></tr>
<tr><td>40000000</td><td>PTC thermistor</td></tr>
<tr><td>80000000</td><td>Production mode</td></tr>
</table>
</div>

**Table 23: Parameter 16-94 Extended Status Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-94 Extended Status Word)</strong></th></tr>
<tr><td>00000001</td><td>Ramping</td></tr>
<tr><td>00000002</td><td>AMA running</td></tr>
<tr><td>00000004</td><td>Start CW/CCW</td></tr>
<tr><td>00000008</td><td>Slow down</td></tr>
<tr><td>00000010</td><td>Catch up</td></tr>
<tr><td>00000020</td><td>Feedback high</td></tr>
<tr><td>00000040</td><td>Feedback low</td></tr>
<tr><td>00000080</td><td>Output current high</td></tr>
<tr><td>00000100</td><td>Output current low</td></tr>
<tr><td>00000200</td><td>Output frequency high</td></tr>
</table>
</div>

<span id="page-108"></span>

**Table 23: Parameter 16-94 Extended Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-94 Extended Status Word)</strong></th></tr>
<tr><td>00000400</td><td>Output frequency low</td></tr>
<tr><td>00000800</td><td>Brake check OK</td></tr>
<tr><td>00001000</td><td>Braking maximum</td></tr>
<tr><td>00002000</td><td>Braking</td></tr>
<tr><td>00004000</td><td>Out of speed range</td></tr>
<tr><td>00008000</td><td>OVC active</td></tr>
<tr><td>00010000</td><td>AC brake</td></tr>
<tr><td>00020000</td><td>Password timelock</td></tr>
<tr><td>00040000</td><td>Password protection</td></tr>
<tr><td>00080000</td><td>Reference high</td></tr>
<tr><td>00100000</td><td>Reference low</td></tr>
<tr><td>00200000</td><td>Local reference/Remote reference</td></tr>
<tr><td>00400000</td><td>Production mode notification</td></tr>
<tr><td>00800000</td><td>Derag</td></tr>
<tr><td>01000000</td><td>Oil boost</td></tr>
<tr><td>02000000</td><td>Derating</td></tr>
<tr><td>04000000</td><td>AIC sleeping</td></tr>
<tr><td>08000000</td><td>Reactive current = ref ±10%</td></tr>
<tr><td>10000000</td><td>DC-link voltage = ref ±10%</td></tr>
<tr><td>20000000</td><td>Regenerating</td></tr>
<tr><td>40000000</td><td>Regen current limit</td></tr>
<tr><td>80000000</td><td>Production</td></tr>
</table>
</div>

**Table 24: Parameter 16-95 Extended Status Word 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-95 Extended Status Word 2)</strong></th></tr>
<tr><td>00000001</td><td>Off</td></tr>
<tr><td>00000002</td><td>Hand/Auto</td></tr>
<tr><td>00000004</td><td>PROFIBUS OFF1 active</td></tr>
<tr><td>00000008</td><td>PROFIBUS OFF2 active</td></tr>
<tr><td>00000010</td><td>PROFIBUS OFF3 active</td></tr>
<tr><td>00000020</td><td>Relay 123 active</td></tr>
<tr><td>00000040</td><td>Start prevented</td></tr>
<tr><td>00000080</td><td>Control ready</td></tr>
<tr><td>00000100</td><td>Drive ready</td></tr>
<tr><td>00000200</td><td>Quick stop</td></tr>
<tr><td>00000400</td><td>DC brake</td></tr>
<tr><td>00000800</td><td>Stop</td></tr>
</table>
</div>

<span id="page-109"></span>

**Table 24: Parameter 16-95 Extended Status Word 2 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Alarm word (parameter 16-95 Extended Status Word 2)</strong></th></tr>
<tr><td>00001000</td><td>Stand by</td></tr>
<tr><td>00002000</td><td>Freeze output request</td></tr>
<tr><td>00004000</td><td>Freeze output</td></tr>
<tr><td>00008000</td><td>Jog request</td></tr>
<tr><td>00010000</td><td>Jog</td></tr>
<tr><td>00020000</td><td>Start request</td></tr>
<tr><td>00040000</td><td>Start</td></tr>
<tr><td>00080000</td><td>Start applied</td></tr>
<tr><td>00100000</td><td>Start delay</td></tr>
<tr><td>00200000</td><td>Sleep</td></tr>
<tr><td>00400000</td><td>Sleep boost</td></tr>
<tr><td>00800000</td><td>Running</td></tr>
<tr><td>01000000</td><td>Bypass</td></tr>
<tr><td>02000000</td><td>Fire mode/Emergency mode</td></tr>
<tr><td>04000000</td><td>External interlock</td></tr>
<tr><td>08000000</td><td>Fire mode/Emergency mode limit exceed</td></tr>
<tr><td>10000000</td><td>Fly start active</td></tr>
<tr><td>20000000</td><td>Heat sink clean warning</td></tr>
<tr><td>40000000</td><td>Check value ramping</td></tr>
<tr><td>80000000</td><td>Running (VLT® AQUA Drive FC 202 only)</td></tr>
</table>
</div>

<span id="page-110"></span>
