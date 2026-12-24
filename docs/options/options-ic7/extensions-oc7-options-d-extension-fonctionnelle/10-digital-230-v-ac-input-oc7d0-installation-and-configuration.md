# 10 Digital 230 V AC Input OC7D0 Installation and Configuration

## 10.1 Overview

The Digital 230 V AC Input OC7D0 option adds 5 galvanically isolated 42–240 V AC digital inputs. For detailed specifications, see <u>10.3.1 Digital 230 V AC Input OC7D0 Specifications.</u>

## 10.2 Pin Assignment

![](_img/p0117-05.png){width=682px}

**Figure 55: Digital 230 V AC Input OC7D0 Terminals**

**Table 68: Functions for Digital 230 V AC Input OC7D0 Terminal X20**

|**Number**|**Function**|
|---|---|
|1|Digital input 1 (T1)|
|2|Digital input 2 (T2)|
|3|Digital input 3 (T3)|
|4|Digital input 4 (T4)|
|5|Digital input 5 (T5)|
|6|Common|

For more information on wiring the option, see 10.4.1 <u>Wiring Configuration for Digital 230 V AC Input OC7D0.</u>

## 10.3 Specifications

### 10.3.1 Digital 230 V AC Input OC7D0 Specifications

Digital inputs are galvanically isolated from supply voltage and other high-voltage terminals.

<span id="page-118"></span>

**Table 69: Technical Specifications for Digital 230 V AC Input OC7D0**

|**Function**||**Data**|
|---|---|---|
|Number of digital inputs||5|
|Digital input|Type|Single-ended/common ground|
||Voltage level|42–240 V AC|
||Voltage level, logic 0|<33 V AC|
||Voltage level, logic 1|>35 V AC|
||Maximum voltage on input|300 V AC|
||Frequency range|50/60 Hz|
||Reaction time|10/8.3 ms|
||Input current|5 mA < Ic < 10 mA|
||Isolation|Control to high-voltage digital input: Reinforced|
|||Channel to channel: Functional|
|Cable type||Cu, 75 °C (176 °F)|
|Cable size|Solid|0.2–2.5 mm<sup>2</sup>(24–14 AWG)|
||Flexible|0.2–2.5 mm<sup>2</sup>(24–14 AWG)|
||Flexible with ferrule, without<br>plastic sleeve|0.25–2.5 mm<sup>2</sup>(24–14 AWG)|
||Flexible without ferrule, with<br>plastic sleeve|0.25–2.5 mm<sup>2</sup>(24–14 AWG)|
|Ambient temperature||-30...60 °C (-22...140 °F)|
|Weight||0.12 kg (0.26 lb)|
|Environment||Overvoltage category III/pollution degree 2|
|Maximum altitude||4400 m (14400 ft)<br>The operating altitude sets requirements on the digital input con-<br>figuration. For the wiring diagrams for different operating alti-<br>tudes, see10.4.2<br>Wiring Diagrams for Different Operating Alti-<br>tudes<br>.|

### 10.3.2 Fuses

For proper protection of the installation cable and the option, fuses with appropriate fuse holder must be used. If a short circuit occurs, fuses protect the installation cable and limit the damage to the option.

**Table 70: Recommended IEC Fuse Ratings**

|**Function**|**Data**|
|---|---|
|Fuse class|aR|
|Minimum interrupting rating|100 KA|
|Minimum AC voltage rating|250 V|
|Ampere rating|1 A|
|Recommended fuse P/N|FWX-1A-14F or equivalent|

<span id="page-119"></span>

**Table 71: Recommended UL Fuse Ratings**

|**Function**|**Data**|
|---|---|
|UL class|RK1|
|Fuse overload characteristic|Current limiting|
|Minimum interrupting rating|100 KA|
|Minimum AC voltage rating|250 V|
|Ampere rating|1 A|
|Recommended fuse P/N|KTN-R-1 or equivalent|

## 10.4 Setup and Connection Examples for Digital 230 V AC Input OC7D0

### 10.4.1 Wiring Configuration for Digital 230 V AC Input OC7D0

![](_img/p0119-05.png){width=682px}

**Figure 56: Wiring Configuration for Digital 230 V AC Input OC7D0**

![](_img/p0119-07.png){width=682px}

**Figure 57: Inserting Wires into the Digital 230 V AC Input OC7D0 Connectors**

### 10.4.2 Wiring Diagrams for Different Operating Altitudes

Functionality at altitudes above 2000 m (6560 ft) sets certain requirements on the wiring configuration. See Table 72 for the number of allowed inputs for different operating altitudes.

**Table 72: Digital Inputs at Different Operating Altitudes**

