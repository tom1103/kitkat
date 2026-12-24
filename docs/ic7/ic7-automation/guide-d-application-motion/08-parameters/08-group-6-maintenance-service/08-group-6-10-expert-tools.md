# 8.8.8 Group 6.10 Expert Tools

## 8.8.8.1 Group 6.10.2 Cyber Security

### P 6.10.2.1 Max. Login Attempts

Set the maximum number of failed login attempts before lockout.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 255)|
|---|---|---|---|
|**Parameter Number:**|5900|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

### P 6.10.2.2 Login Cooldown Time

Set the time period during which all login attempts are blocked after an excessive number of failed attempts.

|**Default Value:**|5|**Parameter Type:**|Range (1 — 1440)|
|---|---|---|---|
|**Parameter Number:**|5901|**Unit:**|min|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 6.10.2.3 Security Event Log IP

Set the IP address of the server to which a security event is logged.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5902|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

### P 6.10.2.4 Security Event Log Port

Set the server port used for security event log transmissions.

|**Default Value:**|6514|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|5903|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 6.10.2.5 System Use Notification

Enter the system use notification message that is displayed on the login screen.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5908|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

### P 6.10.2.6 HMI inactivity time

Set the HMI session inactivity timeout in minutes. If the logged-in HMI session is inactive longer than this value, the user is automatically logged out. 0 disables the timeout.

|**Default Value:**<br>5|**Parameter Type:**|Range (0 — 1440)|
|---|---|---|
|**Parameter Number:**<br>5909|**Unit:**|min|

<span id="page-358"></span>

|**Data Type:**<br>UDINT<br>**Access Type:**|Read/Write|
|---|---|

## 8.8.8.2 Group 6.10.3 Troubleshooting

### P 6.10.3.2 Save Diagnostic Log

Select whether to save internal logs persistently for debugging. It is important to disable this parameter when troubleshooting is complete.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5905|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 6.10.3.3 Service Access

Temporarily enable special debug or service interfaces for maintenance. Automatically disabled after power cycle. Use with care: May expose sensitive functions and information.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5906|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|
