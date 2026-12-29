# 1 Installation

## 1.1 Safety and Installation Awareness

An installation guide and a safety guide are provided with the drive. Before installing the drive, read all safety guidelines and precautions in the safety guide (BH319740379644). For details on cybersecurity, see _Security Features_ in the _iC7 Series HVACR Application Guide_ (AB528130368657) or the _iC7 Series Aqua Application Guide_ (AB493837940842). More documentation – including a design guide and application guide – can be accessed by scanning the QR code on the front cover.

## 1.2 Required Tools

- Lifting aid

- Measuring tape

- Wrench with extensions and 8, 17, 19 mm sockets

- Torx and slotted screwdrivers (T15, T20, T25, T30, T40, T50, SL1, and SL2)

- Wire crimper

- Sheet metal punch and/or pliers for cable entry plate

## 1.3 Verifying the Shipment and the Contents

Make sure that the items supplied and the information on the product label correspond to the order confirmation. The product label is placed on the top of the drive. Use a Data Matrix ECC 200 compatible barcode reader to obtain the model code, code number, serial number, and manufacture date from the 2D code on the product label.

![](_img/p0003-14.png){width=682px}

Figure **1: Example of a Product Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Model code (2D code shows the full model code)</td><td>2</td><td>Code number, serial number, manufacture date (YYWW)</td></tr>
<tr><td>3</td><td>Power rating</td><td>4</td><td>Input and output voltage, frequency, and current</td></tr>
<tr><td>5</td><td>Compliance code used on certificate</td><td>6</td><td>2D code</td></tr>
<tr><td>7</td><td>Frame designation</td><td>8</td><td>Control board designation</td></tr>
</table>
</div>

## 1.4 EMC-compliant Installation

For EMC-compliant installation, refer to the design guide and follow the electrical installation instructions.

- Use shielded cables for motor output (unshielded cables within metal conduit are acceptable), DC, and control wiring.

<span id="page-4"></span>

- Connect the shield to the enclosures at both ends. If the shield connection points have a voltage potential difference, connect a lowimpedance equalizing wire parallel to the shielded cable. Otherwise, break the shield connection on 1 end to avoid ground current loops.

- Ensure that motor and DC cables are as short as possible to reduce the interference level from the entire system.

- Provide a minimum 200 mm (7.9 in) separation, if possible, between mains input, motor cables, and control cables.

- Convey the currents from the motor cable shield back to the unit using an EMC plate with cable clamps or cable glands. Ensure good electrical contact from the EMC plate through the mounting screws to the drive chassis.

- Parts identified with ( ! ) must be installed. See step 4 in the _Illustrations_ section.

**NOTICE**

#### EMC EMISSION LIMITS

If installed in residential environments, and not compliant to category C1, the drive may not provide adequate protection to radio reception in such locations. In such cases, supplementary mitigation measures might be required, for example, the use of shielding or increasing the distance between affected products.

If not compliant to category C1 or C2, the drive must not be installed in a public low-voltage network, which supplies residential premises. Radio frequency interference can be expected if used on such a network.

With the RFI filter disconnected, the drive meets category C4.

## 1.5 Installing the Drive

**WARNING**

#### SHOCK HAZARD

Touching an uncovered motor, mains, or DC connection plug or terminal can result in death or serious injury.

l All plugs and terminal protection covers for the motor, mains, and DC connections must be installed within the IP20 enclosure to provide an IP20 protection rating. If plug and terminal covers are not installed, the protection rating is considered IP00.

The installation location is important. Full output current is available when the following installation conditions are met. For temperatures and altitudes outside this range, consult the _Derating_ section in the design guide.

- l

- l

- l

- Maximum surrounding air temperature: 40<sup>º</sup> C (104<sup>º</sup> F) in low overload or 50<sup>º</sup> C (122<sup>º</sup> F) in high overload.

- Minimum surrounding air temperature: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Altitude < 1000 m (3280 ft) above sea level.

1. Identify the frame and control board designations. See <u>Figure 1.</u>

2. Ensure that the operating environment and electrical installation meet the following standards:

   - a. Indoor unconditioned/pollution degree 2.

   - b. Overvoltage category 3.

3. Review the wiring diagram based on the control board designation. See step 1 in the _Illustrations_ section.

All wiring must comply with local and national regulations regarding cross-section and ambient temperature requirements. Loose connections can cause equipment faults or reduced performance. Tighten the terminals according to the proper torque value according to step 7 in the _Illustrations_ section.

4. Review the fuse specifications. See step 2 in the _Illustrations_ section.

<span id="page-5"></span>

This product is suitable for use on a circuit capable of delivering up to 100 kA short-circuit current rating (SCCR) at the respective drive voltage rating. For details, see the product label. For the short-circuit current rating for variants with built-in disconnect or circuit breaker/combination motor controller, see the design guide. For IEC installations with semiconductor fuses, use suitable branch circuit protection according to local regulations.

5. Review the power cable specifications. See step 3 in the _Illustrations_ section.

