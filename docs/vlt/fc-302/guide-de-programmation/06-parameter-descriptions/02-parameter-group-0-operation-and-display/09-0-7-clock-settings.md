# 6.2.9 0-7* Clock Settings

## 0-70 Date and Time

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

![](../../_img/p0070-15.png){width=701px}

<span id="page-71"></span>

Sets the date and time of the internal clock. The format to be used is set in parameter 0-71 Date Format and parameter 0-72 Time Format. When using the VLT® Real-time Clock MCB 117 option, the time is synchronized at 15:00 every day.

## 0-71 Date Format

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the date format to be used in the LCP.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|YYYY-MM-DD||
|[1]|DD-MM-YYYY||
|[2]|MM/DD/YYYY||

## 0-72 Time Format

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Set the time format to be used in the LCP.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|24 h||
|[1]|12 h||

## 0-73 Time Zone Offset

|**Default value:**|0 min|**Parameter type:**|Range, -780...780 min|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|70|
|**Data type:**|Int16|**Change during operation:**|False|

Enter the time zone offset relative to UTC. This parameter is required for the automatic daylight saving time adjustment.

## 0-74 DST/Summertime

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select how to handle daylight saving time/summer time. For manual setting of DST/summer time, enter the start date and end date in parameter 0-76 DST/Summertime Start and parameter 0-77 DST/Summertime End.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[2]|Manual||

![](../../_img/p0071-17.png){width=720px}

<span id="page-72"></span>

## 0-75 Last Power Off Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [5]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter stores the last 5 drive power-off timestamps. Index [0] is the latest power-off time, and index [4] is the oldest.

## 0-76 DST/Summertime Start

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Sets the date and time when DST/summer time starts. The date is programmed in the format selected in parameter 0-71 Date Format.

## 0-77 DST/Summertime End

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|1 setup|**Data type:**|TimeOfDay|
|**Change during**|True|||
|**operation:**||||

Sets the date and time when DST/summer time ends. The date is programmed in the format selected in parameter 0-71 Date Format.

## 0-79 Clock Fault

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables or disables the clock warning when the clock has not been set, or has been reset due to a power-down and no backup is installed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]|Enabled||

## 0-81 Working Days

|**Default value:**|–|**Parameter type:**|Option, Array [7]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Array with 7 elements [0]–[6] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Set for each weekday if it is a working day or a non-working day. The first element of the array is Monday. The working days are used for timed actions.

<span id="page-73"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No||
|[1]|Yes||

## 0-82 Additional Working Days

|**Default value:**|Size related|**Parameter type:**|Array [5]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Array with 5 elements [0]–[4] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Defines dates for additional working days that would normally be non-working days according to parameter 0-81 Working Days.

## 0-83 Additional Non-working Days

|**Default value:**|Size related|**Parameter type:**|Array [15]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Array with 15 elements [0]–[14] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Defines dates for additional working days that would normally be non-working days according to parameter 0-81 Working Days.

## 0-84 Time for Fieldbus

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the time for fieldbus.

## 0-85 Summer Time Start for Fieldbus

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Parameter type:**|Uint32|**Change during operation:**|True|

Shows the summer time start for fieldbus.

## 0-86 Summer Time End for Fieldbus

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the summer time end for fieldbus.

## 0-88 Clock Restore at Powerup

|**Default value:**<br>[0] Disabled|**Parameter type:**<br>Option|
|---|---|

<span id="page-74"></span>

|**Setup:**|1 setup|**Conversion index:**<br>–|
|---|---|---|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Disabled|Restoring the time at power-up is disabled.|
|[1]|Enabled|Restoring the time at power-up is enabled. Date and time will<br>be stored at power down. When the drive is powered up, the<br>previous time is used. As the previous time is incorrect,_warning_<br>_98, Clock Fault_is issued and stays active until date and time are set<br>again.|

## 0-89 Date and Time Readout

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Shows the current date and time. The date and time is updated continuously. The clock does not begin counting until a setting different from default has been made in parameter 0-70 Date and Time.
