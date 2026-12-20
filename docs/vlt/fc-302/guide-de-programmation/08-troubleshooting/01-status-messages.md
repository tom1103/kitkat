# 8.1 Status Messages

## 8.1.1 Warnings and Alarms

A warning or an alarm is signaled by the relevant indicator light on the front of the drive and indicated by a code on the display.

A warning remains active until its cause is no longer present. Under certain circumstances, operation of the motor may still be continued. Warning messages may be critical, but are not necessarily so.

In the event of an alarm, the drive trips. Reset the alarm to resume operation once the cause has been rectified.

3 ways to reset:

- Press [ _Reset_ ].

- Via a digital input with the reset function.

- Via serial communication/optional fieldbus.

NOTE: After a manual reset pressing [ _Reset_ ], press [ _Auto On_ ] to restart the motor.

If an alarm cannot be reset, the reason may be that its cause has not been rectified, or the alarm is trip locked.

Alarms that are trip locked offer extra protection, meaning that the mains supply must be switched off before the alarm can be reset. After being switched back on, the drive is no longer blocked and can be reset once the cause has been rectified.

Alarms that are not trip locked can also be reset using the automatic reset function in parameter 14-20 Reset Mode (Warning: Automatic wake up is possible.)

If a warning or alarm is marked against a code in the alarm/warning code list, this means that either a warning occurs before an alarm, or it is possible to specify whether a warning or an alarm should be shown for a given fault.

This is possible, for instance, in parameter 1-90 Motor Thermal Protection. After an alarm or trip, the motor carries on coasting, and the

alarm and warning flash. Once the problem has been rectified, only the alarm continues flashing until the drive is reset.

NOTE: No missing motor phase detection (numbers 30-32) and no stall detection are active when parameter 1-10 Motor Construction is set to [1] PM non-salient SPM.

## 8.1.2 Warning/Alarm Code List

NOTE: If more selections are marked as default, it indicates that the warning changes to an alarm after a certain time.

- X = Default

- (X) = Possible selection

- – = Not relevant

<span id="page-807"></span>

**Table 93: Alarm/Warning Code List**

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selecte**<br>Emergency M<br>**Critical alarm**|**mode alarm**<br>**d in param**<br>ode Alarm<br>**s cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|1|10V low|X|–|–|Parameter<br>14-90.0 Fault<br>Level|Ignored|Ignored|Warning|–|
|2|Live zero error|(X)|(X)|–|Parameter<br>6-01 Live<br>Zero Timeout<br>Function,<br>Parameter6-02<br>Emergency<br>Mode Live<br>Zero Timeout<br>Function|Ignored|Ignored|(Warning/<br>Trip)|–|
|3|No motor|(X)|–|–|Parameter<br>1-80 Function<br>at Stopand<br>parameter4-58<br>Missing Motor<br>Phasewhen<br>set to[5] Motor<br>check.|Ignored|Ignored|(Warning/<br>Trip)|–|
|4|Mains ph. loss|(X)|(X)|(X)|Parameter<br>14-12 Response<br>to Mains<br>Imbalance|Ignored|Ignored|(Warning/<br>Trip)|X|
|5|DC voltage<br>high|X|–|–|–|Ignored|Ignored|Warning|–|
|6|DC voltage<br>low|X|–|–|–|Ignored|Ignored|Warning|–|
|7|DC overvolt|X|X|–|–|Trip+ Reset|Trip|Warning/<br>Trip|–|
|8|DC undervolt|X|X|–|–|Trip+ Reset|Trip|Warning/<br>Trip|–|

<span id="page-808"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|9|Inverter<br>overld.|X|X|–|Alternatively,<br>parameter<br>14-61 Function<br>at Inverter<br>Overloadcan<br>be set to[0] De-<br>rate|Ignored|Ignored|Warning/<br>Trip|X|
|||X|–|–|Alternatively,<br>parameter<br>14-90 Fault<br>Settingscan be<br>set to[0] Off|||||
|10|Motor ETR<br>over|(X)|(X)|–|Parameter1-90<br>Motor Thermal<br>Protection|Ignored|Ignored|(Warning/<br>Trip)|–|
|11|Motor th over|(X)|(X)|–|Parameter1-90<br>Motor Thermal<br>Protection|Ignored|Ignored|(Warning/<br>Trip)|–|
|12|Torque limit|X|X|–|Parameter<br>14-90.6 Fault<br>leveland<br>parameter<br>14-25 Trip<br>Delay at<br>Torque Limit|Ignored|Ignored|Warning/<br>Trip|–|
|13|Overcurrent|X|X|X|–|Trip+Reset|Trip|Trip lock|–|
|14|Ground fault|–|X|X|Parameter<br>14-90.4 Fault<br>Level|Trip+Reset|Trip|Trip|–|
|15|Incomp. HW|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|16|Short circuit|–|X|X|Parameter<br>14-90.8 Fault<br>Leveldefault is<br>Trip Lock|Trip+Reset|Trip|Trip lock|–|
|17|Ctrl. word TO|(X)|(X)|–|Parameter<br>8-04 Control<br>Word Timeout<br>Function,<br>default[0] Off|Ignored|Ignored|(Warning/<br>Trip)|–|

