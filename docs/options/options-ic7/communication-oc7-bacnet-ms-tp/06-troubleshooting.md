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

|**LED label**||**Description**|
|---|---|---|
|**RS-485 link status (X1)**|**BACnet protocol status**<br>**(ST)**||
|Off|Off|Cable break, open circuit, short circuit, controller not in Run mode.|
|Red|Red|Wrong configuration due to, for example, baud rate mismatch or parity mis-<br>match.|
|Green|Red|Communication integrity error due to, for example, an error in the CRC calcula-<br>tion.|
|Green|Red blink|Invalid BACnet request due to, for example, the entity does not exist or access is<br>denied.|
|Green|Green blink|The master is not polling at the specified rate.|
|Green|Green|DUT is communicating successfully.|

## 6.3 Occurrences

An occurrence refers to a specific event or condition detected or reported by the device that is communicated across the fieldbus network to other devices or systems. Occurrences are often associated with faults or warnings.

The active faults and warnings are shown on the control panel and in MyDrive® Insight. Warnings are reset automatically when the cause for the warning is cleared. Faults stop the motor and require a manual reset. Once the issue is fixed, use the control panel, MyDrive® Insight, fieldbus, or a digital input to reset the fault.

The occurrences for iC7 BACnet MS/TP devices are listed in Table 38.

**Table 38: Occurrences in iC7 drives with BACnet MS/TP**

|**Number**|**Occurrence**|**Configurable**|**Value**|
|---|---|---|---|
|1|BACnet No Connection|No|Warning|
|2|BACnet Timeout|Yes|l<br>No Response: The event is ignored.<br>l<br>Info: The event is logged in the event log.<br>l<br>Warning: The drive issues a warning.<br>l<br>Warning - Change Control Place: The drive issues a warning,<br>and the control place changes to the selected alternative<br>while the timeout warning is active. The control place changes<br>back to the original control place when the fieldbus process<br>data returns.<br>l<br>Warning - Change Control Place – Persistent: The drive issues<br>a warning, and the control place changes to the selected<br>alternative while the timeout warning is active. The control<br>place requires a reset command to change back to the original<br>control place after the fieldbus process data returns.<br>l<br>Fault, ramp to coast: The drive issues a fault, ramps down, and<br>coasts the motor.<br>l<br>Fault: The drive issues a fault and coasts the motor.|
|3|Port Address Conflict|No|A warning is logged on the devices that are in the MS/TP port<br>address conflict state. The warning is deactivated automatically<br>when the port address conflict is resolved.|

<span id="page-42"></span>

**Table 39: BACnet Timeout Function Parameters**

|**Parameter**<br>**index**|**Parameter name**|**Default**<br>**value**|**Minimum**<br>**value**|**Maximum**<br>**value**|**Description**|
|---|---|---|---|---|---|
|10.3.7.2.14|BACnet Connection Timeout|60.00 s|10.00 s|18000.00 s|Set the BACnet timeout value.|
|10.3.7.2.15|BACnet Timeout Control<br>Place|1|1|4|Select the alternative control place to be<br>used if there is a BACnet timeout.<br>1.<br>Local control<br>2.<br>Fieldbus control<br>3.<br>I/O control<br>4.<br>Advanced control|
|10.3.7.2.16|BACnet Timeout Response|0|0|6|Select the response to a BACnet data time-<br>out.<br>1.<br>Info<br>2.<br>Warning<br>3.<br>Warning - Change Control Place<br>4.<br>Warning - Change Control Place –<br>Persistent<br>5.<br>Fault, ramp to coast<br>6.<br>Fault|

## 6.4 Error Codes

For BACnet to function, set the MAC address, the device instance, baud rate, and data format to match the bus parameters. If there are errors in establishing communication, see <u>6.5 Diagnostic Counters.</u>

<u>Table 40 provides more information for troubleshooting the BACnet error responses.</u>

BACnet communication also fails if bus termination is not done properly. Ensure that the ends are properly terminated.

**Table 40: BACnet Error Codes**

|**Number**|**BACnet error code**|**Error class category**|**Error code reason**|
|---|---|---|---|
|1.|UNKNOWN_OBJECT|Object Class Error Code|Specified objects do not exist in the<br>database.|
|2.|INVALID_ARRAY_INDEX|Property Class Error Code|Array index is out of range.|
|3.|INVALID_DATATYPE|Property Class Error Code|Property value datatype does not<br>match the expected type.|
|4.|PROPERTY_IS_NOT_AN_ARRAY|Property Class Error Code|Attempt to access a property as an ar-<br>ray, but it is not an array.|
|5.|UNKNOWN_PROPERTY|Property Class Error Code|Property identifier is unknown or un-<br>supported.|
|6.|VALUE_OUT_OF_RANGE|Property Class Error Code|Value outside the valid range for the<br>property.|
|7.|WRITE_ACCESS_DENIED|Property Class Error Code|Write access denied for the property.|
|8.|OUT_OF_MEMORY|Resource Class Error Code|Failed to allocate memory during inter-<br>nal operations.|
|9.|PASSWORD_FAILURE|Security Class Error Code|The operator’s name and password did<br>not match correctly.|

