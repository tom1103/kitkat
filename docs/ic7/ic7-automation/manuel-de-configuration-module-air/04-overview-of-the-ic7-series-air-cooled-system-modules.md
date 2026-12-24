# 4 Overview of the iC7 Series Air-cooled System Modules

## 4.1 System Modules

The air-cooled system modules come in 2 main mechanical variants: with or without an integration unit. The system modules are a size-optimized solution, and the system modules with integration units are intended for easy installation into cabinets, and provide integrated filters. The system modules with integration units also provide the possibility for back-channel cooling.

The power units are rated IP00 and therefore require installation in a cabinet or other enclosure after delivery.

The system modules include:

- Non-regenerative NFE modules

- Regenerative AFE modules

- Low-harmonic AFE modules

- Inverter (INU) modules

- Grid Converter (GC) modules

LCL Filters for the AFE modules are available as separate items.

![](_img/p0017-12.png){width=682px}

**Figure 1: Overview of IM10 and IR10 with a Short and a Standard Integration Unit, the NFE Module with a Standard Integration Unit, and the LCL Filter and the AFE Module**

##### Non-regenerative front-end

The non-regenerative front end (NFE) is used to transfer power between the AC input and DC link. The NFE has only a one-way function. This means that power can only be transferred from the AC input to the DC link. If braking is needed, a brake chopper module (BCU) has to be connected to the DC link.

In a typical NFE configuration, the desired number of inverters is connected to the DC link. The NFE configuration consists of the NFE module, a built-in AC choke, AC fuses, and DC fuses.

<span id="page-18"></span>

##### Active front-end

The active front-end (AFE) module is used to transfer power between the AC input and the DC bus. The main functionality of the AFE module is to maintain a stable DC-bus voltage reference and supply power for motor drives (INU). When there is load in the DC bus, the AFE module rectifies the alternating current and voltage and transfers power from the AC input to the DC bus. When there is excess energy in the DC bus, such as braking power of motors, the AFE module inverts the direct current and voltage, and transfers power from the DC bus to the AC input.

The AFE can boost the DC-bus voltage within the voltage window of the converter hardware. The advantage is that the DC voltage available for the inverters is not limited even under unideal grid conditions, or if the grid voltage is lower in some regions.

The power quality of the AFE is superior to diode or thyristor rectifiers, since it does not draw reactive current from the grid and the harmonic distortion is low (<5%). The advantage is that the incoming transformer does not need to be oversized, transformer losses are lower, and the unit can meet the most stringent harmonic requirements. The DC-bus voltage is also much smoother and AFE can also produce reactive current to compensate for other low power factor equipment.

##### Inverter

The inverter (INU) module is intended for the regulation of motor speed in response to system feedback or to remote commands from external controllers. The inverter module requires a DC power source such as AFE or NFE to form a motor drive system. A drive system consists of the system modules, the motor, and equipment driven by the motor. The inverter module can be used for power generation applications, but it is also intended for system and motor status surveillance.

##### Grid converter

The grid converter (GC) module is a dedicated inverter for advanced grid-forming and bi-directional AC/DC power conversion. The GC can invert the DC voltage and rectify the AC voltage just like an AFE, but the power conversion control features are more advanced. The grid converter supports both open-loop and closed-loop AC voltage and frequency control.

The grid converter can create a microgrid and operate as the only power supply (island mode). The GC module can also be connected in parallel to other generating units with the frequency drooping function (μGrid mode), and maintain the grid on its own if the other power generation is stopped. The grid converter can also inject high short-circuit current to ensure selectivity in the microgrid. Alternatively, the GC can be used to control active and reactive AC power or current, and DC power, current, or voltage.

Typical use cases for grid converters are AC-coupled energy storage, DC power supply for hydrogen electrolysis, micro grid-forming, shore power, shaft generator, and other marine energy management applications. The 1500 V DC (voltage class G7) grid converters can be used in applications that require grid code compliance.

## 4.2 Contents of the Delivery

