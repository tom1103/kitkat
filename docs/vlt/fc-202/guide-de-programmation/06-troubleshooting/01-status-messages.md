# 6.1 Status Messages

## 6.1.1 Warnings and Alarms

A warning or an alarm is signaled by the relevant indicator light on the front of the drive and indicated by a code on the display.

A warning remains active until its cause is no longer present. Under certain circumstances, operation of the motor may still be continued. Warning messages may be critical, but are not necessarily so.

In the event of an alarm, the drive trips. Reset the alarm to resume operation once the cause has been rectified.

3 ways to reset:

- Press [ _Reset_ ].

- Via a digital input with the reset function.

- Via serial communication/optional fieldbus.

**NOTE:** After a manual reset pressing [ _Reset_ ], press [ _Auto On_ ] to restart the motor.

If an alarm cannot be reset, the reason may be that its cause has not been rectified, or the alarm is trip locked.

Alarms that are trip locked offer extra protection, meaning that the mains supply must be switched off before the alarm can be reset. After being switched back on, the drive is no longer blocked and can be reset once the cause has been rectified.

Alarms that are not trip locked can also be reset using the automatic reset function in parameter 14-20 Reset Mode (Warning: Automatic wake up is possible.)

If a warning or alarm is marked against a code in the alarm/warning code list, this means that either a warning occurs before an alarm, or it is possible to specify whether a warning or an alarm should be shown for a given fault.

This is possible, for instance, in parameter 1-90 Motor Thermal Protection. After an alarm or trip, the motor carries on coasting, and the alarm and warning flash. Once the problem has been rectified, only the alarm continues flashing until the drive is reset.

**NOTE:** No missing motor phase detection (numbers 30-32) and no stall detection are active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

## 6.1.2 Alarm/Warning Code List

**NOTE:** If more selections are marked as default, it indicates that the warning changes to an alarm after a certain time.

- X = Default

- (X) = Possible selection

- – = Not relevant

<span id="page-709"></span>

**Table 86: Alarm/Warning Code List**

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**_p_<br>_gency Mode_<br>**alarms caus**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br>_arameter 24_<br>_Alarm Handli_<br>**e a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ng_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|1|10 volts low|X|–|–|Parameter<br>14-90.0 Fault<br>Level|Ignored|Ignored|Warning|–|
|2|Live zero error|(X)|(X)|–|Parameter<br>6-01 Live<br>Zero Timeout<br>Function,<br>Parameter6-02<br>Fire Mode Live<br>Zero Timeout<br>Function|Ignored|Ignored|(Warning/<br>Trip)|–|
|3|No motor|(X)|–|–|Parameter1-80<br>Function at<br>Stop|Ignored|Ignored|(Warning/<br>Trip)|–|
|4|Mains ph. loss|(X)|(X)|(X)|Parameter<br>14-12 Response<br>to Mains<br>Imbalance|Ignored|Ignored|(Warning/<br>Trip)|X|
|5|DC voltage<br>high|X|–|–|–|Ignored|Ignored|Warning|–|
|6|DC voltage<br>low|X|–|–|–|Ignored|Ignored|Warning|–|
|7|DC overvolt|X|X|–|–|Trip+Reset|Trip|Warning/<br>Trip|–|
|8|DC undervolt|X|X|–|–|Trip+Reset|Trip|Warning/<br>Trip|–|
|9|Inverter<br>overld.|X|X|–|Alternatively,<br>parameter<br>14-61 Function<br>at Inverter<br>Overloadcan<br>be set to[0] De-<br>rate|Ignored|Ignored|Warning/<br>Trip|X|
|||X|–|–|Alternatively,<br>parameter<br>14-90 Fault<br>Settingscan be<br>set to[0] Off|||||

<span id="page-710"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**_p_<br>_gency Mode_<br>**alarms caus**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br>_arameter 24_<br>_Alarm Handl_<br>**e a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ing_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|10|Motor ETR<br>over|(X)|(X)|–|Parameter1-90<br>Motor Thermal<br>Protection|Ignored|Ignored|(Warning/<br>Trip)|–|
|11|Motor th over|(X)|(X)|–|Parameter1-90<br>Motor Thermal<br>Protection|Ignored|Ignored|(Warning/<br>Trip)|–|
|12|Torque limit|X|X|–|Parameter<br>14-90.6 Fault<br>leveland<br>parameter<br>14-25 Trip<br>Delay at<br>Torque Limit|Ignored|Ignored|Warning/<br>Trip|–|
|13|Overcurrent|X|X|X|Parameter<br>14-90 Fault<br>Settings|Trip+Reset|Trip|Trip lock|–|
|14|Ground fault|X|X|X|Parameter<br>14-90.4 Fault<br>Level|Trip+Reset|Trip|Trip|–|
|15|Incomp. HW|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|16|Short circuit|–|X|X|Parameter<br>14-90.8 Fault<br>Leveldefault is<br>Trip Lock|Trip+Reset|Trip|Trip lock|–|
|17|Ctrl. word TO|(X)|(X)|–|Parameter<br>8-04 Control<br>Word Timeout<br>Function,<br>default[0] Off|Ignored|Ignored|(Warning/<br>Trip)|–|
|18|Start failed|–|X|–|–|Ignored|Ignored|Trip|–|
|20|Temp. input<br>error|–|–|–|–|–|–|–|–|
|21|Param error|–|–|–|–|–|–|–|–|
|23|Internal fans|X|–|–|Parameter<br>14-53 Fan<br>Monitor|Ignored|Ignored|(Warning/<br>Trip)|–|

