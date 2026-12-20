# Group 9 I/O

## I/O Overview

The parameter group 9 I/O contains the parameters for the hardware configuration of the I/Os, such as terminal modes, filtering of the electrical signals, and signal ranges.

This application guide contains only the parameter descriptions for the Integrated I/O. The parameter information for option boards such as the Encoder/Resolver Option OC7M0 can be found in the _iC7 Functional Extensions Operating Guide_ .

<span id="page-317"></span>

## Group 9.3 Integrated I/O Status

#### P 9.3.1 Digital Input Status

Shows the digital input I/O word. Each bit represents the status of a digital input.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1614|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 47: I/O Digital Input Status Bits**

|**Bit**|**Description**|
|---|---|
|00|DigIn13|
|01|DigIn14|
|02|DigIn15|
|03|DigIn16|
|04|DigIn17|
|05|DigIn18|
|06–15|Not used|

#### P 9.3.2 Digital Output Status

Shows the digital output I/O word. Each bit represents a requested value assigned to a digital output.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1615|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 48: I/O Digital Output Status Bits**

|**Bit**|**Description**|
|---|---|
|00–01|Not used|
|02|DigOut15|
|03|DigOut16|
|04–11|Not used|
|12|Relay02|
|13|Relay05|
|14–15|Not used|

#### P 9.3.3 T31 Analog Output Value

Shows the requested value assigned to the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|1613|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../_img/p0317-15.png){width=720px}

<span id="page-318"></span>

#### P 9.3.4 T33 Analog Input Value

Shows the actual value of the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|1611|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 9.3.5 T34 Analog Input Value

Shows the actual value of the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|1612|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 9.3.6 T34 Temperature Value

Shows the measured temperature of the terminal.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1616|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## Group 9.4 Digital Inputs/Outputs

### Group 9.4.1 General Settings

#### P 9.4.1.1 Digital Input Logic

Set the operating logic for all digital inputs.

|**Default Value:**|2 (PNP mode)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2261|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|NPN mode|Open collector sink (NPN).|
|2|PNP mode|Open collector source (PNP).|

### Group 9.4.2 Input T13

#### P 9.4.2.1 T13 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|3 (Digital input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2015|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-319"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|3|Digital input|The terminal is configured as boolean input (true/false).|
|4|Pulse input|The terminal is configured as pulse input. The frequency|
|||represents an analog value.|

#### P 9.4.2.2 T13 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2291|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### P 9.4.2.3 T13 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 63.50)|
|---|---|---|---|
|**Parameter Number:**|2285|**Unit:**|μs|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.2.4 T13 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 127.00)|
|---|---|---|---|
|**Parameter Number:**|2024|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.2.5 T13 Reaction Time

Select the reaction time for the debounce filter.

|**Default Value:**|0 (Standard reaction time (1ms tick))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2025|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Standard reaction time (1ms tick)|Use the digital input in the same way as other inputs.|
|1|Fast reaction time (0.5µs tick)|Enables a fast reaction time for a certain event via digital input.|

![](../_img/p0319-18.png){width=720px}

<span id="page-320"></span>

#### P 9.4.2.6 T13 Pulse Trigger Mode

Select the trigger mode for the digital pulse input.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2026|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No event trigger.|
|1|Rising Edge|Trigger an event at the rising edge.|
|2|Falling Edge|Trigger an event at the falling edge.|
|3|Both Edges|Trigger an event at both the rising and falling edges.|

#### P 9.4.2.7 T13 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2027|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.2.8 T13 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

|**Default Value:**|110000|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2028|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.4.3 Input T14

#### P 9.4.3.1 T14 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|3 (Digital input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2016|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|3|Digital input|The terminal is configured as boolean input (true/false).|
|4|Pulse input|The terminal is configured as pulse input. The frequency|
|||represents an analog value.|

#### P 9.4.3.2 T14 Signal Inversion

<span id="page-321"></span>

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2292|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### P 9.4.3.3 T14 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 63.50)|
|---|---|---|---|
|**Parameter Number:**|2286|**Unit:**|μs|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.3.4 T14 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 127.00)|
|---|---|---|---|
|**Parameter Number:**|2029|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.3.5 T14 Reaction Time

Select the reaction time for the debounce filter.