The system modules are delivered horizontally on a wooden pallet. The integration unit is delivered in a separate package. Open the package only when the product is installed. It is not recommended to keep power units in storage in the vertical position.

##### Contents of the delivery:

- The IP00 power units

- Control unit with ordered options

- A set of optical fiber cables

- Control panel with a cable to control unit (option)

- An accessories bag

- Product documentation

- Integration unit (option +AExx)

<span id="page-19"></span>

## 4.3 Checking the Delivery

1. Examine the packaging and the product for transport damage.

   - a. If the product was damaged during transport, contact the cargo insurance company or the carrier.

2. Make sure that the items supplied and the information on the product label correspond to the order confirmation.

   - a. If the delivery does not match the order, contact the vendor immediately.

## 4.4 Description of the Frame Designation

A frame designation is used to refer to different types of iC7 series system modules. The frame designation describes the function, mechanical variant, and size of the system module.

The frame designation can have this format, for example: **IM10** .

**Table 4: Description of the Frame Designation**

|**Code**|**Description**|
|---|---|
|I|**Function**<br>N = Non-regenerative front-end<br>I = Inverter<br>A = Active front-end/Grid converter|
|M|**Mechanical variant**<br>M = System module|
||R = System module with integration unit|
|10|**Size**<br>10<br>11|

## 4.5 Weights of the System Modules

**Table 5: Weights of the System Modules**

|**Frame**|**No integra-**<br>**tion unit**<br>**[kg (lb)]**|**Short inte-**<br>**gration**<br>**unit with-**<br>**out filter,**<br>**+AE01 [kg**<br>**(lb)]**|**Short inte-**<br>**gration**<br>**unit with**<br>**CM filter,**<br>**+AEC1 [kg**<br>**(lb)]**|**Standard**<br>**integration**<br>**unit with-**<br>**out filter,**<br>**+AE10 [kg**<br>**(lb)]**|**Standard**<br>**integration**<br>**unit with**<br>**dU/dt Fil-**<br>**ter, +AEU1**<br>**[kg (lb)]**|**Standard**<br>**integration**<br>**unit with**<br>**dU/dt and**<br>**CM filter,**<br>**+AEU2 [kg**<br>**(lb)]**|**Standard**<br>**integration**<br>**unit with**<br>**CM filter,**<br>**+AEC2 [kg**<br>**(lb)]**|**IP00 [kg**<br>**(lb)]**|**IP00 with**<br>**an IP54**<br>**cooling**<br>**channel**<br>**[kg (lb)]**|
|---|---|---|---|---|---|---|---|---|---|
|AM10/<br>IM10|65<br>(143.3)|–<sup>(1)</sup>|–|–|–|–|–|–|–|
|AM11/<br>IM11|75<br>(165.3)|–|–|–|–|–|–|–|–|
|IR10|–|92<br>(202.8)|101<br>(222.7)|95<br>(209.4)|140<br>(308.6)|145<br>(319.7)|109<br>(240.3)|–|–|
|IR11|–|102<br>(224.9)|119<br>(262.4)|110<br>(242.5)|185<br>(407.9)|194<br>(427.7)|127<br>(280.0)|–|–|
|AR10|–|72<br>(158.7)|–|78<br>(172.0)|–|–|–|–|–|

<span id="page-20"></span>

**Table 5: Weights of the System Modules -** (continued)

