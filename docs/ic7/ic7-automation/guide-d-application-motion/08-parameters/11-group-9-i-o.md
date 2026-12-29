# 8.11 Group 9 I/O

## 8.11.1 I/O Overview

The I/O parameter group (Menu Index 9) contains the parameters for the hardware configuration of the I/Os, such as terminal modes, filtering of the electrical signals, and signal ranges.

This application guide contains only the parameter descriptions for the Basic I/O. The parameter information for option boards such as the Encoder/Resolver Option OC7M0 can be found in the _iC7 Functional Extensions Operating Guide_ .

## 8.11.2 Basic I/O

### 8.11.2.1 Basic I/O Status (Menu Index 9.3)

#### P 9.3.1 Digital Input Status

Shows the digital input I/O word. Each bit represents the status of a digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1614</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 109: I/O Digital Input Status Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>00</td><td>DigIn13</td></tr>
<tr><td>01</td><td>DigIn14</td></tr>
<tr><td>02</td><td>DigIn15</td></tr>
<tr><td>03</td><td>DigIn16</td></tr>
<tr><td>04</td><td>DigIn17</td></tr>
<tr><td>05</td><td>DigIn18</td></tr>
<tr><td>06–15</td><td>Not used</td></tr>
</table>
</div>

#### P 9.3.2 Digital Output Status

Shows the digital output I/O word. Each bit represents a requested value assigned to a digital output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1615</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

**Table 110: I/O Digital Output Status Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>00–01</td><td>Not used</td></tr>
<tr><td>02</td><td>DigOut15</td></tr>
</table>
</div>

<span id="page-388"></span>

**Table 110: I/O Digital Output Status Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>03</td><td>DigOut16</td></tr>
<tr><td>04–11</td><td>Not used</td></tr>
<tr><td>12</td><td>Relay02</td></tr>
<tr><td>13</td><td>Relay05</td></tr>
<tr><td>14–15</td><td>Not used</td></tr>
</table>
</div>

#### P 9.3.3 T31 Analog Output Value

Shows the requested value assigned to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1613</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.3.4 T33 Analog Input Value

Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1611</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.3.5 T34 Analog Input Value

Shows the actual value of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1612</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 9.3.6 T34 Temperature Value

Shows the measured temperature of the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1616</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### 8.11.2.2 Digital Inputs/Outputs (Menu Index 9.4)

#### 8.11.2.2.1 Pulse Input

A digital input can be configured to be a pulse input with the corresponding mode parameter. The pulse input can be used as a speed reference, similarly to how an analog input signal works. The pulse input can come from a sensor, an HTL encoder, or other devices.

When pulse input is selected as the input type, the only active parameters for that input are the pulse minimum and maximum frequency parameters. The right filter is selected automatically for the incoming signal by the drive, so the parameters for the filters are not active when pulse input is selected.

<span id="page-389"></span>

The set pulse minimum and maximum frequencies correspond to the set minimum and maximum speed references defined in parameter group 5.8.4 Speed Reference.

![](../_img/p0389-02.png){width=682px}

**Figure 137: Pulse Input**

#### 8.11.2.2.2 General Settings (Menu Index 9.4.1)

#### P 9.4.1.1 Digital Input Logic

Set the operating logic for all digital inputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (PNP mode)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2261</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>NPN mode</td><td>Open collector sink (NPN).</td></tr>
<tr><td>2</td><td>PNP mode</td><td>Open collector source (PNP).</td></tr>
</table>
</div>

#### 8.11.2.2.3 Input T13 (Menu Index 9.4.2)

#### P 9.4.2.1 T13 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Digital input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2015</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital input</td><td>The terminal is configured as boolean input (true/false).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>The terminal is configured as pulse input. The frequency represents an analog value.</td></tr>
<tr><td>8</td><td>Encoder A Input</td><td>The terminal is configured as an incremental encoder A track.</td></tr>
<tr><td>9</td><td>Encoder B Input</td><td>The terminal is configured as an incremental encoder B track.</td></tr>
</table>
</div>

