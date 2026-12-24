# 2 Overview

## 2.1 BACnet/IP Features and Technical Data

Fieldbus options for iC7 are integrated in the control board. Fieldbuses are enabled on communication interfaces X1 and X2 only. Fieldbus protocols can be selected in the configurator when ordering a drive, or alternatively, they can be activated later. When ordering a drive with BACnet IP OS7BI, it is possible to switch between all available Ethernet-based protocols.

BACnet (Building Automation and Control Networks) is a communication protocol standard designed for building automation and control systems that enable the seamless integration of products from different manufacturers.

BACnet facilitates the integration of diverse building systems from various manufacturers, leading to enhanced energy efficiency, improved performance, and greater occupant comfort. Its scalable and reliable protocol makes it a user-friendly and economical choice for building automation. The primary application for BACnet is in building management systems (BMS) to control and monitor a wide range of heating, ventilation, air-conditioning (HVAC), and other building automation devices, allowing facility managers and building owners to manage their systems efficiently from a unified platform.

**Table 3: Technical Data**

|**Feature**|**Technical data**|
|---|---|
|Protocol name|BACnet/IP|
|Governing standards|ANSI/ASHRAE Standard 135-2024|
|Transport protocol|UDP/IP|
|Default BACnet/IP port|47808 (0xBAC0)|
|BACnet protocol revision|24|

## 2.2 BACnet Interoperability Building Blocks

### 2.2.1 Overview

BACnet Interoperability Building Blocks (BIBBs) are collections of 1 or more BACnet services and fall into 5 principal areas:

- Data sharing

- Alarms and events

- Scheduling

- Trending

- Device and network management

Each of these areas has several interoperable functions, which are prescribed in terms of an A and a B device. Both devices are nodes on a BACnet internetwork. Usually, the A device acts as the user of data (client), and the B device is the provider of this data (server). iC7 drives support type B devices and the AAC profile.

### 2.2.2 Supported BACnet Interoperability Building Blocks

**Table 4: Supported Data Sharing BIBBs**

|**BIBB**|**Abbreviation**|**Description**|
|---|---|---|
|Data Sharing Read Property-B|DS-RP-B|Retrieve the value of a property from a device.|
|Data Sharing Read Property Multiple-B|DS-RPM-B|Retrieve the value of multiple properties from a device with in 1<br>request.|

<span id="page-13"></span>

**Table 4: Supported Data Sharing BIBBs -** (continued)

|**BIBB**|**Abbreviation**|**Description**|
|---|---|---|
|Data Sharing Write Property-B|DS-WP-B|Writes the value of a property to a device.|
|Data Sharing Write Property Multiple-B|DS-WPM-B|Write the value to multiple properties to a device with in 1 re-|
|||quest.|

**Table 5: Supported Device and Network Management BIBBs**

|**BIBB**|**Abbreviation**|**Description**|
|---|---|---|
|Device Management - Dynamic Device<br>Binding B|DM-DDB-B|Responds to Who-Is with I-am.<br>The I-Am service can be sent without receiving a Who-Is request,<br>depending on the I-Am Service parameter setting. When config-<br>ured toPower-UporContinuously, the device automatically sends<br>an I-Am message at startup or periodically every 60 s, respectively.|
|Device Management Dynamic Object Bind-<br>ing B|DM-DOB-B|Responds to I-Have.|
|Device Management Device Communica-<br>tion Control-B|DM-DCC-B|Supports Disable initialization and Enable with an optional pass-<br>word.|
|Device Management UTC Time<br>Synchronization-B|DM-UTC-B|Supports UTC time synchronization with time offset and daylight<br>saving with an optional password.|
|Device Management Reinitialize Device-B|DM-RD-B|Supports cold start, warm start, and Activate Changes with an op-<br>tional password.|
|Device Management Time<br>Synchronization-B|DM-TS-B|Supports time synchronization with an optional password.|
|Network Management-BBMD-B|NM-BBMDC-B|Distributes BACnet broadcasts across multiple IP subnets.|
|Network Management-Foreign Device<br>Registration-A|NM-FDR-A|Allows a remote device to register with a BBMD and communicate<br>across IP subnets.|
|Device Management-Dynamic Device<br>Binding-A|DM-DDB-A|Seeks information about device attributes of other devices and in-<br>terprets device announcements.|