<span id="page-809"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selec**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ted in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|20|Temp. input<br>error|–|X|–|–|–|–|–|–|
|21|Param error|–|–|X|–|–|–|–|–|
|22|Hoist mech.<br>brake|(X)|(X)|–|Parameter<br>group2-2*<br>Mechanical<br>Brake|||||
|23|Internal fans|X|–|–|Parameter<br>14-53 Fan<br>Monitor|Ignored|Ignored|(Warning/<br>Trip)|–|
|24|External fans|X|–|–|Parameter<br>14-53 Fan<br>Monitor|Ignored|Ignored|(Warning/<br>Trip)|–|
|25|Brake resistor|X|–|–|–|Ignored|Ignored||–|
|26|Brake over-<br>load|(X)|(X)|–|Parameter2-13<br>Brake Power<br>Monitoring,<br>default[0] Off|Ignored|Ignored|(Warning/<br>Trip)|–|
|27|Brake IGBT|X|X|–|–|Ignored|Ignored|Warning/<br>Trip|–|
|28|Brake check|(X)|(X)|–|Parameter2-15<br>Brake Check|Ignored|Ignored|(Warning/<br>Trip lock)|–|
|29|Power mod-<br>ule temp|–|X|X|Parameter<br>14-90.9 Fault<br>Level|Ignored|Ignored|Trip lock|X|
|30|U phase loss|(X)|(X)|(X)|Alternatively,<br>parameter4-58<br>Missing Motor<br>Phase Function<br>can be set to<br>[0] Disable.|Ignored|Ignored|Trip lock|–|
|||–|–|X|Parameter<br>14-90.16 Fault<br>Level|||||

<span id="page-810"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|31|V phase loss|(X)|(X)|(X)|Alternatively,<br>parameter4-58<br>Missing Motor<br>Phase Function<br>can be set to<br>[0] Disable.|Ignored|Ignored|Trip lock|–|
|||–|–|X|Parameter<br>14-90.16 Fault<br>Level|||||
|32|W phase loss|(X)|(X)|(X)|Alternatively,<br>parameter4-58<br>Missing Motor<br>Phase Function<br>can be set to<br>[0] Disable.|Ignored|Ignored|Trip lock|–|
|||–|–|X|Parameter<br>14-90.16 Fault<br>Level|||||
|33|Inrush fault|–|X|X|–|Ignored|Ignored|Trip lock|X|
|34|Fieldbus fault|X|–|–|Parameter<br>14-90.27 Fault<br>Level|Ignored|Ignored|Warning/<br>Trip|–|
|35|Option fault|–|–|X|–|Ignored|Ignored|Warning|–|
|36|Mains failure|X|X|–|Parameter<br>14-10 Mains<br>Failure, default<br>[0] Off|Ignored|Ignored|(Warning/<br>Trip)|–|
|37|Phase imbal-<br>ance|–|X|–||||||
|38|Internal fault|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|X|
|39|Heat sink sen-<br>sor|–|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|40|Overload T27|(X)|–|–|Parameter<br>5-00 Digital<br>I/O Mode,<br>parameter5-01<br>Terminal 27<br>Mode|Ignored|Ignored|(Warning)|–|

<span id="page-811"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selec**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ted in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|41|Overload T29|(X)|–|–|Parameter<br>5-00 Digital<br>I/O Mode,<br>parameter5-02<br>Terminal 29<br>Mode|Ignored|Ignored|(Warning)|–|
|42|Ovrld X30/6-7|(X)|–|–|–|–|–|–|–|
|43|Ext. supply<br>(option)|X|–|–|–|–|–|–|–|
|45|Ground fault 2|–|X<sup>(1)(1)</sup>|X|Parameter<br>14-90.5 Fault<br>Level|Ignored|Ignored|Trip|–|
|46|Pwr. card sup-<br>ply|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|47|24 V supply<br>low|X|X|X|Parameter<br>_14-90 Fault Set-_<br>_tings_|Ignored|Ignored|Trip lock|–|
|48|1.2 V supply<br>low|–|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|–|
|49|Speed limit|–|X|–|Parameter1-86<br>Trip Low Speed<br>[RPM]|Ignored|Ignored|Warning/<br>(Trip)|–|
|50|AMA calibra-<br>tion|–|X|–|–|Ignored|Ignored|Trip|–|
|51|AMA<br>Unom,Inom|–|X|–|–|Ignored|Ignored|Trip|–|
|52|AMA low Inom|–|X|–|–|Ignored|Ignored|Trip|–|
|53|AMA big mo-<br>tor|–|X|–|–|Ignored|Ignored|Trip|–|
|54|AMA small<br>mot|–|X|–|–|Ignored|Ignored|Trip|–|
|55|AMA par.<br>range|–|X|–|–|Ignored|Ignored|Trip|–|
|56|AMA interrupt|–|X|–|–|Ignored|Ignored|Trip|–|
|57|AMA timeout|–|X|–|–|Ignored|Ignored|Trip|–|
|58|AMA internal|X|X|–|–|Ignored|Ignored|Trip|–|

