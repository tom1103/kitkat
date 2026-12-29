# 3 Electrical Installation

## 3.1 Control System of the System Modules

![](_img/p0024-03.png){width=682px}

**Figure 24: Example of a Control System of an AFE Module and LCL Filter**

## 3.2 Grounding Principles

Ground the product in accordance with applicable standards and directives.

According to IEC 60364-5-54; 543.1, unless local wiring regulations state otherwise, the cross-sectional area of the protective grounding conductor must be at least ½ times of the phase conductor and made of the same material when the phase conductor cross-section is above 35 mm<sup>2</sup> (AWG 2).

The connection must be fixed.

## 3.3 Grounding the Products

1. Ground the products at the grounding spots.

See 6.1 <u>Tightening Torques.</u>

<span id="page-25"></span>

![](_img/p0025-01.png){width=638px}

**Figure 25: Grounding Stud of the System Module without Integration Unit and Grounding Terminal of the Filters and System Modules with Integration Unit**

![](_img/p0025-03.png){width=652px}

## 3.4 Prerequisites for Cable Installation

**Table 1: Minimum Distances from Motor Cables to Other Cables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Distance to other cables</strong><br><strong>[m (ft)]</strong></th><th><strong>Length of the shielded motor cable</strong><br><strong>[m (ft)]</strong></th></tr>
<tr><td>0.3 (1.0)</td><td>≤ 50 (164)</td></tr>
<tr><td>1.0 (3.3)</td><td>≤ 150 (492)</td></tr>
</table>
</div>

1. Before starting, make sure that none of the components of the drive is live. Read all safety precautions in this guide and other documents available for this product.

2. Make sure that the motor cables are sufficiently far from other cables.

3. The motor cables must cross other cables at an angle of 90°.

4. If it is possible, do not put the motor cables in long parallel lines with other cables.

5. If the motor cables are in parallel with other cables, obey the minimum distances (see <u>Table 1).</u>

6. The distances are also valid between the motor cables and the signal cables of other systems.

7. The maximum length of shielded motor cables is 150 m (492 ft). If the used motor cables are longer, contact the vendor to get more information. The motor cable length is based on the maximum number of cables for each frame. For example, the 590 A inverter module is based on 3 parallel cables, and the 880 A inverter module on 4 parallel cables. The default motor cable

<span id="page-26"></span>

operating capacitance is 0.75 nF/m. If some other cable type is used, or the number of cables connected in parallel does not match with recommendations, the maximum motor cable length must be derated so that the maximum total motor cable capacitance is not exceeded.

   - a. Default maximum motor cable setup for IM11: 4x(3x120+70) mm<sup>2</sup> , 150 m, 0.75 nF/m → CTOT = 4 x 150 m x 0.75 nF/m = 450 nF = CMAX

   - b. Example where the number of motor cables connected in parallel is higher than the default: 6x(3x120+70) mm<sup>2</sup> , 100 m, 0.75 nF/m → CTOT = 6 x 100 m x 0.75 nF/m = 450 nF = CMAX

   - c. Example where the motor cable capacitance is higher than the default: 4x(3x120+70) mm<sup>2</sup> , 130 m, 0.85 nF/m → CTOT = 4 x 130 m x 0.85 nF/m = 442 nF < CMAX

8. The maximum cable length of the filters is also 150 m (492 ft).

9. Only use symmetrical and shielded motor cables.

10. Use symmetrical power cabling with power units connected in parallel. Each power unit must have the same number of cables with an equal cross-section and equal length.

11. Perform the cable insulation checks if necessary.

![](_img/p0026-09.png){width=303px}

**Figure 26: Cabling Principle**

- 1 Grounding of the control cable

- 3 Grounding conductor

- 5 Mains cables

- 7 Motor cables

   - 2 Control cable

   - 4 PE busbar

   - 6 Grounding of the enclosure

   - 8 Strain relief

- 9 The grounding clamp, 360° grounding 10 Grounding of the system module to the PE busbar

<span id="page-27"></span>

## 3.5 Recommended Installation of Motor Cables

If the power units are connected in parallel without output filters or only with a common-mode filter, the recommended common coupling point of motor cables is at the motor terminals. It is also possible to use an alternative installation method where the common coupling point of the motor cables is near the drives. In this case, to avoid current imbalance, the installation must be symmetrical and the tolerance of cable length (impedance) to common coupling point is maximum 5%. If the cable connections are not symmetrical, use a dU/dt filter or a sine-wave filter.

![](_img/p0027-03.png){width=682px}

**Figure 27: Recommended Installation**

![](_img/p0027-05.png){width=696px}

**Figure 28: Alternative Installation Method**

1 Inverter module

## 3.6 Installing the AC Fuses

The AC fuses of the NFE/AFE module are delivered separately.

1. Screw the stud on the fuse. Make sure that the stud is inserted as far as it goes. The maximum tightening torque is 15 Nm (133 in-lb).

2. Mount the fuses on the base plate and busbar with M12 nuts. Use a 19 mm (0.75 in) bit and tighten the nuts to torque 45 Nm (398 in-lb).

