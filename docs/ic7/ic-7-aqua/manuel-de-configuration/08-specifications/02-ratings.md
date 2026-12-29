# 8.2 Ratings

## 8.2.1 Overview

The rating tables provide maximum ratings of the frequency converters at 2 overload ratings. Pay attention to the supply voltage range when selecting the correct frequency converter. The overload ratings are:

- Low Overload (LO): Overload capability of 110% for 1 minute every 10 minutes. Typically used where a limited or no overload current is needed, and the maximum ambient temperature for 6-pulse drives is up to 40 °C (104 °F) without derating, or up to 60 °C (40 °F) with derating. For ultra low-harmonic drives, the maximum ambient temperature is up to 40 °C (104 °F) without derating, and up to 50 °C (122 °C) with derating.

- High Overload (HO1): Overload capability of up to 150% for 1 minute every 10 minutes. This mode supports increased current for a shorter time, for example, acceleration of heavier loads and cyclic operations with long cycle times. The maximum ambient temperature for 6-pulse drives is up to 50 °C (122 °F) without derating and up to 60 °C (140 °F) with derating. For ultra low-harmonic drives, the maximum ambient temperature is up to 45 °C (113 °F) without derating, and up to 50 °C (122 °C) with derating.

For more information on the overload modes, see 5.8.1 <u>Load Profile Overview.</u>

Typical motor power ratings are given in kW and HP at defined voltage levels for 4-pole IEC2-rated induction motors.

If operated outside nominal conditions, derating is required. For detailed information on derating, see Derating for Operating Conditions.

The rating tables refer to frequency converters by a product code that consists of the product type, mains voltage code, and current rating code as defined in the model code positions 9–17, for example, ”3N04-12A5”. For more information about the model code, see <u>Model Code.</u>

The input current ratings (ILO-in and IHO1-in) are RMS values. The fundamental input current rating is typically 10% lower.

**Table 7: Abbreviations Used in the Rating Tables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Long form</strong></th><th><strong>Description</strong></th></tr>
<tr><td>I[X]-in(1)(1)</td><td>Input current</td><td>Rated continuous input current at the selected overload capability</td></tr>
<tr><td>I[X](1)</td><td>Rated output current</td><td>Rated continuous output current of the selected overload capabil-ity</td></tr>
<tr><td>I[X]-OL(1)</td><td>Overload current</td><td>Overload current (1 minute) available for the selected overload ca-pability</td></tr>
<tr><td>Ptyp</td><td>Typical power</td><td>Typical motor power</td></tr>
</table>
</div>

_1) In the ratings tables, [X] is replaced with the relevant overload type abbreviation:_

• . _LO: Low Overload_

• . _HO1: High Overload_

## 8.2.2 Ratings for Frequency Converters with 380–480 V Supply Voltage

The ratings for the frequency converters rated for 380–480 V AC supply are given at 3 different voltage ratings:

- kW at 400 V

- kW at 415 V

- HP at 460 V

<span id="page-43"></span>

##### IMPORTANT:

When selecting the frequency converter, pay attention to both the supply voltage and the overload rating.

**Table 8: Operational Voltage Ranges**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Supply voltage</strong></th><th><strong>Mains voltage in model code</strong></th><th><strong>Unit voltage class setting</strong></th><th><strong>Voltage range</strong><sup>(1)</sup></th></tr>
<tr><td rowspan="3">380–480 V</td><td rowspan="3">04</td><td>Low</td><td>380–414 V</td></tr>
<tr><td>Medium</td><td>415–440 V</td></tr>
<tr><td>High</td><td>441–480 V</td></tr>
</table>
</div>

_1) Voltage range is selected in parameter_ 2.2.1.1 Unit Voltage Class _, and should be selected according to supply voltage._

## 8.2.3 6-pulse Frequency Converters

### 8.2.3.1 Current and Power Ratings 380–414 V AC

