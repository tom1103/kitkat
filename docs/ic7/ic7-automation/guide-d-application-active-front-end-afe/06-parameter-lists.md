# 6 Parameter Lists

## 6.1 How to Read Parameter Lists

The following chapters contain tables presenting the basic attributes of each parameter available in the application software. Each chapter represents a single subgroup within the menu structure.

The tables have the following format:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.2.3.4.5</td><td>Parameter Name</td><td>1234</td><td>-10.0<sup>[1]</sup></td><td>10.0<sup>[1]</sup></td><td>0.0</td><td>Hz</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>6.7.8</td><td>Array Parameter Name</td><td>5678</td><td>0</td><td>5</td><td>[1,2]</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

[1]: Value depends on the power unit specification.

- Index: shows the location of the parameter within the menu structure.

- Name: shows the parameter name.

- Num: shows the parameter number.

- Min: shows the minimum value that the parameter can have. For arrays, the single given value applies to all array elements.

- Max: shows the maximum value that the parameter can have. For arrays, the single given value applies to all array elements.

- Default: shows the value that the parameter has with factory default settings. For arrays, each element value is shown comma-separated within square brackets.

- Unit: shows the unit symbol of the parameter. Nothing is shown if the parameter is unitless.

- Reso: shows the resolution or display/edit precision of the parameter.

- Handling Type: shows whether the converter handles the parameter as a constantly changing process value or an infrequently changed config(uration) value. Use this field as a guide for evaluating how often to write to parameters when creating custom fieldbus configurations.

- Data type: shows the IEC 61131 elementary data type of the parameter.

- Possible references within any field signify special conditions that are explained after the table.

### 6.1.1 Understanding Data Types

The following is an overview of the data types used in the iC7 application software. They are IEC 61131 elementary data types.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data type</strong></th><th><strong>Description</strong></th><th><strong>Size (Bits)</strong></th><th><strong>Range</strong></th></tr>
<tr><td>BOOL</td><td>Boolean</td><td>1</td><td>0…1</td></tr>
<tr><td>INT</td><td>Integer</td><td>16</td><td>-32,768...32,767</td></tr>
<tr><td>DINT</td><td>Double Integer</td><td>32</td><td>-2,147,483,648 up to 2,147,483,647</td></tr>
<tr><td>USINT</td><td>Unsigned short integer</td><td>8</td><td>0 up to 255</td></tr>
<tr><td>UINT</td><td>Unsigned integer</td><td>16</td><td>0 up to 65,535</td></tr>
<tr><td>UDINT</td><td>Unsigned double integer</td><td>32</td><td>0 up to 4,294,967,295</td></tr>
</table>
</div>

<span id="page-55"></span>

