# 5 Safe Fieldbus

## 5.1 PROFIsafe

PROFIsafe is an additional safety protocol on top of a standard transmission system (PROFINET/PROFIBUS). PROFIsafe uses several technologies to ensure the validity and status of the fieldbus communication, making it reliable to use with safety devices.

These measures include:

- Consecutive numbering.

- Watchdog time monitoring with acknowledgment.

- Codename per communication relationship.

- Cyclic redundancy check for data integrity.

Communication over the non-safe transmission systems is called the "black channel".

![](_img/p0025-10.png){width=682px}

**Figure 7: PROFIsafe Communication**

## 5.2 PROFIsafe System

The drive can communicate with safety PLC via PROFINET. The exchanged data includes safety-related data and non-safe process data. For safety-related data, it goes through the PROFIsafe frame and matches PROFIdrive format.

The drive supports PROFIsafe V2.4 and V2.6. V2.6 is forward compatible with V2.4. To provide maximum flexibility and convenience, the GSD file contains 2 modules. Select 1 of the following modules according to the requirement to set up communication between the PLC and drive:

- Standard Telegram 30 (PROFIsafe 2.4): 3 octets CRC checksum

- Standard Telegram 30 (PROFIsafe 2.6.1): 4 octets CRC checksum

## 5.3 PROFIsafe Frame

The PROFIsafe frame, which is exchanged between the safety PLC (F-host) and the safety follower (F-device), includes:

- Safety I/O data (F-I/O), which is used to control the drive safety process.

- A status/control byte, which is used for the PROFIsafe communication.

- A CRC signature, which ensures the validity of the frame.

<span id="page-26"></span>

![](_img/p0026-01.png){width=434px}

1) PROFIsafe V2.4 corresponds to 3 octets, and PROFIsafe V2.6 corresponds to 4 octets.

**Figure 8: Structure of the PROFIsafe Frame (S=Standard Frame)**

To indicate, monitor, and set the safety status of the F-device, see the status and control bytes descriptions in <u>Table 9</u> and Table 10.

For more details, refer to _PROFIsafe – Profile for Safety Technology on PROFIBUS DP and PROFINET IO Technical Specification_ .

**Table 9: PROFIsafe Status Byte Description**

|**Bit**|**Signal**|**Description**|
|---|---|---|
|0|iPar_OK|Not used.|
|1|Device_Fault|Fault in F-device|
|2|CE_CRC|Communication fault: CRC|
|3|WD_timeout|Communication fault: watchdog timeout|
|4|FV_activated|Fail-safe values (FV) activated.|
|5|Toggle_d|Toggle Bit (F-device)|
|6|Cons_nr_R|Consecutive number has been reset.|
|7|–|Reserved|

**Table 10: PROFIsafe Control Byte Description**

|**Bit**|**Signal**|**Description**|
|---|---|---|
|0|iPar_EN|Not used.|
|1|OA_Req|Operator acknowledgment|
|2|R_cons_nr|Reset consecutive number|
|3|–|Reserved|
|4|Activate_FV|Fail-safe values (FV) to be activated.|
|5|Toggle_h|Toggle Bit (F-host)|
|6|–|Reserved|
|7|–|Reserved|

## 5.4 Parameterization for PROFIsafe

When using the PROFIsafe, the protocol requires specific safety parameters (F-parameters) to be sent from F-host to F-device. These parameter values must be set to the drive via MyDrive® Insight and to F-host via its configuration tool. During startup, the values on the F-host are transmitted to the drive, and the drive checks the values against the values on the drive. The values configured to F-host and F-device must be the same for the safety communication to start.

<span id="page-27"></span>

The safety layer starts whenever the communication channel (PROFINET) is communicating cyclically. An unsuccessful initialization of the PROFIsafe protocol does not affect the PROFINET cyclic communication. The PROFINET cyclic communication can be used to read diagnostic information if the PROFIsafe parameterization fails.

**Table 11: Settings in the Safety PLC**

|**Value**|**Description**|
|---|---|
|F source address|PROFIsafe address of PLC.|
|F destination address|The value must be the same as the F destination address on the<br>AC drive.|
|F_WD_Time|The value must be the same as the F_WD_Time on the AC drive.|
|Safety telegram & F-I/O data of the safety telegram|The value must be the same as the safety telegram in the drive.<br>F-I/O data must be mapped as described in the tables in5.8<br>PROFIsafe Control Word<br> and5.9<br>PROFIsafe Status Word<br>.|

