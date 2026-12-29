# 2 Overview

## 2.1 BACnet/IP Features and Technical Data

Fieldbus options for iC7 are integrated in the control board. Fieldbuses are enabled on communication interfaces X1 and X2 only. Fieldbus protocols can be selected in the configurator when ordering a drive, or alternatively, they can be activated later. When ordering a drive with BACnet IP OS7BI, it is possible to switch between all available Ethernet-based protocols.

BACnet (Building Automation and Control Networks) is a communication protocol standard designed for building automation and control systems that enable the seamless integration of products from different manufacturers.

BACnet facilitates the integration of diverse building systems from various manufacturers, leading to enhanced energy efficiency, improved performance, and greater occupant comfort. Its scalable and reliable protocol makes it a user-friendly and economical choice for building automation. The primary application for BACnet is in building management systems (BMS) to control and monitor a wide range of heating, ventilation, air-conditioning (HVAC), and other building automation devices, allowing facility managers and building owners to manage their systems efficiently from a unified platform.

**Table 3: Technical Data**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Feature</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td>Protocol name</td><td>BACnet/IP</td></tr>
<tr><td>Governing standards</td><td>ANSI/ASHRAE Standard 135-2024</td></tr>
<tr><td>Transport protocol</td><td>UDP/IP</td></tr>
<tr><td>Default BACnet/IP port</td><td>47808 (0xBAC0)</td></tr>
<tr><td>BACnet protocol revision</td><td>24</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>BIBB</strong></th><th><strong>Abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Data Sharing Read Property-B</td><td>DS-RP-B</td><td>Retrieve the value of a property from a device.</td></tr>
<tr><td>Data Sharing Read Property Multiple-B</td><td>DS-RPM-B</td><td>Retrieve the value of multiple properties from a device with in 1 request.</td></tr>
</table>
</div>

<span id="page-13"></span>

**Table 4: Supported Data Sharing BIBBs -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>BIBB</strong></th><th><strong>Abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Data Sharing Write Property-B</td><td>DS-WP-B</td><td>Writes the value of a property to a device.</td></tr>
<tr><td>Data Sharing Write Property Multiple-B</td><td>DS-WPM-B</td><td>Write the value to multiple properties to a device with in 1 re-quest.</td></tr>
</table>
</div>

**Table 5: Supported Device and Network Management BIBBs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>BIBB</strong></th><th><strong>Abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Device Management - Dynamic Device Binding B</td><td>DM-DDB-B</td><td>Responds to Who-Is with I-am.<br>The I-Am service can be sent without receiving a Who-Is request, depending on the I-Am Service parameter setting. When config-ured to Power-Up or Continuously, the device automatically sends an I-Am message at startup or periodically every 60 s, respectively.</td></tr>
<tr><td>Device Management Dynamic Object Bind-ing B</td><td>DM-DOB-B</td><td>Responds to I-Have.</td></tr>
<tr><td>Device Management Device Communica-tion Control-B</td><td>DM-DCC-B</td><td>Supports Disable initialization and Enable with an optional pass-word.</td></tr>
<tr><td>Device Management UTC Time Synchronization-B</td><td>DM-UTC-B</td><td>Supports UTC time synchronization with time offset and daylight saving with an optional password.</td></tr>
<tr><td>Device Management Reinitialize Device-B</td><td>DM-RD-B</td><td>Supports cold start, warm start, and Activate Changes with an op-tional password.</td></tr>
<tr><td>Device Management Time Synchronization-B</td><td>DM-TS-B</td><td>Supports time synchronization with an optional password.</td></tr>
<tr><td>Network Management-BBMD-B</td><td>NM-BBMDC-B</td><td>Distributes BACnet broadcasts across multiple IP subnets.</td></tr>
<tr><td>Network Management-Foreign Device Registration-A</td><td>NM-FDR-A</td><td>Allows a remote device to register with a BBMD and communicate across IP subnets.</td></tr>
<tr><td>Device Management-Dynamic Device Binding-A</td><td>DM-DDB-A</td><td>Seeks information about device attributes of other devices and in-terprets device announcements.</td></tr>
</table>
</div>

