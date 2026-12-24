# 4 Troubleshooting

## 4.1 Warnings and Alarms

IMPORTANT: Refer to the drive-specific operating guide for an overview of warning and alarm types, and for the full list of warnings and alarms.

Alarm words and warning words are shown in the display in hex format. When there is more than 1 warning or alarm, the sum of all warnings and alarms is shown. Warning words and alarm words are shown in parameter 16-90 Alarm Word to parameter 16-99 Ext. Status Word 3 and in parameter 18-67 Alarm Word 4 to parameter 18-68 Warning Word 4.

## 4.2 LED Status

The VLT® BACnet/IP MCA 125 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 4.</u>

**Table 4: LED Label**

|**LED label**|**Description**|
|---|---|
|MS|Module status, reflects the activity on the BACnet/IP stack.|
|NS1|Network status 1, reflects the activity on port 1.|
|NS2|Network status 2, reflects the activity on port 2.|

![](_img/p0021-09.png){width=682px}

**Figure 13: Overview of the VLT® BACnet/IP MCA 125 Option Module**

IMPORTANT: In VLT® Motion Control Tool MCT 10, when the drive is scanned via EthernetTSC, right-clicking the drive and selecting _Start Winking_ causes the MS/NS LEDs to flash yellow (50% duty cycle at 1 Hz).

IMPORTANT: When link speed for port 1 or port 2 is 10 Mbps, the NS1 and NS2 LEDs go steady yellow.

<span id="page-22"></span>

**Table 5: MS: Module Status**

|**State**|**LED**||**Description**|
|---|---|---|---|
|Power up|Red/green:|Solid red/green|The device is powering up.|
|Running|Yellow:|Solid yellow|No IP address is configured.|
||Red:|Flashing red|Fault:|
||||l<br>IP address conflict|
||||l<br>Device ID error|
||Red:|Solid red|Alarm|

**Table 6: NS1 + NS2: Network Status (1 per Port)**

|**State**|**LED**||**Description**|
|---|---|---|---|
|Power up|Red/green:|Solid red/green|The device is powering up (after<br>MS LED).|
|Running|Green:|Solid green|The link is active.|
||Red:|Solid red|The IP address assigned to the<br>device is already in use.|
||Off|Off|There is no link or the link has<br>been removed after a valid IP<br>address has been entered.|

## 4.3 No Communication with the Drive

If there is no communication with the drive, proceed with the following checks:

##### Check the link status

The status of the Ethernet link can be directly identified using the LEDs when no BACnet connection is established. Verify presence of the link in parameter 12-10 Link Status.

Verify that the link is steadily present in parameter 12-11 Link Duration. The parameter shows the duration of the present link and is preset to 00:00:00:00 when the link is broken.

##### Check the cabling

In rare cases of cabling misconfiguration, the option may show the presence of a link even if no communication is running. Exchange the cable if in doubt.

##### Check the IP address

Verify that the option has a valid IP address in parameter 12-01 IP Address. If the option has identified a duplicate IP address, the NS LEDs are solid red. If the option is set up for BOOTP or DHCP, verify that a BOOTP or DHCP server is connected in parameter 12-04 DHCP Server. If no server is connected, the parameter shows 000.000.000.000.

<span id="page-23"></span>
