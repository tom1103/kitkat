# 6 Troubleshooting

## 6.1 Identifying a Unit

The winking function makes the fieldbus indicator LEDs flash yellow to make it easy to identify a unit. The function is enabled in MyDrive® Insight.

1. In MyDrive® Insight, click the device name in live mode.

2. Select _Device Status_ .

3. To activate or deactivate the feature, click the toggle switch.

![](_img/p0040-07.png){width=638px}

See 6.2 <u>Fieldbus Indicator LEDs</u> for more information on interpreting the LED signals and where the LEDs are located.

## 6.2 Fieldbus Indicator LEDs

There are 3 LEDs (X1, X2, and ST) on the top right corner of the control panel. The LED labeled X1 shows the network status and the LED labeled ST shows the BACnet protocol related status.

![](_img/p0040-11.png){width=682px}

**Figure 5: Fieldbus Indicator LEDs on Control Panel**

<span id="page-41"></span>

**Table 37: Fieldbus Indicator LED Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>LED label</strong></th><th rowspan="2"><strong>Description</strong></th></tr>
<tr><td><strong>RS-485 link status (X1)</strong></td><td><strong>BACnet protocol status (ST)</strong></td></tr>
<tr><td>Off</td><td>Off</td><td>Cable break, open circuit, short circuit, controller not in Run mode.</td></tr>
<tr><td>Red</td><td>Red</td><td>Wrong configuration due to, for example, baud rate mismatch or parity mis-match.</td></tr>
<tr><td>Green</td><td>Red</td><td>Communication integrity error due to, for example, an error in the CRC calcula-tion.</td></tr>
<tr><td>Green</td><td>Red blink</td><td>Invalid BACnet request due to, for example, the entity does not exist or access is denied.</td></tr>
<tr><td>Green</td><td>Green blink</td><td>The master is not polling at the specified rate.</td></tr>
<tr><td>Green</td><td>Green</td><td>DUT is communicating successfully.</td></tr>
</table>
</div>

## 6.3 Occurrences

An occurrence refers to a specific event or condition detected or reported by the device that is communicated across the fieldbus network to other devices or systems. Occurrences are often associated with faults or warnings.

The active faults and warnings are shown on the control panel and in MyDrive® Insight. Warnings are reset automatically when the cause for the warning is cleared. Faults stop the motor and require a manual reset. Once the issue is fixed, use the control panel, MyDrive® Insight, fieldbus, or a digital input to reset the fault.

The occurrences for iC7 BACnet MS/TP devices are listed in Table 38.

**Table 38: Occurrences in iC7 drives with BACnet MS/TP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Occurrence</strong></th><th><strong>Configurable</strong></th><th><strong>Value</strong></th></tr>
<tr><td>1</td><td>BACnet No Connection</td><td>No</td><td>Warning</td></tr>
<tr><td>2</td><td>BACnet Timeout</td><td>Yes</td><td>• No Response: The event is ignored.<br>• Info: The event is logged in the event log.<br>• Warning: The drive issues a warning.<br>• Warning - Change Control Place: The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original control place when the fieldbus process data returns.<br>• Warning - Change Control Place – Persistent: The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original control place after the fieldbus process data returns.<br>• Fault, ramp to coast: The drive issues a fault, ramps down, and coasts the motor.<br>• Fault: The drive issues a fault and coasts the motor.</td></tr>
<tr><td>3</td><td>Port Address Conflict</td><td>No</td><td>A warning is logged on the devices that are in the MS/TP port address conflict state. The warning is deactivated automatically when the port address conflict is resolved.</td></tr>
</table>
</div>

<span id="page-42"></span>

