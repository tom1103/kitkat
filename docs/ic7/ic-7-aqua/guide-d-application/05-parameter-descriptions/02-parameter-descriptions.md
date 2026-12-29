# Parameter Descriptions

## Reading the Parameter Table

The application guide includes parameter overview tables. The following descriptions explain how to read the parameters.

<span id="page-92"></span>

![](../_img/p0092-01.png){width=682px}

**Figure 75: Reading the Parameter Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>The parameter index and name. Parameter indices start with a P. Screen indices start with an S.</td><td>2</td><td>The parameter help text which is visible in the control panel and MyDrive® Insight.</td></tr>
<tr><td>3</td><td>The default setting from the factory.<br>If the parameter is a status readout parameter, the default is NA.</td><td>4</td><td>The unit of the parameter.</td></tr>
<tr><td>5</td><td>The data type of the parameter. See Understanding Data Types.</td><td>6</td><td>The type of parameter. Parameters have either defined ranges of values or selections. See Understanding Parameter Types.</td></tr>
<tr><td>7</td><td>The access type of the parameter. See Understanding Access Types.</td><td>8</td><td>The unique parameter number, which is relevant for PLC programming.</td></tr>
</table>
</div>

## Understanding Data Types

The following table is an overview of the data types used in the iC7 application software.

**Table 22: Overview of data types**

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
<tr><td>DWORD</td><td>Bit string of length 32</td><td>32</td><td>0–4 294 967 295 (32#00000000-32#FFFFFFFF)</td></tr>
<tr><td>STRING</td><td>Sequence of characters</td><td>N/A</td><td>1 byte per character</td></tr>
<tr><td>ULINT</td><td>Unsigned long integer</td><td>64</td><td>0–18 446 744 073 709 551 615</td></tr>
<tr><td>DATE_AND_TIME</td><td>Date and time information</td><td>64</td><td>N/A</td></tr>
</table>
</div>

## Understanding Parameter Types

The following table lists the different types of parameters.

<span id="page-93"></span>

**Table 23: Parameter Types and Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter Type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Selection</td><td>The parameter provides of a list of value selections.<br>For some parameters, the contents of the list depend on the hardware configuration. In such cases, the selections cannot be shown in the application guide.</td></tr>
<tr><td>Range (0–255)</td><td>The value of the parameter is within the specified range. In this example, the parameter can have any value between 0 and 255.</td></tr>
<tr><td>Range (*–*)</td><td>The value of the parameter can be set within the full range of the data type REAL. See Understand-ing Data Types.</td></tr>
<tr><td>Range (0–*)</td><td>The value of the parameter can be set within the upper range of the data type REAL. See Under-standing Data Types.</td></tr>
<tr><td>Range (Unit dependent)</td><td>The range depends on the selected unit, and is visible in MyDrive Insight and the control panel.</td></tr>
</table>
</div>

## Understanding Access Types

The following table lists the different parameter access types.

**Table 24: Parameter Types and Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Access Type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Read/Write</td><td>The parameter information can be read or changed.</td></tr>
<tr><td>Read only</td><td>The parameter information can only be read.</td></tr>
<tr><td>Read/Conditional Write</td><td>The parameter information can be read and changed. The parameter settings cannot be modified when the drive is running. The drive must be coasted to modify parameter values.</td></tr>
</table>
</div>
