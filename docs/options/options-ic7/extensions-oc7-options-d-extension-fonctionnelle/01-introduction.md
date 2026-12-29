# 1 Introduction

## 1.1 Purpose of the Operating Guide

This operating guide provides information for safe installation, commissioning, and operation of functional extensions used with iC7 drives.

This guide is intended for use by qualified personnel only. Read and follow the operating instructions to use the drive safely and professionally, and pay particular attention to the safety instructions and general warnings. Keep this operating guide available with the drive at all times.

## 1.2 Option Compatibility

See <u>Table 1 for information on which functional extension option the different iC7 drives support. The table only includes the</u> functional extensions options included in this operating guide. For information on other functional extension options, such as Voltage Measurement Option OC7V0 or ATEX Temperature Monitor OC7T1, refer to the operating guide of the option in question.

**Table 1: Supported Options for iC7 Series Drives and Power Converters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Option</strong></th><th colspan="4"><strong>iC7-Automation</strong></th><th colspan="2"><strong>iC7-Marine</strong></th><th colspan="3"><strong>iC7-Hybrid</strong></th><th><strong>iC7-Aqua</strong></th><th><strong>iC7-HVACR</strong></th></tr>
<tr><td><strong>FC</strong><sup>(1)(1)</sup></td><td><strong>INU</strong><sup>(2)(2)</sup></td><td><strong>AFE</strong><sup>(3)(3)</sup></td><td><strong>Enclosed drives</strong></td><td><strong>INU</strong><sup>(4)(4)</sup></td><td><strong>AFE</strong><sup>(5)</sup></td><td><strong>GC</strong><sup>(6)</sup></td><td><strong>DC/DC</strong><sup>(7)</sup></td><td><strong>INU</strong><sup>(4)(8)</sup></td><td><strong>FC</strong><sup>(1)</sup></td><td><strong>FC</strong><sup>(1)</sup></td></tr>
<tr><td>General Purpose I/O OC7C0</td><td>x</td><td>x</td><td>–</td><td>x</td><td>x</td><td>–</td><td>–</td><td>–</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Digital 230 V AC Input OC7D0</td><td>x</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Encoder/Resolver Option OC7M0</td><td>x</td><td>x</td><td>–</td><td>x</td><td>x</td><td>–</td><td>–</td><td>–</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Relay Option OC7R0</td><td>x</td><td>x</td><td>–</td><td>x</td><td>x</td><td>–</td><td>–</td><td>–</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Temperature Measurement OC7T0</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Temperature &amp; Analog I/O OC7T2</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>x</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th></tr>
<tr><td>AQ390830267692, version 1301</td><td>Information on configuring Temperature &amp; Analog I/O OC7T2 added.</td></tr>
<tr><td>AQ390830267692, version 1201</td><td>Updates regarding Encoder/Resolver Option OC7M0 features.</td></tr>
<tr><td>AQ390830267692, version 1101</td><td>Added information on configurations using digital inputs with PNP, NPN, and Pt100 sen-sors with General Purpose Option OC7C0.<br>Added information on encoder termination and automatic readout of encoder data for Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>AQ390830267692, version 1001</td><td>Added information on Digital 230 V AC Input OC7D0 option and on linear encoder sup-port for Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>AQ390830267692, version 0901</td><td>Information on support for more Encoder/Resolver device types added.</td></tr>
<tr><td>AQ390830267692, version 0801</td><td>Information on support for more Encoder/Resolver device types added.</td></tr>
<tr><td>AQ390830267692, version 0701</td><td>Information on option slot addressing in systems with modular control and on configur-ing Temperature Measurement OC7T0 added.</td></tr>
<tr><td>AQ390830267692, version 0601</td><td>Information on configuring General Purpose Option OC7C0 added.<br>Information on support for more Encoder/Resolver device types added.</td></tr>
<tr><td>AQ390830267692, version 0501</td><td>Information on configuring Relay Option OC7R0 added.</td></tr>
<tr><td>AQ390830267692, version 0401</td><td>Information on support for SinCos encoders added.</td></tr>
<tr><td>AQ390830267692, version 0301</td><td>Updates regarding electrical specifications, and the default value and available selections of parameter 9.6.6 BiSS/SSI Clock Rate.</td></tr>
<tr><td>AQ390830267692, version 0201</td><td>Updates regarding Encoder/Resolver Option OC7M0 features.</td></tr>
<tr><td>AQ390830267692, version 0101</td><td>First version.<br>The information in this version is valid for Encoder/Resolver Option OC7M0 installed<br>in iC7-Automation frequency converters.</td></tr>
</table>
</div>

<span id="page-7"></span>
