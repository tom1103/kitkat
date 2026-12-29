# 7 Application Examples

## 7.1 Example: Working with Instance 101/151 Process

This example shows how to work with I/O instance 101/151, which consists of control word/status word and reference/main actual value. The instance 101/151 also has 2 extra words, which can be programmed to monitor process signals, as shown in Illustration 7.1.

![](_img/p0040-06.png){width=307px}

*Illustration 7.1 Instance 101/151 Process*

The application requires monitoring of the motor torque and digital input, so PCD 3 is set up to read the actual motor torque. PCD 4 is set up to monitor the state of an external sensor via the process signal digital input. The sensor is connected to digital input 18.

An external device is also controlled via control word bit 11 and the built-in relay of the frequency converter.

Reversing is permitted only when the reversing bit 15 in the control word and the digital input 19 are set to high.

For safety reasons the frequency converter stops the motor when:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Function</strong></th><th><strong>Setting</strong></th></tr>
<tr><td>Parameter 4-10 Motor Speed Direction</td><td>Motor speed range/direction</td><td>[2] Both directions</td></tr>
<tr><td>Parameter 5-10 Termin al 18 Digital Input</td><td>Digital input 18</td><td>[0] No operation</td></tr>
<tr><td>Parameter 5-11 Termin al 19 Digital Input</td><td>Digital input 19</td><td>[10] Reversing</td></tr>
<tr><td>Parameter 5-40 Functio n Relay</td><td>Function relay</td><td>[36] Control word bit 11<br>[37] Control word bit 12</td></tr>
<tr><td>Parameter 8-03 Control Word Timeout Time</td><td>Control word timeout time</td><td>1.0 s</td></tr>
<tr><td>Parameter 8-04 Control Word Timeout Function</td><td>Control word timeout function</td><td>[2] Stop</td></tr>
<tr><td>Parameter 8-10 Control Word Proﬁle</td><td>Control word proﬁle</td><td>FC Proﬁle</td></tr>
<tr><td>Parameter 8-50 Coastin g Select</td><td>Coasting select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-51 Quick Stop Select</td><td>Quick-stop select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-52 DC Brake Select</td><td>DC-brake select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-53 Start Select</td><td>Start select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-54 Reversi ng Select</td><td>Reversing select</td><td>[2] Logic AND</td></tr>
<tr><td>Parameter 8-55 Set-up Select</td><td>Set-up select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 8-56 Preset Reference Select</td><td>Preset reference select</td><td>[1] Bus</td></tr>
<tr><td>Parameter 10-01 Baud Rate Select</td><td>Baud rate select</td><td>Set to match other DeviceNet stations</td></tr>
<tr><td>Parameter 10-02 MAC ID</td><td>MAC ID</td><td>Set desired station address</td></tr>
<tr><td>Parameter 10-10 Proces s Data Type Selection</td><td>Process data type selection</td><td>[1] Instance 101/151</td></tr>
<tr><td>Parameter 10-12 Proces s Data Conﬁg Read</td><td>Process Data Conﬁg Read</td><td>PCD 3: Torque PCD 4: Digital input</td></tr>
</table>
</div>

**Table 7.1 Function and Setting of the Parameters**

- The DeviceNet cable is broken.

- The master has a system failure.

- The PLC is in stop mode.

<span id="page-41"></span>

### 7.1.1 Example of PLC Programming

In this example, instance 101/151 is placed in the following input/output address, see Table 7.2 and Table 7.3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Input address</strong></td><td>0.0–0.15</td><td>0.16–0.31</td><td>1.0–1.15</td><td>1.16–1.31</td></tr>
<tr><td><strong>Set-up</strong></td><td>Status word</td><td>MAV</td><td>Motor torque</td><td>Digital input</td></tr>
</table>
</div>

**Table 7.2 Input Address**

![](_img/p0041-07.png){width=307px}

![](_img/p0041-08.png){width=307px}

![](_img/p0041-09.png){width=107px}

*Illustration 7.3 Output*

**Illustration 7.2 Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Output address</strong></td><td>0.0–0.15</td><td>0.16–0.31</td><td>1.0–1.15</td><td>1.16–1.31</td></tr>
<tr><td><strong>Set-up</strong></td><td>Control word</td><td>Reference</td><td>Not used</td><td>Not used</td></tr>
</table>
</div>

**Table 7.3 Output Address**

<span id="page-42"></span>
