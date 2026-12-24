# 6. Module and Network LEDs

The Module LED indicates the condition of the power supply and module operation.

The Network LED indicates status of the communication link between the DeviceNet Module and the network Master.

![](_img/p0003-11.png){width=115px}

<span id="page-4"></span>

|**LED**|**State**|**Description**|
|---|---|---|
||Off|Networkpower off|
|(Module)|Green|Normal operation|
||Red|Unrecoverable fault|
||Red/Green flashing|Self Test mode|
||Off|Duplicate MAC ID test has not been completed|
|(Network)|Green flashing|Online but no connection with Master|
||Green|Online and allocated to a Master|
||Red flashing|One or more timed out I/O connections|
||Red|Failed communication between module and Master|
||Red/Green flashing|Communication faulted and received an Identity<br>communication faulted request|

#### N.B.!:

When a communications failure occurs, the soft starter may trip if the Communication Timeout parameter for the network is set greater than zero. When communication is restored, the soft starter must be reset.
