# 4 BACnet Objects

The following objects are supported by VLT® BACnet/IP MCA 125:

- Device

- Binary input

- Binary output

- Binary value

- Analog input

- Analog output

- Analog value

- Multistate value

- Loop

- Notification class

- Calendar

- Schedule

- Trend log

- Event enrollment

- CharacterString value

- Exception calendar

## 4.1 Object Specifications

### 4.1.1 BACnet AI Objects

**Table 6: AI Objects**

|**ID**|**Object**<br>**name**|**R/W**|**Command-**<br>**able**|**COV**|**Parameter**|**Unit**|**Unit**<br>**change-**<br>**able**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AI:0|Analog in-<br>put 53|R|Yes|Yes|1662|%|No|Control<br>card|FC 102/FC<br>202|
|AI:1|Analog in-<br>put 54|R|Yes|Yes|1664|%|No|Control<br>card|FC 102/FC<br>202|
|AI:2|Analog in<br>X30/11|R|Yes|No|1675|%|No|MCB 101|FC 102/FC<br>202|
|AI:3|Analog in<br>X30/12|R|Yes|No|1676|%|No|MCB 101|FC 102/FC<br>202|
|AI:4|Analog in<br>X42/1|R|Yes|No|1830|V<sup>(1)(1)</sup>|No|MCB 109|FC 102/FC<br>202|
|AI:5|Analog in<br>X42/3|R|Yes|No|1831|V<sup>(1)</sup>|No|MCB 109|FC 102/FC<br>202|
|AI:6|Analog in<br>X42/5|R|Yes|No|1832|V<sup>(1)</sup>|No|MCB 109|FC 102/FC<br>202|
|AI:7|Analog in-<br>put X48/2|R|Yes|No|1836|%|No|MCB 114|FC 102/FC<br>202|

<span id="page-19"></span>

**Table 6: AI Objects -** (continued)

|**ID**|**Object**<br>**name**|**R/W**|**Command-**<br>**able**|**COV**|**Parameter**|**Unit**|**Unit**<br>**change-**<br>**able**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AI:8|Analog in-<br>put X48/4|R|Yes|No|1837|°C|Yes|MCB 114|FC 102/FC<br>202|
|AI:9|Analog in-<br>put X48/7|R|Yes|No|1838|°C|Yes|MCB 114|FC 102/FC<br>202|
|AI:10|Analog in-<br>put X48/10|R|Yes|No|1839|°C|Yes|MCB 114|FC 102/FC<br>202|
|AI:11|Analog in-<br>put X49/1|R|Yes|Yes|1840|V/A/T|Yes|MCB 115|FC 102/FC<br>202|
|AI:12|Analog in-<br>put X49/3|R|Yes|Yes|1841|V/A/T|Yes|MCB 115|FC 102/FC<br>202|
|AI:13|Analog in-<br>put X49/5|R|Yes|Yes|1842|V/A/T|Yes|MCB 115|FC 102/FC<br>202|
|AI:14|Pressure<br>sensor 1|R|–|No|3126|Pascal|No|Control<br>card|FC 102|
|AI:15|Pressure<br>sensor 2|R|–|No|3127|Pascal|No|Control<br>card|FC 102|
|AI:16|Pressure<br>sensor 3|R|–|No|3128|Pascal|No|Control<br>card|FC 102|
|AI:17|Pressure<br>sensor 4|R|–|No|3129|Pascal|No|Control<br>card|FC 102|

_1) This unit is defined in parameters_ 26-00 Terminal X42/1 Mode _,_ 26-01 Terminal X42/3 Mode _, and_ 26-02 Terminal X42/5 Mode _. The unit cannot be changed from the BACnet._

### 4.1.2 BACnet AO Objects

**Table 7: AO Objects**

|**ID**|**Object**<br>**name**|**Unit**|**Changeable**<br>**units**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|
|---|---|---|---|---|---|---|---|---|
|AO:0|Terminal 42<br>output bus<br>control|%|No|R/W|No|Yes|653|Control card|
|AO:1|Pulse out<br>#27 bus con-<br>trol|%|No|R/W|No|Yes|593|Control card|
|AO:2|Pulse out<br>#29 bus con-<br>trol|%|No|R/W|No|Yes|595|Control card|
|AO:3|Terminal<br>X30/8 out-<br>put bus con-<br>trol|%|No|R/W|No|Yes|663|MCB 101|
|AO:4|Analog out-<br>put X42/7|V|Yes|R/W|No|Yes|2643|MCB 109|

