# Group 5.35 Signal Converter

## Group 5.35.1 Signal Converter Status

### P 5.35.1.1 Converted Signal 1

Readout from Signal Converter 1.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6700|**Unit:**|SigConvOutputUnit|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.35.1.2 Converted Signal 2

Readout from Signal Converter 2.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6701|**Unit:**|SigConvOutputUnit|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.35.1.3 Converted Signal 3

Readout from Signal Converter 3.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6702|**Unit:**|SigConvOutputUnit|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## Group 5.35.2 Signal Converter 1

P 5.35.2.1 Signal 1 Input Terminal

<span id="page-252"></span>

Set the input for the signal conversion.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6703|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.35.2.2 Signal Converter 1 Min. Scaling

Set the minimum scaling value of the input signal.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6709|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.35.2.3 Signal Converter 1 Max. Scaling

Set the maximum scaling value of the input signal.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6706|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.35.2.4 Signal Converter 1 Method

Select the conversion method for Signal Converter 1.

|**Default Value:**|0 (K-factor Pressure to Flow)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6712|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|K-factor Pressure to Flow||
|1|Pressure to Temperature|This function is relevant for compressor and refrigeration systems.<br>Converting pressure to temperature is considered a stable and<br>reliable method to acquire the temperature of the system.|

## Group 5.35.3 Signal Converter 2

### P 5.35.3.1 Signal 2 Input Terminal

Set the input for the signal conversion.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>6704|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.35.3.2 Signal Converter 2 Min. Scaling

Set the minimum scaling value of the input signal.

|**Default Value:**<br>0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|

<span id="page-253"></span>

|**Parameter Number:**<br>6710|**Unit:**|–|
|---|---|---|
|**Data Type:**<br>REAL<br>5.35.3.3 Signal Converter 2 Max. Scaling<br>et the maximum scaling value of the input signal.|**Access Type:**|Read/Write|
|**Default Value:**<br>10|**Parameter Type:**|Range (-1000000 — 1000000)|
|**Parameter Number:**<br>6707|**Unit:**|–|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.35.3.3 Signal Converter 2 Max. Scaling

Set the maximum scaling value of the input signal.

### P 5.35.3.4 Signal Converter 2 Method

Select the conversion method for Signal Converter 2.

|**Default Value:**|0 (K-factor Pressure to Flow)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6713|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|K-factor Pressure to Flow||
|1|Pressure to Temperature|This function is relevant for compressor and refrigeration systems.<br>Converting pressure to temperature is considered a stable and<br>reliable method to acquire the temperature of the system.|

## Group 5.35.4 Signal Converter 3

### P 5.35.4.1 Signal 3 Input Terminal

Set the input for the signal conversion.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6705|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.35.4.2 Signal Converter 3 Min. Scaling

Set the minimum scaling value of the input signal.

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6711|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.35.4.3 Signal Converter 3 Max. Scaling

Set the maximum scaling value of the input signal.

|**Default Value:**|10|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6708|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-254"></span>

### P 5.35.4.4 Signal Converter 3 Method

Select the conversion method for Signal Converter 3.

|**Default Value:**|0 (K-factor Pressure to Flow)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6714|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|K-factor Pressure to Flow||
|1|Pressure to Temperature|This function is relevant for compressor and refrigeration systems.<br>Converting pressure to temperature is considered a stable and<br>reliable method to acquire the temperature of the system.|

## Group 5.35.5 Pressure to Flow Conversion

### P 5.35.5.1 Fan K-factor

Set the K-factor value to use for Pressure to Flow Conversions. Refer to the fan manufacturer's datasheet or product label.

|**Default Value:**|1000|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6715|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.35.5.2 Fan K-factor manufacturer

Select the method for using the K-factor value from the fan manufacturer's datasheet. Fan manufacturers use the K-factor in different ways. Refer to the Application Guide.

|**Default Value:**|3 (Danfoss, Gebhardt, Rosenberg, Comefri,|**Parameter Type:**|Selection|
|---|---|---|---|
||Nicotra-Gebhardt)|||
|**Parameter Number:**|6719|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Ebm-Papst, Ziehl-Abbeg, Ziehl, Nicotra|Unit In: 'Pa' | Unit Out: 'm³/h' | Formula: 'q = k * sqrt(Δp)'.|
|2|Ziehl-Abbeg|Unit In: 'Pa' | Unit Out: 'm³/h' | Formula: 'q = sqrt(ρ_20 / ρ) * k *<br>sqrt(Δp)'.|
|3|Danfoss, Gebhardt, Rosenberg, Comefri,<br>Nicotra-Gebhardt|Unit In: 'Pa' | Unit Out: 'm³/h' | Formula: 'q = k * sqrt(2 / ρ * Δp)'.|
|4|Fläkt Woods|Unit In: 'Pa' | Unit Out: 'm³/s' | Formula: 'q = 1 / k * sqrt(Δp)'.|
|5|NOVENCO|Unit In: 'Pa' | Unit Out: 'm³/s' | Formula: 'q = k * sqrt(Δp)'.|
|6|Greenheck|Unit In: 'in WG' | Unit Out: 'ft³/min' | Formula: 'q = k * sqrt(Δp / ρ)'<br>with ρ in unit 'lb / ft³ * °F'.|