#### P 9.4.2.2 T13 Signal Inversion

<span id="page-390"></span>

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Non-Inverted)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2291</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td>The signal is not inverted.</td></tr>
<tr><td>1</td><td>Inverted</td><td>The signal is logically inverted.</td></tr>
</table>
</div>

#### P 9.4.2.3 T13 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 63.50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2285</td><td><strong>Unit:</strong></td><td>μs</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.2.4 T13 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 127.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2024</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.2.5 T13 Reaction Time

Select the reaction time for the debounce filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Standard reaction time (1ms tick))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2025</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Standard reaction time (1ms tick)</td><td>Use the digital input in the same way as other inputs.</td></tr>
<tr><td>1</td><td>Fast reaction time (0.5µs tick)</td><td>Enables a fast reaction time for a certain event via digital input.</td></tr>
</table>
</div>

#### P 9.4.2.6 T13 Trigger Mode

Select the trigger mode for the digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2026</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-391"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No event trigger.</td></tr>
<tr><td>1</td><td>Rising Edge</td><td>Trigger an event at the rising edge.</td></tr>
<tr><td>2</td><td>Falling Edge</td><td>Trigger an event at the falling edge.</td></tr>
<tr><td>3</td><td>Both Edges</td><td>Trigger an event at both the rising and falling edges.</td></tr>
</table>
</div>

#### P 9.4.2.7 T13 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2027</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.2.8 T13 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>110000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2028</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.2.4 Input T14 (Menu Index 9.4.3)

#### P 9.4.3.1 T14 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Digital input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2016</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital input</td><td>The terminal is configured as boolean input (true/false).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>The terminal is configured as pulse input. The frequency represents an analog value.</td></tr>
<tr><td>8</td><td>Encoder A Input</td><td>The terminal is configured as an incremental encoder A track.</td></tr>
<tr><td>9</td><td>Encoder B Input</td><td>The terminal is configured as an incremental encoder B track.</td></tr>
</table>
</div>

#### P 9.4.3.2 T14 Signal Inversion

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Non-Inverted)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2292</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0391-17.png){width=720px}

<span id="page-392"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td>The signal is not inverted.</td></tr>
<tr><td>1</td><td>Inverted</td><td>The signal is logically inverted.</td></tr>
</table>
</div>

#### P 9.4.3.3 T14 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 63.50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2286</td><td><strong>Unit:</strong></td><td>μs</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.3.4 T14 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 127.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2029</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.3.5 T14 Reaction Time

Select the reaction time for the debounce filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Standard reaction time (1ms tick))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2030</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Standard reaction time (1ms tick)</td><td>Use the digital input in the same way as other inputs.</td></tr>
<tr><td>1</td><td>Fast reaction time (0.5µs tick)</td><td>Enables a fast reaction time for a certain event via digital input.</td></tr>
</table>
</div>

#### P 9.4.3.6 T14 Trigger Mode

Select the trigger mode for the digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2031</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No event trigger.</td></tr>
<tr><td>1</td><td>Rising Edge</td><td>Trigger an event at the rising edge.</td></tr>
</table>
</div>

<span id="page-393"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Falling Edge</td><td>Trigger an event at the falling edge.</td></tr>
<tr><td>3</td><td>Both Edges</td><td>Trigger an event at both the rising and falling edges.</td></tr>
</table>
</div>

#### P 9.4.3.7 T14 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2032</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.3.8 T14 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>110000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2033</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.2.5 Input/Output T15 (Menu Index 9.4.4)

