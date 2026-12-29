# 8.2 Parameter Descriptions

## 8.2.1 Reading the Parameter Table

The application guide includes parameter overview tables. The following descriptions explain how to read the parameters.

![](../_img/p0119-06.png){width=682px}

**Figure 110: Reading the Parameter Table**

<span id="page-120"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>The parameter index and name. Parameter indices start with a P. Screen indices start with an S.</td><td>2</td><td>The parameter help text which is visible in the control panel and MyDrive® Insight.</td></tr>
<tr><td>3</td><td>The default setting from the factory.<br>If the parameter is a status readout parameter, the default is NA.</td><td>4</td><td>The unit of the parameter.</td></tr>
<tr><td>5</td><td>The data type of the parameter. See 8.2.2 Understanding Data Types.</td><td>6</td><td>The type of parameter. Parameters have either defined ranges of values or selections. See 8.2.3 Understanding Parameter Types.</td></tr>
<tr><td>7</td><td>The access type of the parameter. See 8.2.4 Understanding Access Types.</td><td>8</td><td>The unique parameter number, which is relevant for PLC programming.</td></tr>
</table>
</div>

## 8.2.2 Understanding Data Types

The following table is an overview of the data types used in the iC7 application software.

**Table 68: Overview of data types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data type</strong></th><th><strong>Description</strong></th><th><strong>Size (Bits)</strong></th><th><strong>Range</strong></th></tr>
<tr><td>BOOL</td><td>Boolean</td><td>1</td><td>0–1</td></tr>
<tr><td>INT</td><td>Integer</td><td>16</td><td>-32 768 … 32 767</td></tr>
<tr><td>DINT</td><td>Double integer</td><td>32</td><td>-2 147 483 648 … 2 147 483 647</td></tr>
<tr><td>USINT</td><td>Unsigned short integer</td><td>8</td><td>0–255</td></tr>
<tr><td>UINT</td><td>Unsigned integer</td><td>16</td><td>0–65 535</td></tr>
<tr><td>UDINT</td><td>Unsigned double integer</td><td>32</td><td>0–4 294 967 295</td></tr>
<tr><td>REAL</td><td>Real numbers</td><td>32</td><td>-3.402823466 E+38 (approximately 7 digits) … -1.175494351 E-38 (approximately 7 digits) and +1.175494351 E-38 (approximately 7 digits) … +3.402823466 E+38 (approximately 7 digits)</td></tr>
<tr><td>WORD</td><td>Bit string of length 16</td><td>16</td><td>0–65 535 (16#00–16#FFFF)</td></tr>
<tr><td>STRING</td><td>Sequence of characters</td><td>N/A</td><td>1 byte per character</td></tr>
<tr><td>ULINT</td><td>Unsigned long integer</td><td>64</td><td>0–18 446 744 073 709 551 615</td></tr>
<tr><td>DATE_AND_TIME</td><td>Date and time information</td><td>64</td><td>N/A</td></tr>
</table>
</div>

## 8.2.3 Understanding Parameter Types

The following table lists the different types of parameters.

**Table 69: Parameter Types and Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter Type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Selection</td><td>The parameter provides of a list of value selections.<br>For some parameters, the contents of the list depend on the hardware configuration. In such cases, the selections cannot be shown in the application guide.</td></tr>
<tr><td>Range (0–255)</td><td>The value of the parameter is within the specified range. In this example, the parameter can have any value between 0 and 255.</td></tr>
<tr><td>Range (*–*)</td><td>The value of the parameter can be set within the full range of the data type REAL. See 8.2.2 Under-standing Data Types.</td></tr>
</table>
</div>

![](../_img/p0120-10.png){width=701px}

<span id="page-121"></span>

**Table 69: Parameter Types and Descriptions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter Type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Range (0–*)</td><td>The value of the parameter can be set within the upper range of the data type REAL. See 8.2.2 Under-standing Data Types.</td></tr>
<tr><td>Range (Unit dependent)</td><td>The range depends on the selected unit, and is visible in MyDrive Insight and the control panel.</td></tr>
</table>
</div>

## 8.2.4 Understanding Access Types

The following table lists the different parameter access types.

**Table 70: Parameter Types and Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Access Type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Read/Write</td><td>The parameter information can be read or changed.</td></tr>
<tr><td>Read only</td><td>The parameter information can only be read.</td></tr>
<tr><td>Read/Conditional Write</td><td>The parameter information can be read and changed. The parameter settings cannot be modified when the drive is running. The drive must be coasted to modify parameter values.</td></tr>
</table>
</div>

## 8.2.5 I/O Addressing

The selection numbers for the input/output parameter selection lists consist of the slot number and the terminal number. Basic I/O is in slot 101. For additional I/O options, the slot number is 20X where X depends on the physical placing of the option board in the drive. For details, see the _iC7 Functional Extensions Operating Guide_ .

For example, the selection for Basic I/O T13 Digital Input is 10113 (Slot number 101 - Terminal number 13).

The following table shows the selection numbers for all Basic I/O terminals:

**Table 71: Basic I/O Selections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>Basic I/O T13 Digital Input</td><td>10113</td></tr>
<tr><td>Basic I/O T14 Digital Input</td><td>10114</td></tr>
<tr><td>Basic I/O T15 Digital Input</td><td>10115</td></tr>
<tr><td>Basic I/O T16 Digital Input</td><td>10116</td></tr>
<tr><td>Basic I/O T17 Digital Input</td><td>10117</td></tr>
<tr><td>Basic I/O T18 Digital Input</td><td>10118</td></tr>
<tr><td>Basic I/O Relay T2</td><td>10102</td></tr>
<tr><td>Basic I/O Relay T5</td><td>10105</td></tr>
<tr><td>Basic I/O T15 Digital Output</td><td>10115</td></tr>
<tr><td>Basic I/O T16 Digital Output</td><td>10116</td></tr>
<tr><td>Basic I/O T13 Pulse Input</td><td>10113</td></tr>
<tr><td>Basic I/O T14 Pulse Input</td><td>10114</td></tr>
<tr><td>Basic I/O T15 Pulse Input</td><td>10115</td></tr>
<tr><td>Basic I/O T16 Pulse Input</td><td>10116</td></tr>
<tr><td>Basic I/O T17 Pulse Input</td><td>10117</td></tr>
<tr><td>Basic I/O T18 Pulse Input</td><td>10118</td></tr>
<tr><td>Basic I/O T33 Analog Input</td><td>10133</td></tr>
</table>
</div>

<span id="page-122"></span>

**Table 71: Basic I/O Selections -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>Basic I/O T34 Analog Input</td><td>10134</td></tr>
<tr><td>Basic I/O T15 Pulse Output</td><td>10115</td></tr>
<tr><td>Basic I/O T16 Pulse Output</td><td>10116</td></tr>
<tr><td>Basic I/O T31 Analog Output</td><td>10131</td></tr>
</table>
</div>

The following table shows the selection numbers for the Relay Option OC7R0:

**Table 72: Relay Selections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>[20X] Relay T2</td><td>20X02</td></tr>
<tr><td>[20X] Relay T5</td><td>20X05</td></tr>
<tr><td>[20X] Relay T8</td><td>20X08</td></tr>
</table>
</div>

The following table shows the selection number for the General Purpose I/O OC7C0 option:

**Table 73: General Purpose I/O Selections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>[20X] General Purpose I/O T11 Digital Input</td><td>20X11</td></tr>
<tr><td>[20X] General Purpose I/O T12 Digital Input</td><td>20X12</td></tr>
<tr><td>[20X] General Purpose I/O T13 Digital Input</td><td>20X13</td></tr>
<tr><td>[20X] General Purpose I/O T7 Digital Output</td><td>20X07</td></tr>
<tr><td>[20X] General Purpose I/O T8 Digital Output</td><td>20X08</td></tr>
<tr><td>[20X] General Purpose I/O T2 Analog Input</td><td>20X02</td></tr>
<tr><td>[20X] General Purpose I/O T3 Analog Input</td><td>20X03</td></tr>
<tr><td>[20X] General Purpose I/O T11 Pulse Input</td><td>20X11</td></tr>
<tr><td>[20X] General Purpose I/O T12 Pulse Input</td><td>20X12</td></tr>
<tr><td>[20X] General Purpose I/O T13 Pulse Input</td><td>20X13</td></tr>
<tr><td>[20X] General Purpose I/O T4 Analog Output</td><td>20X04</td></tr>
<tr><td>[20X] General Purpose I/O T7 Pulse Output</td><td>20X07</td></tr>
<tr><td>[20X] General Purpose I/O T8 Pulse Output</td><td>20X08</td></tr>
</table>
</div>

The following table shows the selection numbers for Temperature Measurement OC7T0 option:

**Table 74: Temperature Measurement Selections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>[20X] Temp. Meas. T4</td><td>20X04</td></tr>
<tr><td>[20X] Temp. Meas. T8</td><td>20X08</td></tr>
<tr><td>[20X] Temp. Meas. T12</td><td>20X12</td></tr>
<tr><td>[20X] Temp. Meas. T16</td><td>20X16</td></tr>
<tr><td>[20X] Temp. Meas. T20</td><td>20X20</td></tr>
</table>
</div>

<span id="page-123"></span>

The following table shows the selection numbers for Digital 230 V AC Input OC7D0 option:

**Table 75: Digital 230 V AC Input Selections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>[20X] Digital 230 V AC T1 Digital Input</td><td>20X01</td></tr>
<tr><td>[20X] Digital 230 V AC T2 Digital Input</td><td>20X02</td></tr>
<tr><td>[20X] Digital 230 V AC T3 Digital Input</td><td>20X03</td></tr>
<tr><td>[20X] Digital 230 V AC T4 Digital Input</td><td>20X04</td></tr>
<tr><td>[20X] Digital 230 V AC T5 Digital Input</td><td>20X05</td></tr>
</table>
</div>

The following table shows the selection numbers for fieldbus control and status word bits:

**Table 76: Control and Status Word Selections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>CTW1 Bit 12</td><td>6412</td></tr>
<tr><td>CTW1 Bit 13</td><td>6413</td></tr>
<tr><td>CTW1 Bit 14</td><td>6414</td></tr>
<tr><td>CTW1 Bit 15</td><td>6415</td></tr>
<tr><td>CTW2 Bit 0</td><td>6501</td></tr>
<tr><td>CTW2 Bit 1</td><td>6502</td></tr>
<tr><td>CTW2 Bit 2</td><td>6503</td></tr>
<tr><td>CTW2 Bit 3</td><td>6504</td></tr>
<tr><td>CTW2 Bit 4</td><td>6505</td></tr>
<tr><td>CTW2 Bit 5</td><td>6506</td></tr>
<tr><td>CTW2 Bit 6</td><td>6507</td></tr>
<tr><td>CTW2 Bit 7</td><td>6508</td></tr>
<tr><td>CTW2 Bit 8</td><td>6509</td></tr>
<tr><td>CTW2 Bit 9</td><td>6510</td></tr>
<tr><td>CTW2 Bit 10</td><td>6511</td></tr>
<tr><td>CTW2 Bit 11</td><td>6512</td></tr>
<tr><td>CTW2 Bit 12</td><td>6513</td></tr>
<tr><td>CTW2 Bit 13</td><td>6514</td></tr>
<tr><td>CTW2 Bit 14</td><td>6515</td></tr>
<tr><td>CTW2 Bit 15</td><td>6516</td></tr>
<tr><td>STW1 bit 14</td><td>6614</td></tr>
<tr><td>STW1 bit 15</td><td>6615</td></tr>
<tr><td>STW2 bit 0</td><td>6701</td></tr>
<tr><td>STW2 bit 1</td><td>6701</td></tr>
<tr><td>STW2 bit 2</td><td>6701</td></tr>
<tr><td>STW2 bit 3</td><td>6701</td></tr>
</table>
</div>

<span id="page-124"></span>

**Table 76: Control and Status Word Selections -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>STW2 bit 4</td><td>6701</td></tr>
<tr><td>STW2 bit 5</td><td>6701</td></tr>
<tr><td>STW2 bit 6</td><td>6701</td></tr>
<tr><td>STW2 bit 7</td><td>6701</td></tr>
<tr><td>STW2 bit 8</td><td>6701</td></tr>
<tr><td>STW2 bit 9</td><td>6701</td></tr>
<tr><td>STW2 bit 10</td><td>6701</td></tr>
<tr><td>STW2 bit 11</td><td>6701</td></tr>
<tr><td>STW2 bit 12</td><td>6701</td></tr>
<tr><td>STW2 bit 13</td><td>6701</td></tr>
<tr><td>STW2 bit 14</td><td>6701</td></tr>
<tr><td>STW2 bit 15</td><td>6701</td></tr>
</table>
</div>

The following table shows the selection numbers for Logic virtual digital I/Os:

**Table 77: Logic Virtual Digital I/O Selections**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Number</strong></th></tr>
<tr><td>Logic Digital I/O 1</td><td>8101</td></tr>
<tr><td>Logic Digital I/O 2</td><td>8102</td></tr>
<tr><td>Logic Digital I/O 3</td><td>8103</td></tr>
<tr><td>Logic Digital I/O 4</td><td>8104</td></tr>
</table>
</div>