**Table 6: Supported Scheduling BIBBs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>BIBB</strong></th><th><strong>Abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Scheduling-Internal-B</td><td>SCHED-I-B</td><td>Automatically control and update objects within the same device based on configured weekly and exception schedules.</td></tr>
</table>
</div>

**Table 7: Supported Alarm and Event Management BIBBs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>BIBB</strong></th><th><strong>Abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Alarm and Event Management Notification-Internal-B</td><td>AE-N-I-B</td><td>Generates and reports alarms/events from locally monitored BAC-net objects.</td></tr>
<tr><td>Alarm and Event Management Acknowledge-B</td><td>AE-ACK-B</td><td>Processes and records acknowledgment of BACnet alarms and events.</td></tr>
<tr><td>Alarm and Event Management Information-B</td><td>AE-INFO-B</td><td>Provides current BACnet alarm and event status information to re-questing devices.</td></tr>
<tr><td>Alarm and Event Management Config-urable Recipient Lists-B</td><td>AE-CRL-B</td><td>Supports dynamic configuration of BACnet alarm and event notifi-cation recipients.</td></tr>
</table>
</div>

<span id="page-14"></span>

**Table 8: Supported Trending BIBBs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>BIBB</strong></th><th><strong>Abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Trending-Automated Trend Retrieval-B</td><td>T-ATR-B</td><td>Notifies the A device that a trending buffer has acquired a prede-termined number of data samples.</td></tr>
<tr><td>Trending-Viewing and Modifying Trends-Internal-B</td><td>T-VMT-I-B</td><td>Collects the trend log data records in an internal buffer.</td></tr>
</table>
</div>

## 2.3 BACnet Segmentation

To provide for messages that are longer than the maximum length supported by a communications network, or by the sending or receiving device, BACnet provides a method to perform application layer segmentation. In BACnet, only Confirmed-Request and Complex ACK messages may be segmented.

**Table 9: BACnet Message Specifications**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Maximum APDU length</td><td>1476 bytes</td><td>Specifies the maximum length for application protocol data units.</td></tr>
<tr><td>Maximum segments ac-cepted</td><td>4</td><td>Specifies the maximum number of segments transmitted in a Confirmed-Re-quest or Complex ACK message.</td></tr>
<tr><td>Proposed window size</td><td>4</td><td>Specifies the maximum segmentation window size acceptable to a requester sending a segmented BACnet-Confirmed-Request-PDU.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Properties</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>1</td><td>Present_Value</td><td>R</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>2</td><td>Date_List</td><td>W</td><td>NULL</td><td>0–50 date entries</td></tr>
<tr><td>3</td><td>Description</td><td>W</td><td>Default Calendar Object 0</td><td>0–255 characters</td></tr>
<tr><td>4</td><td>Object identifier</td><td>R</td><td>{Calendar,0}</td><td>Not applicable</td></tr>
<tr><td>5</td><td>Object name</td><td>W</td><td>Calendar Object 0</td><td>1–50 characters<sup>(2)</sup></td></tr>
<tr><td>6</td><td>Property list</td><td>R</td><td>present-value, date list, description</td><td>Not applicable</td></tr>
<tr><td>7</td><td>Object type</td><td>R</td><td>Calendar</td><td>Not applicable</td></tr>
</table>
</div>

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

**Table 11: Schedule Object Properties**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>1</td><td>Description</td><td>W</td><td>Default Schedule Object X<sup>(2)(2)</sup></td><td>0–255 characters</td></tr>
<tr><td>2</td><td>Effective period</td><td>W</td><td>Start Date = Any Date, End Date = Any Date</td><td>Not applicable</td></tr>
<tr><td>3</td><td>Exception schedule</td><td>W</td><td>(([1] (calendar,0),((00:00:00.00,[0] NULL)),16))</td><td>0–12 entries per day<br>0–12 list of time values</td></tr>
<tr><td>4</td><td>List of object property references</td><td>W</td><td>NULL</td><td>Real, Enumerated data type of Same Drive Object Instances Present Value</td></tr>
<tr><td>5</td><td>Object identifier</td><td>R</td><td>{Schedule,0}</td><td>Not applicable</td></tr>
<tr><td>6</td><td>Object name</td><td>W</td><td>Schedule Object X<sup>(2)</sup></td><td>0–50 characters<sup>(2)</sup></td></tr>
<tr><td>7</td><td>Object type</td><td>R</td><td>Schedule</td><td>Not applicable</td></tr>
<tr><td>8</td><td>Out of service</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>9</td><td>Present value</td><td>R</td><td>NULL</td><td>Not applicable</td></tr>
<tr><td>10</td><td>Priority for writing</td><td>W</td><td>16 (Default)</td><td>1–16</td></tr>
<tr><td>11</td><td>Property list</td><td>R</td><td>Present-value, out-of-service, schedule-default, effective-period, priority-for-writing, status-flags, re-liability, list-of-object-property-ref-erences, description, weekly-schedule, exception-schedule, write-every-scheduled-action</td><td>Not applicable</td></tr>
</table>
</div>

