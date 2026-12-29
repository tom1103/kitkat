# 8.7.6 Commissioning

## 8.7.6.1 Commissioning Procedure

#### Procedure

1. Configure a safe plug-in for VLT® Safety Option MCB 15x Series.

2. Click _Write to drive_ to upload to the drive.

   -ÜThe status window opens.

<span id="page-156"></span>

![](../../_img/p0156-01.png){width=638px}

*Figure 166: Writing to Drive Status Window*

3. Enter the password when the _Confirm password_ dialog pops up (default password: 12345678).

   - For more information on changing a password, refer to <u>8.7.7.3 Changing the Password.</u>

![](../../_img/p0156-04.png){width=638px}

*Figure 167: Password Entry Dialog*

4. Press _OK_ to continue OR press _Cancel_ to discard the process and perform a rollback.

NOTE: When writing to a device in blank state, the user is prompted to provide a new password for the device. Have the appropriate default password available at hand.

<span id="page-157"></span>

![](../../_img/p0157-01.png){width=638px}

**Figure 168: Configuration Approval Dialog and Summary**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Drives</strong></td><td>The top section of the summary shows all drives affected by the<br>write procedure. If there are multiple drives, press the drive titles in the window to update parameters and CRC accordingly.</td><td><strong>Parameters</strong></td><td>This section details all the updated parameters that were written to the drive.</td></tr>
<tr><td><strong>ID</strong></td><td>The parameter ID written.</td><td><strong>Name</strong></td><td>The name of the parameter written.</td></tr>
<tr><td><strong>New values</strong></td><td>The value of the parameter that was designated to be written to the drive. This column must have the same value as Received values. If not, an error is shown.</td><td><strong>Received values</strong></td><td>The value that was received from the drive after the update procedure. This column must have the same value as New values. If not, an error is shown.</td></tr>
<tr><td><strong>CRC</strong></td><td>This section shows the CRC values that were generated from the application side and the drive side. These values must match. If not, an error is shown.</td><td></td><td></td></tr>
</table>
</div>

5. When the configuration approval pops up, review the included summary.

6. Click _Approve_ to confirm the changes and close the dialog window, OR click _Cancel_ to discard the process and perform a rollback.

   -ÜWhen the configuration is approved, the commissioning report is generated and shown.

<span id="page-158"></span>

![](../../_img/p0158-01.png){width=299px}

**Figure 169: Commission Report Review, Save, and Print Dialog**

7. Click _Save_ to save the commission report in Rich Text Format.

8. Click _Print_ to print the report.

9. When the commissioning process is complete, press [ _Reset_ ] on the drive to reboot.

## 8.7.6.2 Commissioning Report

During the commission process, the commission report is generated based on a fixed template within the VLT® Motion Control Tool MCT 10 application. The report contains all data written to the drive.

The report is generated during the write-to-drive procedure and the data is gathered at the moment the report is generated. This report contains the functions that must be tested, refer to the VLT® Safety Option MCB 15x Installation Guide and the VLT® Safety Option MCB 152 Installation Guide.

The contents and structure of the commissioning report are as follows:

- General introduction - general information and details about the report itself.

- Commissioning configuration - details regarding the commissioned setup and parameter configurations.

- Commissioning test - specific testing scenarios for the current setup. This section also contains CRC check procedure descriptions.
