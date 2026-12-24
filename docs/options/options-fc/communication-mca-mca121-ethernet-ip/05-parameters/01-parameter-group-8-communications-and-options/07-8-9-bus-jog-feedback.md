# 5.1.7 8-9* Bus Jog/Feedback

8-90 Bus Jog 1 Speed

|**Default value:**|100 RPM<sup>(1)(1)</sup>|**Parameter type:**|Range, 0 - Par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

_1) VLT® AutomationDrive FC 301/FC 302 has not default value._

Enter the jog speed. This is a fixed jog speed activated via the serial port or fieldbus option.

## 8-91 Bus Jog 2 Speed

|**Default value:**|Size related<sup>(1)(1)</sup>|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|

<span id="page-81"></span>

|**Data type:**<br>Uint16|**Change during operation:**<br>True|
|---|---|

_1) For VLT® HVAC Drive FC 102, the default value is 200 RPM._

Enter the jog speed. Activate this fixed jog speed via the serial port or fieldbus option.

## 8-94 Bus Feedback 1

|**Default value:**|0|**Parameter type:**|Range, -200 - 200|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

## 8-95 Bus Feedback 2

|**Default value:**|0|**Parameter type:**|Range, -200 - 200|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

## 8-96 Bus Feedback 3

|**Default value:**|0|**Parameter type:**|Range, -200 - 200|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

## 8-97 Response Error Codes

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

<span id="page-82"></span>

This parameter is a 40-bytes buffer that contains the error words.
