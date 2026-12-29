# 6.32 Parameter Group 33- MCO Adv. Settings

## 6.32.1 33-0* Home Motion

### 33-00 Force HOME

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Home not forced</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Home not forced</td><td></td></tr>
<tr><td>[1]</td><td>Home forced</td><td></td></tr>
</table>
</div>

### 33-01 Zero Point Offset from Home Pos.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to set an offset of 0 (home position) compared to the position after homing.

### 33-02 Ramp for Home Motion

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10</td><td><strong>Parameter type:</strong></td><td>Range, -1 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the ramp time (in ms) from standstill to the value set in parameter 32-80 Maximum Allowed Velocity.

### 33-03 Velocity for Home Motion

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10</td><td><strong>Parameter type:</strong></td><td>Range, -100 - 100</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the velocity of homing. It must not exceed parameter 32-80 Maximum Allowed Velocity.

### 33-04 Behavior During HomeMotion

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Reverse and index</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0650-17.png){width=701px}

<span id="page-651"></span>

Define the behavior when the home switch is found: Reversing without index (0 pulse) search, or forwarding without index search.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0]* Revers and index</td><td></td><td></td></tr>
<tr><td>[1] Revers no index</td><td></td><td></td></tr>
<tr><td>[2] Forward and index</td><td></td><td></td></tr>
<tr><td>[3] Forward no index</td><td></td><td></td></tr>
<tr><td>6.32.2 33-1* Synchronization</td><td></td><td></td></tr>
<tr><td>33-10 Sync Factor Master</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 1</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-11 Sync Factor Slave</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 1</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

33-12 Position Offset for Synchronization

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong> 0</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-13 Accuracy Window for Position Sync.</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 1000</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-14 Relative Slave Velocity Limit</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 0%</td><td><strong>Parameter type:</strong></td><td>0 - 100%</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Default value:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-15 Marker Number for Master</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 10000</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-652"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong> Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-16 Marker Number for Slave</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 10000</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-17 Master Marker Distance</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 4096</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-18 Slave Marker Distance</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 4096</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>33-19 Master Marker Type</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] Encoder Z positive</td><td><strong>Parameter type:</strong></td><td>Option, Array [4]</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]* Encoder Z positive</td><td></td></tr>
<tr><td>[1] Encoder Z negative</td><td></td></tr>
<tr><td>[2] Ext. marker positive</td><td></td></tr>
<tr><td>[3] Ext. marker negative</td><td></td></tr>
<tr><td>33-20 Slave Marker Type</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Encoder Z positive</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Encoder Z positive</td><td></td></tr>
<tr><td>[1]</td><td>Encoder Z negative</td><td></td></tr>
<tr><td>[2]</td><td>Ext. marker positive</td><td></td></tr>
<tr><td>[3]</td><td>Ext. marker negative</td><td></td></tr>
</table>
</div>

<span id="page-653"></span>

### 33-21 Master Marker Tolerance Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 33-22 Slave Marker Tolerance Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 33-23 Start Behavior for Marker Sync

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Leading marker</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Leading marker</td><td></td></tr>
<tr><td>[1]</td><td>Following marker</td><td></td></tr>
<tr><td>[2]</td><td>Closest marker</td><td></td></tr>
<tr><td>[3]</td><td>Master vel/ldg mrk</td><td></td></tr>
<tr><td>[4]</td><td>Master vel/flw mrk</td><td></td></tr>
<tr><td>[5]</td><td>Master vel/cls mrk</td><td></td></tr>
<tr><td>[6]</td><td>Next 2 markers</td><td></td></tr>
<tr><td>[7]</td><td>Start with poly5</td><td></td></tr>
<tr><td>[1000]</td><td>Ldg mrk late offs</td><td></td></tr>
<tr><td>[1001]</td><td>Flw mrk late offs</td><td></td></tr>
<tr><td>[1002]</td><td>Cls mark late offs</td><td></td></tr>
<tr><td>[1003]</td><td>Mv/ldg mrk/lt off</td><td></td></tr>
<tr><td>[1004]</td><td>Mv/flw mrk/lt off</td><td></td></tr>
<tr><td>[1005]</td><td>Mv/cls mrk/lt off</td><td></td></tr>
<tr><td>[1006]</td><td>Next 2 mrk/lt off</td><td></td></tr>
<tr><td>[1007]</td><td>Poly5/late offs</td><td></td></tr>
<tr><td>[2000]</td><td>Camstart mast mrk</td><td></td></tr>
</table>
</div>

