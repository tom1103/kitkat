# 9 Appendix

## 9.1 Energy Efficiency

### 9.1.1 Introduction to Energy Efficiency

The standard _IEC 61800-9-2 Ecodesign for power drive systems_ provides guidelines for assessing the energy efficiency of drives.

The standard provides a neutral method for determining efficiency classes and power losses at full load and at part load. The standard allows combination of any motor with any drive.

![](_img/p0143-06.png){width=682px}

**Figure 82: Power Drive System (PDS) and Complete Drive Module (CDM)**

Auxiliaries:

- VLT® Advanced Harmonic Filter AHF 005

- VLT® Advanced Harmonic Filter AHF 010

- VLT® Line Reactor MCC 103

- VLT® Sine-wave Filter MCC 101

- VLT® dU/dt Filter MCC 102

### 9.1.2 IE and IES Classes

##### Complete drive module

According to the standard IEC 61800-9-2, the _Complete drive module_ comprises the drive, its feeding section, and its auxiliaries.

Energy efficiency classes for the CDM:

- IE0 = below state of the art.

- IE1 = state of the art.

- IE2 = above state of the art.

Danfoss VLT® drives fulfill energy efficiency class IE2. The energy efficiency class is defined at the nominal point of the CDM.

<span id="page-144"></span>

##### Power Drive System (PDS)

A _Power Drive System_ consists of a Complete Drive Module and a motor.

Energy efficiency classes for the PDS:

- IES0 = Below state of the art.

- IES1 = State of the art.

- IES2 = Above state of the art.

Depending on the motor efficiency, motors driven by a Danfoss VLT® drive typically fulfill energy efficiency class IES2.

The energy efficiency class is defined at the nominal point of the PDS and can be calculated based on the CDM and the motor losses.

### 9.1.3 Power Loss Data and Efficiency Data

