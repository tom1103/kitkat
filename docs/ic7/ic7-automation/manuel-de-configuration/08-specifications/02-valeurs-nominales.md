# 8.2 Valeurs nominales

## 8.2.1 Vue d’ensemble

Les tableaux de valeurs nominales fournissent les valeurs nominales maximales des variateurs de fréquence à trois surcharges nominales. Faire attention à la plage de tension d’alimentation lors de la sélection du variateur de fréquence approprié. Les surcharges nominales sont :

- Surcharge faible (LO) : Capacité de surcharge de 110 % pendant 1 minute toutes les 10 minutes. Généralement utilisée lorsqu’un courant de surcharge limité ou nul est nécessaire.

- Surcharge élevée (HO1) : Capacité de surcharge allant jusqu’à 160 % pendant 1 minute toutes les 10 minutes. Ce mode prend en charge l’augmentation du courant pendant une durée plus courte, par exemple lors de l’accélération de charges plus lourdes et des opérations cycliques avec de longs temps de cycle.

- Surcharge élevée avec usage intensif (HO2) : Capacité de surcharge allant jusqu’à 160 % pendant 1 minute toutes les 5 minutes. Ce mode prend en charge les opérations avec des opérations cycliques accrues.

Pour plus d’informations sur les modes de surcharge, voir 5.6.1 <u>Vue d’ensemble du profil de charge.</u>

Les dimensionnements puissance du moteur types sont indiqués en kW et HP à des niveaux de tension définis pour les moteurs à induction à 4 pôles conformes à CEI2.

En cas de fonctionnement en dehors des conditions nominales, un déclassement est nécessaire. Pour plus d’informations sur le déclassement, voir 10.6.1 <u>Vue d’ensemble du déclassement en fonction des conditions de fonctionnement.</u>

Les tableaux de valeurs nominales font référence aux variateurs de fréquence par un code produit composé du code de tension réseau et du code de courant nominal tels que définis dans les positions de code du modèle 11-17, par exemple « 05-12A5 ». Pour plus d’informations sur le code du modèle, voir 12.2.1 <u>Vue d’ensemble.</u>

Les courants d’entrée nominaux (IL-in, IHO1-in et IHO2-in ) sont des valeurs RMS. Le courant d’entrée nominal fondamental est généralement inférieur de 10 %.

**Tableau 9: Abréviations utilisées dans les tableaux des valeurs nominales**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abréviation</strong></th><th><strong>Forme longue</strong></th><th><strong>Description</strong></th></tr>
<tr><td>I[X]-in(1)(1)</td><td>Courant d’entrée</td><td>Courant d’entrée continu nominal à la capacité de surcharge sélec-tionnée</td></tr>
<tr><td>I[X](1)</td><td>Courant nominal de sortie</td><td>Courant de sortie continu nominal de la capacité de surcharge sé-lectionnée</td></tr>
<tr><td>I[X]-OL(1)</td><td>Courant de surcharge</td><td>Courant de surcharge (1 min) disponible pour la capacité de sur-charge sélectionnée</td></tr>
<tr><td>Ptyp</td><td>Puissance type</td><td>Puissance du moteur type</td></tr>
</table>
</div>

_1) Dans les tableaux des valeurs nominales, [X] est remplacé par l’abréviation du type de surcharge correspondant :_

• . _L : Surcharge faible_

• . _HO1 : Surcharge élevée_

• . _HO2 : Surcharge élevée – usage intensif_

<span id="page-50"></span>

## 8.2.2 Valeurs nominales pour les variateurs de fréquence avec une tension d’alimentation de 380-500 V

Les valeurs nominales des variateurs de fréquence pour une alimentation 380-500 V CA sont données à trois tensions nominales différentes :

- kW à 400 V

- HP à 460 V

- kW à 500 V

|**REMARQUE**|
|---|

- Lors de la sélection du variateur de fréquence, faire attention à la tension d’alimentation et à la surcharge nominale.

- La plage de tension est sélectionnée au paramètre 2.2.1.1 Classe de tension de l’unité et doit être sélectionnée en fonction de la tension d’alimentation.

**Tableau 10: Plage de tensions de fonctionnement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension d’alimentation</strong></th><th><strong>Tension réseau dans le code du modèle</strong></th><th><strong>Réglage de la classe de tension de l’unité</strong></th><th><strong>Plage de tension</strong></th></tr>
<tr><td rowspan="3">380-500 V</td><td rowspan="3">05</td><td>Basse</td><td>380-440 V</td></tr>
<tr><td>Moyenne</td><td>441-480 V</td></tr>
<tr><td>Haute</td><td>481-500 V</td></tr>
</table>
</div>

## 8.2.3 Courant nominal et dimensionnement puissance 380-440 V CA

