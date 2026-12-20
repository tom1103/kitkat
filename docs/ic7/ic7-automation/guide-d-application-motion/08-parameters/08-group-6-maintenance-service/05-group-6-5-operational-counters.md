# 8.8.5 Group 6.5 Operational Counters

### P 6.5.1 Control Unit On Time

Shows the total operating time for the control unit.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2000|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

### P 6.5.2 Power Unit On Time

Shows the total operating time for the power unit. The counter only increments if the DC link is powered.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2001|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

### P 6.5.3 Energy Consumption

Shows the energy consumed.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2002|**Unit:**|kWh|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

### P 6.5.4 Ground Faults

Shows the total number of ground faults.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2004|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 6.5.5 Overvoltage Faults

Shows the total number of overvoltage faults.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2005|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 6.5.6 Overcurrent Faults

Shows the total number of overcurrent faults.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2006|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 6.5.7 Short Circuit Faults

Shows the total number of short-circuit faults.

<span id="page-353"></span>

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2007|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 6.5.8 Number Of Starts

Shows the number of starts of the motor.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2008|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

### P 6.5.9 Active Running Hours

Shows the total number of active running hours of the motor.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2009|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

### P 6.5.10 Motor Operation Below 10 Hz

Shows the number of hours of running below 10 Hz output frequency. Low speed operation with full load may decrease motor lifetime.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2010|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|
