# 3 Modbus Data Mapping

## 3.1 Mapping Modbus Coils

A Modbus coil is a single-bit binary data item which can be both read and written. Coils can be mapped to specific bits in a parameter by using the customization feature in MyDrive® Insight.

Only bit-type parameters can be mapped to coils. The source type must be INT, UINT, USINT DINT, UDINT, WORD, or BOOL.

1. In MyDrive® Insight, go to _Customization_ > _Live_ > _MODBUS_ > _Coils_ .

   - To add a single coil, click the _+ Add Item_ icon.

   - To map multiple coils to a single parameter, click the _– Add Multiple Items_ icon.

**Table 33: Coil Mapping Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Column</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Location</td><td>Refers to the coil number. Coils are mapped from address 00000–0FFFF.</td></tr>
<tr><td>Reference type</td><td>• Terminal: Mapping a terminal on an option to a coil.<br>• Parameter: Mapping a specific bit of a parameter to a coil.<br>• Feature: Functions such as store and restore.</td></tr>
<tr><td>Reference</td><td>The name of the mapped parameter, feature, or event.</td></tr>
<tr><td>Source type</td><td>Data type of mapped parameter</td></tr>
<tr><td>Index</td><td>Index pointer for array parameters</td></tr>
<tr><td>Bit number</td><td>Mapped bit number of the selected parameter. 0 refers to the 1st bit.</td></tr>
<tr><td>Permissions</td><td>Setting Read/Write permissions for each coil.</td></tr>
<tr><td>Watchdog</td><td>Watchdog1: Process data timeout watchdog. Timeout time is configured in parameter Process Data Timeout Time (1340). The Watchdog timer is (re)triggered when writing to the mapped coil or register.<br>Watchdog2: Not used</td></tr>
</table>
</div>

## 3.2 Mapping Modbus Holding Registers

A Modbus holding register is a bit binary data item which can be both read and written. Registers can be mapped to a specific parameter by using the customization feature in MyDrive® Insight. The first 19 holding registers are pre-mapped or reserved and cannot be changed. From location 20 onwards, registers can be mapped freely.

IMPORTANT: The parameter mapped to 1 register can only be remapped to another register.

IMPORTANT: A mismatch between the datatype and register type issues a warning of possible data loss.

**Table 34: Modbus Holding Registers**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Location</strong></th><th><strong>Reference type</strong></th><th><strong>Reference (parameter number)</strong></th></tr>
<tr><td>1</td><td>Parameter</td><td>Fieldbus Profile (1301)</td></tr>
<tr><td>2</td><td>Parameter</td><td>Fieldbus Control Word (1335)</td></tr>
<tr><td>3</td><td>Parameter</td><td>Fieldbus Main Reference (1339)</td></tr>
<tr><td>4</td><td>Parameter</td><td>Reserved</td></tr>
</table>
</div>

<span id="page-29"></span>

**Table 34: Modbus Holding Registers -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Location</strong></th><th><strong>Reference type</strong></th><th><strong>Reference (parameter number)</strong></th></tr>
<tr><td>5</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>6</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>7</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>8</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>9</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>10</td><td>Parameter</td><td>Fieldbus Status Word (1307)</td></tr>
<tr><td>11</td><td>Parameter</td><td>Fieldbus Main Actual Value (1308)</td></tr>
<tr><td>12</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>13</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>14</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>15</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>16</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>17</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>18</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>19</td><td>Parameter</td><td>Reserved</td></tr>
<tr><td>20</td><td>...</td><td>...</td></tr>
<tr><td>…</td><td>…</td><td>...</td></tr>
</table>
</div>

1. To map a parameter, go to _Customization_ > _Live_ > _MODBUS_ > _Holding Registers_ in MyDrive® Insight.

   - To add a single register, click the _+ Add Item_ icon.

   - To add multiple registers, click the _– Add Multiple Items_ icon.

**Table 35: Holding Register Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Column</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Location</td><td>Refers to the register number. Coils are mapped from address 40000–4FFFF.</td></tr>
<tr><td>Reference type</td><td>• Terminal: Mapping a terminal on an option to a register.<br>• Parameter: Mapping a parameter to a register.<br>• Constant: Mapping a constant value to a register.<br>• Feature: Mapping a register to a feature, for example, Factory restore.<br>• Event: Mapping events to registers.</td></tr>
<tr><td>Reference</td><td>The name of the mapped parameter, feature, or event. Value for Constant type.</td></tr>
<tr><td>Source type</td><td>Data type of mapped parameter.</td></tr>
<tr><td>Index</td><td>Index pointer for array parameters.</td></tr>
<tr><td>Length</td><td>Number of bytes for string-type parameters.</td></tr>
<tr><td>Register type</td><td>Data type of the mapped parameter. By default, the Customizer selects a regis-ter type that matches the data type of the selected parameter.</td></tr>
<tr><td>Scaling</td><td>Scales the parameter value on the Modbus interface by dividing it by the scaling value entered.</td></tr>
</table>
</div>

<span id="page-30"></span>

**Table 35: Holding Register Settings -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Column</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Unit</td><td>Unit of the mapped parameter</td></tr>
<tr><td>Permissions</td><td>Setting Read/Write permissions for each register.</td></tr>
<tr><td>Watchdog</td><td>Watchdog1: Process data timeout watchdog. Timeout time is configured in pa-rameter Process Data Timeout Time (1340). The Watchdog timer is triggered when writing to the mapped coil or register.<br>Watchdog2: Not used</td></tr>
</table>
</div>

