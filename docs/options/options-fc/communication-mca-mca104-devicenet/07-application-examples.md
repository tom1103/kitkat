# 7 Application Examples

## 7.1 Example: Working with Instance 101/151 Process

This example shows how to work with I/O instance 101/151, which consists of control word/status word and reference/main actual value. The instance 101/151 also has 2 extra words, which can be programmed to monitor process signals, as shown in Illustration 7.1.

![](_img/p0040-06.png){width=307px}

*Illustration 7.1 Instance 101/151 Process*

The application requires monitoring of the motor torque and digital input, so PCD 3 is set up to read the actual motor torque. PCD 4 is set up to monitor the state of an external sensor via the process signal digital input. The sensor is connected to digital input 18.

An external device is also controlled via control word bit 11 and the built-in relay of the frequency converter.

Reversing is permitted only when the reversing bit 15 in the control word and the digital input 19 are set to high.

For safety reasons the frequency converter stops the motor when:

|**Parameter**|**Function**|**Setting**|
|---|---|---|
|Parameter 4-10 Motor<br>Speed Direction|Motor speed range/<br>direction|[2] Both<br>directions|
|Parameter 5-10 Termin<br>al 18 Digital Input|Digital input 18|[0] No operation|
|Parameter 5-11 Termin<br>al 19 Digital Input|Digital input 19|[10] Reversing|
|Parameter 5-40 Functio<br>n Relay|Function relay|[36] Control word<br>bit 11<br>[37] Control word<br>bit 12|
|Parameter 8-03 Control<br>Word Timeout Time|Control word timeout<br>time|1.0 s|
|Parameter 8-04 Control<br>Word Timeout Function|Control word timeout<br>function|[2] Stop|
|Parameter 8-10 Control<br>Word Profile|Control word profile|FC Profile|
|Parameter 8-50 Coastin<br>g Select|Coasting select|[1] Bus|
|Parameter 8-51 Quick<br>Stop Select|Quick-stop select|[1] Bus|
|Parameter 8-52 DC<br>Brake Select|DC-brake select|[1] Bus|
|Parameter 8-53 Start<br>Select|Start select|[1] Bus|
|Parameter 8-54 Reversi<br>ng Select|Reversing select|[2] Logic AND|
|Parameter 8-55 Set-up<br>Select|Set-up select|[1] Bus|
|Parameter 8-56 Preset<br>Reference Select|Preset reference<br>select|[1] Bus|
|Parameter 10-01 Baud<br>Rate Select|Baud rate select|Set to match<br>other DeviceNet<br>stations|
|Parameter 10-02 MAC<br>ID|MAC ID|Set desired<br>station address|
|Parameter 10-10 Proces<br>s Data Type Selection|Process data type<br>selection|[1] Instance<br>101/151|
|Parameter 10-12 Proces<br>s Data Config Read|Process Data Config<br>Read|PCD 3: Torque<br>PCD 4: Digital<br>input|

**Table 7.1 Function and Setting of the Parameters**

- The DeviceNet cable is broken.

- The master has a system failure.

- The PLC is in stop mode.

<span id="page-41"></span>

### 7.1.1 Example of PLC Programming

In this example, instance 101/151 is placed in the following input/output address, see Table 7.2 and Table 7.3.

|**Input**|0.0–0.15|0.16–0.31|1.0–1.15|1.16–1.31|
|---|---|---|---|---|
|**address**|||||
|**Set-up**|Status|MAV|Motor|Digital|
||word||torque|input|

**Table 7.2 Input Address**

![](_img/p0041-07.png){width=307px}

![](_img/p0041-08.png){width=307px}

![](_img/p0041-09.png){width=107px}

*Illustration 7.3 Output*

**Illustration 7.2 Input**

|**Output**|0.0–0.15|0.16–0.31|1.0–1.15|1.16–1.31|
|---|---|---|---|---|
|**address**|||||
|**Set-up**|Control<br>word|Reference|Not used|Not used|

**Table 7.3 Output Address**

<span id="page-42"></span>
