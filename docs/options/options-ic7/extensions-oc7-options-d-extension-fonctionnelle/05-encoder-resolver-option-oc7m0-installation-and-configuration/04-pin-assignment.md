# 5.4 Pin Assignment

The Plug detect feature, which monitors that pins 11 and 13 are connected, detects the unintentional disconnection of the plug connector.

**NOTICE**

If the Plug detect connection is missing while the interface is activated (parameter 9.4.3 Interface Configuration for Device 1 ≠ “Disabled”), the drive generates a fault.

l The fault is generated only when switching to closed-loop operation, not when selecting an encoder.

l The plug connector is delivered without a connection between pin 11 and 13.

**Table 10: Pin Assignment and Function for Encoder/Resolver Option OC7M0**

|**Numbering**|**Functions**|**Numbering**|**Functions**|
|---|---|---|---|
|1|Resolver Excitation -|2|Resolver Excitation +|
|3|GND|4|Ch. D- (TTL, RS-485, HIPERFACE DSL®)|
|5|GND|6|Ch. D+ (TTL, RS-485, HIPERFACE DSL®)|
|7|Encoder Supply Sensor -|8|Ch. Z- (TTL, HTL, RS-485, R-)|
|9|Encoder Supply Sensor +|10|Ch. Z+ (TTL, HTL, RS-485, R+)|
|11|Plug Detect - (GND)|12|Ch. B- (TTL, HTL, RS-485, Analog B-)|
|13|Plug Detect +|14|Ch. B+ (TTL, HTL, RS-485, Analog B+)|
|15|Encoder Supply - (GND)|16|Ch. A- (TTL, HTL, RS-485, Analog A-)|
|17|Encoder Supply +|18|Ch. A+ (TTL, HTL, RS-485, Analog A+)|
