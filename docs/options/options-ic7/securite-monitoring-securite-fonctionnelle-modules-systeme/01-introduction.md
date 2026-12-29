# 1 Introduction

## 1.1 Purpose of this Operating Guide

This operating guide provides information on the functional safety features of the iC7 system modules and enclosed drives, and is targeted at users already familiar with the Danfoss iC7 series. It is intended as a supplement to the drive-specific guides.

The guide includes instructions on how to verify that the built-in functional safety features are active, and about configuring the safety features.

## 1.2 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 products:

- Safety guides, which provide important safety information related to installing iC7 drives.

- Installation guides, which cover the mechanical and electrical installation of drives, or functional extension options.

- Operating guides, which include instructions for control options and other components for the drive.

- Application guides, which provide instructions on setting up the drive for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ [, available for download on www.danfoss.com.](https://www.danfoss.com)

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

Latest versions of Danfoss product guides are available for download at www.danfoss.com/en/service-and-support/documentation/.

## 1.3 Abbreviations

**Table 1: Abbreviations Related to Functional Safety**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Reference</strong></th><th><strong>Description</strong></th></tr>
<tr><td>FIT</td><td>–</td><td>Failure in time.<br>1 FIT corresponds to a failure per 1E9 hours of operation.</td></tr>
<tr><td>HFT</td><td>EN IEC 61508-4</td><td>Hardware fault tolerance: HFT = n means that n+1 faults could cause a loss of the safety function.</td></tr>
<tr><td>PFH</td><td>EN IEC 61508-4</td><td>Probability of dangerous failures per hour.<br>Consider this value if the safety device is operated in high demand or continuous mode of operation, where the frequency of de-mands for operation made on a safety-related system is greater than 1 per year.</td></tr>
<tr><td>PFD</td><td>EN IEC 61508-4</td><td>Average probability of failure on demand, value used for low de-mand operation.</td></tr>
<tr><td>PL</td><td>EN ISO 13849-1</td><td>Discrete level used to specify the ability of safety-related parts of control systems to perform a safety function under foreseeable conditions. Levels divided into a to e.</td></tr>
<tr><td>PLr</td><td>EN ISO 13849-1</td><td>Required performance level (the required performance level for a particular safety function).</td></tr>
<tr><td>SIL</td><td>EN IEC 61508-4</td><td>Safety Integrity Level</td></tr>
<tr><td>STO</td><td>EN IEC 61800-5-2</td><td>Safe Torque Off</td></tr>
<tr><td>SS1</td><td>EN IEC 61800-5-2</td><td>Safe Stop 1</td></tr>
</table>
</div>

<span id="page-8"></span>

## 1.4 Trademarks

PROFIBUS® and PROFINET® are registered trademarks of PROFIBUS and PROFINET International (PI).

PROFIdrive® is a registered trademark licensed by PROFIBUS and PROFINET International (PI). PROFIsafe® is a registered trademark licensed by PROFIBUS and PROFINET International (PI).

## 1.5 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

|**Version**|**Remarks**|**Hardware and software versions**|
|---|---|---|
|AQ477043679710,<br>version 0601|Added a new driver board.|l<br>136B4311 (Advanced safety unit): Board version 0.4.2 (revision<br>B) or later, firmware version 4.8.0 or later.<br>l<br>139Z9478 (Safety interface board): Board version 0.03.01<br>(revision C) or later, firmware version 4.8.0 or later<br>l<br>139Z9493 (Driver board): revision H or later.<br>l<br>139Z9617 (Driver board): revision B or later.<br>l<br>139Z9678 (Driver board): revision B or later.<br>l<br>70CVB02084 (Driver board): revision F.1 or later.<br>l<br>139Z9562 (Measurement board): revision E or later.<br>l<br>70CVB02078 (Measurement board): revision F or later.<br>l<br>139Z9605 (Driver board): revision 0002 or later.<br>l<br>139Z9820 (Driver board): revision 0001 or later.<br>l<br>139Z9823 (Driver board): revision 0001 or later.|
|AQ477043679710,<br>version 0501|Added a new driver board and a UL safety<br>standard.|l<br>136B4311 (Advanced safety unit): Board version 0.4.2 (revision<br>B) or later, firmware version 4.8.0 or later.|
|AQ477043679710,<br>version 0401|Updated specifications for environmental<br>conditions. Updated EU safety standards.|l<br>139Z9478 (Safety interface board): Board version 0.03.01<br>(revision C) or later, firmware version 4.8.0 or later<br>|
|AQ477043679710,<br>version 0301|Updates regarding drive replacement and<br>user authentication for modifying func-<br>tional safety settings in MyDrive® Insight.|l<br>139Z9493 (Driver board): revision H or later.<br>l<br>139Z9617 (Driver board): revision B or later.<br>l<br>139Z9678 (Driver board): revision B or later.<br>l<br>70CVB02084 (Driver board): revision F.1 or later.<br>l<br>139Z9562 (Measurement board): revision E or later.<br>l<br>70CVB02078 (Measurement board): revision F or later.<br>l<br>139Z9605 (Driver board): revision 0002 or later.<br>l<br>139Z9820 (Driver board): revision 0001 or later.|

<span id="page-9"></span>

**Table 2: Version History -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th><th><strong>Hardware and software versions</strong></th></tr>
<tr><td>AQ477043679710, version 0203</td><td>Updates regarding functional tests.</td><td rowspan="3">• 136B4311 (Advanced safety unit): Board version 0.4.2 (revision B) or later, firmware version 4.8.0 or later.<br>• 139Z9478 (Safety interface board): Board version 0.03.01 (revision C) or later, firmware version 4.8.0 or later<br>• 139Z9493 (Driver board): revision H or later.<br>• 139Z9617 (Driver board): revision B or later.<br>• 70CVB02084 (Driver board): revision F.1 or later.<br>• 139Z9562 (Measurement board): revision E or later.<br>• 70CVB02078 (Measurement board): revision F or later.</td></tr>
<tr><td>AQ477043679710, version 0202</td><td>Minor updates regarding Safe Torque Off.</td></tr>
<tr><td>AQ477043679710, version 0201</td><td>Added information about parallel con-nected power units and PROFIsafe.<br>Minor updates in 3.2 Functional Safety Sys-tem Description, 3.3.6 STO Feedback, 6.1 In-stallation for System Modules with +BEF2, 9.1 Overview of Functional Tests, 11.1 Func-tional Safety Standards and Performance, and 11.2.1 Digital Inputs, Outputs, and Aux-iliary Voltages.</td></tr>
<tr><td>AQ477043679710, version 0102</td><td>First release.<br>The information in this version is valid for iC7-Automation air-cooled system mod-ules, iC7-Hybrid liquid-cooled system mod-ules, and iC7-Marine liquid-cooled system modules.</td><td>• 136B4311 (Advanced safety unit): Board version 0.4.2 (revision B) or later, firmware version 3.1.0 or later.<br>• 139Z9478 (Safety interface board): Board version 0.03.01 (revision C) or later, firmware version 3.1.0 or later<br>• 139Z9493 (Driver board): revision H or later.<br>• 139Z9617 (Driver board): revision B or later.<br>• 70CVB02084 (Driver board): revision F.1 or later.<br>• 139Z9562 (Measurement board): revision E or later.<br>• 70CVB02078 (Measurement board): revision F or later.</td></tr>
</table>
</div>

<span id="page-10"></span>