<span id="page-812"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|59|Current limit|X|X|–|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Warning|–|
|60|External inter-<br>lock|X|X|–|–|Ignored|Ignored|Warning|–|
|61|Feedback er-<br>ror|(X)|(X)|–|–|–|–|–|––|
|62|Output freq.<br>lim.|X|X|–|–|Ignored|Ignored|Warning|–|
|63|Mech. brake<br>low|–|(X)|–|–|–|–|–|–|
|64|Voltage limit|X|–|–|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Warning|–|
|65|Ctrl. card<br>temp|–|X|X|Parameter<br>14-90.11 Fault<br>Level|Ignored|Ignored|Trip lock|X|
|66|Low temp.|X|–|–|–|Ignored|Ignored|Warning|–|
|67|Option<br>change|–|X|–|–|Ignored|Ignored|Trip|–|
|68|Safe stop|(X)|(X)<sup>(1)</sup>|–|Parameter5-19<br>Terminal 37<br>Safe Stop|Trip|Trip|Trip|–|
|69|Pwr. card<br>temp|–|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|70|Illegal FC con-<br>fig|–|–|X|–|Ignored|Ignored|Trip lock|–|
|71|PTC 1 safe<br>stop|X|X<sup>(1)</sup>|–|–|Ignored|Ignored|Warning/<br>Trip|–|
|72|Dangerous<br>failure|–|–|X<sup>(1)</sup>|–|Ignored|Ignored|Trip lock|–|
|73|Safe stop auto<br>restart|(X)|(X)|–|Parameter5-19<br>Terminal 37<br>Safe Stop|Ignored|Ignored|(Warning/<br>Trip)|–|
|74|PTC thermis-<br>tor|||||||||

<span id="page-813"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selec**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ted in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|75|Illegal profile<br>sel.|||||||||
|76|Power unit<br>setup|X|–|–|–|Ignored|Ignored|Warning|–|
|77|Reduced<br>power mode|X|–|–|Parameter<br>14-59 Actual<br>Number of<br>Inverter Units|–|–|–|–|
|78|Tracking error|(X)|(X)|–|Parameter4-34<br>Tracking Error<br>Function|||||
|79|Illegal PS con-<br>fig|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|80|Drive initial-<br>ized|–|X|–|–|Ignored|Ignored|Trip|–|
|81|CSIV corrupt|–|X|–|–|–|–|–|–|
|82|CSIV parame-<br>ter error|–|X|–|–|–|–|–|–|
|83|Illegal option<br>combi.|–|–|X|–|||||
|84|Safety opt. re-<br>placed|||||||||
|85|Dang fail PB|||||||||
|86|Dang fail DI|||||||||
|88|Option detec-<br>tion|–|–|X|–|||||
|89|Mechanical<br>brake sliding|X|–|–|–|||||
|90|Feedback<br>mon.|(X)|(X)|–|Parameter<br>17-61 Feedback<br>Signal<br>Monitoring|–|–|–|–|
|91|AI54 set<br>wrong|–|–|X|S202|Ignored|Ignored|Trip lock|–|
|98|Clock fault|(X)|(X)|(X)|–|Ignored|Ignored|Warning|–|
|99|Locked rotor|–|X|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip/Trip<br>lock|–|

<span id="page-814"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selec**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ted in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|101|Speed moni-<br>tor|X|X|–|–|Ignored|Ignored|–||
|102|Too many<br>CAN objects|||||||||
|103|Illegal axis<br>num.|||||||||
|104|Mixing fans|X|X|–|Parameter<br>14-53 Fan<br>Monitor|Ignored|Ignored|(Warning/<br>Trip)|–|
|105|Error not reset||||–|||||
|106|HOME not<br>done|||||||||
|107|Home vel zero|||||||||
|108|Position error|||||||||
|109|Index not<br>found|||||||||
|110|Unknown<br>cmd.|||||||||
|111|SW end limit|||||||||
|112|Unknown par.|||||||||
|113|FC not en-<br>abled|||||||||
|114|Too many<br>loops|||||||||
|115|Par. save<br>failed|||||||||
|116|Par. memory|||||||||
|117|Progr. mem-<br>ory|||||||||
|118|Reset by CPU|||||||||
|119|User aborg|||||||||
|121|No more SDO<br>channels|||||||||
|122|Mot. rotat. un-<br>exp.|–|X|–|–|||||
|123|Check motor<br>model|–|X|–|–|||||

<span id="page-815"></span>