**Table 39: BACnet Timeout Function Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index</strong></th><th><strong>Parameter name</strong></th><th><strong>Default value</strong></th><th><strong>Minimum value</strong></th><th><strong>Maximum value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10.3.7.2.14</td><td>BACnet Connection Timeout</td><td>60.00 s</td><td>10.00 s</td><td>18000.00 s</td><td>Set the BACnet timeout value.</td></tr>
<tr><td>10.3.7.2.15</td><td>BACnet Timeout Control Place</td><td>1</td><td>1</td><td>4</td><td>Select the alternative control place to be used if there is a BACnet timeout.<br>1. Local control<br>2. Fieldbus control<br>3. I/O control<br>4. Advanced control</td></tr>
<tr><td>10.3.7.2.16</td><td>BACnet Timeout Response</td><td>0</td><td>0</td><td>6</td><td>Select the response to a BACnet data time-out.<br>1. Info<br>2. Warning<br>3. Warning - Change Control Place 4. Warning - Change Control Place – Persistent<br>5. Fault, ramp to coast<br>6. Fault</td></tr>
</table>
</div>

## 6.4 Error Codes

For BACnet to function, set the MAC address, the device instance, baud rate, and data format to match the bus parameters. If there are errors in establishing communication, see <u>6.5 Diagnostic Counters.</u>

<u>Table 40 provides more information for troubleshooting the BACnet error responses.</u>

BACnet communication also fails if bus termination is not done properly. Ensure that the ends are properly terminated.

**Table 40: BACnet Error Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>BACnet error code</strong></th><th><strong>Error class category</strong></th><th><strong>Error code reason</strong></th></tr>
<tr><td>1.</td><td>UNKNOWN_OBJECT</td><td>Object Class Error Code</td><td>Specified objects do not exist in the database.</td></tr>
<tr><td>2.</td><td>INVALID_ARRAY_INDEX</td><td>Property Class Error Code</td><td>Array index is out of range.</td></tr>
<tr><td>3.</td><td>INVALID_DATATYPE</td><td>Property Class Error Code</td><td>Property value datatype does not match the expected type.</td></tr>
<tr><td>4.</td><td>PROPERTY_IS_NOT_AN_ARRAY</td><td>Property Class Error Code</td><td>Attempt to access a property as an ar-ray, but it is not an array.</td></tr>
<tr><td>5.</td><td>UNKNOWN_PROPERTY</td><td>Property Class Error Code</td><td>Property identifier is unknown or un-supported.</td></tr>
<tr><td>6.</td><td>VALUE_OUT_OF_RANGE</td><td>Property Class Error Code</td><td>Value outside the valid range for the property.</td></tr>
<tr><td>7.</td><td>WRITE_ACCESS_DENIED</td><td>Property Class Error Code</td><td>Write access denied for the property.</td></tr>
<tr><td>8.</td><td>OUT_OF_MEMORY</td><td>Resource Class Error Code</td><td>Failed to allocate memory during inter-nal operations.</td></tr>
<tr><td>9.</td><td>PASSWORD_FAILURE</td><td>Security Class Error Code</td><td>The operator’s name and password did not match correctly.</td></tr>
</table>
</div>

<span id="page-43"></span>

