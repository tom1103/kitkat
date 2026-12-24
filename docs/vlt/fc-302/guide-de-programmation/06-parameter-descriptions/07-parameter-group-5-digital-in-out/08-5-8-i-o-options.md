# 6.7.8 5-8* I/O Options

NOTE: This parameter group is only available in FC 302.

<span id="page-269"></span>

## 5-80 AHF Cap Reconnect Delay

|**Default value:**|25 s|**Parameter type:**|Range,|1 - 120 s|
|---|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|True||

Guarantees a minimum off-time for the capacitors. The timer starts once the AHF capacitor disconnects and has to expire before the output is allowed to be on again. It only turns on again if the drive power is 20–30%.
