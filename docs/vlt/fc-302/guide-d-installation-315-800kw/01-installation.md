# 1 Installation

## 1.1 Safety and Installation Awareness

Before starting installation, read all safety guidelines and precautions in this installation guide. Additional documentation such as the product-specific operating guide, design guide, and programming guide, as well as the functional safety guides can be accessed by scanning the QR code on the front cover. PC tools and MyDrive® Energy's Efficiency Calculator can be downloaded at <u>[www.danfoss.com.](https://www.danfoss.com)</u>

## 1.2 Safety Overview

To install the product safely:

- Check that the content of the delivery is correct and complete.

- Never install or start up damaged units. If there are signs of damage, immediately contact the shipping company to file a complaint.

- Follow the instructions in this guide and the specific product guides.

- Make sure that all personnel working on or with the product have read and understood this guide and any additional product guides. Contact Danfoss if the given information is unclear, or information is missing.

## 1.3 Target Group and Necessary Qualifications

Correct and reliable transport, storage, installation, operation, and maintenance are required for the trouble-free and safe operation of the products. Only qualified personnel are allowed to perform all related activities for these tasks. Qualified personnel are defined as properly trained staff, who are familiar with and authorized to install, commission, and maintain the equipment/systems and circuits in accordance with pertinent laws and regulations. Also, the qualified personnel must be familiar with the instructions and safety measures described in this guide and other relevant guides. Non-qualified electricians are not allowed to perform any electrical installation or troubleshooting activities.

Specialized training is required for repair. Only Danfoss authorized, qualified personnel are allowed to repair this equipment.

## 1.4 Safety Symbols

The following symbols are used in this guide:

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

Indicates information considered important, but not hazard-related (for example, messages relating to property damage).

<span id="page-4"></span>

## 1.5 Safety Precautions

**WARNING**

#### LACK OF SAFETY AWARENESS

Before starting installation, read all safety guidelines and precautions in this installation guide. Additional documentation such as the product-specific operating guide, design guide, and programming guide, as well as the functional safety guides can be accessed by scanning the QR code on the front cover. PC tools and MyDrive® Energy can be downloaded at www.danfoss.com.

This guide gives important information on preventing injury and damage to the equipment or the system. Ignoring this information can lead to death, serious injury, or severe damage to the equipment.

l Make sure to fully understand the dangers and safety measures present in the application.

l Before performing any electrical work on the drive, lock out and tag out all power sources to the drive.

**WARNING**

#### LIFTING HEAVY LOAD

The drive can be heavy. Lifting heavy objects incorrectly can result in death, injury, or property damage.

- Follow local safety regulations on lifting.

- Check the weight of the drive. The weight is provided on the outside of the shipping box.

- If lifting equipment is used, ensure that it is in proper working condition and can safely lift the weight of the drive.

- Test lift the drive to verify the proper center of gravity. Reposition the lifting point if not level.

**WARNING**

#### HAZARDOUS VOLTAGE

Drives contain hazardous voltage when connected to AC or DC supply. Failure to perform installation, startup, and maintenance by qualified personnel can result in death or serious injury.

l Only qualified personnel must perform installation, startup, and maintenance.

**WARNING**

#### DISCHARGE TIME

The drive contains DC-link capacitors, which can remain charged even when the drive is not powered. High voltage can be present even when the warning indicator lights are off. Failure to wait the specified time after power has been removed before performing service or repair work can result in death or serious injury.

- Stop the motor

- Disconnect all power sources, including permanent magnet type motors.

- Wait for capacitors to discharge fully. The discharge time is specified on the drive.

- Verify full discharge by measuring the input AC and DC bus voltage levels.

<span id="page-5"></span>

**WARNING**

#### UNINTENDED START

When the drive is connected to the AC mains or connected on the DC terminals, the motor may start at any time, causing risk of death, serious injury, and equipment or property damage.

- Stop the drive and motor before configuring parameters.

- Make sure that the drive cannot be started by an external switch, a fieldbus command, an input reference signal from the control panel, or after a cleared fault condition.

- Disconnect the drive from the mains whenever safety considerations make it necessary to avoid unintended motor start.

- Check that the drive, motor, and any driven equipment are in operational readiness.

**WARNING**

#### ELECTRICAL SHOCK AND FIRE HAZARD

The drive can cause a DC current in the ground conductor on a floating/ungrounded power grid when 1 phase becomes grounded. Failure to use a Type B residual-current device (RCD) can result in an electrical shock or fire.

l Use a Type B residual-current device (RCD) on the supply side.

**WARNING**

#### INDUCED VOLTAGE