![](_img/p0019-07.png){width=720px}

<span id="page-20"></span>

**Table 7: AO Objects -** (continued)

|**ID**|**Object**<br>**name**|**Unit**|**Changeable**<br>**units**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|
|---|---|---|---|---|---|---|---|---|
|AO:5|Analog out-<br>put X42/9|V|Yes|R/W|No|Yes|2653|MCB 109|
|AO:6|Analog out-<br>put X42/11|V|Yes|R/W|No|Yes|2663|MCB 109|
|AO:7|Analog out-<br>put X49/7|V|Yes|R/W|No|Yes|3644|MCB 115|
|AO:8|Analog out-<br>put X49/9|V|Yes|R/W|No|Yes|3654|MCB 115|
|AO:9|Analog out-<br>put X49/11|V|Yes|R/W|No|Yes|3664|MCB 115|
|AO:10|Analog out-<br>put X45/1|V|Yes|R|No|Yes|1678|MCB 113|
|AO:11|Analog out-<br>put X45/3|V|Yes|R|No|Yes|1679|MCB 113|

### 4.1.3 BACnet AV Objects

**Table 8: AV Objects**

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:0|Speed act<br>value|%|No|R|Yes|No|1682|Control<br>card|FC 102/FC<br>202|
|AV:1|Input refer-<br>ence 1|%|No|R/W|No|Yes|1682|Control<br>card|FC 102/FC<br>202|
|AV:2|Input refer-<br>ence 2|%|No|R/W|No|Yes|1682|Control<br>card|FC 102/FC<br>202|
|AV:3|Output<br>speed|%|Yes|R|No|No|–|Control<br>card|FC 102/FC<br>202|
|AV:4|PID feed-<br>back|%|No|R|No|No|–|Control<br>card|FC 102/FC<br>202|
|AV:5|Motor cur-<br>rent|Amps|Yes|R|Yes|No|1614|Control<br>card|FC 102/FC<br>202|
|AV:6|Power|KW|Yes|R|Yes|No|1610|Control<br>card|FC 102/FC<br>202|
|AV:15|Motor ther-<br>mal|%|No|R|Yes|No|1618|Control<br>card|FC 102/FC<br>202|
|AV:21|Operating<br>hours|Hours|No|R|No|No|1500|Control<br>card|FC 102/FC<br>202|
|AV:22|Running<br>hours|Hours|No|R|No|No|1501|Control<br>card|FC 102/FC<br>202|
|AV:23|kWh<br>counter|kWh|Yes|R|No|No|1502|Control<br>card|FC 102/FC<br>202|

<span id="page-21"></span>

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:24|Motor volt-<br>age|V|Yes|R|No|No|1612|Control<br>card|FC 102/FC<br>202|
|AV:25|Frequency|Hz|No|R|Yes|No|1613|Control<br>card|FC 102/FC<br>202|
|AV:26|Torque|%|No|R|Yes|No|1622|Control<br>card|FC 102/FC<br>202|
|AV:27|DC link<br>voltage|V|Yes|R|No|No|1630|Control<br>card|FC 102/FC<br>202|
|AV:28|Heatsink<br>temp.|°Deg|Yes|R|No|No|1634|Control<br>card|FC 102/FC<br>202|
|AV:29|Inverter<br>thermal|%|No|R|No|No|1635|Control<br>card|FC 102/FC<br>202|
|AV:30|Setpoint 1|%|No|R/W|No|No|2021|Control<br>card|FC 102/FC<br>202|
|AV:31|Bus feed-<br>back 1|%|No|R/W|No|No|894|Control<br>card|FC 102/FC<br>202|
|AV:58|Sensorless<br>readout|None|No|R|Yes|No|1850|Control<br>card|FC 102/FC<br>202|
|AV:59|PID output|%|No|R|No|No|1658|Control<br>card|FC 102/FC<br>202|
|AV:60|PID set-<br>point|Same as<br>feedback<br>unit|No|R|No|No|1659|Control<br>card|FC 102/FC<br>202|
|AV:61|Alarm word<br>1|None|No|R|No|No|1690|Control<br>card|FC 102/FC<br>202|
|AV:62|Alarm word<br>2|None|No|R|No|No|1691|Control<br>card|FC 102/FC<br>202|
|AV:63|Alarm word<br>3|None|No|R|No|No|1697|Control<br>card|FC 102/FC<br>202|
|AV:65|External<br>reference|None|No|R|No|No|1650|Control<br>card|FC 102/FC<br>202|
|AV:66|Warning<br>word 1|None|No|R|No|No|1692|Control<br>card|FC 102/FC<br>202|
|AV:67|Warning<br>word 2|None|No|R|No|No|1693|Control<br>card|FC 102/FC<br>202|
|AV:68|Warning<br>word 3|None|No|R|No|No|1698|Control<br>card|FC 102/FC<br>202|
|AV:70|Feedback<br>[unit]|Same as<br>feedback<br>unit|No|R|Yes|No|1652|Control<br>card|FC 102/FC<br>202|