<span id="page-16"></span>

**Table 11: Schedule Object Properties -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>12</td><td>Reliability</td><td>R</td><td>0 (No Fault Detected)</td><td>Not applicable</td></tr>
<tr><td>13</td><td>Schedule default</td><td>W</td><td>0 (NULL)</td><td>Not applicable</td></tr>
<tr><td>14</td><td>Status flags</td><td>R</td><td>IN_ALARM - False<br>FAULT - False<br>OVERRIDDEN - False OUT_OF_SERVICE - False</td><td>Not applicable</td></tr>
<tr><td>15</td><td>Weekly schedule</td><td>W</td><td>All 7 days</td><td>0–12 entries per day</td></tr>
<tr><td>16</td><td>Write every scheduled action</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
</table>
</div>

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

### 2.4.4 Alarm and Event Management Notification

BACnet alarm and event management provides a standardized mechanism for monitoring BACnet object properties, detecting abnormal conditions, generating notifications, and supporting alarm acknowledgment and event tracking. It enables centralized visibility of system conditions and timely response to operational issues. Supporting services such as Dynamic Device Binding (DM-DDB-A) help establish the communication required for the exchange of alarm and event notifications.

**Table 12: Event Enrollment Object Properties**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>1</td><td>Acked_Transitions</td><td>R</td><td>To-Offnormal - True<br>To-Fault - True<br>To-Normal - True</td><td>Not applicable</td></tr>
<tr><td>2</td><td>Description</td><td>W</td><td>Default Event Enrollment Object 0</td><td>0–255 characters</td></tr>
<tr><td>3</td><td>Event_Detection_En able</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>4</td><td>Event_Enable</td><td>W</td><td>To-Offnormal - False<br>To-Fault - False<br>To-Normal - False</td><td>Not applicable</td></tr>
<tr><td>5</td><td>Event_Parameters</td><td>W</td><td>Choice: None</td><td>Out_Of_Range, Change_Of_State, Buffer_Ready</td></tr>
<tr><td>6</td><td>Event_State</td><td>R</td><td>0 (Normal)</td><td>0 (Normal)</td></tr>
<tr><td>7</td><td>Event_Time_Stamps</td><td>R</td><td>To-Offnormal - ((Thursday, 1-January-1970),01:00:00.00)<br>To-Fault - ((Thursday, 1-January-1970),01:00:00.00)<br>To-Normal - ((Thursday, 1-January-1970),01:00:00.00))</td><td>Not applicable</td></tr>
<tr><td>8</td><td>Event_Type</td><td>R</td><td>20 → None</td><td>Not applicable</td></tr>
<tr><td>9</td><td>Notification_Class</td><td>W</td><td>1</td><td>0–6</td></tr>
</table>
</div>

<span id="page-17"></span>

