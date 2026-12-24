# 13 Troubleshooting

## 13.1 Save Error Dialog

When an error dialog appears on the screen, VLT® Motion Control Tool MCT 10 can save the error to a text file to record the error message for later reference, for example to obtain help from support. Within the error dialog window, select _Save As_ to record the error message as a text file with free choice of file name and location.

For example, when scanning the network for drives, an error dialog appears, showing the drives which are not detected.

![](_img/p0235-05.png){width=585px}

**Figure 293: Drives not Detected**

To store the error log, select _Save As_ .

<span id="page-236"></span>

![](_img/p0236-01.png){width=682px}

**Figure 294: Store Error Log**

## 13.2 Common Problems and Solutions

### 13.2.1 Changes are not Saved to PC

Check that changes made in the Network folder have been copied to the Project folder and then saved to a hard disk. Changes made in the Network folder are implemented in the field device only and are not automatically saved to a PC.

### 13.2.2 Error Message While Installing VLT® Motion Control Tool MCT 10

A message such as MCT 10 SET-UP SOFTWARE ERROR OPENING FC DRIVER may occur, if there is another PC program installed using the same COM port of the PC. Such a program could be a PLC programming tool, palm pilot driver, or cellular phone driver. Investigate whether other programs use the same COM port. If so, ensure that the other PC tool does not lock or reserve the COM port.

### 13.2.3 Error Message Communication Failed

##### Sporadic communication errors

This type of communication error typically occurs when cables are inadequately shielded, in which case EMC noise can affect the communication. Check that the cables are installed according to the guidelines in the _operating guide_ for the drive.

##### The communication error is permanent

This type of communication error is typically due to an error in network configuration. Check that the network configuration is in accordance with the drive operating guide.

<span id="page-237"></span>

##### Communication failed

The _Communication failed_ error message appears in the status bar.

![](_img/p0237-03.png){width=682px}

**Figure 295: Error Message: Communication Failed**

### 13.2.4 Communication Errors

If an erroneous/illegal action has been attempted, an error highlight appears in the status bar at the bottom of the VLT® Motion Control Tool MCT 10 window.

When a communication error occurs, the status bar at the bottom of the MCT 10 window is highlighted and shows a _Communication failed_ error message.

<span id="page-238"></span>

![](_img/p0238-01.png){width=682px}

**Figure 296: Error Message: Communication Failed**

When no communication error has occurred, the same window appears as:

![](_img/p0238-04.png){width=682px}

**Figure 297: Communication OK**

Communication errors typically occur due to inadequate shielding of cables, meaning that the cable is not installed in accordance with the installation instructions.

<span id="page-239"></span>

### 13.2.5 Help

Select _Help_ ⇒ _Help_ in the main menu. A help file opens and shows the VLT® Motion Control Tool MCT 10 guide in .pdf format. Acrobat Reader software is required to open the guide. It can be downloaded free of charge at www.adobe.com.

## 13.3 Safe Plug-in Troubleshooting

### 13.3.1 Troubleshooting Communication Errors

During commission, the communication between VLT® Motion Control Tool MCT 10 and the drive can fail. Failed communication issues an error message.

Confirm the status of the communication devices and the drive and the status of the drive to guarantee proper communication.

### 13.3.2 Troubleshooting CRC Errors

CRC errors can occur during the write-to-drive procedure. If a CRC error occurs, try to write to the drive again.

If the CRC errors persist, verify the integrity of the devices and communication.

### 13.3.3 Warnings and Alarms

NOTE: The errors are listed numerically.

<span id="page-240"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|1|Diagnostic in<br>progress|||Status of LED 1 and LED2 depends<br>on safety sub-function state as-<br>|Green constant|
|67|Int Fail tolerance<br>error exceeded:<br>Reaction STO|l<br>Check that<br>data for<br>feedback<br>(PPR, type<br>of feedback,|l<br>Make a<br>recustomizati<br>on with<br>correct data if<br>needed.|signed to DI1 and DI2.|Red constant|
|||and gear<br>ratio) is<br>entered<br>correctly.<br>l<br>Direction of<br>feedback is<br>wrong.|l<br>Set<br>parameter<br>42-12<br>Encoder<br>Directionto<br>the opposite<br>value.|||
|||l<br>Due to use<br>of feedback<br>filter the|l<br>Decrease the<br>ramping time<br>on the drive.|||
|||dynamic of<br>the system<br>does not<br>match with<br>dynamic of<br>feedback<br>filter<br>(parameter<br>42-15<br>Feedback<br>Filter).<br>System is<br>ramping too<br>fast.<br>l<br>Feedback<br>signals are<br>not received<br>at all.<br>l<br>No proper<br>shielding<br>of feedback<br>cables.|l<br>Try to run the<br>system at,<br>for example,<br>60 RPM. If<br>_error 99, Int_<br>_Fail Feedback_<br>_error_occurs,<br>this is the<br>reason.<br>l<br>Improve<br>shielding<br>of feedback<br>cables and<br>motor cables.|||