Use a hex wrench to hold the stud on the fuse in place when tightening the nut. If there is only 1 fuse, install an insulator in place of the other fuse. Mount the insulator with M10x20 screws. Use a 17 mm

<span id="page-28"></span>

##### (0.67 in) bit and tighten the screws to torque 33 Nm (292 in-lb).

![](_img/p0028-02.png){width=638px}

**Figure 29: Installing the Fuses to the Busbars, 2 Fuses**

![](_img/p0028-04.png){width=652px}

**Figure 30: Installing the Fuse to the Busbars, 1 Fuse**

![](_img/p0028-06.png){width=652px}

3. Mount the AC fuse assembly with two M10x20 screws. Use a 17 mm (0.67 in) bit and tighten the screws to torque 33 Nm (292 inlb).

<span id="page-29"></span>

![](_img/p0029-01.png){width=638px}

**Figure 31: Installing the AC Fuse Assembly**

![](_img/p0029-03.png){width=652px}

4. Mount the filter cable on the AC fuse assembly with an M12x30 screw. Use a 19 mm (0.75 in) bit and tighten the screw to torque 70 Nm (620 in-lb).

![](_img/p0029-05.png){width=638px}

**Figure 32: Filter Cable Mounting Locations**

5. Connect the power cables to the AC fuse assemblies.

## 3.7 Installing the Cables for NFE Modules

See the correct tightening torques in 6.1 <u>Tightening Torques.</u>

1. Install the mains cables to the mains terminals L1, L2, and L3 of the NFE module.

2. Find the mains terminals on the front of the NFE module.

<span id="page-30"></span>

![](_img/p0030-01.png){width=638px}

**Figure 33: Mains Terminals of the NFE Module with the Short Integration Unit (left) and with the Standard Integration Unit (right)**

## 3.8 Installing the Cables for AFE Modules and LCL Filters

Select the size of the internal cables or busbars according to the nominal current of the drive. See <u>6.2.1 General Cable Size Information.</u> See the correct tightening torques in <u>6.1 Tightening Torques.</u>

1. Install the mains cables to the mains terminals L1, L2, and L3 of the input device.

2. Find the mains terminals on the front of the LCL Filter.

![](_img/p0030-07.png){width=638px}

![](_img/p0030-08.png){width=638px}

**Figure 34: Mains Terminals of the LCL Filter with Fuses (left) and without Fuses (right)**

3. Connect the mains terminals of the input device to the mains terminals of the LCL Filter with internal cables or busbars.

4. Find the output terminals to the AFE module on the side of the LCL Filter.

The output terminals are connected to the AFE module during installation.

<span id="page-31"></span>

![](_img/p0031-01.png){width=638px}

**Figure 35: LCL Filter Terminals to the AFE Module**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Output terminal L3</td><td>2</td><td>Output terminal L2</td></tr>
<tr><td>3</td><td>Output terminal L1</td><td>4</td><td>Screw for attaching the lower and upper parts of the LCL Filter to each other</td></tr>
</table>
</div>

## 3.9 Installing the Cables for Inverter Modules

Select the size of the motor cables according to the nominal current of the drive. See <u>6.2.1 General Cable Size Information.</u>

1. Find the motor terminals in the lower part of the system module.

2. Connect the motor cables to the corresponding motor terminals.

See the correct tightening torques in <u>6.1 Tightening Torques.</u>

![](_img/p0031-09.png){width=638px}

**Figure 36: Motor Cable Installation, IM10, IM11 (left) and IR10, IR11 (right)**

<span id="page-32"></span>

## 3.10 Installing the DC Fuses to the DC Terminals

Use these instructions to install the DC fuses. The DC fuses are available as option +AKFX.

**NOTICE**

To ensure correct operation of the DC fuses when there is a short circuit, it is important that there is low inductance in the DC link. Do not use DC inductors in the DC link.

1. Attach busbars to the DC fuses.

Make sure that the visual indicators (the red dots) of the DC fuses are facing in the correct direction.

- ¢ NFE Modules: The visual indicators must face left when looking from the front of the module.

- ¢ AFE, Inverter, and GC Modules: The visual indicators must face upward.

- a. Screw the stud on the fuse. Make sure that the stud is inserted as far as it goes. The maximum tightening torque is 15 Nm (133 in-lb).

- b. Place the busbar on the stud.

- c. Mount the busbar with an M12 nut and washers, and tighten to torque 45 Nm (398 in-lb).

![](_img/p0032-12.png){width=616px}

**Figure 37: Installing Busbars to the DC Fuses for the NFE Modules**

![](_img/p0032-14.png){width=616px}

**Figure 38: Installing Busbars to the DC Fuses for the AFE, Inverter, and GC Modules**

<span id="page-33"></span>

- 1 Fuse 2 Visual indicator

- 3 Stud 5 M12 washer 7 M12 nut

- 4 Busbar 6 M12 spring washer

**NOTICE**

If the busbars on the DC fuses are not aligned, they can strain the fuse structure and break it over time. When tightening the screws, make sure that the busbars stay aligned.

2. Attach the DC fuse assemblies to the DC terminals. Use M10 screws and washers. Tighten the screws to torque 35–40 Nm (310– 354 in-lb).

