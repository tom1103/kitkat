# 8.7.2 Group 5.1 Application Status

### P 5.1.1 Motor Ctrl. Status Word

Shows the motor control status word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1714</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 92: Motor Ctrl. Status Word bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready</td></tr>
<tr><td>1</td><td>Run</td></tr>
<tr><td>2</td><td>Reverse</td></tr>
<tr><td>3</td><td>Fault</td></tr>
<tr><td>4</td><td>Reserved</td></tr>
</table>
</div>

<span id="page-180"></span>

**Table 92: Motor Ctrl. Status Word bit descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>5</td><td>At reference</td></tr>
<tr><td>6</td><td>Zero speed</td></tr>
<tr><td>7</td><td>Protection mode active</td></tr>
</table>
</div>

### P 5.1.2 Motor Ctrl. Ready Status Word

Shows the motor control ready status word. All status bits must be true before the drive is ready.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1716</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 93: Motor Ctrl. Ready Status Word bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Run Enable high.</td></tr>
<tr><td>1</td><td>No fault active.</td></tr>
<tr><td>2</td><td>DC-link pre-charging done.</td></tr>
<tr><td>3</td><td>DC Voltage within limits.</td></tr>
<tr><td>4</td><td>Power manager initialized.</td></tr>
<tr><td>5</td><td>Brake test not running.</td></tr>
<tr><td>6</td><td>System software is not blocking start.</td></tr>
<tr><td>7</td><td>Grid voltage within limits.</td></tr>
<tr><td>8</td><td>Temperature within limits.</td></tr>
<tr><td>9</td><td>Valid motor data.</td></tr>
<tr><td>10</td><td>Valid control configuration.</td></tr>
</table>
</div>

### P 5.1.3 Motor Regulator Status Word

Shows the current state of the motor regulator status word. The status word indicates if a limit controller is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1715</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 94: Motor Regulator Status Word bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Current limit control active (motoring side).</td></tr>
<tr><td>1</td><td>Current limit control active (generator side).</td></tr>
<tr><td>2</td><td>Torque limit control active (motoring side).</td></tr>
<tr><td>3</td><td>Torque limit control active (generator side).</td></tr>
<tr><td>4</td><td>Overvoltage control active.</td></tr>
</table>
</div>

<span id="page-181"></span>

**Table 94: Motor Regulator Status Word bit descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>5</td><td>Undervoltage control active.</td></tr>
<tr><td>6</td><td>Power limit control active (motoring side).</td></tr>
<tr><td>7</td><td>Power limit control active (generator side).</td></tr>
<tr><td>8</td><td>Speed limit control active.</td></tr>
<tr><td>9</td><td>AC-brake control active.</td></tr>
</table>
</div>

### P 5.1.5 Fault Status Word 1

Shows the fault status word 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6203</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DWORD</td><td><strong>Access Type:</strong></td><td>–</td></tr>
</table>
</div>

**Table 95: Fault Status Word 1 bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Event number</strong></th></tr>
<tr><td>0</td><td>Overcurrent</td><td>4384, 4373, 5170, 4368, 4369, 4375, 4377, 4380, 4097</td></tr>
<tr><td>1</td><td>Overvoltage</td><td>4164, 4162, 4144 4145</td></tr>
<tr><td>2</td><td>Undervoltage</td><td>4165, 4146</td></tr>
<tr><td>3</td><td>Unit temperature high</td><td>4117, 4118, 4119</td></tr>
<tr><td>4</td><td>Unit temperature low</td><td>4116</td></tr>
<tr><td>5</td><td>Control board overtemperature</td><td>4121, 4122, 4123, 4120</td></tr>
<tr><td>6</td><td>Input phase</td><td>4160, 4163</td></tr>
<tr><td>7</td><td>Output phase</td><td>4175, 4176</td></tr>
<tr><td>8</td><td>Ground fault</td><td>4379, 4352, 4353, 4354, 4355</td></tr>
<tr><td>9</td><td>Fan failure</td><td>4128, 4129, 4133, 4130</td></tr>
<tr><td>10</td><td>Fieldbus communication</td><td>5162, 4256, 4257, 4258, 4260, 4261, 4263, 4265,<br>4266 ,4267, 4268, 4269, 4280, 4281, 4270, 4271, 4272, 4273, 4282, 4274, 4275, 4276, 4277, 4283, 4278, 4279</td></tr>
<tr><td>11</td><td>HMI connection</td><td>5141, 5142</td></tr>
<tr><td>12</td><td>Feedback connection</td><td>4418</td></tr>
<tr><td>13</td><td>Thermistor input</td><td>5157</td></tr>
<tr><td>14</td><td>Auxiliary device (temperature)</td><td>4200, 4201, 4203, 4202</td></tr>
<tr><td>15</td><td>External temperature measurement</td><td>5132, 5133, 5134, 5135, 5136, 5137, 5158</td></tr>
</table>
</div>

### P 5.1.8 Warning Status Word 1

Shows the warning status word 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6205</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0181-11.png){width=720px}

<span id="page-182"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>DWORD</td><td><strong>Access Type:</strong></td><td>–</td></tr>
</table>
</div>