<span id="page-22"></span>

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:71|AirPressure<br>To Air Flow<br>2|M<sup>2</sup>/H|–|–|–|–|1857|Control<br>card|FC 102|
|AV:72|Flow|M<sup>2</sup>/H|–|–|–|–|2969|–|FC 202|
|AV:73|Cascade %<br>of total ca-<br>pacity|%|–|–|–|–|2792|MCO 102|FC 202|
|AV:74|Ext. status<br>word|None|–|–|–|–|1694|–|FC 102/FC<br>202|
|AV:75|Ext. status<br>word 2|None|–|–|–|–|1695|–|FC 102/FC<br>202|
|AV:80|Below level<br>threshold<br>[0]|Pascal|–|R/W|–|–|3121[0]|Control<br>card|FC 102|
|AV:81|Below level<br>threshold<br>[1]|Pascal|–|R/W|–|–|3121[1]|Control<br>card|FC 102|
|AV:82|Below level<br>threshold<br>[2]|Pascal|–|R/W|–|–|3121[2]|Control<br>card|FC 102|
|AV:83|Below level<br>threshold<br>[3]|Pascal|–|R/W|–|–|3121[3]|Control<br>card|FC 102|
|AV:84|Above level<br>threshold<br>[0]|Pascal|–|R/W|–|–|3122[0]|Control<br>card|FC 102|
|AV:85|Above level<br>threshold<br>[1]|Pascal|–|R/W|–|–|3122[1]|Control<br>card|FC 102|
|AV:86|Above level<br>threshold<br>[2]|Pascal|–|R/W|–|–|3122[2]|Control<br>card|FC 102|
|AV:87|Above level<br>threshold<br>[3]|Pascal|–|R/W|–|–|3122[3]|Control<br>card|FC 102|
|AV:88|On delay<br>time [0]|Sec.|–|R/W|–|–|3123[0]|Control<br>card|FC 102|
|AV:89|On delay<br>time [1]|Sec.|–|R/W|–|–|3123[1]|Control<br>card|FC 102|
|AV:90|On delay<br>time [2]|Sec.|–|R/W|–|–|3123[2]|Control<br>card|FC 102|
|AV:91|On delay<br>time [3]|Sec.|–|R/W|–|–|3123[3]|Control<br>card|FC 102|