<span id="page-241"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|68|Int fail Speed<br>limit SS1a Ramp:<br>Reaction STO|l<br>The value<br>of Delta V<br>is too small.<br>For closed-<br>loop system,<br>it must often<br>be larger<br>than the<br>recommende<br>d value.<br>l<br>Due to use<br>of feedback<br>filter the<br>dynamic of<br>the system<br>does not<br>match with<br>dynamic of<br>feedback<br>filter<br>(parameter<br>42-15<br>Feedback<br>Filter).<br>l<br>Load change<br>takes place<br>during<br>ramping.|l<br>If running in<br>closed loop,<br>try to adjust<br>PID setting<br>and if needed<br>increase SS1<br>ramping<br>time.<br>l<br>Try to<br>increase<br>parameter<br>42-15<br>Feedback<br>Filter, but this<br>might cause<br>_error 67, Int_<br>_Fail tolerance_<br>_error_<br>_exceeded:_<br>_Reaction STO_<br>to occur.<br>l<br>Otherwise<br>increase<br>parameter<br>42-45 Delta<br>V.|Status of LED 1 and LED2 depends<br>on safety sub-function state as-<br>signed to DI1 and DI2.|Red constant|
|69|Int fail Speed<br>limit SS1b Ramp:<br>Reaction STO|See 68.|See 68.||Red constant|

<span id="page-242"></span>

|**Error number**|**Description**|**LED indicators**|||||
|---|---|---|---|---|---|---|
|||||**LED1**|**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**||||
|70|Int fail speed<br>limit SLSa: Reac-<br>tion STO|Happens during<br>ramping to SLS<br>limit, see 68.<br>Happens during<br>speed below SLS<br>limit:<br>l<br>If speed is<br>above cut-<br>off speed at<br>activation<br>point and<br>parameter<br>42-53 Start<br>Rampis set<br>to[0] No, this<br>error occurs.<br>l<br>Noise on the<br>feedback<br>signal (incl.<br>quantization<br>noise) is<br>larger than<br>expected.<br>l<br>Load change<br>takes place,<br>do as in<br>above point.|l<br>Change<br>parameter<br>42-53 Start<br>Rampto[1]<br>Yesand set<br>parameter<br>42-54 Ramp<br>Down<br>Timeaccordi<br>ngly.<br>l<br>Increase<br>parameter<br>42-50 Cut<br>Off Speed<br>or decrease<br>parameter<br>42-51 Speed<br>Limitto<br>get a larger<br>tolerance.|Status of LED 1<br>and LED 2 de-<br>pends on safety<br>sub-function<br>state assigned to<br>DI1 and DI2.||Red constant|
|71|Int fail speed<br>limit SLSb: Reac-<br>tion STO|See 70.|See 70.|||Red constant|

<span id="page-243"></span>

|**Error number**|**Description**|**LED indicators**|||||
|---|---|---|---|---|---|---|
|||||**LED1**|**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**||||
|72|Internal failure<br>MCB 150/151||l<br>First, power<br>cycle the<br>drive or<br>restart the<br>safety option<br>via parameter<br>42-90 Restart<br>Safe Option.<br>Second, try<br>to make<br>a general<br>reset of the<br>safety option<br>with the<br>_Administratio_<br>_n_button<br>(safety option<br>goes back to<br>blank initial<br>state).<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|||Red constant|
|73|Internal failure<br>MCB 150/151||l<br>First, power<br>cycle the<br>drive or<br>restart the<br>safety option<br>via parameter<br>42-90 Restart<br>Safe Option.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|||Red constant|

