# 12 How to Order

## 12.1 Selecting the Frequency Converter

###### Prerequisites:

When selecting a frequency converter, always consider the load conditions of the application first. Selecting the optimum rating requires knowledge about the load profile of the system, for example, the motor current and power, application load characteristics, and operational conditions. For more information about load profiles, see 5.8.1 <u>Load Profile Overview.</u>

When selecting a frequency converter, follow these steps to ensure that the drive fulfills the installation and application requirements.

1. Select a power unit and power hardware that match the installation and application requirements.

2. Select control options, functional extensions, communication interfaces, and control panels.

IMPORTANT: The functional extension option selection determines the control board option. For example:

   - ¢ If +CBXX in slot B is selected for frame FA02–FA05, frame FA02a–FA05a with the standard control board (B5S, B5E) is shipped. If any other selection is made, the deeper frame variant FA02b–FA05b with the advanced control board (A5S, A5E) is shipped.

   - ¢ If +CCXX in slot C is selected for frame FA06–FA12/FK03–FK12/FB03–FB12, the drive is shipped with the standard control board (B5S, B5E). If any other selection is made, the drive is shipped with the advanced control board (A5S, A5E).

3. Select application software and additional features and/or functionality, if needed.

It is also possible to select filters, accessories, and Danfoss DrivePro® services. For more information, see the ordering site at <u>[https://www.danfoss.com.](https://www.danfoss.com)</u>

## 12.2 Model Code

### 12.2.1 Overview

The configuration of the drive is reflected in the model code. The model code can be used to identify the specific drive configuration and its built-in features.

A model code may look like the following example: **iC7-30FA3N04-38A0E20F1+ALDC+BAMR+BDBA+BEG1+BF20+CAC0+DAAQ**

The model code in the example contains the following elements:

**Table 94: Example of a Final Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Model code</strong></th><th><strong>Function</strong></th></tr>
<tr><td>iC7-30</td><td>Product group: iC7-30</td></tr>
<tr><td>FA</td><td>Product category: Freq. converter, air-cooled</td></tr>
<tr><td>3N</td><td>Product type: 3~ (3 phase power supply)</td></tr>
<tr><td>04</td><td>Mains voltage: 380–480 V AC</td></tr>
<tr><td>38A0</td><td>Current rating: 38 A</td></tr>
<tr><td>E20</td><td>Protection rating: IP20/UL Open Type</td></tr>
<tr><td>F1</td><td>EMC category: C1 &amp; C2 category (built-in EMC filter)</td></tr>
<tr><td>+ALDC</td><td>DC terminals</td></tr>
</table>
</div>

<span id="page-189"></span>

**Table 94: Example of a Final Model Code -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Model code</strong></th><th><strong>Function</strong></th></tr>
<tr><td>+BAMR</td><td>Modbus RTU OC7MR</td></tr>
<tr><td>+BDBA</td><td>Standard I/O: 4xDI, 2xDI/O, 2xAI, 1xAO, 2xRO</td></tr>
<tr><td>+BEG1</td><td>Safe Torque Off, Internal diagnostics, not upgradable</td></tr>
<tr><td>+BF20</td><td>Control Panel 2.8 OPX20</td></tr>
<tr><td>+CAC0</td><td>General Purpose I/O OC7C0 in slot A</td></tr>
<tr><td>+DAAQ</td><td>iC7-Aqua</td></tr>
</table>
</div>

The model code is made up of a mandatory section that describes the basic power hardware (22 characters), and a section that indicates other feature categories (identified as a "Plus code"). Selections in the mandatory part of the model code have fixed positions.

**Table 95: Mandatory Elements in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Position</strong></th><th><strong>Example</strong></th><th><strong>Function</strong></th></tr>
<tr><td>1–6</td><td>iC7-30</td><td>Product group</td></tr>
<tr><td>7–8</td><td>FA</td><td>Product category</td></tr>
<tr><td>9–10</td><td>3N</td><td>Product type</td></tr>
<tr><td>11–12</td><td>04</td><td>Mains voltage</td></tr>
<tr><td>14–17</td><td>38A0</td><td>Current rating</td></tr>
<tr><td>18–20</td><td>E20</td><td>Protection rating</td></tr>
<tr><td>21–22</td><td>F1</td><td>EMC category</td></tr>
</table>
</div>

Further selections are indicated as fixed character strings with a plus sign (+) as the separator between each feature-specific string. The first 2 characters after the plus sign indicate the feature group, and the remaining characters indicate the selection. When configured, the codes are listed in alphabetical order. A standard selection is defined for the products, which is indicated in this guide in **bold** text, and is not shown in the model code. Only if another selection is made, it is shown in the model code.

The feature category groups are introduced in <u>Table 96.</u>

**Table 96: Plus Code Groups in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Plus code group</strong></th><th><strong>Description</strong></th></tr>
<tr><td>+Axxx</td><td>Optional power hardware features</td></tr>
<tr><td>+Bxxx</td><td>Control hardware</td></tr>
<tr><td>+Cxxx</td><td>Control options</td></tr>
<tr><td>+Dxxx</td><td>Application software and additional functionality</td></tr>
<tr><td>+Exxx</td><td>Customized settings (for reference only)</td></tr>
</table>
</div>

For more information about the general dependencies in model code plus code groups, see the dedicated sections for each plus code group. In the sections describing each of the plus code groups, the following symbols are used to indicate availability:

- **X** indicates a standard selection.

- **O** indicates an optional selection.

- A dash ( **–** ) indicates that the selection is not available.

<span id="page-190"></span>

The dependencies are not described in full detail, but the configurator at <u>[store.danfoss.com](https://store.danfoss.com)</u> supports the correct selections for frequency converters.

### 12.2.2 Power Hardware

When ordering a drive, a selection must be made for each of the mandatory elements. The available selections are shown for each frame in Table 97, Table 98, Table 99, and Table 100.

##### 6-pulse drives

**Table 97: Mandatory Power Hardware Elements for IP20/UL Open Type Drives (FA02–FA12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Element</strong></th><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>FA02–FA05</strong></th><th><strong>FA06–FA08</strong></th><th><strong>FA09–FA12</strong></th></tr>
<tr><td>Product group</td><td>iC7-30</td><td>iC7-30</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Product category</td><td>FA</td><td>Frequency con-verter, air-cooled</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Product type</td><td>3N</td><td>3~ (3 phase)</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Mains voltage<sup>(1)(1)</sup></td><td>04</td><td>380–480 V AC</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Current rating<sup>(1)</sup></td><td>01A3–1260</td><td>The drive rating in amperes.</td><td colspan="3">See Ratings.</td></tr>
<tr><td>Protection rating</td><td>E20</td><td>IP20/UL Open Type</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td rowspan="3">EMC category<sup>(2)(2)</sup></td><td>F1</td><td>C1 and C2 category</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>F2</td><td>C2 category</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>F3</td><td>C3 category</td><td>X</td><td>X</td><td>X</td></tr>
</table>
</div>

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

**Table 98: Mandatory Power Hardware Elements for IP21/UL Type 1 Drives (FK03, FK05–FK12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Element</strong></th><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>FK03, FK05–FK08</strong></th><th><strong>FK09–FK12</strong></th></tr>
<tr><td>Product group</td><td>iC7-30</td><td>iC7-30</td><td>X</td><td>X</td></tr>
<tr><td>Product category</td><td>FA</td><td>Frequency converter, air-cooled</td><td>X</td><td>X</td></tr>
<tr><td>Product type</td><td>3N</td><td>3~ (3 phase)</td><td>X</td><td>X</td></tr>
<tr><td>Mains voltage<sup>(1)(1)</sup></td><td>04</td><td>380–480 V AC</td><td>X</td><td>X</td></tr>
<tr><td>Current rating<sup>(1)</sup></td><td>01A3–1260</td><td>The drive rating in am-peres.</td><td colspan="2">See Ratings.</td></tr>
<tr><td>Protection rating</td><td>E21</td><td>IP21/UL Type 1</td><td>X</td><td>X</td></tr>
<tr><td rowspan="3">EMC category<sup>(2)(2)</sup></td><td>F1</td><td>C1 and C2 category</td><td>X</td><td>–</td></tr>
<tr><td>F2</td><td>C2 category</td><td>X</td><td>X</td></tr>
<tr><td>F3</td><td>C3 category</td><td>X</td><td>X</td></tr>
</table>
</div>

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

<span id="page-191"></span>

**Table 99: Mandatory Power Hardware Elements for IP54/IP55/UL Type 12 Drives (FB03, FB05–FB12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Element</strong></th><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>FB03, FB05–FB08</strong></th><th><strong>FB09–FB12</strong></th></tr>
<tr><td>Product group</td><td>iC7-30</td><td>iC7-30</td><td>X</td><td>X</td></tr>
<tr><td>Product category</td><td>FA</td><td>Frequency converter, air-cooled</td><td>X</td><td>X</td></tr>
<tr><td>Product type</td><td>3N</td><td>3~ (3 phase)</td><td>X</td><td>X</td></tr>
<tr><td>Mains voltage<sup>(1)(1)</sup></td><td>04</td><td>380–480 V AC</td><td>X</td><td>X</td></tr>
<tr><td>Current rating<sup>(1)</sup></td><td>01A3–1260</td><td>The drive rating in am-peres.</td><td colspan="2">See Ratings.</td></tr>
<tr><td>Protection rating</td><td>E54</td><td>IP54/UL Type 12</td><td>X</td><td>X</td></tr>
<tr><td rowspan="3">EMC category<sup>(2)(2)</sup></td><td>F1</td><td>C1 and C2 category</td><td>X</td><td>–</td></tr>
<tr><td>F2</td><td>C2 category</td><td>X</td><td>X</td></tr>
<tr><td>F3</td><td>C3 category</td><td>X</td><td>X</td></tr>
</table>
</div>

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

##### Ultra low-harmonic drives

**Table 100: Mandatory Power Hardware Elements for Ultra Low-harmonic Drives (FK07, FB07, FA10b, FK10b, FB10b)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Element</strong></th><th><strong>Code</strong></th><th><strong>Description</strong></th><th><strong>FA10b</strong></th><th><strong>FK07, FK10b</strong></th><th><strong>FB07, FB10b</strong></th></tr>
<tr><td>Product group</td><td>iC7-30</td><td>iC7-30</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Product category</td><td>FA</td><td>Frequency con-verter, air-cooled</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Product type</td><td>3H</td><td>3~ (3 phase), low-harmonic drive</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Mains voltage<sup>(1)(1)</sup></td><td>04</td><td>380–480 V AC</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>Current rating<sup>(1)</sup></td><td>43A0-302A</td><td>The drive rating in amperes.</td><td colspan="3">See Ratings.</td></tr>
<tr><td rowspan="4">Protection Rating</td><td>E20</td><td>IP20/UL Open Type</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>E21</td><td>IP21/UL Type 1</td><td>–</td><td>X</td><td>–</td></tr>
<tr><td>E54</td><td>IP54/ UL Type 12</td><td>–</td><td>–</td><td>X<sup>(2)</sup></td></tr>
<tr><td>E55</td><td>IP55/UL Type 12</td><td>–</td><td>–</td><td>X<sup>(3)</sup></td></tr>
<tr><td>EMC category<sup>(4)</sup></td><td>F2</td><td>C2 category</td><td>X</td><td>X</td><td>X</td></tr>
</table>
</div>

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) Applies to FB10b._

_3) Applies to FB07._

_4) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

### 12.2.3 Optional Power Hardware (+Axxx)

Additional hardware features can be selected as listed in Table 101, <u>Table 102, Table 103, and Table 104. If a selection is not made when</u> ordering a drive, the standard selection (shown in bold) is applied.

<span id="page-192"></span>

##### Optional power hardware selections for 6-pulse frequency converters

**Table 101: Optional Power Hardware Components (Category +Axxx) for IP20/UL Open Type Drives (FA02–FA12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th><th><strong>FA02–FA05</strong></th><th><strong>FA06–FA08</strong></th><th><strong>FA09–FA12</strong></th></tr>
<tr><td>Cable entry and input plate</td><td><strong>+AAST</strong></td><td>Standard plate</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td rowspan="2">Extra environmental protection</td><td><strong>+AGXX</strong></td><td>None</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>+AGCX</td><td>Coated boards</td><td>O</td><td>O</td><td>X</td></tr>
<tr><td rowspan="2">Mains input device</td><td><strong>+AJXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AJFX</td><td>AC fuses</td><td>–</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">DC terminals</td><td><strong>+ALXX</strong></td><td>None</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>+ALDC</td><td>Yes</td><td>X</td><td>O</td><td>O<sup>(1)</sup></td></tr>
<tr><td rowspan="2">Heat sink access panel</td><td><strong>+APXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+APHS</td><td>Yes</td><td>–</td><td>–</td><td>O<sup>(2)</sup></td></tr>
</table>
</div>

_1) DC terminals are not available for Fx10b, FA11, and FA12 frames._

_2) Not applicable for frame FA10b._

**Table 102: Optional Power Hardware Components (Category +Axxx) for IP21/UL Type 1 Drives (FK03, FK05–FK12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th><th><strong>FK03–FK05</strong></th><th><strong>FK06–FK08</strong></th><th><strong>FK09–FK12</strong></th></tr>
<tr><td rowspan="3">Cable entry and input plate</td><td>+AAST</td><td>Standard plate</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>+AAME</td><td>Input plate, metric holes</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>+AAIM</td><td>Input plate, imperial holes</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td rowspan="2">Extra environmental protection</td><td><strong>+AGXX</strong></td><td>None</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>+AGCX</td><td>Coated boards</td><td>O</td><td>O</td><td>X</td></tr>
<tr><td rowspan="2">Humidity protection device</td><td><strong>+AHXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AHHS</td><td>Space Heater</td><td>–</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">Integrated common-mode filter</td><td><strong>+AIXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AIC1</td><td>Yes</td><td>–</td><td>–</td><td>X<sup>(1)</sup></td></tr>
<tr><td rowspan="4">Mains input device</td><td><strong>+AJXX</strong></td><td>None</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>+AJFX</td><td>AC fuses</td><td>O</td><td>O</td><td>X</td></tr>
<tr><td>+AJXD</td><td>Mains switch</td><td>O</td><td>O<sup>(2)(2)</sup></td><td>–</td></tr>
<tr><td>+AJFD</td><td>AC fuses and mains switch</td><td>–</td><td>O<sup>(2)</sup></td><td>O<sup>(3)</sup></td></tr>
<tr><td rowspan="2">DC terminals</td><td><strong>+ALXX</strong></td><td>None</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>+ALDC</td><td>Yes</td><td>X</td><td>O<sup>(2)</sup></td><td>O<sup>(4)</sup></td></tr>
<tr><td rowspan="2">Touch protection</td><td><strong>+AMXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AMMX</td><td>Yes</td><td>–</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">Heat sink access panel</td><td><strong>+APXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+APHS</td><td>Yes</td><td>–</td><td>–</td><td>O</td></tr>
</table>
</div>

_1) Only applies to FK09c and FK10c._

_2) DC terminals cannot be combined with Mains input device (Mains switch, or AC fuses and mains switch)._