### P 5.35.5.3 Air Density

<span id="page-255"></span>

Set the air density for Pressure to Flow Conversions.

|**Default Value:**|1.2|**Parameter Type:**|Range (0.1 — 100000)|
|---|---|---|---|
|**Parameter Number:**|6716|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.35.5.4 Signal Unit

Set the unit of the signal provided to the conversion.

|**Default Value:**|2 (Pa)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6717|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|mbar|Pressure in millibars.|
|1|bar|Pressure in bars.|
|2|Pa|Pressure in pascals.|
|3|kPa|Pressure in kilopascals.|
|19|m WG|Meter water gauge.|
|20|mm Hg|Millimeters of mercury.|
|32|psi|lb/in².|
|33|in WG|Inches of water.|
|34|in Hg|Inches of mercury.|
|35|ft WG|Feet of water.|

### P 5.35.5.5 Flow Unit

Set the output unit of the flow conversion.

|**Default Value:**|9 (m³/h)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6718|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9|m³/h|Cubic meters per hour.|
|7|m³/s|Cubic meters per second.|
|17|ft³/min|Cubic feet per minute.|

## Group 5.35.6 Pressure to Temperature

### P 5.35.6.1 Refrigerant

Choose the type of refrigerant, or apply custom coefficients.

<span id="page-256"></span>

|**Default Value:**|4 (R22)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6351|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**<br>**Selection Description**|
|---|---|
|0|Customized|
|1|R12|
|2|R13|
|3|R13B1|
|4|R22|
|5|R23|
|6|R32|
|7|R114|
|8|R123|
|9|R125|
|10|R134a|
|11|R142b|
|12|R152a|
|13|R170|
|14|R227ea|
|15|R236ea|
|16|R236fa|
|17|R245fa|
|18|R290|
|19|R401A|
|20|R401B|
|21|R402A|
|22|R402B|
|23|R403B|
|24|R404A|
|25|R406A|
|26|R407A|
|27|R407B|
|28|R407C|
|29|R407D|
|30|R407F|
|31|R407H|

![](../../_img/p0256-04.png){width=701px}

<span id="page-257"></span>

|**Selection Number**|**Selection Name**<br>**Selection Description**|
|---|---|
|32|R408A|
|33|R409A|
|34|R409B|
|35|R410A|
|36|R413A|
|37|R414B|
|38|R416A|
|39|R417A|
|40|R417C|
|41|R420A|
|42|R421A|
|43|R422A|
|44|R422B|
|45|R422C|
|46|R422D|
|47|R424A|
|48|R427A|
|49|R434A|
|50|R438A|
|51|R442A|
|52|R443A|
|53|R444A|
|54|R444B|
|55|R445A|
|56|R447A|
|57|R448A|
|58|R449A|
|59|449B|
|60|R449C|
|61|R450A|
|62|R452A|
|63|R452B|
|64|R453A|
|65|R454A|
|66|R454B|
|67|R454C|
|68|R455A|

<span id="page-258"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|69|R463A||
|70|R469A||
|71|R500||
|72|R502||
|73|R503||
|74|R507A||
|75|R508B||
|76|R511A||
|77|R513A||
|78|R516A||
|79|R600||
|80|R600a||
|81|R601||
|82|R601a||
|83|R717||
|84|R744||
|85|R744A||
|86|R1150||
|87|R1224yd(Z)||
|88|R1233zdE||
|89|R1234yf||
|90|R1234zeE||
|91|R1234zeZ||
|92|R1270||
|93|R1336mzz(Z)||

### P 5.35.6.2 Temperature Unit

Select the unit for temperature.

|**Default Value:**|21 (°C)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6350|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|21|°C|Degrees Celcius.|
|22|°F|Degrees Fahrenheit.|

### P 5.35.6.3 Signal Unit

<span id="page-259"></span>

Set the unit of the signal provided to the conversion.

|**Default Value:**|1 (bar)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6720|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|mbar|Pressure in millibars.|
|1|bar|Pressure in bars.|
|2|Pa|Pressure in pascals.|
|3|kPa|Pressure in kilopascals.|
|19|m WG|Meter water gauge.|
|20|mm Hg|Millimeters of mercury.|
|32|psi|lb/in².|
|33|in WG|Inches of water.|
|34|in Hg|Inches of mercury.|
|35|ft WG|Feet of water.|

### P 5.35.6.4 Refrigerant Const. A1

Displays the value of refrigerant constant A1. Modifying the displayed value will change the refrigerant type to "Customized".

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6352|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.35.6.5 Refrigerant Const. A2

Displays the value of refrigerant constant A2. Modifying the displayed value will change the refrigerant type to "Customized".

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6353|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.35.6.6 Refrigerant Const. A3

Displays the value of refrigerant constant A3. Modifying the displayed value will change the refrigerant type to "Customized".

|**Default Value:**|0|**Parameter Type:**|Range (-1000000 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|6354|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
