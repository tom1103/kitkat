# Group 5.1 Application Status

### P 5.1.1 Motor Ctrl. Status Word

Shows the motor control status word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1714</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 36: Motor Ctrl. Status Word Bit Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready</td></tr>
<tr><td>1</td><td>Run</td></tr>
<tr><td>2</td><td>Reverse</td></tr>
<tr><td>3</td><td>Fault</td></tr>
<tr><td>4</td><td>Reserved</td></tr>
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

**Table 37: Motor Ctrl. Ready Status Word bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Run Enable high.</td></tr>
<tr><td>1</td><td>No fault active.</td></tr>
<tr><td>2</td><td>DC-link precharging done.</td></tr>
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

<span id="page-139"></span>

### P 5.1.3 Motor Regulator Status Word

Shows the current state of the motor regulator status word. The status word indicates if a limit controller is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1715</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 38: Motor Regulator Status Word bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Current limit control active (motoring side).</td></tr>
<tr><td>1</td><td>Current limit control active (generator side).</td></tr>
<tr><td>2</td><td>Torque limit control active (motoring side).</td></tr>
<tr><td>3</td><td>Torque limit control active (generator side).</td></tr>
<tr><td>4</td><td>Overvoltage control active.</td></tr>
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

**Table 39: Fault Status Word 1 bit descriptions**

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
</table>
</div>

<span id="page-140"></span>

**Table 39: Fault Status Word 1 bit descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Event number</strong></th></tr>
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
<tr><td><strong>Data Type:</strong></td><td>DWORD</td><td><strong>Access Type:</strong></td><td>–</td></tr>
</table>
</div>

**Table 40: Warning Status Word 1 bit descriptions**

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

<span id="page-141"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1608</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 41: Application Status Word bit descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit = False</strong></th><th><strong>Bit = True</strong></th></tr>
<tr><td>0</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>1</td><td>Inching not Active</td><td>Inching Active</td></tr>
<tr><td>2</td><td>Process Control not Active</td><td>Process Control Active</td></tr>
<tr><td>3</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>4</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>5</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>6</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>7</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>8</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>9</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>10</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>11</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>13</td><td>Normal Reference</td><td>Freeze Reference</td></tr>
<tr><td>14</td><td>Normal Reference</td><td>Reverse Reference</td></tr>
<tr><td>15</td><td>Speed Within Limits</td><td>Speed Limit Active</td></tr>
</table>
</div>

### P 5.1.32 Logic State

Shows the current active state in Logic.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21094</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No State</td><td>No state active.</td></tr>
<tr><td>1</td><td>State 1</td><td>State 1 active.</td></tr>
<tr><td>2</td><td>State 2</td><td>State 2 active.</td></tr>
<tr><td>3</td><td>State 3</td><td>State 3 active.</td></tr>
<tr><td>4</td><td>State 4</td><td>State 4 active.</td></tr>
<tr><td>5</td><td>State 5</td><td>State 5 active.</td></tr>
</table>
</div>

<span id="page-142"></span>

### P 5.1.33 Logic Time In Current State

Shows the time that the current state in Logic has been active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 36000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21095</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
