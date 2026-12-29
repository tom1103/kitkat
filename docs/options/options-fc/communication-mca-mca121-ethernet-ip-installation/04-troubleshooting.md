# 4 Troubleshooting

## 4.1 Warnings and Alarms

IMPORTANT: Refer to the drive-specific operating guide for an overview of warning and alarm types, and for the full list of warnings and alarms.

Alarm words and warning words are shown in the display in hex format. When there is more than 1 warning or alarm, the sum of all warnings and alarms is shown. Warning words and alarm words are shown in parameter 16-90 Alarm Word to parameter 16-99 Ext. Status Word 3 and in parameter 18-67 Alarm Word 4 to parameter 18-68 Warning Word 4.

## 4.2 LED Status

The EtherNet/IP interface has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the EtherNet/IP interface, see Table 8.

**Table 8: LED Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Description</strong></th></tr>
<tr><td>MS</td><td>Module status, reflects the activity on the EtherNet/IP stack.</td></tr>
<tr><td>NS1</td><td>Network status 1, reflects the activity on port 1.</td></tr>
<tr><td>NS2</td><td>Network status 2, reflects the activity on port 2.</td></tr>
</table>
</div>

![](_img/p0032-09.png){width=682px}

**Figure 15: Overview of the EtherNet/IP Module**

**Table 9: MS: Module Status**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Standby</td><td></td><td>Flashing green</td><td>The device needs commission-ing.</td></tr>
<tr><td>Device operational</td><td></td><td>Solid green</td><td>The device is operational.</td></tr>
<tr><td>Major recoverable fault</td><td></td><td>Flashing red</td><td>The device has detected a re-coverable fault (MAR).</td></tr>
</table>
</div>

<span id="page-33"></span>

**Table 9: MS: Module Status -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Major unrecoverable fault</td><td></td><td>Solid red</td><td>The device has detected an un-recoverable fault (MAU).</td></tr>
<tr><td rowspan="2">Self-test</td><td></td><td rowspan="2">Flashing red/green</td><td rowspan="2">The EIP option is in self-test mode.</td></tr>
<tr><td></td></tr>
</table>
</div>

**Table 10: NS1 + NS2: Network Status (1 per Port)**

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

## 4.3 No Communication with the Drive

If there is no communication with the drive, proceed with the following checks:

#### Check the link status

If CIP connection is not established, the status of the Ethernet link cannot be directly identified using the LEDs. Verify presence of the link in parameter 12-10 Link Status.

Verify that the link is steadily present in parameter 12-11 Link Duration. The parameter shows the duration of the present link and is preset to 00:00:00:00 when the link is broken.

#### Check the cabling

In rare cases of cabling misconfiguration, the option may show the presence of a link even if no communication is running. Exchange the cable if in doubt.

#### Check the IP address

Verify that the option has a valid IP address in parameter 12-01 IP Address. If the option has identified a duplicate IP address, the NS LEDs are solid red. If the option is set up for BOOTP or DHCP, verify that a BOOTP or DHCP server is connected in parameter 12-04 DHCP Server. If no server is connected, the parameter shows 000.000.000.000.

<span id="page-34"></span>
