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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01 (drive address)</td></tr>
<tr><td>Function</td><td>01 (read coils)</td></tr>
<tr><td>Starting address HI</td><td>00</td></tr>
<tr><td>Starting address LO</td><td>20 (32 decimals) coil 33</td></tr>
<tr><td>Number of points HI</td><td>00</td></tr>
<tr><td>Number of points LO</td><td>10 (16 decimals)</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

#### Response

The coil status in the response telegram is packed as 1 coil per bit of the data field. Status is indicated as: 1 = ON; 0 = OFF. The lsb of the 1st data byte contains the coil addressed in the query. The other coils follow toward the high-order end of this byte, and from low order to high order in subsequent bytes.

If the returned coil quantity is not a multiple of 8, the remaining bits in the final data byte are padded with values 0 (toward the highorder end of the byte). The byte count field specifies the number of complete bytes of data.

**Table 63: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01 (drive address)</td></tr>
<tr><td>Function</td><td>01 (read coils)</td></tr>
<tr><td>Byte count</td><td>02 (2 bytes of data)</td></tr>
<tr><td>Data (coils 40–33)</td><td>07</td></tr>
<tr><td>Data (coils 48–41)</td><td>06 (STW = 0607hex)</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

**NOTICE**

Coils and registers are addressed explicitly with an offset of -1 in Modbus. For example, coil 33 is addressed as coil 32.

## 10.10.3 Force/Write Single Coil (05 hex)

#### Description

This function forces the coil to either ON or OFF. When broadcast, the function forces the same coil references in all attached followers.

#### Query

The query telegram specifies the coil 65 (parameter write control) to be forced. Coil addresses start at 0, that is, coil 65 is addressed as 64. Force data = 00 00 hex (OFF) or FF 00 hex (ON).

**Table 64: Query**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01 (drive address)</td></tr>
<tr><td>Function</td><td>05 (write single coil)</td></tr>
<tr><td>Coil address HI</td><td>00</td></tr>
</table>
</div>

<span id="page-123"></span>

**Table 64: Query - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Coil address LO</td><td>40 (64 decimal) Coil 65</td></tr>
<tr><td>Force data HI</td><td>FF</td></tr>
<tr><td>Force data LO</td><td>00 (FF 00 = ON)</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

#### Response

The normal response is an echo of the query, returned after the coil state has been forced.

**Table 65: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>05</td></tr>
<tr><td>Force data HI</td><td>FF</td></tr>
<tr><td>Force data LO</td><td>00</td></tr>
<tr><td>Quantity of coils HI</td><td>00</td></tr>
<tr><td>Quantity of coils LO</td><td>01</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01 (drive address)</td></tr>
<tr><td>Function</td><td>0F (write multiple coils)</td></tr>
<tr><td>Coil address HI</td><td>00</td></tr>
<tr><td>Coil address LO</td><td>10 (coil address 17)</td></tr>
<tr><td>Quantity of coils HI</td><td>00</td></tr>
<tr><td>Quantity of coils LO</td><td>10 (16 coils)</td></tr>
<tr><td>Byte count</td><td>02</td></tr>
<tr><td>Force data HI (Coils 8–1)</td><td>20</td></tr>
</table>
</div>

<span id="page-124"></span>

**Table 66: Query - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Force data LO (Coils 16–9)</td><td>00 (reference = 2000 hex)</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

#### Response

The normal response returns the follower address, function code, starting address, and quantity of coils forced.

**Table 67: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01 (drive address)</td></tr>
<tr><td>Function</td><td>0F (write multiple coils)</td></tr>
<tr><td>Coil address HI</td><td>00</td></tr>
<tr><td>Coil address LO</td><td>10 (coil address 17)</td></tr>
<tr><td>Quantity of coils HI</td><td>00</td></tr>
<tr><td>Quantity of coils LO</td><td>10 (16 coils)</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

## 10.10.5 Read Holding Registers (03 hex)

#### Description

This function reads the contents of holding registers in the follower.

#### Query

The query telegram specifies the starting register and quantity of registers to be read. Register addresses start at 0, that is, registers 1–4 are addressed as 0–3.

Example: Read parameter 3-03 Maximum Reference, register 03030.

**Table 68: Query**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>03 (Read holding registers)</td></tr>
<tr><td>Starting address HI</td><td>0B (Register address 3029)</td></tr>
<tr><td>Starting address LO</td><td>D5 (Register address 3029)</td></tr>
<tr><td>Number of points HI</td><td>00</td></tr>
<tr><td>Number of points LO</td><td>02 – (parameter 3-03 Maximum Reference is 32 bits long, that is, 2 registers)</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

#### Response

The register data in the response telegram is packed as 2 bytes per register, with the binary contents right justified within each byte. For each register, the 1st byte contains the high-order bits, and the 2nd contains the low-order bits.

Example: hex 000088B8 = 35.000 = 35 Hz.

<span id="page-125"></span>

