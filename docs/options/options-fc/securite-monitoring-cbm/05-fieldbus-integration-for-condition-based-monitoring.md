# 5 Fieldbus Integration for Condition-based Monitoring

## 5.1 Fieldbus Integration - Options and Parameters

Parameter 16-03 Status Word indicates the overall alarm or warning which is triggered due to condition-based monitoring. Specific alarms and warnings are configured using parameter 16-97 Alarm Word 3 and parameter 16-98 Warning Word 3. To make sure that the fieldbus is integrated for viewing the alarms and warnings in condition-based monitoring, configure the warning and alarm bits as described in the next sections.

## 5.2 Alarm and Warning Numbers with Associated Bits

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Numbers, parameter 16-97 Alarm Word 3, and parameter 16-98 Warning Word 3, as shown in the table. The alarm and warning number is shown in the LCP.

For alarm and warning numbers for cavitation and sine-wave filters, refer to 6.5.8 <u>Alarm and Warning Words - CBM Cavitation</u> and 7.2.9 <u>Alarm and Warning Words - CBM SWF, respectively.</u>

**Table 11: Bits for Configuring Alarm and Warning Number**

|**Alarm or warning**<br>**overview**|**Alarm number**<br>**(Parameter 18-55)**|**Warning number**<br>**(Parameter 18-56)**|**Alarm word 3**<br>**(Parameter 16-97)**|**Warning word 3**<br>**(Parameter 16-98)**|**Description**|
|---|---|---|---|---|---|
|**Stator**||||||
|Alarm|510|–|31|–||
|Warning S2|–|500|–|30||
|Warning S1|–|510|–|31||
|Max/min thresholds<br>exceed|520|–|–|19|Configure the bit<br>to show the alarm<br>when the maxi-<br>mum or minimum<br>threshold value is<br>exceeded during au-<br>tomatic generation<br>or manual change.|
|**Load envelope**||||||
|Alarm high|511|–|30|–|Configure the bit to<br>show load envelope<br>high alarm.|
|Warning S2 high|–|501|–|28|Configure the bit to<br>show load envelope<br>high stage 2 warn-<br>ing.|
|Warning S1 high|–|511|–|29|Configure the bit to<br>show load envelope<br>high stage 1 warn-<br>ing.|
|Warning S1 low|–|516|–|19|Configure the bit to<br>show load envelope<br>low stage 1 warning.|

<span id="page-38"></span>

**Table 11: Bits for Configuring Alarm and Warning Number - (continued)**

|**Alarm or warning**<br>**overview**|**Alarm number**<br>**(Parameter 18-55)**|**Warning number**<br>**(Parameter 18-56)**|**Alarm word 3**<br>**(Parameter 16-97)**|**Warning word 3**<br>**(Parameter 16-98)**|**Description**|
|---|---|---|---|---|---|
|Warning S2 low|–|506|–|18|Configure the bit to<br>show load envelope<br>low stage 2 warning.|
|Alarm Low|511|–|30|–|Configure the bit to<br>show low alarm.|
|Max/min thresholds<br>exceed|521|–|–|17|Configure the bit to<br>show an alarm when<br>the minimum or<br>maximum threshold<br>value is exceeded<br>during automatic<br>generation or man-<br>ual change.|
|**Sensor 1**||||||
|Alarm|512|–|29|–|Configure the bit to<br>show an alarm for<br>sensor 1.|
|Warning S2|–|502|–|26|Configure the bit<br>to show a warning<br>stage 2 for sensor 1.|
|Warning S1|–|512|–|27|Configure the bit<br>to show a warning<br>stage 1 for sensor 1.|
|Max/min thresholds<br>exceed|522|–|–|17|Configure the bit to<br>show an alarm when<br>the maximum or<br>minimum threshold<br>value is exceeded<br>during automatic<br>generation or man-<br>ual change.|
|**Sensor 2**||||||
|Alarm|513|–|28|–|Configure the bit to<br>show an alarm for<br>sensor 2.|
|Warning S2|–|503|–|24|Configure the bit<br>to show a warning<br>stage 2 for sensor 2.|
|Warning S1|–|513|–|25|Configure the bit<br>to show a warning<br>stage 1 for sensor 2.|