**Table 6: Supported Scheduling BIBBs**

|**BIBB**|**Abbreviation**|**Description**|
|---|---|---|
|Scheduling-Internal-B|SCHED-I-B|Automatically control and update objects within the same device|
|||based on configured weekly and exception schedules.|

**Table 7: Supported Alarm and Event Management BIBBs**

|**BIBB**|**Abbreviation**|**Description**|
|---|---|---|
|Alarm and Event Management Notification-|AE-N-I-B|Generates and reports alarms/events from locally monitored BAC-|
|Internal-B||net objects.|
|Alarm and Event Management|AE-ACK-B|Processes and records acknowledgment of BACnet alarms and|
|Acknowledge-B||events.|
|Alarm and Event Management Information-|AE-INFO-B|Provides current BACnet alarm and event status information to re-|
|B||questing devices.|
|Alarm and Event Management Config-|AE-CRL-B|Supports dynamic configuration of BACnet alarm and event notifi-|
|urable Recipient Lists-B||cation recipients.|

<span id="page-14"></span>

**Table 8: Supported Trending BIBBs**

|**BIBB**|**Abbreviation**|**Description**|
|---|---|---|
|Trending-Automated Trend Retrieval-B|T-ATR-B|Notifies the A device that a trending buffer has acquired a prede-<br>termined number of data samples.|
|Trending-Viewing and Modifying Trends-|T-VMT-I-B|Collects the trend log data records in an internal buffer.|
|Internal-B|||

## 2.3 BACnet Segmentation

To provide for messages that are longer than the maximum length supported by a communications network, or by the sending or receiving device, BACnet provides a method to perform application layer segmentation. In BACnet, only Confirmed-Request and Complex ACK messages may be segmented.

**Table 9: BACnet Message Specifications**

|**Data**|**Value**|**Description**|
|---|---|---|
|Maximum APDU length|1476 bytes|Specifies the maximum length for application protocol data units.|
|Maximum segments ac-|4|Specifies the maximum number of segments transmitted in a Confirmed-Re-|
|cepted||quest or Complex ACK message.|
|Proposed window size|4|Specifies the maximum segmentation window size acceptable to a requester<br>sending a segmented BACnet-Confirmed-Request-PDU.|

## 2.4 BACnet Services

### 2.4.1 UTC Time Synchronization

The UTCTimeSynchronization service is used by a requesting BACnet user to notify 1 or more remote devices of the correct Coordinated Universal Time (UTC). Its purpose is to notify recipients of the correct UTC so that devices synchronize their internal clocks with each other.

A device receiving a UTCTimeSynchronization service indication updates its local representation of time and date by subtracting the value of the UTC Offset property of the Device object from the Time parameter and taking the Daylight Savings Status property of the Device object into account as appropriate to the locality. This change is reflected in the Local Time and Local Date properties of the Device object.

The time zones to the west of the 0° meridian are positive values, and time zones to the east are negative values. The value of the UTC Offset property is subtracted from the UTC received in UTCTimeSynchronization service requests to calculate the correct local standard time. UTC Offset is configurable and accepts any multiples of 15 minutes across the full range (-1440 to 1440 minutes).

### 2.4.2 Time Synchronization

The TimeSynchronization service is used by a requesting BACnet user to notify 1 or more remote devices of the correct local time and date. Its purpose is to ensure that devices within a BACnet network maintain synchronized local clocks for scheduling, trending, alarming, event logging, and other time-dependent functions.

A device receiving a TimeSynchronization service indication updates its local representation of time and date directly from the Date and Time parameters contained in the request. Since the transmitted values already represent local time, the receiving device does not apply its UTC Offset property when processing the received time.

The updated values are reflected in the Local Time and Local Date properties of the Device object. The receiving device also takes its Daylight Savings Status property into account, depending on the configuration.

<span id="page-15"></span>

### 2.4.3 Calendar and Scheduling

