# 1 Installation

## 1.1 Safety and Installation Awareness

A quick installation guide and a safety guide are provided with the drive. Before starting installation, read all safety guidelines and precautions in the safety guide (136R0243). For details on cybersecurity, see _Security Features_ in the application guide (136R0283). The design guide and application guide can be downloaded at <u>[https://www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Required Tools

- Lifting aid

- Measuring tape

- Wrench with extensions and 8, 17, 19 mm sockets

- Torx and slotted screwdrivers (T25, SL1, and SL2)

- Wire crimper

- Sheet metal punch and/or pliers for cable entry plate

## 1.3 Verifying the Shipment and Its Contents

Make sure that the items supplied and the information on the product label correspond to the order confirmation. The product label is placed on the lower right corner of the exterior door and also on the interior of the drive. You can use a Data Matrix ECC 200 compatible barcode reader to obtain the model code, code number, serial number, and manufacture date from the 2D code on the product label.

![](_img/p0003-14.png){width=682px}

Figure **1: Example of a Product Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Model code (2D code shows the full model code)</td><td>2</td><td>Code number (P/N) and serial number (S/N)</td></tr>
<tr><td>3</td><td>Power rating</td><td>4</td><td>Input and output voltage, frequency, and current</td></tr>
<tr><td>5</td><td>Manufacture date (YYWW)</td><td>6</td><td>2D code</td></tr>
<tr><td>7</td><td>Frame/control board designation</td><td>8</td><td>Compliance code</td></tr>
</table>
</div>

![](_img/p0003-17.png){width=701px}

<span id="page-4"></span>

## 1.4 EMC-compliant Installation

For EMC-compliant installation, refer to the operating or design guide and follow the electrical installation instructions.

- Use shielded cables for motor (unshielded cables in metal conduit are acceptable) and control wiring.

- Connect the shield to the enclosures at both ends. If the shield connection points have a voltage potential difference, connect a low impedance equalizing wire parallel to the shielded cable. Otherwise, break the shield connection on 1 end to prevent ground current loops.

- Ensure that motor cables are as short as possible to reduce the interference level from the entire system.

- Provide a minimum 200 mm (7.9 in) separation between mains input, motor cables, and control cables.

- Convey the currents back to the unit using a metal mounting plate. Ensure good electrical contact from the mounting plate through the mounting screws to the drive chassis.

## 1.5 Installing the Drive

**WARNING**

#### SHOCK HAZARD

Touching an uncovered motor, mains, or DC connection plug or terminal can result in death or serious injury.

- All plugs and terminal protection covers for the motor, mains, and DC connections must be installed within the IP20 enclosure to provide an IP20 protection rating. If plug and terminal covers are not installed, the protection rating is considered IP00.

Installation location is important. Full output current is available when the following installation conditions are met. For temperatures and altitudes outside this range, consult the _Derating_ section in the design guide.

- Maximum ambient air temperature for high overload operation: 45<sup>º</sup> C (113<sup>º</sup> F) average over 24 hrs and 50<sup>º</sup> C (122<sup>º</sup> F) for 1 hr. For low overload, maximum ambient air temperature: 40<sup>º</sup> C (104<sup>º</sup> F) average over 24 hrs and 45<sup>º</sup> C (113<sup>º</sup> F) for 1 hr.

- Minimum ambient air temperature: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Altitude < 1000 m (3280 ft) above sea level.

   1. Identify the frame and control board designations. See <u>Figure 1.</u>

   2. Ensure that the operating environment and electrical installation meet the following standards.

      - a. Indoor unconditioned/pollution degree 2.

      - b. Overvoltage category 3.

   3. Review the wiring diagram based on the control board designation. See illustration step 1.

All wiring must comply with local and national regulations regarding cross-section and ambient temperature requirements. Loose connections can cause equipment faults or reduced performance. Tighten the terminals according to the proper torque value in illustration step 8.

4. Review the fuse specifications. See illustration step 2.

The drive can be suitable for use on a circuit capable of delivering up to 100 kA short-circuit current rating (SCCR) at the respective drive voltage rating. For mains disconnect switch SCCR ratings, see the design guide.

5. Review the power cable specifications. See illustration step 3.

Use copper wire with a minimum 70 ºC (158 ºF) rating. For aluminum wire, see the design guide.

<span id="page-5"></span>

6. Install the drive following the numbered steps in the _Illustrations_ section. Certain illustrations/steps pertain to specific frame designations and are marked as such. If the illustration or step applies to all variants, the 2nd character in the frame designation is replaced with an x. For example, Fx09 indicates FA09, FB09a, FB09c, FK09a, and FK09c. In instances where FK09 or FK10 frame designations are used, the illustration/step includes both the standard height (a) and extended height (c) variants.

   - a. Attach the components from the accessory bag to the drive (illustration step 4).

   - b. Mount the drive on or against a solid, non-combustible mounting surface such as concrete or metal (illustration step 5). If configured with the heat sink access panel option, provide clearance for the access panel.

FK09a/FB09a, FK09c/FB09c, and FK10a/FB10a can be free-standing if installed with the optional pedestal kit.

   - c. Ensure proper cooling by providing necessary clearance around the drive. Wall mounting require 225 mm (8.9 in) top and bottom clearance, while floor-mount installations require 225 mm (8.9 in) top clearance only.

   - d. Create the openings in the cable entry plate (illustration step 6).

   - e. Identify the terminals for functional extensions, fieldbus, power, and ground connections (illustration step 7).

   - f. Install the control wiring (illustration step 8).

   - g. Install the motor, mains, and PE ground wiring (illustration step 9).

   - h. Route the control cables (illustration step 10).

7. Securely fasten the cover to the drive.

8. Perform initial drive and motor setup. Consult the _iC7 Series Industry Application Guide_ .

9. Configure the fieldbus. Consult the _iC7 Series Fieldbus Application Guide_ .

## 1.6 Functional Safety (Safe Torque Off)

The drive is shipped with all safe inputs de-energized. Without extra wiring to the safe I/O terminal blocks (X31 and X32), the STO function is always active and the motor will not turn. For more information, refer to the _iC7 Series Functional Safety Operating Guide_ (136R0268).

- To disable the STO function, install jumper wires to terminals X31 and X32. See step 7.

- To use the STO function, wire a safety device to 1 or both of the safe I/O terminal blocks. See step 1. To prevent erroneous faults or warnings from occurring, any unused safe I/O terminal blocks must be disabled using jumper wires or a jumper clip. One jumper clip is included in the accessory bag.

**WARNING**

#### RESIDUAL ROTATION

The STO function can be used for asynchronous, synchronous, and permanent magnet motors. Two faults can occur in the power semiconductor of the drive. When using synchronous or permanent magnet motors, a residual rotation can result from the faults. The rotation can be calculated to angle = 360/(number of poles). The application using synchronous or permanent magnet motors must consider this residual rotation and ensure that it does not pose a safety risk. The situation is not relevant for asynchronous motors.

**NOTICE**

A successful commissioning test of the STO function is required after the initial installation and after each subsequent change to the installation or application involving the STO.

<span id="page-6"></span>

#### Commissioning test

There are 2 types of commissioning tests based on whether the STO parameter is configured for manual restart (M) or automatic restart (A). For more information on the STO parameter, see the application guide.

- If _Parameter 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , perform the steps marked with an "M".

- If _Parameter 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , perform the steps marked with an "A".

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

[For power loss data including part load losses, see https://energy.mydrive.danfoss.com](https://energy.mydrive.danfoss.com)

<span id="page-7"></span>
