# 1 Installation

## 1.1 Safety and Installation Awareness

An installation guide and a safety guide are provided with the drive. Before installing the drive, read all safety guidelines and precautions in the safety guide (BH319740379644). For details on cybersecurity, see _Security Features_ in the _iC7 Series HVACR Application Guide_ (AB528130368657) or the _iC7 Series Aqua Application Guide_ (AB493837940842). More documentation – including a design guide and application guide – can be accessed by scanning the QR code on the front cover.

## 1.2 Required Tools

- Lifting aid

- Measuring tape

- Wrench with extensions and 10 mm socket

- Torx and slotted screwdrivers (T25, T30, SL1, and SL2)

- Wire crimper

- Sheet metal punch and/or pliers for cable entry plate

## 1.3 Verifying the Shipment and Its Contents

Make sure that the items supplied and the information on the product label correspond to the order confirmation. The product label is found on the top of the drive. Use a Data Matrix ECC 200 compatible barcode reader to obtain the model code, code number, serial number, and manufacture date from the 2D code on the product label.

![](_img/p0003-14.png){width=682px}

**Figure 1: Example of an FB07/FK07 Product Label**

- 1 Model code (2D code shows the full model code) 2 Code number, serial number, manufacture date (YYWW) 3 Power rating 4 Input and output voltage, frequency, and current 5 Compliance code for certification reference 6 2D code 7 Control board designation 8 Frame designation

## 1.4 EMC-compliant Installation

For EMC-compliant installation, refer to the operating or design guide and follow the electrical installation instructions.

- Use shielded cables for motor output (unshielded cables within metal conduit are also acceptable) and control wiring.

<span id="page-4"></span>

- Connect the shield to the enclosures at both ends. If the shield connection points have a voltage potential difference, connect a low-impedance equalizing wire parallel to the shielded cable. Otherwise, break the shield connection on one end to avoid ground current loops.

- Ensure that the motor cables are as short as possible to reduce the interference level from the entire system.

- Provide a minimum 200 mm (7.9 in) separation, if possible, between mains input, motor cables, and control cables.

- Convey the currents from the motor cable shield back to the unit using an EMC plate with cable clamps or cable glands. Ensure good electrical contact from the EMC plate through the mounting screws to the drive chassis.

- Parts identified with (!) must be installed. See step 4 in the _Illustrations_ section.

**NOTICE**

#### EMC EMISSION LIMITS

This drive may affect radio reception and does not comply with the emission limits for category C1. With the RFI filter disconnected, the drive meets category C4, but not category C2 limits.

l Do not use is residential locations.

l Contact Danfoss for assistance with C4 compliance.

## 1.5 Installing the Drive

The installation location is important. Full output current is available when the following installation conditions are met. For temperatures and altitudes outside this range, consult the _Derating_ section in the design guide.

- Maximum surrounding air temperature: 40<sup>º</sup> C (104<sup>º</sup> F) average over 24 hours and 45<sup>º</sup> C (113<sup>º</sup> F) for 1 hour.

- l

l

- Minimum surrounding air temperature: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Altitude < 1000 m (3280 ft) above sea level.

1. Identify the frame and control board designations. See **<u>Figure</u>** <u>1.</u>

2. Make sure that the operating environment and electrical installation meet the following standards.

   - a. Indoor unconditioned/pollution degree 2.

   - b. Overvoltage category 3.

3. Review the wiring diagram based on the control board designation. See step 1 in the _Illustrations_ section.

All wiring must comply with local and national regulations regarding cross-section and ambient temperature requirements. Loose connections can cause equipment faults or reduced performance. Tighten the terminals according to the proper torque value shown in step 7 in the _Illustrations_ section.

4. Review the fuse specifications. See step 2 in the _Illustrations_ section.

This product is suitable for use on a circuit capable of delivering up to 100 kA short-circuit current rating (SCCR) at the respective drive voltage rating. For details, see the product label. For the short-circuit current rating for variants with built-in disconnect or circuit breaker/combination motor controller, see the design guide. For IEC installations with semiconductor fuses, use suitable branch circuit protection according to local regulations.

5. Review the power cable specifications. See step 3 in the _Illustrations_ section.

Use copper wire with a minimum 70<sup>º</sup> C (158<sup>º</sup> F) rating. For aluminum wire, see the design guide.

6. Install the drive following the numbered steps in the _Illustrations_ section.

   - a. Remove or open the front panel/door using a T30 driver.

<span id="page-5"></span>

- b. Attach the components from the accessory bag to the drive (step 4).

   - c. Mount the drive on or against a solid, non-combustible mounting surface such as concrete or metal (step 5). If mounted on a metal surface, ensure that the surface is properly grounded.

   - d. Ensure proper cooling by providing necessary clearance around the drive. Wall-mount installations require 200 mm (7.9 in) top and bottom clearance, while floor-mount installations require 200 mm (7.9 in) top clearance only.

   - e. Create the openings in the cable entry plate using the existing punch markings (step 6).

   - f. Install the motor, mains, and PE ground wiring (step 7).

   - g. Install the control wiring (step 8).

   - h. Route the control cables along the left side of the cabinet.

7. Securely fasten the cover to the drive using a T30 driver. Torque the fasteners to 3.5 Nm (31 in-lb).

8. Perform initial drive and motor setup. Consult the _iC7 Series Aqua Application Guide_ or the _iC7 HVACR Application Guide_ .

9. Configure the fieldbus. Consult the appropriate iC7 fieldbus operating guide.

## 1.6 Functional Safety (Safe Torque Off)

The drive is shipped with all safe inputs de-energized. Without extra wiring to the safe I/O terminal blocks (X31 and X32), the STO function is always active and the motor will not turn. For more information, refer to the _iC7-Aqua and iC7-HVACR Functional Safety Operating Guide_ (136R0448).

- To disable the STO function, install jumper wires to terminals X31 and X32. See step 8 in the _Illustrations_ section.

- To use the STO function, wire a safety device to 1 or both of the safe I/O terminal blocks. See step 1 in the _Illustrations_ section. To prevent erroneous faults or warnings from occurring, any unused safe I/O terminal blocks must be disabled using jumper wires or a jumper clip. One jumper clip is included in the accessory bag.

**WARNING**

#### RESIDUAL ROTATION

The STO function can be used for any type of motors. 2 faults can occur in the power semiconductor of the drive. A residual rotation can result from the faults. The rotation can be calculated to angle = 360/(number of pole pairs).

l Ensure that this residual rotation does not pose a safety risk. The situation is not relevant for induction motors.

**NOTICE**

A successful commissioning test of the STO function is required after the initial installation and after each subsequent change to the installation or application involving the STO.

#### Commissioning test

There are 2 types of commissioning tests based on whether the STO parameter is configured for manual restart (M) or automatic restart (A). For more information on the STO parameter, see the application guide.

- If _Parameter 7.3.1 Safe Torque Off Response_ = _Fault - reset required_ , perform the steps marked with an "M".

- If _Parameter 7.3.1 Safe Torque Off Response_ = _Warning - no reset required_ , perform the steps marked with an "A".

**Table 1: Commissioning Test for STO Functionality**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type of test</strong></th><th><strong>Commissioning steps</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Power on the frequency converter.</td><td></td></tr>
<tr><td>M/A</td><td>Verify that no safety faults are present.</td><td></td></tr>
</table>
</div>

<span id="page-6"></span>

**Table 1: Commissioning Test for STO Functionality - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type of test</strong></th><th><strong>Commissioning steps</strong></th><th><strong>X</strong></th></tr>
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

[For power loss data including part load losses, see https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)

<span id="page-7"></span>
