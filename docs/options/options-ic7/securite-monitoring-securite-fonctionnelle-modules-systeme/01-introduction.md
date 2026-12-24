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

|**Abbreviation**|**Reference**|**Description**|
|---|---|---|
|FIT|–|Failure in time.<br>1 FIT corresponds to a failure per 1E9 hours of operation.|
|HFT|EN IEC 61508-4|Hardware fault tolerance: HFT = n means that n+1 faults could<br>cause a loss of the safety function.|
|PFH|EN IEC 61508-4|Probability of dangerous failures per hour.<br>Consider this value if the safety device is operated in high demand<br>or continuous mode of operation, where the frequency of de-<br>mands for operation made on a safety-related system is greater<br>than 1 per year.|
|PFD|EN IEC 61508-4|Average probability of failure on demand, value used for low de-<br>mand operation.|
|PL|EN ISO 13849-1|Discrete level used to specify the ability of safety-related parts of<br>control systems to perform a safety function under foreseeable<br>conditions. Levels divided into a to e.|
|PLr|EN ISO 13849-1|Required performance level (the required performance level for a<br>particular safety function).|
|SIL|EN IEC 61508-4|Safety Integrity Level|
|STO|EN IEC 61800-5-2|Safe Torque Off|
|SS1|EN IEC 61800-5-2|Safe Stop 1|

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

|**Version**|**Remarks**|**Hardware and software versions**|
|---|---|---|
|AQ477043679710,<br>version 0203|Updates regarding functional tests.|l<br>136B4311 (Advanced safety unit): Board version 0.4.2 (revision<br>B) or later, firmware version 4.8.0 or later.|
|AQ477043679710,<br>version 0202|Minor updates regarding Safe Torque Off.|l<br>139Z9478 (Safety interface board): Board version 0.03.01<br>(revision C) or later, firmware version 4.8.0 or later|
|AQ477043679710,<br>version 0201|Added information about parallel con-<br>nected power units and PROFIsafe.<br>Minor updates in 3.2<br>Functional Safety Sys-<br>tem Description<br>, 3.3.6<br>STO Feedback<br>,6.1<br>In-<br>stallation for System Modules with +BEF2<br>,<br>9.1<br>Overview of Functional Tests<br>, 11.1<br>Func-<br>tional Safety Standards and Performance<br>,<br>and 11.2.1<br>Digital Inputs, Outputs, and Aux-<br>iliary Voltages<br>.|l<br>139Z9493 (Driver board): revision H or later.<br>l<br>139Z9617 (Driver board): revision B or later.<br>l<br>70CVB02084 (Driver board): revision F.1 or later.<br>l<br>139Z9562 (Measurement board): revision E or later.<br>l<br>70CVB02078 (Measurement board): revision F or later.|
|AQ477043679710,<br>version 0102|First release.<br>The information in this version is valid for<br>iC7-Automation air-cooled system mod-<br>ules, iC7-Hybrid liquid-cooled system mod-<br>ules, and iC7-Marine liquid-cooled system<br>modules.|l<br>136B4311 (Advanced safety unit): Board version 0.4.2 (revision<br>B) or later, firmware version 3.1.0 or later.<br>l<br>139Z9478 (Safety interface board): Board version 0.03.01<br>(revision C) or later, firmware version 3.1.0 or later<br>l<br>139Z9493 (Driver board): revision H or later.<br>l<br>139Z9617 (Driver board): revision B or later.<br>l<br>70CVB02084 (Driver board): revision F.1 or later.<br>l<br>139Z9562 (Measurement board): revision E or later.<br>l<br>70CVB02078 (Measurement board): revision F or later.|

<span id="page-10"></span>
