# 8. Parameter Object

The DeviceNet Module supports parameter objects through explicit messaging.  Soft starter parameters can be uploaded (written) and downloaded (read) using DeviceNet management software.  When the DeviceNet Module is powered up, it automatically obtains parameter information from the soft starter.

|**Detail**|**Value(Hex)**|**Comment**|
|---|---|---|
|Class|0F|Parameter object address|
|Instance|1 ~ xxx|xxx = maximum soft starterparameter number|
|Attribute ID|01|Always 0x01|
|Get Service|0E|Read single soft starterparameter value|
|Set Service|10|Write single soft starterparameter value|

#### N.B.!:

Only available on MCD 500 soft starters.  For parameter details, see the soft starter User Manual.

<span id="page-8"></span>
