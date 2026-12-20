# 6.2.8 0-6* Password

NOTE: When a security file in enabled, the password settings in parameter group 0-6* Password are disabled.

<span id="page-69"></span>

## 0-60 Main Menu Password

|**Default value:**|Size related|**Parameter type:**|Range, -9999 - 9999|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Define the password for access to the Main Menu via the [ _Main Menu_ ] key. If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored. When a valid password is entered, this unlocks the drive for 30 minutes.

## 0-61 Access to Main Menu w/o Password

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

If [0] Full access is selected, parameter 0-60 Main Menu Password, parameter 0-65 Personal Menu Password, and parameter 0-66 Access to Personal Menu w/o Password are ignored.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Full access|Disables password defined in parameter0-60 Main Menu<br>Password.|
|[1]|LCP: Read only|Prevent unauthorized editing of Main Menu parameters.|
|[2]|LCP: No access|Prevent unauthorized viewing and editing of Main Menu<br>parameters.|
|[3]|Bus: Read only|Read-only functions for parameters on fieldbus and/or FC<br>standard bus.|
|[4]|Bus: No access|No access to parameters is allowed via fieldbus and/or FC<br>standard bus.|
|[5]|All: Read only|Read-only function for parameters on LCP, fieldbus, or FC standard<br>bus.|
|[6]|All: No access|No access from LCP, fieldbus, or FC standard bus is allowed.|
|[7]|Secure configuration|Security file is applied.|

## 0-65 Personal Menu Password

|**Default value:**|200|**Parameter type:**|Range, -9999 - 9999|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Define the password for access to the Quick Menu via the [ _Quick Menu_ ] key. If parameter 0-66 Access to Personal Menu w/o Password is set to [0] Full access, this parameter is ignored.

## 0-66 Access to Personal Menu w/o Password

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../../_img/p0069-13.png){width=720px}

<span id="page-70"></span>

If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Full access|Disables password defined in parameter0-65 Personal Menu<br>Password.|
|[1]|LCP: Read only|Prevent unauthorized editing of Quick Menu parameters.|
|[3]|Bus: Read only|Read-only functions for Quick Menu parameters on fieldbus and/<br>or FC standard bus.|
|[5]|All: Read only|Read-only function for Quick Menu parameters on LCP, fieldbus, or<br>FC standard bus.|
|[7]|Secure configuration|Security file is applied.|

## 0-67 Bus Password Access

|**Default value:**|0|**Parameter type:**|Range, 0 - 9999|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Use this parameter to unlock the drive via fieldbus or VLT® Motion Control Tool MCT 10.

When a valid password is entered, the drives is unlocked for 30 minutes.

## 0-68 Safety Parameters Password

|**Default value:**|300|**Parameter type:**|Range, 0 - 9999|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the password for the safety parameters access. If parameter 0-69 Password Protection of Safety Parameters is set to [0] Disabled, this parameter is ignored.

## 0-69 Password Protection of Safety Parameters

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Disabled|||
|[1]|Enabled|||