<span id="page-711"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in** <br>_gency Mode_<br>**alarms caus**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br>_parameter 24_<br>_Alarm Handli_<br>**e a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ng_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|24|External fans|X|–|–|Parameter<br>14-53 Fan<br>Monitor|Ignored|Ignored|(Warning/<br>Trip)|–|
|25|Brake resistor|X|–|–|–|Ignored|Ignored||–|
|26|Brake over-<br>load|(X)|(X)|–|Parameter2-13<br>Brake Power<br>Monitoring,<br>default[0] Off|Ignored|Ignored|(Warning/<br>Trip)|–|
|27|Brake IGBT|X|X|–|–|Ignored|Ignored|Warning/<br>Trip|–|
|28|Brake check|(X)|(X)|–|Parameter2-15<br>Brake Check|Ignored|Ignored|(Warning/<br>Trip lock)|–|
|29|Power mod-<br>ule temp|–|–|X|Parameter<br>14-90.9 Fault<br>Level|Ignored|Ignored|Trip lock|X|
|30|U phase loss|(X)|(X)|(X)|Alternatively,<br>parameter4-58<br>Missing Motor<br>Phase Function<br>can be set to<br>[0] Disable.|Ignored|Ignored|Trip lock|–|
|||–|–|X|Parameter<br>14-90.16 Fault<br>Level|||||
|31|V phase loss|(X)<br>–|(X)<br>–|(X)<br>X|Alternatively,<br>parameter4-58<br>Missing Motor<br>Phase Function<br>can be set to<br>[0] Disable.<br>Parameter<br>14-90.16 Fault<br>Level|Ignored|Ignored|Trip lock|–|

<span id="page-712"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handli_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ng_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|32|W phase loss|(X)<br>–|(X)<br>–|(X)<br>X|Alternatively,<br>parameter4-58<br>Missing Motor<br>Phase Function<br>can be set to<br>[0] Disable.<br>Parameter<br>14-90.16 Fault<br>Level|Ignored|Ignored|Trip lock|–|
|33|Inrush fault|–|X|X|–|Ignored|Ignored|Trip lock|X|
|34|Fieldbus fault|X|X|–|Parameter<br>14-90.27 Fault<br>Level|Ignored|Ignored|Warning/<br>Trip|–|
|35|Option fault|–|–|–|–|Ignored|Ignored|Warning|–|
|36|Mains failure|X|X|–|Parameter<br>14-10 Mains<br>Failure, default<br>[0] Off|Ignored|Ignored|(Warning/<br>Trip)|–|
|37|Phase imbal-<br>ance|–|X|–||||||
|38|Internal fault|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|X|
|39|Heat sink sen-<br>sor|–|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|40|Overload T27|(X)|–|–|Parameter<br>5-00 Digital<br>I/O Mode,<br>parameter5-01<br>Terminal 27<br>Mode|Ignored|Ignored|(Warning)|–|
|41|Overload T29|(X)|–|–|Parameter<br>5-00 Digital<br>I/O Mode,<br>parameter5-02<br>Terminal 29<br>Mode|Ignored|Ignored|(Warning)|–|
|42|Ovrld X30/6-7|(X)|–|–|–|–|–|–|–|

![](../_img/p0712-03.png){width=703px}

<span id="page-713"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handli_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ng_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|43|Ext. supply<br>(option)|X|–|–|–|–|–|–|–|
|45|Ground fault 2|X|X<sup>(1)(1)</sup>|X|Parameter<br>14-90.5 Fault<br>Level|Ignored|Ignored|Trip|–|
|46|Pwr. card sup-<br>ply|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|47|24 V supply<br>low|X|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|–|
|48|1.2 V supply<br>low|–|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|–|
|49|Speed limit|–|X|–|Parameter1-86<br>Trip Low Speed<br>[RPM]|Ignored|Ignored|Warning/(<br>Trip)|–|
|50|AMA calibra-<br>tion|–|X|–|–|Ignored|Ignored|Trip|–|
|51|AMA<br>Unom,Inom|–|X|–|–|Ignored|Ignored|Trip|–|
|52|AMA low Inom|–|X|–|–|Ignored|Ignored|Trip|–|
|53|AMA big mo-<br>tor|–|X|–|–|Ignored|Ignored|Trip|–|
|54|AMA small<br>mot|–|X|–|–|Ignored|Ignored|Trip|–|
|55|AMA par.<br>range|–|X|–|–|Ignored|Ignored|Trip|–|
|56|AMA interrupt|–|X|–|–|Ignored|Ignored|Trip|–|
|57|AMA timeout|–|X|–|–|Ignored|Ignored|Trip|–|
|58|AMA internal|X|X|–|–|Ignored|Ignored|Trip|–|
|59|Current limit|X|–|–|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Warning|–|
|60|External inter-<br>lock|–|X|–|–|Ignored|Ignored|Warning|–|
|61|Tracking error|(X)|(X)|–|–|–|–|–|––|

