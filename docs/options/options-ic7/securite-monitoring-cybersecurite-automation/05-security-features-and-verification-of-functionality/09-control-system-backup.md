# 5.9 Control System Backup

## 5.9.1 Configuration Backup and Restore Recommendations

The configuration of iC7-Automation can be backed up, for example, for audit purposes or to ensure that the device can be restored to a known state at a later stage. It is recommended to make backups after changing the configuration or updating the device. It cannot be guaranteed that old backups restore as intended on newer software. To ensure that backups work, they should be restored as part of regular maintenance.

## 5.9.2 Create Control System Backup

1. Establish a connection to the iC7-Automation with the MyDrive® Insight tool.

2. Select the _DEVICE_ box to be able to select _CREATE BACKUP_ from the toolbar.

![](../_img/p0045-09.png){width=638px}

**Figure 54: Create Backup**

3. Create a new project for the backup configuration. Enter a project name and description and select _NEXT_ .

<span id="page-46"></span>

![](../_img/p0046-01.png){width=271px}

**Figure 55: Backup Creation as New Project**

4. Name the backup with a meaningful description and select _BACKUP_ .

![](../_img/p0046-05.png){width=638px}

**Figure 56: Create Backup into the New Project**

Ü The backup process starts and can take some time to complete. To protect the backup project files from malicious alteration, store the files in a secure location.

## 5.9.3 How to Recover a Backup

1. Establish a connection to the iC7-Automation with the MyDrive® Insight tool.

2. Select the _DEVICE_ box to be able to select _Restore backup_ option by selecting the _3 dots_ .

<span id="page-47"></span>

![](../_img/p0047-01.png){width=638px}

**Figure 57: Select the Restore Icon**

3. Create a new project for the backup configuration. Enter a project name and description and select _NEXT_ .

4. Select the source of the backup.

![](../_img/p0047-05.png){width=638px}

**Figure 58: Select Source**

5. If multiple iC7-Automation products are connected to the same network, there can be more than 1 source device on the interface.

![](../_img/p0047-08.png){width=638px}

**Figure 59: Select Source Device**

6. Select the backup from the source device to use for the restore operation.

<span id="page-48"></span>

There can be multiple backups saved in 1 source device.

**Figure 60: Select the Backup from the Source Device**

7. The compatibility between the configuration of the current device and the backup is verified. Select _compare_ to show differences between source and target versions. Select _NEXT_ .

The system checks if the backup is compatible with the target device.

![](../_img/p0048-05.png){width=638px}

**Figure 61: Backup Verification**

8. Select the contents of the backup to be restored and select _NEXT_ .

<span id="page-49"></span>

![](../_img/p0049-01.png){width=638px}

**Figure 62: Select/Restore Content**

9. The confirmation screen opens, select _RESTORE_ to start the restore process.

![](../_img/p0049-04.png){width=638px}

**Figure 63: Confirmation Screen**

10. A confirmation message is shown on successful completion of backup restore.

![](../_img/p0049-07.png){width=638px}

**Figure 64: Backup Restore Status**

<span id="page-50"></span>

## 5.9.4 Troubleshooting Incompatible Backups

If a backup is incompatible with the device, the restore operation fails with the error shown in <u>Figure 65.</u>

![](../_img/p0050-03.png){width=682px}

**Figure 65: Restoring an Incompatible Backup to a Device Fails with an Error Message**

From MyDrive® Insight version 2.21, a partial restore may be performed by clicking the right arrow [►] in the information box to proceed.

IMPORTANT: This does not fully restore the device to its formerly known state, so a risk assessment and review of changes is highly recommended before the device is put into operation.

Select the _Compare_ link to perform a manual review of the incompatible settings that are causing the restore to fail.

![](../_img/p0050-08.png){width=682px}

**Figure 66: Restore Information Box with Compare Link (Example)**

A list shows the configuration differences between the backup and the attempted restore, named _SOURCE DEVICE_ and, _TARGET DEVICE_ , respectively.

<span id="page-51"></span>

![](../_img/p0051-02.png){width=640px}

**Figure 67: List of Differences Between the Backup and the Restore Devices**

Selecting to proceed shows that the restore process was completed partially.

![](../_img/p0051-05.png){width=682px}

**Figure 68: Partially Completed Restore**

Continuing shows details of the parameters that failed to be restored.

<span id="page-52"></span>

![](../_img/p0052-02.png){width=652px}

**Figure 69: Examples of Parameters that Failed to Restore**

It is also possible that a restore is incompatible with the target device. In that case, selecting _Compare_ shows the details of the incompatibilities.

![](../_img/p0052-05.png){width=682px}

**Figure 70: Restore Operation Fails Due to Incompatibilities**

The detailed list of device differences shows both incompatibilities and differences in values between the source and target devices.

<span id="page-53"></span>

![](../_img/p0053-02.png){width=662px}

**Figure 71: Differences and Incompatibilities Between Source and Target Devices**
