# 8.6 Cooling and Power Loss

## 8.6.1 Power Losses

### 8.6.1.1 Overview

The frequency converter dissipates heat due to power loss when powered on and running. The main heat dissipating sources are:

- Cooling of power components (IGBTs, SCRs, or rectifiers).

- DC-link inductor (in 6-pulse drives), or LCL filter (in ultra low-harmonic drives)

- DC-link capacitors

- Busbars

The frequency converters can be mounted side by side, and a speed-controlled fan is used for forced cooling.

The power losses of the frequency converter are listed in 8.6.1.2 <u>Power Loss, 6-pulse Frequency Converters</u> and 8.6.1.3 <u>Power Loss, Ultra Low-Harmonic Frequency Converters.  Power loss data at other operating points according to IEC 61800-9-2 is available in MyDrive®</u> [Energy (https://energy.mydrive.danfoss.com/).](https://energy.mydrive.danfoss.com/)

### 8.6.1.2 Power Loss, 6-pulse Frequency Converters

**Table 49: Power Loss by Unit, 6-pulse Frequency Converters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th rowspan="2"><strong>Frame</strong></th><th colspan="2"><strong>Low overload</strong></th><th colspan="2"><strong>High overload</strong></th></tr>
<tr><td><strong>Ptyp</strong>(2)(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)(3)<strong>[W]</strong></td><td><strong>Ptyp</strong>(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)<strong>[W]</strong></td></tr>
<tr><td rowspan="2">3N04-03A0</td><td>FA02</td><td>38</td><td>54</td><td>36</td><td>48</td></tr>
<tr><td>FK03/FB03</td><td>44</td><td>60</td><td>42</td><td>53</td></tr>
<tr><td rowspan="2">3N04-04A0</td><td>FA02</td><td>37</td><td>61</td><td>32</td><td>48</td></tr>
<tr><td>FK03/FB03</td><td>49</td><td>73</td><td>44</td><td>60</td></tr>
<tr><td rowspan="2">3N04-05A6</td><td>FA02</td><td>43</td><td>72</td><td>36</td><td>54</td></tr>
<tr><td>FK03/FB03</td><td>57</td><td>86</td><td>49</td><td>68</td></tr>
<tr><td rowspan="2">3N04-07A2</td><td>FA02</td><td>52</td><td>92</td><td>44</td><td>72</td></tr>
<tr><td>FK03/FB03</td><td>66</td><td>107</td><td>57</td><td>86</td></tr>
<tr><td rowspan="2">3N04-09A2 3N04-09A4</td><td>FA02</td><td>65</td><td>127</td><td>53</td><td>94</td></tr>
<tr><td>FK03/FB03</td><td>76</td><td>142</td><td>64</td><td>108</td></tr>
<tr><td rowspan="2">3N04-12A5</td><td>FA02</td><td>66</td><td>152</td><td>59</td><td>103</td></tr>
<tr><td>FK03/FB03</td><td>84</td><td>179</td><td>76</td><td>126</td></tr>
<tr><td rowspan="2">3N04-16A0</td><td>FA02</td><td>93</td><td>229</td><td>75</td><td>169</td></tr>
<tr><td>FK03/FB03</td><td>105</td><td>229</td><td>91</td><td>176</td></tr>
<tr><td rowspan="2">3N04-24A0</td><td>FA04</td><td>123</td><td>295</td><td>87</td><td>182</td></tr>
<tr><td>FK03/FB03</td><td>142</td><td>342</td><td>103</td><td>213</td></tr>
<tr><td rowspan="2">3N04-31A0</td><td>FA04</td><td>160</td><td>384</td><td>128</td><td>283</td></tr>
<tr><td>FK05/FB05</td><td>187</td><td>432</td><td>152</td><td>319</td></tr>
<tr><td rowspan="2">3N04-38A0</td><td>FA04</td><td>201</td><td>514</td><td>165</td><td>396</td></tr>
<tr><td>FK05/FB05</td><td>215</td><td>529</td><td>179</td><td>408</td></tr>
</table>
</div>

<span id="page-73"></span>

**Table 49: Power Loss by Unit, 6-pulse Frequency Converters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th rowspan="2"><strong>Frame</strong></th><th colspan="2"><strong>Low overload</strong></th><th colspan="2"><strong>High overload</strong></th></tr>
<tr><td><strong>Ptyp</strong>(2)(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)(3)<strong>[W]</strong></td><td><strong>Ptyp</strong>(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)<strong>[W]</strong></td></tr>
<tr><td rowspan="2">3N04-43A0 3N04-44A0</td><td>FA05</td><td>219</td><td>544</td><td>191</td><td>452</td></tr>
<tr><td>FK05/FB05</td><td>247</td><td>615</td><td>214</td><td>506</td></tr>
<tr><td>3N04-61A0</td><td>Fx06</td><td>264</td><td>608</td><td>203</td><td>433</td></tr>
<tr><td>3N04-73A0</td><td>Fx06</td><td>314</td><td>761</td><td>261</td><td>602</td></tr>
<tr><td>3N04-90A0</td><td>Fx07</td><td>365</td><td>886</td><td>307</td><td>681</td></tr>
<tr><td>3N04-106A</td><td>Fx07</td><td>429</td><td>1062</td><td>366</td><td>863</td></tr>
<tr><td>3N04-147A</td><td>Fx08</td><td>571</td><td>1508</td><td>414</td><td>991</td></tr>
<tr><td>3N04-170A</td><td>Fx08</td><td>701</td><td>1810</td><td>608</td><td>1514</td></tr>
<tr><td>3N04-206A</td><td>Fx09</td><td>976</td><td>2316</td><td>827</td><td>1867</td></tr>
<tr><td>3N04-245A</td><td>Fx09</td><td>1114</td><td>2651</td><td>955</td><td>2172</td></tr>
<tr><td>3N04-302A</td><td>Fx09</td><td>1369</td><td>3438</td><td>1118</td><td>2658</td></tr>
<tr><td>3N04-385A</td><td>Fx09</td><td>1648</td><td>4053</td><td>1357</td><td>3041</td></tr>
<tr><td>3N04-395A</td><td>Fx10</td><td>1764</td><td>4061</td><td>1445</td><td>3029</td></tr>
<tr><td>3N04-480A</td><td>Fx10</td><td>2117</td><td>5123</td><td>1732</td><td>3969</td></tr>
<tr><td>3N04-588A</td><td>Fx10</td><td>2570</td><td>6348</td><td>2111</td><td>4975</td></tr>
<tr><td>3N04-658A</td><td>Fx11</td><td>3235</td><td>7576</td><td>2940</td><td>6698</td></tr>
<tr><td>3N04-736A</td><td>Fx11</td><td>3578</td><td>8553</td><td>3242</td><td>7539</td></tr>
<tr><td>3N04-799A</td><td>Fx11</td><td>3854</td><td>9339</td><td>3400</td><td>7962</td></tr>
<tr><td>3N04-893A</td><td>Fx12</td><td>4438</td><td>10547</td><td>4045</td><td>9321</td></tr>
<tr><td>3N04-1000</td><td>Fx12</td><td>4869</td><td>11823</td><td>4357</td><td>10207</td></tr>
<tr><td>3N04-1120</td><td>Fx12</td><td>5152</td><td>13354</td><td>4622</td><td>11638</td></tr>
<tr><td>3N04-1260</td><td>Fx12</td><td>5772</td><td>15402</td><td>5042</td><td>12981</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating code of the model code. For more information, see 12.2.1 Overview._

_2) Absolute power loss at 50% rated output frequency, and 50% of rated current._

_3) Absolute power loss at 100% rated output frequency, and 100% of rated current._

