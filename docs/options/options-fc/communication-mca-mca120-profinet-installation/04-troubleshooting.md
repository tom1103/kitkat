# 4 Troubleshooting

## 4.1 Warnings and Alarms

PROFINET alarm words and warning words are shown on the drive display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and PROFINET warning word can also be shown using the fieldbus in parameter 16-90 Alarm Word, parameter 16-92 Warning Word, and parameter 9-53 PROFIBUS Warning Word.

For _warning 165, Baud Rate Search_ , refer to Table 7.

**Table 7: Parameter** 9-53 PROFIBUS Warning Word

|**Bit (hex)**|**Unit diagnose bit**|**PROFIBUS warning word**|
|---|---|---|
|00000001|160|Connection with DP-master is not OK.|
|00000002|161|Unused.|
|00000004|162|Warning 34 due to half duplex being active.|
|00000008|163|Unused.|
|00000010|164|Unused.|
|00000020|165|No link on both ports.|
|00000040|166|Unused.|
|00000080|167|Unused.|
|00000100|152|The drive is tripped.|
|00000200|153|Internal CAN error.|
|00000400|154|Wrong configuration data from PLC.|
|00000800|155|Unused.|
|00001000|156|Unused.|
|00002000|157|Not configured.|
|00004000|158|Timeout active.|
|00008000|159|Warning 34 active.|

## 4.2 LED Status

The VLT® PROFINET MCA 120 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 8.</u>

**Table 8: LED Label**

|**LED label**|**Description**|
|---|---|
|MS|Module status: reflects the activity on the option module.|
|NS1|Network status 1: reflects the activity on port 1.|
|NS2|Network status 2: reflects the activity on port 2.|

<span id="page-23"></span>

![](_img/p0023-01.png){width=682px}

**Figure 14: Overview of the VLT® PROFINET MCA 120 Option Module**

![](_img/p0023-03.png){width=696px}

**Table 9: MS: Module Status**

![](_img/p0023-05.png){width=698px}

**Table 10: NS1 + NS2: Network Status (1 per Port)**

![](_img/p0023-07.png){width=698px}

<span id="page-24"></span>

**Table 10: NS1 + NS2: Network Status (1 per Port) -** (continued)

|**Phase**|**Status**|**LED**|
|---|---|---|
|Running|In data exchange mode.|Green:|
||Wrong configuration.|Red:|
|Data exchange|No increment in_In Octets_counter of<br>the corresponding port in the last 60 s.|Yellow:|

During normal operation, the MS and at least 1 NS LED show a constant green light.

##### Wink command

The interface responds to a wink command from the network by flashing all 3 LEDs yellow simultaneously.

## 4.3 Warning 34, Fieldbus Fault Appears

_Warning 34, Fieldbus Fault_ is not related to wiring. The warning appears when:

- there is no master communication for 60 s after power-up.

- the master is in stop mode.

- master communication is not established, or is configured incorrectly.

- the wiring is incorrect.

Troubleshooting:

- Check the master mode and master configuration.

- Check the wiring for correct master mode and communication.

<span id="page-25"></span>
