# 5 Acyclic Communication (DP-V1)

## 5.1 PROFINET Acyclic Communication

PROFINET offers acyclic communication to enhance the cyclic data communication. This feature is possible via an I/O controller, for example, a PLC, or an I/O supervisor, for example, a PC tool.

Cyclic communication means that data transfer takes place all the time at a certain update rate. It is a common function used for quick update of I/O process data. Acyclic communication means a one-time event mainly used for read/write of parameters from process controllers PC-based tools, or monitoring systems.

## 5.2 Features of an I/O Controller System

- Cyclic data exchange.

- Acyclic read/write of parameters.

- The acyclic connection is fixed and cannot be changed during operation.

- In general, an I/O controller (PLC or PC-based) is used as a process controller, responsible for commands, speed reference, status of the application, and so on.

- In the I/O controller, the acyclic connection can be used for general parameter access in the followers.

## 5.3 Features of an I/O Supervisor System

- Initiate/abort acyclic connection.

- Acyclic read/write of parameters.

- The acyclic connection can be established dynamically (initiated) or removed (aborted) even though an I/O controller is active on the network.

- The acyclic connection is typically used for configuration or commissioning tools for easy access to each parameter in any follower in the system.

## 5.4 Addressing Scheme

The structure of a PROFINET I/O device is shown in <u>Figure 9.</u>

An I/O device consists of several physical or virtual slots. Slot 0 is always present and represents the basic unit. Each slot contains some data blocks addressed by an index.

The master must address a variable in the follower as follows: /Follower address/slot #/Index #

<span id="page-43"></span>

![](_img/p0043-01.png){width=682px}

**Figure 9: PROFINET I/O Device Structure**

## 5.5 Acyclic Read/Write Request Sequence

A read or write service on a drive parameter takes place as illustrated in Figure 10.

![](_img/p0043-05.png){width=682px}

**Figure 10: Acyclic Read/Write Request Sequence**

Initiate a read or write on a drive parameter by an acyclic write service on slot 0, index 47. If this write request is valid, a positive write response without data is returned from the drive immediately. If not, a negative write response is returned from the drive.

<span id="page-44"></span>

The drive now interprets the PROFIdrive parameter channel part of the data unit and starts to perform this command internally in the drive.

As the next step, the master sends a read request. If the drive is still busy performing the internal parameter request, a negative response without data is returned from the drive. The master repeats this request until the drive has the response data ready for the drive parameter request.

## 5.6 Data Structure in the Acyclic Telegrams

The data structure for a write/read parameter consists of 3 main blocks:

- Header block

- Parameter block

- Data block

**Table 23: Request Telegram**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Word number</strong></th><th></th><th></th></tr>
<tr><td>1 header</td><td>Request #</td><td>Request ID</td></tr>
<tr><td>2 header</td><td>Axis</td><td># parameter</td></tr>
<tr><td>3 (parameter 1)</td><td>Attribute</td><td># elements</td></tr>
<tr><td>4 (parameter 1)</td><td colspan="2">Parameter number</td></tr>
<tr><td>5 (parameter 1)</td><td colspan="2">Sub-index number</td></tr>
<tr><td>6 (parameter 2)</td><td>Attribute</td><td># elements</td></tr>
<tr><td>7 (parameter 2)</td><td colspan="2">Parameter number</td></tr>
<tr><td>8 (parameter 2)</td><td colspan="2">Sub-index number</td></tr>
<tr><td>9 (parameter 3)</td><td>Attribute</td><td># elements</td></tr>
<tr><td>10 (parameter 3)</td><td colspan="2">Parameter number</td></tr>
<tr><td>11 (parameter 3)</td><td colspan="2">Sub-index number</td></tr>
<tr><td>...</td><td></td><td></td></tr>
<tr><td>N (data parameter 1)</td><td>Format</td><td># elements</td></tr>
<tr><td>N+1 (data parameter 1)</td><td>Data</td><td>Data</td></tr>
<tr><td>N (data parameter 2)</td><td>Format</td><td># elements</td></tr>
<tr><td>N+1 (data parameter 2)</td><td>Data</td><td>Data</td></tr>
<tr><td>N (data parameter 3)</td><td>Format</td><td># elements</td></tr>
<tr><td>N+1 (data parameter 3)</td><td>Data</td><td>Data</td></tr>
<tr><td>N+1 (data parameter 3)</td><td>Data</td><td>Data</td></tr>
<tr><td>N+1 (data parameter 3)</td><td>Data</td><td>Data</td></tr>
</table>
</div>

