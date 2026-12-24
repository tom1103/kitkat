# 1 Introduction

## 1.1 Purpose of this Operating Guide

This operating guide provides information on the functional safety features of the iC7 drives and is targeted at users already familiar with the Danfoss iC7 series. It is intended as a supplement to the drive-specific guides.

The guide includes instructions on how to verify that the built-in functional safety features are active, and about configuring the safety features.

## 1.2 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 series products:

- Safety guides, which provide important safety information related to installing iC7 series drives and power converters.

- Installation guides, which cover the mechanical and electrical installation of drives, power converters, or functional extension options.

- Design guides, which provide technical information to understand the capabilities of the iC7 series drives or power converters for integration into motor control and monitoring systems.

- Operating guides, which include instructions for control options, and other components for the drive.

- Application guides, which provide instructions on setting up the drive or power converter for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives or power converters, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ [, available for download on www.danfoss.com.](https://www.danfoss.com)

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

[Latest versions of Danfoss product guides are available for download at https://www.danfoss.com/en/service-and-support/](https://www.danfoss.com/en/service-and-support/documentation/) <u>[documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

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

<span id="page-6"></span>

**Table 1: Abbreviations Related to Functional Safety -** (continued)

|**Abbreviation**|**Reference**|**Description**|
|---|---|---|
|SIL|EN IEC 61508-4|Safety Integrity Level|
|STO|EN IEC 61800-5-2|Safe Torque Off|
|SS1|EN IEC 61800-5-2|Safe Stop 1|

## 1.4 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

|**Version**|**Remarks**|
|---|---|
|AQ540338948377, version 0101|First release.|

<span id="page-7"></span>
