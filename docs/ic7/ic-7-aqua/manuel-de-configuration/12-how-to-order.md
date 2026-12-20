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

|**Model code**|**Function**|
|---|---|
|iC7-30|Product group: iC7-30|
|FA|Product category: Freq. converter, air-cooled|
|3N|Product type: 3~ (3 phase power supply)|
|04|Mains voltage: 380–480 V AC|
|38A0|Current rating: 38 A|
|E20|Protection rating: IP20/UL Open Type|
|F1|EMC category: C1 & C2 category (built-in EMC filter)|
|+ALDC|DC terminals|

<span id="page-189"></span>

**Table 94: Example of a Final Model Code -** (continued)

|**Model code**|**Function**|
|---|---|
|+BAMR|Modbus RTU OC7MR|
|+BDBA|Standard I/O: 4xDI, 2xDI/O, 2xAI, 1xAO, 2xRO|
|+BEG1|Safe Torque Off, Internal diagnostics, not upgradable|
|+BF20|Control Panel 2.8 OPX20|
|+CAC0|General Purpose I/O OC7C0 in slot A|
|+DAAQ|iC7-Aqua|

The model code is made up of a mandatory section that describes the basic power hardware (22 characters), and a section that indicates other feature categories (identified as a "Plus code"). Selections in the mandatory part of the model code have fixed positions.

**Table 95: Mandatory Elements in the Model Code**

|**Position**|**Example**|**Function**|
|---|---|---|
|1–6|iC7-30|Product group|
|7–8|FA|Product category|
|9–10|3N|Product type|
|11–12|04|Mains voltage|
|14–17|38A0|Current rating|
|18–20|E20|Protection rating|
|21–22|F1|EMC category|

Further selections are indicated as fixed character strings with a plus sign (+) as the separator between each feature-specific string. The first 2 characters after the plus sign indicate the feature group, and the remaining characters indicate the selection. When configured, the codes are listed in alphabetical order. A standard selection is defined for the products, which is indicated in this guide in **bold** text, and is not shown in the model code. Only if another selection is made, it is shown in the model code.

The feature category groups are introduced in <u>Table 96.</u>

**Table 96: Plus Code Groups in the Model Code**

|**Plus code group**|**Description**|
|---|---|
|+Axxx|Optional power hardware features|
|+Bxxx|Control hardware|
|+Cxxx|Control options|
|+Dxxx|Application software and additional functionality|
|+Exxx|Customized settings (for reference only)|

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

|**Element**|**Code**|**Description**|**FA02–FA05**|**FA06–FA08**|**FA09–FA12**|
|---|---|---|---|---|---|
|Product group|iC7-30|iC7-30|X|X|X|
|Product category|FA|Frequency con-<br>verter, air-cooled|X|X|X|
|Product type|3N|3~ (3 phase)|X|X|X|
|Mains voltage<sup>(1)(1)</sup>|04|380–480 V AC|X|X|X|
|Current rating<sup>(1)</sup>|01A3–1260|The drive rating in<br>amperes.|SeeRatings<br>.|||
|Protection rating|E20|IP20/UL Open Type|X|X|X|
|EMC category<sup>(2)(2)</sup>|F1|C1 and C2 category|X|X|–|
||F2|C2 category|X|X|X|
||F3|C3 category|X|X|X|

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

**Table 98: Mandatory Power Hardware Elements for IP21/UL Type 1 Drives (FK03, FK05–FK12)**

|**Element**|**Code**|**Description**|**FK03, FK05–FK08**|**FK09–FK12**|
|---|---|---|---|---|
|Product group|iC7-30|iC7-30|X|X|
|Product category|FA|Frequency converter, air-<br>cooled|X|X|
|Product type|3N|3~ (3 phase)|X|X|
|Mains voltage<sup>(1)(1)</sup>|04|380–480 V AC|X|X|
|Current rating<sup>(1)</sup>|01A3–1260|The drive rating in am-<br>peres.|SeeRatings<br>.||
|Protection rating|E21|IP21/UL Type 1|X|X|
|EMC category<sup>(2)(2)</sup>|F1|C1 and C2 category|X|–|
||F2|C2 category|X|X|
||F3|C3 category|X|X|

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

<span id="page-191"></span>

**Table 99: Mandatory Power Hardware Elements for IP54/IP55/UL Type 12 Drives (FB03, FB05–FB12)**

|**Element**|**Code**|**Description**|**FB03, FB05–FB08**|**FB09–FB12**|
|---|---|---|---|---|
|Product group|iC7-30|iC7-30|X|X|
|Product category|FA|Frequency converter, air-<br>cooled|X|X|
|Product type|3N|3~ (3 phase)|X|X|
|Mains voltage<sup>(1)(1)</sup>|04|380–480 V AC|X|X|
|Current rating<sup>(1)</sup>|01A3–1260|The drive rating in am-<br>peres.|SeeRatings<br>.||
|Protection rating|E54|IP54/UL Type 12|X|X|
|EMC category<sup>(2)(2)</sup>|F1|C1 and C2 category|X|–|
||F2|C2 category|X|X|
||F3|C3 category|X|X|

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

##### Ultra low-harmonic drives

**Table 100: Mandatory Power Hardware Elements for Ultra Low-harmonic Drives (FK07, FB07, FA10b, FK10b, FB10b)**

|**Element**|**Code**|**Description**|**FA10b**|**FK07, FK10b**|**FB07, FB10b**|
|---|---|---|---|---|---|
|Product group|iC7-30|iC7-30|X|X|X|
|Product category|FA|Frequency con-<br>verter, air-cooled|X|X|X|
|Product type|3H|3~ (3 phase), low-<br>harmonic drive|X|X|X|
|Mains voltage<sup>(1)(1)</sup>|04|380–480 V AC|X|X|X|
|Current rating<sup>(1)</sup>|43A0-302A|The drive rating in<br>amperes.|SeeRatings<br>.|||
|Protection Rating|E20|IP20/UL Open Type|X|–|–|
||E21|IP21/UL Type 1|–|X|–|
||E54|IP54/ UL Type 12|–|–|X<sup>(2)</sup>|
||E55|IP55/UL Type 12|–|–|X<sup>(3)</sup>|
|EMC category<sup>(4)</sup>|F2|C2 category|X|X|X|

_1) The mains voltage and current rating codes form the product code that is used to identify a frame, for example, in the product label and in Specifications in this guide._

_2) Applies to FB10b._

_3) Applies to FB07._

_4) For more information on the compliance level and recommended cable lengths, see 8.10.2 Emission Requirements._

### 12.2.3 Optional Power Hardware (+Axxx)

Additional hardware features can be selected as listed in Table 101, <u>Table 102, Table 103, and Table 104. If a selection is not made when</u> ordering a drive, the standard selection (shown in bold) is applied.

<span id="page-192"></span>

##### Optional power hardware selections for 6-pulse frequency converters

**Table 101: Optional Power Hardware Components (Category +Axxx) for IP20/UL Open Type Drives (FA02–FA12)**