|**Altitude**|**Number of allowed**|**Digital input designations**|**Wiring configuration**|
|---|---|---|---|
||**inputs**|||
|2000 m (6560 ft)|5|DI1, DI2, DI3, DI4, DI5|SeeFigure<br>58<br>.|
|4400 m (14400 ft)|3|DI1, DI3, DI5|SeeFigure<br>59<br>.|
||5|DI1, DI2, DI3, DI4, DI5|SeeFigure<br>60<br>.|
||5|DI1, DI2, DI3, DI4, DI5|SeeFigure<br>61<br>.|

l Operation up to 2000 m (6560 ft) altitude: All 5 digital inputs can be used, and the same phase must be used for all inputs. See <u>Figure 58.</u>

<span id="page-120"></span>

- Operation at 2000–4400 m (6560–14400 ft) altitude:

   - ¢ Inputs 1, 3, and 5 must be used, and the same phase must be used for all inputs. See Figure 59.

   - ¢ All 5 inputs can be used, if the inputs are connected to 230 V or floating, and the same phase must be used for all inputs. Inputs must not be connected to alternate or neutral phase. See <u>Figure 60.</u>

   - ¢ All 5 inputs can be used, if the supply is from auxiliary supply and not from mains. In this case, a control transformer must be used between the power supply and the digital inputs. See Figure 61.

![](_img/p0120-05.png){width=682px}

**Figure 58: Wiring Configuration for Operation up to 2000 m (6560 ft) Altitude**

<span id="page-121"></span>

![](_img/p0121-01.png){width=682px}

**Figure 59: Wiring Configuration for Operation at 2000–4400 m (6560–14400 ft) Altitude Using 3 Inputs**

![](_img/p0121-03.png){width=682px}

**Figure 60: Wiring Configuration for Operation 2000–4400 m (6560–14400 ft) Altitude Using 5 Inputs**

<span id="page-122"></span>

![](_img/p0122-01.png){width=682px}

**Figure 61: Wiring Configuration for Operation above 2000 m (6560 ft) Altitude using 5 Inputs and a Control Transformer**

See <u>Table 73 for the control transformer specifications.</u>

**Table 73: Isolation/Control Transformer Ratings**

|**Functions**|**Data**|
|---|---|
|Rated primary voltage|48–690 V AC|
|Rated secondary voltage|48–230 V AC|
|Rated secondary current|100 mA|
|Rated frequency|50/60 Hz|
|Minimum VA rating|5–25 VA|

## 10.5 Parameter Descriptions

### 10.5.1 Digital Input Status (Menu Index 9.3)

##### P 9.3.1 Digital Input Bit Word

Shows the bitwise status of each digital input of this card.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1614|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 74: Bit Descriptions for Digital Input**

|**Bit number**|**Bit name**|**Description**|
|---|---|---|
|0|Not in use|–|
|1|Dig in 1 (T1)|Digital Input T1|
|2|Dig in 2 (T2)|Digital Input T2|

<span id="page-123"></span>

**Table 74: Bit Descriptions for Digital Input -** (continued)

|**Bit number**|**Bit name**|**Description**|
|---|---|---|
|3|Dig in 3 (T3)|Digital Input T3|
|4|Dig in 4 (T4)|Digital Input T4|
|5|Dig in 5 (T5)|Digital Input T5|
|6–15|Not in use|–|

### 10.5.2 Digital Inputs (Menu Index 9.4)

#### 10.5.2.1 Input T1 (Menu Index 9.4.1)

##### P 9.4.1.1 T1 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|0 (Inactive)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3900|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|3|Digital input|Read the state of a digital input.|

##### P 9.4.1.2 T1 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3901|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### 10.5.2.2 Input T2 (Menu Index 9.4.2)

##### P 9.4.2.1 T2 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|0 (Inactive)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4915|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-124"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|3|Digital input|Read the state of a digital input.|

##### P 9.4.2.2 T2 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3902|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### 10.5.2.3 Input T3 (Menu Index 9.4.3)

##### P 9.4.3.1 T3 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|0 (Inactive)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4925|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|3|Digital input|Read the state of a digital input.|

##### P 9.4.3.2 T3 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3903|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### 10.5.2.4 Input T4 (Menu Index 9.4.4)

P 9.4.4.1 T4 Terminal Mode

<span id="page-125"></span>

Select the mode for the terminal.

|**Default Value:**|0 (Inactive)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4045|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|3|Digital input|Read the state of a digital input.|

##### P 9.4.4.2 T4 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3904|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

#### 10.5.2.5 Input T5 (Menu Index 9.4.5)

##### P 9.4.5.1 T5 Terminal Mode

Select the mode for the terminal.

|**Default Value:**|0 (Inactive)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3905|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|The terminal is not used.|
|3|Digital input|Read the state of a digital input.|

##### P 9.4.5.2 T5 Signal Inversion

Select whether the signal of the terminal is inverted.

|**Default Value:**|0 (Non-Inverted)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3906|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-126"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Non-Inverted|The signal is not inverted.|
|1|Inverted|The signal is logically inverted.|

<span id="page-127"></span>

<span id="page-128"></span>

![](_img/p0128-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
