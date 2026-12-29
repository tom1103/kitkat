# 6.7.9 5-9* Bus-controlled

NOTE: The following parameters are only available in FC 302.

This parameter group contains parameters for selecting digital and relay outputs via a fieldbus setting.

## 5-90 Digital & Relay Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0xFFFFFFFF</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter holds the state of the digital outputs and relays that is controlled by bus. A logical 1 indicates that the output is high or active. A logical 0 indicates that the output is low or inactive.

**Table 38: Bus-controlled Digital Outputs and Relays**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Output/Relay</strong></th></tr>
<tr><td>0</td><td>Digital output terminal 27</td></tr>
<tr><td>1</td><td>Digital output terminal 29</td></tr>
<tr><td>2</td><td>Digital output terminal X30/6</td></tr>
<tr><td>3</td><td>Digital output terminal X30/7</td></tr>
<tr><td>4</td><td>Relay 1 output terminal</td></tr>
<tr><td>5</td><td>Relay 2 output terminal</td></tr>
<tr><td>6</td><td>Option B relay 1 output terminal</td></tr>
<tr><td>7</td><td>Option B relay 2 output terminal</td></tr>
<tr><td>8</td><td>Option B relay 3 output terminal</td></tr>
<tr><td>9-15</td><td>Reserved for future terminals</td></tr>
<tr><td>16</td><td>Option C relay 1 output terminal</td></tr>
<tr><td>17</td><td>Option C relay 2 output terminal</td></tr>
<tr><td>18</td><td>Option C relay 3 output terminal</td></tr>
<tr><td>19</td><td>Option C relay 4 output terminal</td></tr>
<tr><td>20</td><td>Option C relay 5 output terminal</td></tr>
<tr><td>21</td><td>Option C relay 6 output terminal</td></tr>
<tr><td>22</td><td>Option C relay 7 output terminal</td></tr>
</table>
</div>

<span id="page-270"></span>

**Table 38: Bus-controlled Digital Outputs and Relays -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Output/Relay</strong></th></tr>
<tr><td>23</td><td>Option C relay 8 output terminal</td></tr>
<tr><td>21–31</td><td>Reserved for future terminals</td></tr>
</table>
</div>

## 5-93 Pulse Out #27 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 27 when the terminal is configured as [45] Bus Controlled in parameter 5-60 Terminal 27 Pulse Output Variable.

## 5-94 Pulse Out #27 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 27 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-60 Terminal 27 Pulse Output Variable and a timeout is detected.

## 5-95 Pulse Out #29 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 29 when the terminal is configured as [45] Bus Controlled in parameter 5-63 Terminal 29 Pulse Output Variable.

## 5-96 Pulse Out #29 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 29 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-63 Terminal 29 Pulse Output Variable and a timeout is detected.

## 5-97 Pulse Out #30/6 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-271"></span>

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [45] Bus ctrl. in parameter 5-66 Terminal X30/6 Pulse Output Variable.

## 5-98 Pulse Out #30/6 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Changing during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-66 Terminal X30/6 Pulse Output Variable and a timeout is detected.