_3) Only applicable in frames FK09c, FK10c, FK11, and FK12. Not applicable to the 385 A variant in frame FK09c: select the 395 A variant in frame FK10c instead._

_4) DC terminals are only available in FK09c and FK10c frames. DC terminals are not available for FK09a, FK10a, FK11 and FK12 frames._

<span id="page-193"></span>

**Table 103: Optional Power Hardware Components (Category +Axxx) for IP54/IP55/UL Type 12 Drives (FB03, FB05–FB12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th><th><strong>FB03–FB05</strong></th><th><strong>FB06–FB08</strong></th><th><strong>FB09–FB12</strong></th></tr>
<tr><td rowspan="3">Cable entry and input plate</td><td>+AAST</td><td>Standard plate</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>+AAME</td><td>Input plate, metric holes</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td>+AAIM</td><td>Input plate, imperial holes</td><td>X</td><td>–</td><td>–</td></tr>
<tr><td rowspan="2">Extra environmental protection</td><td><strong>+AGXX</strong></td><td>None</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>+AGCX</td><td>Coated boards</td><td>O</td><td>O</td><td>X</td></tr>
<tr><td rowspan="2">Humidity protection device</td><td><strong>+AHXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AHHS</td><td>Space heater</td><td>–</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">Integrated common-mode filter</td><td><strong>+AIXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AIC1</td><td>Yes</td><td>–</td><td>–</td><td>X<sup>(1)</sup></td></tr>
<tr><td rowspan="4">Mains input device</td><td><strong>+AJXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AJFX</td><td>AC fuses</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>+AJXD</td><td>Mains switch</td><td>O</td><td>O<sup>(2)(2)</sup></td><td>–</td></tr>
<tr><td>+AJFD</td><td>AC fuses and mains switch</td><td>–</td><td>O<sup>(2)</sup></td><td>O<sup>(3)</sup></td></tr>
<tr><td rowspan="2">DC terminals</td><td><strong>+ALXX</strong></td><td>None</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>+ALDC</td><td>Yes</td><td>X</td><td>O<sup>(2)</sup></td><td>O<sup>(4)</sup></td></tr>
<tr><td rowspan="2">Touch protection</td><td><strong>+AMXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AMMX</td><td>Yes</td><td>–</td><td>–</td><td>O</td></tr>
<tr><td rowspan="2">Heat sink access panel</td><td><strong>+APXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+APHS</td><td>Yes</td><td>–</td><td>–</td><td>O</td></tr>
</table>
</div>

_1) Only applies to FB09c and FB10c._

_2) DC terminals cannot be combined with Mains Input Device (Mains switch, or AC fuses and mains switch)._

_3) Only applicable in frames FB09c, FB10c, FB11, and FB12. Not applicable to the 385 A variant in frame FB09c: select the 395 A variant in frame FB10c instead._

_4) DC terminals are only available in FB09c and FB10c frames. DC terminals are not available for FB09a, FB10a, FB11 and FB12 frames._

##### Optional power hardware selections for ultra low-harmonic drives

**Table 104: Optional Power Hardware Components (Category +Axxx) for Ultra Low-Harmonic Drives**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th><th><strong>FK07</strong></th><th><strong>FB07</strong></th><th><strong>FA10b</strong></th><th><strong>FK10b</strong></th><th><strong>FB10b</strong></th></tr>
<tr><td rowspan="2">Extra environmental pro-tection</td><td><strong>+AGXX</strong></td><td>None</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>+AGCX</td><td>Coated Boards</td><td>O</td><td>O</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td rowspan="3">Mains input device</td><td><strong>+AJXX</strong></td><td>None</td><td>X</td><td>X</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>+AJFX</td><td>AC fuses</td><td>O</td><td>O</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AJXD</td><td>Mains switch</td><td>O</td><td>O</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td rowspan="2">Touch protection</td><td><strong>+AMXX</strong></td><td>None</td><td>X</td><td>X</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>+AMMX</td><td>Yes</td><td>–</td><td>–</td><td>–</td><td>O</td><td>O</td></tr>
</table>
</div>

<span id="page-194"></span>

### 12.2.4 Control Board Features (+Bxxx)

Available selections for control board functionalities are listed in Table 105. If a selection is not made, the standard configuration (shown in bold) is applied. The control board type (code +BAxx) and functional safety type (code +BExx) must always be selected.

**Table 105: Control Board Features in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td rowspan="5">Communication interface, X1/X2</td><td>+BAMT</td><td>Modbus TCP OS7MT</td></tr>
<tr><td>+BAMR</td><td>Modbus RTU OC7MR</td></tr>
<tr><td>+BAPX</td><td>PROFINET RT OS7PR</td></tr>
<tr><td>+BAEX</td><td>EtherCAT OS7EC</td></tr>
<tr><td>+BAIX</td><td>EtherNet/IP OS7IP</td></tr>
<tr><td>Standard I/O</td><td>+BDBA</td><td>Basic I/O (4 x DI, 2 x combined DI/DO, 2 x AI, 1 x AO, 2 x Relay)</td></tr>
<tr><td>Functional safety</td><td>+BEG1</td><td>STO with internal diagnostics - Not upgradable</td></tr>
<tr><td rowspan="2">Control panel</td><td><strong>+BF00</strong><sup>(1)</sup></td><td><strong>Blind Panel OPX00</strong></td></tr>
<tr><td>+BF20</td><td>Control Panel 2.8 OPX20</td></tr>
<tr><td rowspan="2">Interface board</td><td><strong>+BIXX</strong><sup>(2)</sup></td><td>None</td></tr>
<tr><td>+BISR<sup>(3)</sup></td><td>MicroSD card reader and RTC</td></tr>
</table>
</div>

_1) Not available for Fx09–Fx12._

_2) Selected when the standard control board B5S or B5E is used._

_3) Selected when the advanced control board A5S or A5E is used._

### 12.2.5 Functional Extension Options (+Cxxx)

