# 6. Module and Network LEDs

The Module LED indicates the condition of the power supply and module operation.

The Network LED indicates status of the communication link between the DeviceNet Module and the network Master.

![](_img/p0003-11.png){width=115px}

<span id="page-4"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED</strong></th><th><strong>State</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="4">(Module)</td><td>Off</td><td>Network power off</td></tr>
<tr><td>Green</td><td>Normal operation</td></tr>
<tr><td>Red</td><td>Unrecoverable fault</td></tr>
<tr><td>Red/Green flashing</td><td>Self Test mode</td></tr>
<tr><td rowspan="6">(Network)</td><td>Off</td><td>Duplicate MAC ID test has not been completed</td></tr>
<tr><td>Green flashing</td><td>Online but no connection with Master</td></tr>
<tr><td>Green</td><td>Online and allocated to a Master</td></tr>
<tr><td>Red flashing</td><td>One or more timed out I/O connections</td></tr>
<tr><td>Red</td><td>Failed communication between module and Master</td></tr>
<tr><td>Red/Green flashing</td><td>Communication faulted and received an Identity communication faulted request</td></tr>
</table>
</div>

#### N.B.!:

When a communications failure occurs, the soft starter may trip if the Communication Timeout parameter for the network is set greater than zero. When communication is restored, the soft starter must be reset.