|**Function**|**Model code**|**Selection description**|**FA02–FA05**|**FA06–FA08**|**FA09–FA12**|
|---|---|---|---|---|---|
|Cable entry and input plate|**+AAST**|Standard plate|–|X|X|
|Extra environmental protection|**+AGXX**|None|X|X|–|
||+AGCX|Coated boards|O|O|X|
|Mains input device|**+AJXX**|None|X|X|X|
||+AJFX|AC fuses|–|–|O|
|DC terminals|**+ALXX**|None|–|X|X|
||+ALDC|Yes|X|O|O<sup>(1)</sup>|
|Heat sink access panel|**+APXX**|None|X|X|X|
||+APHS|Yes|–|–|O<sup>(2)</sup>|

_1) DC terminals are not available for Fx10b, FA11, and FA12 frames._

_2) Not applicable for frame FA10b._

**Table 102: Optional Power Hardware Components (Category +Axxx) for IP21/UL Type 1 Drives (FK03, FK05–FK12)**

|**Function**|**Model code**|**Selection description**|**FK03–FK05**|**FK06–FK08**|**FK09–FK12**|
|---|---|---|---|---|---|
|Cable entry and input plate|+AAST|Standard plate|–|X|X|
||+AAME|Input plate, metric holes|X|–|–|
||+AAIM|Input plate, imperial holes|X|–|–|
|Extra environmental protection|**+AGXX**|None|X|X|–|
||+AGCX|Coated boards|O|O|X|
|Humidity protection device|**+AHXX**|None|X|X|X|
||+AHHS|Space Heater|–|–|O|
|Integrated common-mode filter|**+AIXX**|None|X|X|X|
||+AIC1|Yes|–|–|X<sup>(1)</sup>|
|Mains input device|**+AJXX**|None|X|X|–|
||+AJFX|AC fuses|O|O|X|
||+AJXD|Mains switch|O|O<sup>(2)(2)</sup>|–|
||+AJFD|AC fuses and mains switch|–|O<sup>(2)</sup>|O<sup>(3)</sup>|
|DC terminals|**+ALXX**|None|–|X|X|
||+ALDC|Yes|X|O<sup>(2)</sup>|O<sup>(4)</sup>|
|Touch protection|**+AMXX**|None|X|X|X|
||+AMMX|Yes|–|–|O|
|Heat sink access panel|**+APXX**|None|X|X|X|
||+APHS|Yes|–|–|O|

_1) Only applies to FK09c and FK10c._

_2) DC terminals cannot be combined with Mains input device (Mains switch, or AC fuses and mains switch)._

_3) Only applicable in frames FK09c, FK10c, FK11, and FK12. Not applicable to the 385 A variant in frame FK09c: select the 395 A variant in frame FK10c instead._

_4) DC terminals are only available in FK09c and FK10c frames. DC terminals are not available for FK09a, FK10a, FK11 and FK12 frames._

<span id="page-193"></span>

**Table 103: Optional Power Hardware Components (Category +Axxx) for IP54/IP55/UL Type 12 Drives (FB03, FB05–FB12)**

|**Function**|**Model code**|**Selection description**|**FB03–FB05**|**FB06–FB08**|**FB09–FB12**|
|---|---|---|---|---|---|
|Cable entry and input plate|+AAST|Standard plate|–|X|X|
||+AAME|Input plate, metric holes|X|–|–|
||+AAIM|Input plate, imperial holes|X|–|–|
|Extra environmental protection|**+AGXX**|None|X|X|–|
||+AGCX|Coated boards|O|O|X|
|Humidity protection device|**+AHXX**|None|X|X|X|
||+AHHS|Space heater|–|–|O|
|Integrated common-mode filter|**+AIXX**|None|X|X|X|
||+AIC1|Yes|–|–|X<sup>(1)</sup>|
|Mains input device|**+AJXX**|None|X|X|X|
||+AJFX|AC fuses|O|O|O|
||+AJXD|Mains switch|O|O<sup>(2)(2)</sup>|–|
||+AJFD|AC fuses and mains switch|–|O<sup>(2)</sup>|O<sup>(3)</sup>|
|DC terminals|**+ALXX**|None|–|X|X|
||+ALDC|Yes|X|O<sup>(2)</sup>|O<sup>(4)</sup>|
|Touch protection|**+AMXX**|None|X|X|X|
||+AMMX|Yes|–|–|O|
|Heat sink access panel|**+APXX**|None|X|X|X|
||+APHS|Yes|–|–|O|

_1) Only applies to FB09c and FB10c._

_2) DC terminals cannot be combined with Mains Input Device (Mains switch, or AC fuses and mains switch)._

_3) Only applicable in frames FB09c, FB10c, FB11, and FB12. Not applicable to the 385 A variant in frame FB09c: select the 395 A variant in frame FB10c instead._

_4) DC terminals are only available in FB09c and FB10c frames. DC terminals are not available for FB09a, FB10a, FB11 and FB12 frames._

##### Optional power hardware selections for ultra low-harmonic drives

**Table 104: Optional Power Hardware Components (Category +Axxx) for Ultra Low-Harmonic Drives**

|**Function**|**Model**<br>**code**|**Selection description**|**FK07**|**FB07**|**FA10b**|**FK10b**|**FB10b**|
|---|---|---|---|---|---|---|---|
|Extra environmental pro-|**+AGXX**|None|X|X|–|–|–|
|tection|+AGCX|Coated Boards|O|O|X|X|X|
|Mains input device|**+AJXX**|None|X|X|–|–|–|
||+AJFX|AC fuses|O|O|X|X|X|
||+AJXD|Mains switch|O|O|–|–|–|
|Touch protection|**+AMXX**|None|X|X|X|X|X|
||+AMMX|Yes|–|–|–|O|O|

<span id="page-194"></span>

### 12.2.4 Control Board Features (+Bxxx)

Available selections for control board functionalities are listed in Table 105. If a selection is not made, the standard configuration (shown in bold) is applied. The control board type (code +BAxx) and functional safety type (code +BExx) must always be selected.

**Table 105: Control Board Features in the Model Code**

|**Function**|**Model code**|**Selection description**|
|---|---|---|
|Communication interface, X1/X2|+BAMT|Modbus TCP OS7MT|
||+BAMR|Modbus RTU OC7MR|
||+BAPX|PROFINET RT OS7PR|
||+BAEX|EtherCAT OS7EC|
||+BAIX|EtherNet/IP OS7IP|
|Standard I/O|+BDBA|Basic I/O (4 x DI, 2 x combined DI/DO, 2 x AI, 1 x AO, 2<br>x Relay)|
|Functional safety|+BEG1|STO with internal diagnostics - Not upgradable|
|Control panel|**+BF00**<sup>(1)</sup>|**Blind Panel OPX00**|
||+BF20|Control Panel 2.8 OPX20|
|Interface board|**+BIXX**<sup>(2)</sup>|None|
||+BISR<sup>(3)</sup>|MicroSD card reader and RTC|

_1) Not available for Fx09–Fx12._

_2) Selected when the standard control board B5S or B5E is used._

_3) Selected when the advanced control board A5S or A5E is used._

### 12.2.5 Functional Extension Options (+Cxxx)

For guidance on option slots, see <u>Table 106.</u>

The final code of the selection depends on the slot which the option is installed in. For example, when installing the General Purpose I/O OC7C0 option in slot B, the code is +CBC0.