For guidance on option slots, see <u>Table 106.</u>

The final code of the selection depends on the slot which the option is installed in. For example, when installing the General Purpose I/O OC7C0 option in slot B, the code is +CBC0.

The selection of options in slot B or slot C affects the selection of the control board variant. For frames FA02–FA05 selecting +CBXX in slot B results in using the standard control board (B5S, B5E) and frame FA02–FA05a. If any other selection is made, the advanced control board (A5S, A5E) and the deeper frame variants FA02b–FA05b are used. For frames FA06–FA12, FK03–FK12, and FB03–FB12, selecting +CCXX in slot C results in using the standard control board (B5S, B5E). If any other selection is made, the advanced control board (A5S, A5E) is used. For more details on the differences in functionality, see 5.5 <u>Control Unit and Interfaces.</u>

**Table 106: Functional Extension Model Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Model code</strong></th><th><strong>Function</strong></th></tr>
<tr><td><strong>Slot A</strong></td><td><strong>Slot B</strong></td><td><strong>Slot C</strong></td><td><strong>Slot D</strong></td><td><strong>Slot E</strong></td><td></td></tr>
<tr><td>–</td><td><strong>+CBXX</strong></td><td>+CCXX</td><td>–</td><td>–</td><td>None – Not upgradable<sup>(1)</sup></td></tr>
<tr><td><strong>+CAXO</strong></td><td>+CBX0</td><td><strong>+CCX0</strong></td><td><strong>+CDX0</strong></td><td><strong>+CEX0</strong></td><td>None</td></tr>
<tr><td>+CAC0</td><td>+CBC0</td><td>+CCC0</td><td>+CDC0</td><td>+CEC0</td><td>General Purpose I/O OC7C0</td></tr>
<tr><td>+CAR0</td><td>+CBR0</td><td>+CCR0</td><td>+CDR0</td><td>+CER0</td><td>Relay Option OC7R0</td></tr>
<tr><td>+CAT0</td><td>+CBT0</td><td>+CCT0</td><td>+CDT0</td><td>+CET0</td><td>Temperature Measurement OC7T0</td></tr>
</table>
</div>

_1) In frames FA02a–FA05a, slots C–E are defined as +CCX0, +CDX0, and +CEX0. In all other frames, slot B is defined as +CBXX._

<span id="page-195"></span>

### 12.2.6 Application Software and Additional Functionality (+Dxxx)

The available selections for application software and additional functionalities are listed in Table 107. If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 107: Application Software and Additional Feature Selections in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td>Product series</td><td>+DAAQ</td><td>iC7-Aqua</td></tr>
<tr><td rowspan="2">High speed enabled</td><td><strong>+DI6X</strong></td><td>None</td></tr>
<tr><td>+DI61</td><td>Enabled<sup>(1)</sup></td></tr>
</table>
</div>

_1) Only with special agreement due to dual-use restrictions._

### 12.2.7 Customized Settings (+Exxx)

The selections for customized settings are typically based on settings that are not selectable in the standard product offering. They are only shown to indicate possible variants.

**Table 108: Customized Settings in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td>Customization file package ID</td><td><strong>+EAXXXXXX</strong></td><td>Customized settings of the drive indicated by a 6-digit alphanu-meric value</td></tr>
<tr><td>Product software ID</td><td><strong>+ECXX</strong></td><td><strong>Latest released version</strong><sup>(1)</sup></td></tr>
<tr><td rowspan="2">Technical documentation</td><td>+EGXX</td><td>None<sup>(2)</sup></td></tr>
<tr><td><strong>+EGIN</strong></td><td><strong>Installation guide included</strong></td></tr>
<tr><td rowspan="2">Customer specific label</td><td><strong>+EJXX</strong></td><td><strong>No</strong></td></tr>
<tr><td>+EJCL</td><td>Yes</td></tr>
</table>
</div>

_1) By default, drives are shipped with latest released software (+ECXX). If shipped with a different version, the code is different and can be read in the model code information of the drive._

_2) With special agreement only._

## 12.3 Ordering Filters and Braking Options

### 12.3.1 Harmonic Filters

#### 12.3.1.1 Harmonic Filter Selection Guidelines

The Advanced Harmonic Filter OF7P2 must be selected to match the input current rating of the frequency converter.

NOTE: The Advanced Harmonic Filter OF7P2 can only be used with 6-pulse frequency converters, identified with code 3N in the model code. Ultra low-harmonic drives have an integrated filter.

Multiple frequency converters can be connected to a single filter. In this case, input fusing is required for the filter and each drive. The fuse must be selected according to drive fuse selection guidelines. When installing 1 advanced harmonic filter to 1 drive, fuses can be moved from the input of the drive to the input of the filter only.

Danfoss recommends using Danfoss filters with iC7-Aqua frequency converters. For more information, see filter documentation.

<span id="page-196"></span>

#### 12.3.1.2 Advanced Harmonic Filter OF7P2, 380–415 V, 50 Hz Supply

**Table 109: Terminology Used in the Advanced Harmonic Filter Selection Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Product code</td><td>Frequency converter product code. The product code consists of the mains voltage code and the current rating code of the model code.</td></tr>
<tr><td>Rated input current</td><td>The rated input current of the frequency converter as RMS and the theoretical fundamental value in the selected overload capability. The RMS value is the effective value of the input currents including harmonics above the fundamental current or grid frequency. The nominal input current to frequency converter corresponds to the fundamental value when combined with an advanced harmonic filter.</td></tr>
<tr><td>Code number</td><td>The code number of the filter that matches the frequency converter operating conditions. Protection ratings are IP20 and UL Open Type. An optional IP21/UL Type 1 upgrade kit is available for improved protection. The optional IP21/UL Type 1 kit is available in 2 versions: with and without integrated ca-pacitor disconnect circuitry.</td></tr>
<tr><td>Frame</td><td>The frame designation of the filter. The frame designation is used as a reference when selecting the optional IP21/UL Type 1 kits.</td></tr>
</table>
</div>

**Table 110: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 50 Hz Grid**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Frequency converter</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Product code</strong></td><td rowspan="3"><strong>Overload rat-ing</strong></td><td rowspan="3"><strong>Rated input current 380– 414 V, RMS [A]</strong></td><td rowspan="3"><strong>Rated current 380–415 V 50 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL Open Type</strong></td></tr>
<tr><td colspan="2"><strong>THDi: 5%</strong></td><td colspan="2"><strong>THDi: 10%</strong></td></tr>
<tr><td><strong>Frame</strong></td><td><strong>Code number</strong></td><td><strong>Frame</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>3N04-01A3</td><td>LO</td><td>1.3</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-01A8</td><td>LO</td><td>1.7</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-02A4</td><td>LO</td><td>2.1</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-03A0</td><td>LO</td><td>2.6</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-04A0</td><td>LO</td><td>3.4</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-05A6</td><td>LO</td><td>4.8</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-07A2</td><td>LO</td><td>6.4</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-09A2 3N04-09A4</td><td>LO</td><td>8.3</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-12A5</td><td>LO</td><td>11.2</td><td>–</td><td>P2AX1i</td><td>132N6802</td><td>P2AX1i</td><td>132N6818</td></tr>
<tr><td>3N04-16A0</td><td>LO</td><td>15.1</td><td>–</td><td>P2AX1e</td><td>132N6803</td><td>P2AX1e</td><td>132N6819</td></tr>
<tr><td>3N04-24A0</td><td>LO</td><td>21.7</td><td>–</td><td>P2AX2e</td><td>132N6804</td><td>P2AX2i</td><td>132N6820</td></tr>
<tr><td>3N04-31A0</td><td>LO</td><td>29.2</td><td>–</td><td>P2AX2e</td><td>132N6805</td><td>P2AX2i</td><td>132N6821</td></tr>
<tr><td>3N04-38A0</td><td>LO</td><td>35.7</td><td>–</td><td>P2AX3i</td><td>132N6806</td><td>P2AX3i</td><td>132N6822</td></tr>
<tr><td>3N04-43A0 3N04-44A0</td><td>LO</td><td>42.2</td><td>–</td><td>P2AX3i</td><td>132N6807</td><td>P2AX3i</td><td>132N6823</td></tr>
<tr><td>3N04-61A0</td><td>LO</td><td>55.8</td><td>–</td><td>P2AX3i</td><td>132N6808</td><td>P2AX3i</td><td>132N6824</td></tr>
<tr><td>3N04-73A0</td><td>LO</td><td>69.7</td><td>–</td><td>P2AX4i</td><td>132N6809</td><td>P2AX4i</td><td>132N6825</td></tr>
<tr><td>3N04-90A0</td><td>LO</td><td>82</td><td>–</td><td>P2AX4e</td><td>132N6810</td><td>P2AX4e</td><td>132N6826</td></tr>
<tr><td>3N04-106A</td><td>LO</td><td>102</td><td>–</td><td>P2AX5e</td><td>132N6811</td><td>P2AX5e</td><td>132N6827</td></tr>
</table>
</div>

<span id="page-197"></span>

