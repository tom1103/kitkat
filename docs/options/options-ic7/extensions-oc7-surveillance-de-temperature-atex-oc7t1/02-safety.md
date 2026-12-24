# 2 Safety

## 2.1 Safety Symbols

The following symbols are used in Danfoss documentation and products.

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

|Indicates information considered important, but not hazard-related (for example, messages relating to property damage).|
|---|
|ISO warning symbol for general warnings|
|ISO warning symbol for hot surfaces and burn hazard|
|ISO warning symbol for high voltage and electric shock|
|Symbol for indicating the required discharge time of the capacitors in the product|
|ISO action symbol for referring to the instructions|

## 2.2 Qualified Personnel

To allow trouble-free and safe operation of the unit, only qualified personnel with proven skills are allowed to transport, store, assemble, install, program, commission, maintain, and decommission this equipment.

Persons with proven skills:

- Are qualified electrical engineers or persons who have received training from qualified electrical engineers and are suitably experienced to operate devices, systems, plants, and machinery in accordance with pertinent laws and regulations.

- Are familiar with the basic regulations concerning health and safety/accident prevention.

- Have read and understood the safety guidelines given in all guides provided with the unit, especially the instructions given in the operating guide of the unit.

- Have good knowledge of the generic and specialist standards applicable to the specific application.

<span id="page-13"></span>

## 2.3 Responsibilities of Users of Safety-related Power Drive Systems PDS (SR)

Users of safety-related Power Drive Systems (PDS (SR)) are responsible for:

- Carrying out a hazard and risk analysis of the application according to EN ISO 12100.

- Ensuring that the qualified personnel have experience with working in ATEX areas according to Directive 99/92/EC (also known as the ATEX Workplace Directive).

- Identifying the safety functions required, and allocating SIL or PLr to each of the functions.

- Identifying other subsystems and validating the signals and commands from those subsystems.

- Designing appropriate safety-related control systems (hardware, software, parameterization, and more).

## 2.4 Safety Precautions

**WARNING**

##### RISK OF EXPLOSION

Using the ATEX Temperature Monitor OC7T1 in areas with explosive gas and/or dust atmospheres may lead to death, personal injury, or property damage. To avoid the risk, adhere to the following:

- Always provide the ATEX Temperature Monitor option with a pressurized enclosure according to EN 60079-1 (Explosive atmospheres - Part 1: Equipment protection by flameproof enclosures "d").

- Observe national safety rules and regulations for the prevention of accidents, and the European Standard EN 60079-14 (Explosive atmospheres - Part 14: Electrical installations design, selection, and erection).

- Only qualified personnel is allowed to install, connect, and commission the ATEX Temperature Monitor option.

- Ensure that the motor thermal protection switches off the motor directly, via the Safe Torque Off (STO) function.

**WARNING**

##### RISK OF FIRE

Using the ATEX Temperature Monitor OC7T1 option in areas with combustible dust may lead to death, personal injury, or property damage. To avoid the risk, adhere to the following:

- Always provide the ATEX Temperature Monitor option with a dust-proof enclosure according to IEC 60529.

- Observe national safety rules and regulations for the prevention of accidents, and the European Standard EN 60079-14 (Explosive atmospheres - Part 14: Electrical installations, design, selection, and erection).

- Only qualified personnel is allowed to install, connect, and commission the ATEX Temperature Monitor option.

IMPORTANT: For more information on qualified personnel, see 2.2 <u>Qualified Personnel.</u>

<span id="page-14"></span>

**WARNING**

##### UNINTENDED START

When the drive is connected to AC mains, DC supply, or load sharing, the motor may start at any time, causing risk of death, serious injury, and equipment or property damage. The motor may start by activation of an external switch, a fieldbus command, an input reference signal from the control panel, via remote operation using MyDrive® Insight, after a cleared fault condition, or after the motor and motor thermistors have cooled down.

- Stop the drive before configuring parameters.

- Disconnect the drive from the mains whenever personal safety considerations make it necessary to avoid an unintended motor start.

- Check that the drive, motor, and any driven equipment are in operational readiness.

**WARNING**

##### LACK OF SAFETY AWARENESS

This guide provides important information on preventing injury and damage to the equipment or the system. Ignoring this information can lead to death, serious injury, or severe damage to the equipment.

l Make sure to fully understand the dangers and safety measures present in the application.

### 2.4.1 Protective Measures

It is recommended to install additional protective measures such as a safety holding brake if external forces influence the motor axis, for example, suspended loads.

<span id="page-15"></span>
