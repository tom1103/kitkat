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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Signal</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>iPar_OK</td><td>Not used.</td></tr>
<tr><td>1</td><td>Device_Fault</td><td>Fault in F-device</td></tr>
<tr><td>2</td><td>CE_CRC</td><td>Communication fault: CRC</td></tr>
<tr><td>3</td><td>WD_timeout</td><td>Communication fault: watchdog timeout</td></tr>
<tr><td>4</td><td>FV_activated</td><td>Fail-safe values (FV) activated.</td></tr>
<tr><td>5</td><td>Toggle_d</td><td>Toggle Bit (F-device)</td></tr>
<tr><td>6</td><td>Cons_nr_R</td><td>Consecutive number has been reset.</td></tr>
<tr><td>7</td><td>–</td><td>Reserved</td></tr>
</table>
</div>

**Table 10: PROFIsafe Control Byte Description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Signal</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>iPar_EN</td><td>Not used.</td></tr>
<tr><td>1</td><td>OA_Req</td><td>Operator acknowledgment</td></tr>
<tr><td>2</td><td>R_cons_nr</td><td>Reset consecutive number</td></tr>
<tr><td>3</td><td>–</td><td>Reserved</td></tr>
<tr><td>4</td><td>Activate_FV</td><td>Fail-safe values (FV) to be activated.</td></tr>
<tr><td>5</td><td>Toggle_h</td><td>Toggle Bit (F-host)</td></tr>
<tr><td>6</td><td>–</td><td>Reserved</td></tr>
<tr><td>7</td><td>–</td><td>Reserved</td></tr>
</table>
</div>

## 5.4 Parameterization for PROFIsafe

When using the PROFIsafe, the protocol requires specific safety parameters (F-parameters) to be sent from F-host to F-device. These parameter values must be set to the drive via MyDrive® Insight and to F-host via its configuration tool. During startup, the values on the F-host are transmitted to the drive, and the drive checks the values against the values on the drive. The values configured to F-host and F-device must be the same for the safety communication to start.

<span id="page-27"></span>

The safety layer starts whenever the communication channel (PROFINET) is communicating cyclically. An unsuccessful initialization of the PROFIsafe protocol does not affect the PROFINET cyclic communication. The PROFINET cyclic communication can be used to read diagnostic information if the PROFIsafe parameterization fails.

**Table 11: Settings in the Safety PLC**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>F source address</td><td>PROFIsafe address of PLC.</td></tr>
<tr><td>F destination address</td><td>The value must be the same as the F destination address on the AC drive.</td></tr>
<tr><td>F_WD_Time</td><td>The value must be the same as the F_WD_Time on the AC drive.</td></tr>
<tr><td>Safety telegram &amp; F-I/O data of the safety telegram</td><td>The value must be the same as the safety telegram in the drive. F-I/O data must be mapped as described in the tables in 5.8 PROFIsafe Control Word and 5.9 PROFIsafe Status Word.</td></tr>
</table>
</div>

The following PROFIsafe-related parameters cannot be edited in the drive. They must have the same value in the safety PLC communication to the gateway chip in the drive over PROFIsafe. The values in the following table are defined in the fieldbus GSD description file, which is provided for the gateway chip in the drive by Danfoss, and must not be modified.

IMPORTANT: The drive has Type 1 of F-Address-Check, it means only F_DestAdd is checked by the drive.

IMPORTANT: Perform a commissioning test to ensure the correctness of the iParameter of the drive.

**Table 12: Non-editable F-parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th><th><strong>Unit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>F check iPar</td><td>0 = NoCheck</td><td>–</td><td>Manufacturer-specific iPar check.</td></tr>
<tr><td>F CRC length</td><td>0 = 3 bytes or 4 bytes CRC<sup>(1)</sup></td><td>–</td><td>CRC2 signature length.</td></tr>
<tr><td>F block ID</td><td>1 = F iPar CRC within F parame-ter block</td><td>–</td><td>Parameter block type identifica-tion.</td></tr>
<tr><td>F Par version</td><td>1 = V2 Mode</td><td>–</td><td>Version no. of F parameters.</td></tr>
<tr><td>F SIL</td><td>8 = SIL 3</td><td>–</td><td>Employed SIL level of F-device.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symbol</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>DAT</td><td>Device Acknowledgment Time</td><td>60 ms for the complete drive system.</td></tr>
<tr><td>HAT</td><td>Host Acknowledgment Time</td><td>Application-specific.</td></tr>
<tr><td>BT</td><td>Bus Cycle Time</td><td>The bus cycle time.</td></tr>
</table>
</div>