**Table 69: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>03</td></tr>
<tr><td>Byte count</td><td>04</td></tr>
<tr><td>Data HI (register 3030)</td><td>00</td></tr>
<tr><td>Data LO (register 3030)</td><td>16</td></tr>
<tr><td>Data HI (register 3031)</td><td>E3</td></tr>
<tr><td>Data LO (register 3031)</td><td>60</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

## 10.10.6 Preset Single Register (06 hex)

#### Description

This function presets a value into a single holding register.

#### Query

The query telegram specifies the register reference to be preset. Register addresses start at 0, that is, register 1 is addressed as 0.

Example: Write to parameter 1-00 Configuration Mode, register 1000.

**Table 70: Query**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>06</td></tr>
<tr><td>Register address HI</td><td>03 (register address 999)</td></tr>
<tr><td>Register address LO</td><td>E7 (register address 999)</td></tr>
<tr><td>Preset data HI</td><td>00</td></tr>
<tr><td>Preset data LO</td><td>01</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

#### Response

The normal response is an echo of the query, returned after the register contents have been passed.

**Table 71: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>06</td></tr>
<tr><td>Register address HI</td><td>03</td></tr>
<tr><td>Register address LO</td><td>E7</td></tr>
<tr><td>Preset data HI</td><td>00</td></tr>
<tr><td>Preset data LO</td><td>01</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

<span id="page-126"></span>

## 10.10.7 Preset Multiple Registers (10 hex)

#### Description

This function presets values into a sequence of holding registers.

#### Query

The query telegram specifies the register references to be preset. Register addresses start at 0, that is, register 1 is addressed as 0. Example of a request to preset 2 registers (set parameter 1-24 Motor Current to 738 (7.38 A)):

**Table 72: Query**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>10</td></tr>
<tr><td>Starting address HI</td><td>04</td></tr>
<tr><td>Starting address LO</td><td>07</td></tr>
<tr><td>Number of registers HI</td><td>00</td></tr>
<tr><td>Number of registers LO</td><td>02</td></tr>
<tr><td>Byte count</td><td>04</td></tr>
<tr><td>Write data HI (Register 4: 1049)</td><td>00</td></tr>
<tr><td>Write data LO (Register 4: 1049)</td><td>00</td></tr>
<tr><td>Write data HI (Register 4: 1050)</td><td>02</td></tr>
<tr><td>Write data LO (Register 4: 1050)</td><td>E2</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

#### Response

The normal response returns the follower address, function code, starting address, and quantity of registers preset.

**Table 73: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>10</td></tr>
<tr><td>Starting address HI</td><td>04</td></tr>
<tr><td>Starting address LO</td><td>19</td></tr>
<tr><td>Number of registers HI</td><td>00</td></tr>
<tr><td>Number of registers LO</td><td>02</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

## 10.10.8 Read/Write Multiple Registers (17 hex)

##### Description

This function code performs a combination of 1 read operation and 1 write operation in a single Modbus transaction. The write operation is performed before read.

##### Query

<span id="page-127"></span>

The query message specifies the starting address and number of holding registers to be read as well as the starting address, number of holding registers, and the data to be written. Holding registers are addressed starting at 0. Example of a request to set parameter 1-24 Motor Current to 738 (7.38 A) and read parameter 3-03 Maximum Referencewhich has value 50000 (50,000 Hz):

**Table 74: Query**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>17</td></tr>
<tr><td>Reading starting address HI</td><td>0B (Register address 3029)</td></tr>
<tr><td>Reading starting address LO</td><td>D5 (Register address 3029)</td></tr>
<tr><td>Quantity to read HI</td><td>00</td></tr>
<tr><td>Quantity to read LO</td><td>02 (Parameter 3-03 Maximum Reference is 32 bits long, that is, 2 registers)</td></tr>
<tr><td>Write starting address HI</td><td>04 (Register address 1239)</td></tr>
<tr><td>Write starting address LO</td><td>D7 (Register address 1239)</td></tr>
<tr><td>Quantity to write HI</td><td>00</td></tr>
<tr><td>Quantity to write LO</td><td>02</td></tr>
<tr><td>Write byte count</td><td>04</td></tr>
<tr><td>Write registers value HI</td><td>00</td></tr>
<tr><td>Write registers value LO</td><td>00</td></tr>
<tr><td>Write registers value HI</td><td>02</td></tr>
<tr><td>Write registers value LO</td><td>OE</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

##### Response

The normal response contains the data from the group of registers that were read. The byte count field specifies the quantity of bytes to follow in the read data field.

**Table 75: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Example (hex)</strong></th></tr>
<tr><td>Follower address</td><td>01</td></tr>
<tr><td>Function</td><td>17</td></tr>
<tr><td>Byte count</td><td>04</td></tr>
<tr><td>Read registers value HI</td><td>00</td></tr>
<tr><td>Read registers value LO</td><td>00</td></tr>
<tr><td>Read registers value HI</td><td>C3</td></tr>
<tr><td>Read registers value LO</td><td>50</td></tr>
<tr><td>Error check (CRC)</td><td>–</td></tr>
</table>
</div>

<span id="page-128"></span>