### 8.6.1.3 Power Loss, Ultra Low-Harmonic Frequency Converters

**Table 50: Power Loss by Unit, Ultra Low-Harmonic Frequency Converters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="2"><strong>Low overload</strong></th><th colspan="2"><strong>High overload</strong></th></tr>
<tr><td><strong>Ptyp</strong>(2)(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)(3)<strong>[W]</strong></td><td><strong>Ptyp</strong>(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)<strong>[W]</strong></td></tr>
<tr><td>3H04-43A0</td><td>272</td><td>603</td><td>241</td><td>471</td></tr>
<tr><td>3H04-61A0</td><td>348</td><td>889</td><td>272</td><td>603</td></tr>
<tr><td>3H04-73A0</td><td>409</td><td>1174</td><td>348</td><td>889</td></tr>
<tr><td>3H04-90A0</td><td>471</td><td>1387</td><td>409</td><td>1174</td></tr>
<tr><td>3H04-106A</td><td>579</td><td>1857</td><td>471</td><td>1387</td></tr>
<tr><td>3H04-147A</td><td>490</td><td>1728</td><td>449</td><td>1067</td></tr>
</table>
</div>

![](../_img/p0073-09.png){width=720px}

<span id="page-74"></span>

**Table 50: Power Loss by Unit, Ultra Low-Harmonic Frequency Converters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="2"><strong>Low overload</strong></th><th colspan="2"><strong>High overload</strong></th></tr>
<tr><td><strong>Ptyp</strong>(2)(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)(3)<strong>[W]</strong></td><td><strong>Ptyp</strong>(2)<strong>[W]</strong></td><td><strong>Pmax</strong>(3)<strong>[W]</strong></td></tr>
<tr><td>3H04-170A</td><td>637</td><td>2135</td><td>490</td><td>1728</td></tr>
<tr><td>3H04-206A</td><td>770</td><td>2967</td><td>637</td><td>2135</td></tr>
<tr><td>3H04-245A</td><td>992</td><td>3793</td><td>770</td><td>2967</td></tr>
<tr><td>3H04-302A</td><td>1230</td><td>4863</td><td>992</td><td>3793</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating code of the model code. For more information, see 12.2.1 Overview._

