# Group 5.27 Fieldbus Process Data

## Group 5.27.1 Fieldbus Process Data Status

### P 5.27.1.42 Fieldbus Control Word

Shows the profile specific fieldbus control word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1335|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The fieldbus control word is either the PROFIdrive control word or the iC Speed control word described in <u>Control Word. The fieldbus</u> profile is selected with parameter 10.3.1.2 Fieldbus Profile.

### P 5.27.1.43 Fieldbus Speed Reference 1

Shows the fieldbus speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-32768 — 32767)|
|---|---|---|---|
|**Parameter Number:**|1339|**Unit:**|–|
|**Data Type:**|INT|**Access Type:**|Read/Write|

### P 5.27.1.50 Fieldbus Status Word

Shows the profile specific fieldbus status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1307|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

The fieldbus status word is either the PROFIdrive status word or the iC Speed status word described in <u>Status Word. The fieldbus profile</u> is selected with parameter 10.3.1.2 Fieldbus Profile.

### P 5.27.1.51 Actual Motor Speed

Shows the actual motor speed.

|**Default Value:**<br>NA|**Parameter Type:**|Range (-32768 — 32767)|
|---|---|---|
|**Parameter Number:**<br>1308|**Unit:**|–|

![](../../_img/p0213-22.png){width=720px}

<span id="page-214"></span>

|**Data Type:**<br>5.27.1.54 Fieldbus|INT<br>Speed Reference|**Access Type:**|Read Only|
|---|---|---|---|
|hows the fieldbus spe<br>**Default Value:**|ed reference.<br>NA|**Parameter Type:**|Range (-1000 — 1000)|
|**Parameter Number:**|1345|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.27.1.54 Fieldbus Speed Reference

Shows the fieldbus speed reference.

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

### P 5.27.1.100 Fieldbus Process Reference

Shows the fieldbus process reference used in the process controller.

|**Default Value:**|NA|**Parameter Type:**|Range (-32768 — 32767)|
|---|---|---|---|
|**Parameter Number:**|6046|**Unit:**|–|
|**Data Type:**|INT|**Access Type:**|Read/Write|