|**#**|**Description**|**Warning**|**Alarm/**|**Alarm/**|**Parameter ref-**|**Emergency**|**mode alarm**|**han-**|**Warranty-**|
|---|---|---|---|---|---|---|---|---|---|
||||**trip**|**trip lock**|**erence**|**dling selec**<br>Emergency<br>**Critical alar**|**ted in param**<br>Mode Alarm<br>**ms cause a t**|**eter**24-09<br>Handling**.**<br>**rip**|**affecting**<br>**alarms in**<br>**emergency**<br>|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|124|User alert|(X)|(X)|(X)|Parameter<br>group13-9*<br>User Defined<br>Alerts|Ignored|Ignored|(Warning/<br>Trip)|–|
|125|HW end limit|||||||||
|128|Enc. inc/abs<br>res.|||||||||
|129|I2C comm.<br>failure|X|–|–|–|–|–|–|–|
|144|Inrush supply|–|–|–|–|–|–|–|–|
|145|Ext. SCR dis-<br>able|–|X|–|–|–|–|–|–|
|146|Mains voltage|X|X|–|–|–|–|–|–|
|147|Mains fre-<br>quency|X|X|–|–|–|–|–|–|
|148|System temp|X|X|–|–|–|–|–|–|
|149|Too many in-<br>ter.|||||||||
|150|No ext. 24V|||||||||
|151|GOSUB>limit|||||||||
|152|Return @ limit|||||||||
|154|D.out over-<br>load|||||||||
|155|LINK failed|||||||||
|156|Illegal double<br>arg.|||||||||
|157|Power limit<br>mot.|–|X|–|Parameter<br>4-80 Power<br>Limit Func.<br>Motor Mode,<br>parameter4-82<br>Power Limit<br>Motor Mode|||||

<span id="page-816"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|158|Power limit<br>gen.|–|X|–|Parameter<br>4-81 Power<br>Limit Func.<br>Generator<br>Mode,<br>parameter<br>4-83 Power<br>Limit Generator<br>Mode|||||
|160|Internal Intr.<br>error|||||||||
|161|Feedback not<br>ready|X|–|–|–|–|–|–|–|
|162|Memory error|–|–|–|–|–|–|–|–|
|163|ATEX ETR<br>cur.lim.warnin<br>g|X|–|–|–|–|–|–|–|
|164|ATEX ETR<br>cur.lim.alarm|–|X|–|–|–|–|–|–|
|165|ATEX ETR<br>freq.lim.warni<br>ng|X|–|–|–|–|–|–|–|
|166|ATEX ETR<br>freq.lim.alarm|–|X|–|–|–|–|–|–|
|170|Array size<br>(DIM)|||||||||
|171|Array too<br>small|||||||||
|175|Out of array<br>mem.|||||||||
|176|Wrong array<br>size|||||||||
|179|WAITNDX TO.|||||||||
|180|API error|||||||||
|181|OEM error|||||||||
|182|WD error [No]|||||||||
|184|ONTIME ><br>limit|||||||||

![](../_img/p0816-03.png){width=701px}

<span id="page-817"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|187|Out of mem-<br>ory|||||||||
|188|CAN guarding<br>error|||||||||
|189|CAN send-re-<br>ceive error|||||||||
|190|Memory<br>locked|||||||||
|191|Ill. cam array|||||||||
|192|Encoder error|||||||||
|193|Stack over-<br>flow|||||||||
|194|Out of dyn.<br>mem|||||||||
|195|Too many test<br>indices|||||||||
|196|Code too old|||||||||
|198|Limit sw. vio-<br>lation|||||||||
|199|MCO app. er-<br>ror|||||||||
|200|Emergency<br>mode|X|–|–|–|Ignored|Ignored|Warning|–|
|201|Emerg. m was<br>active|X|–|–|–|Ignored|Ignored|Warning|–|
|202|Emerg. m lim-<br>its exceeded|X|–|X|–|Ignored|Ignored|Warning|–|
|209|Standby en-<br>coder failed|||||||||
|210|Position track-<br>ing|X|X|–|Parameter<br>4-70 Position<br>Error Function,<br>parameter<br>4-71 Maximum<br>Position Error,<br>parameter4-72<br>Position Error<br>Timeout|||||

<span id="page-818"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|211|Position limit|X|X|–|Parameter<br>3-06 Minimum<br>Position,<br>parameter<br>3-07 Maximum<br>Position,<br>parameter4-73<br>Position Limit<br>Function|||||
|212|Homing not<br>done|–|X|–|Parameter<br>17-80 Homing<br>Function|||||
|213|Homing time-<br>out|–|X|–|Parameter<br>17-85 Homing<br>Timeout|||||
|214|No sensor in-<br>put|–|X|–|–|||||
|215|Start fwd/rev|X|X|–|Parameter4-74<br>Start Fwd/Rev<br>Function|||||
|216|Touch time-<br>out|–|X|–|Parameter4-75<br>Touch Timeout|||||
|217|Protection<br>mode|X|–|–|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Warning|–|
|218|Stall limit|X|–|–|–|Ignored|Ignored|Warning|–|
|220|Overload trip|X|–|–|–|–|–|–|–|
|221|Bypass inter-<br>lock|–|X|–|–|–|–|–|–|
|222|M2 open<br>failed|–|–|X|–|–|–|–|–|
|223|M2 close<br>failed|–|–|X|–|–|–|–|–|
|224|M3 open<br>failed|–|–|X|–|–|–|–|–|
|225|Overload<br>X59/3-6|X|–|–|–|–|–|–|–|
|226|M3 close<br>failed|–|–|X|–|–|–|–|–|

![](../_img/p0818-03.png){width=701px}

