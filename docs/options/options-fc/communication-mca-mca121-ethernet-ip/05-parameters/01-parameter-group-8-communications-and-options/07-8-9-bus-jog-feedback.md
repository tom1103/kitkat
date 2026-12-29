# 5.1.7 8-9* Bus Jog/Feedback

8-90 Bus Jog 1 Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 RPM<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Range, 0 - Par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) VLT® AutomationDrive FC 301/FC 302 has not default value._

Enter the jog speed. This is a fixed jog speed activated via the serial port or fieldbus option.

## 8-91 Bus Jog 2 Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
</table>
</div>

<span id="page-81"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102, the default value is 200 RPM._

Enter the jog speed. Activate this fixed jog speed via the serial port or fieldbus option.

## 8-94 Bus Feedback 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

## 8-95 Bus Feedback 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

## 8-96 Bus Feedback 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

## 8-97 Response Error Codes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

<span id="page-82"></span>

This parameter is a 40-bytes buffer that contains the error words.
