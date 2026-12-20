# 8 Commissioning

## 8.1 Commissioning Safety

When commissioning or recommissioning the system, observe the following:

- Secure the site in accordance with regulations, for example, barriers or warning signs. Only qualified personnel can commission or recommission the system.

- Check the documentation of the machine control system for detailed information and specifications.

- Make sure that no personal injury or material damage can occur during the commissioning or recommissioning, even if the plant or machine moves unintentionally.

- Before starting the commissioning, read all safety guidelines and precautions in the drive-specific documentation.

- Observe applicable laws and legislation when running a system without safety or with reduced safety.

- Be aware that the commissioning report focuses on iC7 functional safety and is not necessarily sufficient for the testing and documenting of all safety functions in the system or machine.

## 8.2 Commissioning Test

Before conducting the commissioning test, identify which functional safety option is installed, for example, +BEF1 or +BEF2. Perform the appropriate commissioning test based on this identified option. This process ensures that the test effectively validates the specific safety functions configured in the drive system.

The commissioning test for systems with safety functions is focused on validating the functionality of safety functions configured in the drive system. The test objective is to verify proper configuration of the defined safety functions and to examine the response of specific monitoring functions to the explicit inputs of values outside tolerance limits. The tests must cover all drive-specific safety functions running in the final setup.

A commissioning test is required:

- After the configuration of each machine.

- After any changes to the drive safety configuration.

- After changes to the machine (as per applicable standards and regulations).

- After the exchange of the complete drive, or any safety-related hardware or software.

During and after the commissioning:

- Document each individual step of the test.

- Note the checksum of the drive safety configuration in records.

- Do not release the system unless the system has successfully passed all individual steps of the test.

- Restart the drive and check that the motor runs normally.

**NOTICE**

##### COMMISSIONING TEST

After installing the safety functions, perform a commissioning test.

A successful commissioning test is required after the initial installation, and after each change to the installation or application involving functional safety.

If the commissioning test fails, safe operation cannot be guaranteed.

<span id="page-39"></span>

## 8.3 Commissioning Checklist

The system integrator/machine manufacturer must perform a commissioning test of the iC7 safety functions to verify and document the correctness of the safety configuration. The system integrator/machine manufacturer hereby proves to have tested the effectiveness and the completeness of the safety functions used. The commissioning tests must be performed based on the risk analysis. All applicable standards and regulations must be adhered to.

Before the commissioning test:

- Check that the machine is properly wired.

- All safety equipment, such as protective door monitoring devices, light barriers, or emergency stop switches are connected and ready for operation.

- All motor parameters and command parameters are correctly set on the drive.

**Table 19: Commissioning Checklist for System Modules**

|**Check type**|**Task**|**Approved**|
|---|---|---|
|Mechanical installation|Check that the units have been installed according to the documentation<br>included in the shipment.|☐|
||Check that the operating conditions are within the allowed range.|☐|
||Check that the packaging materials and tools have been removed from the<br>installation area.|☐|
|Electrical installation|Check that the appropriate supply (input power) fuses are installed.|☐|
||24 V DC power supply is properly connected and secured with strain relief,<br>and the polarity of the supply voltage connection is correct.|☐|
||I/O wiring is appropriately clamped, marked, tightened, and protected.|☐|
|Functional safety commissioning|Check that the system is in an operational state when the safety function is<br>required.|☐|
||Make sure that the acknowledgment method has been configured appro-<br>priately for the application (for example, manual or automatic acknowledg-<br>ment).|☐|
||Activate the safety function by requesting it.|☐|
||Verify that the system functions as desired.|☐|

## 8.4 Commissioning Test for Safety Function STO

**Table 20: Commissioning Test for STO**

|**Test pro**|**cedure**|**Approved**|
|---|---|---|
|1|Power on the INU.|☐|
|2|Make sure that the other STO function parameters are configured correctly.|☐|
|3|Check that no safety faults are present.|☐|
|4|Make sure that the motor runs and stops freely.|☐|
|5|Remove the 24 V DC voltage supply to STO input terminals using the safety device while the system mod-<br>ule drives the motor (that is, the mains supply is not interrupted).|☐|
|6|Make sure that the drive STO is activated immediately after the STO request.|☐|
|7|If STO feedback is used, check the state of the STO feedback to verify that STO is activated. See Figure<br>5<br>.|☐|