Calendar objects define holidays, special dates, and exception periods, while Schedule objects define the actions or values to be applied at specific times and days. When a date in a Calendar object matches the current date, the Schedule object can execute a special exception schedule instead of its normal weekly schedule. Together, they enable automated, time-based control of BACnet devices while accommodating holidays and special operating conditions.

**Table 10: Calendar Object Properties**

|**Serial**<br>**number**|**Properties**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|1|Present_Value|R|FALSE|FALSE or TRUE|
|2|Date_List|W|NULL|0–50 date entries|
|3|Description|W|Default Calendar Object 0|0–255 characters|
|4|Object identifier|R|{Calendar,0}|Not applicable|
|5|Object name|W|Calendar Object 0|1–50 characters<sup>(2)</sup>|
|6|Property list|R|present-value, date list, description|Not applicable|
|7|Object type|R|Calendar|Not applicable|

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

**Table 11: Schedule Object Properties**

|**Serial**<br>**number**|**Property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|1|Description|W|Default Schedule Object X<sup>(2)(2)</sup>|0–255 characters|
|2|Effective period|W|Start Date = Any Date, End Date =<br>Any Date|Not applicable|
|3|Exception schedule|W|(([1] (calendar,0),((00:00:00.00,[0]<br>NULL)),16))|0–12 entries per day<br>0–12 list of time values|
|4|List of object property references|W|NULL|Real, Enumerated data type of<br>Same Drive Object Instances<br>Present Value|
|5|Object identifier|R|{Schedule,0}|Not applicable|
|6|Object name|W|Schedule Object X<sup>(2)</sup>|0–50 characters<sup>(2)</sup>|
|7|Object type|R|Schedule|Not applicable|
|8|Out of service|W|FALSE|FALSE or TRUE|
|9|Present value|R|NULL|Not applicable|
|10|Priority for writing|W|16 (Default)|1–16|
|11|Property list|R|Present-value, out-of-service,<br>schedule-default, effective-period,<br>priority-for-writing, status-flags, re-<br>liability, list-of-object-property-ref-<br>erences, description, weekly-<br>schedule, exception-schedule,<br>write-every-scheduled-action|Not applicable|

<span id="page-16"></span>

**Table 11: Schedule Object Properties -** (continued)

|**Serial**<br>**number**|**Property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|12|Reliability|R|0 (No Fault Detected)|Not applicable|
|13|Schedule default|W|0 (NULL)|Not applicable|
|14|Status flags|R|IN_ALARM - False<br>FAULT - False<br>OVERRIDDEN - False<br>OUT_OF_SERVICE - False|Not applicable|
|15|Weekly schedule|W|All 7 days|0–12 entries per day|
|16|Write every scheduled action|W|FALSE|FALSE or TRUE|

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

### 2.4.4 Alarm and Event Management Notification

BACnet alarm and event management provides a standardized mechanism for monitoring BACnet object properties, detecting abnormal conditions, generating notifications, and supporting alarm acknowledgment and event tracking. It enables centralized visibility of system conditions and timely response to operational issues. Supporting services such as Dynamic Device Binding (DM-DDB-A) help establish the communication required for the exchange of alarm and event notifications.

**Table 12: Event Enrollment Object Properties**

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|1|Acked_Transitions|R|To-Offnormal - True<br>To-Fault - True<br>To-Normal - True|Not applicable|
|2|Description|W|Default Event Enrollment Object 0|0–255 characters|
|3|Event_Detection_En<br>able|W|FALSE|FALSE or TRUE|
|4|Event_Enable|W|To-Offnormal - False<br>To-Fault - False<br>To-Normal - False|Not applicable|
|5|Event_Parameters|W|Choice: None|Out_Of_Range, Change_Of_State,<br>Buffer_Ready|
|6|Event_State|R|0 (Normal)|0 (Normal)|
|7|Event_Time_Stamps|R|To-Offnormal - ((Thursday, 1-<br>January-1970),01:00:00.00)<br>To-Fault - ((Thursday, 1-<br>January-1970),01:00:00.00)<br>To-Normal - ((Thursday, 1-<br>January-1970),01:00:00.00))|Not applicable|
|8|Event_Type|R|20→None|Not applicable|
|9|Notification_Class|W|1|0–6|