### 33-24 Marker Number for Fault

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10000</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0653-09.png){width=720px}

<span id="page-654"></span>

### 33-25 Marker Number for Ready

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10000</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

33-26 Velocity Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 us</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823 us</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

33-27 Offset Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

33-28 Marker Filter Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Marker Filter 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 seutps</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Marker filter 1</td><td></td></tr>
<tr><td>[1]</td><td>Marker filter 2</td><td></td></tr>
<tr><td>[2]</td><td>Correction syncfact</td><td></td></tr>
<tr><td>[4]</td><td>Correction time</td><td></td></tr>
<tr><td>[16]</td><td>No marker dist. corr</td><td></td></tr>
</table>
</div>

### 33-29 Filter Time for Marker Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 33-30 Maximum Marker Correction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-655"></span>

### 33-31 Synchronization Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Standard</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Standard</td><td></td></tr>
<tr><td>[1]</td><td>Look ahead</td><td></td></tr>
</table>
</div>

### 33-32 Feed Forward Velocity Adaptation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 33-33 Velocity Filter Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 33-34 Slave Marker Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1073741823 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

## 6.32.3 33-4* Limit Handling

### 33-40 Behavior atEnd Limit Switch

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Call error handler</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Call error handler</td><td></td></tr>
<tr><td>[1]</td><td>Controlled stop</td><td></td></tr>
</table>
</div>

### 33-41 Negative Software End Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-500000</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0655-13.png){width=720px}

<span id="page-656"></span>

This parameter is active only during positioning if parameter 33-42 Negative Software Limit Active is set to [1] Active. When parameter 34-50 Actual Position reaches below the negative software limit set in this parameter, a position control fault alarm is reported.

### 33-42 Positive Software End Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>500000</td><td><strong>Parameter type:</strong></td><td>Range, -1073741824 -1073741823</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is active only during positioning if parameter 33-42 Negative Software Limit Active is set to [1] Active. When parameter 34-50 Actual Position reaches below the negative software limit set in this parameter, a position control fault alarm is reported.

### 33-43 Negative Software End Limit Active

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Inactive</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactive</td><td></td></tr>
<tr><td>[1]</td><td>Active</td><td></td></tr>
</table>
</div>

### 33-44 Positive Software End Limit Active

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Inactive</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When this parameter is set to active, the drive continuously checks whether the target position is above the positive software limit. If the position is outside the limit, an error is issued and the drive control is switched off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactive</td><td></td></tr>
<tr><td>[1]</td><td>Active</td><td></td></tr>
</table>
</div>

### 33-45 Time in Target Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

33-46 Target Window LimitValue

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 10000</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0656-14.png){width=701px}

<span id="page-657"></span>

33-47 Size of Target Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10000</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Defines the size of the target window with user unit. A position is only viewed as reached when the actual position is within this window.

## 6.32.4 33-5* I/O Configuration

33-50 Terminal X57/1 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Default value:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
<tr><td>[14]</td><td>Start prog. exe nc</td><td></td></tr>
<tr><td>[15]</td><td>Program select</td><td></td></tr>
</table>
</div>

33-51 Terminal X57/2 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
</table>
</div>

![](../_img/p0657-09.png){width=720px}

<span id="page-658"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
<tr><td>[14]</td><td>Start prog. exe nc</td><td></td></tr>
<tr><td>[15]</td><td>Program select</td><td></td></tr>
</table>
</div>