**Table 12: Event Enrollment Object Properties -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>10</td><td>Notify_Type</td><td>W</td><td>1 (Event)</td><td>ALARM (0), or EVENT (1) or ACK_NOTIFICATION (2)</td></tr>
<tr><td>11</td><td>Object identifier</td><td>R</td><td>{Event_Enrollment,0}</td><td>Not applicable</td></tr>
<tr><td>12</td><td>Object name</td><td>W</td><td>Event Enrollment Object 0</td><td>1–50 characters<sup>(2)</sup></td></tr>
<tr><td>13</td><td>Object type</td><td>R</td><td>Event Enrollment</td><td>Not applicable</td></tr>
<tr><td>14</td><td>Object_Property_Re ference</td><td>W</td><td>AnalogValue 1, PresentValue</td><td>Present value of Analog Input Object, Analog Output object, and Analog Value Object<br>Present value of Binary Input Object, Binary Output Object, and Binary Value Object Log buffer of the Trend Log Object</td></tr>
<tr><td>15</td><td>Property list</td><td>R</td><td>Event-detection-enable, event-type, notify-type, event-state, object-property-ref-erence, event-enable, acked-transitions, notification-class, event-time-stamps, reli-ability, status-flags, event-parameters, de-scription</td><td>Not applicable</td></tr>
<tr><td>16</td><td>Reliability</td><td>R</td><td>0 → NoFaultDetected</td><td>Not applicable</td></tr>
<tr><td>17</td><td>Status_Flags</td><td>R</td><td>IN_ALARM – False<br>FAULT – False<br>OVERRIDDEN – False<br>OUT_OF_SERVICE - False</td><td>Not applicable</td></tr>
</table>
</div>

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

**Table 13: Notification Class Object Properties**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>1</td><td>Ack_Required</td><td>W</td><td>To-Offnormal - False<br>To-Fault - False<br>To-Normal - False</td><td>FALSE or True</td></tr>
<tr><td>2</td><td>Description</td><td>W</td><td>Default Notification Class Object 0</td><td>0–255 characters</td></tr>
<tr><td>3</td><td>Object identifier</td><td>R</td><td>NotificationClass,0</td><td>Not applicable</td></tr>
<tr><td>4</td><td>Object name</td><td>W</td><td>Notification Class Object 0</td><td>1–50 characters<sup>(2)</sup></td></tr>
<tr><td>5</td><td>Object type</td><td>R</td><td>Notification Class</td><td>Not applicable</td></tr>
<tr><td>6</td><td>Priority</td><td>W</td><td>To-Offnormal - 0<br>To-Fault - 0<br>To-Normal - 0</td><td>To-Offnormal - 0–255<br>To-Fault - 0–255<br>To-Normal - 0–255</td></tr>
</table>
</div>

<span id="page-18"></span>

**Table 13: Notification Class Object Properties -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>7</td><td>Property list</td><td>R</td><td>priority, ack-required, recipient-list, de-scription</td><td>Not applicable</td></tr>
<tr><td>8</td><td>Recipient_List</td><td>W</td><td>Null</td><td>0–8 recipients</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>1</td><td>Buffer_Size</td><td>R</td><td>750 Records</td><td>Not applicable</td></tr>
<tr><td>2</td><td>Description</td><td>W</td><td>Logging Device object for BACnet properties</td><td>0–255 characters</td></tr>
<tr><td>3</td><td>Enable</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>4</td><td>Event_State</td><td>R</td><td>0 (Normal)</td><td>Not applicable</td></tr>
<tr><td>5</td><td>Log_Buffer</td><td>R</td><td>Empty</td><td>750 records</td></tr>
<tr><td>6</td><td>Log_Device_Object_Pro perty</td><td>W</td><td>AnalogValue,1, PresentValue</td><td>Present value of Analog Input, Analog Output, Analog Value, Binary Input, Bi-nary Output, or Binary Value object.</td></tr>
<tr><td>7</td><td>Log_Interval</td><td>W</td><td>100 (1 s)</td><td>100–100000000</td></tr>
</table>
</div>

<span id="page-19"></span>

