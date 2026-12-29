# 7.3.2 Control Mode and References

This group contains parameters for configuring the control mode and references for the converter.

## 7.3.2.1 Grid Current Reference P2.2.1.1 Reactive Current Ref.

<span id="page-98"></span>

![](../../_img/p0098-02.png){width=92px}

Set the reactive current reference in % of grid nominal current.

## 7.3.2.2 DC-Link Voltage Reference

## P2.2.2.1 DC-link Voltage Ref. Source No. 2916

Select the source for the DC-link voltage reference. The source of the DC-link voltage reference does not follow the control place selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Parameter</td><td>DC-link voltage reference is taken from parameter <strong>No. 2910</strong>.</td></tr>
<tr><td>1</td><td>Fieldbus</td><td>DC-link voltage reference is taken from fieldbus via parameter <strong>No. 6533</strong>.</td></tr>
<tr><td>3</td><td>Logic Reference</td><td>The reference is obtained from the logic feature.<br>Refer to the MyDrive® Insight Logic Feature Application Guide for configuration information.</td></tr>
</table>
</div>

**P2.2.2.2 DC-link Voltage Ref. No. 2910**

Set the DC-link voltage reference. Select the reference mode with parameter **No. 2888** .

## P2.2.2.3 DC-link Voltage Droop Gain No. 2912

Set the DC-link voltage drooping gain; change of DC voltage reference per (active) current change. Refer to chapter 2.1.1 General Features and the subchapter Paralleling AFEs for additional information regarding DC-link voltage drooping.

**P2.2.2.4 DC-link Voltage Ref. Filter Tc No. 2894** Set the DC-link voltage reference low pass filter time constant.

**P2.2.2.5 DC-link Voltage Ref. Float Filter Tc No. 2895** Filtering time constant of actual grid voltage when floating reference is used.

**P2.2.2.6 DC-link Voltage Ref. Mode No. 2888**

DC-link voltage reference mode selection. This parameter selects the representation of the parameter **DC-link Voltage Reference (No. 2910)** .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>In % of grid nominal voltage rectified value</td><td>DC-link Voltage Reference = √2 * <strong>Grid Nominal Voltage (No. 6537)</strong> * <strong>DC-Link Voltage Ref (No. 2910)</strong></td></tr>
<tr><td>1</td><td>In % of actual rectified grid voltage (floating)</td><td>Dc-Link Voltage Reference = √2 * <strong>Grid Voltage (No. 9040)</strong> * <strong>DC-Link Voltage Ref (No. 2910)</strong></td></tr>
</table>
</div>