<span id="page-819"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selec**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ted in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|227|Bypass com<br>error||||–|–|–|–|–|
|228|APU low volt-<br>age|X|–|–|–|–|–|–|–|
|229|Motor dis-<br>conn.|X|–|–|–|–|–|–|–|
|230|Read failed|–|X|–|–|–|–|–|–|
|231|Read com-<br>plete|–|X|–|–|–|–|–|–|
|232|Reading...|–|X|–|–|–|–|–|–|
|239|SAS file in-<br>valid|–|X|–|–|–|–|–|–|
|240|Write failed|–|X|–|–|–|–|–|–|
|241|Write com-<br>plete|–|X|–|–|–|–|–|–|
|242|Writeing...|–|X|–|–|–|–|–|–|
|243|Brake IGBT|(X)|(X)|(X)|Parameter2-13<br>Brake Power<br>Monitoring,<br>default[0] Off|Ignored|Ignored|Warning/<br>Trip|–|
|244|Heat sink<br>temp|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|245|Heat sink sen-<br>sor|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|246|Pwr. card sup-<br>ply|–|–|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|247|Pwr. card<br>temp|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|X|
|248|Illegal PS con-<br>fig|–|–|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|249|Rect. low<br>temp.|X|–|–|–|–|–|–|––|
|250|New spare<br>part|–|–|X|–|Ignored|Ignored|Trip lock|–|

![](../_img/p0819-03.png){width=720px}

<span id="page-820"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selec**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ted in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|251|New type<br>code|–|X|X|–|Ignored|Ignored|Trip/Trip<br>lock|–|
|252|Safe option<br>failure|–|–|–|–|–|–|–|–|
|253|X49/9 over-<br>load|–|–|–|–|–|–|–|–|
|254|X49/11 over-<br>load|–|–|–|–|–|–|–|–|
|255|X49/7 over-<br>load|||||||||
|260|AMA com-<br>plete|–|X|–|Parameter1-29<br>AMAconfig-<br>ured via field-<br>bus and started<br>via fieldbus<br>control word.|Ignored|Ignored|–|–|
|273|BTM error|–|–|–|–|–|–|–|–|
|280|Emcy m ser-<br>vice warning|X|–|–|–|–|–|–|–|
|281|Emcy OPR un-<br>expected|X|–|–|–|–|–|–|–|
|290|Connection to<br>one master is<br>lost|X|–|–|–|–|–|–|–|
|300|Mains cont.<br>fault|–|–|X|Parameter<br>14-90 Fault<br>Settings|Ignored|Ignored|Trip lock|–|
|301|SC cont. fault|–|–|–|–|–|–|–|–|
|329|Torque<br>threshold|||||||||
|421|FPC temp|–|X|–|–|–|–|–|–|
|423|FPC updating|–|X|–|–|–|–|–|–|
|424|FPC update<br>success|–|X|–|–|–|–|–|–|
|425|FPC update<br>failure|–|–|X|–|–|–|–|–|
|426|FPC config|–|–|X|–|–|–|–|–|
|427|FPC supply|–|X|–|–|–|–|–|–|

<span id="page-821"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling selec**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ted in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|432|Inrush mode<br>error|–|X|–|–|–|–|–|–|
|500<sup>(2), (3)</sup>|Stator S2|(X)|(X)|–|Parame-<br>ter45-00.0<br>Function|Ignored|Ignored|Ignored|–|
|501|Load S2|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|502|Sensor 1 S2|(X)|(X)|–|Parame-<br>ter45-00.2<br>Function|Ignored|Ignored|Ignored|–|
|503|Sensor 2 S2|(X)|(X)|–|Parame-<br>ter45-00.3<br>Function|Ignored|Ignored|Ignored|–|
|504|Sensor 3 S2|(X)|(X)|–|Parame-<br>ter45-00.4<br>Function|Ignored|Ignored|Ignored|–|
|505|Sensor 4 S2|(X)|(X)|–|Parame-<br>ter45-00.5<br>Function|Ignored|Ignored|Ignored|–|
|506|Load low S2|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|507|Cavitation|(X)|–|–|Parame-<br>ter45-00.6<br>Function|Ignored|Ignored|Ignored|–|
|510|Stator|(X)|(X)|–|Parame-<br>ter45-00.0<br>Function|Ignored|Ignored|Ignored|–|
|511|Load|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|512|Sensor 1|(X)|(X)|–|Parame-<br>ter45-00.2<br>Function|Ignored|Ignored|Ignored|–|
|513|Sensor 2|(X)|(X)|–|Parame-<br>ter45-00.3<br>Function|Ignored|Ignored|Ignored|–|

