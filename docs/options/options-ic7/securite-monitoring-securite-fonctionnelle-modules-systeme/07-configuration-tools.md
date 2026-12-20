# 7 Configuration Tools

## 7.1 Overview

MyDrive® Insight is a platform-independent software tool for the commissioning, engineering, and monitoring drives. MyDrive® Insight is also used to configure the parameters of the drive.

MyDrive® Insight is the only tool to set up the standard safety-related functions and features of iC7 drives. Advanced safety functions and safe fieldbuses require MyDrive® Insight.

For detailed information on MyDrive® Insight features, see the online help in MyDrive® Insight.

## 7.2 System Configuration Security

iC7 drives are equipped with mandatory and configurable security features that prevent unauthorized access to the drive, ensure secure connectivity to the drive, and protect the drive against unauthorized software modifications.

For more details on the security features included in the application software, refer to application software documentation.

Configurable security features can be adjusted according to application requirements. The parameters related to safety are passwordprotected.

## 7.3 Preparing for a PC Connection

Use these instructions to connect the drive or several drives to a PC with an RJ45 cable.

1. Connect an RJ45 cable to the PC.

To connect several drives at the same time, use an Ethernet switch between the PC and the control unit.

![](_img/p0035-14.png){width=638px}

**Figure 14: Connecting the Drive to a PC**

   - 1 Ethernet switch

2. Connect the cable coming from the PC or from the Ethernet switch to the Ethernet port X0 on the control unit of the drive.

3. See the application guide for information on the next steps.

<span id="page-36"></span>

## 7.4 MyDrive Insight

### 7.4.1 Installing MyDrive® Insight

1. [To install the tool, go to https://suite.mydrive.danfoss.com/content/tools.](https://suite.mydrive.danfoss.com/content/tools)

2. Install MyDrive® Insight.

For more information on how to use the tool, see the online help in MyDrive® Insight.

3. Use MyDrive® Insight to connect the drive to a PC.

### 7.4.2 Backing up and Restoring Parameters

The parameter backup and restore functionality in MyDrive® Insight can be used to back up and restore all or part of the drive parameters.

1. Log into MyDrive® Insight® using credentials with appropriate access rights.

2. Go to _Device_ > _Setup & Service_ > _Parameters_ > _Live_ .

3. Click _Create backup/Restore_ on the menu bar.

**What to do next:** For more information, see the MyDrive® Insight documentation.

### 7.4.3 Performing a Factory Reset

The factory reset can be performed separately for each parameter group, or for all settings.

   1. In MyDrive® Insight, go to _Device_ > _Setup & Service_ > _Restore_ > _Select Restore Content_ .

      - To reset all settings, select _All Settings_ .

      - To reset only the functional safety settings, select _Functional Safety Configuration Variables_ .

- Ü After performing a factory reset, all parameters are in a **Not commissioned** state and their values are restored to default values. A factory reset also resets the user name and password to their defaults. Parameters must be configured again or alternatively, restored from a backup.

**NOTICE**

After performing a factory reset, all parameters have to be checked and set again.

- Parameters for safety functions that are not used must also be checked. For example, parameters must also be checked for SS1 functions, even if only STO function is used and vice versa.

### 7.4.4 Updating Software

**Prerequisites:**

**NOTICE**

l The drive must not be running during the update process.

- Updating software related to functional safety requires logging into MyDrive® Insight with credentials that have appropriate access rights.

Do not power down or restart the devices during a software update. Creating a backup of the current parameters before updating any software is highly recommended, in case parameters need to be restored after the software update is completed. For instructions, see <u>7.4.2 Backing up and Restoring Parameters.</u>

1. Log into MyDrive® Insight using credentials with appropriate access rights.

<span id="page-37"></span>

2. In MyDrive® Insight, go to _Device_ > _Setup & Service_ > _Software update_ .

3. To update software, select the file to be updated in the drive.

4. If relevant, select _Allow devices to restart_ to allow the devices to restart after the update is finished. This selection is optional.

5. Check the installed version, available version, and status.

6. Click _Update_ .

7. Check the alert message and click _Yes_ / _No_ .

8. Click _Done_ to acknowledge and finish the update.

9. Verify that the software update has been successful.

   - a. Go to _Device info_ > _Extended device information_ and verify the firmware version.

   - b. Run the commissioning test.

A commissioning test is required after each modification of the installation of an application that involves safety functions. For more information, see 8.2 <u>Commissioning Test.</u>

**What to do next:** For more information, see the MyDrive® Insight documentation.

### Troubleshooting the software update

1. Restart the device.

2. Check that the device is in normal state and that there are no errors.

3. Check the software package version and compatibility, and retry the software update.

If the problem persists and the device stays in error mode, contact Danfoss.

<span id="page-38"></span>