### 33-52 Terminal X57/3 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
<tr><td>[14]</td><td>Start prog. exe nc</td><td></td></tr>
<tr><td>[15]</td><td>Program select</td><td></td></tr>
</table>
</div>

![](../_img/p0658-04.png){width=701px}

<span id="page-659"></span>

### 33-53 Terminal X57/4 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
<tr><td>[14]</td><td>Start prog. exe nc</td><td></td></tr>
<tr><td>[15]</td><td>Program select</td><td></td></tr>
</table>
</div>

### 33-54 Terminal X57/5 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
</table>
</div>

![](../_img/p0659-05.png){width=720px}

<span id="page-660"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
<tr><td>[14]</td><td>Start prog. exe nc</td><td></td></tr>
<tr><td>[15]</td><td>Program select</td><td></td></tr>
</table>
</div>

### 33-55 Terminal X57/6 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
<tr><td>[14]</td><td>Start prog. exe nc</td><td></td></tr>
<tr><td>[15]</td><td>Program select</td><td></td></tr>
</table>
</div>

### 33-56 Terminal X57/7 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-661"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]* No function</td><td></td></tr>
<tr><td>[1] Home switch no</td><td></td></tr>
<tr><td>[2] Home switch nc</td><td></td></tr>
<tr><td>[3] Neg. end switch no</td><td></td></tr>
<tr><td>[4] Neg. end switch nc</td><td></td></tr>
<tr><td>[5] Posi. end switch no</td><td></td></tr>
<tr><td>[6] Posi. end switch nc</td><td></td></tr>
<tr><td>[7] Error clear no</td><td></td></tr>
<tr><td>[8] Error clear nc</td><td></td></tr>
<tr><td>[9] Break prog. exe no</td><td></td></tr>
<tr><td>[10] Break prog. exe nc</td><td></td></tr>
<tr><td>[11] Cont. prog. exe no</td><td></td></tr>
<tr><td>[12] Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13] Start prog. exe no</td><td></td></tr>
<tr><td>[14] Start prog. exe nc</td><td></td></tr>
<tr><td>[15] Program select</td><td></td></tr>
<tr><td>33-57 Terminal X57/8 Digital Input</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
</table>
</div>

![](../_img/p0661-03.png){width=720px}

<span id="page-662"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[14] Start prog. exe nc</td><td></td><td></td></tr>
<tr><td>[15] Program select</td><td></td><td></td></tr>
<tr><td>33-58 Terminal X57/9 Digital Input</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]* No function</td><td></td></tr>
<tr><td>[1] Home switch no</td><td></td></tr>
<tr><td>[2] Home switch nc</td><td></td></tr>
<tr><td>[3] Neg. end switch no</td><td></td></tr>
<tr><td>[4] Neg. end switch nc</td><td></td></tr>
<tr><td>[5] Posi. end switch no</td><td></td></tr>
<tr><td>[6] Posi. end switch nc</td><td></td></tr>
<tr><td>[7] Error clear no</td><td></td></tr>
<tr><td>[8] Error clear nc</td><td></td></tr>
<tr><td>[9] Break prog. exe no</td><td></td></tr>
<tr><td>[10] Break prog. exe nc</td><td></td></tr>
<tr><td>[11] Cont. prog. exe no</td><td></td></tr>
<tr><td>[12] Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13] Start prog. exe no</td><td></td></tr>
<tr><td>[14] Start prog. exe nc</td><td></td></tr>
<tr><td>[15] Program select</td><td></td></tr>
<tr><td>33-59 Terminal X57/10 Digital Input</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Changing during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
</table>
</div>

![](../_img/p0662-03.png){width=701px}