<span id="page-822"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**<br>|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|514|Sensor 3|(X)|(X)|–|Parame-<br>ter45-00.4<br>Function|Ignored|Ignored|Ignored|–|
|515|Sensor 4|(X)|(X)|–|Parame-<br>ter45-00.5<br>Function|Ignored|Ignored|Ignored|–|
|516|Load low|(X)|(X)|–|Parame-<br>ter45-00.1<br>Function|Ignored|Ignored|Ignored|–|
|517|Cavitation|–|X|–|Parame-<br>ter45-00.6<br>Function|Ignored|Ignored|Ignored|–|
|520|Stator thld at<br>max/min|(X)|–|–|–|–|–|–|–|
|521|Load thld at<br>max/min|(X)|–|–|–|–|–|–|–|
|522|Sensor 1 thld<br>at max/min|(X)|–|–|–|–|–|–|–|
|523|Sensor 2 thld<br>at max/min|(X)|–|–|–|–|–|–|–|
|524|Sensor 3 thld<br>at max/min|(X)|–|–|–|–|–|–|–|
|525|Sensor 4 thld<br>at max/min|(X)|–|–|–|–|–|–|–|
|527|Cavitation<br>thld at max/<br>min|(X)|–|–|Parame-<br>ter45-00.6<br>Function|–|–|–|–|
|531|SineWave-<br>Filter S2|(X)|–|–|Parame-<br>ter49-00<br>Autonomous<br>Function|Ignored|Ignored|Ignored|–|
|541|SineWave-<br>Filter|–|(X)|–|Parame-<br>ter49-00<br>Autonomous<br>Function|Ignored|Ignored|Ignored|–|
|549|SWF out-<br>ofrange mea-<br>surement|(X)|–|–|Parame-<br>ter49-00<br>Autonomous<br>Function|–|–|–|–|

<span id="page-823"></span>

|**#**|**Description**|**Warning**|**Alarm/**<br>**trip**|**Alarm/**<br>**trip lock**|**Parameter ref-**<br>**erence**|**Emergency**<br>**dling select**<br>Emergency<br>**Critical alar**|**mode alarm**<br>**ed in param**<br>Mode Alarm<br>**ms cause a t**|**han-**<br>**eter**24-09<br>Handling**.**<br>**rip**|**Warranty-**<br>**affecting**<br>**alarms in**<br>**emergency**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Trip +**<br>**Reset**|**[1] Trip**|**[2] Test**|**mode**|
|550|Sensor 1 low|(X)|(X)|–|Parame-<br>ter45-00.2<br>Function|Ignored|Ignored|Ignored|–|
|551|Sensor 2 low|(X)|(X)|–|Parame-<br>ter45-00.3<br>Function|Ignored|Ignored|Ignored|–|
|552|Sensor 3 low|(X)|(X)|–|Parame-<br>ter45-00.4<br>Function|Ignored|Ignored|Ignored|–|
|553|Sensor 4 low|(X)|(X)|–|Parame-<br>ter45-00.5<br>Function|Ignored|Ignored|Ignored|–|
|600|Thread timing|–|–|–|–|–|–|–|–|

_1) Cannot be auto reset via parameter_ 14-20 Reset Mode _._

_2) All warnings and alarms from 500–525 require a CBM license._

_3) All CBM warnings and alarms have warning and alarm/trip, where warning is default if the CBM license is installed and monitoring is enabled._

A trip is the action following an alarm. The trip coasts the motor and is reset by pressing [ _Reset_ ] or by a digital input (parameter group 5-1* Digital Inputs). The original event that caused an alarm cannot damage the drive or cause dangerous conditions.

A trip lock is an action when an alarm occurs, which could damage the drive or connected parts. A trip lock situation can only be reset by cycling power.

## 8.1.3 Indicator Light

**Table 94: Indicator Light**

|Warning|Yellow|
|---|---|
|Alarm|Flashing red|
|Trip locked|Yellow and red|

## 8.1.4 Alarm Word, Warning Word, and Extended Status Word

**Table 95: Description of Alarm Word**

|**Bit**|**Hex**|**Dec**|**Alarm word**|**Alarm word 2**|**Alarm word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-90 Alarm<br>Word|**Parameter**16-91 Alarm<br>Word 2|**Parameter**16-97 Alarm<br>Word 3|
|0|00000001|1|Brake check (A28)|Servicetrip, read/ write|Temp. input error|
|1|00000002|2|Pwr.card temp (A69)|Servicetrip, (reserved)|Memory module fault|
|2|00000004|4|Ground fault (A14)|Servicetrip, typecode/<br>spare part|Internal fan error|

![](../_img/p0823-14.png){width=720px}

<span id="page-824"></span>

**Table 95: Description of Alarm Word -** (continued)