_2) Absolute power loss at 50% rated output frequency, and 50% of rated current._

_3) Absolute power loss at 100% rated output frequency, and 100% of rated current._

## 8.6.2 Airflow and Noise Levels

To ensure proper cooling of the drive, proper flow of air is needed. The values state the maximum flow at full fan speed for the respective frames.

During operation, the drive emits noise. The sound pressure level depends on the size of the drive, the actual load, and surrounding conditions. The main source of the noise is the cooling fan of the drive. For Fx09-Fx12 frames airflow data is stated both for the heat sink fan and top or door fan. The heat sink fan is the main fan providing airflow over the heat sink, and the top or door fan provide additional airflow in the control electronics.

Follow local regulations on the working environment and the protection of personnel regarding acoustic noise levels.

**Table 51: Airflow and Noise Levels for IP20/UL Open Type Frames (FA02–FA12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Frame</strong></th><th colspan="2"><strong>Airflow (m<sup>3</sup>/h [cfm])</strong></th><th colspan="3"><strong>Noise level dB(A)</strong></th></tr>
<tr><td><strong>Heat sink fan</strong></td><td><strong>Top/door fan</strong></td><td><strong>40% fan speed</strong></td><td><strong>80% fan speed</strong></td><td><strong>100% fan speed</strong></td></tr>
<tr><td>FA02</td><td>50 (29)</td><td>–</td><td>41</td><td>49</td><td>52</td></tr>
<tr><td>FA04</td><td>165 (97)</td><td>–</td><td>40</td><td>55</td><td>59</td></tr>
<tr><td>FA05</td><td>280 (165)</td><td>–</td><td>46</td><td>61</td><td>65</td></tr>
<tr><td>FA06</td><td>280 (165)</td><td>–</td><td>46</td><td>57</td><td>62</td></tr>
<tr><td>FA07</td><td>280 (165)</td><td>–</td><td>50</td><td>64</td><td>71</td></tr>
<tr><td>FA08</td><td>370 (218)</td><td>–</td><td>54</td><td>65</td><td>71</td></tr>
<tr><td>FA09</td><td>638 (375)</td><td>150 (88)</td><td>63</td><td>75</td><td>78</td></tr>
<tr><td>FA10</td><td>638 (375)</td><td>150 (88)</td><td>57</td><td>72</td><td>79</td></tr>
<tr><td>FA11</td><td>994 (585)</td><td>660 (390)</td><td>61</td><td>71</td><td>76</td></tr>
<tr><td>FA12</td><td>1206 (710)</td><td>660 (390)</td><td>62</td><td>74</td><td>78</td></tr>
</table>
</div>

**Table 52: Airflow and Noise Levels for IP21/UL Type 1 Frames (FK03–FK12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Frame</strong></th><th colspan="2"><strong>Airflow (m<sup>3</sup>/h [cfm])</strong></th><th colspan="3"><strong>Noise level dB(A)</strong></th></tr>
<tr><td><strong>Heat sink fan</strong></td><td><strong>Top/door fan</strong></td><td><strong>40% fan speed</strong></td><td><strong>80% fan speed</strong></td><td><strong>100% fan speed</strong></td></tr>
<tr><td>FK03</td><td>68</td><td>–</td><td>35</td><td>49</td><td>53</td></tr>
<tr><td>FK05</td><td>83</td><td>–</td><td>45</td><td>55</td><td>59</td></tr>
<tr><td>FK06</td><td>280 (165)</td><td>–</td><td>46</td><td>57</td><td>62</td></tr>
<tr><td>FK07</td><td>280 (165)</td><td>–</td><td>50</td><td>64</td><td>71</td></tr>
</table>
</div>

![](../_img/p0074-14.png){width=701px}

<span id="page-75"></span>

**Table 52: Airflow and Noise Levels for IP21/UL Type 1 Frames (FK03–FK12) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Frame</strong></th><th colspan="2"><strong>Airflow (m<sup>3</sup>/h [cfm])</strong></th><th colspan="3"><strong>Noise level dB(A)</strong></th></tr>
<tr><td><strong>Heat sink fan</strong></td><td><strong>Top/door fan</strong></td><td><strong>40% fan speed</strong></td><td><strong>80% fan speed</strong></td><td><strong>100% fan speed</strong></td></tr>
<tr><td>FK08</td><td>370 (218)</td><td>–</td><td>54</td><td>65</td><td>71</td></tr>
<tr><td>FK09</td><td>638 (375)</td><td>144 (85)</td><td>57</td><td>73</td><td>77</td></tr>
<tr><td>FK10</td><td>638 (375)</td><td>204 (120)</td><td>57</td><td>72</td><td>79</td></tr>
<tr><td>FK11</td><td>994 (585)</td><td>595 (350)</td><td>63</td><td>73</td><td>79</td></tr>
<tr><td>FK12</td><td>1206 (710)</td><td>1020 (600)</td><td>71</td><td>75</td><td>79</td></tr>
</table>
</div>

**Table 53: Airflow and Noise Levels for IP54/UL Type 12 Frames (FB03–FB12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Frame</strong></th><th colspan="2"><strong>Airflow (m<sup>3</sup>/h [cfm])</strong></th><th colspan="3"><strong>Noise level dB(A)</strong></th></tr>
<tr><td><strong>Heat sink fan</strong></td><td><strong>Top/door fan</strong></td><td><strong>40% fan speed</strong></td><td><strong>80% fan speed</strong></td><td><strong>100% fan speed</strong></td></tr>
<tr><td>FB03</td><td>68</td><td>–</td><td>35</td><td>49</td><td>53</td></tr>
<tr><td>FB05</td><td>83</td><td>–</td><td>45</td><td>55</td><td>59</td></tr>
<tr><td>FB06</td><td>280 (165)</td><td>–</td><td>46</td><td>57</td><td>67</td></tr>
<tr><td>FB07</td><td>280 (165)</td><td>–</td><td>50</td><td>64</td><td>71</td></tr>
<tr><td>FB08</td><td>370 (218)</td><td>–</td><td>54</td><td>65</td><td>71</td></tr>
<tr><td>FB09</td><td>638 (375)</td><td>144 (85)</td><td>57</td><td>73</td><td>77</td></tr>
<tr><td>FB10</td><td>638 (375)</td><td>204 (120)</td><td>57</td><td>72</td><td>79</td></tr>
<tr><td>FB11</td><td>994 (585)</td><td>595 (350)</td><td>63</td><td>73</td><td>79</td></tr>
<tr><td>FB12</td><td>1206 (710)</td><td>1020 (600)</td><td>71</td><td>75</td><td>79</td></tr>
</table>
</div>
