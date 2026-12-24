# 6.2.2 0-0* Basic Settings

### 0-01 Language

|**Default value:**|[0] English|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Defines the language to be used in the display. All languages are available in the drive. English cannot be erased or manipulated.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|English||
|[1]|Deutsch||
|[2]|Français||
|[3]|Dansk||
|[4]|Español||
|[5]|Italiano||
|[6]|Svenska||
|[7]|Nederlands||
|[10]|Chinese||
|[20]|Suomi||
|[22]|English US||
|[27]|Greek||
|[28]|Bras. Port||
|[36]|Slovenian||
|[39]|Korean||

![](../../_img/p0045-14.png){width=720px}

<span id="page-46"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[40]|Japanese||
|[41]|Turkish||
|[42]|Trad.Chinese||
|[43]|Bulgarian||
|[44]|Srpski||
|[45]|Romanian||
|[46]|Magyar||
|[47]|Czech||
|[48]|Polski||
|[49]|Russian||
|[50]|Thai||
|[51]|Bahasa Indonesia||
|[52]|Hrvatski||

### 0-02 Motor Speed Unit

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Changing the motor speed unit resets certain parameters to their initial value. Select the motor speed unit before modifying other parameters.

The information shown in the display depends on the settings in parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings. The default settings of parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings depend on the region to which the drive is supplied.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|RPM|Select to show motor speed variables and parameters using motor|
|||speed (RPM).|
|[1]|Hz|Select to show motor speed variables and parameters using|
|||output frequency (Hz).|

### 0-03 Regional Settings

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

<span id="page-47"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|International|Activate parameter1-20 Motor Power [kW]for setting the motor<br>power in kW and set the default value of parameter1-23 Motor<br>Frequencyto 50 Hz.|
|[1]|North America|Activate parameter1-20 Motor Power [kW]for setting the motor<br>power in kW and set the default value of parameter1-23 Motor<br>Frequencyto 60 Hz.|

### 0-04 Operating State at Power-up (Hand)

|**Default value:**|[1] Forced stop, ref=old|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the operating state when reconnecting the drive to mains voltage after it has been powered down in hand-on mode.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Resume|Restart the drive, maintaining the start/stop settings (applied by<br>[_Hand On_]/[_Off_]) selected before the power-down of the drive.|
|[1]*|Forced stop, ref=old|Restart the drive with a saved local reference after mains voltage|
|||reappears and after pressing [_Hand On_].|
|[2]|Forced stop, ref=0|Reset the local reference to 0 when restarting the drive.|
