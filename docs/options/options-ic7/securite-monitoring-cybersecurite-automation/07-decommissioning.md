# 7 Decommissioning

## 7.1 Disposal of the Device

Secure disposal of data stored in Danfoss iC7-Automation products may be needed to prevent potential disclosure of data.

The factory restore function erases user data in the device, including data generated during the operation of the device, data created by users, or on behalf of users. This includes log files and other forensic evidence. As part of this operation, an entry is created in the Audit log file showing that a factory restore was performed. The rest of the log will be removed.

IMPORTANT: Some data remains, for example, Firmware, Application and, Operational counters

- 7.2 Erase User Data via Factory Restore Function via the Control Panel

   1. Press the [ _Home_ ] button.

   2. Use the [▲ _/_ ▼] buttons and navigate to _Setup & Service_ section. Press [ _OK_ ].

![](_img/p0063-09.png){width=215px}

**Figure 74: Setup & Service**

3. Select _Backup & Restore_ with the [▲ _/_ ▼] buttons and press [ _OK_ ].

<span id="page-64"></span>

![](_img/p0064-01.png){width=214px}

**Figure 75: Backup & Restore**

4. Select _Restore_ with the [▲ _/_ ▼] buttons and press [ _OK_ ].

![](_img/p0064-05.png){width=638px}

**Figure 76: Restore**

5. The control panel screen requires user confirmation to proceed with the restore procedure. Press the [►] button to proceed.

   - Press [ _i_ ] button on the control panel for more instructions.

<span id="page-65"></span>

![](_img/p0065-01.png){width=214px}

**Figure 77: Proceed with the Restore**

6. Select _Restore factory settings_ with the [▲ _/_ ▼] buttons. Press [ _OK_ ] and press [►] button to proceed.

![](_img/p0065-05.png){width=213px}

**Figure 78: Restore Factory Settings**

7. Select _All Content_ and press the [ _OK_ ] button.

It is possible to specify which setting to restore. Use the [▲ _/_ ▼] buttons and the [ _OK_ ] button to select or deselect specific restore content.

<span id="page-66"></span>

![](_img/p0066-01.png){width=213px}

**Figure 79: Select Restore Content**

8. The control panel requires user confirmation to restore the selected settings. Press [ _OK_ ] to restore.

IMPORTANT: This action overwrites the current drive settings.

![](_img/p0066-06.png){width=212px}

**Figure 80: Confirm Restore Action**

9. The control panel screen confirms the restore results. Press the [►] button to proceed.

<span id="page-67"></span>

![](_img/p0067-01.png){width=214px}

**Figure 81: Factory Restore Results**

10. The control panel screen confirms the completion of the factory restore. Press [ _OK_ ] to exit.

![](_img/p0067-05.png){width=214px}

**Figure 82: Factory Restore Completed**

- 7.3 Erase User Data via Factory Restore Function via the PC tool

   1. Connect with MyDrive® Insight and select _All devices_ .

   2. Select the checkboxes for all _DEVICE_ entries and open _RESTORE BACKUP_ to initiate a factory restore for all devices connected to MyDrive® Insight.

<span id="page-68"></span>

![](_img/p0068-01.png){width=638px}

**Figure 83: Restore Backup**

3. In the _Restore_ menu, select _Factory settings_ and select _NEXT_ .

![](_img/p0068-04.png){width=638px}

**Figure 84: Restore Factory Settings**

4. Select the parts to be restored to factory settings and select _NEXT_ .

If not logged in and some parts of the factory restore operation are access controlled, the dialog box prompts for login, and unavailable options are grayed out.

IMPORTANT: Restoring specific content may depend on user access.

<span id="page-69"></span>

![](_img/p0069-01.png){width=638px}

**Figure 85: Select Restore Content**

5. Select _RESTORE_ to continue.

![](_img/p0069-04.png){width=638px}

**Figure 86: Restore Factory Settings**

6. Confirm the operation in the dialog box by selecting the _check mark_ icon in the top right corner.

![](_img/p0069-07.png){width=638px}

**Figure 87: Confirm the Restore Operation**

<span id="page-70"></span>

## 7.4 Device Recovery via the Control Panel