The selection of options in slot B or slot C affects the selection of the control board variant. For frames FA02–FA05 selecting +CBXX in slot B results in using the standard control board (B5S, B5E) and frame FA02–FA05a. If any other selection is made, the advanced control board (A5S, A5E) and the deeper frame variants FA02b–FA05b are used. For frames FA06–FA12, FK03–FK12, and FB03–FB12, selecting +CCXX in slot C results in using the standard control board (B5S, B5E). If any other selection is made, the advanced control board (A5S, A5E) is used. For more details on the differences in functionality, see 5.5 <u>Control Unit and Interfaces.</u>

**Table 106: Functional Extension Model Codes**

|**Model code**|||||**Function**|
|---|---|---|---|---|---|
|**Slot A**|**Slot B**|**Slot C**|**Slot D**|**Slot E**||
|–|**+CBXX**|+CCXX|–|–|None – Not upgradable<sup>(1)</sup>|
|**+CAXO**|+CBX0|**+CCX0**|**+CDX0**|**+CEX0**|None|
|+CAC0|+CBC0|+CCC0|+CDC0|+CEC0|General Purpose I/O OC7C0|
|+CAR0|+CBR0|+CCR0|+CDR0|+CER0|Relay Option OC7R0|
|+CAT0|+CBT0|+CCT0|+CDT0|+CET0|Temperature Measurement OC7T0|

_1) In frames FA02a–FA05a, slots C–E are defined as +CCX0, +CDX0, and +CEX0. In all other frames, slot B is defined as +CBXX._

<span id="page-195"></span>

### 12.2.6 Application Software and Additional Functionality (+Dxxx)

The available selections for application software and additional functionalities are listed in Table 107. If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 107: Application Software and Additional Feature Selections in the Model Code**

|**Function**|**Model code**|**Selection description**|
|---|---|---|
|Product series|+DAAQ|iC7-Aqua|
|High speed enabled|**+DI6X**|None|
||+DI61|Enabled<sup>(1)</sup>|

_1) Only with special agreement due to dual-use restrictions._

### 12.2.7 Customized Settings (+Exxx)

The selections for customized settings are typically based on settings that are not selectable in the standard product offering. They are only shown to indicate possible variants.

**Table 108: Customized Settings in the Model Code**

|**Function**|**Model code**|**Selection description**|
|---|---|---|
|Customization file package ID|**+EAXXXXXX**|Customized settings of the drive indicated by a 6-digit alphanu-<br>meric value|
|Product software ID|**+ECXX**|**Latest released version**<sup>(1)</sup>|
|Technical documentation|+EGXX|None<sup>(2)</sup>|
||**+EGIN**|**Installation guide included**|
|Customer specific label|**+EJXX**|**No**|
||+EJCL|Yes|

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

|**Term**|**Description**|
|---|---|
|Product code|Frequency converter product code. The product code consists of the mains voltage code and the<br>current rating code of the model code.|
|Rated input current|The rated input current of the frequency converter as RMS and the theoretical fundamental value in<br>the selected overload capability. The RMS value is the effective value of the input currents including<br>harmonics above the fundamental current or grid frequency. The nominal input current to frequency<br>converter corresponds to the fundamental value when combined with an advanced harmonic filter.|
|Code number|The code number of the filter that matches the frequency converter operating conditions. Protection<br>ratings are IP20 and UL Open Type. An optional IP21/UL Type 1 upgrade kit is available for improved<br>protection. The optional IP21/UL Type 1 kit is available in 2 versions: with and without integrated ca-<br>pacitor disconnect circuitry.|
|Frame|The frame designation of the filter. The frame designation is used as a reference when selecting the<br>optional IP21/UL Type 1 kits.|

**Table 110: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 50 Hz Grid**

|**Frequency con**|**verter**||**Advanced Har**|**monic Filter OF**|**7P2**|||
|---|---|---|---|---|---|---|---|
|**Product code**|**Overload rat-**|**Rated input**|**Rated current**|**IP20/UL Open**|**Type**|||
||**ing**|**current 380–**<br>**414 V, RMS [A]**|**380–415 V 50**<br>**Hz [A]**|**THDi: 5%**||**THDi: 10%**||
|||||**Frame**|**Code number**|**Frame**|**Code number**|
|3N04-01A3|LO|1.3|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-01A8|LO|1.7|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-02A4|LO|2.1|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-03A0|LO|2.6|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-04A0|LO|3.4|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-05A6|LO|4.8|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-07A2|LO|6.4|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-09A2<br>3N04-09A4|LO|8.3|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-12A5|LO|11.2|–|P2AX1i|132N6802|P2AX1i|132N6818|
|3N04-16A0|LO|15.1|–|P2AX1e|132N6803|P2AX1e|132N6819|
|3N04-24A0|LO|21.7|–|P2AX2e|132N6804|P2AX2i|132N6820|
|3N04-31A0|LO|29.2|–|P2AX2e|132N6805|P2AX2i|132N6821|
|3N04-38A0|LO|35.7|–|P2AX3i|132N6806|P2AX3i|132N6822|
|3N04-43A0<br>3N04-44A0|LO|42.2|–|P2AX3i|132N6807|P2AX3i|132N6823|
|3N04-61A0|LO|55.8|–|P2AX3i|132N6808|P2AX3i|132N6824|
|3N04-73A0|LO|69.7|–|P2AX4i|132N6809|P2AX4i|132N6825|
|3N04-90A0|LO|82|–|P2AX4e|132N6810|P2AX4e|132N6826|
|3N04-106A|LO|102|–|P2AX5e|132N6811|P2AX5e|132N6827|

<span id="page-197"></span>

**Table 110: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 50 Hz Grid -** (continued)

|**Frequency con**|**verter**||**Advanced Har**|**monic Filter OF**|**7P2**|||
|---|---|---|---|---|---|---|---|
|**Product code**|**Overload rat-**|**Rated input**|**Rated current**|**IP20/UL Ope**|**n Type**|||
||**ing**|**current 380–**<br>**414 V RMS [A]**|**380–415 V 50**<br>**Hz [A]**|**THDi: 5%**||**THDi: 10%**||
|||**,**||**Frame**|**Code number**|**Frame**|**Code number**|
|3N04-147A|LO|138|–|P2AX5e|132N6812|P2AX5e|132N6828|
|3N04-170A|LO|166|–|P2AX6e|132N6813|P2AX6i|132N6829|
|3N04-206A|LO|198|–|P2AX6e|132N6814|P2AX6i|132N6831|
|3N04-245A|LO|236|–|P2AX7i|132N6815|P2AX7i|132N6832|
|3N04-302A|LO|291|–|P2AX7i|132N6816|P2AX7i|132N6833|
|3N04-385A|LO|371|–|P2AX8e|132N9618|P2AX7i|132N9620|
|3N04-395A|LO|380|–|P2AX8e|132N9618|P2AX7i|132N9620|
|3N04-480A|LO|462|–|P2AX8e|132N9619|P2AX8e|132N9621|
|3N04-588A|LO|566|–|P2AX7i|2 x 132N6816|P2AX7i|2 x 132N6833|
|3N04-685A|LO|633|–|P2AX8i|2 x 132N6817|P2AX7i|2 x 132N6834|
|3N04-736A|LO|709|–|P2AX8e|2 x 132N9618|P2AX7i|2 x 132N9620|
|3N04-799A|LO|769|–|P2AX8e|2 x 132N9618|P2AX7i|2 x 132N9620|
|3N04-893A|LO|860|–|P2AX8e|2 x 132N9619|P2AX8e|2 x 132N9621|
|3N04-1000|LO|963|–|P2AX8e|2 x 132N9619|P2AX8e|2 x 132N9621|
|3N04-1120|LO|1078|–|P2AX8e|3 x 132N9618|P2AX7i|3 x 132N9620|
|3N04-1260|LO|1200|–|P2AX8e|3 x 132N9619|P2AX8e|3 x 132N9621|