The F-parameter F_WD_Time must have a value that is slightly greater than the sum of DAT, HAT, and 2 times the bus transfer time. It is recommended not to exceed the calculated value by more than 30%. Setting a shorter watchdog time does not affect the safety of a system, but it can cause a fault and make the drive trip.

For example, if HAT is 4 ms and the PROFINET cycle time is 4 ms, F_WD_Time should be set to:

IMPORTANT: If there is extreme electromagnetic interference, the communication systems use retry mechanisms to increase the robustness of the system. Before setting the F_WD_Time, it is recommended to find the number of retries of each connection and adjust the minimum watchdog time if necessary.

If "Manual assignment of the F-monitoring time" is not activated in the engineering tool (TIA Portal), the tool will automatically calculate the required value for F_WD_TIME based on the configured project. This ensures that the watchdog time is set appropriately without manual calculation.

## 5.6 PROFIsafe Safety Function Response Time (SFRT)

PROFIsafe specifies a safety function response time (SFRT), during which the safety system must react to a fault in the system. The SFRT includes all individual delays, including the bus transfer times. All of these elements have minimum and maximum delays, and the actual delay is likely to be somewhere in between these values. For safety reasons, every communication cycle has its own watchdog time WDTimei after which the safe state is activated if a fault occurs in that communication cycle.

The safety function response time is calculated using the following formula:

**Table 14: Components in the Safety Function Response Time Calculation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>SFRT</td><td>Safety Function Response Time</td></tr>
<tr><td>WCDTi</td><td>Worst Case Delay Time of entity i</td></tr>
<tr><td>WDTimei</td><td>Watchdog Time of entity i. See 5.5 PROFIsafe Watchdog Time.</td></tr>
</table>
</div>

Adding the worst case delay times to the components of the safety system gives the total worst case delay time, as stated in Table 15.

<span id="page-29"></span>

**Table 15: Time Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Device</strong></th><th><strong>Worst case delay time</strong></th><th><strong>Watchdog time</strong></th></tr>
<tr><td>The complete AC drive system</td><td>120 ms</td><td>Recommended 250 ms or more</td></tr>
</table>
</div>

## 5.7 PROFIdrive on PROFIsafe

The drive supports PROFIsafe standard telegram 30. The following sections describe the PROFIdrive on PROFIsafe standard telegram 30 bits. In a PLC program, address the safety functions using bits while not bytes.

Byte 0 is PROFIdrive on PROFIsafe-specific and byte 1 is vendor-specific.

## 5.8 PROFIsafe Control Word

**Table 16: PROFIsafe Control Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Byte</strong></th><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Additional information</strong></th></tr>
<tr><td rowspan="4">Byte 0</td><td>0</td><td>STO</td><td>–</td></tr>
<tr><td>1</td><td>SS1_INSTANCE_1</td><td>–</td></tr>
<tr><td>2–6</td><td>Not supported</td><td>Bits that are not supported are set to 0.</td></tr>
<tr><td>7</td><td>INTERNAL_EVENT_ACK</td><td>–</td></tr>
<tr><td rowspan="2">Byte 1</td><td>0</td><td>ACK_SAFETY</td><td>–</td></tr>
<tr><td>1–7</td><td>Not supported</td><td>Bits that are not supported are set to 0.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Byte</strong></th><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Additional information</strong></th></tr>
<tr><td rowspan="4">Byte 0</td><td>0</td><td>POWER_REMOVED</td><td>If STO is triggered by, for example, safe DI or by SS1 timer expired, this bit also indicates “active”.</td></tr>
<tr><td>1</td><td>SS1_INSTANCE_1</td><td>If SS1 is triggered by, for example, safe DI, this bit also in-dicates “active”.</td></tr>
<tr><td>2–6</td><td>Not supported</td><td>Bits that are not supported are set to 0.</td></tr>
<tr><td>7</td><td>INTERNAL_EVENT</td><td>–</td></tr>
<tr><td rowspan="4">Byte 1</td><td>0</td><td>SAFETY_EVENT</td><td>–</td></tr>
<tr><td>1–2</td><td>Not supported</td><td>Bits that are not supported are set to 0.</td></tr>
<tr><td>3</td><td>SAFE_INPUT</td><td>State of terminals X33 for Safe Input</td></tr>
<tr><td>4–7</td><td>Not supported</td><td>Bits that are not supported are set to 0.</td></tr>
</table>
</div>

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