|**Frame**|**No integra-**<br>**tion unit**<br>**[kg (lb)]**|**Short inte-**<br>**gration**<br>**unit with-**<br>**out filter,**<br>**+AE01 [kg**<br>**(lb)]**|**Short inte-**<br>**gration**<br>**unit with**<br>**CM filter,**<br>**+AEC1 [kg**<br>**(lb)]**|**Standard**<br>**integration**<br>**unit with-**<br>**out filter,**<br>**+AE10 [kg**<br>**(lb)]**|**Standard**<br>**integration**<br>**unit with**<br>**dU/dt Fil-**<br>**ter, +AEU1**<br>**[kg (lb)]**|**Standard**<br>**integration**<br>**unit with**<br>**dU/dt and**<br>**CM filter,**<br>**+AEU2 [kg**<br>**(lb)]**|**Standard**<br>**integration**<br>**unit with**<br>**CM filter,**<br>**+AEC2 [kg**<br>**(lb)]**|**IP00 [kg**<br>**(lb)]**|**IP00 with**<br>**an IP54**<br>**cooling**<br>**channel**<br>**[kg (lb)]**|
|---|---|---|---|---|---|---|---|---|---|
|AR11|–|82<br>(180.8)|–|88<br>(194.0)|–|–|–|–|–|
|NR11<br>+AE01 &<br>+AE10|–|128–137<br>(282–302)<br>(2)(2)|–|154–162<br>(340–357)<br>(2)|–|–|–|–|–|
|LCL Filter,<br>LCL10|–|–|–|–|–|–|–|221<br>(487.2)|251<br>(553.4)|
|LCL Filter,<br>LCL11|–|–|–|–|–|–|–|290<br>(639.3)|349<br>(769.4)|
|LCL Filter,<br>LCL11W|–|–|–|–|–|–|–|–|329 (725.3)|
|LC11W|–|–|–|–|–|–|–|–|260 (573.2)|

_1) The symbol – in this table means that the value is not applicable._

_2) The NFE weights are current-class specific._

## 4.6 Lifting the Product

The weights of system modules and different frames are different. It can be necessary to use a lifting device to move the drive from its package. For lifting the product, follow these instructions.

1. Remove the system module from the pallet where it was bolted to.

2. Use a lifting device that is sufficiently strong for the weight of the system module or filter.

3. Put the lifting hooks in the lifting loop or lifting hole on top of the product.

<span id="page-21"></span>

![](_img/p0021-01.png){width=638px}

**Figure 2: Lifting the System Module, IM10 and NR11**

4. Lift the upper part of the LCL Filter for the AFE module vertically or horizontally.

![](_img/p0021-04.png){width=638px}

**Figure 3: Lifting the Upper Part of the LCL Filter**

5. When lifting the integration unit, make sure that the maximum lifting angle is correct (60° ±15°). Use the 4 lifting holes.

<span id="page-22"></span>

![](_img/p0022-01.png){width=638px}

**Figure 4: Lifting the Integration Unit**

## 4.7 Common DC-bus Drive System

A common DC-bus drive system consists of 1 or more front-end modules (AFE, GC, or NFE) that convert the mains AC voltage into DC voltage and current, providing power to the common DC bus. A grid converter can also be used to form a local AC grid.

The common DC bus transfers the power to the inverter modules. The regenerative braking energy of an inverter can be used by the other inverters.

A common DC-bus drive system can also include a brake chopper unit or a DC/DC converter and an energy storage.

![](_img/p0022-07.png){width=682px}

**Figure 5: An Example of a Common DC-bus Drive System**

- 1 AFE, GC, or NFE 2 Inverter module 3 DC bus 4 Brake chopper

<span id="page-23"></span>

![](_img/p0023-01.png){width=690px}

## 4.8 Control System of the System Modules

![](_img/p0023-03.png){width=682px}

**Figure 6: Example of a Control System of an AFE Module and LCL Filter**

## 4.9 Description of the Model Code

The model code defines the specifications of the product included in the delivery. It is shown on the product label and the package label. The model code is made of standard codes and plus codes. Each part of the model code corresponds to the data in the order.

The model code of the system module can have this format, for example:

##### iC7-60SA3A05-816AE00F3+XXXX

**Table 6: Description of the Model Code for System Modules**

|**Code**|**Description**|
|---|---|
|iC7-60|**Product group**|
|SA|**Product category**|
||SA = system module, air-cooled|

<span id="page-24"></span>

**Table 6: Description of the Model Code for System Modules -** (continued)

