# 6 Troubleshooting

## 6.1 LED Status

The VLT® Modbus TCP MCA 122 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 26.</u>

**Table 26: LED Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Description</strong></th></tr>
<tr><td>MS</td><td>Module status, reflects the activity on the option module.</td></tr>
<tr><td>NS1</td><td>Network status 1, reflects the activity on port 1.</td></tr>
<tr><td>NS2</td><td>Network status 2, reflects the activity on port 2.</td></tr>
</table>
</div>

![](_img/p0074-06.png){width=682px}

**Figure 12: Overview of the VLT® Modbus TCP MCA 122 Option Module**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>MS LED</td><td>2</td><td>NS LEDs</td></tr>
<tr><td>3</td><td>Ethernet port 1</td><td>4</td><td>Ethernet port 2</td></tr>
</table>
</div>

NOTE: In VLT® Motion Control Tool MCT 10, when the drive is scanned via Ethernet TSC, right-clicking the drive and selecting _Start Winking_ causes the MS/NS LEDs to flash yellow (50% duty cycle at 1 Hz).

NOTE: When link speed for port 1 or port 2 is 10 Mbps, the NS1 and NS2 LEDs go steady yellow.

**Table 27: MS: Module Status**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Off</td><td>Off</td><td>No power</td><td>No power is supplied to the device. The module status indicator is steady off.</td></tr>
<tr><td>Steady green</td><td></td><td>Device operational</td><td>The device has at least 1 conncetion from a Mod-bus client at port 502.</td></tr>
<tr><td>Flashing green</td><td></td><td>Standby</td><td>There are no client connected to the Modbus server at port 502.</td></tr>
</table>
</div>

<span id="page-75"></span>

**Table 27: MS: Module Status -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Flashing red</td><td></td><td>Minor fault</td><td>The device has detected a recoverable minor fault, which is the failure to read/write a parame-ter from the control card. An address conflict is detected.</td></tr>
<tr><td>Steady red</td><td></td><td>Major fault</td><td>The device has detected a non-recoverable major fault. A major fault is hardware failure on the op-tion, such as ram test, flash/EEPROM access error.</td></tr>
<tr><td rowspan="2">Flashing red/green</td><td>Red:</td><td rowspan="2">Self test</td><td rowspan="2">The device is performing its power-up testing.</td></tr>
<tr><td>Green:</td></tr>
<tr><td>Steady yellow</td><td></td><td>No IP address</td><td>An IP address has not been configured or ob-tained.</td></tr>
<tr><td>Flashing yellow</td><td></td><td>Wink</td><td>Flash for 20 s for identification.</td></tr>
</table>
</div>

**Table 28: NS1 + NS2: Network Status (1 per Port)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Not powered, no link</td><td>Off</td><td>Off</td><td>The device is powered off, or no link is present.</td></tr>
<tr><td>Connected</td><td></td><td>Solid green</td><td>A link is present but not winked, and no address conflict is detected.</td></tr>
<tr><td>Address conflict</td><td></td><td>Solid red</td><td>The IP address assigned to the device is already in use.</td></tr>
<tr><td rowspan="2">Self test</td><td>Red:</td><td rowspan="2">Flashing red/green</td><td rowspan="2">The device is performing its power-up testing.</td></tr>
<tr><td>Green:</td></tr>
<tr><td>Device has been winked</td><td></td><td>Flashing yellow</td><td>Flash for 20 s</td></tr>
<tr><td>Link present at<br>10 Mbps</td><td></td><td>Steady yellow</td><td>A link is present, but it is not winked, and there is no ACD.</td></tr>
</table>
</div>

## 6.2 Warnings and Alarms

NOTE: Refer to the drive-specific operating guide for an overview of warning and alarm types, and for the full list of warnings and alarms.

Alarm words and warning words are shown in the display in hex format. When there is more than 1 warning or alarm, the sum of all warnings and alarms is shown. Warning words and alarm words are shown in parameter 16-90 Alarm Word to parameter 16-99 Ext. Status Word 3 and in parameter 18-67 Alarm Word 4 to parameter 18-68 Warning Word 4.

<span id="page-76"></span>

## 6.3 No Communication with the Drive

If there is no communication with the drive, proceed with the following checks:

## Check the link status

The status of the Ethernet link can be directly identified using the LEDs when no BACnet connection is established. Verify presence of the link in parameter 12-10 Link Status.

Verify that the link is steadily present in parameter 12-11 Link Duration. The parameter shows the duration of the present link and is preset to 00:00:00:00 when the link is broken.

## Check the cabling

In rare cases of cabling misconfiguration, the option may show the presence of a link even if no communication is running. Exchange the cable if in doubt.

## Check the IP address

Verify that the option has a valid IP address in parameter 12-01 IP Address. If the option has identified a duplicate IP address, the NS LEDs are solid red. If the option is set up for BOOTP or DHCP, verify that a BOOTP or DHCP server is connected in parameter 12-04 DHCP Server. If no server is connected, the parameter shows 000.000.000.000.

<span id="page-77"></span>

<span id="page-78"></span>

![](_img/p0078-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