The following PROFIsafe-related parameters cannot be edited in the drive. They must have the same value in the safety PLC communication to the gateway chip in the drive over PROFIsafe. The values in the following table are defined in the fieldbus GSD description file, which is provided for the gateway chip in the drive by Danfoss, and must not be modified.

IMPORTANT: The drive has Type 1 of F-Address-Check, it means only F_DestAdd is checked by the drive.

IMPORTANT: Perform a commissioning test to ensure the correctness of the iParameter of the drive.

**Table 12: Non-editable F-parameters**

|**Parameter**|**Value**|**Unit**|**Description**|
|---|---|---|---|
|F check iPar|0 = NoCheck|–|Manufacturer-specific iPar|
||||check.|
|F CRC length|0 = 3 bytes or 4 bytes CRC<sup>(1)</sup>|–|CRC2 signature length.|
|F block ID|1 = F iPar CRC within F parame-|–|Parameter block type identifica-|
||ter block||tion.|
|F Par version|1 = V2 Mode|–|Version no. of F parameters.|
|F SIL|8 = SIL 3|–|Employed SIL level of F-device.|

_1) Depends on the PROFIsafe version: V2.4, 3 bytes CRC; V2.6, 4 bytes CRC._

## 5.5 PROFIsafe Watchdog Time

Use the F-parameter watchdog time (F_WD_Time) to determine a watchdog time for the communication between F-host and F-device. The minimum watchdog time has 4 parts:

- DAT = Device Acknowledgment Time. The F-device receives a frame, processes it, and prepares a new frame to send.

- Bus = the transfer time of the frame from the drive to the F-host.

- HAT = Host Acknowledgment Time. F-host receives a frame, processes it, and generates a new frame.

- Bus = the transfer time of the frame from the F-host to the drive.

<span id="page-28"></span>

![](_img/p0028-01.png){width=682px}

**Figure 9: PROFIsafe Watchdog Time**

Sometimes, it is difficult to determine the bus transfer time that is used to calculate the watchdog time. For more information on the cycle times, see the user guides of the specific fieldbus. The F_WD_Time can be calculated via the following formula:

**Table 13: Parts of Watchdog Time**

|**Symbol**|**Name**|**Description**|
|---|---|---|
|DAT|Device Acknowledgment Time|60 ms for the complete drive system.|
|HAT|Host Acknowledgment Time|Application-specific.|
|BT|Bus Cycle Time|The bus cycle time.|

The F-parameter F_WD_Time must have a value that is slightly greater than the sum of DAT, HAT, and 2 times the bus transfer time. It is recommended not to exceed the calculated value by more than 30%. Setting a shorter watchdog time does not affect the safety of a system, but it can cause a fault and make the drive trip.

For example, if HAT is 4 ms and the PROFINET cycle time is 4 ms, F_WD_Time should be set to:

IMPORTANT: If there is extreme electromagnetic interference, the communication systems use retry mechanisms to increase the robustness of the system. Before setting the F_WD_Time, it is recommended to find the number of retries of each connection and adjust the minimum watchdog time if necessary.

If "Manual assignment of the F-monitoring time" is not activated in the engineering tool (TIA Portal), the tool will automatically calculate the required value for F_WD_TIME based on the configured project. This ensures that the watchdog time is set appropriately without manual calculation.

## 5.6 PROFIsafe Safety Function Response Time (SFRT)

PROFIsafe specifies a safety function response time (SFRT), during which the safety system must react to a fault in the system. The SFRT includes all individual delays, including the bus transfer times. All of these elements have minimum and maximum delays, and the actual delay is likely to be somewhere in between these values. For safety reasons, every communication cycle has its own watchdog time WDTimei after which the safe state is activated if a fault occurs in that communication cycle.

The safety function response time is calculated using the following formula:

**Table 14: Components in the Safety Function Response Time Calculation**

|**Abbreviation**|**Definition**|
|---|---|
|SFRT|Safety Function Response Time|
|WCDTi|Worst Case Delay Time of entity i|
|WDTimei|Watchdog Time of entity i. See5.5<br>PROFIsafe Watchdog Time<br>.|

