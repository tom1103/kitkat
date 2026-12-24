# 7 Modbus Features

## 7.1 Data Objects

**Table 34: Supported Object Types**

|**Object type**|**Access**|**Size**|
|---|---|---|
|Coil|Read/write|1 bit|
|Input register|Read only|16 bits|
|Holding register|Read/write|16 bits|

## 7.2 Function Codes

The function code of a message frame contains 8 bits. Valid codes are in the range of 1–FF. Use function codes to send messages between client and server. When a message is sent from a client to a server device, the function code tells the server which action to perform. When the server responds to the client, it uses the function code to indicate either a normal (error-free) response, or that some error occurred (called an exception response). For a normal response, the server echoes the original function code. For an exception response, the server returns a code that is equivalent to the original function code with its most significant bit set to logic 1. Furthermore, the server places a unique code into the data field of the response message. It tells the client which error occurred, or the reason for the exception.

![](_img/p0045-07.png){width=682px}

**Figure 14: Modbus TCP Frame**

**Table 35: Supported Function Codes**

|**Function**|**code**|**Object type**|**Access type**|**Address range**|
|---|---|---|---|---|
|**Dec**|**Hex**||||
|1|1|Read coils|Discrete (1 bit)|00001–09999|
|3|3|Read multiple holding registers|Register (16 bit)|40001–49999|
|4|4|Read input registers|Register (16 bit)|30001–39999|
|5|5|Write single coils|Discrete (1 bit)|00001–09999|
|6|6|Write single holding register|Register (16 bit)|40001–49999|
|15|F|Write multiple coils|Discrete (1 bit)|00001–09999|
|16|10|Write multiple holding registers|Register (16 bit)|40001–49999|
|23|17|Read/write multiple registers|Register (16 bit)|40001–49999|
|43|28|Read device ident|MEI|–|

<span id="page-46"></span>

## 7.3 Data Field

The data field is constructed using sets of 2 hexadecimal digits in the range of 00–FF hexadecimal. These digits are made up of 1 TCP character. The data field of messages sent from a client to a server device contains extra information, which the server must use to act as defined by the function code. It can include items such as coil, or register addresses, the quantity of items to be handled, and the count of actual data bytes in the field.

## 7.4 Read Device Identity

The Read Device Identity function code is for reading the device manifest data via Modbus Encapsulated Interface transport.

**Table 36: Request Structure**

|Function code|0x2B|
|---|---|
|MEI type|0x0E|
|MEI type specific data|Object ID|
||SeeTable<br>37<br>.|

**Table 37: Object IDs**

|**Object ID**|**Object name/description**|**Type**|
|---|---|---|
|0x00|VendorName|ASCII String|
|0x01|ProductCode|ASCII String|
|0x02|MajorMinorRevision|ASCII String|
|0x03|VendoreUrl|ASCII String|
|0x04|ProductName|ASCII String|
|0x05|ModelName|ASCII String|
|0x06|UserApplicationName|ASCII String|

<span id="page-47"></span>

<span id="page-48"></span>

![](_img/p0048-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
