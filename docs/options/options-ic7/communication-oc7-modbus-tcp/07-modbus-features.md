# 7 Modbus Features

## 7.1 Data Objects

**Table 34: Supported Object Types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object type</strong></th><th><strong>Access</strong></th><th><strong>Size</strong></th></tr>
<tr><td>Coil</td><td>Read/write</td><td>1 bit</td></tr>
<tr><td>Input register</td><td>Read only</td><td>16 bits</td></tr>
<tr><td>Holding register</td><td>Read/write</td><td>16 bits</td></tr>
</table>
</div>

## 7.2 Function Codes

The function code of a message frame contains 8 bits. Valid codes are in the range of 1–FF. Use function codes to send messages between client and server. When a message is sent from a client to a server device, the function code tells the server which action to perform. When the server responds to the client, it uses the function code to indicate either a normal (error-free) response, or that some error occurred (called an exception response). For a normal response, the server echoes the original function code. For an exception response, the server returns a code that is equivalent to the original function code with its most significant bit set to logic 1. Furthermore, the server places a unique code into the data field of the response message. It tells the client which error occurred, or the reason for the exception.

![](_img/p0045-07.png){width=682px}

**Figure 14: Modbus TCP Frame**

**Table 35: Supported Function Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Function code</strong></th><th rowspan="2"><strong>Object type</strong></th><th rowspan="2"><strong>Access type</strong></th><th rowspan="2"><strong>Address range</strong></th></tr>
<tr><td><strong>Dec</strong></td><td><strong>Hex</strong></td></tr>
<tr><td>1</td><td>1</td><td>Read coils</td><td>Discrete (1 bit)</td><td>00001–09999</td></tr>
<tr><td>3</td><td>3</td><td>Read multiple holding registers</td><td>Register (16 bit)</td><td>40001–49999</td></tr>
<tr><td>4</td><td>4</td><td>Read input registers</td><td>Register (16 bit)</td><td>30001–39999</td></tr>
<tr><td>5</td><td>5</td><td>Write single coils</td><td>Discrete (1 bit)</td><td>00001–09999</td></tr>
<tr><td>6</td><td>6</td><td>Write single holding register</td><td>Register (16 bit)</td><td>40001–49999</td></tr>
<tr><td>15</td><td>F</td><td>Write multiple coils</td><td>Discrete (1 bit)</td><td>00001–09999</td></tr>
<tr><td>16</td><td>10</td><td>Write multiple holding registers</td><td>Register (16 bit)</td><td>40001–49999</td></tr>
<tr><td>23</td><td>17</td><td>Read/write multiple registers</td><td>Register (16 bit)</td><td>40001–49999</td></tr>
<tr><td>43</td><td>28</td><td>Read device ident</td><td>MEI</td><td>–</td></tr>
</table>
</div>

<span id="page-46"></span>

## 7.3 Data Field

The data field is constructed using sets of 2 hexadecimal digits in the range of 00–FF hexadecimal. These digits are made up of 1 TCP character. The data field of messages sent from a client to a server device contains extra information, which the server must use to act as defined by the function code. It can include items such as coil, or register addresses, the quantity of items to be handled, and the count of actual data bytes in the field.

## 7.4 Read Device Identity

The Read Device Identity function code is for reading the device manifest data via Modbus Encapsulated Interface transport.

**Table 36: Request Structure**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Function code</td><td>0x2B</td></tr>
<tr><td>MEI type</td><td>0x0E</td></tr>
<tr><td>MEI type specific data</td><td>Object ID<br>See Table 37.</td></tr>
</table>
</div>

**Table 37: Object IDs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Object ID</strong></th><th><strong>Object name/description</strong></th><th><strong>Type</strong></th></tr>
<tr><td>0x00</td><td>VendorName</td><td>ASCII String</td></tr>
<tr><td>0x01</td><td>ProductCode</td><td>ASCII String</td></tr>
<tr><td>0x02</td><td>MajorMinorRevision</td><td>ASCII String</td></tr>
<tr><td>0x03</td><td>VendoreUrl</td><td>ASCII String</td></tr>
<tr><td>0x04</td><td>ProductName</td><td>ASCII String</td></tr>
<tr><td>0x05</td><td>ModelName</td><td>ASCII String</td></tr>
<tr><td>0x06</td><td>UserApplicationName</td><td>ASCII String</td></tr>
</table>
</div>

<span id="page-47"></span>

<span id="page-48"></span>

![](_img/p0048-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
