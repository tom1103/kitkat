# 6 Electrical Installation

## 6.1 Fuse Guidelines

The drive system is equipped with fast-acting AC fuses to limit the damages of the drive system. All AC fuses installed within the system must be from the same manufacturer.

See the fuse tables: <u>9.6.1 Fuse Size Tables.</u>

To ensure fuse performance, make sure that the available supply short-circuit current is sufficient. Check the minimum required values (ISC) at the fuse location.

DC fuses are preinstalled for parallel units in frames AE10, AE11, IE10, and IE11. Do not replace the DC fuses with any other types. All DC fuses installed within the system must be from the same manufacturer.

The product is delivered with fuses from one manufacturer.

**NOTICE**

##### FUSES FROM DIFFERENT MANUFACTURERS

Mixing fuses from different manufacturers can damage the equipment.

l Use fuses from only one manufacturer in the system.

## 6.2 Grounding Principles

Ground the drive in accordance with applicable standards and directives.

According to IEC 60364-5-54; 543.1, unless local wiring regulations state otherwise, the cross-sectional area of the protective grounding conductor must be at least ½ times of the phase conductor and made of the same material when the phase conductor cross-section is above 35 mm<sup>2</sup> (AWG 2).

The connection must be fixed.

**WARNING**

##### ELECTRICAL SHOCK HAZARD - LEAKAGE CURRENT HAZARD

Leakage currents exceed 3.5 mA. Failure to connect the drive properly to protective earth (PE) can result in death or serious injury.

- Ensure reinforced protective earthing conductor according to IEC 60364-5-54 cl. 543.7 or according to local safety regulations for high touch current equipment. The reinforced protective earthing of the drive can be done with:

- a PE conductor with a cross-section of at least 10 mm<sup>2</sup> (8 AWG) Cu or 16 mm<sup>2</sup> (6 AWG) Al.

- an extra PE conductor of the same cross-sectional area as the original PE conductor as specified by IEC 60364-5-54 with a minimum cross-sectional area of 2.5 mm<sup>2</sup> (14 AWG) (mechanically protected) or 4 mm<sup>2</sup> (12 AWG) (not mechanically protected).

- a PE conductor completely enclosed with an enclosure or otherwise protected throughout its length against mechanical damage.

- a PE conductor part of a multi-conductor power cable with a minimum PE conductor cross-section of 2.5 mm<sup>2</sup> (14 AWG) (permanently connected or pluggable by an industrial connector. The multi-conductor power cable shall be installed with an appropriate strain relief).

- NOTE: In IEC/EN 60364-5-54 cl. 543.7 and some application standards (for example IEC/EN 60204-1), the limit for requiring reinforced protective earthing conductor is 10 mA leakage current.

<span id="page-49"></span>

## 6.3 Cable Requirements

Follow these requirements for the mains and motor cables used in the drive system.

- Select and install mains cables and motor cables according to the local safety regulations, the input voltage, and the load current of the drive.

- Use motor cables rated for +90 °C for IEC, +75 °C (167 °F) for UL. Consider the operating temperature of the mains terminals, and make sure that the mains cables do not overheat near the mains terminals.

- Use symmetrical power cabling with power units connected in parallel. Each power unit must have the same number of cables with an equal cross-section and equal length.

Maximum number of power unit cables and bolts sizes can be found in 9.5.1 <u>General Cable Size Information.</u>

**Only use symmetrical and shielded 3-phase motor cables.** See Figure 36. Do not use symmetrical and shielded 3-phase cable with individual shield for each phase conductor or single-core phase conductors and PE with or without shield, see Figure 37.

To reach C3 EMC performance, use shielded motor and mains cables.

![](_img/p0049-09.png){width=696px}

*Figure 36: Recommended Cable Types for Mains and Motor Cabling*

![](_img/p0049-10.png){width=682px}

**Figure 37: Not Recommended Motor Cable Types**

![](_img/p0049-12.png){width=696px}

## 6.4 Brake Cable Requirements

The maximum brake cable length is 10 m/33 ft.

