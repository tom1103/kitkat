# 5 Commissioning

## 5.1 Commissioning of the Drive

Follow these instructions to commission the drive.

Read the safety instructions in the Safety Guide and obey them.

1. Make sure that the motor is installed correctly.

2. Make sure that the motor is not connected to mains.

3. Make sure that the drive and the motor are grounded.

4. Make sure to select the mains cable and the motor cable correctly.

For information on cable selections, see 6.2.1 <u>General Cable Size Information.</u>

5. Make sure that the control cables are as far as possible from the power cables.

6. Make sure that the shields of the shielded cables are connected to a grounding terminal that is identified with the grounding symbol.

7. Check the tightening torques of all the terminals.

8. Make sure that the cables do not touch the electrical components of the drive.

9. Make sure that the common input +24 V is connected to an external power source and the ground of the digital input is connected to ground of the control terminal.

10. Make sure that there is no condensation on the surfaces of the drive.

11. Make sure that there are no unwanted objects in the installation space.

12. Before connecting the drive to mains, check the installation and the condition of all the fuses and other protective devices.

For information on fuse selections, see <u>6.3.1 List of Fuse Size Information.</u>

13. Perform the cable and motor insulation checks.

## 5.2 Recommissioning of the Drive

To recommission the drive, use these instructions. There can be a need for recommissioning the drive even during the 1st startup if the hardware configuration has changed. The need is indicated on the control panel or through MyDrive® Insight. Recommissioning is needed, for example, when an option board is changed, or the LCL filter in use is not the same as in the factory commissioning.

![](_img/p0048-22.png){width=682px}

**Figure 59: Service Voltage Terminals of the LCL Filter and the System Module (NFE, AFE, INU, GC)**

<span id="page-49"></span>

![](_img/p0049-01.png){width=682px}

**Figure 60: Previous Revision of the Service Voltage Terminals**

IMPORTANT: The terminals at the top of the system module have been updated. The older versions of the terminals are shown in <u>Figure 60. If performing the recommissioning of a module with the older terminals, connect the 24 V service</u> voltage to terminals X80 and X67.

1. Power up all system modules and LCL filters.

   - a. To power up the NFE, AFE, or GC module: Connect the 24 V service voltage to terminal X80.

   - b. To power up the inverter module, use **1** of the following methods:

Connect the 24 V service voltage to terminal X80.

or

Connect the DC-link voltage to the DC-link busbars of the power units.

- c. To power up the LCL filter, use **1** of the following methods:

Connect the 24 V service voltage to terminal X80.

- or

Connect the external DC-link voltage to the LCL fan supply terminal X121.

   - ¢ The supply must have ±5% voltage accuracy.

   - ¢ The supply current must be >2.5 A per power unit, depending on the configuration. This current is also enough for the control unit.

   - ¢ If there is more than 1 power unit connected to the same control unit, connect an external 24 V DC supply to all the power units.

2. Commission the drive from MyDrive® Insight or the control panel.

3. Disconnect the external 24 V DC supply from terminal X80 of the system modules and LCL filters.

## 5.3 Downloading the Software without the Mains Supply

Use these instructions to update the drive with new software without mains.

Before downloading the software, read all safety precautions in this guide and other guides available for this product.

IMPORTANT:

The terminals at the top of the system module have been updated. Both the versions of the terminals are shown in 5.2 <u>Recommissioning of the Drive. If downloading the software with the older terminals, connect the 24 V service voltage to</u> terminals X80 and X67.

1. Connect an external 24 V DC supply to terminals X80 at the top of the power unit.

   - a. The supply must have ±10% voltage accuracy.

<span id="page-50"></span>

- b. The supply current must be >2.5 A per power unit, depending on the configuration.

   - c. If there is more than 1 power unit connected to the same control unit, connect an external 24 V DC supply to all the power units.

2. Commission the drive from MyDrive® Insight.

3. Disconnect the external 24 V DC supply from terminals X80 of the power unit.

## 5.4 Measuring the Insulation Resistance of the Motor Cable

Use these instructions to check the insulation of the motor cable.

The drive is already measured at the factory.

1. Disconnect the motor cable from the terminals U, V, and W, and from the motor.

2. Measure the insulation resistance of the motor cable between phase conductors 1 and 2, between phase conductors 1 and 3, and between phase conductors 2 and 3.

3. Measure the insulation resistance between each phase conductor and the grounding conductor.

4. The insulation resistance must be >1 MΩ at the ambient temperature of 20 °C (68 °F).

## 5.5 Measuring the Insulation Resistance of the Mains Cable

Use these instructions to check the insulation of the mains cable.

The drive is already measured at the factory.

1. Disconnect the mains cable from the terminals L1, L2, and L3, and from mains.

2. Measure the insulation resistance of the mains cable between phase conductors 1 and 2, between phase conductors 1 and 3, and between phase conductors 2 and 3.

3. Measure the insulation resistance between each phase conductor and the grounding conductor.

4. The insulation resistance must be >1 MΩ at the ambient temperature of 20 °C (68 °F).

## 5.6 Measuring the Insulation Resistance of the Motor

Use these instructions to check the insulation of the motor.

The drive is already measured at the factory.

**NOTICE**

Obey the instructions of the motor manufacturer.

1. Disconnect the motor cable from the motor.

2. Open the bridging connections in the motor connection box.

3. Measure the insulation resistance of each motor winding. The voltage must be the same or higher than the motor nominal voltage, but at least 1000 V.

4. The insulation resistance must be >1 MΩ at the ambient temperature of 20 °C (68 °F).

5. Connect the motor cables to the motor.

6. Do the final insulation check on the drive side. Put all phases together and measure to the ground.

7. Connect the motor cables to the drive.

<span id="page-51"></span>

## 5.7 Preparing for a PC Connection

Use these instructions to connect the drive or several drives to a PC with an RJ45 cable.

1. Connect an RJ45 cable to the PC.

To connect several drives at the same time, use an Ethernet switch between the PC and the control unit.

![](_img/p0051-05.png){width=638px}

**Figure 61: Connecting the Drive to a PC**

   - 1 Ethernet switch

2. Connect the cable coming from the PC or from the Ethernet switch to the Ethernet port X0 on the control unit of the drive.

3. See the application guide for information on the next steps.

<span id="page-52"></span>