|**Default Value:**|0 (Standard reaction time (1ms tick))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2030|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Standard reaction time (1ms tick)|Use the digital input in the same way as other inputs.|
|1|Fast reaction time (0.5µs tick)|Enables a fast reaction time for a certain event via digital input.|

#### P 9.4.3.6 T14 Pulse Trigger Mode

Select the trigger mode for the digital pulse input.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2031|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-322"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No event trigger.|
|1|Rising Edge|Trigger an event at the rising edge.|
|2|Falling Edge|Trigger an event at the falling edge.|
|3|Both Edges|Trigger an event at both the rising and falling edges.|

#### P 9.4.3.7 T14 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2032|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.3.8 T14 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

|**Default Value:**|110000|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2033|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.4.4 Input/Output T15

#### P 9.4.4.1 T15 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|3 (Digital input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2022|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|1|Digital Output|Configures the terminal as boolean output true/false.|
|2|Pulse Output|Configures the terminal as analog output based on pulse<br>frequency.|
|3|Digital input|The terminal is configured as boolean input (true/false).|
|4|Pulse input|The terminal is configured as pulse input. The frequency<br>represents an analog value.|

#### P 9.4.4.2 T15 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2295|**Unit:**|–|

![](../_img/p0322-17.png){width=701px}

<span id="page-323"></span>

|**Data Type:**|UINT|**Access Type:**|Read/Write|
|---|---|---|---|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**||
|0|Non-Inverted|The signal is not inverted.||
|1<br>9.4.4.3 T15 Fast De<br>et the fast debounce|Inverted<br>bounce Filtering Time<br>filtering time for the terminal.|The signal is logically inverted.||
|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 63.50)|
|**Parameter Number:**|2289|**Unit:**|μs|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

#### P 9.4.4.3 T15 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

#### P 9.4.4.4 T15 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 127.00)|
|---|---|---|---|
|**Parameter Number:**|2297|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.4.5 T15 Reaction Time

Select the reaction time for the debounce filter.

|**Default Value:**|0 (Standard reaction time (1ms tick))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2299|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Standard reaction time (1ms tick)|Use the digital input in the same way as other inputs.|
|1|Fast reaction time (0.5µs tick)|Enables a fast reaction time for a certain event via digital input.|

#### P 9.4.4.6 T15 Pulse Trigger Mode

Select the trigger mode for the digital pulse input.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2044|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-324"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No event trigger.|
|1|Rising Edge|Trigger an event at the rising edge.|
|2|Falling Edge|Trigger an event at the falling edge.|
|3|Both Edges|Trigger an event at both the rising and falling edges.|

#### P 9.4.4.7 T15 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2045|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.4.8 T15 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

|**Default Value:**|110000|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2046|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.4.9 T15 Digital Output Logic

Select the operating logic for the digital output.

|**Default Value:**|0 (Tri state)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2047|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Tri state|Disable output (high impedance).|
|1|Open collector sink (NPN)|Open collector sink (NPN).|
|2|Open collector source (PNP)|Open collector source (PNP).|
|3|Push pull|Terminal can both sink and source.|

#### P 9.4.4.10 T15 Pulse Out Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|2048|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.4.11 T15 Pulse Out Max. Frequency

Set the frequency representing 100% of the signal.

<span id="page-325"></span>

|**Default Value:**|100000|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|2049|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.4.5 Input/Output T16

#### P 9.4.5.1 T16 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|3 (Digital input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2298|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|1|Digital Output|Configures the terminal as boolean output true/false.|
|2|Pulse Output|Configures the terminal as analog output based on pulse<br>frequency.|
|3|Digital input|The terminal is configured as boolean input (true/false).|
|4|Pulse input|The terminal is configured as pulse input. The frequency<br>represents an analog value.|

#### P 9.4.5.2 T16 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2296|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### P 9.4.5.3 T16 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 63.50)|
|---|---|---|---|
|**Parameter Number:**|2290|**Unit:**|μs|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.5.4 T16 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

<span id="page-326"></span>

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 127.00)|
|---|---|---|---|
|**Parameter Number:**|2260|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.5.5 T16 Reaction Time

Select the reaction time for the debounce filter.

|**Default Value:**|0 (Standard reaction time (1ms tick))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2052|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Standard reaction time (1ms tick)|Use the digital input in the same way as other inputs.|
|1|Fast reaction time (0.5µs tick)|Enables a fast reaction time for a certain event via digital input.|

