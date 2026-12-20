# 5 Parameter Access

## 5.1 Overview

iC7 series supports access to parameters via SDO. The data mechanism transmits requests and replies acyclically. The requests and replies are transmitted by the Acyclic Data Exchange mechanism.

For detailed instructions on how to access parameters via service data objects, refer to the documentation provided by the EtherCAT master controller manufacturer.

Parameters are accessible from the object dictionary 0x2000+parameter number.

## 5.2 Accessing Parameters

###### Prerequisites:

MyDrive® Insight must be installed to access the parameters related to EtherCAT.

This example illustrates how the corresponding parameter number is allocated to each index number.

1. Connect the Ethernet cable from the PC to the Ethernet port X0 on the drive. To locate port X0, see <u>Fieldbus Cable Connections.</u>

2. Add a link local IP address (169.254.x.x) to the network interface used on the PC connected to the drive.

3. Open MyDrive® Insight on the PC.

4. In MyDrive® Insight, click the discovered drive to which a connection should be established.

![](_img/p0035-14.png){width=638px}

**Figure 9: Connecting to a Drive with MyDrive® Insight**

5. Select _Setup and service_ > _Parameters_ > _Live_ .

<span id="page-36"></span>

![](_img/p0036-02.png){width=612px}

**Figure 10: Live Parameters in MyDrive® Insight**

   - A list of all available parameters in the drive is generated.

6. In the upper right corner, select the 3 dots and _Edit columns_ .

<span id="page-37"></span>

![](_img/p0037-02.png){width=538px}

**Figure 11: Editing Columns in MyDrive® Insight**

7. In the _Choose Column_ dialog, select _Number_ , and click _OK_ .

<span id="page-38"></span>

![](_img/p0038-02.png){width=359px}

**Figure 12: Adding Columns in MyDrive® Insight**

![](_img/p0038-04.png){width=638px}

*Figure 13: Parameter Overview*

<span id="page-39"></span>

-  The parameter overview includes the _NUMBER_ column with the parameter numbers that are used to address parameters from EtherCAT.

- For example, index 1.1.3 L1-L2 Line Voltage (RMS) has the corresponding parameter number 9048. To address this parameter, it must be converted to a hexadecimal number first. The decimal number 9048 corresponds to 0x2358 hexadecimal number. To address this number from EtherCAT, the value 0x2000 must be added. This means that the parameter addressing value for parameter 9048 from EtherCAT is 0x2000 + 0x2358 = 0x4358h.

![](_img/p0039-03.png){width=690px}

*Figure 14: Example of Parameters*

<span id="page-40"></span>