<span id="page-244"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|74|Internal failure<br>MCB 150/151||l<br>First, power<br>cycle the<br>drive or<br>restart the<br>safety option<br>via parameter<br>42-90 Restart<br>Safe Option.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|Status of LED 1 and LED 2 depends<br>on safety sub-function state as-<br>signed to DI1 and DI2.|Red constant|
|75|Int Fail DI2 in<br>PUST: Reaction<br>STO|l<br>Safety input<br>connected<br>to DI2 has<br>illegal signal<br>level.<br>l<br>Sensor is<br>broken.|l<br>Check<br>that the<br>configuration<br>of DI2<br>parameter<br>42-21 Typeis<br>set correctly<br>or that the<br>connected<br>sensor is<br>installed<br>according to<br>specification.<br>l<br>Extend<br>discrepancy<br>time on the<br>safe input tab<br>in the MCT 10<br>Safe Plug-in<br>via parameter<br>14-22<br>Operation<br>Mode.||Red constant|

<span id="page-245"></span>

|**Error number**|**Description**|**LED indicators**|||||
|---|---|---|---|---|---|---|
|||||**LED1**|**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**||||
|76|Int Fail DI1 in<br>PUST: Reaction<br>STO|l<br>Safety input<br>connected<br>to DI1 has<br>illegal signal<br>level.<br>l<br>Sensor is<br>broken.|l<br>Check<br>that the<br>configuration<br>of DI1<br>parameter<br>42-21 Type,<br>sub-index<br>[0], is set<br>correctly<br>or that the<br>connected<br>sensor is<br>installed<br>according to<br>specification.<br>l<br>Extend<br>discrepancy<br>time on the<br>safe input tab<br>in the MCT 10<br>Safe Plug-in<br>via parameter<br>14-22<br>Operation<br>Mode.|Status of LED<br>on safety su<br>signed to DI|1 and LED 2 depends<br>b-function state as-<br>1 and DI2.|Red constant|
|77|Int Fail failsafe<br>data CRC mis-<br>match: Reaction<br>STO|The CRC of the<br>safety option<br>does not match<br>the stored CRC<br>value on the<br>drive.|Configure the<br>safety option<br>with MCT 10 Safe<br>Plug-in or by CRC<br>select/LCP copy.|||Red constant|

<span id="page-246"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|78|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive or<br>restart the<br>safety option<br>via parameter<br>42-90 Restart<br>Safe Option.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|Status of LED 1 and LED 2 depends<br>on safety sub-function state as-<br>signed to DI1 and DI2.|Red constant|
|79|Internal failure<br>safety option||Contact Danfoss.||Red constant|
|80|Internal failure<br>safety option||Contact Danfoss.||Red constant|
|81|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|82|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|83|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|

<span id="page-247"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|84|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|Status of LED 1 and LED 2 depends<br>on safety sub-function state as-<br>signed to DI1 and DI2.|Red constant|
|85|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|86|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|87|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|88|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|

<span id="page-248"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|89|Internal failure<br>safety option||l<br>Perform<br>a general<br>reset of the<br>safety option<br>with the<br>_Administratio_<br>_n_button.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|Status of LED 1 and LED 2 depends<br>on safety sub-function state as-<br>signed to DI1 and DI2.|Red constant|
|90|Internal failure<br>safety option||l<br>Perform<br>a general<br>reset of the<br>safety option<br>with the<br>_Administratio_<br>_n_button.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|91|Internal failure<br>safety option||l<br>Perform<br>a general<br>reset of the<br>safety option<br>with the<br>_Administratio_<br>_n_button.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|92|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|

<span id="page-249"></span>

|**Error number**|**Description**|**LED indicators**||||
|---|---|---|---|---|---|
|||||**LED1**<br>**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**|||
|93|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.|Status of LED 1 and LED 2 depends<br>on safety sub-function state as-<br>signed to DI1 and DI2.|Red constant|
|94|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|95|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|96|Internal failure<br>safety option||l<br>First, power<br>cycle the<br>drive.<br>l<br>If the<br>problem<br>persists,<br>contact<br>Danfoss.||Red constant|
|97|Internal failure<br>safety option||Contact Danfoss.||Red constant|

<span id="page-250"></span>