![](_img/p0055-02.png){width=92px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data type</strong></th><th><strong>Description</strong></th><th><strong>Size (Bits)</strong></th><th><strong>Range</strong></th></tr>
<tr><td>REAL</td><td>Real numbers</td><td>32</td><td>-3.402823466 E+38 (approximately 7 digits) up to -1.175494351E-38 (approximately 7 digits) and +1.175494351 E-38 (approximately7 digits) up to +3.402823466 E+38 (approximately 7 digits)</td></tr>
<tr><td>WORD</td><td>Bit string of length 16</td><td>16</td><td>0...65,535 (16#00...16#FFFF)</td></tr>
<tr><td>STRING</td><td>Sequence of characters</td><td>N/A</td><td>1 Byte per character</td></tr>
<tr><td>ULINT</td><td>Unsigned long integer</td><td>64</td><td>0--18446744073709551615</td></tr>
<tr><td>DATE_AND_TIME</td><td>Date and time information</td><td>64</td><td>N/A</td></tr>
</table>
</div>

## 6.2 Monitoring

### 6.2.1 Basic Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.1.1</td><td>Grid Voltage</td><td>9040</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.1.2</td><td>Grid Frequency</td><td>9041</td><td>-3.4e+38</td><td>3.4e+38</td><td>0.0</td><td>Hz</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.1.3</td><td>DC-link Voltage</td><td>9044</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.1.4</td><td>Application Status Word 1</td><td>6201</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.1.5</td><td>Application Status Word 2</td><td>6202</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.1.6</td><td>Fault Status Word 1</td><td>6203</td><td>0x0</td><td>0xffffffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>DWORD</td></tr>
<tr><td>1.1.7</td><td>Fault Status Word 2</td><td>6204</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.1.8</td><td>Warning Status Word 1</td><td>6205</td><td>0x0</td><td>0xffffffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>DWORD</td></tr>
<tr><td>1.1.9</td><td>Warning Status Word 2</td><td>6206</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.1.10</td><td>Last Fault Number</td><td>1610</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>1.1.11</td><td>Last Warning Number</td><td>1609</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>1.1.12</td><td>Grid Control Status Word</td><td>6540</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.1.13</td><td>Grid Control Ready Status Word</td><td>5096</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.1.14</td><td>Application Ready Status Word</td><td>6525</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
</table>
</div>

### 6.2.2 Control Mode and Reference Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.2.1</td><td>Reactive Current Ref. Act.</td><td>2875</td><td>-3.4e+38</td><td>3.4e+38</td><td>0.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.2.2</td><td>DC-link Voltage Ref. % Actual</td><td>6543</td><td>0.0</td><td>1000.0</td><td>105.0</td><td>%</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.3 Limit Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.3.1</td><td>Current Limit (Actl.)</td><td>2882</td><td>0.0</td><td>1000.0</td><td>300.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

<span id="page-56"></span>

![](_img/p0056-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.3.2</td><td>Neg. Active Current Limit (Actl.)</td><td>2878</td><td>-1000.0</td><td>0.0</td><td>-300.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.3.3</td><td>Pos. Active Current Limit (Actl.)</td><td>2880</td><td>0.0</td><td>1000.0</td><td>300.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.3.4</td><td>Neg. Active Power Limit (Actl.)</td><td>2879</td><td>-1000.0</td><td>0.0</td><td>-300.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.3.5</td><td>Pos. Active Power Limit (Actl.)</td><td>2881</td><td>0.0</td><td>1000.0</td><td>300.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.4 Start and Stop Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.4.1</td><td>Pre-Charge Active</td><td>6561</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Process</td><td>INT</td></tr>
<tr><td>1.4.2</td><td>Pre-Charge Ready</td><td>6562</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Process</td><td>INT</td></tr>
<tr><td>1.4.3</td><td>MCB Close Active</td><td>171</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Process</td><td>INT</td></tr>
<tr><td>1.4.4</td><td>MCB Feedback</td><td>172</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Process</td><td>INT</td></tr>
</table>
</div>

### 6.2.5 Control Place Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.5.1</td><td>Active Control Place</td><td>113</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>1.5.2</td><td>FB Forcing Requested</td><td>116</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Process</td><td>BOOL</td></tr>
<tr><td>1.5.3</td><td>I/O Forcing Requested</td><td>117</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Process</td><td>BOOL</td></tr>
<tr><td>1.5.4</td><td>Local Control Forcing Requested</td><td>124</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Process</td><td>BOOL</td></tr>
</table>
</div>

### 6.2.6

### Converter Output Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.6.1</td><td>Converter Output Current</td><td>9000</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>A</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.6.2</td><td>Converter Output Current %</td><td>9001</td><td>0.0</td><td>200.0</td><td>0.0</td><td>%</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.6.3</td><td>Converter Output Voltage</td><td>9005</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.7 Grid Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.7.1</td><td>Grid Frequency</td><td>9041</td><td>-3.4e+38</td><td>3.4e+38</td><td>0.0</td><td>Hz</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.2</td><td>Grid Voltage</td><td>9040</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.3</td><td>Grid Voltage Imbalance</td><td>9047</td><td>0.0</td><td>100.0</td><td>0.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.4</td><td>Grid Current</td><td>9060</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>A</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.5</td><td>Grid Current %</td><td>9061</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.6</td><td>Grid Active Current %</td><td>9062</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>%</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.7</td><td>Grid Reactive Current %</td><td>9063</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

<span id="page-57"></span>

![](_img/p0057-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.7.8</td><td>Grid Active Power</td><td>9064</td><td>-3.4e+38</td><td>3.4e+38</td><td>0.0</td><td>kW</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.9</td><td>Grid Active Power %</td><td>9065</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.10</td><td>Grid Reactive Power %</td><td>9052</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>%</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.11</td><td>L1-L2 Line Voltage (RMS)</td><td>9048</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.12</td><td>L2-L3 Line Voltage (RMS)</td><td>9049</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.7.13</td><td>L3-L1 Line Voltage (RMS)</td><td>9050</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.8 DC-Link Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.8.1</td><td>DC-link Voltage</td><td>9044</td><td>0.0</td><td>3.4e+38</td><td>0.0</td><td>V</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.8.2</td><td>DC-link Voltage %</td><td>6542</td><td>0.0</td><td>5000.0</td><td>0.0</td><td>%</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.9 Converter Control Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.9.1</td><td>Actual Switching Frequency</td><td>2923</td><td>0.0</td><td>16000.0</td><td>0.0</td><td>Hz</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.9.2</td><td>Modulation Index</td><td>5101</td><td>0.0</td><td>2.0</td><td>0.0</td><td></td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.9.3</td><td>Control Unit Temperature</td><td>2952</td><td>-50.0</td><td>200.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.10 Protection Monitoring 6.2.10.1 Measured Temp. Protection Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.10.1.1</td><td>Protection 1 Temp.</td><td>5200</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.2</td><td>Protection 2 Temp.</td><td>5201</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.3</td><td>Protection 3 Temp.</td><td>5202</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.4</td><td>Protection 4 Temp.</td><td>5203</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.5</td><td>Protection 5 Temp.</td><td>5204</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.6</td><td>Protection 6 Temp.</td><td>5205</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.7</td><td>Protection 7 Temp.</td><td>5273</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.8</td><td>Protection 8 Temp.</td><td>5274</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.9</td><td>Protection 9 Temp.</td><td>5275</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.10.1.10</td><td>Protection 10 Temp.</td><td>5276</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.11 Power Unit Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.11.1</td><td>Power Capacity</td><td>2836</td><td>0.0</td><td>100.0</td><td>100.0</td><td>%</td><td>1</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.11.2</td><td>Unit Nominal Voltage</td><td>2830</td><td>0.0</td><td>3.4e+38</td><td>400.0</td><td>V</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-58"></span>

![](_img/p0058-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.11.3</td><td>Unit Nominal Current</td><td>2831</td><td>0.0</td><td>3.4e+38</td><td>23.0</td><td>A</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>1.11.4</td><td>Heat Sink Temperature</td><td>2950</td><td>-50.0</td><td>200.0</td><td>0.0</td><td>°C</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.11.5</td><td>Active Power Unit Mask</td><td>249</td><td>0x0</td><td>0xffffffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>DWORD</td></tr>
</table>
</div>

### 6.2.12 Cooling Fan Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.12.1</td><td>Main Fan Speed</td><td>2931</td><td>0</td><td>32767</td><td>0</td><td>RPM</td><td>1</td><td>Process</td><td>INT</td></tr>
<tr><td>1.12.2</td><td>Internal Fan Speed</td><td>2926</td><td>0</td><td>32767</td><td>0</td><td>RPM</td><td>1</td><td>Process</td><td>INT</td></tr>
</table>
</div>

### 6.2.13 Fieldbus Process Data Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.13.1</td><td>Fieldbus Control Word</td><td>1335</td><td>0x0</td><td>0xffff</td><td>0x4</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.13.2</td><td>FB Status Word</td><td>1307</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>1.13.3</td><td>FB DC-link Voltage Ref.</td><td>6533</td><td>100.0</td><td>150.0</td><td>105.0</td><td>%</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

### 6.2.14 Logic Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1.14.1</td><td>Logic DC-link Voltage Reference</td><td>21115</td><td>100</td><td>150</td><td>105</td><td>%</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>1.14.2</td><td>Logic State</td><td>21094</td><td>-</td><td>-</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>1.14.3</td><td>Logic Time in Current State</td><td>21095</td><td>0</td><td>360000 00</td><td>0</td><td>s</td><td>1 s</td><td>Process</td><td>UINT</td></tr>
<tr><td>1.14.4</td><td>Logic Running Mode</td><td>21091</td><td>0</td><td>2</td><td>0</td><td>-</td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

### 6.2.15 I/O and Relay Status

This group appears only if an I/O and Relay Option OC7C1 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

Refer to 6.6.1.1 I/O and Relay Status for the content of this menu.

### 6.2.16 Temperature Measurement Status

This group appears only if a Temperature Measurement Option OC7T0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

Refer to 6.6.2.1 Temperature Measurement Status for the content of this menu.

<span id="page-59"></span>

![](_img/p0059-02.png){width=92px}

### 6.2.17 Voltage Measurement Status

This group appears only if a Voltage Measurement Option OC7V0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

Refer to 6.6.3.1 Voltage Measurement Status for the content of this menu.

## 6.3 Parameters

### 6.3.1 Basic Parameters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.1.1</td><td>Grid Nominal Frequency</td><td>6536</td><td>0.0</td><td>2000.0</td><td>50.0</td><td>Hz</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.1.2</td><td>Grid Nominal Voltage</td><td>6537</td><td>-3.4e+38</td><td>3.4e+38</td><td>690.0</td><td>V</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.1.3</td><td>Grid Nominal Current</td><td>6538</td><td>-3.4e+38</td><td>3.4e+38</td><td>416.0</td><td>A</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.1.4</td><td>Grid Voltage Feedback Source</td><td>6539</td><td>0</td><td>2</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.1.5</td><td>Filter Voltage Feedback Source</td><td>6541</td><td>0</td><td>2</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.1.6</td><td>Unit Voltage Class</td><td>2832</td><td>1</td><td>4</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.1.7</td><td>Overload Mode</td><td>2833</td><td>0</td><td>3</td><td>2</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.1.8</td><td>Current/Power Positive Direction</td><td>2947</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.1.9</td><td>Paralleling Sync. Mode</td><td>9654</td><td>0</td><td>2</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

### 6.3.2 Control Mode and References 6.3.2.1 Grid Current Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.2.1.1</td><td>Reactive Current Ref.</td><td>233</td><td>-300.0</td><td>300.0</td><td>0.0</td><td>%</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.3.2.2 DC-link Voltage Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.2.2.1</td><td>DC-link Voltage Ref. Source</td><td>2916</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.2.2.2</td><td>DC-link Voltage Ref.</td><td>2910</td><td>100.0</td><td>150.0</td><td>105.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.2.2.3</td><td>DC-link Voltage Droop Gain</td><td>2912</td><td>0.0</td><td>100.0</td><td>0.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.2.2.4</td><td>DC-link Voltage Ref. Filter Tc</td><td>2894</td><td>0.0</td><td>1.0</td><td>0.05</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.2.2.5</td><td>DC-link Voltage Ref. Float Filter Tc</td><td>2895</td><td>0.0</td><td>1.0</td><td>0.05</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.2.2.6</td><td>DC-link Voltage Ref. Mode</td><td>2888</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

<span id="page-60"></span>

![](_img/p0060-02.png){width=92px}

### 6.3.3 Limits

#### 6.3.3.1 Grid Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.3.1.1</td><td>Neg. Active Current Limit</td><td>2855</td><td>-1000.0</td><td>0.0</td><td>-300.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.3.1.2</td><td>Pos. Active Current Limit</td><td>2858</td><td>0.0</td><td>1000.0</td><td>300.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.3.3.2 Grid Power Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.3.2.1</td><td>Neg. Active Power Limit</td><td>2862</td><td>-1000.0</td><td>0.0</td><td>-300.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.3.2.2</td><td>Pos. Active Power Limit</td><td>2865</td><td>0.0</td><td>1000.0</td><td>300.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

### 6.3.4 Digital and Analog Inputs 6.3.4.1 Digital Inputs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.4.1.1</td><td>Run Enable Input</td><td>103</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.2</td><td>External Event 1 Input</td><td>4557</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.3</td><td>External Event 2 Input</td><td>4560</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.4</td><td>Cooling Monitor Input</td><td>2400</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.5</td><td>Force I/O Control Input</td><td>4513</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.6</td><td>Force FB Control Input</td><td>4511</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.7</td><td>I/O Start Input</td><td>200</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.8</td><td>I/O Stop Input</td><td>201</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.9</td><td>I/O Reset Input</td><td>203</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.10</td><td>Switch On Enable Input</td><td>4728</td><td>0</td><td>29999</td><td>10114</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.11</td><td>Pre Charge Request Inp.</td><td>6567</td><td>0</td><td>29999</td><td>10115</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.12</td><td>MCB Close Enable Input</td><td>6557</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.13</td><td>MCB Feedback Close Input</td><td>6552</td><td>0</td><td>29999</td><td>10116</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.14</td><td>MCB Feedback Open Input</td><td>6553</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.15</td><td>MCB Tripped Input</td><td>6554</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.16</td><td>Quick Stop Input</td><td>212</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.17</td><td>Quick Stop Input 2</td><td>5104</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.4.1.18</td><td>Input Section Overtemp. Input</td><td>5310</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

### 6.3.5 Digital and Analog Outputs 6.3.5.1 Digital Outputs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.5.1.1</td><td>Ready Output</td><td>205</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

<span id="page-61"></span>

![](_img/p0061-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.5.1.2</td><td>Run Output</td><td>206</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.3</td><td>Static Fault Output</td><td>208</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.4</td><td>Static Warning Output</td><td>209</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.5</td><td>Toggling Fault Output</td><td>5180</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.6</td><td>Toggling Warning Output</td><td>5181</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.7</td><td>FB CTW Bit 12 Output</td><td>5193</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.8</td><td>FB CTW Bit 13 Output</td><td>5194</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.9</td><td>FB CTW Bit 14 Output</td><td>5198</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.10</td><td>FB CTW Bit 15 Output</td><td>5191</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.11</td><td>DC-link Voltage Superv. Output</td><td>5157</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.12</td><td>DC-link Voltage Superv. Limit</td><td>5158</td><td>0.0</td><td>1500.0</td><td>500.0</td><td>V</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.5.1.13</td><td>Local Control Active Output</td><td>5178</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.14</td><td>I/O Control Active Output</td><td>5177</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.15</td><td>Fieldbus Control Active Output</td><td>5197</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.16</td><td>Active Event 1 Output</td><td>5189</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.17</td><td>Event 1 Number</td><td>5188</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.18</td><td>Active Event 2 Output</td><td>5190</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.19</td><td>Event 2 Number</td><td>5290</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.20</td><td>No Warning Output</td><td>217</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.21</td><td>No Fault Output</td><td>218</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.22</td><td>Local Control Forcing Requested Output</td><td>125</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.23</td><td>I/O Forcing Requested Output</td><td>121</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.1.24</td><td>FB Forcing Requested Output</td><td>120</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.5.2 Analog outputs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.5.2.1</td><td>Output Current Output</td><td>2453</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.2.2</td><td>Absolute Active Power Output</td><td>2456</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.2.3</td><td>Active Power Output</td><td>2455</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.2.4</td><td>Active Power Output Max.</td><td>2458</td><td>-10000.0</td><td>10000.0</td><td>3000.0</td><td>kW</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.5.2.5</td><td>Active Power Output Min.</td><td>2459</td><td>-10000.0</td><td>10000.0</td><td>-3000.0</td><td>kW</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.5.2.6</td><td>DC-link Voltage Output</td><td>2454</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.2.7</td><td>DC-link Voltage Output Max.</td><td>2460</td><td>100.0</td><td>150.0</td><td>120.0</td><td>%</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.5.2.8</td><td>DC-link Voltage Output Min.</td><td>2461</td><td>0.0</td><td>100.0</td><td>0.0</td><td>%</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-62"></span>

![](_img/p0062-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.5.2.9</td><td>Main Fan Speed Output</td><td>2462</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.5.2.10</td><td>Main Fan Speed Output Max.</td><td>2463</td><td>0.0</td><td>10000.0</td><td>10000.0</td><td>RPM</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.5.2.11</td><td>Main Fan Speed Output Min.</td><td>2464</td><td>0.0</td><td>10000.0</td><td>0.0</td><td>RPM</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

### 6.3.6 Start and Stop Settings

#### 6.3.6.1 Start Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.6.1.1</td><td>Start Delay</td><td>4718</td><td>0.0</td><td>10.0</td><td>0.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.6.1.2</td><td>Run Enable Input</td><td>103</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.1.3</td><td>Switch On Enable Input</td><td>4728</td><td>0</td><td>29999</td><td>10114</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.6.2 Quick Stop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.6.2.1</td><td>Quick Stop Input</td><td>212</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.2.2</td><td>Quick Stop Input 2</td><td>5104</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.2.3</td><td>Quick Stop Response</td><td>4587</td><td>0</td><td>11</td><td>10</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.6.3 Pre Charge

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.6.3.1</td><td>Pre-Charge Request Output</td><td>6563</td><td>0</td><td>29999</td><td>10102</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.3.2</td><td>Pre-Charge Ready Level</td><td>6566</td><td>80.0</td><td>120.0</td><td>80.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.6.3.3</td><td>Pre Charge Request Inp.</td><td>6567</td><td>0</td><td>29999</td><td>10115</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.3.4</td><td>Pre-Charge Allowed Output</td><td>6569</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.3.5</td><td>Pre-Charge Allowed Level</td><td>5510</td><td>30.0</td><td>3.4e+38</td><td>50.0</td><td>%</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.3.6.4 Main Circuit Breaker

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.6.4.1</td><td>MCB Close Output</td><td>6551</td><td>0</td><td>29999</td><td>10105</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.2</td><td>MCB Feedback Close Input</td><td>6552</td><td>0</td><td>29999</td><td>10116</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.3</td><td>MCB Feedback Open Input</td><td>6553</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.4</td><td>MCB Tripped Input</td><td>6554</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.5</td><td>MCB Close Pulse Output</td><td>6555</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.6</td><td>MCB Open Pulse Output</td><td>6556</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.7</td><td>MCB Close Enable Input</td><td>6557</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.8</td><td>MCB Feedback Fault Delay</td><td>6558</td><td>0.0</td><td>5.0</td><td>2.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-63"></span>

![](_img/p0063-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.6.4.9</td><td>MCB Closing Mode</td><td>6559</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.6.4.10</td><td>MCB Opening Mode</td><td>6560</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.6.5 LCL-Filter Energization

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.6.5.1</td><td>Filter Voltage Ramp Time</td><td>5161</td><td>0.0</td><td>10000.0</td><td>0.1</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.6.5.2</td><td>Max. Filter Energization Time</td><td>5162</td><td>0.1</td><td>50.0</td><td>10.0</td><td>s</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

### 6.3.7 Control Places

#### 6.3.7.1 Control Place Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.7.1.1</td><td>Control Place Selection</td><td>114</td><td>1</td><td>3</td><td>3</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.1.2</td><td>Force FB Control Input</td><td>4511</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.1.3</td><td>Force I/O Control Input</td><td>4513</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.1.4</td><td>Control Place Forcing Mode</td><td>1972</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.1.5</td><td>Control Place Independent Reset</td><td>109</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>2.7.1.6</td><td>Control Place Release Mode</td><td>4800</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>2.7.1.7</td><td>Control Place Forcing Priority</td><td>4732</td><td>1</td><td>3</td><td>[1,3,2]</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.7.2 Local Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.7.2.1</td><td>Local Control Mode</td><td>107</td><td>0</td><td>2</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.2.2</td><td>Continue Operation in Local Control</td><td>108</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
</table>
</div>

#### 6.3.7.3 I/O Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.7.3.1</td><td>I/O Start Input</td><td>200</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.3.2</td><td>I/O Stop Input</td><td>201</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.3.3</td><td>I/O Reset Input</td><td>203</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.3.4</td><td>I/O Start Mode</td><td>213</td><td>0</td><td>2</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.7.3.5</td><td>Continue Operation in I/O Control</td><td>5111</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
</table>
</div>

<span id="page-64"></span>

![](_img/p0064-02.png){width=92px}

#### 6.3.7.4 Fieldbus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.7.4.1</td><td>Continue Operation in Fieldbus Control</td><td>5112</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>2.7.4.2</td><td>Fieldbus Start Mode</td><td>5114</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

### 6.3.8 Converter Control

#### 6.3.8.1 Modulation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.8.1.1</td><td>Switching Frequency</td><td>2920</td><td>-1.67e+8</td><td>16777216 .0</td><td>1000.0</td><td>kHz</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.1.2</td><td>Modulator Options</td><td>5093</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Config</td><td>WORD</td></tr>
<tr><td>2.8.1.3</td><td>Modulator Type</td><td>5100</td><td>1</td><td>6</td><td>1</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
</table>
</div>

#### 6.3.8.2 Advanced Grid Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.8.2.1</td><td>Active Current Kp</td><td>2868</td><td>0.0</td><td>1000.0</td><td>100.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.2</td><td>Active Current Ti</td><td>2869</td><td>0.0</td><td>1000.0</td><td>100.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.3</td><td>Grid PLL Tc</td><td>9659</td><td>0.01</td><td>1.0</td><td>0.1</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.4</td><td>Active Damping Kp</td><td>2871</td><td>0.0</td><td>10000.0</td><td>100.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.5</td><td>Reactive Current Kp</td><td>2849</td><td>0.001</td><td>1000.0</td><td>100.0</td><td>%</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.6</td><td>Reactive Current Ti</td><td>2850</td><td>0.0</td><td>1000.0</td><td>100.0</td><td>%</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.7</td><td>Grid Control Options</td><td>9658</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Config</td><td>WORD</td></tr>
<tr><td>2.8.2.8</td><td>Paralleling Sync. Run Kp</td><td>9655</td><td>0.0</td><td>1000.0</td><td>0.1</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.9</td><td>Paralleling Sync. Stop Kp</td><td>9656</td><td>0.0</td><td>1000.0</td><td>0.4</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.10</td><td>Paralleling Sync. Shift Kp</td><td>9657</td><td>0.0</td><td>1000.0</td><td>100.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.2.11</td><td>Harmonic Current Control Gain</td><td>6519</td><td>0.0</td><td>1000.0</td><td>0.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.3.8.3 Advanced DC-link Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.8.3.1</td><td>DC-link Voltage Ctrl. Kp</td><td>2902</td><td>0.0</td><td>1000.0</td><td>100.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.3.2</td><td>DC-link Voltage Ctrl. Ti</td><td>2903</td><td>0.0</td><td>1000.0</td><td>100.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.3.3</td><td>DC-link Voltage Ctrl. Td</td><td>2907</td><td>0.0</td><td>1000.0</td><td>100.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.3.4</td><td>DC-link Voltage Droop. Tc</td><td>5095</td><td>0.0</td><td>1.0</td><td>0.05</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-65"></span>

![](_img/p0065-02.png){width=92px}

#### 6.3.8.4 Power Unit Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.8.4.1</td><td>Power Unit Enable Mask</td><td>2835</td><td>0x0</td><td>0xffff</td><td>0xffff</td><td></td><td>1</td><td>Config</td><td>WORD</td></tr>
<tr><td>2.8.4.2</td><td>DC-link Voltage Measurement Corr. Gain</td><td>6535</td><td>-1.0</td><td>1.0</td><td>0.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.4.3</td><td>DC-link Voltage Measurement Corr. Offset</td><td>6534</td><td>-5.0</td><td>5.0</td><td>0.0</td><td>V</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.4.4</td><td>HF DC-link Filter Mode</td><td>2944</td><td>0</td><td>2</td><td>2</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.8.5 Cooling Fan Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.8.5.1</td><td>Main Fan Minimum Speed</td><td>2932</td><td>0.0</td><td>100.0</td><td>0.0</td><td>%</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.5.2</td><td>Internal Fan Minimum Speed</td><td>2928</td><td>0</td><td>100</td><td>0</td><td>%</td><td></td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.5.3</td><td>Main Fan Operating Mode</td><td>2949</td><td>0</td><td>2</td><td>0</td><td></td><td></td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.8.6 LCL-Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.8.6.1</td><td>LCL Filter L1</td><td>2904</td><td>0.0</td><td>1.0</td><td>0.000104</td><td>μH</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.6.2</td><td>LCL Filter Cf</td><td>2905</td><td>0.0</td><td>1.0</td><td>0.000082 5</td><td>μF</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.8.6.3</td><td>LCL Filter L2</td><td>2906</td><td>0.0</td><td>1.0</td><td>0.00004</td><td>μH</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

### 6.3.9 Protections and Responses 6.3.9.1 General Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.1.1</td><td>Retry after Fault</td><td>2927</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
</table>
</div>

#### 6.3.9.2 Misc. Responses

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.2.1</td><td>DC-link Voltage Ripple Response</td><td>2929</td><td>0</td><td>2</td><td>1</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>2.9.2.2</td><td>LCL Fan Fail Response</td><td>2941</td><td>0</td><td>11</td><td>10</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.9.3 External Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.3.1</td><td>External Event 1 Input</td><td>4557</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.3.2</td><td>External Event 1 Response</td><td>4559</td><td>0</td><td>11</td><td>10</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

<span id="page-66"></span>

![](_img/p0066-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.3.3</td><td>External Event 2 Input</td><td>4560</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.3.4</td><td>External Event 2 Response</td><td>4562</td><td>0</td><td>11</td><td>10</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.9.4 Cooling Monitor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.4.1</td><td>Cooling Monitor Input</td><td>2400</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.4.2</td><td>Cooling Monitor Fault Delay</td><td>2401</td><td>0.0</td><td>300.0</td><td>10.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.4.3</td><td>Cooling Monitor Response</td><td>2402</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.9.5 Measured Temp. Protection

##### 6.3.9.5.1 Temp. 1 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.1.1</td><td>Temp. 1 Input</td><td>5206</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.1.2</td><td>Temp. 1 Limit 1</td><td>5207</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.1.3</td><td>Temp. 1 Limit 2</td><td>5208</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.1.4</td><td>Temp. 1 Limit 2 Response</td><td>5209</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.2 Temp. 2 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.2.1</td><td>Temp. 2 Input</td><td>5210</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.2.2</td><td>Temp. 2 Limit 1</td><td>5211</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.2.3</td><td>Temp. 2 Limit 2</td><td>5212</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.2.4</td><td>Temp. 2 Limit 2 Response</td><td>5213</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.3 Temp. 3 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.3.1</td><td>Temp. 3 Input</td><td>5214</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.3.2</td><td>Temp. 3 Limit 1</td><td>5215</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.3.3</td><td>Temp. 3 Limit 2</td><td>5216</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.3.4</td><td>Temp. 3 Limit 2 Response</td><td>5217</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.4 Temp. 4 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.4.1</td><td>Temp. 4 Input</td><td>5218</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.4.2</td><td>Temp. 4 Limit 1</td><td>5219</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-67"></span>

![](_img/p0067-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.4.3</td><td>Temp. 4 Limit 2</td><td>5220</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.4.4</td><td>Temp. 4 Limit 2 Response</td><td>5221</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.5 Temp. 5 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.5.1</td><td>Temp. 5 Input</td><td>5222</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.5.2</td><td>Temp. 5 Limit 1</td><td>5223</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.5.3</td><td>Temp. 5 Limit 2</td><td>5224</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.5.4</td><td>Temp. 5 Limit 2 Response</td><td>5225</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.6 Temp. 6 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.6.1</td><td>Temp. 6 Input</td><td>5226</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.6.2</td><td>Temp. 6 Limit 1</td><td>5227</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.6.3</td><td>Temp. 6 Limit 2</td><td>5228</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.6.4</td><td>Temp. 6 Limit 2 Response</td><td>5229</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.7 Temp. 7 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.7.1</td><td>Temp. 7 Input</td><td>5239</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.7.2</td><td>Temp. 7 Limit 1</td><td>5243</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.7.3</td><td>Temp. 7 Limit 2</td><td>5269</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.7.4</td><td>Temp. 7 Limit 2 Response</td><td>5235</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.8 Temp. 8 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.8.1</td><td>Temp. 8 Input</td><td>5240</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.8.2</td><td>Temp. 8 Limit 1</td><td>5247</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.8.3</td><td>Temp. 8 Limit 2</td><td>5270</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.8.4</td><td>Temp. 8 Limit 2 Response</td><td>5236</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.9 Temp. 9 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.9.1</td><td>Temp. 9 Input</td><td>5241</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.9.2</td><td>Temp. 9 Limit 1</td><td>5249</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-68"></span>

![](_img/p0068-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.9.3</td><td>Temp. 9 Limit 2</td><td>5271</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.9.4</td><td>Temp. 9 Limit 2 Response</td><td>5237</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.10 Temp. 10 Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.10.1</td><td>Temp. 10 Input</td><td>5242</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.5.10.2</td><td>Temp. 10 Limit 1</td><td>5268</td><td>-300.0</td><td>300.0</td><td>120.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.10.3</td><td>Temp. 10 Limit 2</td><td>5272</td><td>-300.0</td><td>300.0</td><td>150.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.10.4</td><td>Temp. 10 Limit 2 Response</td><td>5238</td><td>3</td><td>11</td><td>11</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.3.9.5.11 Common

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.5.11.1</td><td>Meas. Valid Range</td><td>5230</td><td>-300.0</td><td>300.0</td><td>[200,-50]</td><td>°C</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.5.11.2</td><td>Meas. Out of Range Response</td><td>5231</td><td>0</td><td>11</td><td>3</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.9.6 Thermistor Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.6.1</td><td>Thermistor Monitoring Response</td><td>5232</td><td>0</td><td>11</td><td>10</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.6.2</td><td>Thermistor Monitor 1 Input</td><td>1520</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.6.3</td><td>Thermistor Monitor 2 Input</td><td>1522</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.6.4</td><td>Thermistor Monitor 3 Input</td><td>1524</td><td>0</td><td>29999</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.9.7 Fieldbus Protections

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.7.1</td><td>Fieldbus Fault Response</td><td>1304</td><td>0</td><td>11</td><td>10</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.7.2</td><td>No Fieldbus Connection Response</td><td>1305</td><td>0</td><td>11</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.7.3</td><td>Process Data Timeout Response</td><td>1306</td><td>1</td><td>11</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.7.4</td><td>Process Data Timeout Delay</td><td>1340</td><td>50.0</td><td>3.4e+38</td><td>1000.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.7.5</td><td>Fieldbus Watchdog Response</td><td>5244</td><td>0</td><td>11</td><td>3</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>2.9.7.6</td><td>Fieldbus Watchdog Delay</td><td>5245</td><td>0.0</td><td>3000.0</td><td>5.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.7.7</td><td>Fieldbus Watchdog Start Delay</td><td>5246</td><td>0.0</td><td>3000.0</td><td>30.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-69"></span>

![](_img/p0069-01.png){width=92px}

#### Application Guide

#### 6.3.9.8 HMI Connection Loss

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.8.1|HMI Connection Loss|5420|0|11|10||1|Config|UINT|
|**6.3.9.9**|**Cooling Fan Supervision**|||||||||
|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|2.9.9.1|Main Fan Fail Response|2939|0|11|3||1|Config|UINT|
|2.9.9.2|Internal Fan Fail Response|2940|0|11|3||1|Config|UINT|

#### 6.3.9.10 Grid Frequency Supervision

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.10.1</td><td>High Freq. Instant Fault Limit</td><td>2840</td><td>0.0</td><td>590.0</td><td>66.0</td><td>Hz</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.10.2</td><td>Low Freq. Instant Fault Limit</td><td>2841</td><td>0.0</td><td>590.0</td><td>45.0</td><td>Hz</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.3.9.11 Grid Voltage Supervision

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.11.1</td><td>Grid Overvoltage Instant Fault Limit</td><td>2842</td><td>-1000.0</td><td>1000.0</td><td>115.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.11.2</td><td>Grid Undervoltage Instant Fault Limit</td><td>2843</td><td>-1000.0</td><td>1000.0</td><td>80.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.3.9.12 Missing Grid Phase

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.12.1</td><td>Phase Fault Limit Run</td><td>266</td><td>0.0</td><td>100.0</td><td>10.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.12.2</td><td>Phase Fault Limit Stop</td><td>264</td><td>0.0</td><td>100.0</td><td>60.0</td><td>%</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.12.3</td><td>Phase Fault Delay</td><td>265</td><td>0.0</td><td>100.0</td><td>0.1</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.3.9.13 Pre Charge Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.13.1</td><td>Max. Pre-Charge Time</td><td>6564</td><td>5.0</td><td>50.0</td><td>20.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.13.2</td><td>Min. Pre-Charge Time</td><td>6565</td><td>0.0</td><td>5.0</td><td>0.5</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.9.13.3</td><td>Ext. Pre-Charge Monitor Response</td><td>6568</td><td>0</td><td>11</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.3.9.14 Input Section Over Temperature

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.9.14.1</td><td>Input Section Overtemp.</td><td>5310</td><td>0</td><td>29999</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

<span id="page-70"></span>

![](_img/p0070-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td></td><td>Input</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.9.14.2</td><td>Input Section Overtemp. Response</td><td>5311</td><td>0</td><td>10</td><td>3</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

### 6.3.10 Logic Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handlin g Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>2.10.1</td><td>Logic User Parameter 1</td><td>380</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.2</td><td>Logic User Parameter 2</td><td>381</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.3</td><td>Logic User Parameter 3</td><td>382</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.4</td><td>Logic User Parameter 4</td><td>383</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.5</td><td>Logic User Parameter 5</td><td>384</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.6</td><td>Logic User Parameter 6</td><td>385</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.7</td><td>Logic User Parameter 7</td><td>386</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.8</td><td>Logic User Parameter 8</td><td>387</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Config</td><td>REAL</td></tr>
<tr><td>2.10.9</td><td>Logic Process Input 1</td><td>360</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
<tr><td>2.10.10</td><td>Logic Process Input 2</td><td>361</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
<tr><td>2.10.11</td><td>Logic Process Input 3</td><td>362</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
<tr><td>2.10.12</td><td>Logic Process Input 4</td><td>363</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
<tr><td>2.10.13</td><td>Logic Process Output 1</td><td>370</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
<tr><td>2.10.14</td><td>Logic Process Output 2</td><td>371</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
<tr><td>2.10.15</td><td>Logic Process Output 3</td><td>372</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
<tr><td>2.10.16</td><td>Logic Process Output 4</td><td>373</td><td>-30000000</td><td>30000000</td><td>0</td><td></td><td>0.0001</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

## 6.4 Maintenance & Service

### 6.4.1 Software Information

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>3.1.1</td><td>Application Version</td><td>151</td><td></td><td></td><td></td><td></td><td>1</td><td>Config</td><td>STRING</td></tr>
</table>
</div>

### 6.4.2 Events

#### 6.4.2.1 Active Events

This is an active events screen shown only in the control panel. With MyDrive® Insight, the same information is available in the “Events” screen. Check the available information via the control panel or MyDrive® Insight.

#### 6.4.2.2 All Events

This is the event history screen shown only in the control panel. With MyDrive® Insight, the same information is available in the “Events” screen. Check the available information via the control panel or MyDrive® Insight.

<span id="page-71"></span>

![](_img/p0071-02.png){width=92px}

#### 6.4.2.3 Event Simulation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>3.2.3.1</td><td>Simulate Persisting Event</td><td>1401</td><td>0</td><td>10</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>3.2.3.2</td><td>Simulate Event Number</td><td>1402</td><td>0</td><td>65535</td><td>5260</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

### 6.4.3 Operational Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>3.3.1</td><td>Control Unit On Time</td><td>2000</td><td>0</td><td>4.29e+9</td><td>0</td><td>h</td><td>1</td><td>Process</td><td>UDINT</td></tr>
<tr><td>3.3.2</td><td>Power Unit On Time</td><td>2001</td><td>0</td><td>4.29e+9</td><td>0</td><td>h</td><td>1</td><td>Process</td><td>UDINT</td></tr>
<tr><td>3.3.3</td><td>Energy Consumption</td><td>2002</td><td>-</td><td>-</td><td>-</td><td>kWh</td><td>1</td><td>Process</td><td>ULINT</td></tr>
<tr><td>3.3.4</td><td>Ground Faults</td><td>2004</td><td>0</td><td>50000</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>3.3.5</td><td>Overvoltage Faults</td><td>2005</td><td>0</td><td>50000</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>3.3.6</td><td>Overcurrent Faults</td><td>2006</td><td>0</td><td>50000</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>3.3.7</td><td>Short Circuit Faults</td><td>2007</td><td>0</td><td>50000</td><td>0</td><td></td><td>1</td><td>Process</td><td>UINT</td></tr>
<tr><td>3.3.8</td><td>Number Of Starts</td><td>2008</td><td>0</td><td>4.29e+9</td><td>0</td><td></td><td>1</td><td>Process</td><td>UDINT</td></tr>
<tr><td>3.3.9</td><td>Active Running Hours</td><td>2009</td><td>0</td><td>4.29e+9</td><td>0</td><td>h</td><td>1</td><td>Process</td><td>UDINT</td></tr>
<tr><td>3.3.10</td><td>Flash 0 Wear Counter</td><td>2100</td><td>0</td><td>4.29e+9</td><td>0</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>3.3.11</td><td>Flash 1 Wear Counter</td><td>2101</td><td>0</td><td>4.29e+9</td><td>0</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
</table>
</div>

### 6.4.4 Backup & Restore

#### 6.4.4.1 Backup

This is a menu screen for creating parameter backups from the control panel. With MyDrive® Insight, similar options are available via the “Backup” button within the “Parameters” screen. Check the available settings via the control panel or MyDrive® Insight.

#### 6.4.4.2 Restore

This is a menu for restoring parameter backups from the control panel. With MyDrive® Insight, similar options are available via the “Restore” button within the “Parameters” screen. Check the available settings via the control panel or MyDrive® Insight.

### 6.4.5 Expert Tools

#### 6.4.5.1 Cybersecurity

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>3.5.1.1</td><td>Max. Login Attempts</td><td>5900</td><td>3</td><td>255</td><td>10</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
<tr><td>3.5.1.2</td><td>Max. Login Cooldown Time</td><td>5901</td><td>10</td><td>86400</td><td>300</td><td>s</td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>3.5.1.3</td><td>Security Event Log IP</td><td>5902</td><td></td><td></td><td></td><td></td><td>1</td><td>Config</td><td>STRING</td></tr>
<tr><td>3.5.1.4</td><td>Security Event Log Port</td><td>5903</td><td>0</td><td>65535</td><td>6514</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>3.5.1.5</td><td>System Use Notification</td><td>5908</td><td></td><td></td><td></td><td></td><td>1</td><td>Config</td><td>STRING</td></tr>
</table>
</div>

<span id="page-72"></span>

![](_img/p0072-02.png){width=92px}

#### 6.4.5.2 Troubleshooting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>3.5.2.1</td><td>Force Recommissioning</td><td>5904</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>3.5.2.2</td><td>Save Diagnostic Log</td><td>5905</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>3.5.2.3</td><td>Service Access</td><td>5906</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
</table>
</div>

## 6.5 Device Settings

### 6.5.1 Date & Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th></tr>
<tr><td>5.1.1</td><td>Date and Time</td><td>2800</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>5.1.2</td><td>Time Mode</td><td>6232</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>5.1.3</td><td>NTP Server 1</td><td>6233</td><td>0.0.0.0</td><td>255.255.255.255</td><td>-</td></tr>
<tr><td>5.1.4</td><td>NTP Server 2</td><td>6234</td><td>0.0.0.0</td><td>255.255.255.255</td><td>-</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>1</td><td>Config</td><td>DATE_AND_TIME</td></tr>
<tr><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>1</td><td>Config</td><td>STRING</td></tr>
<tr><td>1</td><td>Config</td><td>STRING</td></tr>
</table>
</div>

### 6.5.2 Control Panel

#### 6.5.2.1 Readout Screen 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>5.2.1.1</td><td>Readout Field 1.1</td><td>305</td><td>0</td><td>4.29e+9</td><td>9044</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.1.2</td><td>Readout Field 1.2</td><td>301</td><td>0</td><td>4.29e+9</td><td>0</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.1.3</td><td>Readout Field 1.3</td><td>302</td><td>0</td><td>4.29e+9</td><td>0</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.1.4</td><td>Readout Field 1.4</td><td>303</td><td>0</td><td>4.29e+9</td><td>0</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.1.5</td><td>Readout Field 1.5</td><td>304</td><td>0</td><td>4.29e+9</td><td>0</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
</table>
</div>

#### 6.5.2.2 Readout Screen 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>5.2.2.1</td><td>Readout Field 2.1</td><td>310</td><td>0</td><td>4.29e+9</td><td>9044</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.2.2</td><td>Readout Field 2.2</td><td>311</td><td>0</td><td>4.29e+9</td><td>9040</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.2.3</td><td>Readout Field 2.3</td><td>312</td><td>0</td><td>4.29e+9</td><td>9041</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.2.4</td><td>Readout Field 2.4</td><td>313</td><td>0</td><td>4.29e+9</td><td>2950</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
<tr><td>5.2.2.5</td><td>Readout Field 2.5</td><td>314</td><td>0</td><td>4.29e+9</td><td>2952</td><td></td><td>1</td><td>Config</td><td>UDINT</td></tr>
</table>
</div>

## 6.6 Option Board Settings

### 6.6.1 I/O and Relay

This group and its subgroups appear only if an I/O and Relay Option OC7C1 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

<span id="page-73"></span>

![](_img/p0073-02.png){width=92px}

#### 6.6.1.1 I/O and Relay Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.3.1</td><td>Digital Input Bit Word</td><td>1614</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>9.3.2</td><td>Digital Output Bit Word</td><td>1615</td><td>0x0</td><td>0xffff</td><td>0x0</td><td></td><td>1</td><td>Process</td><td>WORD</td></tr>
<tr><td>9.3.3</td><td>T31 Analog Output Value</td><td>1613</td><td>-20.0</td><td>20.0</td><td>0.0</td><td></td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.4</td><td>T33 Analog Input Value</td><td>1611</td><td>-20.0</td><td>20.0</td><td>0.0</td><td></td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.5</td><td>T34 Analog Input Value</td><td>1612</td><td>-20.0</td><td>20.0</td><td>0.0</td><td></td><td>0.01</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

#### 6.6.1.2 Digital Inputs/Outputs

##### 6.6.1.2.1 Input T13

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.1.1</td><td>T13 Terminal Mode</td><td>2015</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.1.2</td><td>T13 Signal Inversion</td><td>2291</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.1.3</td><td>T13 Standard Debounce Filtering Time</td><td>2024</td><td>0.0</td><td>0.1</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

### 6.6.1.2.2

### Input T14

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.2.1</td><td>T14 Terminal Mode</td><td>2016</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.2.2</td><td>T14 Signal Inversion</td><td>2292</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.2.3</td><td>T14 Standard Debounce Filtering Time</td><td>2029</td><td>0.0</td><td>0.1</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.1.2.3 Input T15

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.3.1</td><td>T15 Terminal Mode</td><td>2022</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.3.2</td><td>T15 Signal Inversion</td><td>2295</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.3.3</td><td>T15 Standard Debounce Filtering Time</td><td>2297</td><td>0.0</td><td>0.1</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.1.2.4 Input T16

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.4.1</td><td>T16 Terminal Mode</td><td>2298</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.4.2</td><td>T16 Signal Inversion</td><td>2296</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.4.3</td><td>T16 Standard Debounce Filtering Time</td><td>2260</td><td>0.0</td><td>0.1</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-74"></span>

![](_img/p0074-01.png){width=92px}

#### Application Guide

##### 6.6.1.2.5 Input T17

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.5.1</td><td>T17 Terminal Mode</td><td>2017</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.5.2</td><td>T17 Signal Inversion</td><td>2293</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.5.3</td><td>T17 Standard Debounce Filtering Time</td><td>2034</td><td>0.0</td><td>0.1</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.1.2.6 Input T18

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.6.1</td><td>T18 Terminal Mode</td><td>2018</td><td>0</td><td>3</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.6.2</td><td>T18 Signal Inversion</td><td>2294</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.6.3</td><td>T18 Standard Debounce Filtering Time</td><td>2039</td><td>0.0</td><td>0.1</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.1.2.7 Output T21

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.7.1</td><td>T21 Terminal Mode</td><td>4015</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.7.2</td><td>T21 Digital Output Type</td><td>4013</td><td>0</td><td>3</td><td>3</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.6.1.2.8 Output T22

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.8.1</td><td>T22 Terminal Mode</td><td>4016</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.8.2</td><td>T22 Digital Output Type</td><td>4014</td><td>0</td><td>3</td><td>3</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

#### 6.6.1.3 Analog Inputs/Outputs

##### 6.6.1.3.1 Output T31

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.5.1.1</td><td>T31 Terminal Mode</td><td>2019</td><td>0</td><td>5</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.5.1.2</td><td>T31 Terminal Type</td><td>2284</td><td>0</td><td>2</td><td>1</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.5.1.3</td><td>T31 Minimum Value</td><td>2283</td><td>-20.0</td><td>20.0</td><td>0.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.1.4</td><td>T31 Maximum Value</td><td>2282</td><td>-20.0</td><td>20.0</td><td>10.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.1.3.2 Input T33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.5.2.1</td><td>T33 Terminal Mode</td><td>2020</td><td>0</td><td>6</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>2273</td><td>1</td><td>2</td><td>1</td><td></td><td>0.01</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>2272</td><td>-20.0</td><td>20.0</td><td>0.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-75"></span>

![](_img/p0075-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>2271</td><td>-20.0</td><td>20.0</td><td>10.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.2.5</td><td>T33 Filter Time</td><td>2270</td><td>0.0</td><td>60.0</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.2.6</td><td>T33 Live Zero Threshold Value</td><td>2274</td><td>-20.0</td><td>20.0</td><td>-10.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.2.7</td><td>T33 Live Zero Timeout Value</td><td>2275</td><td>0.0</td><td>60.0</td><td>0.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.1.3.3 Input T34

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.5.3.1</td><td>T34 Terminal Mode</td><td>2021</td><td>0</td><td>6</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.5.3.2</td><td>T34 Terminal Type</td><td>2279</td><td>1</td><td>2</td><td>1</td><td></td><td>0.01</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.5.3.3</td><td>T34 Minimum Value</td><td>2278</td><td>-20.0</td><td>20.0</td><td>0.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.3.4</td><td>T34 Maximum Value</td><td>2277</td><td>-20.0</td><td>20.0</td><td>10.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.3.5</td><td>T34 Filter Time</td><td>2276</td><td>0.0</td><td>60.0</td><td>0.0</td><td>ms</td><td>1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.3.6</td><td>T34 Live Zero Threshold Value</td><td>2280</td><td>-20.0</td><td>20.0</td><td>-10.0</td><td></td><td>0.01</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.3.7</td><td>T34 Live Zero Timeout Value</td><td>2281</td><td>0.0</td><td>60.0</td><td>0.0</td><td>s</td><td>0.01</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

### 6.6.2 Temperature Measurement

This group and its subgroups appear only if a Temperature Measurement Option OC7T0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

#### 6.6.2.1 Temperature Measurement Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.3.2</td><td>T4 Temperature Value</td><td>4040</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>°C</td><td>1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.3</td><td>T8 Temperature Value</td><td>4041</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>°C</td><td>1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.4</td><td>T12 Temperature Value</td><td>4042</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>°C</td><td>1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.5</td><td>T16 Temperature Value</td><td>4043</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>°C</td><td>1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.6</td><td>T20 Temperature Value</td><td>4044</td><td>-1000.0</td><td>1000.0</td><td>0.0</td><td>°C</td><td>1</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

#### 6.6.2.2 Temperature Inputs

##### 6.6.2.2.1 Input T4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.1.1</td><td>T4 Terminal Mode</td><td>4045</td><td>0</td><td>7</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.1.2</td><td>T4 Connection Type</td><td>4046</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.1.3</td><td>T4 Temperature Sensor Type</td><td>4047</td><td>0</td><td>19</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.1.4</td><td>T4 Offset</td><td>4048</td><td>-50.0</td><td>50.0</td><td>0.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

<span id="page-76"></span>

![](_img/p0076-01.png){width=92px}

#### Application Guide

##### 6.6.2.2.2 Input T8

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.2.1</td><td>T8 Terminal Mode</td><td>4049</td><td>0</td><td>7</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.2.2</td><td>T8 Connection Type</td><td>4050</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.2.3</td><td>T8 Temperature Sensor Type</td><td>4051</td><td>0</td><td>19</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.2.4</td><td>T8 Offset</td><td>4052</td><td>-50.0</td><td>50.0</td><td>0.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.2.2.3 Input T12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.3.1</td><td>T12 Terminal Mode</td><td>4053</td><td>0</td><td>7</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.3.2</td><td>T12 Connection Type</td><td>4054</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.3.3</td><td>T12 Temperature Sensor Type</td><td>4055</td><td>0</td><td>19</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.3.4</td><td>T12 Offset</td><td>4056</td><td>-50.0</td><td>50.0</td><td>0.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.2.2.4 Input T16

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.4.1</td><td>T16 Terminal Mode</td><td>2298</td><td>0</td><td>7</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.4.2</td><td>T16 Connection Type</td><td>4058</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.4.3</td><td>T16 Temperature Sensor Type</td><td>4059</td><td>0</td><td>19</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.4.4</td><td>T16 Offset</td><td>4060</td><td>-50.0</td><td>50.0</td><td>0.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

##### 6.6.2.2.5 Input T20

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.5.1</td><td>T20 Terminal Mode</td><td>4017</td><td>0</td><td>7</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.5.2</td><td>T20 Connection Type</td><td>4062</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.5.3</td><td>T20 Temperature Sensor Type</td><td>4063</td><td>0</td><td>19</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.5.4</td><td>T20 Offset</td><td>4064</td><td>-50.0</td><td>50.0</td><td>0.0</td><td>°C</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

### 6.6.3 Voltage Measurement

This group and its subgroups appear only if a Voltage Measurement Option OC7V0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

#### 6.6.3.1 Voltage Measurement Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.3.1</td><td>X52 Voltage</td><td>4086</td><td>0.0</td><td>10000.0</td><td>0.0</td><td>V</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

<span id="page-77"></span>

![](_img/p0077-01.png){width=92px}

#### Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.3.2</td><td>X52 Frequency</td><td>4087</td><td>-400.0</td><td>400.0</td><td>0.0</td><td>Hz</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.3</td><td>X52 Phase Diff.</td><td>4088</td><td>-180.0</td><td>180.0</td><td>0.0</td><td>°</td><td>1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.4</td><td>X52 Voltage L1</td><td>4082</td><td>-10000.0</td><td>10000.0</td><td>0.0</td><td>V</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.5</td><td>X52 Voltage L3</td><td>4083</td><td>-10000.0</td><td>10000.0</td><td>0.0</td><td>V</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.6</td><td>X53 Voltage</td><td>4089</td><td>0.0</td><td>10000.0</td><td>0.0</td><td>V</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.7</td><td>X53 Frequency</td><td>4090</td><td>-400.0</td><td>400.0</td><td>0.0</td><td>Hz</td><td>0.01</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.8</td><td>X53 Phase Diff.</td><td>4091</td><td>-180.0</td><td>180.0</td><td>0.0</td><td>°</td><td>1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.9</td><td>X53 Voltage L1</td><td>4084</td><td>-10000.0</td><td>10000.0</td><td>0.0</td><td>V</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
<tr><td>9.3.10</td><td>X53 Voltage L3</td><td>4085</td><td>-10000.0</td><td>10000.0</td><td>0.0</td><td>V</td><td>0.1</td><td>Process</td><td>REAL</td></tr>
</table>
</div>

#### 6.6.3.2 Voltage Input X52

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.4.1</td><td>X52 Terminal Mode</td><td>4099</td><td>0</td><td>2</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.4.2</td><td>X52 Terminal Voltage Range</td><td>4100</td><td>1.0</td><td>3.4e+38</td><td>1.0</td><td>V</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.4.3</td><td>X52 Meas. Transformer Grid-Side Voltage</td><td>4101</td><td>1.0</td><td>1e+05</td><td>1.0</td><td>V</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.4.4</td><td>X52 Meas. Transformer Converter-Side Voltage</td><td>4102</td><td>1.0</td><td>1000.0</td><td>1.0</td><td>V</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.4.5</td><td>X52 Meas. Transformer Phase Shift</td><td>4103</td><td>-180.0</td><td>180.0</td><td>0.0</td><td>°</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

#### 6.6.3.3 Voltage Input X53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>9.5.1</td><td>X53 Terminal Mode</td><td>4104</td><td>0</td><td>2</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
<tr><td>9.5.2</td><td>X53 Terminal Voltage Range</td><td>4105</td><td>1.0</td><td>3.4e+38</td><td>1.0</td><td>V</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.3</td><td>X53 Meas. Transformer Grid-Side Voltage</td><td>4106</td><td>1.0</td><td>1e+05</td><td>1.0</td><td>V</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.4</td><td>X53 Meas. Transformer Converter-Side Voltage</td><td>4107</td><td>1.0</td><td>1000.0</td><td>1.0</td><td>V</td><td>0.1</td><td>Config</td><td>REAL</td></tr>
<tr><td>9.5.5</td><td>X53 Meas. Transformer Phase Shift</td><td>4108</td><td>-180.0</td><td>180.0</td><td>0.0</td><td>°</td><td>1</td><td>Config</td><td>REAL</td></tr>
</table>
</div>

## 6.7 Connectivity

### 6.7.1 Integrated Communication

#### 6.7.1.1 Communication interfaces

##### 6.7.1.1.1 Host Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.2.1.1</td><td>Fully Qualified Domain Name</td><td>7036</td><td>-</td><td>-</td><td>-</td><td></td><td>1</td><td>Config</td><td>STRING</td></tr>
</table>
</div>

<span id="page-78"></span>

![](_img/p0078-02.png){width=92px}

##### 6.7.1.1.2 Ethernet Interface X0

### 6.7.1.1.2.1 IPv4 Settings

This is a menu screen for enabling IP configuration of the X0 interface. Check the available settings via the control panel or MyDrive® Insight.

**Note:** To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### 6.7.1.1.2.2 IPv4 Status

This is a menu screen containing information about the IP configuration of the X0 interface. Check the available information via the control panel or MyDrive® Insight.

##### 6.7.1.1.3 Ethernet Interface X1/X2 Settings

### 6.7.1.1.3.1 IPv4 Settings

This is a menu screen for enabling IP configuration of the X1/X2 interface. Check the available settings via the control panel or MyDrive® Insight.

**Note:** To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### 6.7.1.1.3.2 IPv4 Status

This is a menu screen containing information about the IP configuration of the X1/X2 interface. Check the available information via the control panel or MyDrive® Insight.

##### 6.7.1.1.4 Ethernet port X0

### 6.7.1.1.4.1

**X0 Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.2.4.2.5</td><td>Link configuration X0</td><td>7047</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
</table>
</div>

##### 6.7.1.1.5 Ethernet port X1

### 6.7.1.1.5.1 X1 Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.2.5.2.5</td><td>Link Configuration X1</td><td>7048</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
</table>
</div>

##### 6.7.1.1.6 Ethernet port X2

### 6.7.1.1.6.1 X2 Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.2.6.2.5</td><td>Link Configuration X1</td><td>7049</td><td>0</td><td>4</td><td>0</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
</table>
</div>

<span id="page-79"></span>

![](_img/p0079-02.png){width=92px}

##### 6.7.1.1.7 Port Mirroring

This is a menu screen for enabling and disabling the port-mirroring function for network troubleshooting with a network analyzer tool. Check the available configurations via the control panel or MyDrive® Insight.

#### 6.7.1.2 Protocols

##### 6.7.1.2.1 PROFINET®

### 6.7.1.2.1.1 Status

### 6.7.1.2.1.1.1 PROFINET® Report

This is the PROFINET® report screen showing active PROFINET® connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

### 6.7.1.2.1.2 Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.3.2.2.1</td><td>Name of Station</td><td>7080</td><td>-</td><td>-</td><td>-</td><td></td><td>1</td><td>Config</td><td>STRING</td></tr>
</table>
</div>

### 6.7.1.2.1.3 Diagnosis

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.3.2.3.1</td><td>Diagnostic Fault</td><td>7081</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>10.3.2.3.2</td><td>Diagnostic Warning</td><td>7083</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
</table>
</div>

##### 6.7.1.2.2 Modbus® TCP

### 6.7.1.2.2.1 Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.3.3.2.1</td><td>Persistent Storage</td><td>7061</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>10.3.3.2.3</td><td>Byte Order</td><td>7062</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
<tr><td>10.3.3.2.4</td><td>Word Order</td><td>7063</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
</table>
</div>

##### 6.7.1.2.3 EtherNet/IP

### 6.7.1.2.3.1 Status

### 6.7.1.2.3.1.1 EtherNet/IP Report

This is the EtherNet/IP report screen showing active EtherNet/IP connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

##### 6.7.1.2.4 EtherCAT®

### 6.7.1.2.4.1 Status

### 6.7.1.2.4.1.1 EtherCAT Report

This is the EtherCAT report screen showing active EtherCAT connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

<span id="page-80"></span>

![](_img/p0080-01.png){width=92px}

#### Application Guide

### 6.7.1.2.4.2 Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.3.5.1</td><td>Device ID</td><td>7084</td><td>0</td><td>65535</td><td>0</td><td></td><td>1</td><td>Config</td><td>UINT</td></tr>
</table>
</div>

##### 6.7.1.2.5 General Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>10.3.6.1</td><td>SNMP Agent</td><td>5907</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
</table>
</div>

### 6.7.2 RS-485 Communication OC7F3

This group and its subgroups appear only if an RS-485 Communication Option OC7F3 is included in the drive. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

#### 6.7.2.1 RS-485 Settings

This is a menu screen for enabling RS-485 Communication settings. The configurable parameters are port address, baud rate, data frame settings, and line termination. These settings can be configured via the control panel or MyDrive® Insight.

#### 6.7.2.2 Modbus Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Num</strong></th><th><strong>Min</strong></th><th><strong>Max</strong></th><th><strong>Default</strong></th><th><strong>Unit</strong></th><th><strong>Reso</strong></th><th><strong>Handling Type</strong></th><th><strong>Data Type</strong></th></tr>
<tr><td>-</td><td>Persistent Storage</td><td>7061</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>BOOL</td></tr>
<tr><td>-</td><td>Byte Order</td><td>7062</td><td>0</td><td>1</td><td>0</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
<tr><td>-</td><td>Word Order</td><td>7063</td><td>0</td><td>1</td><td>1</td><td></td><td>1</td><td>Config</td><td>USINT</td></tr>
</table>
</div>

<span id="page-81"></span>

![](_img/p0081-02.png){width=92px}