Induced voltage from output motor cables that run together or near other power cables can charge the equipment capacitors, even with the main power turned off and locked out. Failure to run the output motor cables separately, or to use shielded cables, could result in death or serious injury.

- Install output motor cables in separate conduits or use shielded cables.

- Simultaneously lock out/tag out all the drives.

<span id="page-6"></span>

**WARNING**

#### ELECTRICAL SHOCK HAZARD

Due to the stray capacitance of the shielded motor cable, the leakage currents exceed 3.5 mA. Failure to properly ground the drive can result in death or serious injury.

- Ensure that minimum size of the ground conductor complies with the local safety regulations for high touch current equipment.

- Use a reinforced ground conductor according to IEC 60364-5-54 cl. 543.7 or local safety regulations for equipment with leakage current >3.5 mA.

- For reinforced grounding:

Use a ground conductor with a cross-section of at least 10 mm<sup>2</sup> (8 AWG) Cu or 16 mm<sup>2</sup> (6 AWG) Al, or an extra ground conductor of the same cross-sectional area as the original ground conductor as specified by IEC 60364-5-54, with a minimum cross-sectional area of 2.5 mm<sup>2</sup> (14 AWG) mechanically protected or 4 mm<sup>2</sup> (12 AWG) not mechanically protected.

Use a ground conductor inside an enclosure or otherwise protected throughout its length against mechanical damage.

Use a ground conductor that is part of a multi-conductor power cable with a minimum PE conductor cross-section of 2.5 mm<sup>2</sup> (14 AWG) that is permanently connected or plugged in by an industrial connector. The multi-conductor power cable must be installed with an appropriate strain relief.

**WARNING**

#### INTERNAL FAILURE HAZARD

An internal failure in the drive can result in serious injury when the drive is not properly closed.

l Ensure that all safety covers are in place and securely fastened before applying power.

**CAUTION**

#### THERMISTOR INSULATION

Risk of personal injury or equipment damage.

l To meet the PELV insulation requirements, use only thermistors with reinforced or double insulation.

**NOTICE**

#### GROUNDED DELTA

The drive is not designed to operate on a grounded delta-leg mains network.

**NOTICE**

#### EXCESSIVE HEAT AND PROPERTY DAMAGE

Overcurrent can generate excessive heat within the drive. Failure to provide overcurrent protection can result in risk of fire and property damage.

- Use additional protective devices such as fusing, motor overloads, or a motor circuit protector (MCP) between the drive and the motor for applications with multiple motors.

- Protective devices are required to provide short-circuit and overcurrent protection. If fuses and circuit breakers are not factory-supplied, the installer must provide them. See the design guide for more information.

<span id="page-7"></span>

**NOTICE**

#### MOTOR DAMAGE

Protection against motor overload is not active by default. Failure to set the ETR function means that motor overload protection is not provided and motor damage can occur if the motor overheats.

l To provide class 20 motor overload protection, enable the ETR function. See the programming guide for more information.

## 1.6 Required Tools

- Lifting aid

- Tape measure

- Drill with assorted bits

- Screwdrivers (Torx, Phillips, slotted)

- Wrench with 7–17 mm sockets

- Socket extensions

- Sheet metal punch and/or pliers

- Wire crimper

## 1.7 Verifying the Shipment and Its Contents

Verify that the items supplied and the information on the product label match the order. The product label is on the exterior of the drive. Use a Data Matrix ECC 200 compatible barcode reader to obtain the model code, code number, serial number, and manufacture date from the 2D code on the product label.

![](_img/p0007-18.png){width=568px}

- 1 Type code 2 Part number and serial number 3 Power rating 4 Input/output voltage, frequency, and current 5 Enclosure protection rating 6 Enclosure size 7 2D code 8 Product label with discharge time

Figure **1: Example of a Product Label**

<span id="page-8"></span>

## 1.8 EMC-compliant Installation

For more information, refer to the operating or design guide.

- Use shielded cables for motor output (unshielded cables in metal conduit are acceptable), brake, DC, and control wiring.

- Ensure that motor, brake, and DC cables are as short as possible to reduce the interference level from the entire system. Provide a minimum space of 200 mm (7.9 in) between mains input, motor cables, and control cables.

- Utilize proper EMC bonding clamps to ensure good electrical contact from the mounting plate through the mounting screws to the metal frame of the enclosure.

- If the shield connection points have a voltage potential difference, connect a low-impedance equalizing wire parallel to the shielded cable.

- When using relays, control cables, a signal interface, fieldbus, or brake, connect the shield to the enclosure at both ends. If ground path has high impedance, is noisy, or is carrying current, break the shield connection on 1 end to avoid ground current loops.

