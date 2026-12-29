# 8.10 EMC

## 8.10.1 EMC Compliance Levels

The drives are designed and tested to comply with relevant EMC standards. The performance level depends on the actual drive and selected EMC compliance level.

**NOTICE**

According to the EMC Directive, a product is defined as a combination of several types of equipment, and/or components combined, designed and/or put together by the same person (product manufacturer) intended to be placed on the market for distribution as a single functional unit for an end user and intended to be installed and operated together to perform a specific task.

The EMC directive applies to products and installations, but in case the installation is built up of CE-marked products, the installation can also be considered compliant with the EMC directive. Installations are not CE-marked.

According to the EMC Directive, as a manufacturer of products is responsible for obtaining the essential requirements of the EMC directive and attaching the CE mark. For products involving load sharing and other DC terminals, Danfoss can only ensure compliance with the EMC Directive when combinations of Danfoss products are connected as described in the technical documentation.

If any third-party products are connected to the load share or other DC terminals on the drives, Danfoss cannot guarantee that the EMC requirements are fulfilled.

If installed in residential environments, and not compliant to category C1, the drive may not provide adequate protection to radio reception in such locations. In such cases, supplementary mitigation measures might be required, for example, the use of shielding or increasing the distance between affected products.

If not compliant to category C1 or C2, the drive must not be installed in a public low-voltage network, which supplies residential premises. Radio frequency interference can be expected if used on such a network. Follow the instructions for installation given in the product-specific installation guide.

If the RFI filters of the drive are disabled, the drive fulfills category C4. In this case, the drive is intended to be used in an installation powered by a supply which does not radiate, for example, a dedicated transformer or generator, or low-voltage underground lines. If guidelines for installation are not followed carefully, radio frequency interference can be expected.

## 8.10.2 Emission Requirements

According to the EMC product standard for variable frequency drives, EN/IEC 61800-3, the EMC requirements depend on the intended use of the drive. Four categories are defined in the EMC product standard. The definitions of the 4 compliance classes are given in <u>Table 58.</u>

<span id="page-80"></span>

**Table 58: Compliance Class and Intended Use of the Drive**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Compliance class</strong></th><th><strong>Intended use of the drive</strong></th></tr>
<tr><td>C1</td><td>Drives installed in the 1st environment (home and office) with a supply voltage less than 1000 V.</td></tr>
<tr><td>C2</td><td>Drives installed in the 1st environment (home and office) with a supply voltage less than 1000 V, which are neither plug-in nor movable and are intended for installation and commissioning by a professional.</td></tr>
<tr><td>C3</td><td>Drives installed in the 2nd environment (industrial) with a supply voltage lower than 1000 V.</td></tr>
<tr><td>C4</td><td>Drives installed in the 2nd environment (industrial) with a supply voltage equal to or above 1000 V or rated current equal to or above 400 A or intended for use in complex systems.</td></tr>
</table>
</div>

The drives are designed to comply with 1 of the following 4 categories, defined in the EMC product standard, EN/IEC 61800-3.

**Table 59: EMC Emission Compliance Levels at Maximum Motor Cable Length**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="4"><strong>EMC category (model code)</strong></th><th rowspan="4"><strong>Frame</strong></th><th colspan="6"><strong>EN/IEC 61800-3 compliance class</strong></th></tr>
<tr><td colspan="3"><strong>Conducted emission</strong></td><td colspan="3"><strong>Radiated emission</strong></td></tr>
<tr><td><strong>C1</strong></td><td><strong>C2</strong></td><td><strong>C3</strong></td><td><strong>C1</strong></td><td><strong>C2</strong></td><td><strong>C3</strong></td></tr>
<tr><td colspan="6"><strong>Cable length [m (ft)]</strong></td></tr>
<tr><td>F1 – Combined C1 and C2 filter</td><td>Fx02–Fx08</td><td>50 (164)</td><td>150 (492)</td><td>150 (492)</td><td>No</td><td>Yes</td><td>Yes</td></tr>
<tr><td rowspan="2">F2 – C2 filter</td><td>Fx02–Fx08</td><td>–</td><td>150 (492)</td><td>150 (492)</td><td>No</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Fx09–Fx12</td><td>–</td><td>150 (492)</td><td>150 (492)</td><td>No</td><td>Yes</td><td>Yes</td></tr>
<tr><td rowspan="3">F3 – C3 filter</td><td>Fx02–Fx05</td><td>–</td><td>–</td><td>250 (820)</td><td>No</td><td>No</td><td>Yes</td></tr>
<tr><td>Fx06–Fx08</td><td>–</td><td>–</td><td>300 (984)</td><td>No</td><td>No</td><td>Yes</td></tr>
<tr><td>Fx09–Fx12</td><td>–</td><td>–</td><td>150 (492)</td><td>No</td><td>No</td><td>Yes</td></tr>
</table>
</div>

The EMC compliance levels are tested under the following conditions:

- The drive (with options if relevant)

- Shielded control and communication cables

- External control with digital I/O and analog control

- Single motor connected with shielded cable: Lapp Ölflex Classic 100CY (single cable) for Fx02–Fx08, and Helukabel Top Serv 109 for Fx09–Fx12

- Standard drive settings

For frames Fx02–Fx08 emission levels are measured with a single motor cable, and do not apply for parallel motor cables. Using cables that are longer than the specified maximum length can result in exceeding emission level limits.

## 8.10.3 Immunity Requirements

The frequency converters are specified and tested to comply with industrial requirements for electromagnetic immunity. Compliance with domestic limits is fulfilled with a safety margin, as the immunity requirements are lower than for industrial installations.

<span id="page-81"></span>
