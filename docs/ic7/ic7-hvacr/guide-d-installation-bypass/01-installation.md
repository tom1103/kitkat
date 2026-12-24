# 1 Installation

## 1.1 Safety and Installation Awareness

An installation guide and a safety guide are provided with the drive. Before installing the drive, read all safety guidelines and precautions in the safety guide (BH319740379644). For details on cybersecurity, see _Security Features_ in the _iC7 Series HVACR Application Guide_ (AB493837940842). More documentation – including a design guide and fieldbus operating guide – can be accessed by scanning the QR code on the front cover.

## 1.2 Required Tools

- Lifting aid

- Measuring tape

- Wrench with extensions and various sockets

- Torx and slotted screwdrivers (T20, T25, SL1, and PZ1)

- Wire crimper

- Sheet metal punch and/or pliers for cable entry plate

## 1.3 Verifying the Shipment and the Contents

Make sure that the items supplied and the information on the product label correspond to the order confirmation. The product label is placed on the left side of the exterior. Use a Data Matrix ECC 200 compatible barcode reader to obtain the model code, code number, serial number, and manufacture date from the 2D code on the product label.

![](_img/p0003-14.png){width=682px}

**Figure 1: Example of a Product Label**

<span id="page-4"></span>

- 1 Model code (2D code shows the full model code)

- 3 Power rating 5 Frame/control board designations 7 2D code containing the full model code

- 2 Code number, serial number, manufacture date (YYWW)

- 4 Input and output voltage, frequency, and current

- 6 Fusible disconnect/circuit breaker option code 8 2D code that links to product documentation, certifications, accessories, and spare parts. This code is also located inside the enclosure on the lower left side.

## 1.4 Installing the Bypass

The installation location is important. Full output current is available when the following installation conditions are met. For temperatures and altitudes outside this range, consult the _Derating_ section in the design guide.

- Maximum surrounding air temperature: 40<sup>º</sup> C (104<sup>º</sup> F).

- Minimum surrounding air temperature: -25<sup>º</sup> C (-13<sup>º</sup> F).

l

- Altitude < 1000 m (3280 ft) above sea level.

1. Identify the frame, control board, and whether the bypass drive comes with a fusible disconnect (+AJFD) or circuit breaker (+AJCB) option. See **<u>Figure</u>** <u>1.</u>

2. Ensure that the UL Type 1, non-condensing operating environment and electrical installation meet the following standards:

   - a. Indoor unconditioned/pollution degree 2.

   - b. Overvoltage category 3.

3. Review the wiring diagram based on the control board. See step 1 in the _Illustrations_ section.

All wiring must comply with local and national regulations regarding cross-section and ambient temperature requirements. Loose connections can cause equipment faults or reduced performance. Tighten the terminals according to the proper torque value according to step 7 in the _Illustrations_ section.

4. Review the fuse specifications. See step 2 in the _Illustrations_ section.

The bypass panel drive with fused disconnect is suitable for use on a circuit capable of delivering up to 100 kA short-circuit current rating (SCCR) at the respective drive voltage rating. For the circuit breaker, there are 25 kA and 100 kA options.

5. Review the power cable specifications. See step 3 in the _Illustrations_ section.

Use copper wire with a minimum 75<sup>º</sup> C (167<sup>º</sup> F) rating.

6. Install the bypass panel drive following the numbered steps in the Illustrations section. Certain illustrations/steps pertain to specific frame designations and are marked as such.

   - a. Mount the bypass panel drive on or against a solid, non-combustible surface such as concrete or metal frame. See step 4 in the _Illustrations_ section. Ensure proper cooling by providing minimum clearance (C) above and below the drive.

   - b. Depending on the number of conduits required, remove the knockouts from the conduit plate and/or the lower sides of the enclosure. See step 5 in the _Illustrations_ section.

The arrows in the illustration indicate the knockouts that can be used for running the conduit. There are 2 knockouts on each side of the enclosure and 6 in the conduit plate.

- c. Install the motor, mains, and ground cables as shown in step 6 in the _Illustrations_ section.

The illustrated step 6.2 shows the common-mode core option (+MAC3). If the option is not present, ignore step 6.2.

<span id="page-5"></span>

- d. If the common-mode core was removed, reinstall it. Torque the 3 fasteners to 1.4 Nm (12 in-lbs). See step 6.2 in the _Illustrations_ section.

   - e. Install the control wiring. See step 7 in the _Illustrations_ section.

      - Illustrations are meant to show the physical installation of wires. See the application guide and fieldbus operating guide for specific system requirements.

   - f. Route the control cables toward the left side of the bypass panel drive. Secure the control cables to the attachment points using zip ties as shown in step 8 in the _Illustrations_ section.

7. Securely fasten the bypass cover. Torque the 3 fasteners to 2.8 Nm (25 in-lbs).

8. Perform initial drive and motor setup. Consult the _iC7-HVACR Application Guide_ ).

9. Configure the fieldbus. Consult the appropriate iC7 fieldbus operating guide.

## 1.5 Power Losses and Efficiency

For power loss data including part load losses, see <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-6"></span>