|**Code**|**Description**|
|---|---|
|3A|**Product type**<br>3N = 3~ non-regenerative NFE<br>3A = 3~ regenerative AFE<br>3H = 3~ low-harmonic AFE<br>GC = Grid converter module<br>IN = Inverter module|
|05|**Voltage rating**<br>05 = 380–500 V AC<br>07 = 525–690 V AC|
|-816A|**Current rating**<br>-03A0 = 3 A<br>-816A = 816 A<br>-3000 = 3000 A<br>etc.|
|E00|**Protection rating**<br>E00 = IP00/Open Type|
|F3|**EMC category**<br>F3 = C3<br>F4 = C4|
|+XXXX|**Options**|
||See 4.10<br>Options<br>.|

The model code of the LCL Filter can have this format, for example:

##### OF7Z3-M-AF-07-380A-A1-E00-F3

**Table 7: Description of the Model Code for the LCL Filter**

|**Code**|**Description**|
|---|---|
|OF7Z3|**Product series**<br>OF7Z1 = LC Filter<br>OF7Z3 = LCL Filter|
|M|**Product target**|
||M = System modules|
|AF|**Cooling method**<br>AN = Natural air|
||AF = Forced air|
||LC = Liquid-cooled|
|07|**Voltage rating**|
||05 = 380–500 V AC|
||07 = 525–690 V AC|
||37 = 380–690 V AC|
||12 = 0–1200 V DC|

<span id="page-25"></span>

**Table 7: Description of the Model Code for the LCL Filter -** (continued)

|**Code**|**Description**|
|---|---|
|-380A|**Current rating**<br>-380A = 380 A<br>-416A = 416 A<br>-1640 = 1640 A|
|-A1|**Thermal protection**<br>-A1 = AuxBus thermal protection<br>-TA = Thermal switch and AuxBus|
|-E00|**Protection rating**<br>E00 = IP00/Open Type<br>C54 = Channel IP54|
|-F3|**EMC category**<br>F3 = C3<br>F4 = C4|
|+XXXX|**Options**<br>–|

## 4.10 Options

NOTE: A valid model code can only be created by using the product configurators, this list is only for reference.

**Table 8: Options for the System Modules**

|**Option group**|**Plus code**|**Description**|
|---|---|---|
|Extension, integration unit|+AEXX|None|
||+AE01|Short integration unit without filter|
||+AEC1|Short integration unit with CM filter|
||+AE10|Standard integration unit without filter|
||+AEU1|Standard integration unit with dU/dt filter|
||+AEU2|Standard integration unit with dU/dt and CM filter|
||+AEC2|Standard integration unit with CM filter|
|Extra environmental protection|+AGCX|Coated boards|
|Mains input device|+AJXX|None|
||+AJFX|AC fuses|
|DC fuses & devices|+AKXX|None|
||+AKFX|DC fuses|
|Communication interface, X1/X2|+BAEL|Ethernet port, no protocol|
||+BAPR|PROFINET RT OS7PR|
||+BAMT|Modbus TCP OS7MT|
||+BAIP|EtherNet/IP OS7IP|
|Communication interface, X0|+BBEL|Ethernet port, no protocol|

<span id="page-26"></span>

**Table 8: Options for the System Modules -** (continued)

|**Option group**|**Plus code**|**Description**|
|---|---|---|
|Standard I/O|+BDXX|None|
||+BDC1|I/O and Relay Option OC7C1|
||+BD00|None, without mounting plate|
|Functional Safety|+BEXX|None, not upgradable|
||+BEF2|STO, SS1-t|
|Control panel|+BFXX|None|
||+BF20|Control Panel 2.8 OPX20|
|Control panel mounting type|+BGXX|None|
||+BGK1|Flush mount, IP55/UL Type 21|
|Control panel cable length|+BHXX|None|
||+BH15|1.5 m (5 ft)|
||+BH25|2.5 m (8 ft)|
||+BH50|5.0 m (16 ft)|
||+BHA0|10.0 m (32 ft)|
|Control unit cable length|+BKXX|None|
||+BK03|0.3 m (1 ft), fiber|
||+BK05|0.5 m (1 ft), fiber|
||+BK15|1.5 m (5 ft), fiber|
||+BK25|2.5 m (8 ft), fiber|
||+BK50|5.0 m (16 ft), fiber|
||+BK75|7.5 m (24 ft), fiber|
||+BKA0|10.0 m (32 ft), fiber|
||+BKA5|15.0 m (50 ft), fiber|
|Star coupler board cable length|+BLXX|None|
||+BL15|1.5 m (5 ft), fiber|
||+BL25|2.5 m (8 ft), fiber|
||+BL50|5.0 m (16 ft), fiber|
||+BL75|7.5 m (24 ft), fiber|
||+BLA0|10.0 m (32 ft), fiber|
||+BLA5|15.0 m (50 ft), fiber|