**Table 96: Warning Status Word 1 bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Event number</strong></th></tr>
<tr><td>0</td><td>Overcurrent</td><td>4384, 4373, 5170, 4368, 4369, 4375, 4377, 4380, 4097</td></tr>
<tr><td>1</td><td>Overvoltage</td><td>4164, 4162, 4144 4145</td></tr>
<tr><td>2</td><td>Undervoltage</td><td>4165, 4146</td></tr>
<tr><td>3</td><td>Unit temperature high</td><td>4117, 4118, 4119</td></tr>
<tr><td>4</td><td>Unit temperature low</td><td>4116</td></tr>
<tr><td>5</td><td>Control board overtemperature</td><td>4121, 4122, 4123, 4120</td></tr>
<tr><td>6</td><td>Input phase</td><td>4160, 4163</td></tr>
<tr><td>7</td><td>Output phase</td><td>4175, 4176</td></tr>
<tr><td>8</td><td>Ground fault</td><td>4379, 4352, 4353, 4354, 4355</td></tr>
<tr><td>9</td><td>Fan failure</td><td>4128, 4129, 4133, 4130</td></tr>
<tr><td>10</td><td>Fieldbus communication</td><td>5162, 4256, 4257, 4258, 4260, 4261, 4263, 4265,<br>4266 ,4267, 4268, 4269, 4280, 4281, 4270, 4271, 4272, 4273, 4282, 4274, 4275, 4276, 4277, 4283, 4278, 4279</td></tr>
<tr><td>11</td><td>HMI connection</td><td>5141, 5142</td></tr>
<tr><td>12</td><td>Feedback connection</td><td>4418</td></tr>
<tr><td>13</td><td>Thermistor input</td><td>5157</td></tr>
<tr><td>14</td><td>Auxiliary device (temperature)</td><td>4200, 4201, 4203, 4202</td></tr>
<tr><td>15</td><td>External temperature measurement</td><td>5132, 5133, 5134, 5135, 5136, 5137, 5158</td></tr>
</table>
</div>

### P 5.1.13 Application Status Word

Shows the application-specific status word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1608</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 97: Application Status Word bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = False</strong></th><th><strong>Bit = True</strong></th></tr>
<tr><td>0</td><td>Local Control</td><td>Remote Control</td></tr>
<tr><td>1</td><td>Jogging not Active</td><td>Jogging Active</td></tr>
<tr><td>2</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>3</td><td>-</td><td>Start Interlock</td></tr>
<tr><td>4</td><td>STO Not Active</td><td>STO Active</td></tr>
<tr><td>5</td><td>No Warning</td><td>Warning Active</td></tr>
<tr><td>6</td><td>No Fault</td><td>Fault Active</td></tr>
<tr><td>7</td><td>No Homing Attained</td><td>Homing Attained</td></tr>
</table>
</div>

<span id="page-183"></span>

**Table 97: Application Status Word bit descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = False</strong></th><th><strong>Bit = True</strong></th></tr>
<tr><td>8</td><td>Not In Sync with Master</td><td>In Sync with Master</td></tr>
<tr><td>9</td><td>Position Error Present</td><td>No Position Error</td></tr>
<tr><td>10</td><td>No Target Reached for Position/Superimposed</td><td>Target Reached for Position/Superimposed</td></tr>
<tr><td>11</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>13</td><td>Normal Reference</td><td>Freeze Reference</td></tr>
<tr><td>14</td><td>Normal Reference</td><td>Reverse Reference</td></tr>
<tr><td>15</td><td>Speed Within Limits</td><td>Speed Limit Active</td></tr>
</table>
</div>

### P 5.1.22 Motion Error Function Block Instance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1170</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.1.23 Motion Error Information

Shows the specific error information which was raised by a function block.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1171</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No motion error</td><td></td></tr>
<tr><td>1</td><td>No communication</td><td></td></tr>
<tr><td>2</td><td>Fault active; Please reset</td><td></td></tr>
<tr><td>3</td><td>Timeout Op mode change</td><td></td></tr>
<tr><td>4</td><td>Internal error</td><td></td></tr>
<tr><td>5</td><td>Command rejected</td><td></td></tr>
<tr><td>6</td><td>Drive not started</td><td></td></tr>
<tr><td>7</td><td>In stopping state</td><td></td></tr>
<tr><td>8</td><td>In homing state</td><td></td></tr>
<tr><td>9</td><td>Unknown drive state</td><td></td></tr>
<tr><td>10</td><td>Executing non-abortable command</td><td></td></tr>
<tr><td>11</td><td>Parameter out of range</td><td></td></tr>
<tr><td>12</td><td>Local Control Active</td><td></td></tr>
<tr><td>13</td><td>Invalid enumeration value</td><td></td></tr>
<tr><td>14</td><td>Internal homing error</td><td></td></tr>
</table>
</div>

<span id="page-184"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>15</td><td>Home mode not allowed in stopped</td><td></td></tr>
<tr><td>16</td><td>Invalid Home Mode</td><td></td></tr>
<tr><td>17</td><td>Homing error, ending in standstill</td><td></td></tr>
<tr><td>18</td><td>Homing error, not in standstill</td><td></td></tr>
<tr><td>19</td><td>Drive is not homed</td><td></td></tr>
<tr><td>20</td><td>Executing continuous motion</td><td></td></tr>
<tr><td>21</td><td>Executing discrete motion</td><td></td></tr>
<tr><td>22</td><td>Executing synchronized motion</td><td></td></tr>
<tr><td>23</td><td>Invalid Superimposed Mode</td><td></td></tr>
<tr><td>24</td><td>Superimposed error</td><td></td></tr>
<tr><td>25</td><td>Touchprobe timeout</td><td></td></tr>
<tr><td>26</td><td>Not at zero speed</td><td></td></tr>
<tr><td>256</td><td>Too many buffered commands</td><td></td></tr>
<tr><td>512</td><td>Continuous update not applicable for buffered command</td><td></td></tr>
</table>
</div>

### P 5.1.34 Estimated Motor Temperature

Shows the calculated motor temperature based on the thermal model. This value is an estimate and depends on the correct configuration of the motor parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-60 — 250)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1014</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>