Mapping parameter of the REAL 32-bit datatype results in 2 consecutive register mappings.

**Table 36: Example of a Holding Register Mapping**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Location</strong></th><th><strong>Reference type</strong></th><th><strong>Reference (parameter number)</strong></th><th><strong>Source type</strong></th><th><strong>Register type</strong></th></tr>
<tr><td>20</td><td>Parameter</td><td>Motor Current (9000)</td><td>REAL</td><td>Two Consecutive Floating point</td></tr>
<tr><td>22</td><td>Parameter</td><td>Heat Sink Tempera-ture (2950)</td><td>REAL</td><td>Two Consecutive Floating point</td></tr>
<tr><td>24</td><td>...</td><td>...</td><td>...</td><td>...</td></tr>
</table>
</div>

Events from the device event log can be mapped into holding registers, starting from the most recent event. Each Event results in 6 consecutive register mappings.

**Table 37: Example of an Event Register Mapping**

|**Register**|**Description**|**Format**|
|---|---|---|
|n|Timestamp|Seconds/milliseconds [SS.SSS]<sup>(1)(1)</sup>|
|n+1||Hours/Minutes [HHMM]<sup>(1)</sup>|
|n+2||Month/Day [MMDD]<sup>(1)</sup>|
|n+3||Year [YYYY]<sup>(1)</sup>|
|n+4|Event type|MSB: 0 = Inactive event.<br>MSB: 1 = Active event.<br>LSB: 010 = Info.|
|||LSB: 011 = Warning.<br>LSB: 100 = Fault.|
|n+5|Event code|See the relevant application guide.|
|_1) Readable in hexadecimal format_|||

2. To map a feature, go to _Customization_ > _Live_ > _MODBUS_ > _Holding Registers_ and click Add (+) in live mode.

It is also possible to map features to registers in MyDrive® Insight.

![](_img/p0030-11.png){width=701px}

<span id="page-31"></span>

**Table 38: Example of a Feature Register Mapping**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Location</strong></th><th><strong>Reference type</strong></th><th><strong>Reference (feature)</strong></th><th><strong>Source type</strong></th><th><strong>Register type</strong></th></tr>
<tr><td>20</td><td>Feature</td><td>Device Reset Opera-tions</td><td>UINT</td><td>Single Unsigned</td></tr>
</table>
</div>

## 3.3 Mapping Modbus Input Registers

A Modbus input register is a 16-bit read-only value.

Input registers can be mapped to specific parameters by using the customization feature in MyDrive® Insight.

1. In MyDrive® Insight, go to _Customization_ > _Live_ > _MODBUS_ > _Coils_ .

   - To add a single register, click the _+ Add Item_ icon.

   - To add multiple registers, click the _– Add Multiple Items_ icon.

**Table 39: Coil Mapping Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Column</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Location</td><td>Refers to the coil number. Coils are mapped from address 30000–39999.</td></tr>
<tr><td>Reference type</td><td>• Parameter: Mapping a register to a parameter.<br>• Constant: Mapping a register to a constant value.<br>• Event: Mapping events to registers.</td></tr>
<tr><td>Reference</td><td>The name of the mapped parameter, feature, or event. Value for Constant type.</td></tr>
<tr><td>Source type</td><td>Data type of mapped parameter</td></tr>
<tr><td>Index</td><td>Index pointer for array parameters.</td></tr>
<tr><td>Length</td><td>Length as number of bytes for string-type parameters.</td></tr>
<tr><td>Register type</td><td>Data type of the mapped parameter.<br>By default, the Customizer selects a register type that matches the data type of the se-lected parameter.</td></tr>
<tr><td>Scaling</td><td>Scales the parameter value on the Modbus interface by dividing it by the scaling value en-tered.</td></tr>
<tr><td>Unit</td><td>Unit of the mapped parameter.</td></tr>
</table>
</div>

## 3.4 Setting Permissions

Permissions can be set either in the _Permissions_ column in the mapping view, or in the _Permissions_ view in MyDrive® Insight.

1. In MyDrive® Insight, go to _Customization_ > _Live_ > _MODBUS_ > _Permissions_ .

2. Set the Read/Write permission for coils and registers:

   - By using the _Permissions_ column in the mapping view.

   - By using the _Permissions_ view in MyDrive® Insight.

IMPORTANT: Individual settings for each coil or register overwrite the default selection ALL. If the permission is not set for a specific coil, or register, the selection ALL is predominant.

<span id="page-32"></span>

## 3.5 Saving Modbus Configuration to a Device

After the Modbus mapping is finalized, the configuration can be saved as a new project or added to an existing MyDrive® Insight project.

1. To save a configuration, click the _Save_ icon.

2. To deploy a configuration directly into a device, click the _Download_ icon to create and save an export package (*.vpkg).

3. After exporting the configuration, update and power cycle the device with the exported software package.

**Table 40: Example of an Export Package**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Package name<br>(Default: Fully Qualified Domain Name)</td><td>###</td></tr>
<tr><td>Package version<br>(Default: 1.0.0)</td><td>###</td></tr>
</table>
</div>

<span id="page-33"></span>
