# 6.2.6 0-4* LCP Keypad

Enable, disable, and password protect individual keys on the LCP.

## 0-40 [Hand On] Key on LCP

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled|No effect when [Hand On] is pressed. Select[0] Disabledto avoid<br>accidental start of the drive in hand-on mode.|
|[1]|Enabled|The LCP switches to hand-on mode directly when [Hand On] is<br>pressed.|
|[2]|Password|After pressing [Hand On] a password is required. If parameter0-40<br>[Hand on] Key on LCPis included in_My Personal Menu_, define the<br>password in parameter0-65 Personal Menu Password. Otherwise<br>define the password in parameter0-60 Main Menu Password.|
|[3]|Hand Off/On|When [_Hand On_] is pressed once, the LCP switches to Off mode.<br>When pressed again, the LCP switches to hand-on mode.|
|[4]|Hand Off/On w. Passw.|Same as option[3] Hand Off/Onbut a password is required (see<br>option[2] Password).|
|[9]|Enabled, ref=0|When switching to [_Hand On_], the reference is set to 0.|

## 0-41 [Off] Key on LCP

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-66"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|Avoids accidental stop of the drive.|
|[1]|Enabled||
|[2]|Password|Avoids unauthorized stop. If parameter0-41 [Off] Key on LCP<br>is included in the Quick Menu, then define the password in<br>parameter0-65 Personal Menu Password.|

## 0-42 [Auto On] Key on LCP

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled|Avoids accidental stop of the drive in auto-on mode.|
|[1]|Enabled||
|[2]|Password|Avoids unauthorized start in auto-on mode. If parameter0-42<br>[Auto on] Key on LCPis included in the Quick Menu, then define<br>the password in parameter0-65 Personal Menu Password.|

## 0-43 [Reset] Key on LCP

|**Default value:**|–|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled|No effect when [_Reset_] is pressed. Avoids accidental alarm reset.|
|[1]|Enabled||
|[2]|Password|Avoids unauthorized start in auto-on mode. If parameter0-43<br>[Reset] Key on LCPis included in the Quick Menu, define the<br>password in parameter0-65 Personal Menu Password.|
|[7]|Enabled without OFF|Resets the drive without setting it in Off mode.|
|[8]|Password without OFF|Resets the drive without setting it in Off mode. A password is<br>required when pressing [_Reset_] (see option[2] Password).|

## 0-44 [Off/Reset] Key on LCP

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only available when a VLT® Bypass Option MCB 104 is installed in the drive.

<span id="page-67"></span>

Enable or disable the [ _Off/Reset_ ] key.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|No effect when [_Reset_] is pressed. Avoids accidental alarm reset.|
|[1]*|Enabled||
|[2]|Password|Avoids unauthorized start in auto-on mode. If parameter0-43<br>[Reset] Key on LCPis included in the Quick Menu, define the<br>password in parameter0-65 Personal Menu Password.|

## 0-45 [Drive Bypass] Key on LCP

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only available when a VLT® Bypass Option MCB 114 is installed in the drive.

Press [ _Off_ ] and select [0] Disabled to avoid unintended stop of the drive. Press [ _Off_ ] and select [2] Password to avoid unauthorized bypass of the drive. If parameter 0-45 [Drive Bypass] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|Disables the key.|
|[1]*|Enabled||
|[2]|Password||
