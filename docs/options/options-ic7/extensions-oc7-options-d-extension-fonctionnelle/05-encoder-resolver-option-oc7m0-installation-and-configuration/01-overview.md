# 5.1 Overview

The OC7M0 Encoder/Resolver option supports various speed/position feedback or reference devices, including rotary and linear encoders, with the same signals and protocols. For detailed information on linear encoders, see <u>5.7.1 Overview.</u> It also has a TTL encoder output, which can be used to represent the position of device 1, virtual master, or position values such as Demanded or Actual Position provided by the drive. There are 4 tracks (A, B, Z, and D) which can be configured for the connection of 1 or 2 devices in different combinations. Valid combinations of devices are listed in <u>Table 5. If an invalid combination is selected, the control</u> panel and MyDrive® Insight show a pop-up message about the incompatibility of the selected devices.

**Table 5: Encoder/Resolver Interface Configurations**

|**Device 1 (parameter**9.4.3 Interface<br>Configuration for Device 1**)**|**Device 2 (parameter**9.4.6 Interface Configuration for Device 2**)**|
|---|---|
|Disabled|Virtual encoder output on A and B|
|Incremental encoder on A and B|l<br>Disabled<br>l<br>Incremental (TTL) encoder on Z and D<br>l<br>Virtual output on Z and D|
|Incremental encoder on A, B, and Z|Disabled|
|Resolver on A and B|l<br>Disabled<br>l<br>Incremental (TTL) encoder on Z and D<br>l<br>Device 1 mirrored as output on Z and D<br>l<br>Virtual output on Z and D|
|SinCos encoder on A and B|l<br>Disabled<br>l<br>Incremental (TTL) encoder on Z and D<br>l<br>Device 1 mirrored as output on Z and D<br>l<br>Virtual output on Z and D|
|SinCos encoder an A, B, and Z|Disabled|
|SSI absolute encoder on Z and D|l<br>Disabled<br>l<br>Incremental encoder on A and B<br>l<br>Resolver on A and B<br>l<br>SinCos encoder on A and B<br>l<br>Device 1 mirrored as output on A and B<br>l<br>Virtual output on A and B|
|SSI absolute encoder on Z and D with incre-<br>mental or SinCos track on A and B|Disabled|
|EnDat absolute encoder on Z and D|l<br>Disabled<br>l<br>Incremental encoder on A and B<br>l<br>Resolver on A and B<br>l<br>SinCos encoder on A and B<br>l<br>Device 1 mirrored as output on A and B<br>l<br>Virtual output on A and B|
|EnDat absolute encoder on Z and D with in-<br>cremental or SinCos track on A and B|Disabled|
|HIPERFACE® absolute encoder on A, B, and<br>D|Disabled|

<span id="page-17"></span>

**Table 5: Encoder/Resolver Interface Configurations -** (continued)

|**Device 1 (parameter**9.4.3 Interface<br>Configuration for Device 1**)**|**Device 2 (parameter**9.4.6 Interface Configuration for Device 2**)**|
|---|---|
|HIPERFACE DSL® absolute encoder on D|l<br>Disabled<br>l<br>Incremental encoder on A and B<br>l<br>Incremental encoder on A, B, and Z<br>l<br>SinCos encoder on A and B<br>l<br>SinCos encoder on A, B, and Z<br>l<br>Device 1 mirrored as output on A and B<br>l<br>Virtual output on A and B|
|BiSS absolute encoder on Z and D|l<br>Disabled<br>l<br>Incremental encoder on A and B<br>l<br>Resolver on A and B<br>l<br>SinCos encoder on A and B<br>l<br>Device 1 mirrored as output on A and B<br>l<br>Virtual output on A and B|
|BiSS absolute encoder on Z and D with in-<br>cremental or SinCos track on A and B|Disabled|

NOTE: Supported signals for incremental encoder are:

- TTL differential

- TTL single line

- HTL differential

- HTL single line

Adjustable encoder voltage supply is available 5–24 V with the possibility of feedback enabling monitoring and compensation for cable voltage drop. The voltage level is set with parameter 9.4.1 Encoder Supply Voltage.

**NOTICE**

Voltage can be up to 24 V. Setting the voltage too high can damage the connected encoder.

Resolver supply/excitation is available with adjustable voltage and frequency by parameters 9.7.1 Excitation Voltage and 9.7.2 Excitation Frequency.
