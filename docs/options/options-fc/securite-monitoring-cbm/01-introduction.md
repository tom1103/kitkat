# 1 Introduction

## 1.1 Purpose of the Guide

This guide provides information on working with condition-based monitoring parameters on VLT® FC series drives.

The guide provides an overview of parameters and value ranges for operating the drive. Installation and operating instructions are not in scope for this guide.

## 1.2 Intended Audience

The intended audience of this guide is trained personnel, automation engineers, and programmers with experience in operating with parameters, and with basic knowledge of Danfoss AC drives.

## 1.3 Safety Symbols

The following symbols are used in this guide:

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

Indicates information considered important, but not hazard-related (for example, messages relating to property damage).

## 1.4 Additional Resources

Additional resources are available for better understanding of related information.

Technical documentation for various product options is available at <u>[www.danfoss.com.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

## 1.5 Reading the Parameter Table

This programming guide includes parameter and options tables. These descriptions explain how to read the parameter and options tables.

||2|3<br>346.10|
|---|---|---|
|1||30bu|
|4|5|6<br>e|

**Figure 1: Parameter Table Overview**

<span id="page-10"></span>

- **1** Indicates the factory setting

- **3** Indicates the manner of parameter setups. _All setups_ means that the parameter can be set individually in each of the 4 setups. For example, 1 single parameter can have 4 different data values. _1 setup_ indicates that the data value is the same in all setups.

- **5** Indicates the different data types for the parameters.

- **2** Indicates whether the parameter type is option or range.

- **4** Reference to the conversion index. Parameter values are transferred as whole numbers only. Conversion factors are therefore used to transfer decimals. If a value is transferred as 100 and a conversion index of -1, the real value is 10.0. See Table 1 for more details.

   - Indicates whether the parameter value can be changed while the drive is in operation. _False_ indicates that the drive must be stopped before a change can be made.

- **6**

**Table 1: Conversion Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Conversion index</strong></th><th><strong>Conversion factor</strong></th></tr>
<tr><td>100</td><td>1</td></tr>
<tr><td>75</td><td>3600000</td></tr>
<tr><td>74</td><td>3600</td></tr>
<tr><td>70</td><td>60</td></tr>
<tr><td>67</td><td>1/60</td></tr>
<tr><td>6</td><td>1000000</td></tr>
<tr><td>5</td><td>100000</td></tr>
<tr><td>4</td><td>10000</td></tr>
<tr><td>3</td><td>1000</td></tr>
<tr><td>2</td><td>100</td></tr>
<tr><td>1</td><td>10</td></tr>
<tr><td>0</td><td>1</td></tr>
<tr><td>-1</td><td>0.1</td></tr>
<tr><td>-2</td><td>0.01</td></tr>
<tr><td>-3</td><td>0.001</td></tr>
<tr><td>-4</td><td>0.0001</td></tr>
<tr><td>-5</td><td>0.00001</td></tr>
<tr><td>-6</td><td>0.000001</td></tr>
</table>
</div>

**Table 2: Data type**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data type</strong></th><th><strong>Description</strong></th><th><strong>Type</strong></th></tr>
<tr><td>2</td><td>Integer 8</td><td>Int8</td></tr>
<tr><td>3</td><td>Integer 16</td><td>Int16</td></tr>
<tr><td>4</td><td>Integer 32</td><td>Int32</td></tr>
<tr><td>5</td><td>Unsigned 8</td><td>Uint8</td></tr>
<tr><td>6</td><td>Unsigned 16</td><td>Uint16</td></tr>
<tr><td>7</td><td>Unsigned 32</td><td>Uint32</td></tr>
<tr><td>9</td><td>Visible string</td><td>VisStr</td></tr>
<tr><td>33</td><td>Normalized value 2 bytes</td><td>N2</td></tr>
</table>
</div>

<span id="page-11"></span>

**Table 2: Data type - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data type</strong></th><th><strong>Description</strong></th><th><strong>Type</strong></th></tr>
<tr><td>35</td><td>Bit sequence of 16 boolean variables</td><td>V2</td></tr>
<tr><td>54</td><td>Time difference w/o date</td><td>TimD</td></tr>
</table>
</div>

<span id="page-12"></span>