#### 12.3.1.3 Advanced Harmonic Filter OF7P2, 380–415 V, 60 Hz Supply

**Table 111: Terminology Used in the Advanced Harmonic Filter Selection Table**

|**Term**|**Description**|
|---|---|
|Product code|Frequency converter product code. The product code consists of the mains voltage code and the<br>current rating code of the model code.|
|Rated input current|The rated input current of the frequency converter as RMS and the theoretical fundamental value in<br>the selected overload capability. The RMS value is the effective value of the input currents including<br>harmonics above the fundamental current or grid frequency. The nominal input current to frequency<br>converter corresponds to the fundamental value when combined with an advanced harmonic filter.|
|Code number|The code number of the filter that matches the frequency converter operating conditions. Protection<br>ratings are IP20 and UL Open Type. An optional IP21/UL Type 1 upgrade kit is available for improved<br>protection. The optional IP21/UL Type 1 kit is available in 2 versions: with and without integrated ca-<br>pacitor disconnect circuitry.|
|Frame|The frame designation of the filter. The frame designation is used as a reference when selecting the<br>optional IP21/UL Type 1 kits.|

<span id="page-198"></span>

**Table 112: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 60 Hz Supply**

|**Frequency**<br>**converter**|||**Advanced Har**|**monic Filter OF**|**7P2**|||
|---|---|---|---|---|---|---|---|
|**Product code**|**Overload rat-**<br>|**Rated input**<br>|**Rated current**<br>|**IP20/UL Ope**|**n Type**|||
||**ing**|**current 380–**<br>**414 V, RMS [A]**|**380–415 V**<br>**60 Hz [A]**|**THDi: 5%**||**THDi: 10%**||
|||||**Frame**|**Code number**|**Frame**|**Code number**|
|3N04-01A3|LO|1.3|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-01A8|LO|1.7|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-02A4|LO|2.1|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-03A0|LO|2.6|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-04A0|LO|3.4|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-05A6|LO|4.8|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-07A2|LO|6.4|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-09A2<br>3N04-09A4|LO|8.3|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-12A5|LO|11.2|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-16A0|LO|15.1|–|P2AX1e|132N6492|P2AX1e|132N6786|
|3N04-24A0|LO|21.7|–|P2AX2e|132N6496|P2AX2i|132N6787|
|3N04-31A0|LO|29.2|–|P2AX2e|132N6497|P2AX2i|132N6788|
|3N04-38A0|LO|35.7|–|P2AX3i|132N6498|P2AX3i|132N6789|
|3N04-43A0<br>3N04-44A0|LO|42.2|–|P2AX3i|132N6499|P2AX3i|132N6790|
|3N04-61A0|LO|55.8|–|P2AX3i|132N6500|P2AX3i|132N6791|
|3N04-73A0|LO|69.7|–|P2AX4i|132N6501|P2AX4i|132N6792|
|3N04-90A0|LO|82|–|P2AX4e|132N6502|P2AX4e|132N6793|
|3N04-106A|LO|102|–|P2AX5e|132N6503|P2AX5e|132N6794|
|3N04-147A|LO|138|–|P2AX5e|132N6506|P2AX5e|132N6795|
|3N04-170A|LO|166|–|P2AX6e|132N6510|P2AX6i|132N6796|
|3N04-206A|LO|198|–|P2AX7i|132N6511|P2AX6i|132N6798|
|3N04-245A|LO|236|–|P2AX7i|132N6512|P2AX7i|132N6799|
|3N04-302A|LO|291|–|P2AX8i|132N6513|P2AX7i|132N6800|
|3N04-385A|LO|371|–|P2AX8e|132N6514|P2AX7e|132N6801|
|3N04-395A|LO|380|–|P2AX8e|132N6514|P2AX7e|132N6801|
|3N04-480A|LO|462|–|P2AX8e|132N9615|P2AX8e|132N9617|
|3N04-588A|LO|566|–|P2AX8i|2 x 132N6513|P2AX7i|2 x 132N6800|
|3N04-685A|LO|633|–|P2AX8e|2 x 132N6514|P2AX7e|2 x 132N6801|
|3N04-736A|LO|709|–|P2AX8e|2 x 132N6514|P2AX7e|2 x 132N6801|
|3N04-799A|LO|769|–|P2AX8e|2 x 132N9614|P2AX7e|2 x 132N9616|
|3N04-893A|LO|860|–|P2AX8e|2 x 132N9615|P2AX8e|2 x 132N9617|

<span id="page-199"></span>

**Table 112: Selection Table for Advanced Harmonic Filter OF7P2, 380–415 V, 60 Hz Supply -** (continued)

|**Frequency**|||**Advanced Har**|**monic Filter OF**|**7P2**|||
|---|---|---|---|---|---|---|---|
|**converter**||||||||
|**Product code**|**Overload rat-**|**Rated input**|**Rated current**|**IP20/UL Ope**|**n Type**|||
||**ing**|**current 380–**<br>**414 V RMS [A]**|**380–415 V**<br>**60 Hz [A]**|**THDi: 5%**||**THDi: 10%**||
|||**,**||**Frame**|**Code number**|**Frame**|**Code number**|
|3N04-1000|LO|963|–|P2AX8e|2 x 132N9615|P2AX8e|2 x 132N9617|
|3N04-1120|LO|1078|–|P2AX8e|3 x 132N9614|P2AX7e|3 x 132N9616|
|3N04-1260|LO|1200|–|P2AX8e|3 x 132N9615|P2AX8e|3 x 132N9617|

#### 12.3.1.4 Advanced Harmonic Filter OF7P2, 440–480 V, 60 Hz Supply

**Table 113: Terminology Used in the Advanced Harmonic Filter Selection Table**

|**Term**|**Description**|
|---|---|
|Product code|Frequency converter product code. The product code consists of the mains voltage code and the<br>current rating code of the model code.|
|Rated input current|The rated input current of the frequency converter as RMS and the theoretical fundamental value in<br>the selected overload capability. The RMS value is the effective value of the input currents including<br>harmonics above the fundamental current or grid frequency. The nominal input current to frequency<br>converter corresponds to the fundamental value when combined with an advanced harmonic filter.|
|Code number|The code number of the filter that matches the frequency converter operating conditions. Protection<br>ratings are IP20 and UL Open Type. An optional IP21/UL Type 1 upgrade kit is available for improved<br>protection. The optional IP21/UL Type 1 kit is available in 2 versions: with and without integrated ca-<br>pacitor disconnect circuitry.|
|Frame|The frame designation of the filter. The frame designation is used as a reference when selecting the<br>optional IP21/UL Type 1 kits.|

**Table 114: Selection Table for Advanced Harmonic Filter OF7P2, 440–480 V, 60 Hz Supply**