<span id="page-40"></span>

**Table 20: Commissioning Test for STO -** (continued)

|**Test pro**|**cedure**|**Approved**|
|---|---|---|
|8|Verify that the motor coasts.<br>It may take a long time for the motor to stop.|☐|
|9|If a control panel is mounted, check ifSTO activatedis shown on the control panel.|☐|
||If the control panel is not mounted, check ifSTO activatedis listed in the event log.||
|10|Reapply 24 V DC to STO inputs.|☐|
|11|**If the fault is configured to direct restart**: By deactivating the fault, the motor becomes operational and<br>runs within the original speed range.<br>**If automatic acknowledgment is not used**: Set an acknowledgment (for example, with an acknowledg-<br>ment button).|☐|
||The acknowledgment is configured in the safety parameters.||
|12|Check that there are no unwanted errors in the drive.|☐|
|13|Ensure that the motor becomes operational and runs within the original speed range.|☐|

## 8.5 Commissioning Test for Safety Function Safe Stop 1 Time-controlled (SS1-t)

**Table 21: Commissioning Test for STO Applications using Safe Stop 1 Time-controlled (SS1-t)**

|**Test pro**|**cedure**|**Approved**|
|---|---|---|
|1|Power on the INU.|☐|
|2|Make sure that the SS1-t function parameters are configured correctly.|☐|
|3|Check that no safety faults are present.||
|4|Make sure that the motor runs and stops freely.|☐|
|5|Request the SS1-t function by de-energizing the inputs assigned to it.|☐|
|6|Verify that the motor ramps down according to the configured maximum time.<br>The configured time is also shown in the commissioning report.|☐|
|7|If a control panel is mounted, check ifSTO activatedis shown on the control panel.|☐|
||If the control panel is not mounted, check ifSTO activatedis listed in the event log.||
|8|If STO feedback is used, check the state of the STO feedback to verify that STO is activated. See Figure<br>5<br>.|☐|
|9|Energize the inputs that are assigned to the STO function, or deactivate the STO request via fieldbus.|☐|
|10|**If the fault is configured to direct restart**: By deactivating the fault the motor becomes operational and<br>runs within the original speed range.<br>**If automatic acknowledgment is not used**: Set an acknowledgment (for example, with an acknowledg-<br>ment button).<br>The acknowledgment is configured in safety parameters.|☐|
|11|Ensure that the motor becomes operational and runs within the original speed range.|☐|

## 8.6 Validating and Generating a Commissioning Report

A commissioning report can be generated using MyDrive® Insight. The commissioning report describes the values set for the safetyrelated parameters in the drive.

1. In MyDrive® Insight, go to _Device_ > _Setup & Service_ > _Functional safety_ > _Validate report_ .

2. Go to _Device_ > _Setup & Service_ > _Functional safety_ > _Commissioning Report_ to see the commissioning report.

<span id="page-41"></span>

- Ü After commissioning all safety functions, click the download icon on the upper right corner to download the report as a PDF file. It is recommended to save a copy of the commissioning report to an external location.

3. Store the acceptance test reports in the logbook of the machine.

The report must include:

   - ¢ A description of the safety application.

   - ¢ A description and revisions of safety components that are used in the safety application.

   - ¢ A list of all safety functions that are used in the safety application.

   - ¢ A list of all safety-related parameters and their values. Listing parameters and values not related to safety is also recommended.

   - ¢ Documentation of startup activities, with references to failure reports and resolution of the failures.

   - ¢ The test results for each safety function, all safety parameter values including the CRC value of the safety configuration, dates of the tests, and confirmation by the test personnel.

4. Validate the commissioning report.

   - a. Check that the hardware and configuration information is correct and that the software versions of safety-related components and subsystems are correct.

   - b. Check that the information of the commissioned module matches the information in the commissioning plan and commissioning report.

IMPORTANT: After each change or maintenance to the system, new acceptance test reports must be stored in the logbook of the machine.

<span id="page-42"></span>