<span id="page-714"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handl_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ing_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|62|Output freq.<br>lim.|X|–|–|–|Ignored|Ignored|Warning|–|
|63|Mech. brake<br>low|–|(X)|–|–|–|–|–|–|
|64|Voltage limit|X|–|–|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Warning|–|
|65|Ctrl. card<br>temp|X|X|X|Parameter<br>14-90.11 Fault<br>Level|Ignored|Ignored|Trip lock|X|
|66|Low temp.|X|–|–|–|Ignored|Ignored|Warning|–|
|67|Option<br>change|–|X|–|–|Ignored|Ignored|Trip|–|
|68|Safe stop|(X)|(X)<sup>(1)</sup>|–|Parameter5-19<br>Terminal 37<br>Safe Stop|Trip|Trip|Trip|–|
|69|Pwr. card<br>temp|–|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|70|Illegal FC con-<br>fig|–|–|X|–|Ignored|Ignored|Trip lock|–|
|71|PTC 1 safe<br>stop|X|X<sup>(1)</sup>|–|–|Ignored|Ignored|Warning/<br>Trip|–|
|72|Dangerous<br>failure|–|–|X<sup>(1)</sup>|–|Ignored|Ignored|Trip lock|–|
|73|Safe stop auto<br>restart|(X)|(X)|–|Parameter5-19<br>Terminal 37<br>Safe Stop|Ignored|Ignored|(Warning/<br>Trip)|–|
|76|Power unit<br>setup|X|–|–|–|Ignored|Ignored|Warning|–|
|77|Reduced<br>power mode|X|–|–|Parameter<br>14-59 Actual<br>Number of<br>Inverter Units|–|–|–|–|
|79|Illegal PS con-<br>fig|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|80|Drive initial-<br>ized|–|X|–|–|Ignored|Ignored|Trip|–|

<span id="page-715"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in** <br>_gency Mode_<br>**alarms caus**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br>_parameter 24_<br>_Alarm Handl_<br>**e a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ing_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|81|CSIV corrupt|–|X|–|–|–|–|–|–|
|82|CSIV parame-<br>ter error|–|X|–|–|–|–|–|–|
|90|Feedback<br>mon.|(X)|(X)|–|–|–|–|–|–|
|91|AI54 set<br>wrong|–|–|X|–|Ignored|Ignored|Trip lock|–|
|92|No-flow|(X)|(X)|–|Parameter<br>22-23 No-flow<br>Function|Ignored|Ignored|(Warning/<br>Trip)|–|
|93|Dry pump|(X)|(X)|(X)|Parameter<br>22-26 Dry<br>Pump Function|Ignored|Ignored|(Warning/<br>Trip)|–|
|94|End of curve|(X)|(X)|(X)|Parameter<br>22-50 End of<br>Curve Function|Ignored|Ignored|(Warning/<br>Trip)|–|
|95|Broken belt|(X)|(X)|(X)|Parameter<br>22-60 Broken<br>Belt Function|Ignored|Ignored|(Warning/<br>Trip)|–|
|96|Start delayed|X|–|–|–|Ignored|Ignored|Warning|–|
|97|Stop delayed|X|–|–|–|Ignored|Ignored|Warning|–|
|98|Clock fault|(X)|(X)|(X)|–|Ignored|Ignored|Warning|–|
|99|Locked rotor|–|(X)|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip/Trip<br>lock|–|
|100|Derag limit<br>fault|–|–|–||Ignored|Ignored|–||
|104|Mixing fans|X|X|–|Parameter<br>14-53 Fan<br>Monitor|Ignored|Ignored|(Warning/<br>Trip)|–|
|124|User alert|(X)|(X)|(X)|Parameter<br>group13-9*<br>User Defined<br>Alerts|Ignored|Ignored|(Warning/<br>Trip)|–|
|129|I2C comm.<br>failure|X|–|–|–|–|–|–|–|
|144|Inrush supply|–|–|–|–|–|–|–|–|