**Table 10: Brake Cable Requirements**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Frame</strong></th><th><strong>Cable</strong></th></tr>
<tr><td>FE9</td><td>Single-core shielded cable</td></tr>
<tr><td>FE10</td><td>3-phase shielded multicore cable. 1st core for BR+, 2nd core for BR-, 3rd core not used.</td></tr>
</table>
</div>

<span id="page-50"></span>

## 6.5 Prerequisites for Cable Installation

- Before starting, make sure that none of the components of the drive are live. Read all safety precautions in this guide and other documents available for this product.

- Make sure that the motor cables are sufficiently far from other cables.

- The motor cables must cross other cables at an angle of 90°.

- If possible, do not route the motor cables in long parallel lines with other cables.

- If the motor cables are in parallel with other cables, obey the minimum distances (see Table 11).

- The distances are also valid between the motor cables and the signal cables of other systems.

- The maximum length of shielded motor cables is 150 m (492 ft). If the used motor cables are longer, contact the vendor for more information.

- Check the maximum cable length of the filters.

- Only use symmetrical and shielded motor cables.

- Check the insulation resistance of cables if necessary.

**Table 11: Minimum Distances from Motor Cables to Other Cables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Distance to other cables [m (ft)]</strong></th><th><strong>Length of the shielded cable [m (ft)]</strong></th></tr>
<tr><td>0.3 (1.0)</td><td>≤ 50 (164)</td></tr>
<tr><td>1.0 (3.3)</td><td>≤ 150 (492)</td></tr>
</table>
</div>

![](_img/p0050-14.png){width=344px}

![](_img/p0050-15.png){width=10px}

**Figure 38: Cabling Principle**

- 1 Control cable grommet 2 Cable installation tubes, 2 pcs, diameter 32 mm (1.3 in) 3 Control cables from the top 4 Strain relief and cable grounding 5 Auxiliary power terminals 6 Control cables from the bottom

![](_img/p0050-18.png){width=701px}

<span id="page-51"></span>

- 7 Auxiliary power cable 8 Control cable grommet 9 Mains cable 10 Grommets 11 Control board and option boards 12 Terminal blocks 13 Strain relief and 360° grounding 14 PE busbar 15 Motor cable 16 Brake cable

![](_img/p0051-02.png){width=696px}

*Figure 39: Recommended Installation*

If the drives are connected in parallel without output filters or only with a common-mode filter, the recommended common coupling point of motor cables is at the motor terminals.

## 6.6 Installing Power Cables

### 6.6.1 Installing the Power Cables through the Bottom

**DANGER**

ELECTRIC SHOCK There are live components behind the touch protections. Lack of touch protections can cause death or serious injury.

l After power cabling, reinstall all touch protections at their original places.

IMPORTANT: This instruction applies for IEC installations.

1. Lift the service table all the way up until it is locked.

2. Strip the mains and motor cables.

3. Make openings for the cables on the bottom of the cabinet.

To keep the protection rating IP54:

- ¢ Do not cut too many openings.

- ¢ Do not cut too large openings.

- ¢ Install a grommet in every opening.

<span id="page-52"></span>

- ¢ The grommets must be suited to the output diameter of the cable. The cable diameter is 25–65 mm (1–2.6 in).

4. Lead the power cables through the grommet holders.

5. Peel the cable shield and attach the end to the PE busbar.

6. Use cable clamps to fix the cables.

Cable clamps are not included in the delivery. Use a Sormat KP or Meka CCA series cable clamp, or an equivalent full-metal cable clamp.

![](_img/p0052-06.png){width=638px}

**Figure 40: Measurements of a Suitable Cable Clamp**

7. To make a 360° connection, expose the shield of the cables. Use a cable tie to attach the knitted metal mesh tube.

![](_img/p0052-09.png){width=638px}

**Figure 41: Cabling Methods (IEC)**

- 1 PE busbar 2 Grommet holder 3 Cable shield 4 Cable clamp 5 Grommet 6 Knitted metal mesh tube

<span id="page-53"></span>