**Table 14: Trend Log Properties -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Serial number</strong></th><th><strong>Object property</strong></th><th><strong>Access</strong><sup>(1)</sup></th><th><strong>Default value</strong></th><th><strong>Range</strong></th></tr>
<tr><td>8</td><td>Logging_Type</td><td>W</td><td>0 (Polled)</td><td>Polled</td></tr>
<tr><td>9</td><td>Object identifier</td><td>R</td><td>TrendLog, 0</td><td>Not applicable</td></tr>
<tr><td>10</td><td>Object name</td><td>W</td><td>Trend Log Object 0</td><td>1–50 characters<sup>(2)</sup></td></tr>
<tr><td>11</td><td>Object type</td><td>R</td><td>Trendlog</td><td>Not applicable</td></tr>
<tr><td>12</td><td>Property list</td><td>R</td><td>(Event-state, buffer-size, logging-type, status-flags, total-record-count, record-count, enable, stop-when-full, log-buffer, description, log-interval, start-time, stop-time, log-device-ob-ject-property)</td><td>Not applicable</td></tr>
<tr><td>13</td><td>Record_Count</td><td>W</td><td>0</td><td>0</td></tr>
<tr><td>14</td><td>Start_Time</td><td>W</td><td>..* * / ::. (Not configured)</td><td>Not applicable</td></tr>
<tr><td>15</td><td>Status_Flags</td><td>R</td><td>IN_ALARM – False<br>FAULT – False<br>OVERRIDDEN – False OUT_OF_SERVICE - False</td><td>Not applicable</td></tr>
<tr><td>16</td><td>Stop_Time</td><td>W</td><td>..* * / ::. (Not configured)</td><td>Not applicable</td></tr>
<tr><td>17</td><td>Stop_When_Full</td><td>W</td><td>FALSE</td><td>FALSE or TRUE</td></tr>
<tr><td>18</td><td>Total_Record_Count</td><td>R</td><td>0</td><td>Not applicable</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index number or parameter group</strong></th><th><strong>Parameter name</strong></th></tr>
<tr><td>10.3.7.2.1</td><td>BACnet Device Instance</td></tr>
<tr><td>10.3.7.2.13</td><td>BACnet/IP UDP Port</td></tr>
<tr><td>10.2.3 Ethernet Interface X1/X2 Setting</td><td>IPv4 Addressing Method</td></tr>
<tr><td>10.2.3 Ethernet Interface X1/X2 Setting</td><td>Actual IPv4 Address</td></tr>
<tr><td>10.2.3 Ethernet Interface X1/X2 Setting</td><td>Actual IPv4 Subnet Mask</td></tr>
<tr><td>10.2.3 Ethernet Interface X1/X2 Setting</td><td>Actual IPv4 Gateway Address</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Property</strong></th><th><strong>Access</strong></th><th><strong>Default value</strong></th><th><strong>Configured value</strong></th></tr>
<tr><td>BACnet_IP_Mode</td><td>W</td><td>Normal</td><td>Normal</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Property</strong></th><th><strong>Access</strong></th><th><strong>Default value</strong></th><th><strong>Configured value</strong></th></tr>
<tr><td>BACnet_IP_Mode</td><td>R</td><td>–</td><td>FOREIGN Device</td></tr>
<tr><td>BBMD_Broadcast_Distribution_Table</td><td>W</td><td>–</td><td>See Figure 3.</td></tr>
<tr><td>BBMD_Foreign_Device_Table</td><td>R</td><td>–</td><td>See Figure 3.</td></tr>
<tr><td>BBMD_Accept_FD_Registrations</td><td>W</td><td>–</td><td>See Figure 3.</td></tr>
</table>
</div>

![](_img/p0022-10.png){width=701px}

<span id="page-23"></span>

**Table 18: Network Port Objects for Foreign Devices -** (continued)

![](_img/p0023-02.png){width=698px}

**Figure 3: Example of a Foreign Device with BBMD in a Three-Network Environment**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>BBMD</td><td>2</td><td>Normal device</td></tr>
<tr><td>3</td><td>FD</td><td>4</td><td>Unicast</td></tr>
<tr><td>5</td><td>Broadcast</td><td>6</td><td>"Who is" via Unicast</td></tr>
</table>
</div>

## 2.8 Engineering Units

### 2.8.1 Standard Engineering Units

BACnet uses a standardized set of engineering units to represent physical quantities. These units are defined in the BACnet standard and are used to ensure consistent data exchange between different devices and systems.

In iC7 drives with BACnet, it is possible to change the units to compatible units through the BACnet client.