<span id="page-716"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handl_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ing_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|145|Ext. SCR dis-<br>able|–|X|–|–|–|–|–|–|
|146|Mains voltage|X|X|–|–|–|–|–|–|
|147|Mains fre-<br>quency|X|X|–|–|–|–|–|–|
|148|System temp|X|X|–|–|–|–|–|–|
|161|Feedback not<br>ready|X|–|–|–|–|–|–|–|
|162|Memory error|–|–|–|–|–|–|–|–|
|163|ATEX ETR<br>cur.lim.warnin<br>g|X|–|–|–|–|–|–|–|
|164|ATEX ETR<br>cur.lim.alarm|–|X|–|–|–|–|–|–|
|165|ATEX ETR<br>freq.lim.warni<br>ng|X|–|–|–|–|–|–|–|
|166|ATEX ETR<br>freq.lim.alarm|–|X|–|–|–|–|–|–|
|200|Emergency<br>mode|–|–|–|–|Ignored|Ignored|Warning|–|
|201|Emerg. m was<br>active|–|–|–|–|Ignored|Ignored|Warning|–|
|202|Emerg. m lim-<br>its exceeded|X|–|X|–|Ignored|Ignored|Warning|–|
|217|Protection<br>mode|X|–|–|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Warning|–|
|219|Pump inter-<br>lock|X|–|–|–|Ignored|Ignored|Warning|–|
|220|Overload trip|–|X|–|–|–|–|–|–|
|221|Bypass inter-<br>lock|–|X|–|–|–|–|–|–|
|222|M2 open<br>failed|–|–|X|–|–|–|–|–|
|223|M2 close<br>failed|–|–|X|–|–|–|–|–|

<span id="page-717"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms caus**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handli_<br>**e a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ng_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|224|M3 open<br>failed|–|–|X|–|–|–|–|–|
|225|Overload<br>X59/3-6|X|–|–|–|–|–|–|–|
|226|M3 close<br>failed|–|–|X|–|–|–|–|–|
|227|Bypass com<br>error||||–|–|–|–|–|
|228|APU low volt-<br>age|X|–|–|–|–|–|–|–|
|229|Motor dis-<br>conn.|X|–|–|–|–|–|–|–|
|230|Read failed|–|X|–|–|–|–|–|–|
|231|Read com-<br>plete|–|X|–|–|–|–|–|–|
|232|Read in<br>progress|–|X|–|–|–|–|–|–|
|239|SAS file in-<br>valid|–|X|–|–|–|–|–|–|
|240|Write failed|–|X|–|–|–|–|–|–|
|241|Write com-<br>plete|–|X|–|–|–|–|–|–|
|242|Write in<br>progress|–|X|–|–|–|–|–|–|
|243|Brake IGBT|(X)|(X)|(X)|Parameter2-13<br>Brake Power<br>Monitoring,<br>default[0] Off|Ignored|Ignored|Warning/<br>Trip|–|
|244|Heat sink<br>temp|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|245|Heat sink sen-<br>sor|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|246|Pwr. card sup-<br>ply|–|–|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|

<span id="page-718"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handl_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ing_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|247|Pwr. card<br>temp|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|248|Illegal PS con-<br>fig|–|–|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|249|Rect. low<br>temp.|X|–|–|–|–|–|–|––|
|250|New spare<br>part|–|–|X|–|Ignored|Ignored|Trip lock|–|
|251|New type<br>code|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|252|X49/7 over-<br>load|–|–|–|–|–|–|–|–|
|253|X49/9 over-<br>load|–|–|–|–|–|–|–|–|
|254|X49/11 over-<br>load|–|–|–|–|–|–|–|–|
|258|Missing motor|–|–|–|–|–|–|–|–|
|259|Pump failed|–|–|–|–|–|–|–|–|
|260|AMA com-<br>plete|–|X|–|Parameter1-29<br>AMAconfig-<br>ured via field-<br>bus and started<br>via fieldbus<br>control word.|Ignored|Ignored|–|–|
|273|BTM error|–|–|–|–|–|–|–|–|
|274|Flow not con-<br>firmed|–|–|–|–|–|–|–|–|
|275|Flow switch<br>failure|–|–|–|–|–|–|–|–|
|276|Totalized vol.<br>overflow|–|–|–|–|–|–|–|–|
|277|Actual vol.<br>overflow|–|–|–|–|–|–|–|–|
|280|Emcy m ser-<br>vice warning|X|–|–|–|–|–|–|–|

<span id="page-719"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handl_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ing_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|281|Emcy OPR un-<br>expected|X|–|–|–|–|–|–|–|
|290|Connection to<br>one master is<br>lost|X|–|–|–|–|–|–|–|
|300|Mains cont.<br>fault|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|–|
|301|SC cont. fault|–|–|–|–|–|–|–|–|
|421|FPC temp|–|X|–|–|–|–|–|–|
|423|FPC updating|–|X|–|–|–|–|–|–|
|424|FPC update<br>success|–|X|–|–|–|–|–|–|
|425|FPC update<br>failure|–|–|X|–|–|–|–|–|
|426|FPC config|–|–|X|–|–|–|–|–|
|427|FPC supply|–|X|–|–|–|–|–|–|
|432|Inrush mode<br>error|–|X|–|–|–|–|–|–|
|500<sup>(2), (3)</sup>|Stator S2|(X)|(X)|–|Parame-<br>ter45-00.0<br>Function|Ignored|Ignored|Ignored|–|
|501|Load S2|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|502|Sensor 1 S2|(X)|(X)|–|Parame-<br>ter45-00.2<br>Function|Ignored|Ignored|Ignored|–|
|503|Sensor 2 S2|(X)|(X)|–|Parame-<br>ter45-00.3<br>Function|Ignored|Ignored|Ignored|–|
|504|Sensor 3 S2|(X)|(X)|–|Parame-<br>ter45-00.4<br>Function|Ignored|Ignored|Ignored|–|
|505|Sensor 4 S2|(X)|(X)|–|Parame-<br>ter45-00.5<br>Function|Ignored|Ignored|Ignored|–|