#### P 9.4.4.1 T15 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Digital input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2022</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>1</td><td>Digital Output</td><td>Configures the terminal as boolean output true/false.</td></tr>
<tr><td>2</td><td>Pulse Output</td><td>Configures the terminal as analog output based on pulse frequency.</td></tr>
<tr><td>3</td><td>Digital input</td><td>The terminal is configured as boolean input (true/false).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>The terminal is configured as pulse input. The frequency represents an analog value.</td></tr>
<tr><td>8</td><td>Encoder A Input</td><td>The terminal is configured as an incremental encoder A track.</td></tr>
<tr><td>9</td><td>Encoder B Input</td><td>The terminal is configured as an incremental encoder B track.</td></tr>
</table>
</div>

#### P 9.4.4.2 T15 Signal Inversion

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Non-Inverted)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2295</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0393-17.png){width=720px}

<span id="page-394"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td>The signal is not inverted.</td></tr>
<tr><td>1</td><td>Inverted</td><td>The signal is logically inverted.</td></tr>
</table>
</div>

#### P 9.4.4.3 T15 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 63.50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2289</td><td><strong>Unit:</strong></td><td>μs</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.4.4 T15 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 127.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2297</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.4.5 T15 Reaction Time

Select the reaction time for the debounce filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Standard reaction time (1ms tick))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2299</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Standard reaction time (1ms tick)</td><td>Use the digital input in the same way as other inputs.</td></tr>
<tr><td>1</td><td>Fast reaction time (0.5µs tick)</td><td>Enables a fast reaction time for a certain event via digital input.</td></tr>
</table>
</div>

#### P 9.4.4.6 T15 Trigger Mode

Select the trigger mode for the digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2044</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-395"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No event trigger.</td></tr>
<tr><td>1</td><td>Rising Edge</td><td>Trigger an event at the rising edge.</td></tr>
<tr><td>2</td><td>Falling Edge</td><td>Trigger an event at the falling edge.</td></tr>
<tr><td>3</td><td>Both Edges</td><td>Trigger an event at both the rising and falling edges.</td></tr>
</table>
</div>

#### P 9.4.4.7 T15 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2045</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.4.8 T15 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>110000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2046</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.4.9 T15 Digital Output Logic

Select the operating logic for the digital output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Tri state)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2047</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Tri state</td><td>Disable output (high impedance).</td></tr>
<tr><td>1</td><td>Open collector sink (NPN)</td><td>Open collector sink (NPN).</td></tr>
<tr><td>2</td><td>Open collector source (PNP)</td><td>Open collector source (PNP).</td></tr>
<tr><td>3</td><td>Push pull</td><td>Terminal can both sink and source.</td></tr>
</table>
</div>

#### P 9.4.4.10 T15 Pulse Out Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2048</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.4.11 T15 Pulse Out Max. Frequency

Set the frequency representing 100% of the signal.

<span id="page-396"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2049</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.2.6 Input/Output T16 (Menu Index 9.4.5)

#### P 9.4.5.1 T16 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Digital input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2298</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>1</td><td>Digital Output</td><td>Configures the terminal as boolean output true/false.</td></tr>
<tr><td>2</td><td>Pulse Output</td><td>Configures the terminal as analog output based on pulse frequency.</td></tr>
<tr><td>3</td><td>Digital input</td><td>The terminal is configured as boolean input (true/false).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>The terminal is configured as pulse input. The frequency represents an analog value.</td></tr>
<tr><td>8</td><td>Encoder A Input</td><td>The terminal is configured as an incremental encoder A track.</td></tr>
<tr><td>9</td><td>Encoder B Input</td><td>The terminal is configured as an incremental encoder B track.</td></tr>
</table>
</div>

#### P 9.4.5.2 T16 Signal Inversion

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Non-Inverted)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2296</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td>The signal is not inverted.</td></tr>
<tr><td>1</td><td>Inverted</td><td>The signal is logically inverted.</td></tr>
</table>
</div>

#### P 9.4.5.3 T16 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 63.50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2290</td><td><strong>Unit:</strong></td><td>μs</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0396-16.png){width=701px}

<span id="page-397"></span>

#### P 9.4.5.4 T16 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 127.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2260</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.5.5 T16 Reaction Time

