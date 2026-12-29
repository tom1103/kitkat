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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Reference</strong></th><th><strong>Description</strong></th></tr>
<tr><td>FIT</td><td>–</td><td>Failure in time.<br>1 FIT corresponds to a failure per 1E9 hours of operation.</td></tr>
<tr><td>HFT</td><td>EN IEC 61508-4</td><td>Hardware fault tolerance: HFT = n means that n+1 faults could cause a loss of the safety function.</td></tr>
<tr><td>PFH</td><td>EN IEC 61508-4</td><td>Probability of dangerous failures per hour.<br>Consider this value if the safety device is operated in high demand or continuous mode of operation, where the frequency of de-mands for operation made on a safety-related system is greater than 1 per year.</td></tr>
<tr><td>PFD</td><td>EN IEC 61508-4</td><td>Average probability of failure on demand, value used for low de-mand operation.</td></tr>
<tr><td>PL</td><td>EN ISO 13849-1</td><td>Discrete level used to specify the ability of safety-related parts of control systems to perform a safety function under foreseeable conditions. Levels divided into a to e.</td></tr>
<tr><td>PLr</td><td>EN ISO 13849-1</td><td>Required performance level (the required performance level for a particular safety function).</td></tr>
</table>
</div>

<span id="page-6"></span>

**Table 1: Abbreviations Related to Functional Safety -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Reference</strong></th><th><strong>Description</strong></th></tr>
<tr><td>SIL</td><td>EN IEC 61508-4</td><td>Safety Integrity Level</td></tr>
<tr><td>STO</td><td>EN IEC 61800-5-2</td><td>Safe Torque Off</td></tr>
<tr><td>SS1</td><td>EN IEC 61800-5-2</td><td>Safe Stop 1</td></tr>
</table>
</div>

## 1.4 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th></tr>
<tr><td>AQ540338948377, version 0101</td><td>First release.</td></tr>
</table>
</div>

<span id="page-7"></span>