<span id="page-39"></span>

**Table 11: Bits for Configuring Alarm and Warning Number - (continued)**

|**Alarm or warning**<br>**overview**|**Alarm number**<br>**(Parameter 18-55)**|**Warning number**<br>**(Parameter 18-56)**|**Alarm word 3**<br>**(Parameter 16-97)**|**Warning word 3**<br>**(Parameter 16-98)**|**Description**|
|---|---|---|---|---|---|
|Max/min thresholds<br>exceed|–|523|–|17|Configure the bit<br>to show a warn-<br>ing when the max-<br>imum or minimum<br>threshold value is<br>exceeded during au-<br>tomatic generation<br>or manual change.|
|**Sensor 3**||||||
|Alarm|514|–|27|–|Configure the bit to<br>show an alarm for<br>sensor 3.|
|Warning S2|–|504|–|22|Configure the bit<br>to show a warning<br>stage 2 for sensor 3.|
|Warning S1|–|514|–|23|Configure the bit<br>to show a warning<br>stage 1 for sensor 3.|
|Max/min thresholds<br>exceed|524|–|–|17|Configure the bit to<br>show an alarm when<br>the maximum or<br>minimum threshold<br>value is exceeded<br>during automatic<br>generation or man-<br>ual change.|
|**Sensor 4**||||||
|Alarm|515|–|26|–|Configure the bit to<br>show an alarm for<br>sensor 4.|
|Warning S2|–|505|–|20|Configure the bit<br>to show a warning<br>stage 2 for sensor 4.|
|Warning S1|–|515|–|21|Configure the bit<br>to show a warning<br>stage 1 for sensor 4.|
|Max/min thresholds<br>exceed|–|525|–|17|Configure the bit to<br>show an alarm when<br>the maximum or<br>minimum threshold<br>value is exceeded<br>during automatic<br>generation or man-<br>ual change.|

![](_img/p0039-03.png){width=702px}

<span id="page-40"></span>

## 5.3 Alarm and Warning Conversion

In the following table, the conversion for bit, hexadecimal, and decimal are listed for parameter 16-97 Alarm Word 3 and parameter 16-98 Warning Word 3.

For alarm and warning conversion for cavitation and sine-wave filter, refer to 6.5.8 <u>Alarm and Warning Words - CBM Cavitation</u> and 7.2.9 <u>Alarm and Warning Words - CBM SWF, respectively.</u>

**Table 12: Alarm and Warning Conversion Table**

|**Bit**|**Hex**|**Dec**|**Alarm Word 3 in para-**|**Warning Word 3 in para-**|
|---|---|---|---|---|
||||**meter 16-97 Alarm**<br>**Word 3**|**meter 16-98 Warning**<br>**Word 3**|
|0|1|1|Temperature input error|Temperature input error|
|1|2|2|Memory module fault|–|
|2|4|4|Internal fan error|Internal fan warning|
|3|8|8|Sync. fault|–|
|4|10|16|ORM fault|–|
|5|20|32|–|Test MOC function|
|6|40|64|PROFIBUS Converter In-<br>valid|PROFIBUS Converter<br>time warning|
|7|80|128|–|–|
|8|100|256|–|–|
|9|200|512|–|–|
|10|400|1024|–|–|
|11|800|2048|–|–|
|12|1000|4096|–|–|
|13|2000|8192|–|–|
|14|4000|16384|–|–|
|15|8000|32768|–|–|
|16|10000|65536|–|–|
|17|20000|131072|–|–|
|18|40000|262144|–|CBM Load Envelope Low<br>S2|
|19|80000|524288|–|CBM Load Envelope Low<br>S1|
|20|100000|1048576|–|Sensor 4 S2|
|21|200000|2097152|–|Sensor 4 S1|
|22|400000|4194304|–|Sensor 3 S2|
|23|800000|8388608|–|Sensor 3 S1|
|24|1000000|16777216|–|Sensor 2 S2|
|25|2000000|33554432|CBM Load Low Alarm|Sensor 2 S1|
|26|4000000|67108864|CBM Sensor 4 Alarm|Sensor 1 S2|
|27|8000000|134217728|CBM Sensor 3 Alarm|Sensor 1 S1|

