# 6 Troubleshooting

## 6.1 LED Status

The VLT® Modbus TCP MCA 122 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 26.</u>

**Table 26: LED Label**

|**LED label**|**Description**|
|---|---|
|MS|Module status, reflects the activity on the option module.|
|NS1|Network status 1, reflects the activity on port 1.|
|NS2|Network status 2, reflects the activity on port 2.|

![](_img/p0074-06.png){width=682px}

**Figure 12: Overview of the VLT® Modbus TCP MCA 122 Option Module**

|1<br>MS LED|2<br>NS LEDs|
|---|---|
|3<br>Ethernet port 1|4<br>Ethernet port 2|

NOTE: In VLT® Motion Control Tool MCT 10, when the drive is scanned via Ethernet TSC, right-clicking the drive and selecting _Start Winking_ causes the MS/NS LEDs to flash yellow (50% duty cycle at 1 Hz).

NOTE: When link speed for port 1 or port 2 is 10 Mbps, the NS1 and NS2 LEDs go steady yellow.

**Table 27: MS: Module Status**

|**State**|**LED**||**Description**|
|---|---|---|---|
|Off|Off|No power|No power is supplied to the device. The module<br>status indicator is steady off.|
|Steady green||Device operational|The device has at least 1 conncetion from a Mod-|
||||bus client at port 502.|
|Flashing green||Standby|There are no client connected to the Modbus|
||||server at port 502.|

<span id="page-75"></span>

**Table 27: MS: Module Status -** (continued)

|**State**|**LED**||**Description**|
|---|---|---|---|
|Flashing red||Minor fault|The device has detected a recoverable minor<br>fault, which is the failure to read/write a parame-<br>ter from the control card. An address conflict is<br>detected.|
|Steady red||Major fault|The device has detected a non-recoverable major<br>fault. A major fault is hardware failure on the op-<br>tion, such as ram test, flash/EEPROM access error.|
|Flashing red/green|Red:|Self test|The device is performing its power-up testing.|
||Green:|||
|Steady yellow||No IP address|An IP address has not been configured or ob-<br>tained.|
|Flashing yellow||Wink|Flash for 20 s for identification.|

**Table 28: NS1 + NS2: Network Status (1 per Port)**

|**State**|**LED**||**Description**|
|---|---|---|---|
|Not powered, no link|Off|Off|The device is powered off, or no link is present.|
|Connected||Solid green|A link is present but not winked, and no address<br>conflict is detected.|
|Address conflict||Solid red|The IP address assigned to the device is already<br>in use.|
|Self test|Red:|Flashing red/green|The device is performing its power-up testing.|
||Green:|||
|Device has been<br>winked||Flashing yellow|Flash for 20 s|
|Link present at||Steady yellow|A link is present, but it is not winked, and there is|
|10 Mbps|||no ACD.|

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
