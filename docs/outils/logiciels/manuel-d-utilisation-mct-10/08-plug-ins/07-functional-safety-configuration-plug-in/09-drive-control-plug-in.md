# 8.7.9 Drive Control Plug-in

8.7.9 Drive Control Plug-in

8.7.9.1 Overview of the Drive Control Plug-in

The plug-in is supported by serial communication and USB.

For the plug-in to work, it is required to be connected to the drive that should be controlled.

To open the plug-in, select _Drive control_ in the structure in the left window.

<span id="page-163"></span>

![](../../_img/p0163-02.png){width=286px}

**Figure 178: Drive Control in Structure**

A temporary page opens for accepting risks and configuring important parameters.

![](../../_img/p0163-06.jpg){width=608px}

**Figure 179: Risks to Accept**

<span id="page-164"></span>

## 8.7.9.2 Launching the Drive Control Plug-in

###### Prerequisites:

To be able to launch the Drive Control plug-in, it is required to accept the risk.

###### Procedure

1. Tick _I accept the risks_ .

2. Click _Launch Drive Control_ .

![](../../_img/p0164-07.png){width=218px}

**Figure 180: Launch Drive Control Button**

![](../../_img/p0164-10.png){width=638px}

*Figure 181: Drive Control Window*

## 8.7.9.3 Setting the Control Word

At launch, the control word is set to 0400 but is not yet sent to the drive.

<span id="page-165"></span>

###### Procedure

1. Set the control word in 1 of 2 ways:

   - Use the checkboxes.

![](../../_img/p0165-04.png){width=627px}

**Figure 182: Checkboxes for Setting Control Word**

- Type the value directly in the _Request in Hex_ field.

![](../../_img/p0165-07.png){width=627px}

**Figure 183: Type in the Value Directly**
ÜThe control word is now set.

<span id="page-166"></span>

![](../../_img/p0166-01.png){width=593px}

![](../../_img/p0166-02.png){width=136px}

*Figure 184: Control Word Set*

## 8.7.9.4 Starting Drive Control

###### Prerequisites:

Set the control word before starting the drive control.

###### Procedure

1. Click _Start control_ .

![](../../_img/p0166-08.png){width=638px}

*Figure 185: Start Control Button*

- Ü The control word is sent cyclically until clicking _Stop control_ or until communication fails. The control state bar runs while the control word is being sent.

<span id="page-167"></span>

**Figure 186: Control State Bar Running**

After a successful reading of a status, a notification is sent.

**Figure 187: Last Status Read Successfully**

At loss of communication, the bits of the status view turn yellow, and an error appears.

<span id="page-168"></span>

![](../../_img/p0168-01.jpg){width=690px}

*Figure 188: Loss of Communication*

*Figure 189: Error at Loss of Communication*

<span id="page-169"></span>

## 8.7.9.5 Changing Control Word Bits

Control word bits can be changed while the control word is being sent. While changing the control word, the values of _Request in hex_ and _Current outgoing request_ differ.

![](../../_img/p0169-03.png){width=682px}

**Figure 190: Request in Hex**

![](../../_img/p0169-05.png){width=682px}

**Figure 191: Values of Current Outgoing Request**

###### Procedure

1. Enter the new value of the control word.

2. Click _Update outgoing request_ .

![](../../_img/p0169-10.png){width=638px}

**Figure 192: Update Outgoing Request Button**
ÜAfter clicking _Update outgoing request_ , the values are the same.

<span id="page-170"></span>

![](../../_img/p0170-01.png){width=593px}

**Figure 193: Values Aligned in Request in Hex and Current Outgoing Request**

## 8.7.9.6 Changing the Reference

###### Procedure

1. Change the reference in 1 of 2 ways:

   - Enter the hex value directly in _Request in hex_ .

   - Enter the value in either decimal or percentage.

![](../../_img/p0170-08.png){width=638px}

*Figure 194: Value Out of Range*

The _Update outgoing request_ button is disabled until a valid value is set.

## 8.7.9.7 Open Drive Control Plug-in

When the Drive Control plug-in is open, the bus is locked, and it is not possible to scan or change parameter values.

It is possible to create a scope folder in a project that allows monitoring of relevant parameters while changing the control word via Drive Control.

<span id="page-171"></span>

![](../../_img/p0171-01.png){width=682px}

**Figure 195: Create Scope Folder in Project**

Once the Drive Control plug-in is closed, the control word is restored to the value it had before starting the plug-in. Also other parameters are only changed temporarily.

NOTE: Control word and other parameters used by Drive Control are written to flash instead of EEPROM. When power cycling the drive, these values are restored to the values they had before the Drive Control was started. If Drive Control of VLT® Motion Control Tool MCT 10 closes abnormally, the parameter restore process is not done. To restore the values after an abnormal shutdown, power cycle the drive.