![](../_img/p0719-03.png){width=702px}

<span id="page-720"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handl_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ing_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|506|Load low S2|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|507|Cavitation S2|(X)|–|–|Parame-<br>ter45-00.6<br>Function|Ignored|Ignored|Ignored|–|
|510|Stator|(X)|(X)|–|Parame-<br>ter45-00.0<br>Function|Ignored|Ignored|Ignored|–|
|511|Load|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|512|Sensor 1|(X)|(X)|–|Parame-<br>ter45-00.2<br>Function|Ignored|Ignored|Ignored|–|
|513|Sensor 2|(X)|(X)|–|Parame-<br>ter45-00.3<br>Function|Ignored|Ignored|Ignored|–|
|514|Sensor 3|(X)|(X)|–|Parame-<br>ter45-00.4<br>Function|Ignored|Ignored|Ignored|–|
|515|Sensor 4|(X)|(X)|–|Parame-<br>ter45-00.5<br>Function|Ignored|Ignored|Ignored|–|
|516|Load low|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|517|Cavitation|–|X|–|Parame-<br>ter45-00.6<br>Function|Ignored|Ignored|Ignored|–|
|517|Cavitation S1|(X)|–|–|Parame-<br>ter45-00.6<br>Function|Ignored|Ignored|Ignored|–|
|520|Stator thld at<br>max/min|(X)|–|–|–|–|–|–|–|
|521|Load thld at<br>max/min|(X)|–|–|–|–|–|–|–|
|522|Sensor 1 thld<br>at max/min|(X)|–|–|–|–|–|–|–|

<span id="page-721"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**selected in**<br>_gency Mode_<br>**alarms cau**<br>**[0] Trip +**<br>**Reset**|**mode alarm**<br> _parameter 24_<br>_Alarm Handli_<br>**se a trip**<br>**[1] Trip**|**handling**<br>_-09 Emer-_<br>_ng_**. Critical**<br>**[2] Test**|**War-**<br>**ranty-affect-**<br>**ing alarms**<br>**in emer-**<br>**gency mode**|
|---|---|---|---|---|---|---|---|---|---|
|523|Sensor 2 thld<br>at max/min|(X)|–|–|–|–|–|–|–|
|524|Sensor 3 thld<br>at max/min|(X)|–|–|–|–|–|–|–|
|525|Sensor 4 thld<br>at max/min|(X)|–|–|–|–|–|–|–|
|527|Cavitation<br>thld at max/<br>min|(X)|–|–|Parame-<br>ter45-00.6<br>Function|–|–|–|–|
|531|SineWave-<br>Filter S2|(X)|–|–|Parame-<br>ter49-00<br>Autonomous<br>Function|Ignored|Ignored|Ignored|–|
|541|SineWave-<br>Filter|–|(X)|–|Parame-<br>ter49-00<br>Autonomous<br>Function|Ignored|Ignored|Ignored|–|
|541|Sine-wave fil-<br>ter warning 1|(X)|–|–|Parame-<br>ter49-00<br>Autonomous<br>Function|Ignored|Ignored|Ignored|–|
|549|SWF Out-<br>OfRange mea-<br>surement|(X)|–|–|Parame-<br>ter49-00<br>Autonomous<br>Function|–|–|–|–|
|550|Sensor 1 low|(X)|(X)|–|Parame-<br>ter45-00.2<br>Function|Ignored|Ignored|Ignored|–|
|551|Sensor 2 low|(X)|(X)|–|Parame-<br>ter45-00.3<br>Function|Ignored|Ignored|Ignored|–|
|552|Sensor 3 low|(X)|(X)|–|Parame-<br>ter45-00.4<br>Function|Ignored|Ignored|Ignored|–|
|553|Sensor 4 low|(X)|(X)|–|Parame-<br>ter45-00.5<br>Function|Ignored|Ignored|Ignored|–|
|600|Thread timing|–|–|–|–|–|–|–|–|

_1) Cannot be auto reset via_ parameter 14-20 Reset Mode _._

<span id="page-722"></span>

_2) All warnings and alarms from 500–525 require a CBM license._

_3) All CBM warnings and alarms have warning and alarm/trip, where warning is default if the CBM license is installed and monitoring is enabled._

A trip is the action following an alarm. The trip coasts the motor and is reset by pressing [ _Reset_ ] or by a digital input (parameter group 5-1* Digital Inputs). The original event that caused an alarm cannot damage the drive or cause dangerous conditions.

A trip lock is an action when an alarm occurs, which could damage the drive or connected parts. A trip lock situation can only be reset by cycling power.

## 6.1.3 Indicator Light

**Table 87: Indicator Light**

|Warning|Yellow|
|---|---|
|Alarm|Flashing red|
|Trip locked|Yellow and red|

## 6.1.4 Alarm Word, Warning Word, and Extended Status Word