<span id="page-23"></span>

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:92|Reset delay<br>time [0]|Sec.|–|R/W|–|–|3124[0]|Control<br>card|FC 102|
|AV:93|Reset delay<br>time [1]|Sec.|–|R/W|–|–|3124[1]|Control<br>card|FC 102|
|AV:94|Reset delay<br>Time [2]|Sec.|–|R/W|–|–|3124[2]|Control<br>card|FC 102|
|AV:95|Reset delay<br>time [3]|Sec.|–|R/W|–|–|3124[3]|Control<br>card|FC 102|
|AV:96|CBM Stator<br>[%]|%|No|R|Yes|No|4590|CBM li-<br>cense re-<br>quired|FC 102/FC<br>202|
|AV:97|CBM Load<br>[%]|%|No|R|Yes|No|4591|CBM li-<br>cense re-<br>quired|FC 102/FC<br>202|
|AV:98|CBM Sen-<br>sor 1 [%]|%|No|R|Yes|No|4592|CBM li-<br>cense re-<br>quired|FC 102/FC<br>202|
|AV:99|CBM Sen-<br>sor 2 [%]|%|No|R|Yes|No|4594|CBM li-<br>cense re-<br>quired|FC 102/FC<br>202|
|AV:100|CBM Sen-<br>sor 3 [%]|%|No|R|Yes|No|4596|CBM li-<br>cense re-<br>quired|FC 102/FC<br>202|
|AV:101|CBM Sen-<br>sor 4 [%]|%|No|R|Yes|No|4598|CBM li-<br>cense re-<br>quired|FC 102/FC<br>202|
|AV:102|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[0]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:103|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[1]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:104|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[2]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:105|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[3]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:106|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[4]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|

<span id="page-24"></span>

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:107|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[5]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:108|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[6]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:109|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[7]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:110|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[8]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:111|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[9]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:112|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[10]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:113|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[11]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:114|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[12]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:115|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[13]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:116|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[14]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:117|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[15]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:118|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[16]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:119|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[17]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:120|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[18]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|

<span id="page-25"></span>

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:121|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[19]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:122|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[20]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:123|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[21]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:124|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[22]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:125|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[23]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:126|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[24]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:127|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[25]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:128|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[26]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:129|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[27]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:130|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[28]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:131|Custom ob-<br>ject|User de-<br>fined|Yes|R/W|No|No|877[29]|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:132|Freeze fault<br>log for<br>download|–|Yes|R/W|No|No|–|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:133|Amount of<br>faults|–|No|R|No|No|–|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:134|Fault index|–|Yes|R/W|No|No|–|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|

<span id="page-26"></span>

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Comma**<br>**able**|**nd-**<br>**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:135|Fault num-<br>ber|–|No|R|No|No|4330/1530|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:136|Fault sub-<br>code|–|No|R|No|No|4331/1531|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:137|Fault time|–|No|R|No|No|4332/1532|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:138|Fault date|–|No|R|No|No|4333/1533|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:139|Fault set-<br>point|–|No|R|No|No|4334/1534|Soft-<br>ware for<br>MCA125|FC202|
|AV:140|Fault feed-<br>back|–|No|R|No|No|4335/1535|Soft-<br>ware for<br>MCA125|FC202|
|AV:141|Fault de-<br>mand|–|No|R|No|No|4336/1536|Soft-<br>ware for<br>MCA125|FC202|
|AV:142|Fault speed|–|No|R|No|No|4338/1538|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:143|Fault dura-<br>tion|–|No|R|No|No|4339|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:144|Fault ext.<br>ref|–|No|R|No|No|4340/4040|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:145|Fault fre-<br>quency|–|No|R|No|No|4341/4041|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:146|Fault cur-<br>rent|–|No|R|No|No|4342/4042|Soft-<br>ware for<br>MCA125|FC 102/ FC<br>202|
|AV:147|Fault volt-<br>age|–|No|R|No|No|4343/4043|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:148|Fault DC<br>link voltage|–|No|R|No|No|4344/4044|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|

<span id="page-27"></span>

|**ID**|**Object**<br>**name**|**Unit**|**Change-**<br>**able Unit**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter**|**Available**<br>**from**|**Drive**<br>**series**|
|---|---|---|---|---|---|---|---|---|---|
|AV:149|Fault con-<br>trol word|–|No|R|No|No|4345/4045|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:150|Fault status<br>word|–|No|R|No|No|4346/4046|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:151|Fault<br>torque|–|No|R|No|No|4347/4047|Soft-<br>ware for<br>MCA125|FC 102/FC<br>202|
|AV:152|Fault CBM<br>value|–|No|R|No|No|4348/4048|Software<br>AND CBM<br>license for<br>MCA125|FC 102/FC<br>202|
|AV:153|Fault CBM<br>threshold|–|No|R|No|No|4349/4049|Software<br>AND CBM<br>license for<br>MCA125|FC 102/FC<br>202|

### 4.1.4 BACnet BI Objects

**Table 9: BI Objects**