<span id="page-17"></span>

**Table 12: Event Enrollment Object Properties -** (continued)

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|10|Notify_Type|W|1 (Event)|ALARM (0), or EVENT (1) or<br>ACK_NOTIFICATION (2)|
|11|Object identifier|R|{Event_Enrollment,0}|Not applicable|
|12|Object name|W|Event Enrollment Object 0|1–50 characters<sup>(2)</sup>|
|13|Object type|R|Event Enrollment|Not applicable|
|14|Object_Property_Re<br>ference|W|AnalogValue 1, PresentValue|Present value of Analog Input Object,<br>Analog Output object, and Analog Value<br>Object<br>Present value of Binary Input Object, Binary<br>Output Object, and Binary Value Object<br>Log buffer of the Trend Log Object|
|15|Property list|R|Event-detection-enable, event-type, notify-<br>type, event-state, object-property-ref-<br>erence, event-enable, acked-transitions,<br>notification-class, event-time-stamps, reli-<br>ability, status-flags, event-parameters, de-<br>scription|Not applicable|
|16|Reliability|R|0→NoFaultDetected|Not applicable|
|17|Status_Flags|R|IN_ALARM – False<br>FAULT – False<br>OVERRIDDEN – False<br>OUT_OF_SERVICE - False|Not applicable|

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

**Table 13: Notification Class Object Properties**

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|1|Ack_Required|W|To-Offnormal - False<br>To-Fault - False<br>To-Normal - False|FALSE or True|
|2|Description|W|Default Notification Class Object 0|0–255 characters|
|3|Object identifier|R|NotificationClass,0|Not applicable|
|4|Object name|W|Notification Class Object 0|1–50 characters<sup>(2)</sup>|
|5|Object type|R|Notification Class|Not applicable|
|6|Priority|W|To-Offnormal - 0|To-Offnormal - 0–255|
||||To-Fault - 0<br>To-Normal - 0|To-Fault - 0–255<br>To-Normal - 0–255|

<span id="page-18"></span>

**Table 13: Notification Class Object Properties -** (continued)

|**Serial**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|**number**|||||
|7|Property list|R|priority, ack-required, recipient-list, de-|Not applicable|
||||scription||
|8|Recipient_List|W|Null|0–8 recipients|

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

IMPORTANT:

- If an event transitions remains within the same state, event notifications are not sent, preventing unnecessary traffic in the network.

- Intrinsic reporting is not supported.

- The Notification Class object sends a broadcast Who-Is request using the DDB-A service in the following situations:

   - ¢ A new recipient is added to the recipient list in device instance format through the Write Property service.

   - ¢ A notification is to be sent to a recipient whose device instance is not in the address translation table.

      - If an I-Am response is received and the recipient address is resolved, the Notification Class object sends the notification immediately.

If the recipient address is not resolved, the Notification Class object attempts to send the notification again in 5 s. If the address remains unresolved at the retry, the notification is skipped for the current event.

### 2.4.5 Trending

Trending provides a standardized mechanism for collecting, storing, and retrieving historical data from BACnet devices. Trending allows operators, supervisory controllers, and building management systems (BMS) to monitor the performance of equipment over time, analyze operational behavior, identify anomalies, and support energy optimization activities.

A BACnet device logs selected object property values at configured time intervals or when value changes occur. The recorded data is stored in the Trend Log object and can be automatically retrieved by BACnet clients using the ‘Read Range’ service request for visualization, historical analysis, reporting, and performance monitoring.

**Table 14: Trend Log Properties**

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|1|Buffer_Size|R|750 Records|Not applicable|
|2|Description|W|Logging Device object for BACnet<br>properties|0–255 characters|
|3|Enable|W|FALSE|FALSE or TRUE|
|4|Event_State|R|0 (Normal)|Not applicable|
|5|Log_Buffer|R|Empty|750 records|
|6|Log_Device_Object_Pro<br>perty|W|AnalogValue,1, PresentValue|Present value of Analog Input, Analog<br>Output, Analog Value, Binary Input, Bi-<br>nary Output, or Binary Value object.|
|7|Log_Interval|W|100 (1 s)|100–100000000|