## 5.7 Header

##### Request number:

The master uses the request # to handle the response from the I/O device. The I/O device mirrors this number in its response.

##### Request ID:

- 1 = request parameter

- 2 = change parameter

<span id="page-45"></span>

##### Axis:

- Always leave this to 0.

- Only used in multi-axis systems.

##### Number of parameters:

Number of parameters to read or write.

## 5.8 Parameter Block

Provide the following 5 values for each parameter to read:

- Attribute to be read:

   - ¢ 10 = value.

   - ¢ 20 = description.

   - ¢ 30 = text.

- The number of elements to read when the parameter is indexed.

- Read attribute.

- The number of the parameter to read.

- Pointer to the sub-index.

## 5.9 Data Block

#### Format

The format of the information to write:

- 2: integer 8

- 3: integer 16

- 4: integer 32

- 5: unsigned 8

- 6: unsigned 16

- 7: unsigned 32

- 9: visible string

- 33: normalized value 2 bytes

- 35: bit sequence of 16 boolean variables

- 54: time difference without date

The drive-specific programming guide contains parameter descriptions, including parameter number, format, and other relevant information

#### Data

The data is the actual value to transfer. The amount of data has to be exactly the size requested in the parameter block. If the size differs, the request generates an error.

On a successful transmission of a request command, the master can read the response from the drive. The response looks very much like the requested command. The response only consists of 2 blocks: the header and the data block.

<span id="page-46"></span>

**Table 24: Response Telegram**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 header</td><td>Request #</td><td>Request ID</td></tr>
<tr><td>2 header</td><td>Axis</td><td># parameter</td></tr>
<tr><td>3 (data parameter 1)</td><td>Format</td><td>Error code</td></tr>
<tr><td>4 (data parameter 1)</td><td>Data</td><td>Data</td></tr>
<tr><td>5 (data parameter 2)</td><td>Format</td><td>Error code</td></tr>
<tr><td>6 (data parameter 2)</td><td>Data</td><td>Data</td></tr>
<tr><td>7 (data parameter 3)</td><td>Format</td><td>Error code</td></tr>
<tr><td>8 (data parameter 3)</td><td>Data</td><td>Data</td></tr>
<tr><td>9 (data parameter 3)</td><td>Data</td><td>Data</td></tr>
<tr><td>10 (data parameter 3)</td><td>Data</td><td>Data</td></tr>
</table>
</div>

#### Error code

If the I/O device discovers an error during the execution of the command, it sets the error code to the following values:

**Table 25: Error Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>0x00</td><td>Unknown parameter.</td></tr>
<tr><td>0x01</td><td>Parameter is read-only.</td></tr>
<tr><td>0x02</td><td>Value out of range due to maximum/minimum value.</td></tr>
<tr><td>0x03</td><td>Wrong sub-index.</td></tr>
<tr><td>0x04</td><td>Parameter is not an array.</td></tr>
<tr><td>0x05</td><td>Wrong data type (wrong data length).</td></tr>
<tr><td>0x06</td><td>It is not allowed to set this parameter (only reset).</td></tr>
<tr><td>0x07</td><td>The descriptive element is read-only.</td></tr>
<tr><td>0x09</td><td>No description available (only value).</td></tr>
<tr><td>0x0b</td><td>Process control not possible.</td></tr>
<tr><td>0x0f</td><td>No text array available (only value).</td></tr>
<tr><td>0x11</td><td>Not possible in the current state.</td></tr>
<tr><td>0x14</td><td>Value out of range due to the drive state/configuration.</td></tr>
<tr><td>0x15</td><td>Reply too long (more than 240 bytes)</td></tr>
<tr><td>0x16</td><td>Wrong parameter address (unknown or unsupported value for attribute, element, parameter num-ber, sub-index, or illegal combination).</td></tr>
<tr><td>0x17</td><td>Illegal format (for writing).</td></tr>
<tr><td>0x18</td><td>Value amount is not consistent.</td></tr>
<tr><td>0x65</td><td>Wrong axis: action not possible with this axis.</td></tr>
<tr><td>0x66</td><td>Unknown service request.</td></tr>
<tr><td>0x67</td><td>This service is not possible with multi-parameter access.</td></tr>
<tr><td>0x68</td><td>Parameter value cannot be read from bus.</td></tr>
</table>
</div>

<span id="page-47"></span>