**Table 88: Description of Alarm Word**

|**Bit**|**Hex**|**Dec**|**Alarm word**<br>**Parameter**16-90<br>Alarm Word|**Alarm word 2**<br>**Parameter**16-91<br>Alarm Word 2|**Alarm word 3**<br>**Parameter**16-97<br>Alarm Word 3|
|---|---|---|---|---|---|
|0|00000001|1|Brake check (A28)|Servicetrip, read/<br>write|Temp. input error|
|1|00000002|2|Pwr.card temp (A69)|Servicetrip, (re-<br>served)|Memory module<br>fault|
|2|00000004|4|Ground fault (A14)|Servicetrip,<br>typecode/spare part|Internal fan error|
|3|00000008|8|Ctrl.card temp (A65)|Servicetrip, (re-<br>served)|Sync. fault|
|4|00000010|16|Ctrl. word TO (A17)|Servicetrip, (re-<br>served)|OPM fault|
|5|00000020|32|Overcurrent (A13)|Reserved|–|
|6|00000040|64|Torque limit (A12)|Reserved|Profibus converter<br>invalid|
|7|00000080|128|Motor th over (A11)|Reserved|–|
|8|00000100|256|Motor ETR over<br>(A10)|Reserved|–|
|9|00000200|512|Inverter overld. (A9)|Reserved|–|
|10|00000400|1024|DC undervolt (A8)|Reserved|–|
|11|00000800|2048|DC overvolt (A7)|Reserved|–|
|12|00001000|4096|Short circuit (A16)|Reserved|–|
|13|00002000|8192|Inrush fault (A33)|Reserved|–|
|14|00004000|16384|Mains ph. loss (A4)|Reserved|–|
|15|00008000|32768|AMA not OK|Reserved|–|
|16|00010000|65536|Live zero error (A2)|Reserved|–|

![](../_img/p0722-11.png){width=703px}

<span id="page-723"></span>

**Table 88: Description of Alarm Word - (continued)**