**Table 110: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 50 Hz Grid -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Frequency converter</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Product code</strong></td><td rowspan="3"><strong>Overload rat-ing</strong></td><td rowspan="3"><strong>Rated input current 380– 414 V, RMS [A]</strong></td><td rowspan="3"><strong>Rated current 380–415 V 50 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL Open Type</strong></td></tr>
<tr><td colspan="2"><strong>THDi: 5%</strong></td><td colspan="2"><strong>THDi: 10%</strong></td></tr>
<tr><td><strong>Frame</strong></td><td><strong>Code number</strong></td><td><strong>Frame</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>3N04-147A</td><td>LO</td><td>138</td><td>–</td><td>P2AX5e</td><td>132N6812</td><td>P2AX5e</td><td>132N6828</td></tr>
<tr><td>3N04-170A</td><td>LO</td><td>166</td><td>–</td><td>P2AX6e</td><td>132N6813</td><td>P2AX6i</td><td>132N6829</td></tr>
<tr><td>3N04-206A</td><td>LO</td><td>198</td><td>–</td><td>P2AX6e</td><td>132N6814</td><td>P2AX6i</td><td>132N6831</td></tr>
<tr><td>3N04-245A</td><td>LO</td><td>236</td><td>–</td><td>P2AX7i</td><td>132N6815</td><td>P2AX7i</td><td>132N6832</td></tr>
<tr><td>3N04-302A</td><td>LO</td><td>291</td><td>–</td><td>P2AX7i</td><td>132N6816</td><td>P2AX7i</td><td>132N6833</td></tr>
<tr><td>3N04-385A</td><td>LO</td><td>371</td><td>–</td><td>P2AX8e</td><td>132N9618</td><td>P2AX7i</td><td>132N9620</td></tr>
<tr><td>3N04-395A</td><td>LO</td><td>380</td><td>–</td><td>P2AX8e</td><td>132N9618</td><td>P2AX7i</td><td>132N9620</td></tr>
<tr><td>3N04-480A</td><td>LO</td><td>462</td><td>–</td><td>P2AX8e</td><td>132N9619</td><td>P2AX8e</td><td>132N9621</td></tr>
<tr><td>3N04-588A</td><td>LO</td><td>566</td><td>–</td><td>P2AX7i</td><td>2 x 132N6816</td><td>P2AX7i</td><td>2 x 132N6833</td></tr>
<tr><td>3N04-685A</td><td>LO</td><td>633</td><td>–</td><td>P2AX8i</td><td>2 x 132N6817</td><td>P2AX7i</td><td>2 x 132N6834</td></tr>
<tr><td>3N04-736A</td><td>LO</td><td>709</td><td>–</td><td>P2AX8e</td><td>2 x 132N9618</td><td>P2AX7i</td><td>2 x 132N9620</td></tr>
<tr><td>3N04-799A</td><td>LO</td><td>769</td><td>–</td><td>P2AX8e</td><td>2 x 132N9618</td><td>P2AX7i</td><td>2 x 132N9620</td></tr>
<tr><td>3N04-893A</td><td>LO</td><td>860</td><td>–</td><td>P2AX8e</td><td>2 x 132N9619</td><td>P2AX8e</td><td>2 x 132N9621</td></tr>
<tr><td>3N04-1000</td><td>LO</td><td>963</td><td>–</td><td>P2AX8e</td><td>2 x 132N9619</td><td>P2AX8e</td><td>2 x 132N9621</td></tr>
<tr><td>3N04-1120</td><td>LO</td><td>1078</td><td>–</td><td>P2AX8e</td><td>3 x 132N9618</td><td>P2AX7i</td><td>3 x 132N9620</td></tr>
<tr><td>3N04-1260</td><td>LO</td><td>1200</td><td>–</td><td>P2AX8e</td><td>3 x 132N9619</td><td>P2AX8e</td><td>3 x 132N9621</td></tr>
</table>
</div>

#### 12.3.1.3 Advanced Harmonic Filter OF7P2, 380–415 V, 60 Hz Supply

**Table 111: Terminology Used in the Advanced Harmonic Filter Selection Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Product code</td><td>Frequency converter product code. The product code consists of the mains voltage code and the current rating code of the model code.</td></tr>
<tr><td>Rated input current</td><td>The rated input current of the frequency converter as RMS and the theoretical fundamental value in the selected overload capability. The RMS value is the effective value of the input currents including harmonics above the fundamental current or grid frequency. The nominal input current to frequency converter corresponds to the fundamental value when combined with an advanced harmonic filter.</td></tr>
<tr><td>Code number</td><td>The code number of the filter that matches the frequency converter operating conditions. Protection ratings are IP20 and UL Open Type. An optional IP21/UL Type 1 upgrade kit is available for improved protection. The optional IP21/UL Type 1 kit is available in 2 versions: with and without integrated ca-pacitor disconnect circuitry.</td></tr>
<tr><td>Frame</td><td>The frame designation of the filter. The frame designation is used as a reference when selecting the optional IP21/UL Type 1 kits.</td></tr>
</table>
</div>

<span id="page-198"></span>

**Table 112: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 60 Hz Supply**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Frequency converter</strong></th><th></th><th></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Product code</strong></td><td rowspan="3"><strong>Overload rat-ing</strong></td><td rowspan="3"><strong>Rated input current 380– 414 V, RMS [A]</strong></td><td rowspan="3"><strong>Rated current 380–415 V</strong><br><strong>60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL Open Type</strong></td></tr>
<tr><td colspan="2"><strong>THDi: 5%</strong></td><td colspan="2"><strong>THDi: 10%</strong></td></tr>
<tr><td><strong>Frame</strong></td><td><strong>Code number</strong></td><td><strong>Frame</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>3N04-01A3</td><td>LO</td><td>1.3</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-01A8</td><td>LO</td><td>1.7</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-02A4</td><td>LO</td><td>2.1</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-03A0</td><td>LO</td><td>2.6</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-04A0</td><td>LO</td><td>3.4</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-05A6</td><td>LO</td><td>4.8</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-07A2</td><td>LO</td><td>6.4</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-09A2 3N04-09A4</td><td>LO</td><td>8.3</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-12A5</td><td>LO</td><td>11.2</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-16A0</td><td>LO</td><td>15.1</td><td>–</td><td>P2AX1e</td><td>132N6492</td><td>P2AX1e</td><td>132N6786</td></tr>
<tr><td>3N04-24A0</td><td>LO</td><td>21.7</td><td>–</td><td>P2AX2e</td><td>132N6496</td><td>P2AX2i</td><td>132N6787</td></tr>
<tr><td>3N04-31A0</td><td>LO</td><td>29.2</td><td>–</td><td>P2AX2e</td><td>132N6497</td><td>P2AX2i</td><td>132N6788</td></tr>
<tr><td>3N04-38A0</td><td>LO</td><td>35.7</td><td>–</td><td>P2AX3i</td><td>132N6498</td><td>P2AX3i</td><td>132N6789</td></tr>
<tr><td>3N04-43A0 3N04-44A0</td><td>LO</td><td>42.2</td><td>–</td><td>P2AX3i</td><td>132N6499</td><td>P2AX3i</td><td>132N6790</td></tr>
<tr><td>3N04-61A0</td><td>LO</td><td>55.8</td><td>–</td><td>P2AX3i</td><td>132N6500</td><td>P2AX3i</td><td>132N6791</td></tr>
<tr><td>3N04-73A0</td><td>LO</td><td>69.7</td><td>–</td><td>P2AX4i</td><td>132N6501</td><td>P2AX4i</td><td>132N6792</td></tr>
<tr><td>3N04-90A0</td><td>LO</td><td>82</td><td>–</td><td>P2AX4e</td><td>132N6502</td><td>P2AX4e</td><td>132N6793</td></tr>
<tr><td>3N04-106A</td><td>LO</td><td>102</td><td>–</td><td>P2AX5e</td><td>132N6503</td><td>P2AX5e</td><td>132N6794</td></tr>
<tr><td>3N04-147A</td><td>LO</td><td>138</td><td>–</td><td>P2AX5e</td><td>132N6506</td><td>P2AX5e</td><td>132N6795</td></tr>
<tr><td>3N04-170A</td><td>LO</td><td>166</td><td>–</td><td>P2AX6e</td><td>132N6510</td><td>P2AX6i</td><td>132N6796</td></tr>
<tr><td>3N04-206A</td><td>LO</td><td>198</td><td>–</td><td>P2AX7i</td><td>132N6511</td><td>P2AX6i</td><td>132N6798</td></tr>
<tr><td>3N04-245A</td><td>LO</td><td>236</td><td>–</td><td>P2AX7i</td><td>132N6512</td><td>P2AX7i</td><td>132N6799</td></tr>
<tr><td>3N04-302A</td><td>LO</td><td>291</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td>3N04-385A</td><td>LO</td><td>371</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>3N04-395A</td><td>LO</td><td>380</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>3N04-480A</td><td>LO</td><td>462</td><td>–</td><td>P2AX8e</td><td>132N9615</td><td>P2AX8e</td><td>132N9617</td></tr>
<tr><td>3N04-588A</td><td>LO</td><td>566</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td>3N04-685A</td><td>LO</td><td>633</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>3N04-736A</td><td>LO</td><td>709</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>3N04-799A</td><td>LO</td><td>769</td><td>–</td><td>P2AX8e</td><td>2 x 132N9614</td><td>P2AX7e</td><td>2 x 132N9616</td></tr>
<tr><td>3N04-893A</td><td>LO</td><td>860</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
</table>
</div>

<span id="page-199"></span>

**Table 112: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 60 Hz Supply -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Frequency converter</strong></th><th></th><th></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Product code</strong></td><td rowspan="3"><strong>Overload rat-ing</strong></td><td rowspan="3"><strong>Rated input current 380– 414 V, RMS [A]</strong></td><td rowspan="3"><strong>Rated current 380–415 V</strong><br><strong>60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL Open Type</strong></td></tr>
<tr><td colspan="2"><strong>THDi: 5%</strong></td><td colspan="2"><strong>THDi: 10%</strong></td></tr>
<tr><td><strong>Frame</strong></td><td><strong>Code number</strong></td><td><strong>Frame</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>3N04-1000</td><td>LO</td><td>963</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
<tr><td>3N04-1120</td><td>LO</td><td>1078</td><td>–</td><td>P2AX8e</td><td>3 x 132N9614</td><td>P2AX7e</td><td>3 x 132N9616</td></tr>
<tr><td>3N04-1260</td><td>LO</td><td>1200</td><td>–</td><td>P2AX8e</td><td>3 x 132N9615</td><td>P2AX8e</td><td>3 x 132N9617</td></tr>
</table>
</div>

#### 12.3.1.4 Advanced Harmonic Filter OF7P2, 440–480 V, 60 Hz Supply

**Table 113: Terminology Used in the Advanced Harmonic Filter Selection Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Product code</td><td>Frequency converter product code. The product code consists of the mains voltage code and the current rating code of the model code.</td></tr>
<tr><td>Rated input current</td><td>The rated input current of the frequency converter as RMS and the theoretical fundamental value in the selected overload capability. The RMS value is the effective value of the input currents including harmonics above the fundamental current or grid frequency. The nominal input current to frequency converter corresponds to the fundamental value when combined with an advanced harmonic filter.</td></tr>
<tr><td>Code number</td><td>The code number of the filter that matches the frequency converter operating conditions. Protection ratings are IP20 and UL Open Type. An optional IP21/UL Type 1 upgrade kit is available for improved protection. The optional IP21/UL Type 1 kit is available in 2 versions: with and without integrated ca-pacitor disconnect circuitry.</td></tr>
<tr><td>Frame</td><td>The frame designation of the filter. The frame designation is used as a reference when selecting the optional IP21/UL Type 1 kits.</td></tr>
</table>
</div>