Select the reaction time for the debounce filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Standard reaction time (1ms tick))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2052</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Standard reaction time (1ms tick)</td><td>Use the digital input in the same way as other inputs.</td></tr>
<tr><td>1</td><td>Fast reaction time (0.5µs tick)</td><td>Enables a fast reaction time for a certain event via digital input.</td></tr>
</table>
</div>

#### P 9.4.5.6 T16 Trigger Mode

Select the trigger mode for the digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2053</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No event trigger.</td></tr>
<tr><td>1</td><td>Rising Edge</td><td>Trigger an event at the rising edge.</td></tr>
<tr><td>2</td><td>Falling Edge</td><td>Trigger an event at the falling edge.</td></tr>
<tr><td>3</td><td>Both Edges</td><td>Trigger an event at both the rising and falling edges.</td></tr>
</table>
</div>

#### P 9.4.5.7 T16 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2054</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.5.8 T16 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>110000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
</table>
</div>

<span id="page-398"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>2055</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.5.9 T16 Digital Output Type

Select the operating logic for the digital output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Tri state)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2056</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Tri state</td><td>Disable output (high impedance).</td></tr>
<tr><td>1</td><td>Open collector sink (NPN)</td><td>Open collector sink (NPN).</td></tr>
<tr><td>2</td><td>Open collector source (PNP)</td><td>Open collector source (PNP).</td></tr>
<tr><td>3</td><td>Push pull</td><td>Terminal can both sink and source.</td></tr>
</table>
</div>

#### P 9.4.5.10 T16 Pulse Out Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2051</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.5.11 T16 Pulse Out Max. Frequency

Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2050</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.2.7 Input T17 (Menu Index 9.4.6)

#### P 9.4.6.1 T17 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Digital input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2017</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital input</td><td>The terminal is configured as boolean input (true/false).</td></tr>
</table>
</div>

![](../_img/p0398-18.png){width=701px}

<span id="page-399"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>4</td><td>Pulse input</td><td>The terminal is configured as pulse input. The frequency represents an analog value.</td></tr>
<tr><td>8</td><td>Encoder A Input</td><td>The terminal is configured as an incremental encoder A track.</td></tr>
<tr><td>9</td><td>Encoder B Input</td><td>The terminal is configured as an incremental encoder B track.</td></tr>
</table>
</div>

#### P 9.4.6.2 T17 Signal Inversion

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Non-Inverted)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2293</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td>The signal is not inverted.</td></tr>
<tr><td>1</td><td>Inverted</td><td>The signal is logically inverted.</td></tr>
</table>
</div>

#### P 9.4.6.3 T17 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 63.50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2287</td><td><strong>Unit:</strong></td><td>μs</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.6.4 T17 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 127.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2034</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.6.5 T17 Reaction Time

Select the reaction time for the debounce filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Standard reaction time (1ms tick))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2035</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Standard reaction time (1ms tick)</td><td>Use the digital input in the same way as other inputs.</td></tr>
<tr><td>1</td><td>Fast reaction time (0.5µs tick)</td><td>Enables a fast reaction time for a certain event via digital input.</td></tr>
</table>
</div>

![](../_img/p0399-18.png){width=720px}

<span id="page-400"></span>

#### P 9.4.6.6 T17 Trigger Mode

Select the trigger mode for the digital input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2036</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No event trigger.</td></tr>
<tr><td>1</td><td>Rising Edge</td><td>Trigger an event at the rising edge.</td></tr>
<tr><td>2</td><td>Falling Edge</td><td>Trigger an event at the falling edge.</td></tr>
<tr><td>3</td><td>Both Edges</td><td>Trigger an event at both the rising and falling edges.</td></tr>
</table>
</div>

#### P 9.4.6.7 T17 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2037</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 9.4.6.8 T17 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>110000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2038</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.2.8 Input T18 (Menu Index 9.4.7)