<span id="page-19"></span>

**Table 14: Trend Log Properties -** (continued)

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|8|Logging_Type|W|0 (Polled)|Polled|
|9|Object identifier|R|TrendLog, 0|Not applicable|
|10|Object name|W|Trend Log Object 0|1–50 characters<sup>(2)</sup>|
|11|Object type|R|Trendlog|Not applicable|
|12|Property list|R|(Event-state, buffer-size, logging-<br>type, status-flags, total-record-count,<br>record-count, enable, stop-when-full,<br>log-buffer, description, log-interval,<br>start-time, stop-time, log-device-ob-<br>ject-property)|Not applicable|
|13|Record_Count|W|0|0|
|14|Start_Time|W|..* * / ::. (Not configured)|Not applicable|
|15|Status_Flags|R|IN_ALARM – False<br>FAULT – False<br>OVERRIDDEN – False<br>OUT_OF_SERVICE - False|Not applicable|
|16|Stop_Time|W|..* * / ::. (Not configured)|Not applicable|
|17|Stop_When_Full|W|FALSE|FALSE or TRUE|
|18|Total_Record_Count|R|0|Not applicable|

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

IMPORTANT:

- When the Out_Of_Service of the configured object is TRUE, trend logging is suspended. When the property changes to FALSE for the configured object, the 1st record generated is logged with a LOG_INTERRUPTED indication. Normal trend logging then resumes.

- After a warm start or power cycle, trend logging is suspended and the 1st record generated is logged with a ‘LOG_INTERRUPTED’ indication. Normal trend logging then resumes.

### 2.4.6 Reinitialize Device

#### 2.4.6.1 Overview

The ReinitializeDevice service is used by a client BACnet user to instruct a remote device to reboot itself (cold start), reset itself to a predefined initial state (warm start), to activate Network Port object changes, or to control the backup or restore procedure.

A password from the client BACnet user may be required to execute the service.

iC7 drives support the following options:

- <u>2.4.6.2 Warm Start</u>

- <u>2.4.6.3 Cold Start</u>

- <u>2.4.6.4 Activate Changes</u>

<span id="page-20"></span>

#### 2.4.6.2 Warm Start

Warm start performs the power cycle operation on the device without affecting the drive parameters. The warm start reinitializes the device only when the device is in a ready state (Drive Not Running), regardless of the device communication control.

When the BACnet client attempts a warm start on a device when the device is not in a ready state, the device does not execute a warm start and reports an error in the BACnet service.

#### 2.4.6.3 Cold Start

Cold start applies the restore operation to all settings (all application parameters and log history) to factory-set default values except the communication parameters followed by a power cycle. Cold start reinitializes the device only when the device is in a ready state (Drive Not Running).

When the BACnet client performs a cold start operation, the device restores the factory default settings, and all parameters except communication-related parameters are reset to their default values. The cold start operation can be performed only when the motor is stopped and the drive is in an idle state.

The BACnet parameters which are excluded from the cold start operation are listed in Table 15.

**Table 15: Excluded Parameters in BACnet/IP**

|**Parameter index number or parameter**|**Parameter name**|
|---|---|
|**group**||
|10.3.7.2.1|BACnet Device Instance|
|10.3.7.2.13|BACnet/IP UDP Port|
|10.2.3Ethernet Interface X1/X2 Setting|IPv4 Addressing Method|
|10.2.3Ethernet Interface X1/X2 Setting|Actual IPv4 Address|
|10.2.3Ethernet Interface X1/X2 Setting|Actual IPv4 Subnet Mask|
|10.2.3Ethernet Interface X1/X2 Setting|Actual IPv4 Gateway Address|

#### 2.4.6.4 Activate Changes

The activate changes service is used by a BACnet client to instruct the device to apply previously configured settings in the Network Port Object which caused pending changes to True.

When the device receives the activate changes request, the device activates the new configuration. Depending on the configuration changes, the device may need to restart or reinitialize to make the changes effective. The device performs the activate changes operation only when the motor is stopped and the drive is in the idle state, if required by the operational constraints of the device.

