# Group 5.35 Signal Converter

## Group 5.35.1 Signal Converter Status

### P 5.35.1.1 Converted Signal 1

Readout from Signal Converter 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6700</td><td><strong>Unit:</strong></td><td>SigConvOutputUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.35.1.2 Converted Signal 2

Readout from Signal Converter 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6701</td><td><strong>Unit:</strong></td><td>SigConvOutputUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

P 5.35.1.3 Converted Signal 3

Readout from Signal Converter 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6702</td><td><strong>Unit:</strong></td><td>SigConvOutputUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

Group 5.35.2 Signal Converter 1

P 5.35.2.1 Signal 1 Input Terminal

<span id="page-251"></span>

Set the input for the signal conversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6703</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.2.2 Signal Converter 1 Min. Scaling

Set the minimum scaling value of the input signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6709</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.2.3 Signal Converter 1 Max. Scaling

Set the maximum scaling value of the input signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6706</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.2.4 Signal Converter 1 Method

Select the conversion method for Signal Converter 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (K-factor Pressure to Flow)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6712</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>K-factor Pressure to Flow</td><td></td></tr>
<tr><td>1</td><td>Pressure to Temperature</td><td>This function is relevant for compressor and refrigeration systems. Converting pressure to temperature is considered a stable and reliable method to acquire the temperature of the system.</td></tr>
</table>
</div>

## Group 5.35.3 Signal Converter 2

### P 5.35.3.1 Signal 2 Input Terminal

Set the input for the signal conversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6704</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.3.2 Signal Converter 2 Min. Scaling

Set the minimum scaling value of the input signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
</table>
</div>

<span id="page-252"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6710</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.3.3 Signal Converter 2 Max. Scaling

Set the maximum scaling value of the input signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6707</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.3.4 Signal Converter 2 Method

Select the conversion method for Signal Converter 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (K-factor Pressure to Flow)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6713</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>K-factor Pressure to Flow</td><td></td></tr>
<tr><td>1</td><td>Pressure to Temperature</td><td>This function is relevant for compressor and refrigeration systems. Converting pressure to temperature is considered a stable and reliable method to acquire the temperature of the system.</td></tr>
</table>
</div>

## Group 5.35.4 Signal Converter 3

### P 5.35.4.1 Signal 3 Input Terminal

Set the input for the signal conversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6705</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.4.2 Signal Converter 3 Min. Scaling

Set the minimum scaling value of the input signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6711</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.4.3 Signal Converter 3 Max. Scaling

Set the maximum scaling value of the input signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6708</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-253"></span>

### P 5.35.4.4 Signal Converter 3 Method

Select the conversion method for Signal Converter 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (K-factor Pressure to Flow)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6714</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>K-factor Pressure to Flow</td><td></td></tr>
<tr><td>1</td><td>Pressure to Temperature</td><td>This function is relevant for compressor and refrigeration systems. Converting pressure to temperature is considered a stable and reliable method to acquire the temperature of the system.</td></tr>
</table>
</div>

## Group 5.35.5 Pressure to Flow Conversion

### P 5.35.5.1 Fan K-factor

Set the K-factor value to use for Pressure to Flow Conversions. Refer to the fan manufacturer's datasheet or product label.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6715</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.5.2 Fan K-factor manufacturer

Select the method for using the K-factor value from the fan manufacturer's datasheet. Fan manufacturers use the K-factor in different ways. Refer to the Application Guide.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Danfoss, Gebhardt, Rosenberg, Comefri, Nicotra-Gebhardt)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6719</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Ebm-Papst, Ziehl-Abbeg, Ziehl, Nicotra|Unit In: 'Pa' | Unit Out: 'm³/h' | Formula: 'q = k * sqrt(Δp)'.|
|2|Ziehl-Abbeg|Unit In: 'Pa' | Unit Out: 'm³/h' | Formula: 'q = sqrt(ρ_20 / ρ) * k *<br>sqrt(Δp)'.|
|3|Danfoss, Gebhardt, Rosenberg, Comefri,<br>Nicotra-Gebhardt|Unit In: 'Pa' | Unit Out: 'm³/h' | Formula: 'q = k * sqrt(2 / ρ * Δp)'.|
|4|Fläkt Woods|Unit In: 'Pa' | Unit Out: 'm³/s' | Formula: 'q = 1 / k * sqrt(Δp)'.|
|5|NOVENCO|Unit In: 'Pa' | Unit Out: 'm³/s' | Formula: 'q = k * sqrt(Δp)'.|
|6|Greenheck|Unit In: 'in WG' | Unit Out: 'ft³/min' | Formula: 'q = k * sqrt(Δp / ρ)'<br>with ρ in unit 'lb / ft³ * °F'.|

### P 5.35.5.3 Air Density

<span id="page-254"></span>

