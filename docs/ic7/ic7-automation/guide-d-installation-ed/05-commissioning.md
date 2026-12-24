# 5 Commissioning

## 5.1 Commissioning the Enclosed Drive

Follow these instructions to commission the enclosed drive.

Read the safety instructions in the Safety Guide and obey them.

1. Make sure that the motor is installed correctly.

2. Make sure that the motor is not connected to mains.

3. Make sure that the drive and the motor are grounded.

4. Make sure to select the mains cable and the motor cable correctly.

For information on cable selections, see 6.2.1 <u>List of Cable Size Information.</u>

5. Make sure that drive is protected with external fuses on the supply side.

6. Make sure that the control cables are as far as possible from the power cables.

7. Make sure that the shields of the shielded cables are connected to a grounding terminal that is identified with the grounding symbol.

8. Check the tightening torques of all the terminals.

9. Make sure that the cables do not touch the electrical components of the drive.

10. Make sure that the common input +24 V is connected to an external power source and the ground of the digital input is connected to the ground of the control terminal.

11. Check the quantity of cooling air.

12. Make sure that there is no condensation on the surfaces of the drive.

13. Make sure that there are no unwanted objects in the installation space.

14. Before connecting the drive to mains, check the installation and the condition of all the fuses and other protective devices.

For information on fuse selections, see <u>6.3.1 Fuse Size Tables.</u>

15. Check that all Start/Stop switches connected to the I/O terminals are in the Stop position.

16. Perform the cable and motor insulation checks.

17. For information on setting the parameters, see the relevant application guide.

## 5.2 Preparing for a PC Connection

Use these instructions to connect the drive or several drives to a PC with an RJ45 cable.

1. Connect the RJ45 cable to the PC.

To connect several drives at the same time, use an Ethernet switch between the PC and the control unit.

<span id="page-51"></span>

- 1

- 1 Ethernet switch

**Figure 56: Connecting the Drive to a PC**

2. Connect the cable coming from the PC or from the Ethernet switch to the RJ45 terminal on the door of the control compartment.

   - In enclosed drives with 2 control units (for example, AFE and INU), the Ethernet connection is by default to the INU control unit.

   - To connect to the AFE control unit, open the door of the control compartment, locate the AFE control unit, and connect the PC to Ethernet terminal X0.

3. See the application guide for information on the next steps.

## 5.3 Pre-charging the Drive

**NOTICE**

Before starting the drive, the drive must be pre-charged.

1. Check that the pre-charging fuse switch (-QB6) is closed. It is located inside the cabinet.

2. Select automatic or manual pre-charging with the switch -SF12.

3. Enable mains with the switch -SF11.

4. Connect the power supply.

5. For frames 2 x AE10 + 2 x IE10 and smaller, close the drive main switch -QB0.

   -  In the automatic mode, the drive starts pre-charging immediately when the power is connected.

6. In the manual mode, start the pre-charging by pushing the Run button on the AFE control panel or by giving a start command from remote PLC or fieldbus.

   -  When the pre-charging is complete, the drive automatically closes the main contactor or circuit breaker.

<span id="page-52"></span>

## 5.4 Measuring the Insulation Resistance

### 5.4.1 Measuring the Insulation Resistance of the Motor Cable

Use these instructions to check the insulation of the motor cable.

The drive is already measured at the factory.

1. Disconnect the motor cable from the terminals U, V, and W, and from the motor.

2. Measure the insulation resistance of the motor cable between phase conductors 1 and 2, between phase conductors 1 and 3, and between phase conductors 2 and 3.

3. Measure the insulation resistance between each phase conductor and the grounding conductor.

4. The insulation resistance must be >1 MΩ at the ambient temperature of 20 °C (68 °F).

### 5.4.2 Measuring the Insulation Resistance of the Mains Cable

Use these instructions to check the insulation of the mains cable.

The drive is already measured at the factory.

1. Disconnect the mains cable from the terminals L1, L2, and L3, and from mains.

2. Measure the insulation resistance of the mains cable between phase conductors 1 and 2, between phase conductors 1 and 3, and between phase conductors 2 and 3.

3. Measure the insulation resistance between each phase conductor and the grounding conductor.

4. The insulation resistance must be >1 MΩ at the ambient temperature of 20 °C (68 °F).

### 5.4.3 Measuring the Insulation Resistance of the Motor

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

<span id="page-53"></span>