**Table 114: Selection Table for Advanced Harmonic Filter OF7P2, 440–480 V, 60 Hz Supply**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Frequency converter</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Product code</strong></td><td rowspan="3"><strong>Overload rat-ing</strong></td><td rowspan="3"><strong>Rated input current 415– 480 V, RMS [A]</strong></td><td rowspan="3"><strong>Rated current 440–480 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL Open Type</strong></td></tr>
<tr><td colspan="2"><strong>THDi: 5%</strong></td><td colspan="2"><strong>THDi: 10%</strong></td></tr>
<tr><td><strong>Frame</strong></td><td><strong>Code number</strong></td><td><strong>Frame</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>3N04-01A3</td><td>LO</td><td>1.2</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-01A8</td><td>LO</td><td>1.5</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-02A4</td><td>LO</td><td>1.9</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-03A0</td><td>LO</td><td>2.2</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-04A0</td><td>LO</td><td>2.9</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-05A6</td><td>LO</td><td>4.1</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-07A2</td><td>LO</td><td>5.5</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-09A2 3N04-09A4</td><td>LO</td><td>7.2</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
<tr><td>3N04-12A5</td><td>LO</td><td>9.7</td><td>–</td><td>P2AX1i</td><td>132N6491</td><td>P2AX1i</td><td>132N6785</td></tr>
</table>
</div>

![](_img/p0199-08.png){width=720px}

<span id="page-200"></span>

**Table 114: Selection Table for Advanced Harmonic Filter OF7P2, 440–480 V, 60 Hz Supply -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Frequency converter</strong></th><th colspan="5"><strong>Advanced Harmonic Filter OF7P2</strong></th></tr>
<tr><td rowspan="3"><strong>Product code</strong></td><td rowspan="3"><strong>Overload rat-ing</strong></td><td rowspan="3"><strong>Rated input current 415– 480 V, RMS [A]</strong></td><td rowspan="3"><strong>Rated current 440–480 V 60 Hz [A]</strong></td><td colspan="4"><strong>IP20/UL Open Type</strong></td></tr>
<tr><td colspan="2"><strong>THDi: 5%</strong></td><td colspan="2"><strong>THDi: 10%</strong></td></tr>
<tr><td><strong>Frame</strong></td><td><strong>Code number</strong></td><td><strong>Frame</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>3N04-16A0</td><td>LO</td><td>13.0</td><td>–</td><td>P2AX1e</td><td>132N6492</td><td>P2AX1e</td><td>132N6786</td></tr>
<tr><td>3N04-24A0</td><td>LO</td><td>18.6</td><td>–</td><td>P2AX2e</td><td>132N6496</td><td>P2AX2i</td><td>132N6787</td></tr>
<tr><td>3N04-31A0</td><td>LO</td><td>25.1</td><td>–</td><td>P2AX2e</td><td>132N6497</td><td>P2AX2i</td><td>132N6788</td></tr>
<tr><td>3N04-38A0</td><td>LO</td><td>30.7</td><td>–</td><td>P2AX3i</td><td>132N6498</td><td>P2AX3i</td><td>132N6789</td></tr>
<tr><td>3N04-43A0 3N04-44A0</td><td>LO</td><td>36.3</td><td>–</td><td>P2AX3i</td><td>132N6499</td><td>P2AX3i</td><td>132N6790</td></tr>
<tr><td>3N04-61A0</td><td>LO</td><td>49.4</td><td>–</td><td>P2AX3i</td><td>132N6500</td><td>P2AX3i</td><td>132N6791</td></tr>
<tr><td>3N04-73A0</td><td>LO</td><td>61.2</td><td>–</td><td>P2AX4i</td><td>132N6501</td><td>P2AX4i</td><td>132N6792</td></tr>
<tr><td>3N04-90A0</td><td>LO</td><td>71.9</td><td>–</td><td>P2AX4e</td><td>132N6502</td><td>P2AX4e</td><td>132N6793</td></tr>
<tr><td>3N04-106A</td><td>LO</td><td>90.0</td><td>–</td><td>P2AX5e</td><td>132N6503</td><td>P2AX5e</td><td>132N6794</td></tr>
<tr><td>3N04-147A</td><td>LO</td><td>123</td><td>–</td><td>P2AX5e</td><td>132N6506</td><td>P2AX5e</td><td>132N6795</td></tr>
<tr><td>3N04-170A</td><td>LO</td><td>147</td><td>–</td><td>P2AX6e</td><td>132N6510</td><td>P2AX6i</td><td>132N6796</td></tr>
<tr><td>3N04-206A</td><td>LO</td><td>189</td><td>–</td><td>P2AX7i</td><td>132N6511</td><td>P2AX6i</td><td>132N6798</td></tr>
<tr><td>3N04-245A</td><td>LO</td><td>231</td><td>–</td><td>P2AX7i</td><td>132N6512</td><td>P2AX7i</td><td>132N6799</td></tr>
<tr><td>3N04-302A</td><td>LO</td><td>291</td><td>–</td><td>P2AX8i</td><td>132N6513</td><td>P2AX7i</td><td>132N6800</td></tr>
<tr><td>3N04-385A</td><td>LO</td><td>350</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>3N04-395A</td><td>LO</td><td>350</td><td>–</td><td>P2AX8e</td><td>132N6514</td><td>P2AX7e</td><td>132N6801</td></tr>
<tr><td>3N04-480A</td><td>LO</td><td>439</td><td>–</td><td>P2AX8e</td><td>132N9615</td><td>P2AX8e</td><td>132N9617</td></tr>
<tr><td>3N04-588A</td><td>LO</td><td>501</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td>3N04-685A</td><td>LO</td><td>568</td><td>–</td><td>P2AX8i</td><td>2 x 132N6513</td><td>P2AX7i</td><td>2 x 132N6800</td></tr>
<tr><td>3N04-736A</td><td>LO</td><td>633</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>3N04-799A</td><td>LO</td><td>703</td><td>–</td><td>P2AX8e</td><td>2 x 132N6514</td><td>P2AX7e</td><td>2 x 132N6801</td></tr>
<tr><td>3N04-893A</td><td>LO</td><td>755</td><td>–</td><td>P2AX8e</td><td>2 x 132N9614</td><td>P2AX7e</td><td>2 x 132N9616</td></tr>
<tr><td>3N04-1000</td><td>LO</td><td>863</td><td>–</td><td>P2AX8e</td><td>2 x 132N9615</td><td>P2AX8e</td><td>2 x 132N9617</td></tr>
<tr><td>3N04-1120</td><td>LO</td><td>990</td><td>–</td><td>P2AX8e</td><td>3 x 132N6514</td><td>P2AX7e</td><td>3 x 132N6801</td></tr>
<tr><td>3N04-1260</td><td>LO</td><td>1107</td><td>–</td><td>P2AX8e</td><td>3 x 132N9614</td><td>P2AX7e</td><td>3 x 132N9616</td></tr>
</table>
</div>

#### 12.3.1.5 IP21/UL Type 1 Kits and Backplates for Advanced Harmonic Filter OF7P2

**Table 115: Terminology Used in Advanced Harmonic Filter OF7P2 IP21/UL Type 1 Kit Selection Tables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Frame</td><td>Cabinet designation of the filter with IP20/UL Type 1 protection rating.</td></tr>
<tr><td>IP21/Type 1 kit</td><td>The optional kits are designed as generic kits that match the individual cabinets of the harmonic filter. The upgrade kit is meant for field installation.</td></tr>
</table>
</div>

<span id="page-201"></span>

**Table 115: Terminology Used in Advanced Harmonic Filter OF7P2 IP21/UL Type 1 Kit Selection Tables  -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Basic kit</td><td>Basic kit without integrated circuitry for disconnecting the capacitors in the filter. This kit upgrades the protection rating of the filter to IP21/UL Type 1.</td></tr>
<tr><td>With integrated circuitry</td><td>Basic kit with integrated circuitry for disconnecting the capacitors in the filter. This kit upgrades the filter to IP21/UL Type 1 protection rating and includes integrated circuitry for disconnecting the capacitors in the filter by a dedicated frequency converter con-<br>trol function. The kits are generic kits that support the complete harmonic filter program with individual settings matching the grid supply voltage.</td></tr>
<tr><td>Frame IP21/Type 1</td><td>The cabinet designation of the complete filter with the IP21/UL Type 1 kit mounted.</td></tr>
</table>
</div>

**Table 116: Accessories for Advanced Harmonic Filter OF7P2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>IP21 upgrade kit (accessory)</strong></th><th rowspan="2"><strong>Backplate</strong></th></tr>
<tr><td colspan="2"><strong>Basic kit</strong></td><td colspan="2"><strong>Kit with integrated capacitor disconnect circuitry</strong></td></tr>
<tr><td><strong>Name</strong></td><td><strong>Code number</strong></td><td><strong>Name</strong></td><td><strong>Code number</strong></td><td><strong>Code number</strong></td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX1b</td><td>136B3119</td><td>IP21/UL Type 1 kit w/contactor -P2KX1b</td><td>136B3132</td><td>130B3283</td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX2b</td><td>136B3120</td><td>IP21/UL Type 1 kit w/contactor -P2KX2b</td><td>136B3133</td><td>130B3284</td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX3b</td><td>136B3121</td><td>IP21/UL Type 1 kit w/contactor -P2KX3b</td><td>136B3134</td><td>130B3285</td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX4b</td><td>136B3122</td><td>IP21/UL Type 1 kit w/contactor -P2KX4b</td><td>136B3135</td><td>130B3286</td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX5b</td><td>136B3123</td><td>IP21/UL Type 1 kit w/contactor -P2KX5b</td><td>136B3136</td><td>130B3287</td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX6b</td><td>136B3124</td><td>IP21/UL Type 1 kit w/contactor -P2KX6b</td><td>136B3137</td><td>130B3287</td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX7b</td><td>136B3125</td><td>IP21/UL Type 1 kit w/contactor -P2KX7b</td><td>136B3138</td><td>130B3288</td></tr>
<tr><td>IP21/UL Type 1 kit - P2KX8b</td><td>136B3126</td><td>IP21/UL Type 1 kit w/contactor -P2KX8b</td><td>136B3139</td><td>130B3288</td></tr>
</table>
</div>

### 12.3.2 Sine-wave Filters

#### 12.3.2.1 Sine-wave Filter Selection Guidelines

Sine-wave filters are selected to match the output current of the frequency converter. Select a filter that matches the overload rating (LO or HO1) selected for the application and supply voltage.

For details on selecting and ordering a sine-wave filter, see 12.3.2.2 <u>Sine-wave Filter OF7S1.</u>

For information on filters for frames Fx09–Fx12, contact Danfoss.

For information on installing filters, see _iC7 Series Sine-wave Filter OF7S1 Installation Guide_ .

<span id="page-202"></span>

#### 12.3.2.2 Sine-wave Filter OF7S1