**Table 9: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>3N04-01A3</td><td>1.3</td><td>1.3</td><td>1.4</td><td>0.37</td><td>1.0</td><td>0.9</td><td>1.4</td><td>0.25</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-01A8</td><td>1.7</td><td>1.8</td><td>2</td><td>0.55</td><td>1.3</td><td>1.3</td><td>2.0</td><td>0.37</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-02A4</td><td>2.1</td><td>2.4</td><td>2.6</td><td>0.75</td><td>1.7</td><td>1.8</td><td>2.7</td><td>0.55</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-03A0</td><td>2.6</td><td>3</td><td>3.3</td><td>1.1</td><td>2.0</td><td>2.4</td><td>3.6</td><td>0.75</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-04A0</td><td>3.4</td><td>4</td><td>4.4</td><td>1.5</td><td>2.6</td><td>3</td><td>4.5</td><td>1.1</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-05A6</td><td>4.8</td><td>5.6</td><td>6.2</td><td>2.2</td><td>3.4</td><td>4</td><td>6</td><td>1.5</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-07A2</td><td>6.4</td><td>7.2</td><td>7.9</td><td>3</td><td>4.8</td><td>5.6</td><td>8.4</td><td>2.2</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-09A2</td><td>8.3</td><td>9.2</td><td>10.1</td><td>4</td><td>6.4</td><td>7.2</td><td>10.8</td><td>3</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-09A4</td><td>8.3</td><td>9.4</td><td>10.3</td><td>4</td><td>6.4</td><td>7.2</td><td>10.8</td><td>3</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-12A5</td><td>11.2</td><td>12.5</td><td>13.8</td><td>5.5</td><td>8.3</td><td>9.2</td><td>13.8</td><td>4</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-16A0</td><td>15.1</td><td>16</td><td>17.6</td><td>7.5</td><td>11.2</td><td>12.5</td><td>18.8</td><td>5.5</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-24A0</td><td>21.7</td><td>24</td><td>26.4</td><td>11</td><td>15</td><td>16</td><td>24</td><td>7.5</td><td>FA04, FK03, FB03</td></tr>
<tr><td>3N04-31A0</td><td>29.2</td><td>31</td><td>34.1</td><td>15</td><td>21.7</td><td>24</td><td>36</td><td>11</td><td>FA04, FK05, FB05</td></tr>
<tr><td>3N04-38A0</td><td>35.7</td><td>38</td><td>41.8</td><td>18.5</td><td>29.1</td><td>31</td><td>46.5</td><td>15</td><td>FA04, FK05, FB05</td></tr>
<tr><td>3N04-43A0</td><td>42.2</td><td>43</td><td>47.3</td><td>22</td><td>35.7</td><td>38</td><td>57</td><td>18.5</td><td>FA05, FK05, FB05</td></tr>
<tr><td>3N04-44A0</td><td>42.2</td><td>44</td><td>48.4</td><td>22</td><td>35.7</td><td>38</td><td>57</td><td>18.5</td><td>FA05, FK05, FB05</td></tr>
<tr><td>3N04-61A0</td><td>55.8</td><td>61</td><td>67</td><td>30</td><td>41.3</td><td>43</td><td>69</td><td>22</td><td>Fx06</td></tr>
<tr><td>3N04-73A0</td><td>69.7</td><td>73</td><td>80</td><td>37</td><td>56.9</td><td>61</td><td>92</td><td>30</td><td>Fx06</td></tr>
<tr><td>3N04-90A0</td><td>82</td><td>90</td><td>99</td><td>45</td><td>67.8</td><td>73</td><td>110</td><td>37</td><td>Fx07</td></tr>
<tr><td>3N04-106A</td><td>102</td><td>106</td><td>117</td><td>55</td><td>83.6</td><td>90</td><td>135</td><td>45</td><td>Fx07</td></tr>
<tr><td>3N04-147A</td><td>138</td><td>147</td><td>162</td><td>75</td><td>102</td><td>106</td><td>159</td><td>55</td><td>Fx08</td></tr>
<tr><td>3N04-170A</td><td>166</td><td>170</td><td>187</td><td>90</td><td>139</td><td>147</td><td>221</td><td>75</td><td>Fx08</td></tr>
<tr><td>3N04-206A</td><td>198</td><td>206</td><td>227</td><td>110</td><td>164</td><td>170</td><td>255</td><td>90</td><td>Fx09</td></tr>
</table>
</div>