|**ID**|**Object name**|**Unit**|**R/W**|**Commandable**|**Parameter**|**Available from**|
|---|---|---|---|---|---|---|
|BI:0|Digital input<br>term 33|On/Off|R|Yes|1660, bit 0|Control card|
|BI:1|Digital input<br>term 32|On/Off|R|Yes|1660, bit 1|Control card|
|BI:2|Digital input<br>term 29|On/Off|R|Yes|1660, bit 2|Control card|
|BI:3|Digital input<br>term 27|On/Off|R|Yes|1660, bit 3|Control card|
|BI:4|Digital input<br>term 19|On/Off|R|Yes|1660, bit 4|Control card|
|BI:5|Digital input<br>term 18|On/Off|R|Yes|1660, bit 5|Control card|
|BI:6|Digital input<br>term 37|On/Off|R|Yes|1660, bit 6|Control card|
|BI:7|Digital input<br>GPIO term X30/4|On/Off|R|Yes|1660, bit 7|MCB 101|
|BI:8|Digital input<br>GPIO term X30/3|On/Off|R|Yes|1660, bit 8|MCB 101|
|BI:9|Digital input<br>GPIO term X30/2|On/Off|R|Yes|1660, bit 9|MCB 101|

<span id="page-28"></span>

**Table 9: BI Objects -** (continued)

|**ID**|**Object name**|**Unit**|**R/W**|**Commandable**|**Parameter**|**Available from**|
|---|---|---|---|---|---|---|
|BI:10|Digital input ext.<br>relay card X46/13|On/Off|R|Yes|1660, bit 10|MCB 113|
|BI:11|Digital input ext.<br>relay card X46/11|On/Off|R|Yes|1660, bit 11|MCB 113|
|BI:12|Digital input ext.<br>relay card X46/09|On/Off|R|Yes|1660, bit 12|MCB 113|
|BI:13|Digital input ext.<br>relay card X46/07|On/Off|R|Yes|1660, bit 13|MCB 113|
|BI:14|Digital input ext.<br>relay card X46/05|On/Off|R|Yes|1660, bit 14|MCB 113|
|BI:15|Digital input ext.<br>relay card X46/03|On/Off|R|Yes|1660, bit 15|MCB 113|
|BI:16|Digital input ext.<br>relay card X46/01|On/Off|R|Yes|1660, bit 16|MCB 113|

### 4.1.5 BACnet BO Objects

**Table 10: BO Objects**

|**ID**|**Object name**|**Unit**|**R/W**|**Commandable**|**Parameter**|**Available from**|
|---|---|---|---|---|---|---|
|BO:0|Digital output<br>term 27|On/Off|R/W|Yes|5-90, bit 0|Control card|
|BO:1|Digital output<br>term 29|On/Off|R/W|Yes|5-90, bit 1|Control card|
|BO:2|GPIO output<br>term X30/6|On/Off|R/W|Yes|5-90, bit 2|MCB 101|
|BO:3|GPIO output<br>term X30/7|On/Off|R/W|Yes|5-90, bit 3|MCB 101|
|BO:4|Relay 1|On/Off|R/W|Yes|5-90, bit 4|Control card|
|BO:5|Relay 2|On/Off|R/W|Yes|5-90, bit 5|Control card|
|BO:6|Option B relay 1<br>output|On/Off|R/W|Yes|5-90, bit 6|MCB 105|
|BO:7|Option B relay 2<br>output|On/Off|R/W|Yes|5-90, bit 7|MCB 105|
|BO:8|Option B relay 3<br>output|On/Off|R/W|Yes|5-90, bit 8|MCB 105|
|BO:9|Digital input pro-<br>grammable op.<br>term X49/7|On/Off|R/W<sup>(1)(1)</sup>|Yes|5-90, bit 24|MCB 115|
|BO:10|Digital input pro-<br>grammable op.<br>term X49/9|On/Off|R/W<sup>(1)</sup>|Yes|5-90, bit 25|MCB 115|

<span id="page-29"></span>

**Table 10: BO Objects -** (continued)