**Table 117: Terminology Used in Sine-wave Filter Selection Table**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Product code</td><td>The product code of the frequency converter. The product code consists of the mains voltage code and current rating code of the model code.</td></tr>
<tr><td>Overload setting</td><td>The overload setting of the frequency converter.</td></tr>
<tr><td>Rated output current</td><td>The rated output current of the frequency converter in the given voltage supply range and selected overload capability.</td></tr>
<tr><td>Rated current</td><td>The rated current of the filter in the given voltage supply range, 0–70 Hz motor fre-quency.</td></tr>
<tr><td>Code number</td><td>Code number of the sine-wave filter that matches the frequency converter operating conditions. Protection ratings are IP00 or IP20 and UL Open Type. An optional IP21/UL Type 1 upgrade kit is available.</td></tr>
<tr><td>Frame</td><td>The frame designation of the filter, which is also used as the reference in mechanical drawings.</td></tr>
</table>
</div>

**Table 118: Selection Table for Sine-wave Filter OF7S1 for iC7-Aqua Frames Fx02–Fx08**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Frequency converter</strong></th><th colspan="6"><strong>Sine-wave filter</strong></th></tr>
<tr><td rowspan="2"><strong>Product code</strong></td><td rowspan="2"><strong>Overload rating</strong></td><td colspan="2"><strong>Rated output current</strong></td><td colspan="2"><strong>Rated current</strong></td><td colspan="2"><strong>IP00/UL Open Type</strong></td><td colspan="2"><strong>IP20/UL Open Type</strong><sup>(1)</sup></td></tr>
<tr><td><strong>380–414 V [A]</strong></td><td><strong>415–480 V [A]</strong></td><td><strong>380–440 V [A]</strong></td><td><strong>441–500 V [A]</strong></td><td><strong>Code num-ber</strong></td><td><strong>Frame</strong></td><td><strong>Code num-ber</strong></td><td><strong>Frame</strong></td></tr>
<tr><td>3N04-01A3</td><td>LO</td><td>1.3</td><td>1.2</td><td>2.4</td><td>2.1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>3N04-01A8</td><td>LO</td><td>1.8</td><td>1.6</td><td>2.4</td><td>2.1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>3N04-02A4</td><td>LO</td><td>2.4</td><td>2.1</td><td>2.4</td><td>2.1</td><td>132H4239</td><td>S1C02</td><td>132H5070</td><td>S1A02</td></tr>
<tr><td>3N04-03A0</td><td>LO</td><td>3.0</td><td>2.1</td><td>4.0</td><td>3.4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td>3N04-04A0</td><td>LO</td><td>4.0</td><td>3.4</td><td>4.0</td><td>3.4</td><td>132H5061</td><td>S1C02</td><td>132H5071</td><td>S1A02</td></tr>
<tr><td>3N04-05A6</td><td>LO</td><td>5.6</td><td>4.8</td><td>7.2</td><td>6.3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td>3N04-07A2</td><td>LO</td><td>7.2</td><td>6.3</td><td>7.2</td><td>6.3</td><td>132H5062</td><td>S1C02</td><td>132H5072</td><td>S1A02</td></tr>
<tr><td>3N04-09A2 3N04-09A4</td><td>LO</td><td>9.2</td><td>8.2</td><td>12.5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
<tr><td>3N04-12A5</td><td>LO</td><td>12.5</td><td>11</td><td>12.5</td><td>11</td><td>132H5063</td><td>S1C02</td><td>132H5073</td><td>S1A02</td></tr>
<tr><td>3N04-16A0</td><td>LO</td><td>16</td><td>14.5</td><td>16</td><td>14.5</td><td>132H5064</td><td>S1C03</td><td>132H5074</td><td>S1A03</td></tr>
<tr><td>3N04-24A0</td><td>LO</td><td>24</td><td>21</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td>3N04-31A0</td><td>LO</td><td>31</td><td>27</td><td>31</td><td>27</td><td>132H5065</td><td>S1C04</td><td>132H5075</td><td>S1A04</td></tr>
<tr><td>3N04-38A0</td><td>LO</td><td>38</td><td>34</td><td>43</td><td>40</td><td>132H5066</td><td>S1C3N04</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td>3N04-43A0 3N04-44A0</td><td>LO</td><td>43</td><td>40</td><td>43</td><td>40</td><td>132H5066</td><td>S1C3N04</td><td>132H5077</td><td>S1A05</td></tr>
<tr><td>3N04-61A0</td><td>LO</td><td>61</td><td>55</td><td>73</td><td>66</td><td>132H5067</td><td>S1C3N04</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td>3N04-73A0</td><td>LO</td><td>73</td><td>66</td><td>73</td><td>66</td><td>132H5067</td><td>S1C3N04</td><td>132H5078</td><td>S1A06</td></tr>
<tr><td>3N04-90A0</td><td>LO</td><td>90</td><td>81</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
<tr><td>3N04-106A</td><td>LO</td><td>106</td><td>96</td><td>106</td><td>96</td><td>132H5068</td><td>S1C07</td><td>132H5080</td><td>S1A07</td></tr>
</table>
</div>

<span id="page-203"></span>

**Table 118: Selection Table for Sine-wave Filter OF7S1 for iC7-Aqua Frames Fx02–Fx08 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Frequency converter</strong></th><th colspan="6"><strong>Sine-wave filter</strong></th></tr>
<tr><td rowspan="2"><strong>Product code</strong></td><td rowspan="2"><strong>Overload rating</strong></td><td colspan="2"><strong>Rated output current</strong></td><td colspan="2"><strong>Rated current</strong></td><td colspan="2"><strong>IP00/UL Open Type</strong></td><td colspan="2"><strong>IP20/UL Open Type</strong><sup>(1)</sup></td></tr>
<tr><td><strong>380–414 V [A]</strong></td><td><strong>415–480 V [A]</strong></td><td><strong>380–440 V [A]</strong></td><td><strong>441–500 V [A]</strong></td><td><strong>Code num-ber</strong></td><td><strong>Frame</strong></td><td><strong>Code num-ber</strong></td><td><strong>Frame</strong></td></tr>
<tr><td>3N04-147A</td><td>LO</td><td>147</td><td>133</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
<tr><td>3N04-170A</td><td>LO</td><td>170</td><td>156</td><td>170</td><td>156</td><td>132H5069</td><td>S1C08</td><td>132H5081</td><td>S1A08</td></tr>
</table>
</div>

_1) Optional IP21/UL Type 1 kit available._

**Table 119: Selection Table for Sine-wave Filter OF7S1 for iC7-Aqua Frames, Fx09–Fx12**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>Frequency converter</strong></th><th colspan="3"><strong>Sine-wave filter</strong></th></tr>
<tr><td><strong>Product code</strong></td><td><strong>Overload rating</strong></td><td><strong>Rated output current 380– 440 V [A]</strong></td><td><strong>Rated output current 441– 500 V [A]</strong></td><td><strong>380–500 V [A]</strong><sup>(1)</sup></td><td><strong>Sine-wave filter model code</strong></td><td><strong>IP00 code num-ber</strong></td></tr>
<tr><td>3N04-206A</td><td>LO</td><td>206</td><td>196</td><td>252</td><td>SIN-0270-5-0-P</td><td>141F1366</td></tr>
<tr><td>3N04-245A</td><td>LO</td><td>245</td><td>240</td><td>252</td><td>SIN-0270-5-0-P</td><td>141F1366</td></tr>
<tr><td>3N04-302A</td><td>LO</td><td>302</td><td>302</td><td>385</td><td>SIN-0410-5-0-P</td><td>181B0459</td></tr>
<tr><td>3N04-385A</td><td>LO</td><td>385</td><td>364</td><td>385</td><td>SIN-0410-5-0-P</td><td>181B0459</td></tr>
<tr><td>3N04-395A</td><td>LO</td><td>395</td><td>364</td><td>385</td><td>SIN-0410-5-0-P</td><td>181B0459</td></tr>
<tr><td>3N04-480A</td><td>LO</td><td>480</td><td>456</td><td>562</td><td>SIN-0600-5-0-P</td><td>141F1370</td></tr>
<tr><td>3N04-588A</td><td>LO</td><td>588</td><td>520</td><td>562</td><td>SIN-0600-5-0-P</td><td>141F1370</td></tr>
</table>
</div>

_1) Current rating at 45 °C (113 °F) degrees ambient temperature._

**Table 120: Characteristic Values of Danfoss Sine-wave Filters for iC7-Aqua Frames Fx02–Fx12**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code number</strong></th><th><strong>L [mH]</strong></th><th><strong>C [µF]</strong></th><th><strong>R [Ω]</strong></th><th><strong>Fres [Hz]</strong></th><th><strong>Fswitch min [kHz]</strong></th></tr>
<tr><td>132H4239, 132H5070</td><td>22.0</td><td>1.5</td><td>1.04</td><td>876</td><td>3</td></tr>
<tr><td>132H5061, 132H5071</td><td>12.3</td><td>3.3</td><td>0.734</td><td>790</td><td>3</td></tr>
<tr><td>132H5062, 132H5072</td><td>6.89</td><td>4.95</td><td>0.17</td><td>862</td><td>3</td></tr>
<tr><td>132H5063, 132H5073</td><td>4.4</td><td>10.2</td><td>0.0862</td><td>751</td><td>3</td></tr>
<tr><td>132H5064, 132H5074</td><td>3.24</td><td>12.3</td><td>0.0624</td><td>797</td><td>3</td></tr>
<tr><td>132H5065, 132H5075</td><td>1.76</td><td>18</td><td>0.0235</td><td>894</td><td>3</td></tr>
<tr><td>132H5066, 132H5077</td><td>1.15</td><td>27</td><td>0.0214</td><td>903</td><td>2.7</td></tr>
<tr><td>132H5067, 132H5078</td><td>0.74</td><td>90</td><td>0.00107</td><td>617</td><td>2</td></tr>
<tr><td>132H5068, 132H5080</td><td>0.48</td><td>135</td><td>0.00339</td><td>625</td><td>2</td></tr>
<tr><td>132H5069, 132H5081</td><td>0.32</td><td>210</td><td>0.0023</td><td>614</td><td>2</td></tr>
<tr><td>141F1366</td><td>0.29</td><td>204</td><td>0.00120</td><td>654</td><td>2.5</td></tr>
<tr><td>181B0459</td><td>0.2</td><td>282</td><td>0.00070</td><td>670</td><td>2.5</td></tr>
<tr><td>141F1370</td><td>0.12</td><td>408</td><td>0.00042</td><td>719</td><td>2.5</td></tr>
<tr><td>141F1373</td><td>0.084</td><td>612</td><td>0.00029</td><td>701</td><td>2.5</td></tr>
</table>
</div>

