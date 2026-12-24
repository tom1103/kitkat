# 4 Configuration

## 4.1 Overview

The parameters related to functional extensions are in parameter group 9, called I/O. Parameters are dependent on the mounting and appear in the parameter menu after the functional extension has been mounted and wired.

## 4.2 Option Slot Addressing in Systems with Integrated Control

Functional extension options are positioned in the physical slots A, B, C, D, or E, depending on the drive frame as shown in Figure 3. When referred to in the software, the option uses a different name for the software address. The 1st slot position with an installed option is always addressed as 2.01, the 2nd position as 2.02, and so on, regardless of which option slot the 1st option is installed in.

**Table 3: Physical Option Slot and Its Software Address in Systems with Integrated Control**

|**Slots**||**Software**|**address**||
|---|---|---|---|---|
||**2.01**|**2.02**|**2.03**|**2.04**|
|A|A (2.01)|–|–|–|
|C|C (2.01)|–|–|–|
|AB|A (2.01)|B (2.02)|–|–|
|AC|A (2.01)|C (2.02)|–|–|
|CD|C (2.01)|D (2.02)|–|–|
|ABC|A (2.01)|B (2.02)|C (2.03)|–|
|ACD|A (2.01)|C (2.02)|D (2.03)|–|
|CDE|C (2.01)|D (2.02)|E (2.03)|–|
|ACDE|A (2.01)|C (2.02)|D (2.03)|E (2.04)|

<span id="page-14"></span>

![](_img/p0014-01.png){width=682px}

**Figure 3: Option Slot Locations in iC7 Frequency Converters**

## 4.3 Option Slot Addressing in Systems with Modular Control Unit

The physical slots 1 and 2 on the modular control unit are reserved for default control unit components. Functional extension options are positioned in the physical slots A–H as shown in Figure 4.

<span id="page-15"></span>

When referred to in the software, the option uses a different name for the software address. The 1st slot position with an installed option is always addressed as 201, the 2nd position as 202, and so on, regardless of which option slot the 1st option is installed in. Software address 101 is reserved for default control unit components.

**Table 4: Physical Option Slot and Its Software Address in Systems with Modular Control Unit**

|**Software address**|101|101|201|202|203|204|205|206|207|208|
|---|---|---|---|---|---|---|---|---|---|---|
|**Slot**|1|2|A|B|C|D|E|F|G|H|

**Figure 4: Option Slot Locations in Systems with Modular Control Unit**

<span id="page-16"></span>
