# 12 How to Order

## 12.1 Selecting the Bypass

#### Prerequisites:

When selecting the iC7-HVACR Bypass, always consider the load conditions of the application first. Selecting the optimum rating requires knowledge about the load profile of the system, for example, the motor current and power, application load characteristics, and operational conditions. For more information about load profiles, see 5.7.1 <u>Load Profile Overview.</u>

When selecting the bypass, follow these steps to ensure that the bypass fulfills the installation and application requirements.

1. Select a power unit and power hardware that match the installation and application requirements.

2. Select control options, functional extensions, communication interfaces, and control panels.

3. Select application software and additional features and/or functionality, if needed.

It is also possible to select filters, accessories, and Danfoss DrivePro® services. For more information, see the ordering site at <u>[https://www.danfoss.com.](https://www.danfoss.com)</u>

## 12.2 Model Code

### 12.2.1 Model Code Overview

The configuration of the iC7-HVACR Bypass is reflected in the model code, which can be used to identify the specific bypass configuration and its built-in features. The model code is made up of a section that describes the basic power hardware (characters 1–24) and a section that indicates additional or optional features identified as a "plus code".

![](_img/p0076-13.png){width=682px}

**Figure 34: iC7-HVACR Bypass Model Code Example**

|**Character position**|**Model code description**|
|---|---|
|1–6|Product group (iC7-30 = iC7-HVACR series)|
|7–8|Product category (PA = Panel, air-cooled)|
|9–10|Product type (3N = 3-phase supply)|
|11–12|Mains voltage (04 = 380–480 V)|
|14–17|Current rating (03A0 = 03.0)|
|18–20|Protection rating (E01 = UL Type 1)|
|21–22|Electronic bypass|
|23–24|EMC Category (F3 = Category 3)|
|25–29|Power hardware features (+Axxx)|
|30–34|Communication interface (+Bxxx)|
|35–39|Functional extensions (+Cxxx)|
|40–44|Customized settings (+Exxx)|
|45–49|Output filters (+Mxxx)|

![](_img/p0076-16.png){width=701px}

<span id="page-77"></span>

### 12.2.2 Power Hardware Features (+Axxx)

Additional hardware features can be selected here. If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 46: Power Hardware Features (Category +Axxx)**

|**Function**|**Model code**|**Selection description**|
|---|---|---|
|Cable entry plate|**AAST**|**Standard plate**|
|Integrated brake chopper|**ACXX**|**None**|
|Extra environmental protection|**AGXX**|**None**|
|Mains input device|+AJCB|Circuit breaker<sup>(1)</sup>|
||**+AJFD**|**AC fuses and mains switch**<sup>(2)</sup>|
|Short circuit rating|+AX25K|25 kA SCCR|
||**+AX100**|**100 kA SCCR**|

_1) Available in 25 kA SSCR and 100 kA SCCR._

_2) Available in 100 kA SCCR only._

### 12.2.3 Communication Interface (+Bxxx)

Available selections for optional communication interfaces are listed. If a selection is not made, the standard configuration (shown in bold) is applied.

**Table 47: Communication Interface Features in the Model Code**

|**Function**|**Model code**|**Selection description**|
|---|---|---|
|Communication interface, X1/X2|+BAMR|Modbus RTU OC7MR|
||+BABN|BACnet MSTP OS7BN|
|Communication interface, X0|+BBEL|Ethernet port, no protocol|
|Standard I/O|+BDBA|Basic I/O (4 x DI, 2 x combined DI/DO, 2 x AI, 1 x AO, 2 x Relay)|
|Control panel|**+BF26**|**Control Panel 2.8 OPX26**|

### 12.2.4 Functional Extensions (+Cxxx)

The 2nd character in the model code indicates which slot the option is installed in. If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 48: Functional Extension Model Codes**

|**Function**|**Model code**|**Selection description**|
|---|---|---|
|Slot A|**+CAXO**|**None**|
||+CAC0|General Purpose I/O OC7C0|
||+CAR0|Relay Option OC7R0|

### 12.2.5 Customized Settings (+Exxx)

The selections for customized settings are typically based on settings that are not selectable in the standard product offering. They are only shown to indicate possible variants.

<span id="page-78"></span>

**Table 49: Technical Documentation Options in the Model Code**

|**Function**|**Model code**|**Selection description**|
|---|---|---|
|Documentation|+EGXX|None<sup>(1)</sup>|
||**+EGIN**|**Installation guide**|
||+EGOP|Operating guide|

_1) With special agreement only._

### 12.2.6 Output Filters (+Mxxx)

If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 50: Output Filter Model Codes**

|**Function**|**Model code**|**Selected description**|
|---|---|---|
|Filters|**+MAXX**|**None**|
||+MAC3|Common-mode filter (OFXC3)|

## 12.3 Ordering Options and Accessories

**Table 51: Code Numbers for Ordering Options and Accessories**

|**Category**|**Part name**|**Code number**|
|---|---|---|
|**Functional extensions**|General Purpose I/O OC7C0|136B1568|
||Relay Option OC7R0|136B1567|

<span id="page-79"></span>

<span id="page-80"></span>

![](_img/p0080-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