Use copper wire with a minimum 70<sup>º</sup> C (158<sup>º</sup> F) rating for Fx02–Fx07 enclosures and 90<sup>º</sup> C (194<sup>º</sup> F) rating for Fx08 enclosures. For aluminum wire, see the design guide.

6. Install the drive following the numbered steps in the Illustrations section. Certain illustrations/steps pertain to specific frame designations and are marked as such. If the illustration or step applies to all variants, the 2nd character in the frame designation is replaced with an x – for example Fx06 indicates FA06, FB06, and FK06.

   - a. Attach the components from the accessory bag to the drive. See step 4 in the _Illustrations_ section.

   - b. Mount the drive on or against a solid, non-combustible mounting surface such as concrete or metal. See step 5 in the _Illustrations_ section. Ensure proper cooling by providing minimum clearance (C) above and below the drive.

   - c. For frames FB06–FB08 and FK06–FK08, remove the cable entry plate from the base of the drive. Prepare the cable entry plate as shown in step 6 in the _Illustrations_ section. Finally, reinstall the cable entry plate.

Some cable entry plates come with pre-drilled holes.

For frames FB06–FB08, the gasket that goes around the cable entry plate shown in step 6.4 in the _Illustrations_ section is found in the accessory bag.

   - d. Install and connect the motor, mains, and ground cables as shown in step 7 in the _Illustrations_ section. For frames FB06–FB08, insert the stripped cable until the cable housing touches the plastic wall (A) as shown in the step 7.6 in the _Illustrations_ section.

   - e. Install the control wiring. See step 8 in the _Illustrations_ section.

   - f. Route the control cables to the left side of the drive. Secure the control cables using the shaded attachment points as shown in step 9 in the _Illustrations_ section.

7. Securely fasten the cover to the drive.

8. Perform initial drive and motor setup. Consult the _iC7 Series Aqua Application Guide_ or the _iC7 HVACR Application Guide_ .

9. Configure the fieldbus. Consult the appropriate iC7 fieldbus operating guide.

## 1.6 Functional Safety (Safe Torque Off)

The drive is shipped with all safe inputs de-energized. Without extra wiring to the safe I/O terminal blocks (X31 and X32), the STO function is always active and the motor will not turn. For more information, refer to the _iC7-Aqua and iC7-HVACR Functional Safety Operating Guide_ (136R0448).

- To disable the STO function, install jumper wires to terminals X31 and X32. See step 8 in the _Illustrations_ section.

- To use the STO function, wire a safety device to 1 or both of the safe I/O terminal blocks. See step 1 in the _Illustrations_ section. To prevent erroneous faults or warnings from occurring, any unused safe I/O terminal blocks must be disabled using jumper wires or a jumper clip. One jumper clip is included in the accessory bag.

<span id="page-6"></span>

**WARNING**

#### RESIDUAL ROTATION

The STO function can be used for any type of motors. 2 faults can occur in the power semiconductor of the drive. A residual rotation can result from the faults. The rotation can be calculated to angle = 360/(number of pole pairs).

l Ensure that this residual rotation does not pose a safety risk. The situation is not relevant for induction motors.

**NOTICE**

A successful commissioning test of the STO function is required after the initial installation and after each subsequent change to the installation or application involving the STO.

#### Commissioning test

There are 2 types of commissioning tests based on whether the STO parameter is configured for manual restart (M) or automatic restart (A). For more information on the STO parameter, see the application guide.

l If _Parameter 7.3.1 Safe Torque Off Response_ = _Fault - reset required_ , perform the steps marked with an "M".

l If _Parameter 7.3.1 Safe Torque Off Response_ = _Warning - no reset required_ , perform the steps marked with an "A".

Table **1: Commissioning Test for STO Functionality**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type of test</strong></th><th><strong>Commissioning steps</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Power on the frequency converter.</td><td></td></tr>
<tr><td>M/A</td><td>Verify that no safety faults are present.</td><td></td></tr>
<tr><td>M/A</td><td>Start the motor.</td><td></td></tr>
<tr><td>M/A</td><td>Without interrupting the mains supply, remove the 24 V DC voltage supply to both STO input ter-minals using the safety device.</td><td></td></tr>
<tr><td>M/A</td><td>Verify that the motor coasts. This process can take some time.</td><td></td></tr>
<tr><td>M/A</td><td>Verify that STO activated is shown on the control panel or in the event log.</td><td></td></tr>
<tr><td>M/A</td><td>If the STO feedback is used, verify that STO is activated by checking the state of the STO Feedback.</td><td></td></tr>
<tr><td>M/A</td><td>Reapply 24 V DC supply to both the STO input terminals.</td><td></td></tr>
<tr><td>M/–</td><td>Verify that the motor remains in the coasted state and any connected relays remain activated.</td><td></td></tr>
<tr><td>M/–</td><td>Send a reset signal via fieldbus, digital I/O, or the control panel.</td><td></td></tr>
<tr><td>M/A</td><td>Verify that the motor starts up and runs within the original speed range.</td><td></td></tr>
</table>
</div>

## 1.7 Power Losses and Efficiency

For power loss data including part load losses, see <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-7"></span>