<span id="page-204"></span>

**Table 120: Characteristic Values of Danfoss Sine-wave Filters for iC7-Aqua Frames Fx02–Fx12 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code number</strong></th><th><strong>L [mH]</strong></th><th><strong>C [µF]</strong></th><th><strong>R [Ω]</strong></th><th><strong>Fres [Hz]</strong></th><th><strong>Fswitch min [kHz]</strong></th></tr>
<tr><td>141F1375</td><td>0.062</td><td>816</td><td>0.00020</td><td>707</td><td>2.5</td></tr>
<tr><td>141F1377</td><td>0.049</td><td>1200</td><td>0.00015</td><td>656</td><td>2.5</td></tr>
</table>
</div>

For filters not included in table <u>Table 120, contact Danfoss.</u>

#### 12.3.2.3 IP21/UL Type 1 Upgrade Kits for S1A02–S1A08 Sine-wave Filters

**Table 121: Selection Table for IP21/UL Type 1 Upgrade Kits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Sine-wave filter (IP20/UL Open type)</strong></th><th colspan="3"><strong>IP21/UL Type 1 accessory kits</strong></th></tr>
<tr><td><strong>Code number</strong></td><td><strong>Frame</strong></td><td><strong>Code number</strong></td><td><strong>Description</strong></td><td><strong>Frame</strong></td></tr>
<tr><td>132H5070</td><td>S1A02</td><td>136B2782</td><td>IP21/UL Type 1 kit -S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5071</td><td>S1A02</td><td>136B2782</td><td>IP21/UL Type 1 kit -S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5072</td><td>S1A02</td><td>136B2782</td><td>IP21/UL Type 1 kit -S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5073</td><td>S1A02</td><td>136B2782</td><td>IP21/UL Type 1 kit -S1K02b</td><td>S1K02b</td></tr>
<tr><td>132H5074</td><td>S1A03</td><td>136B2783</td><td>IP21/UL Type 1 kit -S1K03b</td><td>S1K03b</td></tr>
<tr><td>132H5075</td><td>S1A04</td><td>136B2784</td><td>IP21/UL Type 1 kit -S1K04b</td><td>S1K04b</td></tr>
<tr><td>132H5077</td><td>S1A05</td><td>136B2785</td><td>IP21/UL Type 1 kit -S1K05b</td><td>S1K05b</td></tr>
<tr><td>132H5078</td><td>S1A06</td><td>136B2786</td><td>IP21/UL Type 1 kit -S1K06b</td><td>S1K06b</td></tr>
<tr><td>132H5080</td><td>S1A07</td><td>136B2787</td><td>IP21/UL Type 1 kit -S1K07b</td><td>S1K07b</td></tr>
<tr><td>132H5081</td><td>S1A08</td><td>136B2788</td><td>IP21/UL Type 1 kit -S1K08b</td><td>S1K08b</td></tr>
</table>
</div>

## 12.4 Ordering Options and Accessories

**Table 122: Code Numbers for Ordering Options and Accessories**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Category</strong></th><th><strong>Part name</strong></th><th><strong>Compatibility</strong></th><th><strong>Code number</strong></th></tr>
<tr><td rowspan="7"><strong>Control panel options and accessories</strong></td><td>Blind Panel OPX00</td><td>Fx02–Fx08</td><td>136B2055</td></tr>
<tr><td>Control Panel 2.8 OPX20</td><td>Fx02–Fx12</td><td>136B3128</td></tr>
<tr><td>Control panel flush mounting kit</td><td>Fx02–Fx12</td><td>136B2082</td></tr>
<tr><td>Control panel surface mounting kit</td><td>Fx02–Fx12</td><td>136B2083</td></tr>
<tr><td>Control panel cable – 2.5 m</td><td>Fx02–Fx12</td><td>136B2084</td></tr>
<tr><td>Control panel cable – 5 m</td><td>Fx02–Fx12</td><td>136B2085</td></tr>
<tr><td>Control panel cable – 10 m</td><td>Fx02–Fx12</td><td>136B2086</td></tr>
</table>
</div>

![](_img/p0204-10.png){width=701px}

<span id="page-205"></span>

**Table 122: Code Numbers for Ordering Options and Accessories -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Category</strong></th><th><strong>Part name</strong></th><th><strong>Compatibility</strong></th><th><strong>Code number</strong></th></tr>
<tr><td rowspan="3"><strong>Functional extensions</strong></td><td>General Purpose I/O OC7C0</td><td>Fx02–Fx12</td><td>136B1568</td></tr>
<tr><td>Relay Option OC7R0</td><td>Fx02–Fx12</td><td>136B1567</td></tr>
<tr><td>Temperature Measurement OC7T0</td><td>Fx02–Fx12</td><td>181B6143</td></tr>
<tr><td rowspan="22"><strong>Cooling kits for Rittal TS8 and VX25 enclo-sures</strong></td><td>In-bottom/out-top cooling kit, FA09</td><td>FA09</td><td>176F4038</td></tr>
<tr><td>In-bottom/out-back cooling kit, FA09</td><td>FA09</td><td>176F4040</td></tr>
<tr><td>In-back/out-top cooling kit, FA09</td><td>FA09</td><td>176F4042</td></tr>
<tr><td>In-back/out-back cooling kit, FA09</td><td>FA09</td><td>176F4045</td></tr>
<tr><td>In-back/out-back cooling kit, FK09a/FB09a</td><td>FK09a/FB09a</td><td>176F4184</td></tr>
<tr><td>In-back/out-back cooling kit, FK09c/FB09c</td><td>FK09c/FB09c</td><td>176F4190</td></tr>
<tr><td>In-bottom/out-top cooling kit, FA10</td><td>FA10</td><td>176F4039</td></tr>
<tr><td>In-bottom/out-back cooling kit, FA10</td><td>FA10</td><td>176F4041</td></tr>
<tr><td>In-back/out-top cooling kit, FA10</td><td>FA10</td><td>176F4043</td></tr>
<tr><td>In-back/out-back cooling kit, FA10</td><td>FA10</td><td>176F4046</td></tr>
<tr><td>In-back/out-back cooling kit, FK10a/FB10a</td><td>FK10a/FB10a</td><td>176F4185</td></tr>
<tr><td>In-back/out-back cooling kit, FK10c/FB10c</td><td>FK10c/FB10c</td><td>176F4191</td></tr>
<tr><td>In-bottom/out-top cooling kit for FA11 frequency converters<br>– 600 mm cabinet</td><td>FA11</td><td>176F4047</td></tr>
<tr><td>In-bottom/out-top cooling kit for FA11 frequency converters<br>– 800 mm cabinet</td><td>FA11</td><td>176F4192</td></tr>
<tr><td>In-bottom/out-back cooling kit for FA11 frequency converters<br>– 600 mm cabinet</td><td>FA11</td><td>176F4059</td></tr>
<tr><td>In-bottom/out-back cooling kit for FA11 frequency converters<br>– 800 mm cabinet</td><td>FA11</td><td>176F4193</td></tr>
<tr><td>In-back/out-top cooling kit for FA11 frequency converters</td><td>FA11</td><td>176F4061</td></tr>
<tr><td>In-back/out-back cooling kit for FA11 frequency converters</td><td>FA11</td><td>176F4057</td></tr>
<tr><td>In-bottom/out-top cooling kit for FA12 frequency converters</td><td>FA12</td><td>176F4048</td></tr>
<tr><td>In-bottom/out-back cooling kit for FA12 frequency converters</td><td>FA12</td><td>176F4060</td></tr>
<tr><td>In-back/out-top cooling kit for FA12 frequency converters</td><td>FA12</td><td>176F4062</td></tr>
<tr><td>In-back/out-back cooling kit for FA12 frequency converters</td><td>FA12</td><td>176F4058</td></tr>
<tr><td rowspan="6"><strong>Pedestal kits</strong></td><td>400 mm Pedestal kit for FK09a/FB09a frequency converters</td><td>FK09a/FB09a</td><td>176F4034</td></tr>
<tr><td>200 mm Pedestal kit for FK09c/FB09c frequency converters</td><td>FK09c/FB09c</td><td>176F4036</td></tr>
<tr><td>400 mm Pedestal kit for FK10a/FB10a frequency converters</td><td>FK10a/FB10a</td><td>176F4035</td></tr>
<tr><td>400 mm Pedestal kit for FK10b/FB10b ULH frequency convert-ers</td><td>FK10b/FB10b</td><td>176F4330</td></tr>
<tr><td>400 mm Pedestal kit for FK11/FB11 frequency converters</td><td>FK11/FB11</td><td>176F4044</td></tr>
<tr><td>400 mm Pedestal kit for FK12/FB12 frequency converters</td><td>FK12/FB12</td><td>176F4037</td></tr>
<tr><td><strong>Common mode core kits</strong></td><td>HF Common mode core kit, FK09a/FB09a</td><td>FK09a/FB09a</td><td>176F4174</td></tr>
</table>
</div>

<span id="page-206"></span>

**Table 122: Code Numbers for Ordering Options and Accessories -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Category</strong></th><th><strong>Part name</strong></th><th><strong>Compatibility</strong></th><th><strong>Code number</strong></th></tr>
<tr><td rowspan="4"></td><td>HF Common mode core kit, FK10a/FB10a</td><td>FK10a/FB10a</td><td>176F4175</td></tr>
<tr><td>HF Common mode core kit, FK10b/FB10b</td><td>FK10b/FB10b</td><td>TBD</td></tr>
<tr><td>HF Common mode core kit, FK11/FB11</td><td>FK11/FB11</td><td>176F4176</td></tr>
<tr><td>HF Common mode core kit for FK12/FB12</td><td>FK12/FB12</td><td>176F4177</td></tr>
<tr><td rowspan="6"><strong>Touch protection kits</strong></td><td>Touch protection kit, FK09a/FB09a</td><td>FK09a/FB09a</td><td>176F4164</td></tr>
<tr><td>Touch protection kit, FK09c/FB09c</td><td>FK09c/FB09c</td><td>176F4163</td></tr>
<tr><td>Touch protection kit, FK10a/FB10a</td><td>FK10a/FB10a</td><td>176F4161</td></tr>
<tr><td>Touch protection kit, FK10c/FB10c</td><td>FK10c/FB10c</td><td>176F4162</td></tr>
<tr><td>Touch protection kit, FK11/FB11</td><td>FK11/FB11</td><td>176F4132</td></tr>
<tr><td>Touch protection kit, FK12/FB12</td><td>FK12/FB12</td><td>176F4135</td></tr>
<tr><td rowspan="5"><strong>Ground bar kits</strong></td><td>Ground bar kit, FK09a/FB09a<sup>(1)(1)</sup></td><td>FK09a/FB09a</td><td>176F4170</td></tr>
<tr><td>Ground bar kit, FK09c/FB09c</td><td>FK09c/FB09c</td><td>176F4186</td></tr>
<tr><td>Ground bar kit, FK10a/FB10a<sup>(1)</sup></td><td>FK10a/FB10a</td><td>176F4171</td></tr>
<tr><td>Ground bar kit, FK10c/FB10c</td><td>FK10c/FB10c</td><td>176F4187</td></tr>
<tr><td>Ground bar kit for FK11/FB11, FK12/FB12<sup>(2)(2)</sup></td><td>FK11/FB11, FK12/FB12</td><td>176F4188</td></tr>
<tr><td><strong>Multi-wire kits</strong></td><td>Multi-wire kit, Fx09–Fx10</td><td>Fx09-Fx10</td><td>176F4189</td></tr>
</table>
</div>