|**Frequency con**|**verter**||**Advanced Har**|**monic Filter OF**|**7P2**|||
|---|---|---|---|---|---|---|---|
|**Product code**|**Overload rat-**|**Rated input**|**Rated current**|**IP20/UL Ope**|**n Type**|||
||**ing**|**current 415–**<br>**480 V RMS [A]**|**440–480 V 60**<br>**Hz [A]**|**THDi: 5%**||**THDi: 10%**||
|||**,**||**Frame**|**Code number**|**Frame**|**Code number**|
|3N04-01A3|LO|1.2|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-01A8|LO|1.5|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-02A4|LO|1.9|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-03A0|LO|2.2|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-04A0|LO|2.9|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-05A6|LO|4.1|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-07A2|LO|5.5|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-09A2<br>3N04-09A4|LO|7.2|–|P2AX1i|132N6491|P2AX1i|132N6785|
|3N04-12A5|LO|9.7|–|P2AX1i|132N6491|P2AX1i|132N6785|

![](_img/p0199-08.png){width=720px}

<span id="page-200"></span>

**Table 114: Selection Table for Advanced Harmonic Filter OF7P2, 440–480 V, 60 Hz Supply -** (continued)

|**Frequency con**|**verter**||**Advanced Har**|**monic Filter OF**|**7P2**|||
|---|---|---|---|---|---|---|---|
|**Product code**|**Overload rat-**|**Rated input**|**Rated current**|**IP20/UL Ope**|**n Type**|||
||**ing**|**current 415–**|**440–480 V 60**|||||
|||<br>**480 V, RMS [A]**|<br>**Hz [A]**|**THDi: 5%**||**THDi: 10%**||
|||||**Frame**|**Code number**|**Frame**|**Code number**|
|3N04-16A0|LO|13.0|–|P2AX1e|132N6492|P2AX1e|132N6786|
|3N04-24A0|LO|18.6|–|P2AX2e|132N6496|P2AX2i|132N6787|
|3N04-31A0|LO|25.1|–|P2AX2e|132N6497|P2AX2i|132N6788|
|3N04-38A0|LO|30.7|–|P2AX3i|132N6498|P2AX3i|132N6789|
|3N04-43A0<br>3N04-44A0|LO|36.3|–|P2AX3i|132N6499|P2AX3i|132N6790|
|3N04-61A0|LO|49.4|–|P2AX3i|132N6500|P2AX3i|132N6791|
|3N04-73A0|LO|61.2|–|P2AX4i|132N6501|P2AX4i|132N6792|
|3N04-90A0|LO|71.9|–|P2AX4e|132N6502|P2AX4e|132N6793|
|3N04-106A|LO|90.0|–|P2AX5e|132N6503|P2AX5e|132N6794|
|3N04-147A|LO|123|–|P2AX5e|132N6506|P2AX5e|132N6795|
|3N04-170A|LO|147|–|P2AX6e|132N6510|P2AX6i|132N6796|
|3N04-206A|LO|189|–|P2AX7i|132N6511|P2AX6i|132N6798|
|3N04-245A|LO|231|–|P2AX7i|132N6512|P2AX7i|132N6799|
|3N04-302A|LO|291|–|P2AX8i|132N6513|P2AX7i|132N6800|
|3N04-385A|LO|350|–|P2AX8e|132N6514|P2AX7e|132N6801|
|3N04-395A|LO|350|–|P2AX8e|132N6514|P2AX7e|132N6801|
|3N04-480A|LO|439|–|P2AX8e|132N9615|P2AX8e|132N9617|
|3N04-588A|LO|501|–|P2AX8i|2 x 132N6513|P2AX7i|2 x 132N6800|
|3N04-685A|LO|568|–|P2AX8i|2 x 132N6513|P2AX7i|2 x 132N6800|
|3N04-736A|LO|633|–|P2AX8e|2 x 132N6514|P2AX7e|2 x 132N6801|
|3N04-799A|LO|703|–|P2AX8e|2 x 132N6514|P2AX7e|2 x 132N6801|
|3N04-893A|LO|755|–|P2AX8e|2 x 132N9614|P2AX7e|2 x 132N9616|
|3N04-1000|LO|863|–|P2AX8e|2 x 132N9615|P2AX8e|2 x 132N9617|
|3N04-1120|LO|990|–|P2AX8e|3 x 132N6514|P2AX7e|3 x 132N6801|
|3N04-1260|LO|1107|–|P2AX8e|3 x 132N9614|P2AX7e|3 x 132N9616|

#### 12.3.1.5 IP21/UL Type 1 Kits and Backplates for Advanced Harmonic Filter OF7P2

**Table 115: Terminology Used in Advanced Harmonic Filter OF7P2 IP21/UL Type 1 Kit Selection Tables**

|**Term**|**Description**|
|---|---|
|Frame|Cabinet designation of the filter with IP20/UL Type 1 protection rating.|
|IP21/Type 1 kit|The optional kits are designed as generic kits that match the individual cabinets of the|
||harmonic filter. The upgrade kit is meant for field installation.|

<span id="page-201"></span>

**Table 115: Terminology Used in Advanced Harmonic Filter OF7P2 IP21/UL Type 1 Kit Selection Tables  -** (continued)

|**Term**|**Description**|
|---|---|
|Basic kit|Basic kit without integrated circuitry for disconnecting the capacitors in the filter. This kit<br>upgrades the protection rating of the filter to IP21/UL Type 1.|
|With integrated circuitry|Basic kit with integrated circuitry for disconnecting the capacitors in the filter. This kit<br>upgrades the filter to IP21/UL Type 1 protection rating and includes integrated circuitry<br>for disconnecting the capacitors in the filter by a dedicated frequency converter con-<br>trol function. The kits are generic kits that support the complete harmonic filter program<br>with individual settings matching the grid supply voltage.|
|Frame IP21/Type 1|The cabinet designation of the complete filter with the IP21/UL Type 1 kit mounted.|

**Table 116: Accessories for Advanced Harmonic Filter OF7P2**

|**IP21 upgrade kit (accessory)**||||**Backplate**|
|---|---|---|---|---|
|**Basic kit**||**Kit with integrated capacitor disco**|**nnect circuitry**||
|**Name**|**Code number**|**Name**|**Code number**|**Code number**|
|IP21/UL Type 1 kit - P2KX1b|136B3119|IP21/UL Type 1 kit w/contactor -<br>P2KX1b|136B3132|130B3283|
|IP21/UL Type 1 kit - P2KX2b|136B3120|IP21/UL Type 1 kit w/contactor -<br>P2KX2b|136B3133|130B3284|
|IP21/UL Type 1 kit - P2KX3b|136B3121|IP21/UL Type 1 kit w/contactor -<br>P2KX3b|136B3134|130B3285|
|IP21/UL Type 1 kit - P2KX4b|136B3122|IP21/UL Type 1 kit w/contactor -<br>P2KX4b|136B3135|130B3286|
|IP21/UL Type 1 kit - P2KX5b|136B3123|IP21/UL Type 1 kit w/contactor -<br>P2KX5b|136B3136|130B3287|
|IP21/UL Type 1 kit - P2KX6b|136B3124|IP21/UL Type 1 kit w/contactor -<br>P2KX6b|136B3137|130B3287|
|IP21/UL Type 1 kit - P2KX7b|136B3125|IP21/UL Type 1 kit w/contactor -<br>P2KX7b|136B3138|130B3288|
|IP21/UL Type 1 kit - P2KX8b|136B3126|IP21/UL Type 1 kit w/contactor -<br>P2KX8b|136B3139|130B3288|