<span id="page-43"></span>

**Table 40: BACnet Error Codes -** (continued)

|**Number**|**BACnet error code**|**Error class category**|**Error code reason**|
|---|---|---|---|
|10.|CONFIGURATION_IN_PROGRESS|Device Class Error Code|Device is being configured; requests<br>temporarily declined.|
|11.|OPTIONAL_FUNCTIONALITY_NOT_SUP<br>PORTED|Object Class Error Code,<br>Property Class Error Code,<br>Service Class Error Code|Optional functionality required is not<br>supported.|
|12.|NO_SPACE_TO_WRITE_PROPERTY|Resource Class Error Code|Not enough memory space to write<br>the property.|
|13.|MISSING_REQUIRED_PARAMETER|Service Class Error Code,<br>Reject Reason Error Code|Missing required parameter for the ex-<br>ecution of the service request.|
|14.|PARAMETER_OUT_OF_RANGE|Service Class Error Code,<br>Reject Reason Error Code|Parameter value is outside the allow-<br>able range for the service.|
|15.|ABORT_APPLICATION_EXCEEDED_REP<br>LY_TIME|Abort Reason Error Code|Device failed to respond within the<br>APDU Timeout period.|
|16.|ABORT_BUFFER_OVERFLOW|Communication Class Error Code,<br>Abort Reason Error Code|Input buffer exceeded capacity either<br>locally or remotely.|
|17.|ABORT_SEGMENTATION_NOT_SUPPO<br>RTED|Communication Class Error Code|Abort due to unsupported segmenta-<br>tion in PDU.|
|18.|ABORT_WINDOW_SIZE_OUT_OF_RAN<br>GE|Communication Class Error Code|Window size in segmented request ex-<br>ceeds the acceptable range.|
|19.|REJECT_UNDEFINED_ENUMERATION|Communication Class Error Code|Reject due to an undefined enumera-<br>tion in the remote device.|
|20.|CHARACTER_SET_NOT_SUPPORTED|Property Class Error Code, Service Class<br>Error Code|Unsupported character string encoun-<br>tered.|
|21.|DATATYPE_NOT_SUPPORTED|Property Class Error Code|Data contains an unsupported<br>datatype.|
|22.|INVALID_TAG|Service Class Error Code, Reject Reason<br>Error Code, Communication Class Error<br>Code|Syntax error encountered in the ser-<br>vice request.|
|23.|ABORT_INVALID_APDU_IN_THIS_STAT<br>E|Communication Class Error Code|APDU is not expected in the current<br>transaction state.|
|24.|ABORT_PREEMPTED_BY_HIGHER_PRIO<br>RITY_TASK|Abort Reason Error Code|Transaction aborted to allow higher<br>priority tasks to process.|
|25.|OTHER|All Class Error Code|This error code is returned for a rea-<br>son other than any of those previously<br>enumerated for this Error Class.|

## 6.5 Diagnostic Counters

BACnet diagnostic counters are used to monitor and diagnose BACnet communication.

If the counter exceeds the limit, it restarts from 0. No information about the counter that has completed a cycle is recorded, and no notifications are sent.

The counters are reset when the drive restarts, or a warm start or a cold start is executed.

<span id="page-44"></span>

**Table 41: BACnet Diagnostic Counters**

|**Parameter index**<br>**number**|**Parameter name**|**Minimum value**|**Maximum value**|**Description**|
|---|---|---|---|---|
|10.3.7.1.1|Total Messages|0|4.29E+09|Total count of all messages processed (Rx<br>+ Tx). This counter increases by 1 for every<br>message, whether it is transmitted or re-<br>ceived.|
|10.3.7.1.2|Transmitted<br>Messages|0|4.29E+09|Total count of all transmitted messages.<br>This counter increases by 1 for every trans-<br>mitted message.|
|10.3.7.1.3|Received Messages|0|4.29E+09|Total count of all received messages. This<br>counter increases by 1 for every received<br>message.|
|10.3.7.1.4|Valid Received<br>Messages|0|4.29E+09|Count of received messages that passed<br>validation. This counter increases if the re-<br>ceived message is valid.|
|10.3.7.1.5|Invalid Received<br>Messages|0|4.29E+09|Count of received messages that failed vali-<br>dation. This counter increases by 1 if the re-<br>ceived message is invalid.|

<span id="page-45"></span>

<span id="page-46"></span>

![](_img/p0046-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