## 1.9 Installing the Drive

**WARNING**

#### SHOCK HAZARD

Touching an uncovered motor, mains, or DC connection plug or terminal can result in death or serious injury.

- All plugs and terminal protection covers for the motor, mains, and DC connections must be installed within the IP20 enclosure to provide an IP20 protection rating. If plug and terminal covers are not installed, the protection rating is considered IP00.

The installation location is important.

Full output current is available when the following installation conditions are met. For temperatures and altitudes outside this range, consult the _Derating_ sections in the product-specific design guide.

- Maximum ambient temperature: 45<sup>º</sup> C (113<sup>º</sup> F) average over 24 hours and 50<sup>º</sup> C (122<sup>º</sup> F) for 1 hour.

- Minimum ambient temperature: 0<sup>º</sup> C (32<sup>º</sup> F).

- Altitude < 1000 m (3280 ft) above sea level.

   1. Identify the enclosure size (E1h, E2h, E3h, E4h). See <u>Figure 1.</u>

   2. Identify any options that need extra wiring and setup by using the type code. See step 1 in the _Illustrations_ section.

Scanning the QR code on the cover opens the documentation search page. Use the option number to search for related documentation. For example, use MCA 120 to search for VLT® PROFINET MCA 120 documentation.

3. Make sure that the operating environment and electrical installation meet the following standards.

   - a. Indoor unconditioned/pollution degree 2.

   - b. Overvoltage category 3.

   - c. Relative humidity: 5%–95% (IEC 721-3-3; Class 3K3 (non-condensing) during operation).

   - d. IP20/UL Open Type frames are designed for installation in enclosed cabinets.

4. Review the wiring diagram. See step 2 in the _Illustrations_ section.

All wiring must comply with local and national regulations regarding cross-section and ambient temperature requirements. Loose connections can cause equipment faults or reduced performance. Tighten the terminals according to the proper torque value shown in step 9 in the _Illustrations_ section.

<span id="page-9"></span>

5. Review the fuse, mains switch, and mains circuit breaker specifications. See step 3 in the _Illustrations_ section.

The drive can be suitable for use on a circuit capable of delivering up to 100 kA short-circuit current rating (SCCR) at 480/600 V. For circuit breaker and switch SCCR ratings, see the product-specific design guide.

6. Review the power cable specifications. For maximum power cable size and quantity, see step 4 in the _Illustrations_ section.

Cabling and hardware is not included. Use copper wire with a minimum 70<sup>º</sup> C (158<sup>º</sup> F) rating. For aluminum wire, see the product-specific design guide.

7. Install the drive following the numbered steps in the _Illustrations_ section. Certain illustrations/steps pertain to specific enclosure sizes and are marked as such.

   - a. Attach accessory bag components to the drive. See step 5 in the _Illustrations_ section.

For E3h and E4h drives, certain steps apply only to drives that have the RFI option.

- b. Mount the drive on or against a solid, non-combustible mounting surface such as concrete or metal. Ensure proper cooling by providing minimum clearance above and below the drive. See step 6 in the _Illustrations_ section.

E1h and E2h are floor mounted, and E3h–E4h are wall mounted.

   - c. Create cable openings in the cable entry plate. See step 7 in the _Illustrations_ section.

   - d. Install the motor, mains, and ground wiring. See step 8 in the _Illustrations_ section.

   - e. Install the control wiring. See step 9 in the _Illustrations_ section.

   - f. Route the control cables. See step 10 in the _Illustrations_ section.

8. Securely fasten the cover to the drive.

9. Perform initial drive and motor setup. Consult the product-specific programming guide.

Functional safety options require extra wiring and parameter configuration. See the specific functional safety operating guide, such as the _Safe Torque Off Operating Guide_ , for more information on installing the safety option.

## 1.10 Fire/Emergency Mode

When running in fire/emergency mode, the drive can be programmed to sacrifice itself so the applications (for example, ventilation or water pumps) continue to operate as long as possible.

Before activating the fire/emergency mode, ensure that all relevant parameters for the motor and application are configured correctly. Danfoss recommends running the application from minimum to maximum speed and then bringing the application to a complete stop to verify that it functions correctly without triggering any warnings or alarms on the local control panel. Failure to complete this step before enabling the fire/emergency mode can result in loss of warranty. For more instructions on configuring the fire/emergency mode, see parameter group 24-** Application Functions 2 in the product-specific programming guide, or contact the local Danfoss office.

## 1.11 Power Losses and Efficiency

[For power loss data including part load losses, see https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)

<span id="page-10"></span>