### 12.3.2 Sine-wave Filters

#### 12.3.2.1 Sine-wave Filter Selection Guidelines

Sine-wave filters are selected to match the output current of the frequency converter. Select a filter that matches the overload rating (LO or HO1) selected for the application and supply voltage.

For details on selecting and ordering a sine-wave filter, see 12.3.2.2 <u>Sine-wave Filter OF7S1.</u>

For information on filters for frames Fx09–Fx12, contact Danfoss.

For information on installing filters, see _iC7 Series Sine-wave Filter OF7S1 Installation Guide_ .

<span id="page-202"></span>

#### 12.3.2.2 Sine-wave Filter OF7S1

**Table 117: Terminology Used in Sine-wave Filter Selection Table**

|**Term**|**Description**|
|---|---|
|Product code|The product code of the frequency converter. The product code consists of the mains<br>voltage code and current rating code of the model code.|
|Overload setting|The overload setting of the frequency converter.|
|Rated output current|The rated output current of the frequency converter in the given voltage supply range<br>and selected overload capability.|
|Rated current|The rated current of the filter in the given voltage supply range, 0–70 Hz motor fre-<br>quency.|
|Code number|Code number of the sine-wave filter that matches the frequency converter operating<br>conditions. Protection ratings are IP00 or IP20 and UL Open Type. An optional IP21/UL<br>Type 1 upgrade kit is available.|
|Frame|The frame designation of the filter, which is also used as the reference in mechanical<br>drawings.|

**Table 118: Selection Table for Sine-wave Filter OF7S1 for iC7-Aqua Frames Fx02–Fx08**

|**Frequency c**|**onverter**|||**Sine-wave f**|**ilter**|||||
|---|---|---|---|---|---|---|---|---|---|
|**Product**|**Overload**|**Rated outp**|**ut current**|**Rated curre**|**nt**|**IP00/UL Ope**|**n Type**|**IP20/UL Op**|**en Type**<sup>(1)</sup>|
|**code**|**rating**|||||||||
|||**380–414 V**<br>**[A]**|**415–480 V**<br>**[A]**|**380–440 V**<br>**[A]**|**441–500 V**<br>**[A]**|**Code num-**<br>**ber**|**Frame**|**Code num-**<br>**ber**|**Frame**|
|3N04-01A3|LO|1.3|1.2|2.4|2.1|132H4239|S1C02|132H5070|S1A02|
|3N04-01A8|LO|1.8|1.6|2.4|2.1|132H4239|S1C02|132H5070|S1A02|
|3N04-02A4|LO|2.4|2.1|2.4|2.1|132H4239|S1C02|132H5070|S1A02|
|3N04-03A0|LO|3.0|2.1|4.0|3.4|132H5061|S1C02|132H5071|S1A02|
|3N04-04A0|LO|4.0|3.4|4.0|3.4|132H5061|S1C02|132H5071|S1A02|
|3N04-05A6|LO|5.6|4.8|7.2|6.3|132H5062|S1C02|132H5072|S1A02|
|3N04-07A2|LO|7.2|6.3|7.2|6.3|132H5062|S1C02|132H5072|S1A02|
|3N04-09A2<br>3N04-09A4|LO|9.2|8.2|12.5|11|132H5063|S1C02|132H5073|S1A02|
|3N04-12A5|LO|12.5|11|12.5|11|132H5063|S1C02|132H5073|S1A02|
|3N04-16A0|LO|16|14.5|16|14.5|132H5064|S1C03|132H5074|S1A03|
|3N04-24A0|LO|24|21|31|27|132H5065|S1C04|132H5075|S1A04|
|3N04-31A0|LO|31|27|31|27|132H5065|S1C04|132H5075|S1A04|
|3N04-38A0|LO|38|34|43|40|132H5066|S1C3N04|132H5077|S1A05|
|3N04-43A0<br>3N04-44A0|LO|43|40|43|40|132H5066|S1C3N04|132H5077|S1A05|
|3N04-61A0|LO|61|55|73|66|132H5067|S1C3N04|132H5078|S1A06|
|3N04-73A0|LO|73|66|73|66|132H5067|S1C3N04|132H5078|S1A06|
|3N04-90A0|LO|90|81|106|96|132H5068|S1C07|132H5080|S1A07|
|3N04-106A|LO|106|96|106|96|132H5068|S1C07|132H5080|S1A07|

<span id="page-203"></span>

**Table 118: Selection Table for Sine-wave Filter OF7S1 for iC7-Aqua Frames Fx02–Fx08 -** (continued)

|**Frequency c**|**onverter**|||**Sine-wave f**|**ilter**|||||
|---|---|---|---|---|---|---|---|---|---|
|**Product**|**Overload**|**Rated outpu**|**t current**|**Rated curre**|**nt**|**IP00/UL Ope**|**n Type**|**IP20/UL Op**|**en Type**<sup>(1)</sup>|
|**code**|**rating**|**380–414 V**|**415–480 V**|**380–440 V**|**441–500 V**|**Code num-**|**Frame**|**Code num-**|**Frame**|
|||**[A]**|**[A]**|**[A]**|**[A]**|**ber**||**ber**||
|3N04-147A|LO|147|133|170|156|132H5069|S1C08|132H5081|S1A08|
|3N04-170A|LO|170|156|170|156|132H5069|S1C08|132H5081|S1A08|

_1) Optional IP21/UL Type 1 kit available._

**Table 119: Selection Table for Sine-wave Filter OF7S1 for iC7-Aqua Frames, Fx09–Fx12**

|**Frequency conv**|**erter**|||**Sine-wave filter**|||
|---|---|---|---|---|---|---|
|**Product code**|**Overload rating**|**Rated output**<br>**current 380–**<br>**440 V [A]**|**Rated output**<br>**current 441–**<br>**500 V [A]**|**380–500 V [A]**<sup>(1)</sup>|**Sine-wave filter**<br>**model code**|**IP00 code num-**<br>**ber**|
|3N04-206A|LO|206|196|252|SIN-0270-5-0-P|141F1366|
|3N04-245A|LO|245|240|252|SIN-0270-5-0-P|141F1366|
|3N04-302A|LO|302|302|385|SIN-0410-5-0-P|181B0459|
|3N04-385A|LO|385|364|385|SIN-0410-5-0-P|181B0459|
|3N04-395A|LO|395|364|385|SIN-0410-5-0-P|181B0459|
|3N04-480A|LO|480|456|562|SIN-0600-5-0-P|141F1370|
|3N04-588A|LO|588|520|562|SIN-0600-5-0-P|141F1370|

_1) Current rating at 45 °C (113 °F) degrees ambient temperature._

**Table 120: Characteristic Values of Danfoss Sine-wave Filters for iC7-Aqua Frames Fx02–Fx12**

