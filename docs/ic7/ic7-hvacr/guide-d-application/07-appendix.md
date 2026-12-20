# 7 Appendix

## iC Speed Profile

### Overview

The iC Speed profile is used with the iC7 series motor applications. The iC Speed profile differs from the PROFIdrive profile, because it does not have a state machine. It is only controlled by the actual state 1/0 of the control bits, not the sequence in which they are manipulated.

### Control Word

**Table 51: iC Speed Profile Control Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0+1|Preset reference selector|00: Preset reference 1<br>01: Preset reference 2<br>10: Preset reference 3<br>11: Preset reference 4|
|2|Reserved|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure<br>compatibility with future extensions of the control word.|
|3|No coast/Coast|0: Causes the drive to immediately coast the motor.<br>1: No function.|
|4|No quick stop/Quick stop|0: Quick stops the drive and ramps down the motor speed to stop as de-<br>fined with the quick stop ramp parameter.<br>1: No function.|
|5|No hold/Hold output frequency|0: Hold the present output frequency (in Hz).<br>1: No function.|
|6|Start/No start|0: Stops the drive and ramps down the motor speed as defined with the<br>ramp-down parameter.<br>1: If the other starting conditions are fulfilled, this selection allows the<br>drive to start the motor.|
|7|Reset|0: No function.<br>0⇒1: Reset faults.<sup>(1)</sup>|
|8|Jog/No jog|0: No function.<br>1: Sets the output frequency to the jog speed defined with the jog speed<br>parameter.|
|9|Ramp select|0: Ramp 1 is active.<br>1: Ramp 2 is active.|
|10|Data valid|0: Ignore the current process data. This is linked to the submodule where<br>the CTW is present. If signals are to be covered, the CTW/STW profile (for<br>example, the iC Speed profile) must be part of the signals list.<br>1: Use process data (controlled by PLC).<br>Use the previously processed data when the data valid bit was true (no<br>control by PLC).|
|11|Reserved|Reserved for future use.|

<span id="page-388"></span>

**Table 51: iC Speed Profile Control Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|12|User-defined|These bits are reserved for application-specific advanced control. Select|
|13|User-defined|the valueCTW bit xfor any input parameter to use this signal for the acti-<br>vation of a selected function. For more information, refer to the_Parameter_|
|14|User-defined|_Descriptions_chapter.|
|15|User-defined||

_1) Edge-triggered from 0 to 1 to reset the fault._

### Status Word

**Table 52: iC Speed Profile Status Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Control ready|0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.|
|1|Frequency converter ready|0 = The frequency converter is not ready for operation. This status does<br>not involve faults and warnings as they are indicated in their respective<br>bits elsewhere.<br>1 = The frequency converter is ready for operation.|
|2|Coast|0 = The frequency converter has an active coast signal and has released<br>the motor.<br>1 = There are no active coast signals, and the motor can start when a start<br>signal is given.|
|3|Fault|0 = There are no faults.<br>1 = A fault has occurred, and an acknowledge signal is required to re-es-<br>tablish operation.|
|4|Reserved|Reserved.|
|5|Reserved|Reserved.|
|6|Reserved|Reserved.|
|7|Warning|0 = There are no warnings.<br>1 = A warning is active.|
|8|Speed=reference|0 = The motor runs, but the current speed is different from the current<br>speed reference, for example, while the speed ramps up or down during<br>start or stop.<br>1 = The current motor speed matches the current speed reference within<br>a given tolerance. The tolerance is product-specific.|
|9|Bus control/Local operation|0 = The device does not react on commands from the fieldbus, for 1 of the<br>following reasons:<br>l<br>CTW bit 10 = 0.<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|

<span id="page-389"></span>

**Table 52: iC Speed Profile Status Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|10|Frequency limit|0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group5.8.3<br>Speed Limits and Monitors.|
|11|Operation|0 = There are no active start requests, and the process does not run. The<br>motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any<br>time.|
|12|Reserved|Reserved.|
|13|Reserved|Reserved.|
|14|User-defined|These bits are reserved for application-specific advanced control. For|
|15|User-defined|more information, refer to the_Parameter Descriptions_chapter.|

<span id="page-390"></span>

<span id="page-391"></span>

<span id="page-392"></span>

![](_img/p0392-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