|**Bit**|**Hex**|**Dec**|**Alarm word**|**Alarm word 2**|**Alarm word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-90 Alarm<br>Word|**Parameter**16-91 Alarm<br>Word 2|**Parameter**16-97 Alarm<br>Word 3|
|3|00000008|8|Ctrl.card temp (A65)|Servicetrip, (reserved)|Sync. fault|
|4|00000010|16|Ctrl. word TO (A17)|Servicetrip, (reserved)|OPM fault|
|5|00000020|32|Overcurrent (A13)|Reserved|–|
|6|00000040|64|Torque limit (A12)|Reserved|Profibus converter in-<br>valid|
|7|00000080|128|Motor th over (A11)|Reserved|–|
|8|00000100|256|Motor ETR over (A10)|Reserved|–|
|9|00000200|512|Inverter overld. (A9)|Discharge high|–|
|10|00000400|1024|DC undervolt (A8)|Start failed|–|
|11|00000800|2048|DC overvolt (A7)|Speed limit|–|
|12|00001000|4096|Short circuit (A16)|External interlock|–|
|13|00002000|8192|Inrush fault (A33)|Illegal option combi.|–|
|14|00004000|16384|Mains ph. loss (A4)|No safety option|–|
|15|00008000|32768|AMA not OK|Reserved|–|
|16|00010000|65536|Live zero error (A2)|Reserved|–|
|17|00020000|131072|Internal fault (A38)|KTY error|–|
|18|00040000|262144|Brake overload (A26)|Fans error|–|
|19|00080000|524288|U phase loss (A30)|ECB error|–|
|20|00100000|1048576|V phase loss (A31)|Hoist mechanical brake<br>(A22)|–|
|21|00200000|2097152|W phase loss (A32)|Reserved|–|
|22|00400000|4194304|Fieldbus fault (A34)|Reserved|–|
|23|00800000|8388608|24 V supply low (A47)|Reserved|–|
|24|01000000|16777216|Mains failure (A36)|Reserved|–|
|25|02000000|33554432|1.8 V supply low (A48)|Current limit (A59)|Emergency mode|
|26|04000000|67108864|Brake resistor (A25)|Motor rotating unex-<br>pectedly (A122)|Sensor 4|
|27|08000000|134217728|Brake IGBT (A27)|Reserved|Sensor 3|
|28|10000000|268435456|Option change (A67)|Reserved|Sensor 2|
|29|20000000|536870912|Drive initialized (A80)|Encoder loss (A90)|Sensor 1|
|30|40000000|1073741824|Safe stop (A68)|PTC thermistor (A74)|Load|
|31|80000000|2147483648|Mech. brake low (A63)|Dangerous failure (A72)|Stator|

<span id="page-825"></span>

**Table 96: Description of Warning Word**

|**Bit**|**Hex**|**Dec**|**Warning word**|**Warning word 2**|**Warning word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-92<br>Warning Word|**Parameter**16-93<br>Warning Word 2|**Parameter**16-98<br>Warning Word 3|
|0|00000001|1|Brake check (W28)|Start delayed|Temp. input error|
|1|00000002|2|Pwr.card temp (A69)|Stop delayed|–|
|2|00000004|4|Earth fault (W14)|Reserved|Internal fan warning|
|3|00000008|8|Ctrl.card temp (W65)|Reserved|–|
|4|00000010|16|Ctrl. word TO (W17)|–|–|
|5|00000020|32|Overcurrent (W13)|Reserved|Test MOC function|
|6|00000040|64|Torque limit (W12)|Reserved|Profibus converter time<br>warning|
|7|00000080|128|Motor th over (W11)|Reserved|EmcymodeActive|
|8|00000100|256|Motor ETR over (W10)|Reserved|EmcymodeHasBeenAc-<br>tive|
|9|00000200|512|Inverter Overld (W9)|Discharge high|EmcymodeLimits active|
|10|00000400|1024|DC under volt (W8)|Multi-motor underload|EmcymodeSer-<br>viceRequest due to limits|
|11|00000800|2048|DC over volt (W7)|Multi-motor overload|EmcymodeNotRedyTo-<br>Operate|
|12|00001000|4096|DC voltage low (W6)|Compressor interlock|CBM Reserved|
|13|00002000|8192|DC voltage high (W5)|Mechanical brake sliding|CBM Reserved|
|14|00004000|16384|Mains ph. loss (W4)|Safe option warning|CBM Reserved|
|15|00008000|32768|No motor (W3)|Auto DC braking|CBM Reserved|
|16|00010000|65536|Live zero error (W2)|–|CBM Reserved|
|17|00020000|131072|10 V low (W1)|KTY warn|CBM Reserved|
|18|00040000|262144|Brake overload (W26)|Fans warn|Load low S2|
|19|00080000|524288|Brake resistor (W25)|ECB warn|Load low|
|20|00100000|1048576|Brake IGBT (W27)|Hoist mechanical brake<br>(W22)|Sensor 4 S2|
|21|00200000|2097152|Speed limit (W49)|Reserved|Sensor 4|
|22|00400000|4194304|Fieldbus fault (W34)|Reserved|Sensor 3 S2|
|23|00800000|8388608|24 V supply low (W47)|Reserved|Sensor 3|
|24|01000000|16777216|Mains failure (W36)|Reserved|Sensor 2 S2|
|25|02000000|33554432|Current limit (W59)|Power Limit Motor|Sensor 2|
|26|04000000|67108864|Low temp (W66)|Power Limit Generator|Sensor 1 S2|
|27|08000000|134217728|Voltage limit (W64)|Reserved|Sensor 1|
|28|10000000|268435456|Encoder loss (W90)|Reserved|Load S2|
|29|20000000|536870912|Output freq. lim. (W62)|BackEMF too high|Load|

![](../_img/p0825-03.png){width=720px}

<span id="page-826"></span>