Set the air density for Pressure to Flow Conversions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.2</td><td><strong>Parameter Type:</strong></td><td>Range (0.1 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6716</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.5.4 Signal Unit

Set the unit of the signal provided to the conversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Pa)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6717</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>mbar</td><td>Pressure in millibars.</td></tr>
<tr><td>1</td><td>bar</td><td>Pressure in bars.</td></tr>
<tr><td>2</td><td>Pa</td><td>Pressure in pascals.</td></tr>
<tr><td>3</td><td>kPa</td><td>Pressure in kilopascals.</td></tr>
<tr><td>19</td><td>m WG</td><td>Meter water gauge.</td></tr>
<tr><td>20</td><td>mm Hg</td><td>Millimeters of mercury.</td></tr>
<tr><td>32</td><td>psi</td><td>lb/in².</td></tr>
<tr><td>33</td><td>in WG</td><td>Inches of water.</td></tr>
<tr><td>34</td><td>in Hg</td><td>Inches of mercury.</td></tr>
<tr><td>35</td><td>ft WG</td><td>Feet of water.</td></tr>
</table>
</div>

### P 5.35.5.5 Flow Unit

Set the output unit of the flow conversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (m³/h)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6718</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9</td><td>m³/h</td><td>Cubic meters per hour.</td></tr>
<tr><td>7</td><td>m³/s</td><td>Cubic meters per second.</td></tr>
<tr><td>17</td><td>ft³/min</td><td>Cubic feet per minute.</td></tr>
</table>
</div>

## Group 5.35.6 Pressure to Temperature

### P 5.35.6.1 Refrigerant

Choose the type of refrigerant, or apply custom coefficients.

<span id="page-255"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4 (R22)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6351</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Customized</td><td></td></tr>
<tr><td>1</td><td>R12</td><td></td></tr>
<tr><td>2</td><td>R13</td><td></td></tr>
<tr><td>3</td><td>R13B1</td><td></td></tr>
<tr><td>4</td><td>R22</td><td></td></tr>
<tr><td>5</td><td>R23</td><td></td></tr>
<tr><td>6</td><td>R32</td><td></td></tr>
<tr><td>7</td><td>R114</td><td></td></tr>
<tr><td>8</td><td>R123</td><td></td></tr>
<tr><td>9</td><td>R125</td><td></td></tr>
<tr><td>10</td><td>R134a</td><td></td></tr>
<tr><td>11</td><td>R142b</td><td></td></tr>
<tr><td>12</td><td>R152a</td><td></td></tr>
<tr><td>13</td><td>R170</td><td></td></tr>
<tr><td>14</td><td>R227ea</td><td></td></tr>
<tr><td>15</td><td>R236ea</td><td></td></tr>
<tr><td>16</td><td>R236fa</td><td></td></tr>
<tr><td>17</td><td>R245fa</td><td></td></tr>
<tr><td>18</td><td>R290</td><td></td></tr>
<tr><td>19</td><td>R401A</td><td></td></tr>
<tr><td>20</td><td>R401B</td><td></td></tr>
<tr><td>21</td><td>R402A</td><td></td></tr>
<tr><td>22</td><td>R402B</td><td></td></tr>
<tr><td>23</td><td>R403B</td><td></td></tr>
<tr><td>24</td><td>R404A</td><td></td></tr>
<tr><td>25</td><td>R406A</td><td></td></tr>
<tr><td>26</td><td>R407A</td><td></td></tr>
<tr><td>27</td><td>R407B</td><td></td></tr>
<tr><td>28</td><td>R407C</td><td></td></tr>
<tr><td>29</td><td>R407D</td><td></td></tr>
<tr><td>30</td><td>R407F</td><td></td></tr>
<tr><td>31</td><td>R407H</td><td></td></tr>
</table>
</div>

![](../../_img/p0255-04.png){width=720px}