If all access to the device is lost, restore access with a control panel and physical proximity. This performs a factory restore, which can erase all security configurations. After the restore, the device can be set up again.

1. Simultaneously press the [ _Home_ ] + [ _Back_ ] + [▼] buttons on the control panel, and hold the 3 buttons down for 3 s.

2. The control panel requires user confirmation to confirm to restore to factory settings. Press [ _OK_ ] to continue.

![](_img/p0070-05.png){width=212px}

**Figure 88: Confirm Restore Action**

3. The control panel screen confirms that all settings are restored. Press the [►] button to proceed.

![](_img/p0070-09.png){width=214px}

**Figure 89: Factory Restore Result**

4. The factory restore process is performed, and a confirmation screen appears when completed.

<span id="page-71"></span>

IMPORTANT: If the device is in a location where this feature could be used unintentionally or maliciously, see <u>6.2.2 Restrict Physical Access for more information about restricting physical access to the device.</u>

![](_img/p0071-02.png){width=214px}

**Figure 90: Factory Restore Completed**

## 7.5 Manual Erasing of Device Backups

The factory restore function does not erase backups that are stored in the memory of an iC7 device. Use the following steps to erase device backups manually.

1. Connect with MyDrive® Insight.

2. Right-click the _iC7 device_ > _Select Backup & Parameters_ > _Restore backup_ .

![](_img/p0071-09.png){width=638px}

**Figure 91: Restore Backup (Menu)**

3. Select _Device_ as the source in the _Restore_ dialog box.

<span id="page-72"></span>

![](_img/p0072-01.png){width=638px}

**Figure 92: Restore Dialog Box**

4. To delete the backups individually in the dialog box, select the _bin_ icon.

All backups in the device are listed in the dialog box.

![](_img/p0072-05.png){width=638px}

**Figure 93: Delete Individual Backups**

## 7.6 Clear Event Logs

Procedure to clear the event logs.

1. Connect with MyDrive® Insight.

2. Right-click _iC7 device_ > _Events_ > _CLEAR EVENT HISTORY_ .

<span id="page-73"></span>

![](_img/p0073-01.png){width=638px}

**Figure 94: Clear Event History**

## 7.7 Clear Datalogger Files

Datalogger files can be removed via MyDrive® Insight

1. Connect with MyDrive®Insight.

2. To open the list of datalogger files in the Device File System, select _Logs & Reports_ > _Datalogger_ > _CAPTURES_ .

![](_img/p0073-07.png){width=638px}

![](_img/p0073-08.png){width=638px}

**Figure 95: Stored Datalogger Files**

3. To remove Datalogger files from the device, select the _bin_ icon for each capture, see <u>Figure 95.</u>

## 7.8 Remaining Data After Factory Restore

Crash dumps and bootup logs that are part of the system log can be accessed and downloaded locally. These are not erased.

The Diagnostic Log, also called System log, cannot be erased. It is accessed by creating a new Service Info, which will include the stored System Log.

<span id="page-74"></span>

If a MicroSD Card is present in the device, it will not be erased. Remove the card and dispose of it according to the manufacturer’s instructions.

## 7.9 Physical Destruction of Memory Chips

iC7-Automation does normally not contain sensitive data that must be disposed of. Current industry guidelines state that 1 or 2 erasures of a flash storage memory cell make it infeasible for an adversary to recover the data on it. This differs from hard drives that require multiple erasure operations to remove traces of the data stored on magnetic discs.

However, flash storage with wear-levelling can mark a cell as bad when it stops being reliable. The cell is then ignored and cannot be written to again, but it may still contain the last data that was in the cell. Similarly, wear-levelling does not erase the data in a cell until it is necessary to reuse the cell, and it prefers writing data to a less used cell first. This means that fragments of deleted data may be restorable if the cells not have been overwritten. An adversary normally must de-solder the storage chip to read it, as the iC7-Automation does not provide direct access to the file system for users. If this is a concern, the storage chips can be physically destroyed, for example, by drilling through each storage chip. The flash memory chip is identified in <u>Figure 96.</u>

![](_img/p0074-05.png){width=682px}

**Figure 96: Location of the Flash and Memory Chip**

![](_img/p0074-07.png){width=696px}

<span id="page-75"></span>