<span id="page-41"></span>

**Table 12: Alarm and Warning Conversion Table - (continued)**

|**Bit**|**Hex**|**Dec**|**Alarm Word 3 in para-**<br>**meter 16-97 Alarm**<br>**Word 3**|**Warning Word 3 in para-**<br>**meter 16-98 Warning**<br>**Word 3**|
|---|---|---|---|---|
|28|10000000|268435456|CBM Sensor 2 Alarm|CBM Load Envelope High<br>S2|
|29|20000000|536870912|CBM Sensor 1 Alarm|CBM Load Envelope High<br>S1|
|30|40000000|1073741824|CBM Load High Alarm|CBM Motor Stator Wind-<br>ing S2|
|31|80000000|2147483648|CBM Motor Stator Wind-<br>ing Alarm|CBM Motor Stator Wind-<br>ing S1|

## 5.4 PCD Parameters

This section describes the parameters relevant for configuring the different fieldbus options. Within the array index of the parameter, make sure to configure the option to set up condition-based monitoring via fieldbus.

**Table 13: Fieldbus Option using Parameter** 8-43 PCD Read Configuration

|**Parameter 8-43 PCD Read Con-**<br>**figuration**|**Parameter 8-43.0 PCD Read**<br>**Configuration**|**Parameter 8-43.2 PCD Read**<br>**Configuration**|**Parameter 8-43.3 PCD Read**<br>**Configuration**|
|---|---|---|---|
|FC|[1603] Status word|[1697] Alarm Word 3|[1698] Warning Word 3|
|Modbus RTU||||
|Metasys N2<br>**able 14: Fieldbus Option using Para**|**meter**9-16 PCD Read Configuration|||
|**Parameter 9-16 PCD Read Con-**<br>**figuration**|**Parameter 9-16.0 PCD Read**<br>**Configuration**|**Parameter 9-16.2 PCD Read**<br>**Configuration**|**Parameter 9-16.3 PCD Read**<br>**Configuration**|
|VLT PROFIBUS DP MCA 101|[1603] Status word|[1697] Alarm Word 3|[1698] Warning Word 3|
|VLT PROFINET MCA 120||||

**Table 14: Fieldbus Option using Parameter** 9-16 PCD Read Configuration

**Table 15: Fieldbus Option using Parameter** 10-12 Process Data Config Read

|**Parameter 10-12 Process Data**|**Parameter 10-12.0 Process**|**Parameter 10-12.2 Process**|**Parameter 10-12.3 Process**|
|---|---|---|---|
|**Config Read**|**Data Config Read**|**Data Config Read**|**Data Config Read**|
|VLT DeviceNet MCA 104|[1603] Status word|[1697] Alarm Word 3|[1698] Warning Word 3|

**Table 16: Fieldbus Option using Parameter** 10-51 Process Data Config Read

|**Parameter 10-51 Process Data**|**Parameter 10-51.0 Process**|**Parameter 10-51.2 Process**|**Parameter 10-51.3 Process**|
|---|---|---|---|
|**Config Read**|**Data Config Read**|**Data Config Read**|**Data Config Read**|
|VLT CANopen MCA 105|[1603] Status word|[1697] Alarm Word 3|[1698] Warning Word 3|

<span id="page-42"></span>

**Table 17: Fieldbus Option using Parameter** 12-22 Process Data Config Read

|**Parameter 12-22 Process Data**|**Parameter 12-22.0 Process**|**Parameter 12-22.2 Process**|**Parameter 12-22.3 Process**|
|---|---|---|---|
|**Config Read**|**Data Config Read**|**Data Config Read**|**Data Config Read**|
|VLT EtherNet/IP MCA 121|[1603] Status word|[1697] Alarm Word 3|[1698] Warning Word 3|
|VLT Modbus TCP MCA 122||||
|VLT POWERLINK MCA 123||||

<span id="page-43"></span>