|**Error number**|**Description**|**LED indicators**|||||
|---|---|---|---|---|---|---|
|||||**LED1**|**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**||||
|98|Int fail invalid<br>customer file ver-<br>sion|Version of cus-<br>tomization file<br>of safety option<br>stored in EEP-<br>ROM does not<br>match the cus-<br>tomization file<br>supported by the<br>SW version of<br>safety option.|Do a new config-<br>uration with VLT®<br>Motion Control<br>ToolMCT 10 Safe<br>Plug-in, which<br>supports the SW<br>version of safety<br>option.|Status of LED 1 a<br>on safety sub-fu<br>signed to DI1 an|nd LED 2 depends<br>nction state as-<br>d DI2.||
|99|Int Fail Feedback<br>error|The connected<br>feedback source<br>does not give<br>any signal.|Check that the<br>connection is<br>done according<br>to the specifi-<br>cation or if the<br>feedback source<br>is broken.|||Red|
|102|Int Fail Speed<br>Limit SMS: Reac-<br>tion STO|l<br>Speed is<br>above cut-off<br>speed.<br>l<br>Noise on the<br>feedback<br>signal (incl.<br>quantization<br>noise) is<br>larger than<br>expected.|Check the value<br>of parameter<br>42-71 Cut Off<br>Speed.|||Red constant|
|113|Ext Fail DI1: Reac-<br>tion STO|l<br>Safety input<br>connected<br>to DI1 has<br>illegal signal<br>level.<br>l<br>Sensor is<br>broken.|l<br>Check that<br>configuration<br>of DI1<br>parameter<br>42-21 Typeis<br>set correctly<br>or the<br>connected<br>sensor is<br>installed<br>according<br>to the<br>specification.|Red constant|Status depends<br>on safety sub-<br>function state as-<br>signed to DI2.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|

<span id="page-251"></span>

|**Error number**|**Description**|**LED indicators**|||||
|---|---|---|---|---|---|---|
|||||**LED1**|**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**||||
|114|Ext Fail DI2: Reac-<br>tion STO|l<br>Safety input<br>connected<br>to DI2 has<br>illegal signal<br>level.<br>l<br>Sensor is<br>broken.|l<br>Check that<br>configuration<br>of DI2<br>parameter<br>42-21 Typeis<br>set correctly<br>or the<br>connected<br>sensor is<br>installed<br>according<br>to the<br>specification.<br>l<br>Extend<br>discrepancy<br>time on safe<br>input tab<br>in MCT 10<br>Safe Plug-in<br>parameter<br>14-22<br>Operation<br>Mode.|Status depends<br>on safety sub-<br>function state as-<br>signed to DI1.|Red constant.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|115|Ext Fail Prec<br>Thresh Timer<br>Elapsed: Reaction<br>STO|The drive has<br>been running be-<br>low 120 RPM for<br>more than the<br>time entered in<br>parameter42-18<br>Zero Speed Timer<br>with safe func-<br>tion SLS active.|Increase speed to<br>above 120 RPM.|Status of LED 1 an<br>on safety sub-func<br>signed to DI1 and|d LED 2 depends<br>tion state as-<br>DI2.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|116|Ext Fail SF activa-<br>tion Speed Sus-<br>pension: Reac-<br>tion STO|The drive has<br>been running<br>below 120 RPM<br>for more that 1<br>year and a safety<br>sub-function<br>that needs speed<br>feedback is acti-<br>vated.|Increase speed to<br>above 120 RPM.|||Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|

<span id="page-252"></span>

|**Error number**|**Description**|**LED indicators**|||||
|---|---|---|---|---|---|---|
|||||**LED1**|**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**||||
|134|Int fail speed<br>limit SLSa: Reac-<br>tion SS1a|See 70.|See 70.|Status of LED 1 an<br>on safety sub-func<br>signed to DI1 and|d LED 2 depends<br>tion state as-<br>DI2.|Red constant|
|135|Int fail speed<br>limit SLSb: Reac-<br>tion SS1a|See 70.|See 70.|||Red constant|
|177|Ext Fail DI1: Reac-<br>tion SS1a|See 113.|See 113.|Red constant.|Status depends<br>on safety sub-<br>function state as-<br>signed to DI2.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|178|Ext Fail DI2: Reac-<br>tion SS1a|See 114.|See 114.|Status depends<br>on safety sub-<br>function state as-<br>signed to DI1.|Red constant.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|179|Ext Fail Prec<br>Thresh Timer<br>Elapsed: Reaction<br>SS1a|See 115.|See 115.|Status of LED 1 an<br>on safety sub-func<br>signed to DI1 and|d LED 2 depends<br>tion state as-<br>DI2.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|180|Ext Fail SF activa-<br>tion Speed Sus-<br>pension: Reac-<br>tion SS1a|See 116.|See 116.|||Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|198|Int fail speed<br>limit SLSa: Reac-<br>tion SS1b|See 70.|See 70.|||Red constant|
|199|Int fail speed<br>limit SLSb: Reac-<br>tion SS1b|See 70.|See 70.|||Red constant|
|241|Ext Fail DI1: Reac-<br>tion SS1b|See 113.|See 113.|Red constant.|Status depends<br>on safety sub-<br>function state as-<br>signed to DI2.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|242|Ext Fail DI2: Reac-<br>tion SS1b|See 114.|See 114.|Status depends<br>on safety sub-<br>function state as-<br>signed to DI1.|Red constant.|Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|