#### P 9.4.5.6 T16 Pulse Trigger Mode

Select the trigger mode for the digital pulse input.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2053|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No event trigger.|
|1|Rising Edge|Trigger an event at the rising edge.|
|2|Falling Edge|Trigger an event at the falling edge.|
|3|Both Edges|Trigger an event at both the rising and falling edges.|

#### P 9.4.5.7 T16 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2054|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.5.8 T16 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

|**Default Value:**|110000|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2055|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../_img/p0326-18.png){width=701px}

<span id="page-327"></span>

#### P 9.4.5.9 T16 Digital Output Logic

Select the operating logic for the digital output.

|**Default Value:**|0 (Tri state)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2056|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Tri state|Disable output (high impedance).|
|1|Open collector sink (NPN)|Open collector sink (NPN).|
|2|Open collector source (PNP)|Open collector source (PNP).|
|3|Push pull|Terminal can both sink and source.|

#### P 9.4.5.10 T16 Pulse Out Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|2051|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.5.11 T16 Pulse Out Max. Frequency

Set the frequency representing 100% of the signal.

|**Default Value:**|100000|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|2050|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.4.6 Input T17

#### P 9.4.6.1 T17 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|3 (Digital input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2017|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|3|Digital input|The terminal is configured as boolean input (true/false).|
|4|Pulse input|The terminal is configured as pulse input. The frequency|
|||represents an analog value.|

#### P 9.4.6.2 T17 Signal Inversion

<span id="page-328"></span>

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2293|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### P 9.4.6.3 T17 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 63.50)|
|---|---|---|---|
|**Parameter Number:**|2287|**Unit:**|μs|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.6.4 T17 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 127.00)|
|---|---|---|---|
|**Parameter Number:**|2034|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.6.5 T17 Reaction Time

Select the reaction time for the debounce filter.

|**Default Value:**|0 (Standard reaction time (1ms tick))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2035|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Standard reaction time (1ms tick)|Use the digital input in the same way as other inputs.|
|1|Fast reaction time (0.5µs tick)|Enables a fast reaction time for a certain event via digital input.|

#### P 9.4.6.6 T17 Pulse Trigger Mode

Select the trigger mode for the digital pulse input.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2036|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-329"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No event trigger.|
|1|Rising Edge|Trigger an event at the rising edge.|
|2|Falling Edge|Trigger an event at the falling edge.|
|3|Both Edges|Trigger an event at both the rising and falling edges.|

#### P 9.4.6.7 T17 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2037|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.6.8 T17 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

|**Default Value:**|110000|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2038|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.4.7 Input T18

#### P 9.4.7.1 T18 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|3 (Digital input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2018|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|3|Digital input|The terminal is configured as boolean input (true/false).|
|4|Pulse input|The terminal is configured as pulse input. The frequency|
|||represents an analog value.|

#### P 9.4.7.2 T18 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2294|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-330"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### P 9.4.7.3 T18 Fast Debounce Filtering Time

Set the fast debounce filtering time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 63.50)|
|---|---|---|---|
|**Parameter Number:**|2288|**Unit:**|μs|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.7.4 T18 Standard Debounce Filtering Time

Set the standard debounce filtering time for the terminal.

|**Default Value:**|5.00|**Parameter Type:**|Range (0.00 — 127.00)|
|---|---|---|---|
|**Parameter Number:**|2039|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.7.5 T18 Reaction Time

Select the reaction time for the debounce filter.

|**Default Value:**|0 (Standard reaction time (1ms tick))|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2040|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Standard reaction time (1ms tick)|Use the digital input in the same way as other inputs.|
|1|Fast reaction time (0.5µs tick)|Enables a fast reaction time for a certain event via digital input.|

#### P 9.4.7.6 T18 Pulse Trigger Mode

Select the trigger mode for the digital pulse input.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2041|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No event trigger.|
|1|Rising Edge|Trigger an event at the rising edge.|
|2|Falling Edge|Trigger an event at the falling edge.|
|3|Both Edges|Trigger an event at both the rising and falling edges.|

![](../_img/p0330-18.png){width=701px}

<span id="page-331"></span>

#### P 9.4.7.7 T18 Pulse Min. Frequency

Set the frequency representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2042|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.4.7.8 T18 Pulse Max. Frequency

