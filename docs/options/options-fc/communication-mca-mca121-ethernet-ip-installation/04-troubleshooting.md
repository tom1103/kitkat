# 4 Troubleshooting

## 4.1 Warnings and Alarms

IMPORTANT: Refer to the drive-specific operating guide for an overview of warning and alarm types, and for the full list of warnings and alarms.

Alarm words and warning words are shown in the display in hex format. When there is more than 1 warning or alarm, the sum of all warnings and alarms is shown. Warning words and alarm words are shown in parameter 16-90 Alarm Word to parameter 16-99 Ext. Status Word 3 and in parameter 18-67 Alarm Word 4 to parameter 18-68 Warning Word 4.

## 4.2 LED Status

The EtherNet/IP interface has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the EtherNet/IP interface, see Table 8.

**Table 8: LED Label**

|**LED label**|**Description**|
|---|---|
|MS|Module status, reflects the activity on the EtherNet/IP stack.|
|NS1|Network status 1, reflects the activity on port 1.|
|NS2|Network status 2, reflects the activity on port 2.|

![](_img/p0032-09.png){width=682px}

**Figure 15: Overview of the EtherNet/IP Module**

**Table 9: MS: Module Status**

|**State**|**LED**||**Description**|
|---|---|---|---|
|Standby||Flashing green|The device needs commission-|
||||ing.|
|Device operational||Solid green|The device is operational.|
|Major recoverable fault||Flashing red|The device has detected a re-|
||||coverable fault (MAR).|

<span id="page-33"></span>

**Table 9: MS: Module Status -** (continued)

|**State**|**LED**||**Description**|
|---|---|---|---|
|Major unrecoverable fault||Solid red|The device has detected an un-|
||||recoverable fault (MAU).|
|Self-test||Flashing red/green|The EIP option is in self-test|
||||mode.|

**Table 10: NS1 + NS2: Network Status (1 per Port)**

|**State**|**LED**||**Description**|
|---|---|---|---|
|No connections||Flashing green|There are no established CIP<br>connections to the device.|
|Connected||Solid green|There is at least 1 established<br>CIP connection to the device.|
|Connection timeout||Flashing red|1 or more CIP connections have<br>timed out.|
|Duplicate IP||Solid red|The IP address assigned to the<br>device is already in use.|
|Self-test||Flashing red/green|The EIP option is in self-test<br>mode.|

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
