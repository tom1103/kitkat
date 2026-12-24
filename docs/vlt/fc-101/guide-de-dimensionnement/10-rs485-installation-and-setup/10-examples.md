# 10.10 Examples

## 10.10.1 Introduction

The following examples show various Modbus RTU commands.

## 10.10.2 Read Coil Status (01 hex)

#### Description

This function reads the ON/OFF status of discrete outputs (coils) in the drive. Broadcast is never supported for reads.

#### Query

The query telegram specifies the starting coil and quantity of coils to be read. Coil addresses start at 0, that is, coil 33 is addressed as 32. Example of a request to read coils 33–48 (status word) from follower device 01.

<span id="page-122"></span>

**Table 62: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|01 (read coils)|
|Starting address HI|00|
|Starting address LO|20 (32 decimals) coil 33|
|Number of points HI|00|
|Number of points LO|10 (16 decimals)|
|Error check (CRC)|–|

#### Response

The coil status in the response telegram is packed as 1 coil per bit of the data field. Status is indicated as: 1 = ON; 0 = OFF. The lsb of the 1st data byte contains the coil addressed in the query. The other coils follow toward the high-order end of this byte, and from low order to high order in subsequent bytes.

If the returned coil quantity is not a multiple of 8, the remaining bits in the final data byte are padded with values 0 (toward the highorder end of the byte). The byte count field specifies the number of complete bytes of data.

**Table 63: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|01 (read coils)|
|Byte count|02 (2 bytes of data)|
|Data (coils 40–33)|07|
|Data (coils 48–41)|06 (STW = 0607hex)|
|Error check (CRC)|–|

**NOTICE**

Coils and registers are addressed explicitly with an offset of -1 in Modbus. For example, coil 33 is addressed as coil 32.

## 10.10.3 Force/Write Single Coil (05 hex)

#### Description

This function forces the coil to either ON or OFF. When broadcast, the function forces the same coil references in all attached followers.

#### Query

The query telegram specifies the coil 65 (parameter write control) to be forced. Coil addresses start at 0, that is, coil 65 is addressed as 64. Force data = 00 00 hex (OFF) or FF 00 hex (ON).

**Table 64: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|05 (write single coil)|
|Coil address HI|00|

<span id="page-123"></span>

**Table 64: Query - (continued)**

|**Field name**|**Example (hex)**|
|---|---|
|Coil address LO|40 (64 decimal) Coil 65|
|Force data HI|FF|
|Force data LO|00 (FF 00 = ON)|
|Error check (CRC)|–|

#### Response

The normal response is an echo of the query, returned after the coil state has been forced.

**Table 65: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|05|
|Force data HI|FF|
|Force data LO|00|
|Quantity of coils HI|00|
|Quantity of coils LO|01|
|Error check (CRC)|–|

## 10.10.4 Force/Write Multiple Coils (0F hex)

#### Description

This function forces each coil in a sequence of coils to either on or off. When broadcasting, the function forces the same coil references in all attached followers.

#### Query

The query telegram specifies the coils 17–32 (speed setpoint) to be forced.

|**NOTICE**|
|---|

|Coil addresses start at 0, that is, coil 17 is addressed as 16.|
|---|

**Table 66: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|0F (write multiple coils)|
|Coil address HI|00|
|Coil address LO|10 (coil address 17)|
|Quantity of coils HI|00|
|Quantity of coils LO|10 (16 coils)|
|Byte count|02|
|Force data HI (Coils 8–1)|20|

<span id="page-124"></span>

**Table 66: Query - (continued)**

|**Field name**|**Example (hex)**|
|---|---|
|Force data LO (Coils 16–9)|00 (reference = 2000 hex)|
|Error check (CRC)|–|

#### Response

The normal response returns the follower address, function code, starting address, and quantity of coils forced.

**Table 67: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|0F (write multiple coils)|
|Coil address HI|00|
|Coil address LO|10 (coil address 17)|
|Quantity of coils HI|00|
|Quantity of coils LO|10 (16 coils)|
|Error check (CRC)|–|

## 10.10.5 Read Holding Registers (03 hex)

#### Description

This function reads the contents of holding registers in the follower.

#### Query

The query telegram specifies the starting register and quantity of registers to be read. Register addresses start at 0, that is, registers 1–4 are addressed as 0–3.