#### P 9.4.7.1 T18 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Digital input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2018</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>3</td><td>Digital input</td><td>The terminal is configured as boolean input (true/false).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>The terminal is configured as pulse input. The frequency represents an analog value.</td></tr>
</table>
</div>

<span id="page-401"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>8</td><td>Encoder A Input</td><td>The terminal is configured as an incremental encoder A track.</td></tr>
<tr><td>9</td><td>Encoder B Input</td><td>The terminal is configured as an incremental encoder B track.</td></tr>
</table>
</div>

##### P 9.4.7.2 T18 Signal Inversion

Select whether the signal of the terminal is inverted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Non-Inverted)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2294</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Non-Inverted</td><td>The signal is not inverted.</td></tr>
<tr><td>1</td><td>Inverted</td><td>The signal is logically inverted.</td></tr>
</table>
</div>

##### P 9.4.7.3 T18 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 63.50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2288</td><td><strong>Unit:</strong></td><td>μs</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.7.4 T18 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 127.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2039</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.7.5 T18 Reaction Time

Select the reaction time for the debounce filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Standard reaction time (1ms tick))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2040</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Standard reaction time (1ms tick)</td><td>Use the digital input in the same way as other inputs.</td></tr>
<tr><td>1</td><td>Fast reaction time (0.5µs tick)</td><td>Enables a fast reaction time for a certain event via digital input.</td></tr>
</table>
</div>

##### P 9.4.7.6 T18 Trigger Mode

Select the trigger mode for the digital input.

<span id="page-402"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2041</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No event trigger.</td></tr>
<tr><td>1</td><td>Rising Edge</td><td>Trigger an event at the rising edge.</td></tr>
<tr><td>2</td><td>Falling Edge</td><td>Trigger an event at the falling edge.</td></tr>
<tr><td>3</td><td>Both Edges</td><td>Trigger an event at both the rising and falling edges.</td></tr>
</table>
</div>

##### P 9.4.7.7 T18 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2042</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.7.8 T18 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>110000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 110000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2043</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.2.9 Encoder Configuration (Menu Index 9.4.8)

##### P 9.4.8.1 Encoder Resolution

Set encoder resolution in pulses per rotation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1024</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2262</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.4.8.2 Invert Encoder Direction

Encoder direction can be inverted to match the motor direction without modifying the encoder wiring.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2269</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-403"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### 8.11.2.3 Analog Inputs/Outputs (Menu Index 9.5)

#### 8.11.2.3.1 Output T31 (Menu Index 9.5.1)

##### P 9.5.1.1 T31 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5 (Analog Output)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2019</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>5</td><td>Analog Output</td><td>Configures the terminal as an analog output.</td></tr>
</table>
</div>

##### P 9.5.1.2 T31 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Off)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2284</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.5.1.3 T31 Minimum Value

Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2283</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.1.4 T31 Maximum Value

Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2282</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0403-20.png){width=720px}

<span id="page-404"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.3.2 Input T33 (Menu Index 9.5.2)

##### P 9.5.2.1 T33 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6 (Analog Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2020</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>6</td><td>Analog Input</td><td>Configures the terminal as analog input.</td></tr>
</table>
</div>

##### P 9.5.2.2 T33 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Voltage)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2273</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.5.2.3 T33 Minimum Value

Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2272</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.2.4 T33 Maximum Value

Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2271</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.2.5 T33 Filter Time

Set the filter time for the terminal.

<span id="page-405"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 60000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2270</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.2.6 T33 Live Zero Threshold Value

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2274</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.2.7 T33 Live Zero Timeout Value

Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 60)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2275</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.11.2.3.3 Input T34 (Menu Index 9.5.3)

##### P 9.5.3.1 T34 Terminal Mode

Select the mode for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6 (Analog Input)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2021</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>6</td><td>Analog Input</td><td>Configures the terminal as analog input.</td></tr>
<tr><td>7</td><td>Temperature input</td><td>Configures the terminal as temperature sensor input.</td></tr>
</table>
</div>