<span id="page-27"></span>

iC7 Series Air-cooled System Modules > Design Guide > Overview of the iC7 Series Air-cooled System Modules

**Table 8: Options for the System Modules -** (continued)

|**Option group**|**Plus code**|**Description**|
|---|---|---|
|Control options|+C_XX|None, without mounting plate|
||+C_X0|None|
||+C_T0|Temperature Measurement OC7T0|
||+C_C0|General Purpose I/O OC7C0|
||+C_C1|I/O and Relay Option OC7C1|
||+C_R0|Relay Option OC7R0|
||+C_M0|Encoder/Resolver Option OC7M0|
||+C_V0|Voltage Measurement Option OC7V0|
||+C_F3|RS485 Communication OC7F3|
|Technical documentation|+EGXX|No manuals|
||+EGIN|Installation guide|
|Documentation language|+EHXX|Multi-language|
||+EHEN|English|
|Language pack|+EL01|Global|
|Shipping package|+TACB|Cardboard box package|
||+TASE|Sea container package|

## 4.11 Accessories

**Table 9: Accessories for the system modules**

|**Accessory**|**Description**|**Code number**|
|---|---|---|
|iC7 AFE/GC pre-charging unit 10 IEC|Pre-charging unit size 10 according to IEC for iC7 air- and liquid-<br>cooled system modules|181B5990|
|iC7 AFE/GC pre-charging unit 20 IEC|Pre-charging unit size 20 according to IEC for iC7 air- and liquid-<br>cooled system modules|181B5991|
|iC7 AFE/GC pre-charging unit 30 IEC|Pre-charging unit size 30 according to IEC for iC7 air- and liquid-<br>cooled system modules|181B5992|
|iC7 AFE/GC pre-charging unit 10 UL|Pre-charging unit size 10 according to UL for iC7 air- and liquid-<br>cooled system modules|181B6065|
|iC7 AFE/GC pre-charging unit 20 UL|Pre-charging unit size 20 according to UL for iC7 air- and liquid-<br>cooled system modules|181B6066|
|iC7 AFE/GC pre-charging unit 30 UL|Pre-charging unit size 30 according to UL for iC7 air- and liquid-<br>cooled system modules|181B6067|
|iC7 optical fiber cable 0.3 m|Optical fiber cable (0.3 m) for control unit and star coupler board|181B6068|
|iC7 optical fiber cable 1.5 m|Optical fiber cable (1.5 m) for control unit and star coupler board|181B6069|
|iC7 optical fiber cable 2.5 m|Optical fiber cable (2.5 m) for control unit and star coupler board|181B6070|
|iC7 optical fiber cable 5 m|Optical fiber cable (5 m) for control unit and star coupler board|181B6071|
|iC7 optical fiber cable 7.5 m|Optical fiber cable (7.5 m) for control unit and star coupler board|181B6072|
|iC7 optical fiber cable 10 m|Optical fiber cable (10 m) for control unit and star coupler board|181B6073|

<span id="page-28"></span>

**Table 9: Accessories for the system modules -** (continued)

