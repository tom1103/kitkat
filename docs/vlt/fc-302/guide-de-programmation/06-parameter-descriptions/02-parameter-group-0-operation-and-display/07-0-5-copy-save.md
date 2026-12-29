# 6.2.7 0-5* Copy/Save

Copy parameters from and to the LCP. Use these parameters for saving and copying setups from 1 drive to another.

## 0-50 LCP Copy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No copy</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No copy</td><td></td></tr>
<tr><td>[1]</td><td>All to LCP</td><td>Copies all parameters in all setups from the drive memory to the LCP memory.</td></tr>
<tr><td>[2]</td><td>All from LCP</td><td>Copies all parameters in all setups from the LCP memory to the drive memory.</td></tr>
</table>
</div>

<span id="page-68"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Size indep. from LCP</td><td>Copy only the parameters that are independent of the motor size. This selection can be used to program several drives with the same function without disturbing motor data.</td></tr>
<tr><td>[4]</td><td>File from MCO to LCP</td><td>Copy the MCO file to the LCP memory.</td></tr>
<tr><td>[5]</td><td>File from LCP to MCO</td><td>Copy the MCPO file from the LCP memory to MCO.</td></tr>
<tr><td>[6]</td><td>Data from DYN to LCP</td><td></td></tr>
<tr><td>[7]</td><td>Data from LCP to DYN</td><td></td></tr>
<tr><td>[9]</td><td>Safety Par. from LCP</td><td>Copy the safety parameters from the LCP to the drive memory.</td></tr>
<tr><td>[10]</td><td>Delete LCP copy data</td><td>Use to delete the copy after the transfer is complete.</td></tr>
<tr><td>[11]</td><td>Security to LCP</td><td>Copy only the Security Configuration File to the LCP.</td></tr>
<tr><td>[12]</td><td>Security from LCP</td><td>NOTE: This option requires an authorized account with permission to update.<br>Update the Security Configuration File from the LCP.</td></tr>
<tr><td>[13]</td><td>Security&amp;Params to LCP</td><td>Create a backup of the Security Configuration File and all the application parameters to the LCP.</td></tr>
<tr><td>[14]</td><td>Security&amp;Params from LCP</td><td>Copies the Security Configuration File and all the application parameters from the LCP.</td></tr>
</table>
</div>

## 0-51 Set-up Copy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No copy</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No copy</td><td>No function.</td></tr>
<tr><td>[1]</td><td>Copy to set-up 1</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 1.</td></tr>
<tr><td>[2]</td><td>Copy to set-up 2</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 2.</td></tr>
<tr><td>[3]</td><td>Copy to set-up 3</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 3.</td></tr>
<tr><td>[4]</td><td>Copy to set-up 4</td><td>Copies all parameters in the present programming setup (defined in parameter 0-11 Edit Set-up) to set-up 4.</td></tr>
<tr><td>[9]</td><td>Copy to all</td><td>Copies the parameters in the present setup to each of the setups 1 to 4.</td></tr>
</table>
</div>
