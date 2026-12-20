# 4 Troubleshooting

## 4.1 Warnings and Alarms

**NOTICE**

**Refer to the relevant operating instructions for an overview of warning and alarm types and for the full list of warnings and alarms.**

Alarm word, warning word, and CANopen warning word are shown on the frequency converter display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and CANopen warning word can also be displayed using the serial bus in:

- Parameter 16-90 Alarm Word.

- Parameter 16-91 Alarm Word 2.

- Parameter 16-92 Warning Word.

- Parameter 16-93 Warning Word 2.

|**State**|**Red LED**|**Description**|
|---|---|---|
|No error|Off|No error.|
|Warning limit<br>reached|Single flash|CAN error counter has reached/<br>exceeded warning level.|
|Error control<br>event|Double flash|Node guard event has occurred.|
|Sync error|Triple flash|Sync message has not been<br>received within the configured<br>timeout (object 0x1006).|
|Bus off|On|Device in bus off-state.|

**Table 4.1 LED: Module Status (MS)**

|**State**|**Red LED**|**Description**|
|---|---|---|
|Stopped|Single flash|Device in stopped state.|
|Pre-operational|Triple flash|Device in pre-operational state.|
|Operational|On|Device in operational state.|

**Table 4.2 LED: Network Status (NS)**

## 4.2 Troubleshooting

### 4.2.1 LED Status

The 2 bi-colour LEDs on the CANopen card indicate the status of CANopen communication:

### 4.2.2 No Communication with the Frequency Converter

When there is no communication with the frequency converter, proceed with the following checks:

- The lower LED (NS) indicates the net status.

- The upper LED (MS) indicates the module status.

![](_img/p0013-23.png){width=303px}

**Illustration 4.1 LED Panel VLT**<sup>®</sup> **CANopen MCA 105**

1. Check that cabling is correct. Check that the cables are connected to the correct terminals as shown in Illustration 3.6.

2. Check that the bus connection is terminated at both ends. If not, terminate the bus connection with termination resistors at the initial and final nodes.

3. Check that each node connected to the CANopen network has a unique node ID (address). If 2 devices have the same node ID, it leads to malfunction in the network.

4. Communication drops out after some time. Check the installation for correct routing of the CANopen cables. Check if the screen of the motor cable is mounted correctly.

5. Communication is unstable. Check parameter 10-05 Readout Transmit Error Counter and parameter 10-06 Readout Receive Error Counter. These 2 parameters have to be close to 0 most of the time. If they show higher values, check the CANopen cable for interference, wrong termination, and so on.

<span id="page-14"></span>

<span id="page-15"></span>

<span id="page-16"></span>

![](_img/p0016-00.png){width=140px}

Danfoss can accept no responsibility for possible errors in catalogues, brochures and other printed material. Danfoss reserves the right to alter its products without notice. This also applies to products already on order provided that such alterations can be made without subsequential changes being necessary in specifications already agreed. All trademarks in this material are property of the respective companies. Danfoss and the Danfoss logotype are trademarks of Danfoss A/S. All rights reserved. Danfoss A/S Ulsnaes 1 DK-6300 Graasten [vlt-drives.danfoss.com](http://vlt-drives.danfoss.com)

130R0067 MG33J402 *MG33J402*
