# 4 Configuration

## 4.1 Preparing for Configuration

Before starting the configuration, check that BACnet is installed in the drive and that the drive software is up-to-date.

1. Verify that BACnet MS/TP (+BABN) is installed in the drive.

   - In MyDrive® Insight, go to _Device Info_ .

   - In the control panel, go to _About this device_ .

**Table 21: BACnet MS/TP License**

|**Protocol**|**Model code**|**Description**|
|---|---|---|
|BACnet MS/TP|+BABN|Enables support for BACnet MS/TP|
|||protocol over serial communication|
|||(RS-485), allowing integration with|
|||PLCs, sensors, and other field devices.|

2. Make sure that the drive uses the latest software.

The latest software files are available on the product page on <u>[www.danfoss.com.](https://www.danfoss.com)</u>

IMPORTANT: Back up all parameters before updating drive software.

## 4.2 Configuring the RS-485 Interface

1. Configure the RS-485 settings.

   - In MyDrive® Insight, go to _Setup and Service_ > _Interface configuration_ > _RS485 Port X4_ > _RS485 Settings_ .

   - In the control panel, navigate to parameter group 10.2 Communication Interfaces.

**Table 22: RS-485 Parameters**

|**Parameter name**|**Value**|**Description**|
|---|---|---|
|Port Address|00:247|The address of the device.|
|Baud Rate|9600 bps|Baud rate setting for the interface.|
||19200 bps||
||38400 bps||
||57600 bps<br>76800 bps<br>115200 bps||
|Data Frame Settings|8 data bits, no parity, 1 stop bit<br>8 data bits, no parity, 2 stop bits<br>8 data bits, odd parity, 1 stop bit<br>8 data bits, even parity, 2 stop bits|Select8 data bits, no parity, 1 stop bit.|

## 4.3 Configuring BACnet MS/TP Communication

1. Configure the BACnet MS/TP settings.

   - In MyDrive® Insight, go to _Setup and Service_ > _Parameter_ > _Live_ > _Connectivity_ > _Protocols_ > _BACnet_ > _Configuration_ .

<span id="page-27"></span>

### – In the control panel, navigate to parameter group 10.3.7.2 Configuration.

**Table 23: BACnet Interface Parameters**

|**Parameter**<br>**index**|**Parameter**<br>**name**|**Parameter**<br>**number**|**Default**<br>**value**|**Minimum**<br>**value**|**Maximum**<br>**value**|**Description**|
|---|---|---|---|---|---|---|
|10.3.7.2.1|Device<br>Instance|7100|1|1|4194303|Device instance for BACnet.|
|10.3.7.2.2|Max<br>Masters|7101|32|0|127|The maximum number of masters that<br>can be configured in the BACnet net-<br>work.|
|10.3.7.2.3|Max Info<br>Frames|7102|1|1|255|The maximum number of information<br>frames that a BACnet device can send<br>or receive in a single transmission.|
|10.3.7.2.6|APDU<br>Segment<br>Timeout|7105|5000 ms|3000 ms|10000 ms|Enter the wait time for a device to ac-<br>knowledge the transmitted segment.|
|10.3.7.2.7|APDU<br>Timeout|7106|6000 ms|5000 ms|65535 ms|Set the time to wait for a device to re-<br>ceive a response after a message is<br>sent.|

Ü The BMS detects the device. Start Logic and Stop Logic are assigned automatically as Fieldbus Start and Fieldbus Stop if Fieldbus Control is selected as the control place.

If there is a problem in establishing the communication between the device and the BACnet MS/TP Master, see Troubleshooting.

<span id="page-28"></span>
