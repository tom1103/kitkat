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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Check type</strong></th><th><strong>Task</strong></th><th><strong>Approved</strong></th></tr>
<tr><td rowspan="3">Mechanical installation</td><td>Check that the units have been installed according to the documentation included in the shipment.</td><td>☐</td></tr>
<tr><td>Check that the operating conditions are within the allowed range.</td><td>☐</td></tr>
<tr><td>Check that the packaging materials and tools have been removed from the installation area.</td><td>☐</td></tr>
<tr><td rowspan="3">Electrical installation</td><td>Check that the appropriate supply (input power) fuses are installed.</td><td>☐</td></tr>
<tr><td>24 V DC power supply is properly connected and secured with strain relief, and the polarity of the supply voltage connection is correct.</td><td>☐</td></tr>
<tr><td>I/O wiring is appropriately clamped, marked, tightened, and protected.</td><td>☐</td></tr>
<tr><td rowspan="4">Functional safety commissioning</td><td>Check that the system is in an operational state when the safety function is required.</td><td>☐</td></tr>
<tr><td>Make sure that the acknowledgment method has been configured appro-priately for the application (for example, manual or automatic acknowledg-ment).</td><td>☐</td></tr>
<tr><td>Activate the safety function by requesting it.</td><td>☐</td></tr>
<tr><td>Verify that the system functions as desired.</td><td>☐</td></tr>
</table>
</div>

## 8.4 Commissioning Test for Safety Function STO

**Table 20: Commissioning Test for STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Test procedure</strong></th><th><strong>Approved</strong></th></tr>
<tr><td>1</td><td>Power on the INU.</td><td>☐</td></tr>
<tr><td>2</td><td>Make sure that the other STO function parameters are configured correctly.</td><td>☐</td></tr>
<tr><td>3</td><td>Check that no safety faults are present.</td><td>☐</td></tr>
<tr><td>4</td><td>Make sure that the motor runs and stops freely.</td><td>☐</td></tr>
<tr><td>5</td><td>Remove the 24 V DC voltage supply to STO input terminals using the safety device while the system mod-ule drives the motor (that is, the mains supply is not interrupted).</td><td>☐</td></tr>
<tr><td>6</td><td>Make sure that the drive STO is activated immediately after the STO request.</td><td>☐</td></tr>
<tr><td>7</td><td>If STO feedback is used, check the state of the STO feedback to verify that STO is activated. See Figure 5.</td><td>☐</td></tr>
</table>
</div>

<span id="page-40"></span>

**Table 20: Commissioning Test for STO -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Test procedure</strong></th><th><strong>Approved</strong></th></tr>
<tr><td>8</td><td>Verify that the motor coasts.<br>It may take a long time for the motor to stop.</td><td>☐</td></tr>
<tr><td rowspan="2">9</td><td>If a control panel is mounted, check if STO activated is shown on the control panel.</td><td rowspan="2">☐</td></tr>
<tr><td>If the control panel is not mounted, check if STO activated is listed in the event log.</td></tr>
<tr><td>10</td><td>Reapply 24 V DC to STO inputs.</td><td>☐</td></tr>
<tr><td>11</td><td><strong>If the fault is configured to direct restart</strong>: By deactivating the fault, the motor becomes operational and runs within the original speed range.<br><strong>If automatic acknowledgment is not used</strong>: Set an acknowledgment (for example, with an acknowledg-ment button).<br>The acknowledgment is configured in the safety parameters.</td><td>☐</td></tr>
<tr><td>12</td><td>Check that there are no unwanted errors in the drive.</td><td>☐</td></tr>
<tr><td>13</td><td>Ensure that the motor becomes operational and runs within the original speed range.</td><td>☐</td></tr>
</table>
</div>

## 8.5 Commissioning Test for Safety Function Safe Stop 1 Time-controlled (SS1-t)

**Table 21: Commissioning Test for STO Applications using Safe Stop 1 Time-controlled (SS1-t)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Test procedure</strong></th><th><strong>Approved</strong></th></tr>
<tr><td>1</td><td>Power on the INU.</td><td>☐</td></tr>
<tr><td>2</td><td>Make sure that the SS1-t function parameters are configured correctly.</td><td>☐</td></tr>
<tr><td>3</td><td>Check that no safety faults are present.</td><td></td></tr>
<tr><td>4</td><td>Make sure that the motor runs and stops freely.</td><td>☐</td></tr>
<tr><td>5</td><td>Request the SS1-t function by de-energizing the inputs assigned to it.</td><td>☐</td></tr>
<tr><td>6</td><td>Verify that the motor ramps down according to the configured maximum time.<br>The configured time is also shown in the commissioning report.</td><td>☐</td></tr>
<tr><td rowspan="2">7</td><td>If a control panel is mounted, check if STO activated is shown on the control panel.</td><td rowspan="2">☐</td></tr>
<tr><td>If the control panel is not mounted, check if STO activated is listed in the event log.</td></tr>
<tr><td>8</td><td>If STO feedback is used, check the state of the STO feedback to verify that STO is activated. See Figure 5.</td><td>☐</td></tr>
<tr><td>9</td><td>Energize the inputs that are assigned to the STO function, or deactivate the STO request via fieldbus.</td><td>☐</td></tr>
<tr><td>10</td><td><strong>If the fault is configured to direct restart</strong>: By deactivating the fault the motor becomes operational and runs within the original speed range.<br><strong>If automatic acknowledgment is not used</strong>: Set an acknowledgment (for example, with an acknowledg-ment button).<br>The acknowledgment is configured in safety parameters.</td><td>☐</td></tr>
<tr><td>11</td><td>Ensure that the motor becomes operational and runs within the original speed range.</td><td>☐</td></tr>
</table>
</div>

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
