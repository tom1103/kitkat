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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning. The motor can still be controlled, but with limited perfor-mance.</td></tr>
<tr><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original one when the fieldbus process data returns.</td></tr>
<tr><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
<tr><td>Fault, ramp to coast</td><td>The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.</td></tr>
<tr><td>Fault</td><td>The drive issues a fault and coasts the motor. Motor control is no longer possible.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning. The motor can still be controlled, but with limited perfor-mance.</td></tr>
<tr><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original one when the fieldbus process data returns.</td></tr>
<tr><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
</table>
</div>

<span id="page-32"></span>

**Table 21: Event Descriptions for the Motion Application -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Fault, ramp to coast</td><td>The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.</td></tr>
<tr><td>Fault</td><td>The drive issues a fault and coasts the motor. Motor control is no longer possible.</td></tr>
</table>
</div>

## 4.4 Configuring Fieldbus Protection Settings for the Active Front End Application

When using the iC7 series Active Front End application, the fieldbus profile is selected automatically.

1. Navigate to parameter group Parameters > Protections and Responses > Fieldbus Protections.

2. Configure fieldbus protection settings.

|**Table 22: Fieldbus Protection**|**Setting Parameters for the Active Front End Application<br>**|||
|---|---|---|---|
|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|Fieldbus Fault Response|1304|l<br>No response<br>l<br>Info<br>l<br>Warning<br>l<br>Fault (default)<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the behavior when a fieldbus<br>fault, for example, loss of I/O connec-<br>tion occurs.|
|No Fieldbus Connection<br>Response|1305|l<br>No response (default)<br>l<br>Info<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response if there is no field-<br>bus connection.|
|Process Data Timeout<br>Response|1306|l<br>No response<br>l<br>Info (default)<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response to a process data<br>timeout.|
|Process Data Timeout<br>Delay|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set a delay for the triggering of the<br>Process Data Timeout event. If process<br>data has not been updated within this<br>delay time the event is triggered.|

<span id="page-33"></span>

**Table 22: Fieldbus Protection Setting Parameters for the Active Front End Application -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Parameter number</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Fieldbus Watchdog Response</td><td>5244</td><td>• No response<br>• Info<br>• Warning (default)<br>• Fault<br>• Fault, open MCB<br>See Table 23 for descriptions of the events.</td><td>Select the converter response for the fieldbus watchdog event.</td></tr>
<tr><td>Fieldbus Watchdog Delay</td><td>5245</td><td>0.0–3000.0 s<br>(Default value: 5.00 s)</td><td>Set a delay for activating the fieldbus watchdog event.</td></tr>
<tr><td>Fieldbus Watchdog Start Delay</td><td>5246</td><td>0.0–3000.0 s<br>(Default value: 30.00 s)</td><td>Set a startup delay time for activat-ing the fieldbus watchdog event. The counter starts when the converter wakes up.</td></tr>
</table>
</div>

**Table 23: Event Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>No response</td><td>–</td></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive or power converter issues a warning.</td></tr>
<tr><td>Fault</td><td>The drive or power converter issues a fault and stops modulation.</td></tr>
<tr><td>Fault, open MCB</td><td>The drive or power converter issues a fault, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Parameter number</strong></th><th><strong>Unit</strong></th><th><strong>Range</strong></th></tr>
<tr><td>Nominal Speed</td><td>402</td><td>[RPM]</td><td>0–100000</td></tr>
<tr><td>Positive Speed Limit</td><td>1729</td><td>[RPM]</td><td>0–35400</td></tr>
<tr><td>Negative Speed Limit</td><td>1728</td><td>[RPM]</td><td>-35400–0</td></tr>
</table>
</div>

For some applications, reversing is not wanted.

![](_img/p0034-04.png){width=682px}

**Figure 8: Example of Fieldbus Speed Reference in iC7-Automation**

### 4.6.2 Active Front End Application

For the Active Front End application, the Main Reference [REF] and Main Actual Value [MAV] are tied to the DC-link voltage of the converter. Both of these signals are interfaced as 32-bit floating-point values. They are expressed in % of the Grid Nominal Voltage parameter (parameter number 6537).

<span id="page-35"></span>