**Table 96: Description of Warning Word -** (continued)

|**Bit**|**Hex**|**Dec**|**Warning word**|**Warning word 2**|**Warning word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-92|**Parameter**16-93|**Parameter**16-98|
||||Warning Word|Warning Word 2|Warning Word 3|
|30|40000000|1073741824|Safe stop (W68)|PTC thermistor (W74)|Stator S2|
|31|80000000|2147483648|Extended status word|–|Stator|

**Table 97: Description of Extended Status Word**

|**Bit**|**Hex**|**Dec**|**Ext. status word**<br>**Parameter**16-94 Ext.<br>Status Word|**Ext. status word 2**<br>**Parameter**16-95 Ext.<br>Status Word 2|**Ext. status word 3**<br>**Parameter**16-99 Ext.<br>Status Word 3|
|---|---|---|---|---|---|
|**Exten**|**ded Status Word**|||||
|0|00000001|1|Ramping|Off|High pressure stop|
|1|00000002|2|AMA running|Hand/auto|Low pressure stop|
|2|00000004|4|Start CW/CCW<br>start_possible is active,<br>when the DI selections<br>[12] OR [13] are active<br>and the requested direc-<br>tion matches the refer-<br>ence sign|PROFIBUS OFF1 active|Defrost|
|3|00000008|8|Slow down<br>slow down command ac-<br>tive, for example via CTW<br>bit 11 or DI|PROFIBUS OFF2 active|Pre/post lube|
|4|00000010|16|Catch up<br>catch up command ac-<br>tive, for example via CTW<br>bit 12 or DI|PROFIBUS OFF3 active|User-defined alerts|
|5|00000020|32|Feedback high<br>feedback >parameter<br>4-57 Warning Feedback<br>High|Relay 123 active|–|
|6|00000040|64|Feedback<br>low feedback <para-<br>meter4-56 Warning<br>Feedback Low|Start prevented|–|
|7|00000080|128|Output current high<br>current >parameter4-51<br>Warning Current High|Control ready|–|
|8|00000100|256|Output current low<br>current <parameter4-50<br>Warning Current Low|Drive ready|–|

<span id="page-827"></span>

**Table 97: Description of Extended Status Word -** (continued)

|**Bit**|**Hex**|**Dec**|**Ext. status word**|**Ext. status word 2**|**Ext. status word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-94 Ext.<br>Status Word|**Parameter**16-95 Ext.<br>Status Word 2|**Parameter**16-99 Ext.<br>Status Word 3|
|9|00000200|512|Output freq high<br>speed >parameter4-53<br>Warning Speed High|Quick stop|–|
|10|00000400|1024|Output freq low<br>speed <parameter4-52<br>Warning Speed Low|DC brake|–|
|11|00000800|2048|Brake check OK<br>Brake test NOT OK|Stop|–|
|12|00001000|4096|Braking max.<br>BrakePower > parameter<br>2-12 Brake Power Limit<br>[kW]|Standby|–|
|13|00002000|8192|Braking|Freeze output request|–|
|14|00004000|16384|Out of speed range|Freeze output|–|
|15|00008000|32768|OVC active|Jog request|–|
|16|00010000|65536|AC brake|Jog|–|
|17|00020000|131072|Password timelock<br>number of allowed pass-<br>word trials exceeded -<br>timelock active|Start request|–|
|18|00040000|262144|Password protection<br>0-61 = ALL_NO_ACCESS<br>OR<br>BUS_NO_ACCESS OR<br>BUS_READONLY|Start|–|
|19|00080000|524288|Reference high<br>reference >parameter<br>4-55 Warning Reference<br>High|Start applied|–|
|20|00100000|1048576|Reference low<br>Reference <parameter<br>4-54 Warning Reference<br>Low|Start delay|–|
|21|00200000|2097152|Local reference<br>Reference site = REMOTE<br>-> auto on pressed & ac-<br>tive|Sleep|–|
|22|00400000|4194304|Protection mode|Sleep boost|–|
|23|00800000|8388608|Unused|Running/pipe filling|–|
|24|01000000|16777216|Unused|Drive bypass|–|

<span id="page-828"></span>

**Table 97: Description of Extended Status Word -** (continued)

|**Bit**|**Hex**|**Dec**|**Ext. status word**|**Ext. status word 2**|**Ext. status word 3**|
|---|---|---|---|---|---|
||||**Parameter**16-94 Ext.<br>Status Word|**Parameter**16-95 Ext.<br>Status Word 2|**Parameter**16-99 Ext.<br>Status Word 3|
|25|02000000|33554432|Unused|Emergency mode|–|
|26|04000000|67108864|Unused|Extended interlock|–|
|27|08000000|134217728|Unused|Emergency m limit ex-<br>ceeded|–|
|28|10000000|268435456|Unused|FlyStart active|–|
|29|20000000|536870912|Unused|–|–|
|30|40000000|1073741824|Unused|–|–|
|31|80000000|2147483648|Protection mode|No function|–|

The alarm words, warning words and extended status words can be read out via a serial bus or optional fieldbus for diagnostics. See also parameter 16-94 Ext. Status Word.