<span id="page-253"></span>

|**Error number**|**Description**|**LED indicators**|||||
|---|---|---|---|---|---|---|
|||||**LED1**|**LED2**|**LED4**|
||**Internal failure**|**Reason**|**Action**||||
|243|Ext Fail Prec<br>Thresh Timer<br>Elapsed: Reaction<br>SS1b|See 115.|See 115.|||Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|244|Ext Fail SF activa-<br>tion Speed Sus-<br>pension: Reac-<br>tion SS1b|See 116.|See 116.|||Red flashing, cy-<br>cle (on 500 ms,<br>off 500 ms)|
|252|Internal failure<br>safety option||Power cycle the<br>drive. If the prob-<br>lem persists, con-<br>tact Danfoss.||||

### 13.3.4 Safety Option Warning

A warning message notifies that an issue exists on the safety option. It is not handled as an internal or external failure. These messages are defined to indicate that a manual user action is required.

NOTE: At any possible failure or warning indicated from the safety option, the LCP shows _warning, !Safe Option Failure [W252]_ at the least.

### 13.3.5 Safety Option Reset Message

For some messages, the safety option requires an acknowledgment of an ongoing action or failure on the safety option. The safety option uses _Safe Option RESET_ as a _Restart and Failure Acknowledgement_ .

**Table 54: LCP Reset Messages**

![](_img/p0253-09.png){width=698px}

<span id="page-254"></span>

## Table 54: LCP Reset Messages - (continued)

|**LCP message**|**Description**|
|---|---|
|e30bd128.11<br>S tatus<br>SF pending<br>!1(1~~)~~<br>0 R PM        None         0.00       KW<br>!Safe S top [W68]|A safety subfunction is pending at the start-up, if the drive was<br>powered down while a safety function was active. It is also pend-<br>ing when the drive was powered down while the safety option<br>had detected a failure during an active safety subfunction.|
|e30bd129.11<br>SafeOpt. initialised<br>!1(1~~)~~<br>Status<br>0 RPM<br>None<br>0.00KW|The safety option requests a Restart and Failure Acknowledge sig-<br>nal. This signal is always required after a PUST, and when a safety<br>subfunction gets released and is configured to be confirmed that<br>|
|!Safe Stop [W68]<br>Off Remote SO Req.REST|the motor is able to run.|
|e30bd130.11<br>SO General Reset<br>!1(1)<br>Status<br>0 RPM<br>None<br>0.00KW|Occurs only if a general reset is performed from MCT 10. It is an in-<br>dication to the user. The safety option is set to blank initial state<br>and safe parameters are set to default.|
|!Safe Stop [W68]<br>Off Remote SO Req.REST||
|e30bd131.11<br>SO Suspend-SpeedMon<br>!1(1)<br>Status<br>0 RPM<br>None<br>0.00KW|The zero speed timer contains the remaining time until the fail<br>prec thresh timer elapsed after the monitoring time expires. The<br>safety option signals Warning.|
|!Safe Stop [W68]<br>Off Remote SO Req.REST||
|e30bd132.11<br>Status<br>SO Warning PUST<br>!1(1)<br>0 RPM<br>None<br>0.00KW|PUST warning has occurred. Warning cause: Expiry of PUST timer.<br>Memory test required, perform power cycle.|
|!Safe Stop [W68]<br>Off Remote SO Req.REST||
|30bd133.11<br>Status<br>SO Warning DI1<br>!1(1)<br>0 RPM<br>None<br>0.00KW|DI1 offline warning has occurred. Warning cause: Expiry of offline<br>timer for DI1.|
|e<br>!Safe Stop [W68]<br>Off Remote SO Req.REST||
|e30bd134.11<br>SO Warning DI2<br>!1(1)<br>Status<br>0 RPM<br>None<br>0.00KW|DI2 offline warning has occurred. Warning cause: Expiry of offline<br>timer for DI2.|
|!Safe Stop [W68]<br>Off Remote SO Req.REST||
|e30bd131.11<br>SO Suspend-SpeedMon<br>!1(1)<br>Status<br>0 RPM<br>None<br>0.00KW<br>!Safe Stop [W68]<br>Off Remote SO Req.REST|A speed monitoring suspension warning has occurred. Warning<br>cause: Suspension of speed monitoring for a certain duration.|

<span id="page-255"></span>

<span id="page-256"></span>

![](_img/p0256-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
