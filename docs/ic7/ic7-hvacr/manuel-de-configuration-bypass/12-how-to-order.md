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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Character position</strong></th><th><strong>Model code description</strong></th></tr>
<tr><td>1–6</td><td>Product group (iC7-30 = iC7-HVACR series)</td></tr>
<tr><td>7–8</td><td>Product category (PA = Panel, air-cooled)</td></tr>
<tr><td>9–10</td><td>Product type (3N = 3-phase supply)</td></tr>
<tr><td>11–12</td><td>Mains voltage (04 = 380–480 V)</td></tr>
<tr><td>14–17</td><td>Current rating (03A0 = 03.0)</td></tr>
<tr><td>18–20</td><td>Protection rating (E01 = UL Type 1)</td></tr>
<tr><td>21–22</td><td>Electronic bypass</td></tr>
<tr><td>23–24</td><td>EMC Category (F3 = Category 3)</td></tr>
<tr><td>25–29</td><td>Power hardware features (+Axxx)</td></tr>
<tr><td>30–34</td><td>Communication interface (+Bxxx)</td></tr>
<tr><td>35–39</td><td>Functional extensions (+Cxxx)</td></tr>
<tr><td>40–44</td><td>Customized settings (+Exxx)</td></tr>
<tr><td>45–49</td><td>Output filters (+Mxxx)</td></tr>
</table>
</div>

![](_img/p0076-16.png){width=701px}

<span id="page-77"></span>

### 12.2.2 Power Hardware Features (+Axxx)

Additional hardware features can be selected here. If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 46: Power Hardware Features (Category +Axxx)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td>Cable entry plate</td><td><strong>AAST</strong></td><td><strong>Standard plate</strong></td></tr>
<tr><td>Integrated brake chopper</td><td><strong>ACXX</strong></td><td><strong>None</strong></td></tr>
<tr><td>Extra environmental protection</td><td><strong>AGXX</strong></td><td><strong>None</strong></td></tr>
<tr><td rowspan="2">Mains input device</td><td>+AJCB</td><td>Circuit breaker<sup>(1)</sup></td></tr>
<tr><td><strong>+AJFD</strong></td><td><strong>AC fuses and mains switch</strong><sup>(2)</sup></td></tr>
<tr><td rowspan="2">Short circuit rating</td><td>+AX25K</td><td>25 kA SCCR</td></tr>
<tr><td><strong>+AX100</strong></td><td><strong>100 kA SCCR</strong></td></tr>
</table>
</div>

_1) Available in 25 kA SSCR and 100 kA SCCR._

_2) Available in 100 kA SCCR only._

### 12.2.3 Communication Interface (+Bxxx)

Available selections for optional communication interfaces are listed. If a selection is not made, the standard configuration (shown in bold) is applied.

**Table 47: Communication Interface Features in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td rowspan="2">Communication interface, X1/X2</td><td>+BAMR</td><td>Modbus RTU OC7MR</td></tr>
<tr><td>+BABN</td><td>BACnet MSTP OS7BN</td></tr>
<tr><td>Communication interface, X0</td><td>+BBEL</td><td>Ethernet port, no protocol</td></tr>
<tr><td>Standard I/O</td><td>+BDBA</td><td>Basic I/O (4 x DI, 2 x combined DI/DO, 2 x AI, 1 x AO, 2 x Relay)</td></tr>
<tr><td>Control panel</td><td><strong>+BF26</strong></td><td><strong>Control Panel 2.8 OPX26</strong></td></tr>
</table>
</div>

### 12.2.4 Functional Extensions (+Cxxx)

The 2nd character in the model code indicates which slot the option is installed in. If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 48: Functional Extension Model Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td rowspan="3">Slot A</td><td><strong>+CAXO</strong></td><td><strong>None</strong></td></tr>
<tr><td>+CAC0</td><td>General Purpose I/O OC7C0</td></tr>
<tr><td>+CAR0</td><td>Relay Option OC7R0</td></tr>
</table>
</div>

### 12.2.5 Customized Settings (+Exxx)

The selections for customized settings are typically based on settings that are not selectable in the standard product offering. They are only shown to indicate possible variants.

<span id="page-78"></span>

**Table 49: Technical Documentation Options in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selection description</strong></th></tr>
<tr><td rowspan="3">Documentation</td><td>+EGXX</td><td>None<sup>(1)</sup></td></tr>
<tr><td><strong>+EGIN</strong></td><td><strong>Installation guide</strong></td></tr>
<tr><td>+EGOP</td><td>Operating guide</td></tr>
</table>
</div>

_1) With special agreement only._

### 12.2.6 Output Filters (+Mxxx)

If a selection is not made when ordering a drive, the standard selection (shown in bold) is applied.

**Table 50: Output Filter Model Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Model code</strong></th><th><strong>Selected description</strong></th></tr>
<tr><td rowspan="2">Filters</td><td><strong>+MAXX</strong></td><td><strong>None</strong></td></tr>
<tr><td>+MAC3</td><td>Common-mode filter (OFXC3)</td></tr>
</table>
</div>

## 12.3 Ordering Options and Accessories

**Table 51: Code Numbers for Ordering Options and Accessories**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Category</strong></th><th><strong>Part name</strong></th><th><strong>Code number</strong></th></tr>
<tr><td rowspan="2"><strong>Functional extensions</strong></td><td>General Purpose I/O OC7C0</td><td>136B1568</td></tr>
<tr><td>Relay Option OC7R0</td><td>136B1567</td></tr>
</table>
</div>

<span id="page-79"></span>

<span id="page-80"></span>

![](_img/p0080-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
