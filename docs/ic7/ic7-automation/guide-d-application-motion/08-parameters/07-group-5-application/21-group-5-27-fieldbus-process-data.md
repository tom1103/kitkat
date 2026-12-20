# 8.7.21 Group 5.27 Fieldbus Process Data

## 8.7.21.1 Group 5.27.1 Fieldbus Process Data Status

### P 5.27.1.42 Fieldbus Control Word

Shows the profile specific fieldbus control word.

<span id="page-322"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1335|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The fieldbus control word is either the PROFIdrive control word described in 10.1.2 <u>Control Word or the iC Speed control word described</u> in 10.2.2 <u>Control Word. The fieldbus profile is selected with parameter 10.3.1.2 Fieldbus Profile.</u>

P 5.27.1.43 Fieldbus Speed Reference 1

Shows the fieldbus speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-32768 — 32767)|
|---|---|---|---|
|**Parameter Number:**|1339|**Unit:**|–|
|**Data Type:**|INT|**Access Type:**|Read/Write|

### P 5.27.1.44 Fieldbus Torque Reference

Shows the fieldbus torque reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-49152.00 — 49152.00)|
|---|---|---|---|
|**Parameter Number:**|1343|**Unit:**|N2MotorNomTorque|
|**Data Type:**|INT|**Access Type:**|Read/Write|

### P 5.27.1.45 Fieldbus Position Reference

Fieldbus Position Reference Process Data Value.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|1352|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.27.1.50 Fieldbus Status Word

Shows the profile specific fieldbus status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1307|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

The fieldbus status word is either the PROFIdrive status word described in 10.1.3 <u>Status Word or the iC Speed status word described in 10.2.3 Status Word. The fieldbus profile is selected with parameter 10.3.1.2 Fieldbus Profile.</u>

### P 5.27.1.51 Actual Motor Speed

Shows the actual motor speed.

|**Default Value:**|NA|**Parameter Type:**|Range (-32768 — 32767)|
|---|---|---|---|
|**Parameter Number:**|1308|**Unit:**|–|
|**Data Type:**|INT|**Access Type:**|Read Only|

P 5.27.1.54 Fieldbus Speed Reference

<span id="page-323"></span>

Shows the fieldbus speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1345|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.27.1.73 Fieldbus Torque Main Actual Value

Shows the torque applied by the motor.

|**Default Value:**|NA|**Parameter Type:**|Range (-32768 — 32767)|
|---|---|---|---|
|**Parameter Number:**|1346|**Unit:**|–|
|**Data Type:**|INT|**Access Type:**|Read Only|

### P 5.27.1.89 Fieldbus Control Word 2

Shows the fieldbus control word 2.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1347|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The fieldbus control and status words are freely configurable, and specific features can be assigned to the bits.

### P 5.27.1.90 Fieldbus Status Word 2

Shows the profile specific fieldbus status word 2.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1344|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

The fieldbus control and status words are freely configurable, and specific features can be assigned to the bits.
