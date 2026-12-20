# 4 Configuration

## 4.1 Selecting the Fieldbus Profile

For more information about the available profiles for the application in use, see Communication Profiles and Objects.

1. Navigate to Parameters > Control Places > Fieldbus Control > Fieldbus Profile.

2. Select the fieldbus profile.

The selection affects the interpretation of the control word and status word. Selecting a profile may also automatically set specific values for certain parameters or affect control schemes. For details, refer to the application guide.

## 4.2 Configuring Fieldbus Protection Settings for the Industry Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

**Table 18: Fieldbus Protection Setting Parameters for the Industry Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|

<span id="page-30"></span>

**Table 18: Fieldbus Protection Setting Parameters for the Industry Application -** (continued)

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place|112|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 19: Event Descriptions for the Industry Application**

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning. The motor can still be controlled, but with limited perfor-<br>mance.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control<br>Place - Persistent|The drive issues a warning, and the control place changes to the selected alternative while<br>the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

## 4.3 Configuring Fieldbus Protection Settings for the Motion Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

<span id="page-31"></span>

**Table 20: Fieldbus Protection Setting Parameters for the Motion Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place|112|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 21: Event Descriptions for the Motion Application**

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning. The motor can still be controlled, but with limited perfor-<br>mance.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place - Persistent|the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|

<span id="page-32"></span>

**Table 21: Event Descriptions for the Motion Application -** (continued)

|**Value**|**Description**|
|---|---|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

## 4.4 Configuring Fieldbus Protection Settings for the Active Front End Application

When using the iC7 series Active Front End application, the fieldbus profile is selected automatically.

1. Navigate to parameter group Parameters > Protections and Responses > Fieldbus Protections.

2. Configure fieldbus protection settings.

|**Table 22: Fieldbus Protection**|**Setting Parame**|**ters for the Active Front End Application**<br>||
|---|---|---|---|
|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|Fieldbus Fault Response|1304|l<br>No response<br>l<br>Info<br>l<br>Warning<br>l<br>Fault (default)<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the behavior when a fieldbus<br>fault, for example, loss of I/O connec-<br>tion occurs.|
|No Fieldbus Connection<br>Response|1305|l<br>No response (default)<br>l<br>Info<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response if there is no field-<br>bus connection.|
|Process Data Timeout<br>Response|1306|l<br>No response<br>l<br>Info (default)<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response to a process data<br>timeout.|
|Process Data Timeout<br>Delay|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set a delay for the triggering of the<br>Process Data Timeout event. If process<br>data has not been updated within this<br>delay time the event is triggered.|

<span id="page-33"></span>

**Table 22: Fieldbus Protection Setting Parameters for the Active Front End Application -** (continued)

|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Watchdog<br>Response|5244|l<br>No response<br>l<br>Info<br>l<br>Warning (default)<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the converter response for the<br>fieldbus watchdog event.|
|Fieldbus Watchdog Delay|5245|0.0–3000.0 s<br>(Default value: 5.00 s)|Set a delay for activating the fieldbus<br>watchdog event.|
|Fieldbus Watchdog Start<br>Delay|5246|0.0–3000.0 s<br>(Default value: 30.00 s)|Set a startup delay time for activat-<br>ing the fieldbus watchdog event. The<br>counter starts when the converter<br>wakes up.|
|**able 23: Event Descriptions**<br>**Value**|**Descript**|**ion**||
|No response|–|||
|Info|The even|t is logged in the event log.||
|Warning|The drive|or power converter issues a warning.||
|Fault|The drive|or power converter issues a fault and st|ops modulation.|
|Fault, open MCB|The drive<br>breaker.|or power converter issues a fault, stops|modulation, and opens the main circuit|

**Table 23: Event Descriptions**

## 4.5 EtherCAT Subdevice Information File

To configure a EtherCAT master, the configuration tool needs an EtherCAT Subdevice Information (ESI) file for each type of device in the network. The ESI file is an XML file containing the necessary device description information for a given device.

[Download the ESI files for the iC7 series from https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-](https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/) <u>[files/. Check that the ESI file version is compatible with the firmware and application version used in the product.](https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/)</u>

## 4.6 Reference Handling

### 4.6.1 Industry and Motion Applications

The speed reference is scaled as a normalized relative value in percent (N2). The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

<span id="page-34"></span>

**Table 24: Reference Handling Parameters**

|**Parameter**|**Parameter number**|**Unit**|**Range**|
|---|---|---|---|
|Nominal Speed|402|[RPM]|0–100000|
|Positive Speed Limit|1729|[RPM]|0–35400|
|Negative Speed Limit|1728|[RPM]|-35400–0|

For some applications, reversing is not wanted.

![](_img/p0034-04.png){width=682px}

**Figure 8: Example of Fieldbus Speed Reference in iC7-Automation**

### 4.6.2 Active Front End Application

For the Active Front End application, the Main Reference [REF] and Main Actual Value [MAV] are tied to the DC-link voltage of the converter. Both of these signals are interfaced as 32-bit floating-point values. They are expressed in % of the Grid Nominal Voltage parameter (parameter number 6537).

<span id="page-35"></span>