##### P 9.5.3.2 T34 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Voltage)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2279</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-406"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Voltage</td><td>Terminal set to voltage mode.</td></tr>
<tr><td>2</td><td>Current</td><td>Terminal set to current mode.</td></tr>
</table>
</div>

##### P 9.5.3.3 T34 Minimum Value

Set the voltage or current representing 0% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2278</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.3.4 T34 Maximum Value

Set the voltage or current representing 100% of the signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2277</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.3.5 T34 Filter Time

Set the filter time for the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 60000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2276</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.3.6 T34 Live Zero Threshold Value

Set the live zero threshold value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-10</td><td><strong>Parameter Type:</strong></td><td>Range (-20 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2280</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.3.7 T34 Live Zero Timeout Value

Set the live zero timeout value for the terminal. The response to a live zero event is defined with parameter Live Zero Response, number 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 60)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2281</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.5.3.8 T34 Temperature Sensor Type

Select which type of temperature sensor is connected to the terminal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No sensor)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1617</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-407"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No sensor</td><td>No sensor selected.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Pt1000 temperature sensor (1kΩ at 0°C ambient).</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td>Ni1000Tk5000 TC5 standard temperature sensor (1kΩ at 0°C ambient).</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td>Ni1000Tk6180 DIN43760 standard temperature sensor (1kΩ at 0°C ambient).</td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td>KTY84-1x0 temperature sensor (1kΩ at 100°C ambient).</td></tr>
<tr><td>8</td><td>KTY84-151</td><td>KTY84-151 temperature sensor (950-1000 Ω at 100°C ambient).</td></tr>
<tr><td>9</td><td>KTY84-152</td><td>KTY84-152 temperature sensor (1000-1050 Ω at 100°C ambient).</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td>KTY81/82-1x0 temperature sensor (1kΩ at 25°C ambient).</td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td>KTY81/82-121 temperature sensor (980-1000 Ω at 25°C ambient).</td></tr>
<tr><td>12</td><td>KTY81/82-122</td><td>KTY81/82-122 temperature sensor (1000-1020 Ω at 25°C ambient).</td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td>KTY81/82-151 temperature sensor (950-1000 Ω at 25°C ambient).</td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td>KTY81/82-152 temperature sensor (1000-1050 Ω at 25°C ambient).</td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td>KTY81/82-2x0 temperature sensor (2kΩ at 25°C ambient).</td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td>KTY81/82-221 temperature sensor (1960-2000 Ω at 25°C ambient).</td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td>KTY81/82-222 temperature sensor (2000-2040 Ω at 25°C ambient).</td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td>KTY81/82-251 temperature sensor (1900-2000 Ω at 25°C ambient).</td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td>KTY81/82-252 temperature sensor (2000-2100 Ω at 25°C ambient).</td></tr>
</table>
</div>

### 8.11.2.4 Group 9.6 Relay Delays

#### 8.11.2.4.1 Group 9.6.1 Relay T2 Delays

##### P 9.6.1.1 Relay T2 Turn-on Delay

Set the turn-on delay for Relay T2. This parameter sets the time the relay takes to turn on after the turn-on signal is sent by switching the Ready Output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1634</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.6.1.2 Relay T2 Turn-off Delay

Set the turn-off delay for Relay T2. This parameter sets the time the relay takes to turn off after the turn-off signal is sent by switching the Ready Output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1635</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0407-11.png){width=720px}

<span id="page-408"></span>

#### 8.11.2.4.2 Group 9.6.2 Relay T5 Delays

##### P 9.6.2.1 Relay T5 Turn-on Delay

Set the turn-on delay for Relay T5. This parameter sets the time the relay takes to turn on after the turn-on signal is sent by switching the Ready Output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1636</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 9.6.2.2 Relay T5 Turn-off Delay

Set the turn-off delay for Relay T5. This parameter sets the time the relay takes to turn off after the turn-off signal is sent by switching the Ready Output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1637</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