**Table 40: BACnet Error Codes -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>BACnet error code</strong></th><th><strong>Error class category</strong></th><th><strong>Error code reason</strong></th></tr>
<tr><td>10.</td><td>CONFIGURATION_IN_PROGRESS</td><td>Device Class Error Code</td><td>Device is being configured; requests temporarily declined.</td></tr>
<tr><td>11.</td><td>OPTIONAL_FUNCTIONALITY_NOT_SUP PORTED</td><td>Object Class Error Code,<br>Property Class Error Code,<br>Service Class Error Code</td><td>Optional functionality required is not supported.</td></tr>
<tr><td>12.</td><td>NO_SPACE_TO_WRITE_PROPERTY</td><td>Resource Class Error Code</td><td>Not enough memory space to write the property.</td></tr>
<tr><td>13.</td><td>MISSING_REQUIRED_PARAMETER</td><td>Service Class Error Code,<br>Reject Reason Error Code</td><td>Missing required parameter for the ex-ecution of the service request.</td></tr>
<tr><td>14.</td><td>PARAMETER_OUT_OF_RANGE</td><td>Service Class Error Code,<br>Reject Reason Error Code</td><td>Parameter value is outside the allow-able range for the service.</td></tr>
<tr><td>15.</td><td>ABORT_APPLICATION_EXCEEDED_REP LY_TIME</td><td>Abort Reason Error Code</td><td>Device failed to respond within the APDU Timeout period.</td></tr>
<tr><td>16.</td><td>ABORT_BUFFER_OVERFLOW</td><td>Communication Class Error Code, Abort Reason Error Code</td><td>Input buffer exceeded capacity either locally or remotely.</td></tr>
<tr><td>17.</td><td>ABORT_SEGMENTATION_NOT_SUPPO RTED</td><td>Communication Class Error Code</td><td>Abort due to unsupported segmenta-tion in PDU.</td></tr>
<tr><td>18.</td><td>ABORT_WINDOW_SIZE_OUT_OF_RAN GE</td><td>Communication Class Error Code</td><td>Window size in segmented request ex-ceeds the acceptable range.</td></tr>
<tr><td>19.</td><td>REJECT_UNDEFINED_ENUMERATION</td><td>Communication Class Error Code</td><td>Reject due to an undefined enumera-tion in the remote device.</td></tr>
<tr><td>20.</td><td>CHARACTER_SET_NOT_SUPPORTED</td><td>Property Class Error Code, Service Class Error Code</td><td>Unsupported character string encoun-tered.</td></tr>
<tr><td>21.</td><td>DATATYPE_NOT_SUPPORTED</td><td>Property Class Error Code</td><td>Data contains an unsupported datatype.</td></tr>
<tr><td>22.</td><td>INVALID_TAG</td><td>Service Class Error Code, Reject Reason Error Code, Communication Class Error Code</td><td>Syntax error encountered in the ser-vice request.</td></tr>
<tr><td>23.</td><td>ABORT_INVALID_APDU_IN_THIS_STAT E</td><td>Communication Class Error Code</td><td>APDU is not expected in the current transaction state.</td></tr>
<tr><td>24.</td><td>ABORT_PREEMPTED_BY_HIGHER_PRIO RITY_TASK</td><td>Abort Reason Error Code</td><td>Transaction aborted to allow higher priority tasks to process.</td></tr>
<tr><td>25.</td><td>OTHER</td><td>All Class Error Code</td><td>This error code is returned for a rea-son other than any of those previously enumerated for this Error Class.</td></tr>
</table>
</div>

## 6.5 Diagnostic Counters

BACnet diagnostic counters are used to monitor and diagnose BACnet communication.

If the counter exceeds the limit, it restarts from 0. No information about the counter that has completed a cycle is recorded, and no notifications are sent.

The counters are reset when the drive restarts, or a warm start or a cold start is executed.

<span id="page-44"></span>

**Table 41: BACnet Diagnostic Counters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index number</strong></th><th><strong>Parameter name</strong></th><th><strong>Minimum value</strong></th><th><strong>Maximum value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10.3.7.1.1</td><td>Total Messages</td><td>0</td><td>4.29E+09</td><td>Total count of all messages processed (Rx + Tx). This counter increases by 1 for every message, whether it is transmitted or re-ceived.</td></tr>
<tr><td>10.3.7.1.2</td><td>Transmitted Messages</td><td>0</td><td>4.29E+09</td><td>Total count of all transmitted messages. This counter increases by 1 for every trans-mitted message.</td></tr>
<tr><td>10.3.7.1.3</td><td>Received Messages</td><td>0</td><td>4.29E+09</td><td>Total count of all received messages. This counter increases by 1 for every received message.</td></tr>
<tr><td>10.3.7.1.4</td><td>Valid Received Messages</td><td>0</td><td>4.29E+09</td><td>Count of received messages that passed validation. This counter increases if the re-ceived message is valid.</td></tr>
<tr><td>10.3.7.1.5</td><td>Invalid Received Messages</td><td>0</td><td>4.29E+09</td><td>Count of received messages that failed vali-dation. This counter increases by 1 if the re-ceived message is invalid.</td></tr>
</table>
</div>

<span id="page-45"></span>

<span id="page-46"></span>

![](_img/p0046-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