![](../_img/p0043-10.png){width=720px}

<span id="page-44"></span>

**Table 9: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>3N04-245A</td><td>236</td><td>245</td><td>270</td><td>132</td><td>198</td><td>206</td><td>309</td><td>110</td><td>Fx09</td></tr>
<tr><td>3N04-302A</td><td>291</td><td>302</td><td>332</td><td>160</td><td>236</td><td>245</td><td>368</td><td>132</td><td>Fx09</td></tr>
<tr><td>3N04-385A</td><td>371</td><td>385</td><td>424</td><td>200</td><td>291</td><td>302</td><td>453</td><td>160</td><td>Fx09</td></tr>
<tr><td>3N04-395A</td><td>380</td><td>395</td><td>435</td><td>200</td><td>291</td><td>302</td><td>453</td><td>160</td><td>Fx10</td></tr>
<tr><td>3N04-480A</td><td>462</td><td>480</td><td>528</td><td>250</td><td>371</td><td>385</td><td>578</td><td>200</td><td>Fx10</td></tr>
<tr><td>3N04-588A</td><td>566</td><td>588</td><td>647</td><td>315</td><td>462</td><td>480</td><td>720</td><td>250</td><td>Fx10</td></tr>
<tr><td>3N04-658A</td><td>633</td><td>658</td><td>724</td><td>355</td><td>566</td><td>588</td><td>882</td><td>315</td><td>Fx11</td></tr>
<tr><td>3N04-736A</td><td>709</td><td>736</td><td>810</td><td>400</td><td>633</td><td>658</td><td>987</td><td>355</td><td>Fx11</td></tr>
<tr><td>3N04-799A</td><td>769</td><td>799</td><td>879</td><td>450</td><td>669</td><td>695</td><td>1043</td><td>400</td><td>Fx11</td></tr>
<tr><td>3N04-893A</td><td>860</td><td>893</td><td>982</td><td>500</td><td>769</td><td>799</td><td>1199</td><td>450</td><td>Fx12</td></tr>
<tr><td>3N04-1000</td><td>963</td><td>1000</td><td>1100</td><td>560</td><td>847</td><td>880</td><td>1320</td><td>500</td><td>Fx12</td></tr>
<tr><td>3N04-1120</td><td>1078</td><td>1120</td><td>1232</td><td>630</td><td>963</td><td>1000</td><td>1500</td><td>560</td><td>Fx12</td></tr>
<tr><td>3N04-1260</td><td>1200</td><td>1260</td><td>1386</td><td>710</td><td>1059</td><td>1100</td><td>1650</td><td>630</td><td>Fx12</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information. see 12.2.1 Overview._

### 8.2.3.2 Current and Power Ratings 415–440 V AC

