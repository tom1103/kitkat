# 6.31 32-8* Velocity & Accel.

### 32-80 Maximum Velocity (Encoder)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1500 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 100000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the maximum velocity in RPM during motion control.

### 32-81 Shortest Ramp

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the quick-stop ramp time from the maximum allowed velocity to 0 for motion control.

### 32-82 Ramp Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Linear</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linear</td><td></td></tr>
<tr><td>[1]</td><td>S-ramp const jerk</td><td></td></tr>
<tr><td>[2]</td><td>S-ramp const time</td><td></td></tr>
<tr><td>[4]</td><td>Linear anti-sway</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 and newer.</td></tr>
</table>
</div>

<span id="page-649"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[5]|Linear anti-oscillate|||
|||NOTE:This option is only av<br>version 49.10 and newer.|ailable in FC 302 with IMC software|
|[6]|S-ramp anti-oscillate|||
|||NOTE:This option is only av<br>version 49.10 and newer.|ailable in FC 302 with IMC software|
|32-83 Velocity Re<br>|solution|||
|**Default value:**|100|**Parameter type:**|Range, 1 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>32-84 Default Vel|Uint32<br>ocity|**Change during operation:**|True|
|**Default value:**|50|**Parameter type:**|Range, 1 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>32-85 Default Acc|Uint32<br>eleration|**Change during operation:**|True|
|**Default value:**|50|**Parameter type:**|Range, 1 - 1073741823|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**<br>32-86 Acc. Up for<br>|Uint32<br>Limited Jerk|**Change during operation:**<br>|True<br>|
|**Default value:**|100 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**<br>32-87 Acc. Down|Uint32<br>for Limited Jerk|**Change during operation:**|True|
|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**<br>32-88 Dec. Up for|Uint32<br>Limited Jerk|**Change during operation:**|True|
|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|
|32-89 Dec. Down<br>**Default value:**|for Limited Jerk<br>0 ms|**Parameter type:**|Range, 0 - 1073741823 ms|

<span id="page-650"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>