Example: Read parameter 3-03 Maximum Reference, register 03030.

**Table 68: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|03 (Read holding registers)|
|Starting address HI|0B (Register address 3029)|
|Starting address LO|D5 (Register address 3029)|
|Number of points HI|00|
|Number of points LO|02 – (parameter3-03 Maximum Referenceis 32 bits long, that is, 2<br>registers)|
|Error check (CRC)|–|

#### Response

The register data in the response telegram is packed as 2 bytes per register, with the binary contents right justified within each byte. For each register, the 1st byte contains the high-order bits, and the 2nd contains the low-order bits.

Example: hex 000088B8 = 35.000 = 35 Hz.

<span id="page-125"></span>

**Table 69: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|03|
|Byte count|04|
|Data HI (register 3030)|00|
|Data LO (register 3030)|16|
|Data HI (register 3031)|E3|
|Data LO (register 3031)|60|
|Error check (CRC)|–|

## 10.10.6 Preset Single Register (06 hex)

#### Description

This function presets a value into a single holding register.

#### Query

The query telegram specifies the register reference to be preset. Register addresses start at 0, that is, register 1 is addressed as 0.

Example: Write to parameter 1-00 Configuration Mode, register 1000.

**Table 70: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|06|
|Register address HI|03 (register address 999)|
|Register address LO|E7 (register address 999)|
|Preset data HI|00|
|Preset data LO|01|
|Error check (CRC)|–|

#### Response

The normal response is an echo of the query, returned after the register contents have been passed.

**Table 71: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|06|
|Register address HI|03|
|Register address LO|E7|
|Preset data HI|00|
|Preset data LO|01|
|Error check (CRC)|–|

<span id="page-126"></span>

## 10.10.7 Preset Multiple Registers (10 hex)

#### Description

This function presets values into a sequence of holding registers.

#### Query

The query telegram specifies the register references to be preset. Register addresses start at 0, that is, register 1 is addressed as 0. Example of a request to preset 2 registers (set parameter 1-24 Motor Current to 738 (7.38 A)):

**Table 72: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|10|
|Starting address HI|04|
|Starting address LO|07|
|Number of registers HI|00|
|Number of registers LO|02|
|Byte count|04|
|Write data HI (Register 4: 1049)|00|
|Write data LO (Register 4: 1049)|00|
|Write data HI (Register 4: 1050)|02|
|Write data LO (Register 4: 1050)|E2|
|Error check (CRC)|–|

#### Response

The normal response returns the follower address, function code, starting address, and quantity of registers preset.

**Table 73: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|10|
|Starting address HI|04|
|Starting address LO|19|
|Number of registers HI|00|
|Number of registers LO|02|
|Error check (CRC)|–|

## 10.10.8 Read/Write Multiple Registers (17 hex)

##### Description

This function code performs a combination of 1 read operation and 1 write operation in a single Modbus transaction. The write operation is performed before read.

##### Query

<span id="page-127"></span>

The query message specifies the starting address and number of holding registers to be read as well as the starting address, number of holding registers, and the data to be written. Holding registers are addressed starting at 0. Example of a request to set parameter 1-24 Motor Current to 738 (7.38 A) and read parameter 3-03 Maximum Referencewhich has value 50000 (50,000 Hz):

**Table 74: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|17|
|Reading starting address HI|0B (Register address 3029)|
|Reading starting address LO|D5 (Register address 3029)|
|Quantity to read HI|00|
|Quantity to read LO|02 (Parameter3-03 Maximum Referenceis 32 bits long, that is, 2<br>registers)|
|Write starting address HI|04 (Register address 1239)|
|Write starting address LO|D7 (Register address 1239)|
|Quantity to write HI|00|
|Quantity to write LO|02|
|Write byte count|04|
|Write registers value HI|00|
|Write registers value LO|00|
|Write registers value HI|02|
|Write registers value LO|OE|
|Error check (CRC)|–|

##### Response

The normal response contains the data from the group of registers that were read. The byte count field specifies the quantity of bytes to follow in the read data field.

**Table 75: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|17|
|Byte count|04|
|Read registers value HI|00|
|Read registers value LO|00|
|Read registers value HI|C3|
|Read registers value LO|50|
|Error check (CRC)|–|

<span id="page-128"></span>