|**Code number**|**L [mH]**|**C [µF]**|**R [Ω]**|**Fres [Hz]**|**Fswitch min [kHz]**|
|---|---|---|---|---|---|
|132H4239, 132H5070|22.0|1.5|1.04|876|3|
|132H5061, 132H5071|12.3|3.3|0.734|790|3|
|132H5062, 132H5072|6.89|4.95|0.17|862|3|
|132H5063, 132H5073|4.4|10.2|0.0862|751|3|
|132H5064, 132H5074|3.24|12.3|0.0624|797|3|
|132H5065, 132H5075|1.76|18|0.0235|894|3|
|132H5066, 132H5077|1.15|27|0.0214|903|2.7|
|132H5067, 132H5078|0.74|90|0.00107|617|2|
|132H5068, 132H5080|0.48|135|0.00339|625|2|
|132H5069, 132H5081|0.32|210|0.0023|614|2|
|141F1366|0.29|204|0.00120|654|2.5|
|181B0459|0.2|282|0.00070|670|2.5|
|141F1370|0.12|408|0.00042|719|2.5|
|141F1373|0.084|612|0.00029|701|2.5|

<span id="page-204"></span>

**Table 120: Characteristic Values of Danfoss Sine-wave Filters for iC7-Aqua Frames Fx02–Fx12 -** (continued)

|**Code number**|**L [mH]**|**C [µF]**|**R [Ω]**|**Fres [Hz]**|**Fswitch min [kHz]**|
|---|---|---|---|---|---|
|141F1375|0.062|816|0.00020|707|2.5|
|141F1377|0.049|1200|0.00015|656|2.5|

For filters not included in table <u>Table 120, contact Danfoss.</u>

#### 12.3.2.3 IP21/UL Type 1 Upgrade Kits for S1A02–S1A08 Sine-wave Filters

**Table 121: Selection Table for IP21/UL Type 1 Upgrade Kits**

|**Sine-wave filter (IP2**|**0/UL Open type)**|**IP21/UL Type 1 acce**|**ssory kits**||
|---|---|---|---|---|
|**Code number**|**Frame**|**Code number**|**Description**|**Frame**|
|132H5070|S1A02|136B2782|IP21/UL Type 1 kit -<br>S1K02b|S1K02b|
|132H5071|S1A02|136B2782|IP21/UL Type 1 kit -<br>S1K02b|S1K02b|
|132H5072|S1A02|136B2782|IP21/UL Type 1 kit -<br>S1K02b|S1K02b|
|132H5073|S1A02|136B2782|IP21/UL Type 1 kit -<br>S1K02b|S1K02b|
|132H5074|S1A03|136B2783|IP21/UL Type 1 kit -<br>S1K03b|S1K03b|
|132H5075|S1A04|136B2784|IP21/UL Type 1 kit -<br>S1K04b|S1K04b|
|132H5077|S1A05|136B2785|IP21/UL Type 1 kit -<br>S1K05b|S1K05b|
|132H5078|S1A06|136B2786|IP21/UL Type 1 kit -<br>S1K06b|S1K06b|
|132H5080|S1A07|136B2787|IP21/UL Type 1 kit -<br>S1K07b|S1K07b|
|132H5081|S1A08|136B2788|IP21/UL Type 1 kit -<br>S1K08b|S1K08b|

## 12.4 Ordering Options and Accessories

**Table 122: Code Numbers for Ordering Options and Accessories**

|**Category**|**Part name**|**Compatibility**|**Code number**|
|---|---|---|---|
|**Control panel options**|Blind Panel OPX00|Fx02–Fx08|136B2055|
|**and accessories**|Control Panel 2.8 OPX20|Fx02–Fx12|136B3128|
||Control panel flush mounting kit|Fx02–Fx12|136B2082|
||Control panel surface mounting kit|Fx02–Fx12|136B2083|
||Control panel cable – 2.5 m|Fx02–Fx12|136B2084|
||Control panel cable – 5 m|Fx02–Fx12|136B2085|
||Control panel cable – 10 m|Fx02–Fx12|136B2086|

![](_img/p0204-10.png){width=701px}

<span id="page-205"></span>

**Table 122: Code Numbers for Ordering Options and Accessories -** (continued)

|**Category**|**Part name**|**Compatibility**|**Code number**|
|---|---|---|---|
|**Functional extensions**|General Purpose I/O OC7C0|Fx02–Fx12|136B1568|
||Relay Option OC7R0|Fx02–Fx12|136B1567|
||Temperature Measurement OC7T0|Fx02–Fx12|181B6143|
|**Cooling kits for Rittal**<br>|In-bottom/out-top cooling kit, FA09|FA09|176F4038|
|**TS8 and VX25 enclo-**<br>**sures**|In-bottom/out-back cooling kit, FA09|FA09|176F4040|
||In-back/out-top cooling kit, FA09|FA09|176F4042|
||In-back/out-back cooling kit, FA09|FA09|176F4045|
||In-back/out-back cooling kit, FK09a/FB09a|FK09a/FB09a|176F4184|
||In-back/out-back cooling kit, FK09c/FB09c|FK09c/FB09c|176F4190|
||In-bottom/out-top cooling kit, FA10|FA10|176F4039|
||In-bottom/out-back cooling kit, FA10|FA10|176F4041|
||In-back/out-top cooling kit, FA10|FA10|176F4043|
||In-back/out-back cooling kit, FA10|FA10|176F4046|
||In-back/out-back cooling kit, FK10a/FB10a|FK10a/FB10a|176F4185|
||In-back/out-back cooling kit, FK10c/FB10c|FK10c/FB10c|176F4191|
||In-bottom/out-top cooling kit for FA11 frequency converters<br>– 600 mm cabinet|FA11|176F4047|
||In-bottom/out-top cooling kit for FA11 frequency converters<br>– 800 mm cabinet|FA11|176F4192|
||In-bottom/out-back cooling kit for FA11 frequency converters<br>– 600 mm cabinet|FA11|176F4059|
||In-bottom/out-back cooling kit for FA11 frequency converters<br>– 800 mm cabinet|FA11|176F4193|
||In-back/out-top cooling kit for FA11 frequency converters|FA11|176F4061|
||In-back/out-back cooling kit for FA11 frequency converters|FA11|176F4057|
||In-bottom/out-top cooling kit for FA12 frequency converters|FA12|176F4048|
||In-bottom/out-back cooling kit for FA12 frequency converters|FA12|176F4060|
||In-back/out-top cooling kit for FA12 frequency converters|FA12|176F4062|
||In-back/out-back cooling kit for FA12 frequency converters|FA12|176F4058|
|**Pedestal kits**|400 mm Pedestal kit for FK09a/FB09a frequency converters|FK09a/FB09a|176F4034|
||200 mm Pedestal kit for FK09c/FB09c frequency converters|FK09c/FB09c|176F4036|
||400 mm Pedestal kit for FK10a/FB10a frequency converters|FK10a/FB10a|176F4035|
||400 mm Pedestal kit for FK10b/FB10b ULH frequency convert-<br>ers|FK10b/FB10b|176F4330|
||400 mm Pedestal kit for FK11/FB11 frequency converters|FK11/FB11|176F4044|
||400 mm Pedestal kit for FK12/FB12 frequency converters|FK12/FB12|176F4037|
|**Common mode core kits**|HF Common mode core kit, FK09a/FB09a|FK09a/FB09a|176F4174|

<span id="page-206"></span>

**Table 122: Code Numbers for Ordering Options and Accessories -** (continued)