<span id="page-256"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>32</td><td>R408A</td><td></td></tr>
<tr><td>33</td><td>R409A</td><td></td></tr>
<tr><td>34</td><td>R409B</td><td></td></tr>
<tr><td>35</td><td>R410A</td><td></td></tr>
<tr><td>36</td><td>R413A</td><td></td></tr>
<tr><td>37</td><td>R414B</td><td></td></tr>
<tr><td>38</td><td>R416A</td><td></td></tr>
<tr><td>39</td><td>R417A</td><td></td></tr>
<tr><td>40</td><td>R417C</td><td></td></tr>
<tr><td>41</td><td>R420A</td><td></td></tr>
<tr><td>42</td><td>R421A</td><td></td></tr>
<tr><td>43</td><td>R422A</td><td></td></tr>
<tr><td>44</td><td>R422B</td><td></td></tr>
<tr><td>45</td><td>R422C</td><td></td></tr>
<tr><td>46</td><td>R422D</td><td></td></tr>
<tr><td>47</td><td>R424A</td><td></td></tr>
<tr><td>48</td><td>R427A</td><td></td></tr>
<tr><td>49</td><td>R434A</td><td></td></tr>
<tr><td>50</td><td>R438A</td><td></td></tr>
<tr><td>51</td><td>R442A</td><td></td></tr>
<tr><td>52</td><td>R443A</td><td></td></tr>
<tr><td>53</td><td>R444A</td><td></td></tr>
<tr><td>54</td><td>R444B</td><td></td></tr>
<tr><td>55</td><td>R445A</td><td></td></tr>
<tr><td>56</td><td>R447A</td><td></td></tr>
<tr><td>57</td><td>R448A</td><td></td></tr>
<tr><td>58</td><td>R449A</td><td></td></tr>
<tr><td>59</td><td>449B</td><td></td></tr>
<tr><td>60</td><td>R449C</td><td></td></tr>
<tr><td>61</td><td>R450A</td><td></td></tr>
<tr><td>62</td><td>R452A</td><td></td></tr>
<tr><td>63</td><td>R452B</td><td></td></tr>
<tr><td>64</td><td>R453A</td><td></td></tr>
<tr><td>65</td><td>R454A</td><td></td></tr>
<tr><td>66</td><td>R454B</td><td></td></tr>
<tr><td>67</td><td>R454C</td><td></td></tr>
<tr><td>68</td><td>R455A</td><td></td></tr>
</table>
</div>

<span id="page-257"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>69</td><td>R463A</td><td></td></tr>
<tr><td>70</td><td>R469A</td><td></td></tr>
<tr><td>71</td><td>R500</td><td></td></tr>
<tr><td>72</td><td>R502</td><td></td></tr>
<tr><td>73</td><td>R503</td><td></td></tr>
<tr><td>74</td><td>R507A</td><td></td></tr>
<tr><td>75</td><td>R508B</td><td></td></tr>
<tr><td>76</td><td>R511A</td><td></td></tr>
<tr><td>77</td><td>R513A</td><td></td></tr>
<tr><td>78</td><td>R516A</td><td></td></tr>
<tr><td>79</td><td>R600</td><td></td></tr>
<tr><td>80</td><td>R600a</td><td></td></tr>
<tr><td>81</td><td>R601</td><td></td></tr>
<tr><td>82</td><td>R601a</td><td></td></tr>
<tr><td>83</td><td>R717</td><td></td></tr>
<tr><td>84</td><td>R744</td><td></td></tr>
<tr><td>85</td><td>R744A</td><td></td></tr>
<tr><td>86</td><td>R1150</td><td></td></tr>
<tr><td>87</td><td>R1224yd(Z)</td><td></td></tr>
<tr><td>88</td><td>R1233zdE</td><td></td></tr>
<tr><td>89</td><td>R1234yf</td><td></td></tr>
<tr><td>90</td><td>R1234zeE</td><td></td></tr>
<tr><td>91</td><td>R1234zeZ</td><td></td></tr>
<tr><td>92</td><td>R1270</td><td></td></tr>
<tr><td>93</td><td>R1336mzz(Z)</td><td></td></tr>
</table>
</div>

### P 5.35.6.2 Temperature Unit

Select the unit for temperature.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>21 (°C)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6350</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>21</td><td>°C</td><td>Degrees Celcius.</td></tr>
<tr><td>22</td><td>°F</td><td>Degrees Fahrenheit.</td></tr>
</table>
</div>

### P 5.35.6.3 Signal Unit

<span id="page-258"></span>

Set the unit of the signal provided to the conversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (bar)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6720</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>mbar</td><td>Pressure in millibars.</td></tr>
<tr><td>1</td><td>bar</td><td>Pressure in bars.</td></tr>
<tr><td>2</td><td>Pa</td><td>Pressure in pascals.</td></tr>
<tr><td>3</td><td>kPa</td><td>Pressure in kilopascals.</td></tr>
<tr><td>19</td><td>m WG</td><td>Meter water gauge.</td></tr>
<tr><td>20</td><td>mm Hg</td><td>Millimeters of mercury.</td></tr>
<tr><td>32</td><td>psi</td><td>lb/in².</td></tr>
<tr><td>33</td><td>in WG</td><td>Inches of water.</td></tr>
<tr><td>34</td><td>in Hg</td><td>Inches of mercury.</td></tr>
<tr><td>35</td><td>ft WG</td><td>Feet of water.</td></tr>
</table>
</div>

### P 5.35.6.4 Refrigerant Const. A1

Displays the value of refrigerant constant A1. Modifying the displayed value will change the refrigerant type to "Customized".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6352</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.6.5 Refrigerant Const. A2

Displays the value of refrigerant constant A2. Modifying the displayed value will change the refrigerant type to "Customized".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6353</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.35.6.6 Refrigerant Const. A3

Displays the value of refrigerant constant A3. Modifying the displayed value will change the refrigerant type to "Customized".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000000 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6354</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
