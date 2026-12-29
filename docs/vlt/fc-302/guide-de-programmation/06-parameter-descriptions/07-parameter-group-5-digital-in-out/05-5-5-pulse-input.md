# 6.7.5 5-5* Pulse Input

![](../../_img/p0257-04.png){width=33px}

The following parameters are only available in FC 302:

- Parameter 5-50 Term. 29 Low Frequency l Parameter 5-51 Term. 29 High Frequency l Parameter 5-52 Term. 29 Low Ref./Feedb. Value

- Parameter 5-53 Term. 29 High Ref./Feedb. Value

- Parameter 5-54 Pulse Filter Time Constant #29

The pulse input parameters are used to define an appropriate window for the impulse reference area by configuring the scaling and filter settings for the pulse inputs. Input terminals 29 or 33 act as frequency reference inputs. Set terminal 29 (parameter 5-13 Terminal 29 Digital Input) or terminal 33 (parameter 5-15 Terminal 33 Digital Input) to [32] Pulse input. If terminal 29 is used, set parameter 5-10 Terminal 27 Mode to [0] Input.

![](../../_img/p0257-10.png){width=682px}

**Figure 69: Pulse Input**

## 5-50 Term. 29 Low Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 110000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0257-14.png){width=720px}

<span id="page-258"></span>

Enter the low frequency limit corresponding to the low motor shaft speed (that is low reference value) in parameter 5-52 Term. 29 Low Ref./Feedb. Value. Refer to Figure 69.

## 5-51 Term. 29 High Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 110000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high frequency limit corresponding to the high motor shaft speed (that is high reference value) in parameter 5-53 Term. 29 High Ref./Feedb. Value.

## 5-52 Term. 29 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low reference value limit for the motor shaft speed [RPM]. This is also the lowest feedback value, see also parameter 5-57 Term. 33 Low Ref./Feedb. Value. Set terminal 29 to digital input (parameter 5-02 Terminal 29 Mode = [0] Input (default) and parameter 5-13 Terminal 29 Digital Input = applicable value).

## 5-53 Term. 29 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high reference value [RPM] for the motor shaft speed and the high feedback value, see also parameter 5-58 Term. 33 High Ref./ Feedb. Value. Select terminal 29 as a digital input (parameter 5-02 Terminal 29 Mode = [0] Input (default) and parameter 5-13 Terminal 29 Digital Input = applicable value).

## 5-54 Pulse Filter Time Constant #29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 1000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Enter the pulse filter time constant. The pulse filter dampens oscillations of the feedback signal. If there is a lot of noise in the system, this is an advantage. A high time constant value results in better dampening but also increases the time delay through the filter.

## 5-55 Term. 33 Low Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 Hz</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 110000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0258-16.png){width=701px}

<span id="page-259"></span>

Enter the low frequency corresponding to the low motor shaft speed (that is low reference value) in parameter 5-57 Term. 33 Low Ref./ Feedb. Value.

## 5-56 Term. 33 High Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 110000 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high frequency corresponding to the high motor shaft speed (that is high reference value) in parameter 5-58 Term. 33 High Ref./Feedb. Value.

## 5-57 Term. 33 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low reference value [RPM] for the motor shaft speed. This is also the low feedback value, see also parameter 5-52 Term. 29 Low Ref./Feedb. Value.

## 5-58 Term. 33 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high reference value [RPM] for the motor shaft speed. See also parameter 5-53 Term. 29 High Ref./Feedb. Value.

## 5-59 Pulse Filter Time Constant #33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 1000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the pulse filter time constant. The low-pass filter reduces the influence and dampens oscillations on the feedback signal from the control. This is an advantage if there is a lot of noise in the system.