![](_img/p0033-07.png){width=638px}

**Figure 39: Installing DC Fuse Assemblies for the NFE, AFE, Inverter, and GC Modules**

![](_img/p0033-09.png){width=652px}

## 3.11 Terminals of the System Modules

<span id="page-34"></span>

![](_img/p0034-01.png){width=682px}

**Figure 40: Locations of the Terminals on the System Modules**

## 3.12 Changing the EMC Protection Level of the NFE Module in an IT System

In an IT system, to change the EMC protection level of the drive from C3 to C4, disconnect the HF capacitors of the inverter module, and disconnect the EMC board ground capacitor of the NFE module.

1. Go to MyDrive® Insight or use the control panel.

2. Change the parameter HF DC-link Filter Mode value of the inverter module to 0.

3. In the NFE module, disconnect the EMC board ground capacitor by detaching the jumper.

![](_img/p0034-08.png){width=638px}

**Figure 41: Detaching the Jumper**

## 3.13 Changing the EMC Protection Level of the AFE Module in an IT System

In an IT system, to change the EMC protection level of the drive from C3 to C4, disconnect the LCL Filter ground capacitor.

<span id="page-35"></span>

**NOTICE**

#### DAMAGE TO THE DRIVE FROM INCORRECT EMC LEVEL

The EMC level requirements for the drive depend on the installation environment. An incorrect EMC level can damage the drive.

- Before connecting the drive to the mains, make sure that the EMC level of the drive is correct for the mains.

1. Loosen the screw of the grounding wire of the capacitor of the LCL Filter.

2. Remove the grounding wire from the phase capacitor.

![](_img/p0035-07.png){width=638px}

**Figure 42: EMC Protection Level 3**

3. Move the cable lug of the grounding wire with the screw onto the insulator and tighten the screw (maximum 0.5 Nm, 4.4 in-lb).

<span id="page-36"></span>

![](_img/p0036-01.png){width=638px}

**Figure 43: EMC Protection Level 4**

4. After the change, write "The EMC level was changed" and the date on the "product modified" label. If the label is not yet attached, attach it on the drive near the product label.

## 3.14 AuxBus Communication

### 3.14.1 AuxBus Terminals

AuxBus is used for the temperature measurement of the filters.

![](_img/p0036-07.png){width=63px}

The terminals at the top of the system module have been updated. Both the versions of the terminals are shown below.

![](_img/p0036-09.png){width=682px}

**Figure 44: Auxiliary Terminals of the LCL Filter and the System Module (NFE, AFE, INU, GC)**

![](_img/p0036-11.png){width=682px}

**Figure 45: Previous Revision of the Auxiliary Terminals**

<span id="page-37"></span>

iC7 Series Air-cooled System Modules > Installation Guide > Electrical Installation

X25 AuxBus terminal (This terminal is not used in NFE X80 Service 24 V DC supply terminal modules.) X81 Control terminal X67 24 V DC output terminal (This terminal is not used in NFE modules.)

![](_img/p0037-02.png){width=682px}

**Figure 46: AuxBus Terminal of the LCL Filter (X86)**

![](_img/p0037-04.png){width=682px}

**Figure 47: AuxBus Terminals of the Integration Unit with Filter**

![](_img/p0037-06.png){width=696px}

<span id="page-38"></span>

### 3.14.2 Preparing the AuxBus Cable

An AuxBus cable is included in the delivery. If the AuxBus cable was ordered as a loose option (a 10-meter cable), use these instructions.

1. Cut the cable to the required length.

2. To reveal the wires, strip the cable for 50 mm (1.97 in) at both ends.

3. At 1 end of the cable, remove approximately 15 mm (0.59 in) of the insulation of the cable.

4. Strip the wires 7 mm (0.28 in), except for the LCL terminal 10–11 mm (0.39–0.43 in).

![](_img/p0038-07.png){width=98px}

![](_img/p0038-08.png){width=75px}

![](_img/p0038-09.png){width=168px}

**Figure 48: The Ready AuxBus Cable**

![](_img/p0038-11.png){width=652px}

### 3.14.3 AuxBus Cabling

1. Connect the AuxBus cable between the filter and the power unit. If there are several power units and filters, connect each filter to the power units individually.

   - a. Connect the end of the AuxBus cable where the insulation was removed to terminal X25 on the power unit.

   - b. Connect the other end of the AuxBus cable to terminal X86 on the filter.

Use the tightening torque 0.22–0.25 Nm (1.9–2.2 in-lb).

2. Route the cable so that there is no risk of getting in touch with bare busbars or terminals.

3. Ground each AuxBus cable at 1 end, at the X25 terminal. To make the grounding connection, attach the shield of the cable to the frame with a cable clamp.

The lower part of the cable clamp fixes the cable to the plate and provides strain relief. The upper part provides ~360° grounding for the cable shield.

![](_img/p0038-20.png){width=652px}

*Figure 49: Grounding of the AuxBus Cable*

4. At the terminal X86 end of the cable, place the cable in a cable clamp for strain relief.

<span id="page-39"></span>