**Table 19: Standard Engineering Units**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Unit group</strong></th><th><strong>Unit</strong></th><th><strong>Enumeration</strong></th></tr>
<tr><td rowspan="2">Rotational speed and frequency</td><td>RPM</td><td>104</td></tr>
<tr><td>Hz</td><td>27</td></tr>
<tr><td rowspan="2">Electric current</td><td>mA</td><td>2</td></tr>
<tr><td>A (default)</td><td>3</td></tr>
</table>
</div>

<span id="page-24"></span>

**Table 19: Standard Engineering Units -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Unit group</strong></th><th><strong>Unit</strong></th><th><strong>Enumeration</strong></th></tr>
<tr><td rowspan="3">Electric potential or voltage</td><td>V (default)</td><td>5</td></tr>
<tr><td>kV</td><td>6</td></tr>
<tr><td>mV</td><td>124</td></tr>
<tr><td rowspan="3">Energy</td><td>Wh</td><td>18</td></tr>
<tr><td>kWh (default)</td><td>19</td></tr>
<tr><td>MWh</td><td>146</td></tr>
<tr><td rowspan="5">Power</td><td>W</td><td>47</td></tr>
<tr><td>kW (default)</td><td>48</td></tr>
<tr><td>MW</td><td>49</td></tr>
<tr><td>hp</td><td>51</td></tr>
<tr><td>mW</td><td>132</td></tr>
<tr><td rowspan="6">Pressure</td><td>Pa (default)</td><td>53</td></tr>
<tr><td>kPa</td><td>54</td></tr>
<tr><td>bar</td><td>55</td></tr>
<tr><td>psi</td><td>56</td></tr>
<tr><td>hPa</td><td>133</td></tr>
<tr><td>mbar</td><td>134</td></tr>
<tr><td rowspan="2">Temperature</td><td>°C (default)</td><td>62</td></tr>
<tr><td>°F</td><td>64</td></tr>
<tr><td rowspan="2">Time</td><td>h (default)</td><td>71</td></tr>
<tr><td>s</td><td>72</td></tr>
<tr><td rowspan="3">Volumetric flow rate</td><td>m<sup>3</sup>/s</td><td>85</td></tr>
<tr><td>l/s</td><td>87</td></tr>
<tr><td>m<sup>3</sup>/h (default)</td><td>135</td></tr>
<tr><td>Fraction of 100</td><td>%</td><td>98</td></tr>
<tr><td>No unit</td><td>-</td><td>95</td></tr>
</table>
</div>

IMPORTANT: The assigned engineering unit retains its latest value when a power cycle or a warm start occurs in the drive. The cold start service resets the engineering unit to the default value. For more information, see <u>2.4.6.2 Warm Start and 2.4.6.3 Cold Start.</u>

### 2.8.2 Custom Units

In certain applications, BACnet objects handle different engineering units where the actual value should not change but the engineering units should be modified with compatible engineering conversions.

iC7 drives have custom units to handle this functionality. For more information on custom objects, see <u>BACnet Objects.</u>

<span id="page-25"></span>

**Table 20: Custom Units**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Unit group</strong></th><th><strong>Unit</strong></th><th><strong>Enumeration</strong></th></tr>
<tr><td rowspan="2">Power</td><td>V</td><td>5</td></tr>
<tr><td>mA</td><td>2</td></tr>
<tr><td rowspan="3">Volumetric flow rate</td><td>m³/s</td><td>85</td></tr>
<tr><td>l/s</td><td>87</td></tr>
<tr><td>m³/h (default)</td><td>135</td></tr>
</table>
</div>

## 2.9 BACnet Control Word and Status Word

### 2.9.1 Control Word