- 7 Cable tie A IP54

   - B EMC 360° (IP54 and knitted metal mesh tube)

8. Connect the mains cables to the terminals L1, L2, and L3, and the motor cables to the terminals U, V, and W.

   - ¢ The accessories for the mains cables: accessories bag 1 (172F8358)

   - ¢ The accessories for the motor cables: accessories bag 2 (172K5228)

###### See the correct tightening torques in <u>9.1 Tightening Torques.</u>

![](_img/p0053-07.png){width=638px}

**Figure 42: Connecting the Power Cables to the Terminals**

   - A One power cable: inverter power terminals B Two power cables: other power terminals C Three power cables 1 Plain washer 2 Spring washer 3 Nut 4 Bolt 5 Copper cable lug spacer

9. Connect the grounding conductors to the PE busbar.

<span id="page-54"></span>

![](_img/p0054-01.png){width=638px}

**Figure 43: Cabling of the Enclosed Drive**

   - 1 Motor cables 2 Mains cables 3 Grounding conductor 4 PE busbar

10. Release and lower the service table.

### 6.6.2 Installing the Power Cables through the Top (+KCIT or +KDOT)

Use these instructions with the options Top-entry +KCIT and +KDOT.

**DANGER**

ELECTRIC SHOCK There are live components behind the touch protections. Lack of touch protections can cause death or serious injury.

l After power cabling, reinstall all touch protections at their original places.

IMPORTANT: This instruction applies for IEC installations.

1. Strip the mains and motor cables.

2. Make openings for the cables in the grommets at the top of the cabinet.

To keep the protection rating IP54:

   - ¢ Do not cut too many openings.

   - ¢ Do not cut too large openings.

   - ¢ Install a grommet in every opening.

   - ¢ The grommets must be suited to the output diameter of the cable. The cable diameter is 25–65 mm (1–2.6 in).

3. Lead the power cables through the grommet holders.

<span id="page-55"></span>

4. Peel the cable shield and attach the end to the PE busbar.

5. Use cable clamps to fix the cables.

Cable clamps are not included in the delivery. Use a Sormat KP or Meka CCA series cable clamp, or an equivalent full-metal cable clamp.

![](_img/p0055-04.png){width=638px}

**Figure 44: Measurements of a Suitable Cable Clamp**

6. To make a 360° connection, expose the shield of the cables. Use a cable tie to attach the knitted metal mesh tube.

![](_img/p0055-07.png){width=638px}

**Figure 45: Cabling Methods (IEC)**

![](_img/p0055-09.png){width=652px}

7. Connect the mains cables to the terminals L1, L2, and L3, and the motor cables to the terminals U, V, and W.

See the correct tightening torques in <u>9.1 Tightening Torques.</u>

<span id="page-56"></span>

![](_img/p0056-01.png){width=638px}

**Figure 46: Connecting the Power Cables to the Terminals**

![](_img/p0056-03.png){width=652px}

8. Connect the grounding conductors to the PE busbar.

### 6.6.3 Installing the Power Cables through the Bottom, Gland Plate +KFCP

**DANGER**

##### ELECTRIC SHOCK

There are live components behind the touch protections. Lack of touch protections can cause death or serious injury.

l After power cabling, reinstall all touch protections at their original places.

IMPORTANT: This instruction applies for UL installations. The UL variant of the enclosed drive includes a gland plate (+KFCP) for free cutting of the cable entry holes.

1. Lift the service table all the way up until it is locked.

2. Strip the mains and motor cables.

3. Remove the M8 screws of the cable supports. Remove the cable supports.

![](_img/p0056-14.png){width=638px}

**Figure 47: Removing the Cable Supports**

<span id="page-57"></span>

- 1 Screws 2 Cable supports

- A 400 mm wide module cabinet section

   - B 600 mm wide module cabinet section

4. Remove the M5 screws and then the gland plate from the bottom of the cabinet section.

![](_img/p0057-05.png){width=638px}

**Figure 48: Removing the Gland Plate from the Bottom of the Module Cabinet Section**