_1) If a common-mode filter kit is used, it is not possible to use a ground bar kit._

_2) If a common-mode filter kit is used, components of the ground bar kit cannot be installed for the output side._

## 12.5 Ordering Self-service Parts

Parts that may need to be replaced during the lifetime of the drive are available as spare parts. Available self-service parts are listed in <u>Table 123. For other parts, contact Danfoss. A list of available spare parts for products can also be found at store.danfoss.com.</u>

**Table 123: List of Self-service Parts**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Part type</strong></th><th><strong>Part name</strong></th><th><strong>Used in</strong></th><th><strong>Code number</strong></th></tr>
<tr><td rowspan="2"><strong>Accessory bags</strong></td><td>Accessory bag FB/FK03</td><td>FK03, FB03</td><td>136B5110</td></tr>
<tr><td>Accessory bag FB/FK05</td><td>FK05, FB05</td><td>136B5111</td></tr>
</table>
</div>

<span id="page-207"></span>

**Table 123: List of Self-service Parts -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Part type</strong></th><th><strong>Part name</strong></th><th><strong>Used in</strong></th><th><strong>Code number</strong></th></tr>
<tr><td rowspan="15"><strong>Control covers</strong></td><td>Terminal cover iC7 FA02a</td><td>FA02a</td><td>136B2056</td></tr>
<tr><td>Terminal cover iC7 FA02b</td><td>FA02b</td><td>136B2059</td></tr>
<tr><td>Terminal cover iC7 FA04a-FA05a</td><td>FA04a, FA05a</td><td>136B2058</td></tr>
<tr><td>Terminal cover iC7 FA04b-FA05b</td><td>FA04b, FA05b</td><td>136B2061</td></tr>
<tr><td>Front cover IP21 - FK03</td><td>FK03</td><td>136B5105</td></tr>
<tr><td>Front cover IP21 - FK05</td><td>FK05</td><td>136B5106</td></tr>
<tr><td>Front cover IP55 - FB03</td><td>FB03</td><td>136B5100</td></tr>
<tr><td>Front cover IP55 - FB03</td><td>FB05</td><td>136B5101</td></tr>
<tr><td>Gasket - Front cover IP55 FB03</td><td>FB03</td><td>136B5102</td></tr>
<tr><td>Gasket - Front cover IP55 FB05</td><td>FB05</td><td>136B5103</td></tr>
<tr><td>Screws - Front cover FK/FB02-05</td><td>FK02–FK05/FB02–FB05</td><td>136B5104</td></tr>
<tr><td>Side cover FA04a</td><td>FA04a</td><td>136B2067</td></tr>
<tr><td>Side cover FA04b</td><td>FA04b</td><td>136B2070</td></tr>
<tr><td>Side cover FA05a</td><td>FA05a</td><td>136B2068</td></tr>
<tr><td>Side cover FA05b</td><td>FA05b</td><td>136B2071</td></tr>
<tr><td rowspan="5"><strong>Control panel cradles</strong></td><td>Control panel cradle FA02a</td><td>FA02a</td><td>136B2062</td></tr>
<tr><td>Control panel cradle FA02b</td><td>FA02b</td><td>136B2064</td></tr>
<tr><td>Control panel cradle FA03a-FA05a</td><td>FA03a–FA05a</td><td>136B2063</td></tr>
<tr><td>Control panel cradle FA03b-FA05b</td><td>FA03b–FA05b</td><td>136B2065</td></tr>
<tr><td>Control panel cradle Fx06-Fx08</td><td>Fx06–Fx08</td><td>136B2943</td></tr>
<tr><td rowspan="10"><strong>Control connectors</strong></td><td>Control board connectors (X31, X32, X61)</td><td>Control board</td><td>136B1927</td></tr>
<tr><td>I/O connector (X4)</td><td>Control board B5S/A5S</td><td>136B6926</td></tr>
<tr><td>I/O connectors (X11, X12, X101, X102)</td><td>Basic I/O board</td><td>136B1924</td></tr>
<tr><td>I/O connectors (X101, X102, X103)</td><td>Relay Option OC7R0</td><td>136B3162</td></tr>
<tr><td>I/O connector (X14)</td><td>General Purpose I/O OC7C0</td><td>136B3160</td></tr>
<tr><td>I/O connector (X54)</td><td>Temperature Measurement OC7T0</td><td>181B6557</td></tr>
<tr><td>STO jumper clip</td><td>Fx02–Fx12</td><td>136B3093</td></tr>
<tr><td>Option connector</td><td>Options</td><td>136B1570</td></tr>
<tr><td>Control panel cradle FK02-05</td><td>FK03, FK05</td><td>136B5094</td></tr>
<tr><td>Control panel cradle FB02-05</td><td>FB03, FB05</td><td>136B5095</td></tr>
<tr><td rowspan="3"><strong>Power connectors</strong></td><td>Power connectors FA02-FA03</td><td>FA02</td><td>136B2072</td></tr>
<tr><td>Power connectors FA04</td><td>FA04</td><td>136B2073</td></tr>
<tr><td>Power connectors FA05</td><td>FA05</td><td>136B2074</td></tr>
</table>
</div>

<span id="page-208"></span>

**Table 123: List of Self-service Parts -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Part type</strong></th><th><strong>Part name</strong></th><th><strong>Used in</strong></th><th><strong>Code number</strong></th></tr>
<tr><td rowspan="14"><strong>Input plates</strong></td><td>Input plate - Metric FB/FK03 - M25</td><td>FK03/FB03</td><td>136B5107</td></tr>
<tr><td>Input plate - Metric FB/FK03 - M32/M25</td><td>FK03/FB03</td><td>136B5108</td></tr>
<tr><td>Input plate - Metric FB/FK05 - M32/M25</td><td>FK05/FB05</td><td>136B5109</td></tr>
<tr><td>Input plate - Imperial FB/FK03 - 3/4 in</td><td>FK03/FB03</td><td>136B5138</td></tr>
<tr><td>Inp. plate - Imperial FB/FK05 - 1&amp;3/4 in</td><td>FK05/FB05</td><td>136B5139</td></tr>
<tr><td>Inp. plate - Imperial FB/FK05 - 1&amp;3/4 in</td><td>FK05/FB05</td><td>136B5140</td></tr>
<tr><td>Input plate FK/FB06 with gasket</td><td>FK06, FB06</td><td>136B2939</td></tr>
<tr><td>Input plate FK/FB07 with gasket</td><td>FK07, FB07</td><td>136B2940</td></tr>
<tr><td>Input plate FK/FB08 with gasket</td><td>FK08, FB08</td><td>136B2941</td></tr>
<tr><td>Gasket for input plate - FB03</td><td>FB03</td><td>136B7232</td></tr>
<tr><td>Gasket for input plate - FB05</td><td>FB05</td><td>136B7233</td></tr>
<tr><td>Gasket for input plate - FB06</td><td>FB06</td><td>136B7278</td></tr>
<tr><td>Gasket for input plate - FB07</td><td>FB07</td><td>136B7279</td></tr>
<tr><td>Gasket for input plate - FB08</td><td>FB08</td><td>136B7280</td></tr>
<tr><td rowspan="6"><strong>EMC plates</strong></td><td>Power connectors and EMC plate FA02-FA03</td><td>FA02</td><td>136B1921</td></tr>
<tr><td>Power connectors and EMC plate FA04</td><td>FA04</td><td>136B1922</td></tr>
<tr><td>Power connectors and EMC plate FA05</td><td>FA05</td><td>136B1923</td></tr>
<tr><td>EMC plate FA06</td><td>FA06</td><td>136B3507</td></tr>
<tr><td>EMC plate FA07</td><td>FA07</td><td>136B3508</td></tr>
<tr><td>EMC plate FA08</td><td>FA08</td><td>136B3509</td></tr>
<tr><td rowspan="6"><strong>Control EMC plates</strong></td><td>EMC plate Slot A</td><td>Fx02–Fx12</td><td>136B2076</td></tr>
<tr><td>EMC plate Slot B</td><td>FA02–FA05</td><td>136B1925</td></tr>
<tr><td>EMC plate Slot C-E</td><td>Fx03–Fx12</td><td>136B1928</td></tr>
<tr><td>Fieldbus EMC plate FA02-FA08</td><td>FA02–FA08</td><td>136B1926</td></tr>
<tr><td>Fieldbus EMC plate FA09-FA12</td><td>FA09–FA12</td><td>176F3529</td></tr>
<tr><td>Fieldbus EMC plate FK/FB02-12</td><td>FK02–FK12/FB02–FB12</td><td>136B5099</td></tr>
<tr><td rowspan="5"><strong>Fans</strong></td><td>Main fan FA02</td><td>FA02</td><td>136B2077</td></tr>
<tr><td>Main fan FA04</td><td>FA04</td><td>136B2079</td></tr>
<tr><td>Main fan FA05</td><td>FA05</td><td>136B2080</td></tr>
<tr><td>Main fan FB/FK03</td><td>FK03, FB03</td><td>136B5112</td></tr>
<tr><td>Main fan FB/FK05</td><td>FK05, FB05</td><td>136B5113</td></tr>
<tr><td><strong>Door filter</strong></td><td>Door filter for FK09-FK12/FB09-FB12</td><td>FK09–FK12/FB09–FB12</td><td>176F3353</td></tr>
</table>
</div>

<span id="page-209"></span>

<span id="page-210"></span>

![](_img/p0210-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