**Table 10: Current and Power Rating 415–440 V AC – Voltage Class: Medium (Ptyp in kW at 415 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>3N04-01A3</td><td>1.2</td><td>1.2</td><td>1.3</td><td>0.37</td><td>1.0</td><td>0.8</td><td>1.2</td><td>0.25</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-01A8</td><td>1.6</td><td>1.6</td><td>1.8</td><td>0.55</td><td>1.2</td><td>1.2</td><td>1.8</td><td>0.37</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-02A4</td><td>2</td><td>2.1</td><td>2.3</td><td>0.75</td><td>1.6</td><td>1.6</td><td>2.4</td><td>0.55</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-03A0</td><td>2.4</td><td>2.7</td><td>3</td><td>1.1</td><td>2.0</td><td>2.1</td><td>3.2</td><td>0.75</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-04A0</td><td>3.1</td><td>3.4</td><td>3.7</td><td>1.5</td><td>2.4</td><td>2.7</td><td>4.1</td><td>1.1</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-05A6</td><td>4.4</td><td>4.8</td><td>5.3</td><td>2.2</td><td>3.1</td><td>3.4</td><td>5.1</td><td>1.5</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-07A2</td><td>5.8</td><td>6.3</td><td>6.9</td><td>3</td><td>4.4</td><td>4.8</td><td>7.2</td><td>2.2</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-09A2 3N04-09A4</td><td>7.6</td><td>8.2</td><td>9</td><td>4</td><td>5.8</td><td>6.3</td><td>9.5</td><td>3</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-12A5</td><td>10.3</td><td>11</td><td>12.1</td><td>5.5</td><td>7.6</td><td>8.2</td><td>12.3</td><td>4</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-16A0</td><td>13.8</td><td>14.5</td><td>16</td><td>7.5</td><td>10.3</td><td>11</td><td>16.5</td><td>5.5</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-24A0</td><td>19.8</td><td>21</td><td>23.1</td><td>11</td><td>13.7</td><td>14.5</td><td>21.8</td><td>7.5</td><td>FA04, FK03, FB03</td></tr>
<tr><td>3N04-31A0</td><td>26.6</td><td>27</td><td>29.7</td><td>15</td><td>19.8</td><td>21</td><td>31.5</td><td>11</td><td>FA04, FK05, FB05</td></tr>
<tr><td>3N04-38A0</td><td>32.6</td><td>34</td><td>37.4</td><td>18.5</td><td>26.6</td><td>27</td><td>40.5</td><td>15</td><td>FA04, FK05, FB05</td></tr>
<tr><td>3N04-43A0 3N04-44A0</td><td>38.5</td><td>40</td><td>44</td><td>22</td><td>32.6</td><td>34</td><td>51</td><td>18.5</td><td>FA05, FK05, FB05</td></tr>
<tr><td>3N04-61A0</td><td>51.4</td><td>55</td><td>61</td><td>30</td><td>38.1</td><td>40</td><td>60</td><td>22</td><td>Fx06</td></tr>
</table>
</div>

![](../_img/p0044-07.png){width=701px}

<span id="page-45"></span>

**Table 10: Current and Power Rating 415–440 V AC – Voltage Class: Medium (Ptyp in kW at 415 V) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>3N04-73A0</td><td>63.7</td><td>66</td><td>73</td><td>37</td><td>52</td><td>55</td><td>83</td><td>30</td><td>Fx06</td></tr>
<tr><td>3N04-90A0</td><td>75.5</td><td>81</td><td>89</td><td>45</td><td>62.5</td><td>66</td><td>99</td><td>37</td><td>Fx07</td></tr>
<tr><td>3N04-106A</td><td>93.7</td><td>96</td><td>106</td><td>55</td><td>77</td><td>81</td><td>122</td><td>45</td><td>Fx07</td></tr>
<tr><td>3N04-147A</td><td>127</td><td>133</td><td>146</td><td>75</td><td>93.7</td><td>96</td><td>144</td><td>55</td><td>Fx08</td></tr>
<tr><td>3N04-170A</td><td>152</td><td>156</td><td>172</td><td>90</td><td>127</td><td>133</td><td>200</td><td>75</td><td>Fx08</td></tr>
<tr><td>3N04-206A</td><td>189</td><td>196</td><td>216</td><td>110</td><td>160</td><td>166</td><td>249</td><td>90</td><td>Fx09</td></tr>
<tr><td>3N04-245A</td><td>231</td><td>240</td><td>264</td><td>132</td><td>189</td><td>196</td><td>294</td><td>110</td><td>Fx09</td></tr>
<tr><td>3N04-302A</td><td>291</td><td>302</td><td>332</td><td>160</td><td>231</td><td>240</td><td>360</td><td>132</td><td>Fx09</td></tr>
<tr><td>3N04-385A</td><td>350</td><td>364</td><td>400</td><td>200</td><td>291</td><td>302</td><td>453</td><td>160</td><td>Fx09</td></tr>
<tr><td>3N04-395A</td><td>350</td><td>364</td><td>400</td><td>200</td><td>291</td><td>302</td><td>453</td><td>160</td><td>Fx10</td></tr>
<tr><td>3N04-480A</td><td>439</td><td>456</td><td>502</td><td>250</td><td>350</td><td>364</td><td>546</td><td>200</td><td>Fx10</td></tr>
<tr><td>3N04-588A</td><td>501</td><td>520</td><td>572</td><td>315</td><td>439</td><td>456</td><td>684</td><td>250</td><td>Fx10</td></tr>
<tr><td>3N04-658A</td><td>568</td><td>590</td><td>649</td><td>355</td><td>501</td><td>520</td><td>780</td><td>315</td><td>Fx11</td></tr>
<tr><td>3N04-736A</td><td>633</td><td>658</td><td>724</td><td>400</td><td>568</td><td>590</td><td>885</td><td>355</td><td>Fx11</td></tr>
<tr><td>3N04-799A</td><td>703</td><td>730</td><td>803</td><td>450</td><td>629</td><td>653</td><td>980</td><td>400</td><td>Fx11</td></tr>
<tr><td>3N04-893A</td><td>755</td><td>784</td><td>862</td><td>500</td><td>674</td><td>700</td><td>1050</td><td>450</td><td>Fx12</td></tr>
<tr><td>3N04-1000</td><td>863</td><td>896</td><td>986</td><td>560</td><td>755</td><td>784</td><td>1176</td><td>500</td><td>Fx12</td></tr>
<tr><td>3N04-1120</td><td>990</td><td>1028</td><td>1131</td><td>630</td><td>850</td><td>896</td><td>1344</td><td>560</td><td>Fx12</td></tr>
<tr><td>3N04-1260</td><td>1107</td><td>1150</td><td>1265</td><td>710</td><td>990</td><td>1028</td><td>1542</td><td>630</td><td>Fx12</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

### 8.2.3.3 Current and Power Ratings 441–480 V AC

**Table 11: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td></tr>
<tr><td>3N04-01A3</td><td>1.2</td><td>1.2</td><td>1.3</td><td>0.5</td><td>0.9</td><td>0.8</td><td>1.2</td><td>0.33</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-01A8</td><td>1.5</td><td>1.6</td><td>1.8</td><td>0.75</td><td>1.1</td><td>1.2</td><td>1.8</td><td>0.5</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-02A4</td><td>1.9</td><td>2.1</td><td>2.3</td><td>1</td><td>1.5</td><td>1.6</td><td>2.4</td><td>0.75</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-03A0</td><td>2.2</td><td>2.7</td><td>3.0</td><td>1.5</td><td>1.9</td><td>2.1</td><td>3.2</td><td>1</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-04A0</td><td>2.9</td><td>3.4</td><td>3.7</td><td>2</td><td>2.2</td><td>2.7</td><td>4.1</td><td>1.5</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-05A6</td><td>4.1</td><td>4.8</td><td>5.3</td><td>3</td><td>2.9</td><td>3.4</td><td>5.1</td><td>2</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-07A2</td><td>5.5</td><td>6.3</td><td>6.9</td><td>4</td><td>4.1</td><td>4.8</td><td>7.2</td><td>3</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-09A2 3N04-09A4</td><td>7.2</td><td>8.2</td><td>9.0</td><td>5</td><td>5.5</td><td>6.3</td><td>9.5</td><td>4</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-12A5</td><td>9.7</td><td>11.0</td><td>12.1</td><td>7.5</td><td>7.2</td><td>8.2</td><td>12.3</td><td>5</td><td>FA02, FK03, FB03</td></tr>
<tr><td>3N04-16A0</td><td>13.0</td><td>14.5</td><td>16.0</td><td>10</td><td>9.7</td><td>11.0</td><td>16.5</td><td>7.5</td><td>FA02, FK03, FB03</td></tr>
</table>
</div>

<span id="page-46"></span>

**Table 11: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td></tr>
<tr><td>3N04-24A0</td><td>18.6</td><td>21</td><td>23.1</td><td>15</td><td>12.9</td><td>14.5</td><td>21.8</td><td>10</td><td>FA04, FK03, FB03</td></tr>
<tr><td>3N04-31A0</td><td>25.1</td><td>27</td><td>29.7</td><td>20</td><td>18.6</td><td>21</td><td>31.5</td><td>15</td><td>FA04, FK05, FB05</td></tr>
<tr><td>3N04-38A0</td><td>30.7</td><td>34</td><td>37.4</td><td>25</td><td>25.1</td><td>27</td><td>40.5</td><td>20</td><td>FA04, FK05, FB05</td></tr>
<tr><td>3N04-43A0 3N04-44A0</td><td>36.3</td><td>40</td><td>44</td><td>30</td><td>30.7</td><td>34</td><td>51</td><td>25</td><td>FA05, FK05, FB05</td></tr>
<tr><td>3N04-61A0</td><td>49.4</td><td>55</td><td>61</td><td>40</td><td>36.5</td><td>40</td><td>60</td><td>30</td><td>Fx06</td></tr>
<tr><td>3N04-73A0</td><td>61.2</td><td>66</td><td>73</td><td>50</td><td>49.9</td><td>55</td><td>83</td><td>40</td><td>Fx06</td></tr>
<tr><td>3N04-90A0</td><td>71.9</td><td>81</td><td>89</td><td>60</td><td>59.4</td><td>66</td><td>99</td><td>50</td><td>Fx07</td></tr>
<tr><td>3N04-106A</td><td>90.0</td><td>96</td><td>106</td><td>75</td><td>73.9</td><td>81</td><td>122</td><td>60</td><td>Fx07</td></tr>
<tr><td>3N04-147A</td><td>123</td><td>133</td><td>146</td><td>100</td><td>90.8</td><td>96</td><td>144</td><td>75</td><td>Fx08</td></tr>
<tr><td>3N04-170A</td><td>147</td><td>156</td><td>172</td><td>125</td><td>123</td><td>133</td><td>200</td><td>100</td><td>Fx08</td></tr>
<tr><td>3N04-206A</td><td>189</td><td>196</td><td>216</td><td>150</td><td>160</td><td>166</td><td>249</td><td>125</td><td>Fx09</td></tr>
<tr><td>3N04-245A</td><td>231</td><td>240</td><td>264</td><td>200</td><td>189</td><td>196</td><td>294</td><td>150</td><td>Fx09</td></tr>
<tr><td>3N04-302A</td><td>291</td><td>302</td><td>332</td><td>250</td><td>231</td><td>240</td><td>360</td><td>200</td><td>Fx09</td></tr>
<tr><td>3N04-385A</td><td>350</td><td>364</td><td>400</td><td>300</td><td>291</td><td>302</td><td>453</td><td>250</td><td>Fx09</td></tr>
<tr><td>3N04-395A</td><td>350</td><td>364</td><td>400</td><td>300</td><td>291</td><td>302</td><td>453</td><td>250</td><td>Fx10</td></tr>
<tr><td>3N04-480A</td><td>439</td><td>456</td><td>502</td><td>350</td><td>350</td><td>364</td><td>546</td><td>300</td><td>Fx10</td></tr>
<tr><td>3N04-588A</td><td>501</td><td>520</td><td>572</td><td>450</td><td>439</td><td>456</td><td>684</td><td>350</td><td>Fx10</td></tr>
<tr><td>3N04-658A</td><td>568</td><td>590</td><td>649</td><td>500</td><td>501</td><td>520</td><td>780</td><td>450</td><td>Fx11</td></tr>
<tr><td>3N04-736A</td><td>633</td><td>658</td><td>724</td><td>550</td><td>568</td><td>590</td><td>885</td><td>500</td><td>Fx11</td></tr>
<tr><td>3N04-799A</td><td>703</td><td>730</td><td>803</td><td>600</td><td>629</td><td>653</td><td>980</td><td>550</td><td>Fx11</td></tr>
<tr><td>3N04-893A</td><td>755</td><td>784</td><td>862</td><td>650</td><td>674</td><td>700</td><td>1050</td><td>550</td><td>Fx12</td></tr>
<tr><td>3N04-1000</td><td>863</td><td>896</td><td>986</td><td>750</td><td>755</td><td>784</td><td>1176</td><td>650</td><td>Fx12</td></tr>
<tr><td>3N04-1120</td><td>990</td><td>1028</td><td>1131</td><td>850</td><td>863</td><td>896</td><td>1344</td><td>750</td><td>Fx12</td></tr>
<tr><td>3N04-1260</td><td>1107</td><td>1150</td><td>1265</td><td>950</td><td>990</td><td>1028</td><td>1542</td><td>850</td><td>Fx12</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

## 8.2.4 Ultra Low-Harmonic Frequency Converters

### 8.2.4.1 Current and Power Ratings 380–414 V AC

**Table 12: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>3H04-43A0</td><td>37</td><td>43</td><td>47</td><td>22</td><td>31</td><td>38</td><td>57</td><td>18.5</td><td>Fx07</td></tr>
<tr><td>3H04-61A0</td><td>50</td><td>61</td><td>67</td><td>30</td><td>37</td><td>43</td><td>65</td><td>22</td><td>Fx07</td></tr>
<tr><td>3H04-73A0</td><td>62</td><td>73</td><td>80</td><td>37</td><td>50</td><td>61</td><td>92</td><td>30</td><td>Fx07</td></tr>
</table>
</div>

![](../_img/p0046-08.png){width=701px}

<span id="page-47"></span>

**Table 12: Current and Power Rating 380–414 V AC – Voltage Class: Low (Ptyp in kW at 400 V) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong><sup>(1)</sup></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>3H04-90A0</td><td>76</td><td>90</td><td>99</td><td>45</td><td>62</td><td>73</td><td>110</td><td>37</td><td>Fx07</td></tr>
<tr><td>3H04-106A</td><td>92</td><td>106</td><td>117</td><td>55</td><td>76</td><td>90</td><td>135</td><td>45</td><td>Fx07</td></tr>
<tr><td>3H04-147A</td><td>121</td><td>147</td><td>162</td><td>75</td><td>88</td><td>106</td><td>159</td><td>55</td><td>Fx10b</td></tr>
<tr><td>3H04-170A</td><td>145</td><td>170</td><td>187</td><td>90</td><td>121</td><td>147</td><td>221</td><td>75</td><td>Fx10b</td></tr>
<tr><td>3H04-206A</td><td>177</td><td>206</td><td>227</td><td>110</td><td>145</td><td>170</td><td>255</td><td>90</td><td>Fx10b</td></tr>
<tr><td>3H04-245A</td><td>212</td><td>245</td><td>270</td><td>132</td><td>177</td><td>206</td><td>309</td><td>110</td><td>Fx10b</td></tr>
<tr><td>3H04-302A</td><td>257</td><td>302</td><td>332</td><td>160</td><td>212</td><td>245</td><td>368</td><td>132</td><td>Fx10b</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

### 8.2.4.2 Current and Power Ratings 415–440 V AC

**Table 13: Current and Power Rating 415–440 V AC – Voltage Class: Medium (Ptyp in kW at 415 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>3H04-43A0</td><td>35</td><td>40</td><td>44</td><td>22</td><td>28</td><td>34</td><td>51</td><td>18.5</td><td>Fx07</td></tr>
<tr><td>3H04-61A0</td><td>48</td><td>55</td><td>61</td><td>30</td><td>35</td><td>40</td><td>60</td><td>22</td><td>Fx07</td></tr>
<tr><td>3H04-73A0</td><td>59</td><td>66</td><td>73</td><td>37</td><td>48</td><td>55</td><td>83</td><td>30</td><td>Fx07</td></tr>
<tr><td>3H04-90A0</td><td>72</td><td>81</td><td>89</td><td>45</td><td>56</td><td>66</td><td>99</td><td>37</td><td>Fx07</td></tr>
<tr><td>3H04-106A</td><td>88</td><td>96</td><td>106</td><td>55</td><td>72</td><td>81</td><td>122</td><td>45</td><td>Fx07</td></tr>
<tr><td>3H04-147A</td><td>121</td><td>132</td><td>145</td><td>75</td><td>84</td><td>96</td><td>144</td><td>55</td><td>Fx10b</td></tr>
<tr><td>3H04-170A</td><td>145</td><td>166</td><td>183</td><td>90</td><td>121</td><td>132</td><td>198</td><td>75</td><td>Fx10b</td></tr>
<tr><td>3H04-206A</td><td>177</td><td>196</td><td>216</td><td>110</td><td>145</td><td>166</td><td>249</td><td>90</td><td>Fx10b</td></tr>
<tr><td>3H04-245A</td><td>212</td><td>240</td><td>264</td><td>132</td><td>177</td><td>206</td><td>309</td><td>110</td><td>Fx10b</td></tr>
<tr><td>3H04-302A</td><td>257</td><td>295</td><td>325</td><td>160</td><td>212</td><td>245</td><td>368</td><td>132</td><td>Fx10b</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._

### 8.2.4.3 Current and Power Ratings 441–480 V AC

**Table 14: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td></tr>
<tr><td>3H04-43A0</td><td>30</td><td>40</td><td>44</td><td>30</td><td>25</td><td>34</td><td>51</td><td>25</td><td>Fx07</td></tr>
<tr><td>3H04-61A0</td><td>41</td><td>55</td><td>61</td><td>40</td><td>30</td><td>40</td><td>60</td><td>30</td><td>Fx07</td></tr>
<tr><td>3H04-73A0</td><td>50</td><td>66</td><td>73</td><td>50</td><td>41</td><td>55</td><td>83</td><td>40</td><td>Fx07</td></tr>
<tr><td>3H04-90A0</td><td>61</td><td>81</td><td>89</td><td>60</td><td>50</td><td>66</td><td>99</td><td>50</td><td>Fx07</td></tr>
<tr><td>3H04-106A</td><td>75</td><td>96</td><td>106</td><td>75</td><td>61</td><td>81</td><td>106</td><td>60</td><td>Fx07</td></tr>
<tr><td>3H04-147A</td><td>101</td><td>132</td><td>145</td><td>100</td><td>75</td><td>96</td><td>144</td><td>75</td><td>Fx10b</td></tr>
<tr><td>3H04-170A</td><td>125</td><td>166</td><td>183</td><td>125</td><td>101</td><td>132</td><td>198</td><td>100</td><td>Fx10b</td></tr>
</table>
</div>

![](../_img/p0047-11.png){width=720px}

<span id="page-48"></span>

**Table 14: Current and Power Rating 441–480 V AC – Voltage Class: High (Ptyp in HP at 460 V) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Product code</strong></th><th colspan="4"><strong>Low overload</strong></th><th colspan="4"><strong>High overload</strong></th><th rowspan="2"><strong>Frame</strong></th></tr>
<tr><td><strong>ILO-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td></tr>
<tr><td>3H04-206A</td><td>150</td><td>196</td><td>216</td><td>150</td><td>125</td><td>166</td><td>249</td><td>125</td><td>Fx10b</td></tr>
<tr><td>3H04-245A</td><td>200</td><td>240</td><td>264</td><td>200</td><td>150</td><td>206</td><td>309</td><td>150</td><td>Fx10b</td></tr>
<tr><td>3H04-302A</td><td>251</td><td>295</td><td>325</td><td>250</td><td>200</td><td>245</td><td>368</td><td>200</td><td>Fx10b</td></tr>
</table>
</div>

_1) The product code consists of the product type, mains voltage, and current rating codes of the model code. For more information, see 12.2.1 Overview._
