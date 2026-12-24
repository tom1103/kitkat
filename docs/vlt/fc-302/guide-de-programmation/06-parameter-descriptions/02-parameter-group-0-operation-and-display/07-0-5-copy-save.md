# 6.2.7 0-5* Copy/Save

Copy parameters from and to the LCP. Use these parameters for saving and copying setups from 1 drive to another.

## 0-50 LCP Copy

|**Default value:**|[0] No copy|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No copy||
|[1]|All to LCP|Copies all parameters in all setups from the drive memory to the|
|||LCP memory.|
|[2]|All from LCP|Copies all parameters in all setups from the LCP memory to the<br>drive memory.|

<span id="page-68"></span>

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[3]|Size indep. from LCP|Copy only the parameters that are independent of the motor size.<br>This selection can be used to program several drives with the<br>same function without disturbing motor data.|||
|[4]|File from MCO to LCP|Copy the MCO file to the LCP memory.|||
|[5]|File from LCP to MCO|Copy the MCPO file from the LCP memory to MCO.|||
|[6]|Data from DYN to LCP||||
|[7]|Data from LCP to DYN||||
|[9]|Safety Par. from LCP|Copy the safety parameters from the LCP to the drive memory.|||
|[10]|Delete LCP copy data|Use to delete the copy after the transfer is complete.|||
|[11]|Security to LCP|Copy only the Security Configuration File to the LCP.|||
|[12]|Security from LCP|to update.<br>Update the Security Configuration File from the LCP.|NOTE: This option requires an authorized account with permission||
|[13]|Security&Params to LCP|Create a backup of the Security Configuration File and all the<br>application parameters to the LCP.|||
|[14]|Security&Params from LCP|Copies the Security Configuration File and all the application<br>parameters from the LCP.|||

## 0-51 Set-up Copy

|**Default value:**|[0] No copy|**Parameter type:**||Option|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**||–|
|**Data type:**|Uint8|**Change during operation:**||False|
|**Option**|**Name**|**Description**|||
|[0]*|No copy|No function.|||
|[1]|Copy to set-up 1|Copies all parameters in the present programming setup (defined<br>in parameter 0-11 Edit Set-up ) to set-up 1.|||
|[2]|Copy to set-up 2|Copies all parameters in the present programming setup (defined<br>in parameter 0-11 Edit Set-up ) to set-up 2.|||
|[3]|Copy to set-up 3|Copies all parameters in the present programming setup (defined<br>in parameter 0-11 Edit Set-up ) to set-up 3.|||
|[4]|Copy to set-up 4|Copies all parameters in the present programming setup (defined<br>in parameter 0-11 Edit Set-up ) to set-up 4.|||
|[9]|Copy to all|Copies the parameters in the present setup to each of the setups 1<br>to 4.|||