|**Accessory**|**Description**|**Code number**|
|---|---|---|
|iC7 optical fiber cable 15 m|Optical fiber cable (15 m) for control unit and star coupler board|181B6074|
|iC7 control panel cable 1.5 m|Cable for connecting control panel to system module (1.5 m)|181B6075|
|iC7 control panel cable 2.5 m|Cable for connecting control panel to system module (2.5 m)|181B6076|
|iC7 control panel cable 5 m|Cable for connecting control panel to system module (5 m)|181B6077|
|iC7 control panel cable 10 m|Cable for connecting control panel to system module (10 m)|181B6078|
|iC7 upper cooling duct 285 mm|Upper cooling duct (285 mm) for air-cooled system module with<br>integration unit|181B6079|
|iC7 upper cooling duct 485 mm|Upper cooling duct (485 mm) for air-cooled system module with<br>integration unit|181B6080|
|iC7 AC SM mounting brackets 400 mm|Mounting brackets (400 mm) for air-cooled system modules with<br>integration unit|181B6081|
|iC7 AC SM mounting brackets 600 mm|Mounting brackets (600 mm) for air-cooled system modules with<br>integration unit|181B6082|
|iC7 AC SM mounting brackets 800 mm|Mounting brackets (800 mm) for air-cooled system modules with<br>integration unit|181B6083|
|iC7 Push-in G1/2 with 13 mm ferrules 10<br>pcs|Push-in liquid connector G1/2 with 13 mm ferrules 10 pcs|181B6096|
|iC7 13 mm ferrules 20 pcs|13 mm ferrules 20 pcs|181B6097|

## 4.12 Labels on the System Module

To provide information about the product and the system modules, several labels are placed on the modules.

- Product label

   - ¢ Includes the model code and other information about the product. See 4.14 <u>Product Label</u> and 4.9 <u>Description of the Model Code.</u>

   - ¢ When the product includes several power units, the product label is placed on the left-most power unit, and the other units have only power unit labels.

- Power unit label

   - ¢ Includes information about the power unit.

   - ¢ The information on the label is specific to each power unit.

- Product modified label

   - ¢ List of changes done to the system module.

   - ¢ See 9.2 <u>Using the Product Modified Label.</u>

<span id="page-29"></span>

![](_img/p0029-01.png){width=682px}

**Figure 7: Locations of the Labels on System Modules**

![](_img/p0029-03.png){width=696px}

## 4.13 Labels on Other Components

There is an identification label on the components to provide information about the part, and information to which product and system modules the component belongs. It is important to match the components with the correct product and system modules.

The identification label on control units and star coupler boards includes:

- Name of the component and information to which system modules the component belongs, for example, "Control for 4xAR12" or "Star for 3xIR10".

- The serial number (S/N) of the product to which the component belongs, for example DC1234XZ. This code is also shown in a small QR code.

- Code for the component, for example 137G2222.

- QR code, which shows the model code of the product, to which this component belongs.

![](_img/p0029-11.png){width=682px}

**Figure 8: Labels on the Control Unit and Star Coupler Board**

- 1 Identification label on the control unit

   - 2 Identification label on the star coupler board

- 3 Product label on the control board

<span id="page-30"></span>

There are similar identification labels on the integration units, filters, and other components. For example, the LCL Filter has a power unit label, like on the system modules. The integration units have an identification label that shows to which system module it belongs.

![](_img/p0030-02.png){width=682px}

**Figure 9: Labels on the LCL Filter and Integration Unit**

- 1 Power unit label of LCL Filter

   - 2 Identification label of LCL Filter

- 3 Identification label of integration unit

## 4.14 Product Label

The product label gives information about the product.

![](_img/p0030-09.png){width=682px}

**Figure 10: Example of a Product Label for iC7 Series Air-cooled System Modules**

- 1 Model code of the product

- 3 Power, input, and output ratings

- 5 Temperature rating for ambient air

- 7 Short-circuit current rating

- 2 Code number

- 4 Protection rating

- 6 Protective class

- 8 Serial number

<span id="page-31"></span>

|9|Frame designation|10|Weight|
|---|---|---|---|
|11|2D code accessible with a Datamatrix ECC 200 compatible<br>barcode reader|||

<span id="page-32"></span>
