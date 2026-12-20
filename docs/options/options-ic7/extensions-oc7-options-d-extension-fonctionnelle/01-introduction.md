# 1 Introduction

## 1.1 Purpose of the Operating Guide

This operating guide provides information for safe installation, commissioning, and operation of functional extensions used with iC7 drives.

This guide is intended for use by qualified personnel only. Read and follow the operating instructions to use the drive safely and professionally, and pay particular attention to the safety instructions and general warnings. Keep this operating guide available with the drive at all times.

## 1.2 Option Compatibility

See <u>Table 1 for information on which functional extension option the different iC7 drives support. The table only includes the</u> functional extensions options included in this operating guide. For information on other functional extension options, such as Voltage Measurement Option OC7V0 or ATEX Temperature Monitor OC7T1, refer to the operating guide of the option in question.

**Table 1: Supported Options for iC7 Series Drives and Power Converters**

|**Option**|**iC7-Aut**|**omation**|||**iC7-Mar**|**ine**|**iC7-Hyb**|**rid**||**iC7-**<br>**Aqua**|**iC7-**<br>**HVACR**|
|---|---|---|---|---|---|---|---|---|---|---|---|
||**FC**<sup>(1)(1)</sup>|**INU**<sup>(2)(2)</sup>|**AFE**<sup>(3)(3)</sup>|**Enclosed**<br>**drives**|**INU**<sup>(4)(4)</sup>|**AFE**<sup>(5)</sup>|**GC**<sup>(6)</sup>|**DC/**<br>**DC**<sup>(7)</sup>|**INU**<sup>(4)(8)</sup>|**FC**<sup>(1)</sup>|**FC**<sup>(1)</sup>|
|General Purpose<br>I/O OC7C0|x|x|–|x|x|–|–|–|x|x|x|
|Digital 230 V AC<br>Input OC7D0|x|–|–|–|–|–|–|–|–|–|–|
|Encoder/Resolver<br>Option OC7M0|x|x|–|x|x|–|–|–|x|–|–|
|Relay Option<br>OC7R0|x|x|–|x|x|–|–|–|x|x|x|
|Temperature<br>Measurement<br>OC7T0|x|x|x|x|x|x|x|x|x|–|–|
|Temperature &<br>Analog I/O OC7T2|–|–|–|–|–|–|–|–|–|–|x|

_1) Frequency converter_

_2) Inverter module, air-cooled_

_3) Active front-end module, air-cooled_

_4) Inverter module, liquid-cooled_

_5) Active front-end module, liquid-cooled_

_6) Grid converter module, liquid-cooled_

_7) DC/DC converter module, liquid-cooled_

_8) With the Generator application software_

## 1.3 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 products:

- Safety guides, which provide important safety information related to installing iC7 drives.

- Installation guides, which cover the mechanical and electrical installation of drives, or functional extension options.

- Operating guides, which include instructions for control options and other components for the drive.

<span id="page-6"></span>

- Application guides, which provide instructions on setting up the drive for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ , available for download on <u>[www.danfoss.com.](https://www.danfoss.com)</u>

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

- Latest versions of Danfoss product guides are available for download at www.danfoss.com/en/service-and-support/documentation/.

## 1.4 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome. The original language of this guide is English.

**Table 2: Version History**

|**Version**|**Remarks**|
|---|---|
|AQ390830267692, version 1301|Information on configuring Temperature & Analog I/O OC7T2 added.|
|AQ390830267692, version 1201|Updates regarding Encoder/Resolver Option OC7M0 features.|
|AQ390830267692, version 1101|Added information on configurations using digital inputs with PNP, NPN, and Pt100 sen-<br>sors with General Purpose Option OC7C0.<br>Added information on encoder termination and automatic readout of encoder data for<br>Encoder/Resolver Option OC7M0.|
|AQ390830267692, version 1001|Added information on Digital 230 V AC Input OC7D0 option and on linear encoder sup-<br>port for Encoder/Resolver Option OC7M0.|
|AQ390830267692, version 0901|Information on support for more Encoder/Resolver device types added.|
|AQ390830267692, version 0801|Information on support for more Encoder/Resolver device types added.|
|AQ390830267692, version 0701|Information on option slot addressing in systems with modular control and on configur-<br>ing Temperature Measurement OC7T0 added.|
|AQ390830267692, version 0601|Information on configuring General Purpose Option OC7C0 added.<br>Information on support for more Encoder/Resolver device types added.|
|AQ390830267692, version 0501|Information on configuring Relay Option OC7R0 added.|
|AQ390830267692, version 0401|Information on support for SinCos encoders added.|
|AQ390830267692, version 0301|Updates regarding electrical specifications, and the default value and available selections<br>of parameter9.6.6 BiSS/SSI Clock Rate.|
|AQ390830267692, version 0201|Updates regarding Encoder/Resolver Option OC7M0 features.|
|AQ390830267692, version 0101|First version.<br>The information in this version is valid for Encoder/Resolver Option OC7M0 installed<br>in iC7-Automation frequency converters.|

<span id="page-7"></span>