### 2.4.7 Device Communication Control

The Device Communication Control (DCC) service is used by a client BACnet user to instruct a remote device to stop initiating BACnet services on the communication network or internetwork for a specified duration of time. This service is primarily used by a human operator for diagnostic purposes. A password may be required from the client BACnet user before executing the service.

The behavior of the Device Communication Control service varies:

- On power cycle: During power-up, the DCC is configured to the Enable state, allowing the device to initiate the I-Am service. On device startup, the DCC is automatically set to the Enable state, irrespective of the DCC state before the reboot.

- On warm start or cold start: According to the specification, whenever the device undergoes a warm start or a cold start, the DCC is set to the Enable state.

<span id="page-21"></span>

## 2.5 Normal Device

When configured as a normal device, the drive participates in BACnet communication on the local IP subnet as a standard BACnet/IP device. In this mode, the drive does not perform the role of a BACnet Broadcast Management Device (BBMD) and is not registered as a foreign device (FD) with a BBMD.

This mode is typically used in simple BACnet/IP network architectures where all BACnet devices reside within the same subnet.

IMPORTANT: The network topology shown in Figure 1 is an example and does not represent a specific application or recommended network architecture.

![](_img/p0021-05.png){width=695px}

**Figure 1: Example of a Normal Device in a Three-Network Environment**

**Table 16: Network Port Objects for Normal Device Configurations**

|**Property**|**Access**|**Default value**|**Configured value**|
|---|---|---|---|
|BACnet_IP_Mode|W|Normal|Normal|

## 2.6 BACnet Broadcast Management Device

The BACnet Broadcast Management Device (BBMD) enables BACnet/IP broadcast messages to be exchanged between devices located on different IP subnets. This allows BACnet devices that are separated by IP routers to discover and communicate with each other using BACnet broadcast services.

BBMD configuration is performed through the properties of the Network Port object. The BBMD uses a broadcast distribution table (BDT) to identify the remote subnets which BACnet broadcast messages should be forwarded to. Only 1 BBMD should be configured per BACnet/IP subnet to ensure proper handling of broadcast message distribution.

<span id="page-22"></span>

**Table 17: Network Port Objects for BACnet Broadcast Management Device Configurations**

![](_img/p0022-02.png){width=698px}

**Figure 2: Example of a BACnet Broadcast Management Device with 3 Networks**

![](_img/p0022-04.png){width=696px}

## 2.7 Foreign Device

A foreign device (FD) is intended for enabling a BACnet/IP device located outside the local IP subnet to participate in BACnet broadcast communications through a BACnet Broadcast Management Device (BBMD). The FD registers itself with a BBMD and receives forwarded broadcast messages as unicast messages. This allows the device to discover and communicate with BACnet devices on a remote BACnet/ IP network.

In a remote network, 1 or more devices can be configured as FDs. Each FD registers with a BBMD using a foreign device registration (FDR) request and is maintained in the foreign device table (FDT) of the BBMD for a specified Time-to-Live (TTL) period. As long as the registration remains valid, the BBMD relays BACnet broadcast messages to the FD, enabling communication across IP subnet boundaries.

**Table 18: Network Port Objects for Foreign Devices**

|**Property**|**Access**|**Default value**|**Configured value**|
|---|---|---|---|
|BACnet_IP_Mode|R|–|FOREIGN Device|
|BBMD_Broadcast_Distribution_Table|W|–|SeeFigure<br>3<br>.|
|BBMD_Foreign_Device_Table|R|–|SeeFigure<br>3<br>.|
|BBMD_Accept_FD_Registrations|W|–|SeeFigure<br>3<br>.|

![](_img/p0022-10.png){width=701px}

<span id="page-23"></span>

**Table 18: Network Port Objects for Foreign Devices -** (continued)

![](_img/p0023-02.png){width=698px}

**Figure 3: Example of a Foreign Device with BBMD in a Three-Network Environment**

|1|BBMD|2<br>Normal device|
|---|---|---|
|3|FD|4<br>Unicast|
|5|Broadcast|6<br>"Who is" via Unicast|

