# 1 Introduction

## 1.1 Purpose of this Operating Guide

This operating guide provides information for safe installation and commissioning of the iC7 Series ATEX Temperature Monitor OC7T1 used with a Danfoss iC7 series drive.

This operating guide is intended for use by qualified personnel only. To use the drive safely and professionally, read and follow the instructions, and pay particular attention to the safety instructions and general warnings. Keep this operating guide available with the drive at all times.

## 1.2 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 products:

- Safety guides, which provide important safety information related to installing iC7 drives.

- Installation guides, which cover the mechanical and electrical installation of drives, or functional extension options.

- Operating guides, which include instructions for control options and other components for the drive.

- Application guides, which provide instructions on setting up the drive for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ [, available for download on www.danfoss.com.](https://www.danfoss.com)

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

Latest versions of Danfoss product guides are available for download at www.danfoss.com/en/service-and-support/documentation/.

## 1.3 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 1: Version History**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th></tr>
<tr><td>AQ550752804439, version 0202</td><td>Updated the version information regarding applied standards.</td></tr>
<tr><td>AQ550752804439, version 0201</td><td>Added information about using the option with system modules.</td></tr>
<tr><td>AQ550752804439, version 0101</td><td>First release</td></tr>
</table>
</div>

## 1.4 Products Covered

The iC7 Series ATEX Temperature Monitor OC7T1 is available for the following drives:

- iC7-Automation

## 1.5 Functional Overview

### 1.5.1 Intended Use

The ATEX Temperature Monitor OC7T1 is intended to:

- Protect electrical motors against inadmissible heating due to overload.

- Protect explosion-protected motors in explosive atmospheres caused by:

   - ¢ Gases, vapors, or mists, Zone 1, and Zone 2.

<span id="page-8"></span>

¢ Dust, Zone 21, and Zone 22.

IMPORTANT: Refer to marking G for Zone 1 and Zone 2. Refer to marking D for Zone 21 and Zone 22.

All functions in the ATEX Temperature Monitor option serve to protect both non-explosive-protected motors and explosive-protected motors in regular operation and in case of failure.

The ATEX Temperature Monitor option is designed in accordance with EN 60947-8 (VDE 0660 part 0302). Only connect PTC thermistor sensors according to DIN VDE V 0898-1-401: 2020-03 (EN 60947-8).

IMPORTANT: The ATEX Temperature Monitor option is only functional after it has been correctly mounted and wired in the drive, and a commissioning test has been done successfully. The option cannot be used as a standalone component.

IMPORTANT: The ATEX Temperature Monitor option cannot be used for the protection of an increased-safety motor unless the motor and drive have been type-tested together as a unit for this purpose. An EC-type examination certificate covering this application is required for use with an increased-safety (Ex e) motor.

In addition, the ATEX ETR feature must be used on the drive and the frequency/current curve specified by the motor manufacturer must be configured. For details on the configuration and parameterization of the ATEX ETR feature, refer to the application guide of the application software in use.

The allowed continuous motor current depends on the motor frequency:

- The curve is defined by up to 4 points based on the motor data sheet or motor nameplate information.

- Straight-line interpolation is applied between the defined points.

- The lowest defined point determines the minimum operating frequency.

- 1.5 × nominal motor current: Allowed for maximum 1 s.

- 1.8 × nominal motor current: Immediate stop.

### 1.5.2 Markings of the Drive

A sticker is delivered with the option as a spare part or with the drive to signify ATEX certification. Apply this sticker to the front of the drive in which the ATEX module is integrated. This sticker indicates that the drive is ATEX certified.

![](_img/p0008-16.png){width=154px}

**Figure 1: Label to Apply to Drive**

### 1.5.3 Foreseeable Misuse

Any use not expressly approved by Danfoss constitutes misuse. This also applies to failure to comply with the specified operating conditions and applications.

Danfoss assumes no liability of any sort for damage attributable to improper use.

Only operate with explosion-protected 3-phase motors which are built, tested, and labeled separately for use with drives.

<span id="page-9"></span>

**WARNING**

##### EXPLOSION DANGER

- Zone 0 and Zone 20 are not applicable to electrical motors. Using electrical motors in those zones can cause explosions.

- Only use electrical motors in:

Zone 1/21.

Zone 2/22.

- Ex-eb motors must be tested in association with the specific drive and protective device (for example, ATEX Temperature Monitor O7T1) for this duty. According to IEC 60079–7, the installation requires individual approval from the approbated organization.

### 1.5.4 Thermal Motor Protection

According to ATEX Directive 2014/34/EU and Standard EN 60079-14, motor overload protection is a requirement. The ATEX Temperature Monitor OC7T1 monitors the temperature in the motor windings with an ATEX-approved motor overload protection device. If there is a critical temperature level or a malfunction, it switches off the motor. If the drive is equipped with 1, 3, or 6 PTC thermistors in series according to DIN VDE V 0898-1-401: 2020-03, the ATEX Temperature Monitor option offers ATEX-approved monitoring of the motor temperature. Alternatively, an external ATEX-approved PTC protection device can be used.

### 1.5.5 Tripping Function

The ATEX Temperature Monitor OC7T1 includes a tripping stage for PTC thermistor sensors with safe potential separation of supply voltage from ground. The tripping function switches off the +24 V DC directly at the safe terminals 42 and 43.

If there is a failure, the logic out terminal 3 of the option signals the status. Additionally, an appropriate information is stored in the event log of the drive. The ATEX Temperature Monitor option works according to the closed-circuit principle. If there is a short circuit or line interruption, the device trips.

### 1.5.6 Safe Separation

The PTC thermistor circuit (T1, T2) has a safe separation of low-voltage electric circuits (PELV). See 3.8 <u>Connecting Sensor Circuit Wires.</u>

### 1.5.7 Safe Disconnection Principle

The Safe Torque Off function disables the control voltage of the power semiconductors or the drive output stage. Disabling the control voltage prevents the inverter from generating the voltage required to rotate the motor.

## 1.6 Motor Requirements

### 1.6.1 Motor Limits and Rules

For every certified motor with increased safety, the manufacturer supplies a data list including limits and rules. During planning, installation, commissioning, operation, and service, respect the limits for:

- Minimum switching frequency.

- Maximum current.

- Minimum motor frequency.

- Maximum motor frequency.

Furthermore, respect the following:

- Do not exceed the maximum allowable ratio between drive size and motor size. The typical value is IiC7,n≤2 x Im,n.

- Consider all voltage drops from the drive to the motor. If the motor is running with a lower voltage than listed in the U/f characteristics, the current might increase and cause a fault.

<span id="page-10"></span>

- Multi-motor applications are not allowed. Only connect 1 motor to the drive.

### 1.6.2 Additional Motor Requirements

IMPORTANT: The motor can be placed in Zone 1/21 or 2/22 according to motor approval. Always install the drive outside of the hazardous zone.

- Only operate explosion-protected 3-phase motors with drives if the motors are built, tested, approved, and labeled separately for this mode.

- When the usage of the motor and its thermal protective device are approved for drive operation, use the ATEX Temperature Monitor OC7T1 for each ignition protection system for all motor types.

- The necessary parameters and conditions are on the motor nameplate and in the documentation of the motor. To prevent prohibited temperatures, the motors are equipped as standard with thermal winding protection, which has to be evaluated by a suitable device, such as the ATEX Temperature Monitor option. The motors must not be operated as a group drive.

## 1.7 Approvals and Certifications

Certification number: PTB 14 ATEX 3009

[Certificates and declarations of conformity are available in Service and support → Documentation (danfoss.com).](https://www.danfoss.com/en/service-and-support/documentation/)

## 1.8 Abbreviations

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>NC</td><td>Not connected</td></tr>
<tr><td>PNP</td><td>Positive negative positive (transistor)</td></tr>
<tr><td>PTC</td><td>Positive temperature coefficient (thermistor)</td></tr>
<tr><td>TNF</td><td>Nominal response temperature</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Reference</strong></th><th><strong>Description</strong></th></tr>
<tr><td>ATEX</td><td>ATEX Directive 2014/34/EU</td><td>ATmosphere EXplosibles.</td></tr>
<tr><td>Ex</td><td>IEC 60079 series</td><td>An IEC term used in the context of explosive atmospheres.</td></tr>
<tr><td>Ex d</td><td>EN IEC 60079-1</td><td>Type of protection: flameproof enclosure</td></tr>
<tr><td>Ex e</td><td>EN IEC 60079-7</td><td>Type of protection: increased safety</td></tr>
<tr><td>HFT</td><td>EN IEC 61508</td><td>Hardware fault tolerance: HFT=n means that n+1 faults could cause a loss of the safety function.</td></tr>
<tr><td>PDS/SR</td><td>EN IEC 61800-5-2</td><td>Power drive system (safety-related).</td></tr>
<tr><td>PFD</td><td>EN IEC 61508</td><td>Average probability of failure on demand, value is used for low-demand operation.</td></tr>
</table>
</div>

<span id="page-11"></span>

ATEX Temperature Monitor OC7T1 > Operating Guide > Introduction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Reference</strong></th><th><strong>Description</strong></th></tr>
<tr><td>PFH</td><td>EN IEC 61508</td><td>Probability of dangerous failures per hour. Consider this value if the safety device is operated in high demand or continuous mode of operation, where the frequency of demands for operation made on a safety-related system is greater than 1 per year.</td></tr>
<tr><td>SIL</td><td>EN IEC 61508, EN IEC 62061</td><td>Safety integrity level.</td></tr>
<tr><td>STO</td><td>EN IEC 61800-5-2</td><td>Safe Torque Off</td></tr>
</table>
</div>

<span id="page-12"></span>