**Table 21: Control Word Bits in BACnet**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0+1</td><td>Preset reference selector</td><td>00 = Preset Reference 1<br>01 = Preset Reference 2<br>10 = Preset Reference 3<br>11 = Preset Reference 4.</td></tr>
<tr><td>2</td><td>Reserved (should be kept 0)</td><td>Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure compatibility with future extensions of the control word.</td></tr>
<tr><td>3</td><td>No Coast/Coast</td><td>0 = Causes the frequency converter immediately to coast the mo-tor.<br>1 = No function.</td></tr>
<tr><td>4</td><td>Reserved (should be kept 0)</td><td>Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure compatibility with future extensions of the control word.</td></tr>
<tr><td>5</td><td>Reserved (should be kept 0)</td><td>Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure compatibility with future extensions of the control word.</td></tr>
<tr><td>6</td><td>Start/No Start</td><td>0 = Stops the frequency converter and the motor speed ramps down to stop via the selected ramp-down parameter.<br>1 = Allows the frequency converter to start the motor if the other starting conditions have been fulfilled.</td></tr>
<tr><td>7</td><td>Fault Acknowledge</td><td>0 = No function.<br>0 → 1 = Acknowledge faults.<br>Acknowledge is triggered by the edge when changing from logic 0 to logic 1. Faults can only be acknowledged if the trigger condi-tion has been removed and any required acknowledge has been done.</td></tr>
<tr><td>8</td><td>Reserved (should be kept 0)</td><td>Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure compatibility with future extensions of the control word.</td></tr>
<tr><td>9</td><td>Ramp select</td><td>0 = Ramp 1 is active.<br>1 = Ramp 2 is active.</td></tr>
</table>
</div>

<span id="page-26"></span>

**Table 21: Control Word Bits in BACnet -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Reserved (should be kept 0)</td><td>Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure compatibility with future extensions of the control word.</td></tr>
<tr><td>11</td><td>Reverse</td><td>0 = Normal running.<br>1 = Reversing.</td></tr>
<tr><td>12</td><td rowspan="4">User-defined</td><td rowspan="4">These bits enable mapping the application functionality of the drive to the control word. Mapping is done through parameters. For details, refer to the application guide.</td></tr>
<tr><td>13</td></tr>
<tr><td>14</td></tr>
<tr><td>15</td></tr>
</table>
</div>

### 2.9.2 Status Word

**Table 22: Status Word Bits in BACnet**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Control ready/Control not ready</td><td>0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and reacts to process data.</td></tr>
<tr><td>1</td><td>Frequency converter ready/Frequency con-verter not ready</td><td>0 = The frequency converter is not ready for operation. This does not involve faults and warnings as they are indicated in their re-spective bits elsewhere.<br>1 = The frequency converter is ready for operation.</td></tr>
<tr><td>2</td><td>Coasting/No Coast</td><td>0 = The frequency converter has an active coast signal and has re-leased the motor.<br>1 = There are no active coast signals. The drive can start when the start signal is given.</td></tr>
<tr><td>3</td><td>Fault/No Fault</td><td>0 = The frequency converter is not in fault mode.<br>1 = The frequency converter is faulted, and an acknowledge signal is required to re-establish operation.</td></tr>
<tr><td>4</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>5</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>6</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>7</td><td>Warning/No warning</td><td>0 = There are no warnings.<br>1 = A warning has occurred.</td></tr>
<tr><td>8</td><td>Speed=reference/Speed&lt;&gt;reference</td><td>0 = The motor runs, but the present speed is different from the present speed reference. It could, for example, be the case while the speed ramps up/down during start/stop.<br>1 = The present motor speed matches the present speed refer-ence within a given tolerance. The tolerance is product specific.</td></tr>
<tr><td>9</td><td>Bus control/Local operation</td><td>0 = The HMI has taken over the control and the device is right now not reacting to control requests coming from the process data and/or I/Os.<br>1 = The device is controlled and reacting to I/O and process data.</td></tr>
</table>
</div>

<span id="page-27"></span>

**Table 22: Status Word Bits in BACnet -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>SpeedMonitorActive</td><td>0 = The speed monitor is not active (for example, the motor speed is within the defined warning limits).<br>1 = The speed monitor is active (for example, the motor speed ex-ceeds the defined warning limits).</td></tr>
<tr><td>11</td><td>In operation/No operation</td><td>0 = There are no active start requests and the process does not run. The motor is in a coasted state and the motor is not started.<br>1 = The process is running and the motor could be running or starting at any time.</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved for intermittent problem.</td></tr>
<tr><td>13</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>14</td><td>Vendor-specific 2.</td><td>Vendor-specific 2.</td></tr>
<tr><td>15</td><td>Vendor-specific 1.</td><td>Vendor-specific 1.</td></tr>
</table>
</div>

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