|**Bit**|**Hex**|**Dec**|**Alarm word**|**Alarm word 2**|**Alarm word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-90<br>Alarm Word|**Parameter**16-91<br>Alarm Word 2|**Parameter**16-97<br>Alarm Word 3|
|17|00020000|131072|Internal fault (A38)|KTY error|–|
|18|00040000|262144|Brake overload (A26)|Fans error|–|
|19|00080000|524288|U phase loss (A30)|ECB error|–|
|20|00100000|1048576|V phase loss (A31)|Reserved|–|
|21|00200000|2097152|W phase loss (A32)|Reserved|–|
|22|00400000|4194304|Fieldbus fault (A34)|Reserved|–|
|23|00800000|8388608|24 V supply low<br>(A47)|Reserved|–|
|24|01000000|16777216|Mains failure (A36)|Reserved|–|
|25|02000000|33554432|1.8 V supply low<br>(A48)|Reserved|Emergency mode|
|26|04000000|67108864|Brake resistor (A25)|Reserved|Sensor 4|
|27|08000000|134217728|Brake IGBT (A27)|Reserved|Sensor 3|
|28|10000000|268435456|Option change (A67)|Reserved|Sensor 2|
|29|20000000|536870912|Drive initialized<br>(A80)|Feedback fault (A61,<br>A90)|Sensor 1|
|30|40000000|1073741824|Safe stop (A68)|PTC 1 Safe Stop<br>(A71)|Load|
|31<br>**able 89: Descri**|80000000<br>**ption of Warning Word**|2147483648|Mech. brake low<br>(A63|Dangerous failure<br>(A72)|Stator|
|**Bit**|**Hex**|**Dec**|**Warning word**|**Warning word 2**|**Warning word 3**|
||||**Parameter**16-92<br>Warning Word|**Parameter**16-93<br>Warning Word 2|**Parameter**16-98<br>Warning Word 3|
|0|00000001|1|Brake check (W28)|Start delayed|Temp. input error|
|1|00000002|2|Pwr.card temp (A69)|Stop delayed|–|
|2|00000004|4|Earth fault (W14)|Reserved|Internal fan warning|
|3|00000008|8|Ctrl.card temp (W65)|Reserved|–|
|4|00000010|16|Ctrl. word TO (W17)|–|–|
|5|00000020|32|Overcurrent (W13)|Reserved|Test MOC function|
|6|00000040|64|Torque limit (W12)|Reserved|Profibus converter<br>time warning|
|7|00000080|128|Motor th over (W11)|Reserved|EmcymodeActive|
|8|00000100|256|Motor ETR over<br>(W10)|Reserved|EmcymodeHasBeen-<br>Active|
|9|00000200|512|Inverter Overld (W9)|Discharge high|EmcymodeLimits ac-<br>tive|

**Table 89: Description of Warning Word**

<span id="page-724"></span>

**Table 89: Description of Warning Word - (continued)**

|**Bit**|**Hex**|**Dec**|**Warning word**<br>**Parameter**16-92<br>Warning Word|**Warning word 2**<br>**Parameter**16-93<br>Warning Word 2|**Warning word 3**<br>**Parameter**16-98<br>Warning Word 3|
|---|---|---|---|---|---|
|10|00000400|1024|DC under volt (W8)|Multi-motor under-<br>load|EmcymodeSer-<br>viceRequest due to<br>limits|
|11|00000800|2048|DC over volt (W7)|Multi-motor over-<br>load|EmcymodeNotRedy-<br>ToOperate|
|12|00001000|4096|DC voltage low (W6)|Compressor inter-<br>lock|CBM Reserved|
|13|00002000|8192|DC voltage high<br>(W5)|Mechanical brake<br>sliding|CBM Reserved|
|14|00004000|16384|Mains ph. loss (W4)|Safe option warning|CBM Reserved|
|15|00008000|32768|No motor (W3)|Auto DC braking|CBM Reserved|
|16|00010000|65536|Live zero error (W2)||CBM Reserved|
|17|00020000|131072|10 V low (W1)|KTY warn|CBM Reserved|
|18|00040000|262144|Brake overload<br>(W26)|Fans warn|Load low S2|
|19|00080000|524288|Brake resistor (W25)|ECB warn|Load low|
|20|00100000|1048576|Brake IGBT (W27)|Hoist mechanical<br>brake (W22)|Sensor 4 S2|
|21|00200000|2097152|Speed limit (W49)|Reserved|Sensor 4|
|22|00400000|4194304|Fieldbus fault (W34)|Reserved|Sensor 3 S2|
|23|00800000|8388608|24 V supply low<br>(W47)|Reserved|Sensor 3|
|24|01000000|16777216|Mains failure (W36)|Reserved|Sensor 2 S2|
|25|02000000|33554432|Current limit (W59)|Power Limit Motor|Sensor 2|
|26|04000000|67108864|Low temp (W66)|Power Limit Genera-<br>tor|Sensor 1 S2|
|27|08000000|134217728|Voltage limit (W64)|Reserved|Sensor 1|
|28|10000000|268435456|Encoder loss (W90)|Reserved|Load S2|
|29|20000000|536870912|Output freq. lim.<br>(W62)|BackEMF too high|Load|
|30|40000000|1073741824|Safe stop (W68)|PTC thermistor<br>(W74)|Stator S2|
|31|80000000|2147483648|Extended status<br>word|–|Stator|

<span id="page-725"></span>

**Table 90: Description of Extended Status Word**

|**Bit**|**Hex**|**Dec**|**Ext. status word**<br>**Parameter**16-94<br>Ext. Status Word|**Ext. status word 2**<br>**Parameter**16-95<br>Ext. Status Word 2|**Ext. status word 3**<br>**Parameter**16-99<br>Ext. Status Word 3|
|---|---|---|---|---|---|
|**Extended St**|**atus Word**|||||
|0|00000001|1|Ramping|Off|High pressure stop|
|1|00000002|2|AMA running|Hand/auto|Low pressure stop|
|2|00000004|4|Start CW/CCW<br>start_possible is ac-<br>tive, when the DI se-<br>lections [12] OR [13]<br>are active and the<br>requested direction<br>matches the refer-<br>ence sign|–|Defrost|
|3|00000008|8|Slow down<br>slow down com-<br>mand active, for ex-<br>ample via CTW bit<br>11 or DI|–|Pre/post lube|
|4|00000010|16|Catch up<br>catch up command<br>active, for example<br>via CTW bit 12 or DI|–|User-defined alerts|
|5|00000020|32|Feedback high<br>feedback >parame-<br>ter4-57 Warning<br>Feedback High|Relay 123 active|–|
|6|00000040|64|Feedback<br>low feedback <para-<br>meter4-56 Warning<br>Feedback Low|Start prevented|–|
|7|00000080|128|Output current high<br>current >parame-<br>ter4-51 Warning<br>Current High|Control ready|–|
|8|00000100|256|Output current low<br>current <parame-<br>ter4-50 Warning<br>Current Low|Drive ready|–|
|9|00000200|512|Output freq high<br>speed >parameter<br>4-53 Warning Speed<br>High|Quick stop|–|

<span id="page-726"></span>

**Table 90: Description of Extended Status Word - (continued)**

|**Bit**|**Hex**|**Dec**|**Ext. status word**|**Ext. status word 2**|**Ext. status word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-94<br>Ext. Status Word|**Parameter**16-95<br>Ext. Status Word 2|**Parameter**16-99<br>Ext. Status Word 3|
|10|00000400|1024|Output freq low<br>speed <parameter<br>4-52 Warning Speed<br>Low|DC brake|–|
|11|00000800|2048|Brake check OK<br>Brake test NOT OK|Stop|–|
|12|00001000|4096|Braking max.<br>BrakePower > pa-<br>rameter2-12 Brake<br>Power Limit [kW]|Standby|–|
|13|00002000|8192|Braking|Freeze output re-<br>quest|–|
|14|00004000|16384|Out of speed range|Freeze output|–|
|15|00008000|32768|OVC active|Jog request|–|
|16|00010000|65536|AC brake|Jog|–|
|17|00020000|131072|Password timelock<br>number of allowed<br>password trials ex-<br>ceeded - timelock<br>active|Start request|–|
|18|00040000|262144|Password protection<br>0-61 =<br>ALL_NO_ACCESS OR<br>BUS_NO_ACCESS<br>OR<br>BUS_READONLY|Start|–|
|19|00080000|524288|Reference high<br>reference >parame-<br>ter4-55 Warning<br>Reference High|Start applied|–|
|20|00100000|1048576|Reference low<br>Reference <para-<br>meter4-54 Warning<br>Reference Low|Start delay|–|
|21|00200000|2097152|Local reference<br>Reference site = RE-<br>MOTE -> auto on<br>pressed & active|Sleep|–|
|22|00400000|4194304|Protection mode|Sleep boost|–|
|23|00800000|8388608|Unused|Running/pipe filling|–|
|24|01000000|16777216|Unused|Drive bypass|–|

<span id="page-727"></span>

**Table 90: Description of Extended Status Word - (continued)**

|**Bit**|**Hex**|**Dec**|**Ext. status word**|**Ext. status word 2**|**Ext. status word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-94<br>Ext. Status Word|**Parameter**16-95<br>Ext. Status Word 2|**Parameter**16-99<br>Ext. Status Word 3|
|25|02000000|33554432|Unused|Emergency mode|–|
|26|04000000|67108864|Unused|Reserved|–|
|27|08000000|134217728|Unused|Reserved|–|
|28|10000000|268435456|Unused|Reserved|–|
|29|20000000|536870912|Unused|Reserved|–|
|30|40000000|1073741824|Unused|Reserved|–|
|31|80000000|2147483648|Unused|Reserved|–|

The alarm words, warning words and extended status words can be read out via a serial bus or optional fieldbus for diagnostics. See also parameter 16-94 Ext. Status Word.

## 6.1.5 Alarm and Warning Words - CBM SWF

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Number, parameter 18-67 Alarm Word 4, and parameter 18-68 Warning Word 4. The alarm and warning numbers are shown in the LCP.

**Table 91: Bits for Configuring Alarm and Warning Numbers**

|**Alarm or warning**<br>**overview**|**Alarm number**|**Warning number**|**Alarm word 4**<br>**Parameter 18-67**|**Warning word 4**<br>**Parameter 18-68**|**Description**|
|---|---|---|---|---|---|
|Alarm|541|–|0x1|0xC0|Sine-wave Filter<br>Alarm|
|Warning S2|–|531|–|0xC0|Sine-wave Filter<br>Warning S2|
|Warning S1|–|541|–|0x40|Sine-wave Filer<br>Warning S1|
|Warning|–|549|–|–|SWF Out of Range<br>Measurement|

<u>Table 92</u> shows the alarm and warning conversion. The conversion for bit, hexadecimal, and decimal are listed for parameter 18-67 Alarm Word 4 and parameter 18-68 Warning Word 4.

**Table 92: Alarm and Warning Conversion Table**

|**Bit**|**Hexadecimal**|**Decimal**|**Alarm word 4**<br>**Parameter 18-67**|**Warning word 4**<br>**Parameter 18-68**|
|---|---|---|---|---|
|1|1|1|0x1|0xC0|
|7|40|64|–|0x40|
|8|80|128|–|0x80|

## 6.1.6 Alarm and Warning Words - CBM Cavitation

The bit for each alarm and warning number is configured in parameter 18-55 Active Alarm Number, parameter 18-56 Active Warning Number, parameter 18-67 Alarm Word 4, and parameter 18-68 Warning Word 4. The alarm and warning numbers are shown in the LCP and saved in the drive logs.

<span id="page-728"></span>

**Table 93: Alarm and Warnings Register**

|**Alarm or warning**<br>**overview**|**Alarm number**<br>**Parameter 18-55**|**Warning number**<br>**Parameter 18-56**|**Alarm word 4**<br>**Parameter 18-67**|**Warning word 4**<br>**Parameter 18-68**|**Description**|
|---|---|---|---|---|---|
|Alarm|517|–|0x2|–|Cavitation Alarm|
|Warning S2|–|507|–|0x200|Cavitation Warning<br>S2|
|Warning S1|–|517|–|0x100|Cavitation Warning<br>S1|
|Cavitation Thld at|–|527|–|–|Cavitation thresh-|
|Max/Min|||||olds at maxi-<br>mum/minimum|

<u>Table 94 shows the alarm and warning conversion. The conversion for bit, hexadecimal, and decimal are listed for parameter 18-67 Alarm</u> Word 4 and parameter 18-68 Warning Word 4.

**Table 94: Alarm and Warning Conversion Table**

|**Bit**|**Hexadecimal**|**Decimal**|**Alarm word 4**<br>**Parameter 18-67**|**Warning word 4**<br>**Parameter 18-68**|
|---|---|---|---|---|
|2|0x2|2|0x2|–|
|9|0x100|256|–|0x100|
|10|0x2020|512|–|0x200|
|9,10|0x300|768|–|0x300|