## 2.8 Engineering Units

### 2.8.1 Standard Engineering Units

BACnet uses a standardized set of engineering units to represent physical quantities. These units are defined in the BACnet standard and are used to ensure consistent data exchange between different devices and systems.

In iC7 drives with BACnet, it is possible to change the units to compatible units through the BACnet client.

**Table 19: Standard Engineering Units**

|**Unit group**|**Unit**|**Enumeration**|
|---|---|---|
|Rotational speed and frequency|RPM|104|
||Hz|27|
|Electric current|mA|2|
||A (default)|3|

<span id="page-24"></span>

**Table 19: Standard Engineering Units -** (continued)

|**Unit group**|**Unit**|**Enumeration**|
|---|---|---|
|Electric potential or voltage|V (default)|5|
||kV|6|
||mV|124|
|Energy|Wh|18|
||kWh (default)|19|
||MWh|146|
|Power|W|47|
||kW (default)|48|
||MW|49|
||hp|51|
||mW|132|
|Pressure|Pa (default)|53|
||kPa|54|
||bar|55|
||psi|56|
||hPa|133|
||mbar|134|
|Temperature|°C (default)|62|
||°F|64|
|Time|h (default)|71|
||s|72|
|Volumetric flow rate|m<sup>3</sup>/s|85|
||l/s|87|
||m<sup>3</sup>/h (default)|135|
|Fraction of 100|%|98|
|No unit|-|95|

IMPORTANT: The assigned engineering unit retains its latest value when a power cycle or a warm start occurs in the drive. The cold start service resets the engineering unit to the default value. For more information, see <u>2.4.6.2 Warm Start and 2.4.6.3 Cold Start.</u>

### 2.8.2 Custom Units

In certain applications, BACnet objects handle different engineering units where the actual value should not change but the engineering units should be modified with compatible engineering conversions.

iC7 drives have custom units to handle this functionality. For more information on custom objects, see <u>BACnet Objects.</u>

<span id="page-25"></span>

**Table 20: Custom Units**

|**Unit group**|**Unit**|**Enumeration**|
|---|---|---|
|Power|V|5|
||mA|2|
|Volumetric flow rate|m³/s|85|
||l/s|87|
||m³/h (default)|135|

## 2.9 BACnet Control Word and Status Word

### 2.9.1 Control Word

**Table 21: Control Word Bits in BACnet**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0+1|Preset reference selector|00 = Preset Reference 1<br>01 = Preset Reference 2<br>10 = Preset Reference 3<br>11 = Preset Reference 4.|
|2|Reserved (should be kept 0)|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to<br>ensure compatibility with future extensions of the control word.|
|3|No Coast/Coast|0 = Causes the frequency converter immediately to coast the mo-<br>tor.<br>1 = No function.|
|4|Reserved (should be kept 0)|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to<br>ensure compatibility with future extensions of the control word.|
|5|Reserved (should be kept 0)|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to<br>ensure compatibility with future extensions of the control word.|
|6|Start/No Start|0 = Stops the frequency converter and the motor speed ramps<br>down to stop via the selected ramp-down parameter.<br>1 = Allows the frequency converter to start the motor if the other<br>starting conditions have been fulfilled.|
|7|Fault Acknowledge|0 = No function.<br>0→1 = Acknowledge faults.<br>Acknowledge is triggered by the edge when changing from logic<br>0 to logic 1. Faults can only be acknowledged if the trigger condi-<br>tion has been removed and any required acknowledge has been<br>done.|
|8|Reserved (should be kept 0)|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to<br>ensure compatibility with future extensions of the control word.|
|9|Ramp select|0 = Ramp 1 is active.<br>1 = Ramp 2 is active.|

<span id="page-26"></span>

**Table 21: Control Word Bits in BACnet -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|10|Reserved (should be kept 0)|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to<br>ensure compatibility with future extensions of the control word.|
|11|Reverse|0 = Normal running.<br>1 = Reversing.|
|12<br>13<br>14<br>15|User-defined|These bits enable mapping the application functionality of the<br>drive to the control word. Mapping is done through parameters.<br>For details, refer to the application guide.|