Set the frequency representing 100% of the signal.

|**Default Value:**|110000|**Parameter Type:**|Range (0 — 110000)|
|---|---|---|---|
|**Parameter Number:**|2043|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 9.5 Analog Inputs/Outputs

### Group 9.5.1 Output T31

#### P 9.5.1.1 T31 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|5 (Analog Output)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2019|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|5|Analog Output|Configures the terminal as an analog output.|

#### P 9.5.1.2 T31 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2284|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

#### P 9.5.1.3 T31 Minimum Value

Set the voltage or current representing 0% of the signal.

<span id="page-332"></span>

|**Default Value:**|–|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|2283|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.5.1.4 T31 Maximum Value

Set the voltage or current representing 100% of the signal.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|2282|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.5.2 Input T33

#### P 9.5.2.1 T33 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|6 (Analog Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2020|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|6|Analog Input|Configures the terminal as analog input.|

#### P 9.5.2.2 T33 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

|**Default Value:**|1 (Voltage)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2273|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Voltage|Terminal set to voltage mode.|
|2|Current|Terminal set to current mode.|

#### P 9.5.2.3 T33 Minimum Value

Set the voltage or current representing 0% of the signal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|2272|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.5.2.4 T33 Maximum Value

<span id="page-333"></span>

Set the voltage or current representing 100% of the signal.

|**Default Value:**<br>10|**Parameter Type:**|Range (0 — 20)|
|---|---|---|
|**Parameter Number:**<br>2271|**Unit:**|–|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|
|9.5.2.5 T33 Filter Time<br>et the filter time for the terminal.<br>**Default Value:**<br>–|**Parameter Type:**|Range (0.00 — 60000.00)|
|**Parameter Number:**<br>2270|**Unit:**|ms|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

#### P 9.5.2.5 T33 Filter Time

Set the filter time for the terminal.

#### P 9.5.2.6 T33 Live Zero Threshold Value

Set the live zero threshold value for the terminal.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 10)|
|---|---|---|
|**Parameter Number:**<br>2274|**Unit:**|–|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

#### P 9.5.2.7 T33 Live Zero Timeout Value

Set the live zero timeout value for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 60)|
|---|---|---|---|
|**Parameter Number:**|2275|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.5.3 Input T34

#### P 9.5.3.1 T34 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|6 (Analog Input)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2021|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|6|Analog Input|Configures the terminal as analog input.|
|7|Temperature input|Configures the terminal as temperature sensor input.|

#### P 9.5.3.2 T34 Terminal Type

Select the type of the terminal. If voltage is selected, the unit is V. If current is selected, the unit is mA.

|**Default Value:**<br>2 (Current)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-334"></span>

|**Parameter Number:**|2279|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**||
|1|Voltage|Terminal set to voltage mode.||
|2<br>9.5.3.3 T34 Minimu<br>et the voltage or curre|Current<br>m Value<br>nt representing 0% of the signal.|Terminal set to current mode.||
|**Default Value:**|4|**Parameter Type:**|Range (0 — 20)|
|**Parameter Number:**|2278|**Unit:**|–|
|**Data Type:**<br>9.5.3.4 T34 Maximu<br>et the voltage or curre|REAL<br>m Value<br>nt representing 100% of the signal.|**Access Type:**|Read/Write|
|**Default Value:**|20|**Parameter Type:**|Range (0 — 20)|
|**Parameter Number:**|2277|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

#### P 9.5.3.3 T34 Minimum Value

Set the voltage or current representing 0% of the signal.

#### P 9.5.3.4 T34 Maximum Value

Set the voltage or current representing 100% of the signal.

#### P 9.5.3.5 T34 Filter Time

Set the filter time for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — 60000.00)|
|---|---|---|---|
|**Parameter Number:**|2276|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.5.3.6 T34 Live Zero Threshold Value

Set the live zero threshold value for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10)|
|---|---|---|---|
|**Parameter Number:**|2280|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.5.3.7 T34 Live Zero Timeout Value

Set the live zero timeout value for the terminal.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 60)|
|---|---|---|---|
|**Parameter Number:**|2281|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.5.3.8 T34 Temperature Sensor Type

Select which type of temperature sensor is connected to the terminal.

<span id="page-335"></span>