**Tableau 11: Courant nominal et dimensionnement puissance 380-440 V CA – Classe de tension : Basse (Ptyp en kW à 400 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="4"><strong>Surcharge faible</strong></th><th colspan="4"><strong>Surcharge élevée</strong></th><th colspan="4"><strong>Surcharge élevée, usage intensif</strong></th><th><strong>Châssis</strong></th></tr>
<tr><td></td><td><strong>IL-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO2-in [A]</strong></td><td><strong>IHO2 [A]</strong></td><td><strong>IHO2-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td></td></tr>
<tr><td>05-01A3</td><td>1,1</td><td>1,3</td><td>1,4</td><td>0,37</td><td>1,1</td><td>1,3</td><td>2,1</td><td>0,37</td><td>0,8</td><td>0,9</td><td>1,4</td><td>0,25</td><td>Fx02</td></tr>
<tr><td>05-01A8</td><td>1,5</td><td>1,8</td><td>2,0</td><td>0,55</td><td>1,5</td><td>1,8</td><td>2,9</td><td>0,55</td><td>1,0</td><td>1,3</td><td>2,1</td><td>0,37</td><td>Fx02</td></tr>
<tr><td>05-02A4</td><td>2,0</td><td>2,4</td><td>2,6</td><td>0,75</td><td>2,0</td><td>2,4</td><td>3,8</td><td>0,75</td><td>1,5</td><td>1,8</td><td>2,9</td><td>0,55</td><td>Fx02</td></tr>
<tr><td>05-03A0</td><td>2,6</td><td>3,0</td><td>3,3</td><td>1,1</td><td>2,6</td><td>3,0</td><td>4,8</td><td>1,1</td><td>2,0</td><td>2,4</td><td>3,8</td><td>0,75</td><td>Fx02</td></tr>
<tr><td>05-04A0</td><td>3,5</td><td>4,0</td><td>4,4</td><td>1,5</td><td>3,5</td><td>4,0</td><td>6,4</td><td>1,5</td><td>2,6</td><td>3,4</td><td>5,4</td><td>1,1</td><td>Fx02</td></tr>
<tr><td>05-05A6</td><td>5,0</td><td>5,6</td><td>6,2</td><td>2,2</td><td>5,0</td><td>5,6</td><td>9,0</td><td>2,2</td><td>3,5</td><td>4,3</td><td>6,9</td><td>1,5</td><td>Fx02</td></tr>
<tr><td>05-07A2</td><td>6,5</td><td>7,2</td><td>7,9</td><td>3,0</td><td>6,5</td><td>7,2</td><td>11,5</td><td>3,0</td><td>5,0</td><td>5,6</td><td>9,0</td><td>2,2</td><td>Fx02</td></tr>
<tr><td>05-09A2</td><td>8,5</td><td>9,2</td><td>10,1</td><td>4,0</td><td>8,5</td><td>9,2</td><td>14,7</td><td>4,0</td><td>6,5</td><td>8,0</td><td>12,8</td><td>3,0</td><td>Fx02</td></tr>
<tr><td>05-12A5</td><td>11,2</td><td>12,5</td><td>13,8</td><td>5,5</td><td>11,2</td><td>12,5</td><td>20,0</td><td>5,5</td><td>8,5</td><td>10,0</td><td>16,0</td><td>4,0</td><td>Fx02</td></tr>
<tr><td>05-16A0</td><td>15,3</td><td>16,0</td><td>17,6</td><td>7,5</td><td>15,3</td><td>16,0</td><td>25,6</td><td>7,5</td><td>11,2</td><td>13,0</td><td>20,8</td><td>5,5</td><td>Fx03</td></tr>
<tr><td>05-24A0</td><td>22</td><td>24</td><td>26</td><td>11</td><td>22</td><td>24</td><td>38</td><td>11</td><td>15,0</td><td>17,0</td><td>27</td><td>7,5</td><td>Fx04</td></tr>
<tr><td>05-31A0</td><td>30</td><td>31</td><td>34</td><td>15</td><td>30</td><td>31</td><td>50</td><td>15</td><td>22</td><td>25</td><td>40</td><td>11</td><td>Fx04</td></tr>
<tr><td>05-38A0</td><td>36</td><td>38</td><td>42</td><td>18,5</td><td>36</td><td>38</td><td>57</td><td>18,5</td><td>30</td><td>32</td><td>51,2</td><td>15</td><td>Fx05</td></tr>
<tr><td>05-43A0</td><td>43</td><td>43</td><td>47</td><td>22</td><td>43</td><td>43</td><td>65</td><td>22</td><td>36</td><td>38</td><td>60,8</td><td>18,5</td><td>Fx05</td></tr>
</table>
</div>

![](../_img/p0050-14.png){width=703px}

<span id="page-51"></span>

**Tableau 11: Courant nominal et dimensionnement puissance 380-440 V CA – Classe de tension : Basse (Ptyp en kW à 400 V) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="4"><strong>Surcharge faible</strong></th><th colspan="4"><strong>Surcharge élevée</strong></th><th colspan="4"><strong>Surcharge élevée, usage intensif</strong></th><th><strong>Châssis</strong></th></tr>
<tr><td></td><td><strong>IL-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO2-in [A]</strong></td><td><strong>IHO2 [A]</strong></td><td><strong>IHO2-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td></td></tr>
<tr><td>05-61A0</td><td>57</td><td>61</td><td>67</td><td>30</td><td>57</td><td>61</td><td>92</td><td>30</td><td>43</td><td>46</td><td>69</td><td>22</td><td>Fx06</td></tr>
<tr><td>05-73A0</td><td>70</td><td>73</td><td>80</td><td>37</td><td>70</td><td>73</td><td>110</td><td>37</td><td>57</td><td>61</td><td>92</td><td>30</td><td>Fx06</td></tr>
<tr><td>05-90A0</td><td>85</td><td>90</td><td>99</td><td>45</td><td>85</td><td>90</td><td>135</td><td>45</td><td>70</td><td>73</td><td>110</td><td>37</td><td>Fx07</td></tr>
<tr><td>05-106A</td><td>103</td><td>106</td><td>117</td><td>55</td><td>103</td><td>106</td><td>159</td><td>55</td><td>85</td><td>90</td><td>135</td><td>45</td><td>Fx07</td></tr>
<tr><td>05-147A</td><td>139</td><td>147</td><td>162</td><td>75</td><td>139</td><td>147</td><td>221</td><td>75</td><td>103</td><td>106</td><td>159</td><td>55</td><td>Fx08</td></tr>
<tr><td>05-170A</td><td>167</td><td>170</td><td>187</td><td>90</td><td>167</td><td>170</td><td>255</td><td>90</td><td>139</td><td>147</td><td>221</td><td>75</td><td>Fx08</td></tr>
<tr><td>05-206A</td><td>198</td><td>206</td><td>227</td><td>110</td><td>164</td><td>170</td><td>255</td><td>90</td><td>142</td><td>147</td><td>221</td><td>75</td><td>Fx09</td></tr>
<tr><td>05-245A</td><td>236</td><td>245</td><td>270</td><td>132</td><td>198</td><td>206</td><td>309</td><td>110</td><td>164</td><td>170</td><td>255</td><td>90</td><td>Fx09</td></tr>
<tr><td>05-302A</td><td>291</td><td>302</td><td>332</td><td>160</td><td>236</td><td>245</td><td>368</td><td>132</td><td>198</td><td>206</td><td>309</td><td>110</td><td>Fx09</td></tr>
<tr><td>05-385A</td><td>371</td><td>385</td><td>424</td><td>200</td><td>291</td><td>302</td><td>453</td><td>160</td><td>236</td><td>245</td><td>368</td><td>132</td><td>Fx09</td></tr>
<tr><td>05-395A</td><td>380</td><td>395</td><td>435</td><td>200</td><td>291</td><td>302</td><td>453</td><td>160</td><td>236</td><td>245</td><td>368</td><td>132</td><td>Fx10</td></tr>
<tr><td>05-480A</td><td>462</td><td>480</td><td>528</td><td>250</td><td>371</td><td>385</td><td>578</td><td>200</td><td>291</td><td>302</td><td>453</td><td>160</td><td>Fx10</td></tr>
<tr><td>05-588A</td><td>566</td><td>588</td><td>647</td><td>315</td><td>462</td><td>480</td><td>720</td><td>250</td><td>371</td><td>385</td><td>578</td><td>200</td><td>Fx10</td></tr>
<tr><td>05-658A</td><td>633</td><td>658</td><td>724</td><td>355</td><td>566</td><td>588</td><td>882</td><td>315</td><td>462</td><td>480</td><td>720</td><td>250</td><td>Fx11</td></tr>
<tr><td>05-736A</td><td>709</td><td>736</td><td>810</td><td>400</td><td>633</td><td>658</td><td>987</td><td>355</td><td>566</td><td>588</td><td>882</td><td>315</td><td>Fx11</td></tr>
<tr><td>05-799A</td><td>769</td><td>799</td><td>879</td><td>450</td><td>669</td><td>695</td><td>1043</td><td>400</td><td>633</td><td>658</td><td>987</td><td>355</td><td>Fx11</td></tr>
<tr><td>05-893A</td><td>860</td><td>893</td><td>982</td><td>500</td><td>769</td><td>799</td><td>1199</td><td>450</td><td>709</td><td>736</td><td>1104</td><td>400</td><td>Fx12</td></tr>
<tr><td>05-1 000</td><td>963</td><td>1000</td><td>1100</td><td>560</td><td>847</td><td>880</td><td>1320</td><td>500</td><td>769</td><td>799</td><td>1199</td><td>450</td><td>Fx12</td></tr>
<tr><td>05-1 120</td><td>1078</td><td>1120</td><td>1232</td><td>630</td><td>963</td><td>1000</td><td>1500</td><td>560</td><td>860</td><td>893</td><td>1340</td><td>500</td><td>Fx12</td></tr>
<tr><td>05-1 260</td><td>1200</td><td>1260</td><td>1386</td><td>710</td><td>1059</td><td>1100</td><td>1650</td><td>630</td><td>963</td><td>1000</td><td>1500</td><td>560</td><td>Fx12</td></tr>
</table>
</div>

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

## 8.2.4 Courant nominal et dimensionnement puissance 441-480 V CA

**Tableau 12: Courant nominal et dimensionnement puissance 441-480 V CA – Classe de tension : Moyenne (Ptyp en HP à 460 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="4"><strong>Surcharge faible</strong></th><th colspan="4"><strong>Surcharge élevée</strong></th><th colspan="4"><strong>Surcharge élevée, usage intensif</strong></th><th rowspan="2"><strong>Châssis</strong></th></tr>
<tr><td><strong>IL-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO2-in [A]</strong></td><td><strong>IHO2 [A]</strong></td><td><strong>IHO2-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td></tr>
<tr><td>05-01A3</td><td>0,9</td><td>1,2</td><td>1,3</td><td>0,5</td><td>0,9</td><td>1,2</td><td>1,9</td><td>0,5</td><td>0,7</td><td>0,8</td><td>1,3</td><td>0,33</td><td>Fx02</td></tr>
<tr><td>05-01A8</td><td>1,3</td><td>1,6</td><td>1,8</td><td>0,75</td><td>1,3</td><td>1,6</td><td>2,6</td><td>0,75</td><td>0,9</td><td>1,1</td><td>1,8</td><td>0,5</td><td>Fx02</td></tr>
<tr><td>05-02A4</td><td>1,8</td><td>2,1</td><td>2,3</td><td>1</td><td>1,8</td><td>2,1</td><td>3,4</td><td>1</td><td>1,3</td><td>1,6</td><td>2,6</td><td>0,75</td><td>Fx02</td></tr>
<tr><td>05-03A0</td><td>2,3</td><td>2,7</td><td>3,0</td><td>1,5</td><td>2,3</td><td>2,7</td><td>4,3</td><td>1,5</td><td>1,8</td><td>2,1</td><td>3,4</td><td>1</td><td>Fx02</td></tr>
<tr><td>05-04A0</td><td>3,1</td><td>3,4</td><td>3,7</td><td>2</td><td>3,1</td><td>3,4</td><td>5,4</td><td>2</td><td>2,3</td><td>3,0</td><td>4,8</td><td>1,5</td><td>Fx02</td></tr>
<tr><td>05-05A6</td><td>4,3</td><td>4,8</td><td>5,3</td><td>3</td><td>4,3</td><td>4,8</td><td>7,7</td><td>3</td><td>3,1</td><td>3,4</td><td>5,4</td><td>2</td><td>Fx02</td></tr>
<tr><td>05-07A2</td><td>5,7</td><td>6,3</td><td>6,9</td><td>4</td><td>5,7</td><td>6,3</td><td>10,1</td><td>4</td><td>4,3</td><td>4,8</td><td>7,7</td><td>3</td><td>Fx02</td></tr>
</table>
</div>

![](../_img/p0051-07.png){width=702px}

<span id="page-52"></span>

**Tableau 12: Courant nominal et dimensionnement puissance 441-480 V CA – Classe de tension : Moyenne (Ptyp en HP à 460 V) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="4"><strong>Surcharge faible</strong></th><th colspan="4"><strong>Surcharge élevée</strong></th><th colspan="4"><strong>Surcharge élevée, usage intensif</strong></th><th rowspan="2"><strong>Châssis</strong></th></tr>
<tr><td><strong>IL-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td><td><strong>IHO2-in [A]</strong></td><td><strong>IHO2 [A]</strong></td><td><strong>IHO2-OL [A]</strong></td><td><strong>Ptyp [HP]</strong></td></tr>
<tr><td>05-09A2</td><td>7,4</td><td>8,2</td><td>9,0</td><td>5</td><td>7,4</td><td>8,2</td><td>13,1</td><td>5</td><td>5,7</td><td>6,3</td><td>10,1</td><td>4</td><td>Fx02</td></tr>
<tr><td>05-12A5</td><td>9,8</td><td>11,0</td><td>12,1</td><td>7,5</td><td>9,8</td><td>11,0</td><td>17,6</td><td>7,5</td><td>7,4</td><td>7,6</td><td>12,2</td><td>5</td><td>Fx02</td></tr>
<tr><td>05-16A0</td><td>13,4</td><td>14,5</td><td>16,0</td><td>10</td><td>13,4</td><td>14,5</td><td>23,2</td><td>10</td><td>9,8</td><td>11,0</td><td>17,6</td><td>7,5</td><td>Fx03</td></tr>
<tr><td>05-24A0</td><td>20</td><td>21</td><td>23</td><td>15</td><td>20</td><td>21</td><td>34</td><td>15</td><td>13,0</td><td>14,5</td><td>23</td><td>10</td><td>Fx04</td></tr>
<tr><td>05-31A0</td><td>26</td><td>27</td><td>30</td><td>20</td><td>26</td><td>27</td><td>43</td><td>20</td><td>20</td><td>21</td><td>34</td><td>15</td><td>Fx04</td></tr>
<tr><td>05-38A0</td><td>31</td><td>34</td><td>37</td><td>25</td><td>31</td><td>34</td><td>51</td><td>25</td><td>26</td><td>27</td><td>41</td><td>20</td><td>Fx05</td></tr>
<tr><td>05-43A0</td><td>37</td><td>40</td><td>44</td><td>30</td><td>37</td><td>40</td><td>60</td><td>30</td><td>31</td><td>34</td><td>51</td><td>25</td><td>Fx05</td></tr>
<tr><td>05-61A0</td><td>50</td><td>55</td><td>61</td><td>40</td><td>50</td><td>55</td><td>83</td><td>40</td><td>37</td><td>40</td><td>60</td><td>30</td><td>Fx06</td></tr>
<tr><td>05-73A0</td><td>61</td><td>66</td><td>73</td><td>50</td><td>61</td><td>66</td><td>99</td><td>50</td><td>50</td><td>55</td><td>83</td><td>40</td><td>Fx06</td></tr>
<tr><td>05-90A0</td><td>74</td><td>81</td><td>89</td><td>60</td><td>74</td><td>81</td><td>122</td><td>60</td><td>61</td><td>66</td><td>99</td><td>50</td><td>Fx07</td></tr>
<tr><td>05-106A</td><td>90</td><td>96</td><td>106</td><td>75</td><td>90</td><td>96</td><td>144</td><td>75</td><td>74</td><td>81</td><td>122</td><td>60</td><td>Fx07</td></tr>
<tr><td>05-147A</td><td>122</td><td>133</td><td>146</td><td>100</td><td>122</td><td>133</td><td>200</td><td>100</td><td>90</td><td>96</td><td>144</td><td>75</td><td>Fx08</td></tr>
<tr><td>05-170A</td><td>145</td><td>156</td><td>172</td><td>125</td><td>145</td><td>156</td><td>234</td><td>125</td><td>122</td><td>133</td><td>200</td><td>100</td><td>Fx08</td></tr>
<tr><td>05-206A</td><td>189</td><td>196</td><td>216</td><td>150</td><td>160</td><td>166</td><td>249</td><td>125</td><td>150</td><td>156</td><td>234</td><td>125</td><td>Fx09</td></tr>
<tr><td>05-245A</td><td>231</td><td>240</td><td>264</td><td>200</td><td>189</td><td>196</td><td>294</td><td>150</td><td>160</td><td>166</td><td>249</td><td>125</td><td>Fx09</td></tr>
<tr><td>05-302A</td><td>291</td><td>302</td><td>332</td><td>250</td><td>231</td><td>240</td><td>360</td><td>200</td><td>189</td><td>196</td><td>294</td><td>150</td><td>Fx09</td></tr>
<tr><td>05-385A</td><td>350</td><td>364</td><td>400</td><td>300</td><td>291</td><td>302</td><td>453</td><td>250</td><td>231</td><td>240</td><td>360</td><td>200</td><td>Fx09</td></tr>
<tr><td>05-395A</td><td>350</td><td>364</td><td>400</td><td>300</td><td>291</td><td>302</td><td>453</td><td>250</td><td>231</td><td>240</td><td>360</td><td>200</td><td>Fx10</td></tr>
<tr><td>05-480A</td><td>439</td><td>456</td><td>502</td><td>350</td><td>350</td><td>364</td><td>546</td><td>300</td><td>291</td><td>302</td><td>453</td><td>250</td><td>Fx10</td></tr>
<tr><td>05-588A</td><td>501</td><td>520</td><td>572</td><td>450</td><td>439</td><td>456</td><td>684</td><td>350</td><td>350</td><td>364</td><td>546</td><td>300</td><td>Fx10</td></tr>
<tr><td>05-658A</td><td>568</td><td>590</td><td>649</td><td>500</td><td>501</td><td>520</td><td>780</td><td>450</td><td>439</td><td>456</td><td>684</td><td>350</td><td>Fx11</td></tr>
<tr><td>05-736A</td><td>633</td><td>658</td><td>724</td><td>550</td><td>568</td><td>590</td><td>885</td><td>500</td><td>501</td><td>520</td><td>780</td><td>450</td><td>Fx11</td></tr>
<tr><td>05-799A</td><td>703</td><td>730</td><td>803</td><td>600</td><td>629</td><td>653</td><td>980</td><td>550</td><td>568</td><td>590</td><td>885</td><td>500</td><td>Fx11</td></tr>
<tr><td>05-893A</td><td>755</td><td>784</td><td>862</td><td>650</td><td>674</td><td>700</td><td>1050</td><td>550</td><td>629</td><td>653</td><td>980</td><td>550</td><td>Fx12</td></tr>
<tr><td>05-1 000</td><td>863</td><td>896</td><td>986</td><td>750</td><td>755</td><td>784</td><td>1176</td><td>650</td><td>674</td><td>700</td><td>1050</td><td>550</td><td>Fx12</td></tr>
<tr><td>05-1 120</td><td>990</td><td>1028</td><td>1131</td><td>850</td><td>863</td><td>896</td><td>1344</td><td>750</td><td>755</td><td>784</td><td>1176</td><td>650</td><td>Fx12</td></tr>
<tr><td>05-1 260</td><td>1107</td><td>1150</td><td>1265</td><td>950</td><td>990</td><td>1028</td><td>1542</td><td>850</td><td>863</td><td>896</td><td>1344</td><td>750</td><td>Fx12</td></tr>
</table>
</div>

<span id="page-53"></span>

## 8.2.5 Courant nominal et dimensionnement puissance 481-500 V CA

**Tableau 13: Courant nominal et dimensionnement puissance 481-500 V CA – Classe de tension : Élevée (Ptyp en kW à 500 V)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="4"><strong>Surcharge faible</strong></th><th colspan="4"><strong>Surcharge élevée</strong></th><th colspan="4"><strong>Surcharge élevée, usage intensif</strong></th><th rowspan="2"><strong>Châssis</strong></th></tr>
<tr><td><strong>IL-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO2-in [A]</strong></td><td><strong>IHO2 [A]</strong></td><td><strong>IHO2-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>05-01A3</td><td>0,9</td><td>1,2</td><td>1,3</td><td>0,37</td><td>0,9</td><td>1,2</td><td>1,9</td><td>0,37</td><td>0,5</td><td>0,8</td><td>1,3</td><td>0,25</td><td>Fx02</td></tr>
<tr><td>05-01A8</td><td>1,2</td><td>1,6</td><td>1,8</td><td>0,55</td><td>1,2</td><td>1,6</td><td>2,6</td><td>0,55</td><td>0,8</td><td>1,1</td><td>1,8</td><td>0,37</td><td>Fx02</td></tr>
<tr><td>05-02A4</td><td>1,6</td><td>2,1</td><td>2,3</td><td>0,75</td><td>1,6</td><td>2,1</td><td>3,4</td><td>0,75</td><td>1,2</td><td>1,6</td><td>2,6</td><td>0,55</td><td>Fx02</td></tr>
<tr><td>05-03A0</td><td>2,1</td><td>2,7</td><td>3,0</td><td>1,1</td><td>2,1</td><td>2,7</td><td>4,3</td><td>1,1</td><td>1,4</td><td>2,1</td><td>3,4</td><td>0,75</td><td>Fx02</td></tr>
<tr><td>05-04A0</td><td>2,8</td><td>3,4</td><td>3,7</td><td>1,5</td><td>2,8</td><td>3,4</td><td>5,4</td><td>1,5</td><td>2,1</td><td>3,0</td><td>4,8</td><td>1,1</td><td>Fx02</td></tr>
<tr><td>05-05A6</td><td>4,0</td><td>4,8</td><td>5,3</td><td>2,2</td><td>4,0</td><td>4,8</td><td>7,7</td><td>2,2</td><td>2,8</td><td>3,4</td><td>5,4</td><td>1,5</td><td>Fx02</td></tr>
<tr><td>05-07A2</td><td>5,2</td><td>6,3</td><td>6,9</td><td>3,0</td><td>5,2</td><td>6,3</td><td>10,1</td><td>3,0</td><td>4,0</td><td>4,8</td><td>7,7</td><td>2,2</td><td>Fx02</td></tr>
<tr><td>05-09A2</td><td>6,8</td><td>8,2</td><td>9,0</td><td>4,0</td><td>6,8</td><td>8,2</td><td>13,1</td><td>4,0</td><td>5,2</td><td>6,3</td><td>10,1</td><td>3,0</td><td>Fx02</td></tr>
<tr><td>05-12A5</td><td>9,0</td><td>11,0</td><td>12,1</td><td>5,5</td><td>9,0</td><td>11,0</td><td>17,6</td><td>5,5</td><td>6,8</td><td>7,6</td><td>12,2</td><td>4,0</td><td>Fx02</td></tr>
<tr><td>05-16A0</td><td>12,3</td><td>14,5</td><td>16,0</td><td>7,5</td><td>12,3</td><td>14,5</td><td>23,2</td><td>7,5</td><td>9,0</td><td>11,0</td><td>17,6</td><td>5,5</td><td>Fx03</td></tr>
<tr><td>05-24A0</td><td>18,0</td><td>21</td><td>23</td><td>11</td><td>18,0</td><td>21</td><td>34</td><td>11</td><td>12,0</td><td>14,5</td><td>23</td><td>7,5</td><td>Fx04</td></tr>
<tr><td>05-31A0</td><td>24</td><td>27</td><td>30</td><td>15</td><td>24</td><td>27</td><td>43</td><td>15</td><td>18,0</td><td>21</td><td>34</td><td>11</td><td>Fx04</td></tr>
<tr><td>05-38A0</td><td>29</td><td>34</td><td>37</td><td>18,5</td><td>29</td><td>34</td><td>51</td><td>18,5</td><td>24</td><td>27</td><td>41</td><td>15</td><td>Fx05</td></tr>
<tr><td>05-43A0</td><td>34</td><td>40</td><td>44</td><td>22</td><td>34</td><td>40</td><td>60</td><td>22</td><td>29</td><td>34</td><td>51</td><td>18,5</td><td>Fx05</td></tr>
<tr><td>05-61A0</td><td>46</td><td>55</td><td>61</td><td>30</td><td>46</td><td>55</td><td>83</td><td>30</td><td>34</td><td>40</td><td>60</td><td>22</td><td>Fx06</td></tr>
<tr><td>05-73A0</td><td>56</td><td>66</td><td>73</td><td>37</td><td>46</td><td>66</td><td>99</td><td>37</td><td>46</td><td>55</td><td>83</td><td>30</td><td>Fx06</td></tr>
<tr><td>05-90A0</td><td>68</td><td>81</td><td>89</td><td>45</td><td>68</td><td>81</td><td>122</td><td>45</td><td>56</td><td>66</td><td>99</td><td>37</td><td>Fx07</td></tr>
<tr><td>05-106A</td><td>82</td><td>96</td><td>106</td><td>55</td><td>82</td><td>96</td><td>144</td><td>55</td><td>68</td><td>81</td><td>122</td><td>45</td><td>Fx07</td></tr>
<tr><td>05-147A</td><td>111</td><td>133</td><td>146</td><td>75</td><td>111</td><td>133</td><td>200</td><td>75</td><td>90</td><td>96</td><td>144</td><td>55</td><td>Fx08</td></tr>
<tr><td>05-170A</td><td>133</td><td>156</td><td>172</td><td>90</td><td>133</td><td>156</td><td>234</td><td>90</td><td>82</td><td>133</td><td>200</td><td>75</td><td>Fx08</td></tr>
<tr><td>05-206A</td><td>189</td><td>196</td><td>216</td><td>132</td><td>160</td><td>166</td><td>249</td><td>110</td><td>150</td><td>156</td><td>234</td><td>90</td><td>Fx09</td></tr>
<tr><td>05-245A</td><td>231</td><td>240</td><td>264</td><td>160</td><td>189</td><td>196</td><td>294</td><td>132</td><td>160</td><td>166</td><td>249</td><td>110</td><td>Fx09</td></tr>
<tr><td>05-302A</td><td>291</td><td>302</td><td>332</td><td>200</td><td>231</td><td>240</td><td>360</td><td>160</td><td>189</td><td>196</td><td>294</td><td>132</td><td>Fx09</td></tr>
<tr><td>05-385A</td><td>350</td><td>364</td><td>400</td><td>250</td><td>291</td><td>302</td><td>453</td><td>200</td><td>231</td><td>240</td><td>360</td><td>160</td><td>Fx09</td></tr>
<tr><td>05-395A</td><td>350</td><td>364</td><td>400</td><td>250</td><td>291</td><td>302</td><td>453</td><td>200</td><td>231</td><td>240</td><td>360</td><td>160</td><td>Fx10</td></tr>
<tr><td>05-480A</td><td>439</td><td>456</td><td>502</td><td>315</td><td>350</td><td>364</td><td>546</td><td>250</td><td>291</td><td>302</td><td>453</td><td>200</td><td>Fx10</td></tr>
<tr><td>05-588A</td><td>501</td><td>520</td><td>572</td><td>355</td><td>439</td><td>456</td><td>684</td><td>315</td><td>350</td><td>364</td><td>546</td><td>250</td><td>Fx10</td></tr>
<tr><td>05-658A</td><td>568</td><td>590</td><td>649</td><td>400</td><td>501</td><td>520</td><td>780</td><td>355</td><td>439</td><td>456</td><td>684</td><td>315</td><td>Fx11</td></tr>
<tr><td>05-736A</td><td>633</td><td>658</td><td>724</td><td>450</td><td>568</td><td>590</td><td>885</td><td>400</td><td>501</td><td>520</td><td>780</td><td>355</td><td>Fx11</td></tr>
<tr><td>05-799A</td><td>703</td><td>730</td><td>803</td><td>500</td><td>629</td><td>653</td><td>980</td><td>450</td><td>568</td><td>590</td><td>885</td><td>400</td><td>Fx11</td></tr>
<tr><td>05-893A</td><td>755</td><td>784</td><td>862</td><td>560</td><td>674</td><td>700</td><td>1050</td><td>500</td><td>629</td><td>653</td><td>980</td><td>450</td><td>Fx12</td></tr>
<tr><td>05-1 000</td><td>863</td><td>896</td><td>986</td><td>630</td><td>755</td><td>784</td><td>1176</td><td>560</td><td>674</td><td>700</td><td>1050</td><td>500</td><td>Fx12</td></tr>
</table>
</div>

<span id="page-54"></span>

**Tableau 13: Courant nominal et dimensionnement puissance 481-500 V CA – Classe de tension : Élevée (Ptyp en kW à 500 V) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="4"><strong>Surcharge faible</strong></th><th colspan="4"><strong>Surcharge élevée</strong></th><th colspan="4"><strong>Surcharge élevée, usage intensif</strong></th><th rowspan="2"><strong>Châssis</strong></th></tr>
<tr><td><strong>IL-in [A]</strong></td><td><strong>IL [A]</strong></td><td><strong>IL-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO1-in [A]</strong></td><td><strong>IHO1 [A]</strong></td><td><strong>IHO1-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>IHO2-in [A]</strong></td><td><strong>IHO2 [A]</strong></td><td><strong>IHO2-OL [A]</strong></td><td><strong>Ptyp [kW]</strong></td></tr>
<tr><td>05-1 120</td><td>990</td><td>1028</td><td>1131</td><td>710</td><td>863</td><td>896</td><td>1344</td><td>630</td><td>755</td><td>784</td><td>1176</td><td>560</td><td>Fx12</td></tr>
<tr><td>05-1 260</td><td>1107</td><td>1150</td><td>1265</td><td>800</td><td>990</td><td>1028</td><td>1542</td><td>710</td><td>863</td><td>896</td><td>1344</td><td>630</td><td>Fx12</td></tr>
</table>
</div>

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

## 8.2.6 Valeurs nominales du frein 380-500 V CA

Les valeurs nominales du frein spécifiées au Tableau 14 se rapportent aux capacités de freinage du variateur.

**Tableau 14: Valeurs nominales du frein à 380-500 V CA**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="3"><strong>Surcharge faible</strong> <sup>(2)(2)</sup></th><th colspan="3"><strong>Surcharge élevée</strong></th><th colspan="3"><strong>Surcharge élevée, usage intensif</strong></th><th rowspan="2"><strong>Châssis</strong></th></tr>
<tr><td><strong>Ptyp [kW]</strong></td><td><strong>Freinage continu</strong></td><td><strong>Freinage cyclique</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>Freinage continu</strong></td><td><strong>Freinage cyclique</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>Freinage continu</strong></td><td><strong>Freinage cyclique</strong></td></tr>
<tr><td>05-01A3</td><td>0,37</td><td>100 %</td><td>110 %</td><td>0,37</td><td>100 %</td><td>160 %</td><td>0,25</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-01A8</td><td>0,55</td><td>100 %</td><td>110 %</td><td>0,55</td><td>100 %</td><td>160 %</td><td>0,37</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-02A4</td><td>0,75</td><td>100 %</td><td>110 %</td><td>0,75</td><td>100 %</td><td>160 %</td><td>0,55</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-03A0</td><td>1,1</td><td>100 %</td><td>110 %</td><td>1,1</td><td>100 %</td><td>160 %</td><td>0,75</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-04A0</td><td>1,5</td><td>100 %</td><td>110 %</td><td>1,5</td><td>100 %</td><td>160 %</td><td>1,1</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-05A6</td><td>2,2</td><td>100 %</td><td>110 %</td><td>2,2</td><td>100 %</td><td>160 %</td><td>1,5</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-07A2</td><td>3</td><td>100 %</td><td>110 %</td><td>3</td><td>100 %</td><td>160 %</td><td>2,2</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-09A2</td><td>4</td><td>100 %</td><td>110 %</td><td>4</td><td>100 %</td><td>160 %</td><td>3</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-12A5</td><td>5,5</td><td>100 %</td><td>110 %</td><td>5,5</td><td>100 %</td><td>160 %</td><td>4</td><td>100 %</td><td>160 %</td><td>Fx02</td></tr>
<tr><td>05-16A0</td><td>7,5</td><td>100 %</td><td>110 %</td><td>7,5</td><td>100 %</td><td>160 %</td><td>5,5</td><td>100 %</td><td>160 %</td><td>Fx03</td></tr>
<tr><td>05-24A0</td><td>11</td><td>100 %</td><td>110 %</td><td>11</td><td>100 %</td><td>160 %</td><td>7,5</td><td>100 %</td><td>160 %</td><td>Fx04</td></tr>
<tr><td>05-31A0</td><td>15</td><td>100 %</td><td>110 %</td><td>15</td><td>100 %</td><td>160 %</td><td>11</td><td>100 %</td><td>160 %</td><td>Fx04</td></tr>
<tr><td>05-38A0</td><td>18,5</td><td>100 %</td><td>110 %</td><td>18,5</td><td>100 %</td><td>150 %</td><td>15</td><td>100 %</td><td>150 %</td><td>Fx05</td></tr>
<tr><td>05-43A0</td><td>22</td><td>100 %</td><td>110 %</td><td>22</td><td>100 %</td><td>150 %</td><td>18,5</td><td>100 %</td><td>150 %</td><td>Fx05</td></tr>
<tr><td>05-61A0</td><td>30</td><td>100 %</td><td>110 %</td><td>30</td><td>100 %</td><td>150 %</td><td>22</td><td>100 %</td><td>150 %</td><td>Fx06</td></tr>
<tr><td>05-73A0</td><td>37</td><td>100 %</td><td>110 %</td><td>37</td><td>100 %</td><td>150 %</td><td>30</td><td>100 %</td><td>150 %</td><td>Fx06</td></tr>
<tr><td>05-90A0</td><td>45</td><td>100 %</td><td>110 %</td><td>45</td><td>100 %</td><td>150 %</td><td>37</td><td>100 %</td><td>150 %</td><td>Fx07</td></tr>
<tr><td>05-106A</td><td>55</td><td>100 %</td><td>110 %</td><td>55</td><td>100 %</td><td>150 %</td><td>45</td><td>100 %</td><td>150 %</td><td>Fx07</td></tr>
<tr><td>05-147A</td><td>75</td><td>100 %</td><td>110 %</td><td>75</td><td>100 %</td><td>150 %</td><td>55</td><td>100 %</td><td>150 %</td><td>Fx08</td></tr>
<tr><td>05-170A</td><td>90</td><td>100 %</td><td>110 %</td><td>90</td><td>100 %</td><td>150 %</td><td>75</td><td>100 %</td><td>150 %</td><td>Fx08</td></tr>
<tr><td>05-206A</td><td>110</td><td>100 %</td><td>110 %</td><td>90</td><td>91 %</td><td>145 %</td><td>75</td><td>91 %</td><td>145 %</td><td>Fx09<sup>(3)(3)</sup></td></tr>
<tr><td>05-245A</td><td>132</td><td>100 %</td><td>110 %</td><td>110</td><td>91 %</td><td>145 %</td><td>90</td><td>91 %</td><td>145 %</td><td>Fx09<sup>(3)</sup></td></tr>
<tr><td>05-302A</td><td>160</td><td>96 %</td><td>110 %</td><td>132</td><td>100 %</td><td>150 %</td><td>110</td><td>100 %</td><td>150 %</td><td>Fx09<sup>(3)</sup></td></tr>
<tr><td>05-385A</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>Fx09<sup>(3)</sup></td></tr>
<tr><td>05-395A</td><td>200</td><td>100 %</td><td>110 %</td><td>160</td><td>100 %</td><td>150 %</td><td>132</td><td>100 %</td><td>150 %</td><td>Fx10<sup>(3)</sup></td></tr>
</table>
</div>

<span id="page-55"></span>

**Tableau 14: Valeurs nominales du frein à 380-500 V CA - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="3"><strong>Surcharge faible</strong> <sup>(2)(2)</sup></th><th colspan="3"><strong>Surcharge élevée</strong></th><th colspan="3"><strong>Surcharge élevée, usage intensif</strong></th><th rowspan="2"><strong>Châssis</strong></th></tr>
<tr><td><strong>Ptyp [kW]</strong></td><td><strong>Freinage continu</strong></td><td><strong>Freinage cyclique</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>Freinage continu</strong></td><td><strong>Freinage cyclique</strong></td><td><strong>Ptyp [kW]</strong></td><td><strong>Freinage continu</strong></td><td><strong>Freinage cyclique</strong></td></tr>
<tr><td>05-480A</td><td>250</td><td>100 %</td><td>110 %</td><td>200</td><td>100 %</td><td>150 %</td><td>160</td><td>100 %</td><td>150 %</td><td>Fx10<sup>(3)</sup></td></tr>
<tr><td>05-588A</td><td>315</td><td>79 %</td><td>95 %</td><td>250</td><td>96 %</td><td>126 %</td><td>200</td><td>96 %</td><td>126 %</td><td>Fx10<sup>(3)</sup></td></tr>
<tr><td>05-658A</td><td>355</td><td>94 %</td><td>110 %</td><td>315</td><td>100 %</td><td>137 %</td><td>250</td><td>100 %</td><td>137 %</td><td>Fx11<sup>(3)</sup></td></tr>
<tr><td>05-736A</td><td>400</td><td>94 %</td><td>110 %</td><td>355</td><td>100 %</td><td>113 %</td><td>315</td><td>100 %</td><td>113 %</td><td>Fx11<sup>(3)</sup></td></tr>
<tr><td>05-799A</td><td>450</td><td>72 %</td><td>83 %</td><td>400</td><td>76 %</td><td>94 %</td><td>355</td><td>76 %</td><td>94 %</td><td>Fx11<sup>(3)</sup></td></tr>
<tr><td>05-893A</td><td>500</td><td>48 %</td><td>48 %</td><td>450</td><td>56 %</td><td>56 %</td><td>400</td><td>56 %</td><td>56 %</td><td>Fx12<sup>(3)</sup></td></tr>
<tr><td>05-1 000</td><td>560</td><td>85 %</td><td>85 %</td><td>500</td><td>93 %</td><td>93 %</td><td>450</td><td>93 %</td><td>93 %</td><td>Fx12<sup>(3)</sup></td></tr>
<tr><td>05-1 120</td><td>630</td><td>61 %</td><td>61 %</td><td>560</td><td>66 %</td><td>66 %</td><td>500</td><td>66 %</td><td>66 %</td><td>Fx12<sup>(3)</sup></td></tr>
<tr><td>05-1 260</td><td>710</td><td>61 %</td><td>61 %</td><td>630</td><td>66 %</td><td>66 %</td><td>560</td><td>66 %</td><td>66 %</td><td>Fx12<sup>(3)</sup></td></tr>
</table>
</div>

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

_2) Pour les châssis Fx09-Fx12, voir 8.3.8.4 Conditions ambiantes pendant le fonctionnement pour connaître la température ambiante en mode surcharge faible._

_3) Pour le freinage cyclique, le temps de freinage est de 30 s pour Fx09, Fx11 et Fx12, et de 20 s pour Fx10._