|**ID**|**Object name**|**Unit**|**R/W**|**Commandable**|**Parameter**|**Available from**|
|---|---|---|---|---|---|---|
|BO:11|Digital input pro-<br>grammable op.<br>term X49/11|On/Off|R/W<sup>(1)</sup>|Yes|5-90, bit 26|MCB 115|
|BO:12|Extended relay<br>card 1 output|On/Off|R/W<sup>(1)</sup>|Yes|16-71, bit 4|MCB 113|
|BO:13|Extended relay<br>card 2 output|On/Off|R/W<sup>(1)</sup>|Yes|16-71, bit 3|MCB 113|
|BO:14|Extended relay<br>card 3 output|On/Off|R/W<sup>(1)</sup>|Yes|16-71, bit 2|MCB 113|
|BO:15|Extended relay<br>card 4 output|On/Off|R/W<sup>(1)</sup>|Yes|16-71, bit 7|MCB 113|

_1) Write can only be done if parameters_ 36-41 Terminal X49/7 Digital Output _,_ 36-51 Terminal X49/9 Digital Output _,_ 36-61 Terminal X49/11 Digital Output _are set to_ [45] Bus ctrl _,_ [46] Bus ctrl, 1 if timeout _,_ [47] Bus ctrl, 0 if timeout _._

### 4.1.6 BACnet BV Objects

**Table 11: BV Objects**

|**ID**|**Object name**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter +**<br>**Bit #**|**Available from**|**Drive series**|
|---|---|---|---|---|---|---|---|
|BV:1|RUN/STOP<br>command|R/W|No|Yes|CTW=047c +<br>bit 15|Control card|–|
|BV:2|REF 1/REF 2 se-<br>lect|R/W|No|Yes|Note 1|Control card|–|
|BV:3|Fault reset<br>command|R/W|No|No|CTW bit 7|Control card|–|
|BV:4|RUN/STOP<br>monitor|R|No|No|STW bit 1|Control card|–|
|BV:5|OK/FAULT<br>monitor|R|No|No|STW bits 3, 6,<br>and 7|Control card|–|
|BV:6|HAND/AUTO<br>reference|R|No|No|16-95 bit 1|Control card|–|
|BV:21|Warning|R|No|No|STW bit 7|Control card|–|
|BV:22|Trip|R|No|No|STW bit 3|Control card|–|
|BV:23|Triplock|R|No|No|STW bit 6|Control card|–|
|BV:24|Coasting|R/W|No|Yes|CTW bit 3|Control card|–|
|BV:25|CW/CCW|R/W|No|Yes|CTW bit 15|Control card|–|
|BV:26|Jog|R/W|No|Yes|CTW bit 8|Control card|–|
|BV:27|Reset|R/W|No|Yes|CTW bit 7|Control card|–|
|BV:28|Reset KWh<br>counter|R/W|No|Yes|1506|Control card|–|
|BV:29|Reset running<br>hours counter|R/W|No|No|1507|Control card|–|

<span id="page-30"></span>

**Table 11: BV Objects -** (continued)

|**ID**|**Object name**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter +**<br>**Bit #**|**Available from**|<br>**Drive series**|
|---|---|---|---|---|---|---|---|
|BV:30|Reverse|R/W|No|No|CTW bit 15|Control card|–|
|BV:31|Speed = refer-<br>ence|R|No|No|STW bit 8|Control card|–|
|BV:32|Bus control|R|No|No|STW bit 9|Control card|–|
|BV:33|Running|R|No|No|STW bit 11|Control card|–|
|BV:34|Ramp 1/Ramp<br>2|R/W|No|Yes|CTW bit 9|Control card|–|
|BV:35|ECB test mode|R|No|No|3110 bit 0|MCO 104|–|
|BV:36|ECB drive<br>mode|R|No|No|3110 bit 1|MCO 104|–|
|BV:37|ECB auto. by-<br>pass enable|R|No|No|3110 bit 2|MCO 104|–|
|BV:38|ECB bypass<br>mode|R|No|No|3110 bit 3|MCO 104|–|
|BV:39|Deragging sta-<br>tus|–|No|–|1694 bit 23|–|FC 202|
|BV:40|Pre/post lube|–|No|–|1699 bit 3|–|FC 202|
|BV:41|Sleep mode<br>status|–|No|–|1695 bit 21|–|FC 202|
|BV:42|Sleep mode<br>command|R/W|No|–|592 bit 0|–|FC 202|
|BV:43|Pipe filling|–|No|–|1695 bit 23|–|FC 202|
|BV:44|External inter-<br>lock|–|No|–|0592 bit 1|–|FC 202|
|BV:45|Latched pump<br>derag|–|No|–|0592 bit 2|–|FC 202|
|BV:46|Flow confirma-<br>tion|–|No|–|0592 bit 3|–|FC 202|
|BV:47|End of curve|–|No|–|1691 bit7 ||<br>1693 bit 7|–|FC 202|
|BV:48|Broken belt|–|No|–|1691 bit 8 ||<br>1693 bit 8|–|FC 202|
|BV:49|No flow|–|No|–|1691 bit 5 ||<br>1693 bit 5|–|FC 202|
|BV:50|Dry pump|–|No|–|1691 bit 6 ||<br>1693 bit 6|–|FC 202|
|BV:51|User defined<br>alerts|–|No|–|1699 bit 4|–|FC 202|
|BV:52|Emergency<br>mode (fire<br>mode) active|–|No|–|1695 bit 25|–|FC 202|

