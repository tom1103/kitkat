# 7 Appendix

## iC Speed Profile

### Overview

The iC Speed profile is used with the iC7 series motor applications. The iC Speed profile differs from the PROFIdrive profile, because it does not have a state machine. It is only controlled by the actual state 1/0 of the control bits, not the sequence in which they are manipulated.

### Control Word

**Table 49: iC Speed Profile Control Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0+1</td><td>Preset reference selector</td><td>00: Preset reference 1<br>01: Preset reference 2<br>10: Preset reference 3<br>11: Preset reference 4</td></tr>
<tr><td>2</td><td>Reserved</td><td>Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure compatibility with future extensions of the control word.</td></tr>
<tr><td>3</td><td>No coast/Coast</td><td>0: Causes the drive to immediately coast the motor.<br>1: No function.</td></tr>
<tr><td>4</td><td>No quick stop/Quick stop</td><td>0: Quick stops the drive and ramps down the motor speed to stop as de-fined with the quick stop ramp parameter.<br>1: No function.</td></tr>
<tr><td>5</td><td>No hold/Hold output frequency</td><td>0: Hold the present output frequency (in Hz).<br>1: No function.</td></tr>
<tr><td>6</td><td>Start/No start</td><td>0: Stops the drive and ramps down the motor speed as defined with the ramp-down parameter.<br>1: If the other starting conditions are fulfilled, this selection allows the drive to start the motor.</td></tr>
<tr><td>7</td><td>Reset</td><td>0: No function.<br>0 ⇒ 1: Reset faults.<sup>(1)</sup></td></tr>
<tr><td>8</td><td>Jog/No jog</td><td>0: No function.<br>1: Sets the output frequency to the jog speed defined with the jog speed parameter.</td></tr>
<tr><td>9</td><td>Ramp select</td><td>0: Ramp 1 is active.<br>1: Ramp 2 is active.</td></tr>
<tr><td>10</td><td>Data valid</td><td>0: Ignore the current process data. This is linked to the submodule where the CTW is present. If signals are to be covered, the CTW/STW profile (for example, the iC Speed profile) must be part of the signals list.<br>1: Use process data (controlled by PLC).<br>Use the previously processed data when the data valid bit was true (no control by PLC).</td></tr>
<tr><td>11</td><td>Reserved</td><td>Reserved for future use.</td></tr>
</table>
</div>

<span id="page-397"></span>

**Table 49: iC Speed Profile Control Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>12</td><td>User-defined</td><td rowspan="4">These bits are reserved for application-specific advanced control. Select the value CTW bit x for any input parameter to use this signal for the acti-vation of a selected function. For more information, refer to the Parameter Descriptions chapter.</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

_1) Edge-triggered from 0 to 1 to reset the fault._

### Status Word

**Table 50: iC Speed Profile Status Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Control ready</td><td>0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.</td></tr>
<tr><td>1</td><td>Frequency converter ready</td><td>0 = The frequency converter is not ready for operation. This status does not involve faults and warnings as they are indicated in their respective bits elsewhere.<br>1 = The frequency converter is ready for operation.</td></tr>
<tr><td>2</td><td>Coast</td><td>0 = The frequency converter has an active coast signal and has released the motor.<br>1 = There are no active coast signals, and the motor can start when a start signal is given.</td></tr>
<tr><td>3</td><td>Fault</td><td>0 = There are no faults.<br>1 = A fault has occurred, and an acknowledge signal is required to re-es-tablish operation.</td></tr>
<tr><td>4</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>5</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>6</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>7</td><td>Warning</td><td>0 = There are no warnings.<br>1 = A warning is active.</td></tr>
<tr><td>8</td><td>Speed=reference</td><td>0 = The motor runs, but the current speed is different from the current speed reference, for example, while the speed ramps up or down during start or stop.<br>1 = The current motor speed matches the current speed reference within a given tolerance. The tolerance is product-specific.</td></tr>
<tr><td>9</td><td>Bus control/Local operation</td><td>0 = The device does not react on commands from the fieldbus, for 1 of the following reasons:<br>• CTW bit 10 = 0.<br>• HMI is in local mode.<br>• MyDrive® Insight has taken control.<br>• Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.</td></tr>
</table>
</div>

<span id="page-398"></span>

**Table 50: iC Speed Profile Status Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Frequency limit</td><td>0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group 5.8.3 Speed Limits and Monitors.</td></tr>
<tr><td>11</td><td>Operation</td><td>0 = There are no active start requests, and the process does not run. The motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any time.</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>13</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>14</td><td>User-defined</td><td rowspan="2">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter.</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

<span id="page-399"></span>

<span id="page-400"></span>

![](_img/p0400-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