The power loss and the efficiency of a drive depend on configuration and auxiliary equipment. To get a configuration specific power loss and efficiency data, use the Danfoss <u>[MyDrive ecoSmart tool.](http://ecosmart.danfoss.com/#/app/intro)</u>

The power loss data is provided in % of rated apparent output power and are determined according to IEC 61800-9-2. When the power loss data are determined, the drive uses the factory settings except for the motor data which is required to run the motor.

![](_img/p0144-12.png){width=682px}

**Figure 83: Drive Operating Points According to IEC 61800-9-2**

T Torque-producing current [%] f Frequency [%]

Use the Danfoss _MyDrive ecoSmart_ application to calculate the power loss data and efficiency data of the drive at the operating points, and at the IE and IES efficiency classes. The application is available at <u>[ecosmart (danfoss.com).](http://ecosmart.danfoss.com/#/app/intro)</u>

##### Example of available data

The following example shows power loss and efficiency data for a drive with the following characteristics:

- Power rating 55 kW (75 hp), rated voltage at 400 V.

- Rated apparent power, Sr, 67.8 kVA.

- Rated output power, PCDM, 59.2 kW (79.4 hp).

- Rated efficiency, ηr, 98.3%.

<u>Figure 84 and Figure 85 show the power loss and efficiency curves. The speed is proportional to the frequency.</u>

<span id="page-145"></span>

VLT® Advanced Harmonic Filter AHF 005/AHF 010 > Design Guide > Appendix

![](_img/p0145-01.png){width=682px}

**Figure 84: CDM Relative Losses (PL, CDM) [%] versus Speed (n) [% of Nominal Speed]**

![](_img/p0145-03.png){width=696px}

**Figure 85: CDM Efficiency (ηCDM(freq, load)) [%] versus Speed (n) [% of Nominal Speed]**

![](_img/p0145-05.png){width=696px}

##### Interpolation of power loss

Determine the power loss at an arbitrary operating point using 2-dimensional interpolation.

### 9.1.4 Losses and Efficiency of a Motor

The efficiency of a motor running at 50–100% of the nominal motor speed and at 75–100% of the nominal torque is practically constant. This is valid both when the drive controls the motor, or when the motor runs directly on mains.

The efficiency depends on the type of motor and the level of magnetization.

For more information about motor types, refer to the brochure _Motor Technology - Free Choice_ at <u>[danfoss.com.](https://www.danfoss.com/en/search/?query=motor%20technology)</u>

### 9.1.5 Losses and Efficiency of a Power Drive System

To estimate the power losses at different operating points for a power drive system, sum the power losses at the operating point for each system component:

- Drive.

- Motor.

- Auxiliary equipment.

<span id="page-146"></span>

### 9.1.6 Losses and Efficiency

#### 9.1.6.1 Losses and Efficiency of a Power Drive System with Installed Filter

The _MyDrive ecoSmart_ calculation tool can be used for system calculations and creating an energy efficiency report. The tool can be found via <u>[danfoss.com.](https://www.danfoss.com/en/search/?query=motor%20technology)</u>

The power loss of the VLT® Advanced Harmonic Filter is specified in 5 different operating points as 0–100% load. The current load and power loss are specified in each operating point. See <u>Table 37</u> for power losses.

The power loss in the AHF depends on the operating point and is a function of the input current in the AHF. The identification point of operation of the AHF is based on the input current to the drive. The input current of the drive equals the input current to the AHF. IIn,AHF≠IIn,VLT

The output current of the drive consists of the torque-producing component and the motor magnetization component. Different factors affect the relationship between the input current and output current of a drive. For example, part load causes a significant difference between the 2 currents. IIn,VLT≠Iout,VLT

Calculate the input current of the drive with this formula:

- Iout,VLT: nominal output current from the drive. Find the data in the drive-specific design guide or in the _MyDrive ecoSmart_ .

- Cos (phi): motor power factor. Find the data on the motor nameplate. Alternatively, use a reference value from IEC 61800-9-2, see <u>Table 88.</u>

- fmotor: Percentage value of the nominal operating frequency in the motor in the range 0– 1.

- loadmotor [%]: percentage value of the torque-producing component or torque-producing current in the motor in the range 0–1. The value is typically from the design of the application.

The IEC 61800-9-2 standard for Ecodesign of Power Drive Systems allows the use of reference values. Determine the motor cosine phi value by the motor nominal power rating as kVA and with linear interpolation from the reference values in Table 88.

**Table 88: Motor Reference Values from IEC 61800-9-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nominal power [kVA]</strong></th><th><strong>Current [%]</strong></th><th><strong>Cosine phi</strong></th></tr>
<tr><td>0.278</td><td>100</td><td>0.73</td></tr>
<tr><td>1.29</td><td>100</td><td>0.79</td></tr>
<tr><td>7.94</td><td>100</td><td>0.85</td></tr>
<tr><td>56.9</td><td>100</td><td>0.86</td></tr>
<tr><td>245</td><td>100</td><td>0.87</td></tr>
</table>
</div>

<span id="page-147"></span>

#### 9.1.6.2 Calculation Example

The drive used in the example is a VLT® AutomationDrive FC 302, T5, 22 kW with Class A1/B RFI filter and enclosure protection rating IP20.

##### Drive values

- Iout,VLT=44 A.

- Cos phi=0.85.

- fmotor [%]=25 Hz, resulting in 50%.

- loadmotor [%]=33 A, resulting in 75% (33 A/44 A x 100).

In the example, VLT® Advanced Harmonic Filter AHF 010 with order number 130B1111 is selected as filter. See Code Numbers shown in <u>Table 7</u> for further specifications of the filter.

##### AHF values

- 40 A nominal current.

- AHF 010, THDi=10%.

- IP20.

##### Calculating the drive input current

##### Calculating the AHF input current

##### Calculating the power loss

Matching values from the tables in 7.3 <u>Power Loss and Acoustic Noise Level.</u>

- 86 W power loss at 10 A current loading.

- 142 W power loss at 20 A current loading.

Determining the power loss, LossOPT, in AHF point of operation loadOPT using 2-dimensional interpolation.

- Loss2=142 W.

- Loss1=86 W.

- Load2=20 A.

- Load1=10 A.

- LoadOPT=LoadAHF=Load of AHF in point of operation=14.3 A.

- LossOPT=LossAHF=Loss in AHF in point of operation.

![](_img/p0147-26.png){width=682px}

**Figure 86: Determining Power Loss with 2-dimensional Interpolation**

<span id="page-148"></span>

![](_img/p0148-01.png){width=701px}

For system calculations and energy efficiency report, use the _MyDrive ecoSmart_ tool.

The power loss of the drive provided by MyDrive ecoSmart

- Power loss @ 50% motor frequency and 50% motor current = 249 W.

- Power loss @ 50% motor frequency and 100% motor current = 490 W.

The power loss of the drive at 50% motor frequency and 75% torque-producing current are found by 2-dimensional interpolation as 370 W. LossVLT = 370 W.

Alternatively, identify the power loss of the drive by entering the point of operation in _MyDrive ecoSmart_ as a user-defined operating point.

To determine the power loss of the CDM, sum up the power losses in the operating point of the AHF and the drive:

<span id="page-149"></span>

<span id="page-150"></span>

![](_img/p0150-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