<span id="page-31"></span>

**Table 11: BV Objects -** (continued)

|**ID**|**Object name**|**R/W**|**COV**|**Command-**<br>**able**|**Parameter +**<br>**Bit #**|**Available from**|**Drive series**|
|---|---|---|---|---|---|---|---|
|BV:53|Emergency<br>mode (fire<br>mode) was ac-<br>tive|–|No|–|1693 bit 3|–|FC 202|
|BV:54|CBM motor<br>overload warn-<br>ing|–|No|–|1698 bits 18,<br>19, 28, 29, 30,<br>or 31|CBM license<br>required|FC 102/FC 202|
|BV:55|CBM motor<br>overload alarm|–|No|–|1697 bits 25,<br>30, or 31|CBM license<br>required|FC 102/FC 202|
|BV:56|CBM sensor<br>warning|–|No|–|1698 bits 20 to<br>27|CBM license<br>required|FC 102/FC 202|
|BV:57|CBM sensor<br>alarm|–|No|–|1697 bits 26 to<br>29|CBM license<br>required|FC 102/FC 202|

### 4.1.7 BACnet Multistate

**Table 12: Multistate**

|**ID**|**Object name**|**R/W**|**COV**|**Commandable**|**Parameter + Bit**<br>**#**|**Available from**|
|---|---|---|---|---|---|---|
|MSV:0|Smart logic con-<br>troller state|R|No|No|1638|Control card|
|MSV:1|Active setup|R/W|No|Yes|CTW bit 13 and<br>14|Control card|
|MSV:3|Configuration<br>mode|R/W|No|No|100|Control card|
|MSV:4|Pressure sensor 1<br>cmp states|R|Yes|–|3130|Control card|
|MSV:5|Pressure sensor 2<br>cmp states|R|Yes|–|3130|Control card|
|MSV:6|Pressure sensor 3<br>cmp states|R|Yes|–|3130|Control card|
|MSV:7|Pressure sensor 4<br>cmp states|R|Yes|–|3130|Control card|
|MSV:8|CBM stator wind-<br>ing|R|Yes|–|45-01 [0]|CBM license re-<br>quired|
|MSV:9|CBM load enve-<br>lope|R|Yes|–|45-01 [1]|CBM license re-<br>quired|
|MSV:10|CBM sensor 1|R|Yes|–|45-01 [2]|CBM license re-<br>quired|
|MSV:11|CBM sensor 2|R|Yes|–|45-01 [3]|CBM license re-<br>quired|

<span id="page-32"></span>

**Table 12: Multistate -** (continued)

|**ID**|**Object name**|**R/W**|**COV**|**Commandable**|**Parameter + Bit**<br>**#**|**Available from**|
|---|---|---|---|---|---|---|
|MSV:12|CBM sensor 3|R|Yes|–|45-01 [4]|CBM license re-<br>quired|
|MSV:13|CBM sensor 4|R|Yes|–|45-01 [5]|CBM license re-<br>quired|

### 4.1.8 BACnet Notification Class