### 2.9.2 Status Word

**Table 22: Status Word Bits in BACnet**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Control ready/Control not ready|0 = The device controls are not ready and do not react to process<br>data.<br>1 = The device controls are ready and reacts to process data.|
|1|Frequency converter ready/Frequency con-<br>verter not ready|0 = The frequency converter is not ready for operation. This does<br>not involve faults and warnings as they are indicated in their re-<br>spective bits elsewhere.<br>1 = The frequency converter is ready for operation.|
|2|Coasting/No Coast|0 = The frequency converter has an active coast signal and has re-<br>leased the motor.<br>1 = There are no active coast signals. The drive can start when the<br>start signal is given.|
|3|Fault/No Fault|0 = The frequency converter is not in fault mode.<br>1 = The frequency converter is faulted, and an acknowledge signal<br>is required to re-establish operation.|
|4|Reserved|Reserved.|
|5|Reserved|Reserved.|
|6|Reserved|Reserved.|
|7|Warning/No warning|0 = There are no warnings.<br>1 = A warning has occurred.|
|8|Speed=reference/Speed<>reference|0 = The motor runs, but the present speed is different from the<br>present speed reference. It could, for example, be the case while<br>the speed ramps up/down during start/stop.<br>1 = The present motor speed matches the present speed refer-<br>ence within a given tolerance. The tolerance is product specific.|
|9|Bus control/Local operation|0 = The HMI has taken over the control and the device is right now<br>not reacting to control requests coming from the process data<br>and/or I/Os.<br>1 = The device is controlled and reacting to I/O and process data.|

<span id="page-27"></span>

**Table 22: Status Word Bits in BACnet -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|10|SpeedMonitorActive|0 = The speed monitor is not active (for example, the motor speed<br>is within the defined warning limits).<br>1 = The speed monitor is active (for example, the motor speed ex-<br>ceeds the defined warning limits).|
|11|In operation/No operation|0 = There are no active start requests and the process does not<br>run. The motor is in a coasted state and the motor is not started.<br>1 = The process is running and the motor could be running or<br>starting at any time.|
|12|Reserved|Reserved for intermittent problem.|
|13|Reserved|Reserved.|
|14|Vendor-specific 2.|Vendor-specific 2.|
|15|Vendor-specific 1.|Vendor-specific 1.|

## 2.10 Network Topologies

### 2.10.1 Overview

Communication interface X1/X2 is used for fieldbus connection.

The communication interface in the iC7 drives and power converters has 2 Ethernet ports (X1 and X2) and an embedded switch with 2 Ethernet RJ45 connectors. It has 1 MAC and IP address, and is considered a single device in the network. The communication interface supports 2 network topologies:

- Line topology

- Star topology

### 2.10.2 Line Topology

In many applications, line topology enables simpler cabling and the use of fewer Ethernet switches. Observe network performance and the number of devices in a line topology. Too many devices in a line may exceed network update time limits.

IMPORTANT: When line topology is used, take precautions to avoid timeout in the PLC when more than 8 drives or power converters are installed in series. Each drive or power converter in the network adds a small delay to the communication due to the built-in Ethernet switch. When the update time is too short, the delay can lead to a timeout in the PLC.

IMPORTANT: Using tools such as MyDrive® Insight may influence system performance in a line topology.

<span id="page-28"></span>

**Figure 4: Example of Line Topology**

IMPORTANT: Installing drives or power converters of different current ratings in line topology may result in unwanted fieldbus timeout messages in the event log. Mount the drives or power converters with the longest discharge time first in the line topology. In normal operation, the drives or power converters with bigger current ratings have a longer discharge time.

### 2.10.3 Star Topology

In a star network, all devices are connected to the same switch or switches. Star topology reduces the damage caused by a single cable failure. In a star topology, a single cable failure affects a single device instead of all devices in the network. In many applications, this topology enables simpler cabling depending on the location and distance of the device.

![](_img/p0028-06.png){width=623px}

**Figure 5: Example of Star Topology**

<span id="page-29"></span>
