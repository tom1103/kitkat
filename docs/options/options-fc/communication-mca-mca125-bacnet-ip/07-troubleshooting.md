# 7 Troubleshooting

## 7.1 Warnings and Alarms

NOTE: Refer to the drive-specific operating guide for an overview of warning and alarm types, and for the full list of warnings and alarms.

Alarm words and warning words are shown in the display in hex format. When there is more than 1 warning or alarm, the sum of all warnings and alarms is shown. Warning words and alarm words are shown in parameter 16-90 Alarm Word to parameter 16-99 Ext. Status Word 3.

## 7.2 LED Status

The VLT® BACnet/IP MCA 125 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 33.</u>

**Table 33: LED Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Description</strong></th></tr>
<tr><td>MS</td><td>Module status, reflects the activity on the BACnet/IP stack.</td></tr>
<tr><td>NS1</td><td>Network status 1, reflects the activity on port 1.</td></tr>
<tr><td>NS2</td><td>Network status 2, reflects the activity on port 2.</td></tr>
</table>
</div>

![](_img/p0065-09.png){width=682px}

**Figure 11: Overview of the VLT® BACnet/IP MCA 125 Option Module**

NOTE: In VLT® Motion Control Tool MCT 10, when the drive is scanned via EthernetTSC, right-clicking the drive and selecting _Start Winking_ causes the MS/NS LEDs to flash yellow (50% duty cycle at 1 Hz).

NOTE: When link speed for port 1 or port 2 is 10 Mbps, the NS1 and NS2 LEDs go steady yellow.

<span id="page-66"></span>

**Table 34: MS: Module Status**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Power up</td><td>Red/green:</td><td>Solid red/green</td><td>The device is powering up.</td></tr>
<tr><td rowspan="3">Running</td><td>Yellow:</td><td>Solid yellow</td><td>No IP address is configured.</td></tr>
<tr><td>Red:</td><td>Flashing red</td><td>Fault:<br>• IP address conflict<br>• Device ID error</td></tr>
<tr><td>Red:</td><td>Solid red</td><td>Alarm</td></tr>
</table>
</div>

**Table 35: NS1 + NS2: Network Status (1 per Port)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>State</strong></th><th colspan="2"><strong>LED</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Power up</td><td>Red/green:</td><td>Solid red/green</td><td>The device is powering up (after MS LED).</td></tr>
<tr><td rowspan="3">Running</td><td>Green:</td><td>Solid green</td><td>The link is active.</td></tr>
<tr><td>Red:</td><td>Solid red</td><td>The IP address assigned to the device is already in use.</td></tr>
<tr><td>Off</td><td>Off</td><td>There is no link or the link has been removed after a valid IP address has been entered.</td></tr>
</table>
</div>

## 7.3 No Communication with the Drive

If there is no communication with the drive, proceed with the following checks:

#### Check the link status

The status of the Ethernet link can be directly identified using the LEDs when no BACnet connection is established. Verify presence of the link in parameter 12-10 Link Status.

Verify that the link is steadily present in parameter 12-11 Link Duration. The parameter shows the duration of the present link and is preset to 00:00:00:00 when the link is broken.

#### Check the cabling

In rare cases of cabling misconfiguration, the option may show the presence of a link even if no communication is running. Exchange the cable if in doubt.

#### Check the IP address

Verify that the option has a valid IP address in parameter 12-01 IP Address. If the option has identified a duplicate IP address, the NS LEDs are solid red. If the option is set up for BOOTP or DHCP, verify that a BOOTP or DHCP server is connected in parameter 12-04 DHCP Server. If no server is connected, the parameter shows 000.000.000.000.

<span id="page-67"></span>

<span id="page-68"></span>

![](_img/p0068-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
