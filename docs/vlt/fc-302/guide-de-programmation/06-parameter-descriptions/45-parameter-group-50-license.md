# 6.45 Parameter Group 50- License

### 50-00 License Installed

|**Default value:**|0|**Parameter type:**|Readout, Array [3]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[40]|**Change during operation:**|False|

Shows all licenses activated in the drive.

### 50-01 License Code

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 19|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[19]|**Change during operation:**|True|

Enter the license code provided by the sales representative to activate licensed features in the drive. The license code comprises 16 alphanumeric characters in the format (XXXX-XXXX-XXXX-XXXX). When the license is accepted by the drive, the parameter is shown as 0000-0000-0000-0000.

NOTE: Restart the drive after entering the new license code. Parameters relevant for configuring the new feature(s) are now shown in the drive. The new type code is reflected in parameter 15-45 Actual Typecode String. The original type code of the drive can be viewed in parameter 15-44 Ordered Typecode String. The activated license is shown in parameter 50-00 License Installed.

The license code can also be set from the factory.

<span id="page-798"></span>
