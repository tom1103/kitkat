# 9 Operation and Maintenance

## 9.1 Overview of Functional Tests

Safety functions in the drive do not require scheduled proof testing. Depending on the configuration of the safety inputs, periodic testing might be required to ensure that the drive complies with relevant standards.

IMPORTANT: Safety input circuitry only diagnoses discrepancies between redundant inputs. Therefore, any proof testing or diagnostics for input safety input cabling must be considered. Refer to application-specific standards and requirements for scheduled functional and proof testing.

**NOTICE**

##### SWITCHING S.INA- OR S.INB- SIGNALS

When switching S.INA- or S.INB- signal, it is essential to conduct periodic tests to ensure compliance with EN IEC 61800-5-2. This practice is crucial to prevent the accumulation of potential sleeping faults within the safety input.

- To maintain the integrity of the safety system, periodic testing of the safety inputs, by requesting it, is required:

   - It is required for PL e or SIL 3 to conduct a functional test every 3 months to detect any failure or malfunction of the safety input.

   - It is required for PL d or SIL 2 to conduct a functional test every 12 months to detect any failure or malfunction of the safety input.

- Perform the tests by following the commissioning test sequence. For instructions, see <u>8.4 Commissioning Test for Safety Function STO and 8.5 Commissioning Test for Safety Function Safe Stop 1 Time-controlled (SS1-t). Refer to 10.4 Event List to</u> resolve any faults or warnings that occur during testing.

- If the S.INA- or S.INB- signals are always connected to the GND potential and are not switched, this periodic testing is not required by the drive.

The drive safety system mission time is 20 years. After 20 years, the whole unit must be replaced.

**WARNING**

COMPONENT FAILURE IN FUNCTIONS RELATED TO SAFETY

If a component failure occurs in functions related to safety, the drive must be replaced by authorized personnel.

l It is not allowed to modify or repair the safety circuitry in any way.

## 9.2 Diagnostics

The iC7 drives include many diagnostic functions to ensure the integrity of safety functions. Diagnostics are, for example, temperature monitoring, internal voltage monitoring, and safety function monitoring. The drive issues functional safety-related fault codes if any are present. For safety-related fault codes, see 10.4 <u>Event List.</u>

The Diagnostic Test Interval (DTI) depends on the safety function and the diagnostic function. The maximum DTI and Fault Reaction Time (FRT) for each safety function are listed in <u>11.1 Functional Safety Standards and Performance.</u>

If functional safety-related diagnostics detects a failure, the relevant safety functions are always set to a safe state.

Multiple undetected hardware failures may lead to a mode where an external STO request does not lead to the de-energizing of the motor. The PFH/PFD values stated in 11.2.2 <u>PFH and PFD Data for Air-cooled System Modules and Enclosed Drives and 11.2.3 PFH and PFD Data for Liquid-cooled System Modules</u> reflect the probability of this fault. Any other STO-related, internal failures lead directly to an unrequested activation of the STO function, or affect only 1 of the 2 redundant STO channels.

<span id="page-43"></span>

## 9.3 Installation and Maintenance in High Altitudes

If the drive is used in high altitudes, take additional measures to ensure the integrity of the safety system. Since the safety system includes controllers which are affected by cosmic radiation, it must be taken into account that the cosmic ray flux is higher in high altitudes. The higher the flux of cosmic rays is, the higher is the risk of Soft Error Rate (SER) affected to the controllers.

To mitigate this issue, update the safety system controller software at certain intervals depending on the altitude of the installation. The software update rewrites the Read Only Memory (ROM) of the safety system. Random Access Memory (RAM) is reinitialized every time the drive boots up. These actions reset any undetected failures in the memory which might be caused by cosmic rays.

Because SER affects the PFD and PFH values of the drive, the performance of the safety system is affected by high altitude. PFD and PFH values are given for different altitudes and the given values assume that the safety system software is updated according to <u>11.2.2 PFH and PFD Data for Air-cooled System Modules and Enclosed Drives</u> and 11.2.3 <u>PFH and PFD Data for Liquid-cooled System Modules</u> and that all maintenance procedures are followed accordingly.

## 9.4 Drive and Component Replacement

If an internal fault leads to a permanent defect, the drive or its components must be replaced. The safety-related components of the system modules are not repairable.

Only Danfoss authorized, qualified personnel are allowed to replace functional safety-related components. The replaceable components related to functional safety are the modular control unit and the power unit, as described in chapter 3.2 <u>Functional Safety System Description.</u>

Before installation, verify that the replacement power unit or control unit includes functional safety capability. Power units and control units with functional safety capability have a **Functional Safety** marking on the replacement module sticker. See <u>Figure 15</u> for an example of the **Functional Safety** markings.

![](_img/p0043-09.png){width=189px}

![](_img/p0043-10.png){width=188px}

**Figure 15: Example of Functional Safety Markings on Control Unit and Power Unit Stickers**

After replacement, both the drive and its safety functions must be commissioned. Refer to the product-specific guides for detailed commissioning instructions, and follow the procedures described in 8 Commissioning.

The defective drive or component with functional safety capability must be disposed of in accordance with disposal guidelines. For details on disposal, see _Recommended Disposal_ in the product-specific design guide.

IMPORTANT: It is strictly prohibited to repair or repurpose a disposed drive with functional safety-related components or any of the disposed functional safety-related components.

<span id="page-44"></span>
