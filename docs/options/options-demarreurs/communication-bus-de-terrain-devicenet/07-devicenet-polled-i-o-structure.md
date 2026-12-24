# 7. DeviceNet Polled I/O Structure

Once the EDS file has been loaded, the DeviceNet Module must be added to the scanner list with parameters shown in the following table:

|**Parameter**|**Value**|
|---|---|
|I/O connection type|Polled|
|Poll receive size|14 bytes|
|Poll transmit size|2 bytes|

Once the soft starter, module and Master have been set up, configured and powered up, the Master will transmit 2 bytes of data to the module and receive 14 bytes of data from the module.

Master > Slave polled I/O output data is as follows:

|**Byte**|**Bit**|**Function**|
|---|---|---|
|0|0|0 = Stop command<br>1 = Start command|
||1|0 = Enable Start or Stop command<br>1 =Quick Stop (i.e. coast to stop)and disable Start command|
||2|0 = Enable Start or Stop command<br>1 = Reset command and disable Start command|
||3 to 7|Reserved|
|1|0 to 1|0 = Use soft starter remote input to select motor set<br>1 = Use primary motor set when starting<sup>1</sup><br>2 = Use secondary motor set when starting<sup>1</sup><br>3 =Reserved|
||2 to 7|Reserved|

1 Ensure that the programmable input is not set to Motor Set Select before using this function.

<span id="page-5"></span>

Slave > Master polled I/O input data is as follows:

|**Byte**|**Bit**|**Function**|**Value**|
|---|---|---|---|
|0|0|Trip|1 = Tripped|
||1|Warning|1 = Warning|
||2|Running|0 = Unknown, not ready, ready to start or tripped<br>1 = Starting,running,stoppingorjogging|
||3|Reserved||
||4|Ready|0 = Start or stop command not acceptable<br>1 = Start or stopcommand acceptable|
||5|Control from Net|1 = Always except in Program mode|
||6|Local/Remote|0 = Local control<br>1 = Remote control|
||7|At reference|1 = Running(full voltage at the motor)|
|1|0 to 7|Status|0 = Unknown (menu open)<br>2 = Starter not ready (restart delay, thermal delay<br>or run simulation)<br>3 = Ready to start (including warning state)<br>4 = Starting or running<br>5 = Soft stopping<br>7 = Trip<br>8 = Jog forward<br>9 = Jogreverse|
|2|0 to 7|Trip/Warningcode|See tripcode table.|
|3|0|Initialised|1 = Phase sequence bit is valid (bit 1) after 1<sup>st</sup><br>start|
||1|Phase sequence|1 = Positive phase sequence detected|
||2 to 7|Reserved||
|4<sup>1</sup>|0 to 7|Motor current(low byte)|Current (A)|
|5<sup>1</sup>|0 to 7|Motor current(high byte)||
|6|0 to 7|Current %FLC(low byte)|Current as a percentage of soft starter FLC setting|
|7|0 to 7|Current %FLC(high byte)|(%)|
|8|0 to 7|% Motor 1 temperature|Motor 1 thermal model|
|9|0 to 7|% Motor 2 temperature|Motor 2 thermal model|
|10|0 to 7|% Power factor|Percentage power factor<br>(100 =power factor of 1)|
|11|0 to 7|Power(low byte)|Power low byte,scaled by power scale|
|12|0 to 3|Power(high nibble)|Power high nibble,scaled by power scale|
||4 to 5|Power scale|0 = Multiply power by 10 to get W<br>1 = Multiply power by 100 to get W<br>2 = Power (kW)<br>3 = Multiply power by10 toget kW|
||6 to 7|Reserved||
|13|0 to 3<br>4 to 7|Digital Input state<br>Reserved|0 = Start (0 = open, 1 = closed)<br>1 = Stop<br>2 = Reset<br>3 = Input A|

1 For models MCD5-0428C and smaller this value will be 10 times greater than the value displayed on the LCP.

<span id="page-6"></span>

### 7.1.1. Trip Codes

|**Code**|**Trip Type **|**MCD 201**|**MCD 202**|**MCD 500**|
|---|---|---|---|---|
|0|No trip||||
|11|Input A trip||||
|20|Motor overload(thermal model)||||
|21|Heatsink overtemperature||||
|23|L1 phase loss||||
|24|L2 phase loss||||
|25|L3phase loss||||
|26|Current imbalance||||
|28|Instantaneous overcurrent||||
|29|Undercurrent||||
|50|Power loss/Power circuit||||
|54|Phase sequence||||
|55|Frequency (Mains supply)||||
|60|Unsupported option (function not available in<br>inside delta)||||
|61|FLC too high (FLC out of range)||||
|62|Parameter out of Range||||
|70|Miscellaneous||||
|75|Motor thermistor||||
|101|Excess start time||||
|102|Motor connection||||
|104|Internal fault x (where x is the fault code detailed<br>in the table below).||||
|113|Starter communication (between module and soft<br>starter)||||
|114|Network communication (between module and<br>network)||||
|115|L1-T1 shorted||||
|116|L2-T2 shorted||||
|117|L3-T3 shorted||||
|119<br>|Time-overcurrent (Bypass overload)||||
|121|Battery/clock||||
|122|Thermistor circuit||||

For MCD 500, time-overcurrent protection is only available on internally bypassed models.

The table below details the internal fault code associated with trip code 104.

|**Internal**<br>**fault**|**Message displayed on the LCP**|
|---|---|
|70 ~ 72|Current Read Err Lx|
|73|Power On in Simulation mode|
|74 ~ 76|Motor connection Tx|
|77 ~ 79|Firingfail SCRx|
|80 ~ 82|VZC Fail Px|
|83|Low Control Volts|
|84 ~ 98|Internal fault X<br>Contactyour local supplier with the fault code(X).|

<span id="page-7"></span>