A 400 mm wide module cabinet section B 600 mm wide module cabinet section

5. Make openings for the cables on the gland plate.

To keep the protection rating IP54:

   - ¢ Do not cut too many openings.

   - ¢ Do not cut too large openings.

   - ¢ Install a grommet in every opening.

   - ¢ The grommets must be suited to the output diameter of the cable. The cable diameter is 25–65 mm (1–2.6 in).

6. Reinstall the gland plate.

7. Reinstall the cable supports.

8. Lead the power cables through the grommet holders.

9. Peel the cable shield and attach the end to the PE busbar.

10. Use cable clamps to fix the cables.

Cable clamps are not included in the delivery. Use a Sormat KP or Meka CCA series cable clamp, or an equivalent full-metal cable clamp.

<span id="page-58"></span>

![](_img/p0058-01.png){width=638px}

**Figure 49: Measurements of a Suitable Cable Clamp**

11. To make a 360° connection, expose the shield of the cables. Use a cable tie to attach the knitted metal mesh tube.

![](_img/p0058-04.png){width=638px}

**Figure 50: Cabling Methods (IEC)**

![](_img/p0058-06.png){width=652px}

12. Connect the mains cables to the terminals L1, L2, and L3, and the motor cables to the terminals U, V, and W.

   - ¢ The accessories for the mains cables: accessories bag 1 (172F8358) ¢ The accessories for the motor cables: accessories bag 2 (172K5228)

See the correct tightening torques in <u>9.1 Tightening Torques.</u>

<span id="page-59"></span>

![](_img/p0059-01.png){width=638px}

**Figure 51: Connecting the Power Cables to the Terminals**

   - A One power cable: inverter power terminals B C Three power cables 1 Plain washer 2 Spring washer 3 Nut

      - B Two power cables: other power terminals

   - 4 Bolt 5 Copper cable lug spacer

13. Connect the grounding conductors to the PE busbar.

![](_img/p0059-07.png){width=638px}

**Figure 52: Cabling of the Enclosed Drive**

- 1 Motor cables 2 Mains cables 3 Grounding conductor 4 PE busbar

14. Release and lower the service table.

### 6.6.4 Installing the Power Cables through the Top, Gland Plate +KFCP

Use these instructions with the options Top-entry +KCIT and +KDOT.

<span id="page-60"></span>

**DANGER**

##### ELECTRIC SHOCK

There are live components behind the touch protections. Lack of touch protections can cause death or serious injury.

l After power cabling, reinstall all touch protections at their original places.

IMPORTANT: This instruction applies for UL installations. The UL variant of the enclosed drive includes a gland plate (+KFCP) for free cutting of the cable entry holes.

1. Strip the mains and motor cables.

2. Remove the M5 screws of the gland plate.

![](_img/p0060-08.png){width=638px}

**Figure 53: Releasing the Gland Plate from the Roof of the Module Cabinet Section**

![](_img/p0060-10.png){width=652px}

3. Open the gland plate. Remove the M6 nut to release the grounding wire.

![](_img/p0060-12.png){width=638px}

**Figure 54: Opening the Gland Plate and Releasing the Grounding Wire**

![](_img/p0060-14.png){width=652px}

4. Remove the gland plate.

<span id="page-61"></span>

5. Make openings for the cables on the gland plate.

To keep the protection rating IP54:

   - ¢ Do not cut too many openings.

   - ¢ Do not cut too large openings.

   - ¢ Install a grommet in every opening.

   - ¢ The grommets must be suited to the output diameter of the cable. The cable diameter is 25–65 mm (1–2.6 in).

6. Reattach the grounding wire.

7. Reinstall the gland plate.

8. Lead the power cables through the grommet holders.

9. Peel the cable shield and attach the end to the PE busbar.

10. Use cable clamps to fix the cables.

Cable clamps are not included in the delivery. Use a Sormat KP or Meka CCA series cable clamp, or an equivalent full-metal cable clamp.

![](_img/p0061-13.png){width=638px}

**Figure 55: Measurements of a Suitable Cable Clamp**