Adding the worst case delay times to the components of the safety system gives the total worst case delay time, as stated in Table 15.

<span id="page-29"></span>

**Table 15: Time Parameters**

|**Device**|**Worst case delay time**|**Watchdog time**|
|---|---|---|
|The complete AC drive system|120 ms|Recommended 250 ms or more|

## 5.7 PROFIdrive on PROFIsafe

The drive supports PROFIsafe standard telegram 30. The following sections describe the PROFIdrive on PROFIsafe standard telegram 30 bits. In a PLC program, address the safety functions using bits while not bytes.

Byte 0 is PROFIdrive on PROFIsafe-specific and byte 1 is vendor-specific.

## 5.8 PROFIsafe Control Word

**Table 16: PROFIsafe Control Word**

|**Byte**|**Bit**|**Name**|**Additional information**|
|---|---|---|---|
|Byte 0|0|STO|–|
||1|SS1_INSTANCE_1|–|
||2–6|Not supported|Bits that are not supported are set to 0.|
||7|INTERNAL_EVENT_ACK|–|
|Byte 1|0|ACK_SAFETY|–|
||1–7|Not supported|Bits that are not supported are set to 0.|

- Byte 0 Bit 0, STO

   - ¢ Bit 0.0=0, Safe Torque Off (zero-active).

   - ¢ Bit 0.0=1, No Safe Torque Off.

- Byte 0 Bit 1, SS1_INSTANCE_1

   - ¢ Bit 0.1=0, safe stop 1 (zero-active).

   - ¢ Bit 0.1=1, No safe stop 1.

- Byte 0 Bit 7, INTERNAL_EVENT_ACK

   - ¢ When this bit value changes from 1 to 0 (1→0 edge), an acknowledgment is given to the safety fault buffer. Fault entries in the safety fault buffer are shifted to the last acknowledged fault situation. Faults, which are still present or not acknowledgeable, appear again in the actual fault situation. For more information, refer to the PROFIdrive profile description at <u>[www.profibus.com.](https://www.profibus.com)</u>

- Byte 1 Bit 0, ACK_SAFETY

   - ¢ Acknowledge safety function (1 → 0) for STO

<span id="page-30"></span>

## 5.9 PROFIsafe Status Word

**Table 17: PROFIsafe Status Word**

|**Byte**|**Bit**|**Name**|**Additional information**|
|---|---|---|---|
|Byte 0|0|POWER_REMOVED|If STO is triggered by, for example, safe DI or by SS1<br>timer expired, this bit also indicates “active”.|
||1|SS1_INSTANCE_1|If SS1 is triggered by, for example, safe DI, this bit also in-<br>dicates “active”.|
||2–6|Not supported|Bits that are not supported are set to 0.|
||7|INTERNAL_EVENT|–|
|Byte 1|0|SAFETY_EVENT|–|
||1–2|Not supported|Bits that are not supported are set to 0.|
||3|SAFE_INPUT|State of terminals X33 for Safe Input|
||4–7|Not supported|Bits that are not supported are set to 0.|

- Byte 0 Bit 0, STO

   - ¢ Bit 0.0=0, Safe Torque Off inactive.

   - ¢ Bit 0.0=1, Safe Torque Off active (one-active).

- Byte 0 Bit 1, SS1_INSTANCE_1

   - ¢ Bit 0.1=0, safe stop 1 instance 1 inactive.

   - ¢ Bit 0.1=1, safe stop 1 instance 1 (one-active).

- Byte 0 Bit 7, INTERNAL_EVENT

   - ¢ Bit 0.7=0, no safety fault.

   - ¢ Bit 0.7=1, safety fault present.

- Byte 1 Bit 0 SAFETY_EVENT

   - ¢ 1: An unacknowledged safety function is active (STO). The safety node in the drive expects an acknowledge via ACK_SAFETY or local Safe Input.

   - ¢ 0: Acknowledge not needed.

- Byte 1 Bit 3 SAFE_INPUT

   - ¢ 1: Local Safe Input in the requested state.

   - ¢ 0: Local Safe Input not in the requested state.

## 5.10 PROFIenergy Support

This device supports PROFIenergy version 1.3, allowing it to participate in energy efficiency management for motor drive use cases. The management is typically coordinated by the system-wide PLC.

<span id="page-31"></span>
