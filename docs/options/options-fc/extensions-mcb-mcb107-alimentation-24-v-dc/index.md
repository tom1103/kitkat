# MCB107 Alimentation 24 V DC

```{admonition} Document d'origine
:class: note

- **Gamme** : Options FC
- **Type** : Manuel
- **Langue** : Anglais
- **Pages** : 4
- **PDF officiel Danfoss** : <https://assets.danfoss.com/documents/latest/599558/document.pdf>
```

## MCB107 Alimentation 24 V DC

<span id="page-1"></span>

![](_img/p0001-01.png){width=114px}

## VLT® 24 V DC Supply Option MCB 107 VLT® Series FC 102, FC 103, FC 202, and FC 301/FC 302

## 1 Description

The VLT® 24 V DC Supply Option MCB 107 is a low-voltage supply to the control card or any option card installed. This option keeps the control section (including parameter configurations) and any installed option alive during a power failure.

NOTE: To achieve the intended functionality of MCB 107, a 24 V DC external supply as specified in Table 1 has to be connected to the terminals of the option.

**Table 1: Specifications for VLT® 24 V DC Supply Option MCB 107**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Specification</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Input voltage range</td><td>24 V DC ±15% (maximum 37 V for 10 s)</td></tr>
<tr><td>Maximum input current</td><td>2.2 A</td></tr>
<tr><td>Average input current for the drive</td><td>0.9 A</td></tr>
<tr><td>Maximum cable length</td><td>75 m (246 ft)</td></tr>
<tr><td>Input capacitance load</td><td>&lt;10 µF</td></tr>
<tr><td>Power-up delay</td><td>&lt;0.6 s</td></tr>
</table>
</div>

Connection terminals:

- Terminal 35: - 24 V DC external supply

- Terminal 36: + 24 V DC external supply

![](_img/p0001-11.png){width=684px}

**Figure 1: Connection to MCB 107 on Enclosure Sizes A2 and A3**

## 2 Code Numbers for Ordering

The VLT® 24 V DC Supply Option MCB 107 is available in 2 versions: standard and coated.

**Table 2: Code Numbers for Ordering**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Code number</strong></th></tr>
<tr><td>Standard</td><td>130B1108</td></tr>
<tr><td>Coated</td><td>130B1208</td></tr>
</table>
</div>

<span id="page-2"></span>

## 3 Safety Instructions

For important information about safety precautions for installation, refer to the drive-specific operating guide.

**WARNING**

#### DISCHARGE TIME

The drive contains DC-link capacitors, which can remain charged even when the drive is not powered. High voltage can be present even when the warning indicator lights are off.

Failure to wait the specified time after power has been removed before performing service or repair work could result in death or serious injury.

- Stop the motor.

- Disconnect AC mains, permanent magnet type motors, and remote DC-link supplies, including battery backups, UPS, and DC-link connections to other drives.

- Wait for the capacitors to discharge fully before performing any service or repair work. The discharge time is specified on the drive product label.

- Before performing any service or repair work, use a measuring device to make sure that capacitors are fully discharged.

## 4 Installing the MCB 107

Prerequisites: The following tools are required for installing the option:

- Torx 10 screwdriver

- Flat-head screwdriver

   1. Disconnect power to the drive.

   2. Disconnect power to the live parts on the relay terminals.

   3. Remove the LCP or the blind cover.

   4. Remove the terminal cover.

   5. Remove the control cables.

   6. Remove the control card sheet metal plate.

   7. Lift the PCBA assembly slightly and remove the cable decoupling plate from the drive.

<span id="page-3"></span>

![](_img/p0003-01.png){width=652px}

For enclosure sizes A2 and A3, place the ground plate (from the accessory bag) in the same position as the removed sheet metal cable decoupling plate.

8. Reattach the control card sheet metal plate.

9. Insert the MCB 107 option module into the D-option slot (from the accessory bag).

<span id="page-4"></span>

![](_img/p0004-01.png){width=652px}

10. Position the 2nd cable decoupling plate (from the accessory bag) over the MCB 107 option and secure it by tightening the 3 screws into the assembly.

11. Connect the control cables and relieve the cables with the enclosed cable strips.

12. Attach the terminal cover and the LCP, or the blind cover.

13. Connect power to the drive.

Danfoss A/S Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