<span id="page-663"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
<tr><td>[10]</td><td>Break prog. exe nc</td><td></td></tr>
<tr><td>[11]</td><td>Cont. prog. exe no</td><td></td></tr>
<tr><td>[12]</td><td>Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13]</td><td>Start prog. exe no</td><td></td></tr>
<tr><td>[14]</td><td>Start prog. exe nc</td><td></td></tr>
<tr><td>[15]</td><td>Program select</td><td></td></tr>
</table>
</div>

### 33-60 Terminal X59/1 and X59/2 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Output</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Input</td><td></td></tr>
<tr><td>[1]*</td><td>Output</td><td></td></tr>
</table>
</div>

### 33-61 Terminal X59/1 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Home switch no</td><td></td></tr>
<tr><td>[2]</td><td>Home switch nc</td><td></td></tr>
<tr><td>[3]</td><td>Neg. end switch no</td><td></td></tr>
<tr><td>[4]</td><td>Neg. end switch nc</td><td></td></tr>
<tr><td>[5]</td><td>Posi. end switch no</td><td></td></tr>
<tr><td>[6]</td><td>Posi. end switch nc</td><td></td></tr>
<tr><td>[7]</td><td>Error clear no</td><td></td></tr>
<tr><td>[8]</td><td>Error clear nc</td><td></td></tr>
<tr><td>[9]</td><td>Break prog. exe no</td><td></td></tr>
</table>
</div>

![](../_img/p0663-06.png){width=720px}

<span id="page-664"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[10] Break prog. exe nc</td><td></td><td></td></tr>
<tr><td>[11] Cont. prog. exe no</td><td></td><td></td></tr>
<tr><td>[12] Cont. prog. exe nc</td><td></td><td></td></tr>
<tr><td>[13] Start prog. exe no</td><td></td><td></td></tr>
<tr><td>[14] Start prog. exe nc</td><td></td><td></td></tr>
<tr><td>[15] Program select</td><td></td><td></td></tr>
<tr><td>33-62 Terminal X59/2 Digital Input</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]* No function</td><td></td></tr>
<tr><td>[1] Home switch no</td><td></td></tr>
<tr><td>[2] Home switch nc</td><td></td></tr>
<tr><td>[3] Neg. end switch no</td><td></td></tr>
<tr><td>[4] Neg. end switch nc</td><td></td></tr>
<tr><td>[5] Posi. end switch no</td><td></td></tr>
<tr><td>[6] Posi. end switch nc</td><td></td></tr>
<tr><td>[7] Error clear no</td><td></td></tr>
<tr><td>[8] Error clear nc</td><td></td></tr>
<tr><td>[9] Break prog. exe no</td><td></td></tr>
<tr><td>[10] Break prog. exe nc</td><td></td></tr>
<tr><td>[11] Cont. prog. exe no</td><td></td></tr>
<tr><td>[12] Cont. prog. exe nc</td><td></td></tr>
<tr><td>[13] Start prog. exe no</td><td></td></tr>
<tr><td>[14] Start prog. exe nc</td><td></td></tr>
<tr><td>[15] Program select</td><td></td></tr>
<tr><td>33-63 Terminal X59/1 Digital Output</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-665"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

### 33-64 Terminal X59/2 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

### 33-65 Terminal X59/3 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

### 33-66 Terminal X59/4 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0665-08.png){width=720px}

<span id="page-666"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

### 33-67 Terminal X59/5 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

### 33-68 Terminal X59/6 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Coinversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

<span id="page-667"></span>

### 33-69 Terminal X59/7 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

### 33-70 Terminal X59/8 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Moving no</td><td></td></tr>
<tr><td>[2]</td><td>Moving nc</td><td></td></tr>
<tr><td>[3]</td><td>Error no</td><td></td></tr>
<tr><td>[4]</td><td>Error nc</td><td></td></tr>
<tr><td>[5]</td><td>Brake control no</td><td></td></tr>
<tr><td>[6]</td><td>Brake control nc</td><td></td></tr>
</table>
</div>