11. To make a 360° connection, expose the shield of the cables. Use a cable tie to attach the knitted metal mesh tube.

![](_img/p0061-16.png){width=638px}

**Figure 56: Cabling Methods (IEC)**

<span id="page-62"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Grommet holder</td><td>2</td><td>Cable clamp</td></tr>
<tr><td>3</td><td>Cable shield</td><td>4</td><td>PE busbar</td></tr>
<tr><td>5</td><td>Grommet</td><td>6</td><td>Knitted metal mesh tube</td></tr>
<tr><td>7</td><td>Cable tie</td><td>A</td><td>IP54</td></tr>
<tr><td>B</td><td>EMC 360° (IP54 and knitted metal mesh tube)</td><td></td><td></td></tr>
</table>
</div>

12. Connect the mains cables to the terminals L1, L2, and L3, and the motor cables to the terminals U, V, and W.

![](_img/p0062-03.png){width=638px}

**Figure 57: Connecting the Power Cables to the Terminals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Inverter power terminals</td><td>B</td><td>Other power terminals</td></tr>
<tr><td>C</td><td>Terminals with 3 power cables</td><td>1</td><td>Plain washer</td></tr>
<tr><td>2</td><td>Spring washer</td><td>3</td><td>Nut</td></tr>
<tr><td>4</td><td>Bolt</td><td>5</td><td>Copper cable lug spacer</td></tr>
</table>
</div>

13. Connect the grounding conductors to the PE busbar.

### 6.6.5 Installing the Power Cables in the Inverter Module Cabinet, Gland Plate +KFCP

The UL variant of the enclosed drive includes a gland plate (+KFCP) for free cutting of the cable entry holes.

Some grounding wires are connected to the PE busbar. Reconnect these grounding wires after installation.

1. Remove the PE busbar.

<span id="page-63"></span>

![](_img/p0063-01.png){width=638px}

**Figure 58: Removing the PE Busbar**

2. Remove the gland plate from the bottom of the cabinet.

![](_img/p0063-04.png){width=652px}

*Figure 59: Removing the Gland Plate from the Bottom of the Inverter Cabinet*

3. Continue cabling as in <u>6.6.3 Installing the Power Cables through the Bottom, Gland Plate +KFCP.</u>

## 6.7 Installing the Brake Cables, FE9, FE10

1. Strip the brake cables.

2. To make a 360° connection, expose the shield of the cables.

3. Peel the cable shield and attach the end to the PE busbar.

4. Use cable clamps to fix the cables.

5. Find the brake terminals in the system module inside the cabinet. Connect the brake cables to the brake terminals.

Use M10 bolts.

<span id="page-64"></span>

![](_img/p0064-01.png){width=211px}

![](_img/p0064-02.png){width=211px}

**Figure 60: Installing the Brake Cables in the Enclosed Drive, FE9, FE10**

## 6.8 Parameter Settings for IT Mains

If the drive is supplied from an isolated mains (IT mains, floating delta, or grounded delta) or TT/TN-S mains with grounded leg, it is recommended to check the parameter settings of the grid type and RFI. The filter capacitors between the chassis and the DC link should be cut off via the parameters to avoid damage to the DC link and to reduce the ground capacity currents.

See more information in the _iC7 Series Industry Application Guide_ .

Keep the filter capacitors between the chassis and the DC link in these cases:

- When optimal EMC performance is needed.

- When parallel motors are used.

- When the motor cable is longer than 25 m (82 ft).

It is important to use isolation monitors that are rated for use together with power electronics.

## 6.9 Disconnecting the dU/dt Filter Capacitors

To measure the insulation resistance of the motor cable, disconnect the dU/dt filter capacitors of AE10, AE11, IE10, and IE11 from the main circuit.

1. Move the terminal including its wires from the left side to the right side.

The terminal is on the U phase.

The dU/dt filter capacitors are now disconnected from the main circuit.

<span id="page-65"></span>

![](_img/p0065-01.png){width=638px}

<span id="page-66"></span>