**Table 13: Notification Class**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|NC:0|Warning notifier|R/W|None, MCA 125|MCA 125|
|NC:1|Trip notifier|R/W|None, MCA 125|MCA 125|
|NC:3|Triplock notifier|R/W|None, MCA 125|MCA 125|
|NC:100|NC 100|R/W|None, MCA 125|MCA 125|
|NC:200|NC 200|R/W|None, MCA 125|MCA 125|
|NC:300|NC 300|R/W|None, MCA 125|MCA 125|
|NC:400|NC 400|R/W|None, MCA 125|MCA 125|

### 4.1.9 BACnet Trend Log

**Table 14: Trend Log**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|TL:0|Trend log 0|R/W|–|MCA 125|
|TL:1|Trend log 1|R/W|–|MCA 125|
|TL:2|Trend log 2|R/W|–|MCA 125|
|TL:3|Trend log 3|R/W|–|MCA 125|
|TL:4|Trend log 4|R/W|–|MCA 125|
|TL:5|Trend log 5|R/W|–|MCA 125|
|TL:6|Trend log 6|R/W|–|MCA 125|

### 4.1.10 BACnet Loop Object

**Table 15: Loop Object**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|Loop:0|Drive close loop|R/W|2093, 2094, 2095|MCA 125|

### 4.1.11 BACnet Event Enrollment

**Table 16: Event Enrollment**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|EE:0|Event enrollment 0|R/W|None, MCA 125|MCA 125|
|EE:1|Event enrollment 1|R/W|None, MCA 125|MCA 125|

<span id="page-33"></span>

**Table 16: Event Enrollment -** (continued)

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|EE:2|Event enrollment 2|R/W|None, MCA 125|MCA 125|
|EE:3|Event enrollment 3|R/W|None, MCA 125|MCA 125|
|EE:4|Event enrollment 4|R/W|None, MCA 125|MCA 125|
|EE:5|Event enrollment 5|R/W|None, MCA 125|MCA 125|
|EE:6|Event enrollment 6|R/W|None, MCA 125|MCA 125|
|EE:7|Event enrollment 7|R/W|None, MCA 125|MCA 125|
|EE:8|Event enrollment 8|R/W|None, MCA 125|MCA 125|
|EE:9|Event enrollment 9|R/W|None, MCA 125|MCA 125|
|EE:10|Event enrollment 10|R/W|None, MCA 125|MCA 125|
|EE:11|Event enrollment 11|R/W|None, MCA 125|MCA 125|
|EE:12|Event enrollment 12|R/W|None, MCA 125|MCA 125|
|EE:13|Event enrollment 13|R/W|None, MCA 125|MCA 125|

### 4.1.12 BACnet CharacterString Value

**Table 17: CharacterString Value**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|**Drive**|
|---|---|---|---|---|---|
|CSV:1|Pump status|R|None, MCA 125|MCA 125|FC 202|

### 4.1.13 BACnet Schedule Object

**Table 18: Schedule Object**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|SO:0|Drive schedule 0|R/W|None, MCA 125|MCA 125|
|SO:1|Drive schedule 1|R/W|None, MCA 125|MCA 125|
|SO:2|Drive schedule 2|R/W|None, MCA 125|MCA 125|
|SO:3|Drive schedule 3|R/W|None, MCA 125|MCA 125|
|SO:4|Drive schedule 4|R/W|None, MCA 125|MCA 125|
|SO:5|Drive schedule 5|R/W|None, MCA 125|MCA 125|

### 4.1.14 BACnet Exception Calendar

**Table 19: Exception Calendar**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|CO:0|Exception calendar|R/W|None, MCA 125|MCA 125|
|CO:1|Exception calendar|R/W|None, MCA 125|MCA 125|
|CO:2|Exception calendar|R/W|None, MCA 125|MCA 125|
|CO:3|Exception calendar|R/W|None, MCA 125|MCA 125|
|CO:4|Exception calendar|R/W|None, MCA 125|MCA 125|
|CO:5|Exception calendar|R/W|None, MCA 125|MCA 125|

<span id="page-34"></span>

### 4.1.15 BACnet Event Log

**Table 20: Event Log**

|**ID**|**Object name**|**R/W**|**Parameter**|**Available from**|
|---|---|---|---|---|
|EO:0|Event log|R|None, MCA125|MCA125|

<span id="page-35"></span>