|**Default Value:**|0 (No sensor)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1617|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|1|Pt100|Pt100 temperature sensor (100 Ω at 0°C ambient).|
|4|Pt1000|Pt1000 temperature sensor (1kΩ at 0°C ambient).|
|5|Ni1000Tk5000|Ni1000Tk5000 TC5 standard temperature sensor (1kΩ at 0°C<br>ambient).|
|6|Ni1000Tk6180|Ni1000Tk6180 DIN43760 standard temperature sensor (1kΩ at 0°C<br>ambient).|
|7|KTY84-1x0|KTY84-1x0 temperature sensor (1kΩ at 100°C ambient).|
|8|KTY84-151|KTY84-151 temperature sensor (950-1000 Ω at 100°C ambient).|
|9|KTY84-152|KTY84-152 temperature sensor (1000-1050 Ω at 100°C ambient).|
|10|KTY81/82-1x0|KTY81/82-1x0 temperature sensor (1kΩ at 25°C ambient).|
|11|KTY81/82-121|KTY81/82-121 temperature sensor (980-1000 Ω at 25°C ambient).|
|12|KTY81/82-122|KTY81/82-122 temperature sensor (1000-1020 Ω at 25°C ambient).|
|13|KTY81/82-151|KTY81/82-151 temperature sensor (950-1000 Ω at 25°C ambient).|
|14|KTY81/82-152|KTY81/82-152 temperature sensor (1000-1050 Ω at 25°C ambient).|
|15|KTY81/82-2x0|KTY81/82-2x0 temperature sensor (2kΩ at 25°C ambient).|
|16|KTY81/82-221|KTY81/82-221 temperature sensor (1960-2000 Ω at 25°C ambient).|
|17|KTY81/82-222|KTY81/82-222 temperature sensor (2000-2040 Ω at 25°C ambient).|
|18|KTY81/82-251|KTY81/82-251 temperature sensor (1900-2000 Ω at 25°C ambient).|
|19|KTY81/82-252|KTY81/82-252 temperature sensor (2000-2100 Ω at 25°C ambient).|

#### P 9.5.3.9 T34 Temperature Connection Type

Type of connection for the sensor.

|**Default Value:**|0 (No sensor)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1618|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No sensor|No sensor selected.|
|2|2-wire|2-wire connection to sensor.|

#### P 9.5.3.10 T34 Temperature Calibration Offset

<span id="page-336"></span>

Set the calibration offset for temperature input 34.

|**Default Value:**|–|**Parameter Type:**|Range (-50 — 50)|
|---|---|---|---|
|**Parameter Number:**|6587|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 9.6 Relay Delays

Delays can be configured for the activation and deactivation of the relays. A delay is useful when there are several panels made up of discrete components, or as a filter to ensure that the signal that triggers the relay is stable before the relay responds. The trigger signal must be active for the duration of the on delay before the relay activates, and inactive for the duration of the off delay before the relay deactivates.

![](../_img/p0336-05.png){width=682px}

**Figure 96: Relay On Delay**

![](../_img/p0336-07.png){width=682px}

**Figure 97: Relay Off Delay**

Group 9.6.1 Relay T2 Delays

P 9.6.1.1 Relay T2 Turn-on Delay

Set the turn-on delay for Relay T2. This parameter sets the time the relay takes to turn on after the turn-on signal is sent by switching the Ready Output.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 3600)|
|---|---|---|---|
|**Parameter Number:**|1634|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 9.6.1.2 Relay T2 Turn-off Delay

<span id="page-337"></span>

Set the turn-off delay for Relay T2. This parameter sets the time the relay takes to turn off after the turn-off signal is sent by switching the Ready Output.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 3600)|
|---|---|---|---|
|**Parameter Number:**|1635|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 9.6.2 Relay T5 Delays

#### P 9.6.2.1 Relay T5 Turn-on Delay

Set the turn-on delay for Relay T5. This parameter sets the time the relay takes to turn on after the turn-on signal is sent by switching the Ready Output.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 3600)|
|---|---|---|---|
|**Parameter Number:**|1636|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 9.6.2.2 Relay T5 Turn-off Delay

Set the turn-off delay for Relay T5. This parameter sets the time the relay takes to turn off after the turn-off signal is sent by switching the Ready Output.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 3600)|
|---|---|---|---|
|**Parameter Number:**|1637|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