## 6.32.5 33-8* Global Parameters

### 33-80 Activated Program Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-1</td><td><strong>Parameter type:</strong></td><td>Range, -1 - 127</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 33-81 Power-up State

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Motor on</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0667-09.png){width=720px}

<span id="page-668"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0] Motor off</td><td></td><td></td></tr>
<tr><td>[1]* Motor on</td><td></td><td></td></tr>
<tr><td>33-82 Drive Status Monitoring</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [1] On</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0] Off</td><td></td><td></td></tr>
<tr><td>[1]* On</td><td></td><td></td></tr>
<tr><td>33-83 Behavior afterError</td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] Coast</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Coast</td><td></td></tr>
<tr><td>[1]</td><td>Coast and brake</td><td></td></tr>
<tr><td>[2]</td><td>Controlled stop</td><td></td></tr>
<tr><td>[3]</td><td>Contr.stop + brake</td><td></td></tr>
<tr><td>[5]</td><td>Only errorhandler</td><td></td></tr>
</table>
</div>

### 33-84 Behavior afterEsc.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Controlled stop</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Controlled stop</td><td></td></tr>
<tr><td>[1]</td><td>Contr. stop + outp=0</td><td></td></tr>
<tr><td>[2]</td><td>Contr. stop + outp=1</td><td></td></tr>
</table>
</div>

### 33-85 MCO Supplied by External 24VDC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0668-06.png){width=701px}

<span id="page-669"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No</td><td></td></tr>
<tr><td>[1]</td><td>Yes</td><td></td></tr>
</table>
</div>

### 33-86 Terminal at Alarm

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Relay 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Relay 1</td><td></td></tr>
<tr><td>[1]</td><td>Relay 2</td><td></td></tr>
<tr><td>[2]</td><td>Terminal 27 digital output</td><td></td></tr>
<tr><td>[3]</td><td>Terminal 29 digital output</td><td></td></tr>
</table>
</div>

### 33-87 Terminal State at Alarm

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do nothing</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do nothing</td><td></td></tr>
<tr><td>[1]</td><td>High</td><td></td></tr>
<tr><td>[2]</td><td>Low</td><td></td></tr>
</table>
</div>

### 33-88 Status Word at Alarm

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

## 6.32.6 33-9* MCO Port Settings

### 33-90 X62 MCO CAN node ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>127</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 127</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 33-91 X62 MCO CAN Baud Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[20] 125 Kbps</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0669-12.png){width=720px}

<span id="page-670"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[16]</td><td>10 Kbps</td><td></td></tr>
<tr><td>[17]</td><td>20 Kbps</td><td></td></tr>
<tr><td>[18]</td><td>50 Kbps</td><td></td></tr>
<tr><td>[19]</td><td>100 Kbps</td><td></td></tr>
<tr><td>[20]*</td><td>125 Kbps</td><td></td></tr>
<tr><td>[21]</td><td>250 Kbps</td><td></td></tr>
<tr><td>[22]</td><td>500 Kbps</td><td></td></tr>
<tr><td>[24]</td><td>1000 Kbps</td><td></td></tr>
</table>
</div>

### 33-94 X60 MCO RS485 Serial Termination

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

### 33-95 X60 MCO RS485 Serial Baud Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[2} 9600 Baud</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>2400 Baud</td><td></td></tr>
<tr><td>[1]</td><td>4800 Baud</td><td></td></tr>
<tr><td>[2]*</td><td>9600 Baud</td><td></td></tr>
<tr><td>[3]</td><td>19200 Baud</td><td></td></tr>
<tr><td>[4]</td><td>38400 Baud</td><td></td></tr>
<tr><td>[5]</td><td>57600 Baud</td><td></td></tr>
<tr><td>[6]</td><td>76800 Baud</td><td></td></tr>
<tr><td>[7]</td><td>115200 Baud</td><td></td></tr>
</table>
</div>

<span id="page-671"></span>