|**Category**|**Part name**|**Compatibility**|**Code number**|
|---|---|---|---|
||HF Common mode core kit, FK10a/FB10a|FK10a/FB10a|176F4175|
||HF Common mode core kit, FK10b/FB10b|FK10b/FB10b|TBD|
||HF Common mode core kit, FK11/FB11|FK11/FB11|176F4176|
||HF Common mode core kit for FK12/FB12|FK12/FB12|176F4177|
|**Touch protection kits**|Touch protection kit, FK09a/FB09a|FK09a/FB09a|176F4164|
||Touch protection kit, FK09c/FB09c|FK09c/FB09c|176F4163|
||Touch protection kit, FK10a/FB10a|FK10a/FB10a|176F4161|
||Touch protection kit, FK10c/FB10c|FK10c/FB10c|176F4162|
||Touch protection kit, FK11/FB11|FK11/FB11|176F4132|
||Touch protection kit, FK12/FB12|FK12/FB12|176F4135|
|**Ground bar kits**|Ground bar kit, FK09a/FB09a<sup>(1)(1)</sup>|FK09a/FB09a|176F4170|
||Ground bar kit, FK09c/FB09c|FK09c/FB09c|176F4186|
||Ground bar kit, FK10a/FB10a<sup>(1)</sup>|FK10a/FB10a|176F4171|
||Ground bar kit, FK10c/FB10c|FK10c/FB10c|176F4187|
||Ground bar kit for FK11/FB11, FK12/FB12<sup>(2)(2)</sup>|FK11/FB11, FK12/FB12|176F4188|
|**Multi-wire kits**|Multi-wire kit, Fx09–Fx10|Fx09-Fx10|176F4189|

_1) If a common-mode filter kit is used, it is not possible to use a ground bar kit._

_2) If a common-mode filter kit is used, components of the ground bar kit cannot be installed for the output side._

## 12.5 Ordering Self-service Parts

Parts that may need to be replaced during the lifetime of the drive are available as spare parts. Available self-service parts are listed in <u>Table 123. For other parts, contact Danfoss. A list of available spare parts for products can also be found at store.danfoss.com.</u>

**Table 123: List of Self-service Parts**

|**Part type**|**Part name**|**Used in**|**Code number**|
|---|---|---|---|
|**Accessory bags**|Accessory bag FB/FK03|FK03, FB03|136B5110|
||Accessory bag FB/FK05|FK05, FB05|136B5111|

<span id="page-207"></span>

**Table 123: List of Self-service Parts -** (continued)

|**Part type**|**Part name**|**Used in**|**Code number**|
|---|---|---|---|
|**Control covers**|Terminal cover iC7 FA02a|FA02a|136B2056|
||Terminal cover iC7 FA02b|FA02b|136B2059|
||Terminal cover iC7 FA04a-FA05a|FA04a, FA05a|136B2058|
||Terminal cover iC7 FA04b-FA05b|FA04b, FA05b|136B2061|
||Front cover IP21 - FK03|FK03|136B5105|
||Front cover IP21 - FK05|FK05|136B5106|
||Front cover IP55 - FB03|FB03|136B5100|
||Front cover IP55 - FB03|FB05|136B5101|
||Gasket - Front cover IP55 FB03|FB03|136B5102|
||Gasket - Front cover IP55 FB05|FB05|136B5103|
||Screws - Front cover FK/FB02-05|FK02–FK05/FB02–FB05|136B5104|
||Side cover FA04a|FA04a|136B2067|
||Side cover FA04b|FA04b|136B2070|
||Side cover FA05a|FA05a|136B2068|
||Side cover FA05b|FA05b|136B2071|
|**Control panel cradles**|Control panel cradle FA02a|FA02a|136B2062|
||Control panel cradle FA02b|FA02b|136B2064|
||Control panel cradle FA03a-FA05a|FA03a–FA05a|136B2063|
||Control panel cradle FA03b-FA05b|FA03b–FA05b|136B2065|
||Control panel cradle Fx06-Fx08|Fx06–Fx08|136B2943|
|**Control connectors**|Control board connectors (X31, X32, X61)|Control board|136B1927|
||I/O connector (X4)|Control board B5S/A5S|136B6926|
||I/O connectors (X11, X12, X101, X102)|Basic I/O board|136B1924|
||I/O connectors (X101, X102, X103)|Relay Option OC7R0|136B3162|
||I/O connector (X14)|General Purpose I/O OC7C0|136B3160|
||I/O connector (X54)|Temperature Measurement OC7T0|181B6557|
||STO jumper clip|Fx02–Fx12|136B3093|
||Option connector|Options|136B1570|
||Control panel cradle FK02-05|FK03, FK05|136B5094|
||Control panel cradle FB02-05|FB03, FB05|136B5095|
|**Power connectors**|Power connectors FA02-FA03|FA02|136B2072|
||Power connectors FA04|FA04|136B2073|
||Power connectors FA05|FA05|136B2074|

<span id="page-208"></span>

**Table 123: List of Self-service Parts -** (continued)

|**Part type**|**Part name**|**Used in**|**Code number**|
|---|---|---|---|
|**Input plates**|Input plate - Metric FB/FK03 - M25|FK03/FB03|136B5107|
||Input plate - Metric FB/FK03 - M32/M25|FK03/FB03|136B5108|
||Input plate - Metric FB/FK05 - M32/M25|FK05/FB05|136B5109|
||Input plate - Imperial FB/FK03 - 3/4 in|FK03/FB03|136B5138|
||Inp. plate - Imperial FB/FK05 - 1&3/4 in|FK05/FB05|136B5139|
||Inp. plate - Imperial FB/FK05 - 1&3/4 in|FK05/FB05|136B5140|
||Input plate FK/FB06 with gasket|FK06, FB06|136B2939|
||Input plate FK/FB07 with gasket|FK07, FB07|136B2940|
||Input plate FK/FB08 with gasket|FK08, FB08|136B2941|
||Gasket for input plate - FB03|FB03|136B7232|
||Gasket for input plate - FB05|FB05|136B7233|
||Gasket for input plate - FB06|FB06|136B7278|
||Gasket for input plate - FB07|FB07|136B7279|
||Gasket for input plate - FB08|FB08|136B7280|
|**EMC plates**|Power connectors and EMC plate FA02-<br>FA03|FA02|136B1921|
||Power connectors and EMC plate FA04|FA04|136B1922|
||Power connectors and EMC plate FA05|FA05|136B1923|
||EMC plate FA06|FA06|136B3507|
||EMC plate FA07|FA07|136B3508|
||EMC plate FA08|FA08|136B3509|
|**Control EMC plates**|EMC plate Slot A|Fx02–Fx12|136B2076|
||EMC plate Slot B|FA02–FA05|136B1925|
||EMC plate Slot C-E|Fx03–Fx12|136B1928|
||Fieldbus EMC plate FA02-FA08|FA02–FA08|136B1926|
||Fieldbus EMC plate FA09-FA12|FA09–FA12|176F3529|
||Fieldbus EMC plate FK/FB02-12|FK02–FK12/FB02–FB12|136B5099|
|**Fans**|Main fan FA02|FA02|136B2077|
||Main fan FA04|FA04|136B2079|
||Main fan FA05|FA05|136B2080|
||Main fan FB/FK03|FK03, FB03|136B5112|
||Main fan FB/FK05|FK05, FB05|136B5113|
|**Door filter**|Door filter for FK09-FK12/FB09-FB12|FK09–FK12/FB09–FB12|176F3353|

<span id="page-209"></span>

<span id="page-210"></span>

![](_img/p0210-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
