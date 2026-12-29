# 3 Conception du système

## 3.1 Liste des caractéristiques

Processus d’installation simplifié

- Profils de configuration pour applications courantes.

- Compteur intégré et entrées/sorties.

Interface intuitive

- Menus et affichage multilingues.

- Messages de signal de retour et noms d’option descriptifs.

- Graphiques de performance en temps réel.

### Soutient l’efficacité énergétique

- Compatible avec la norme IE3.

- Efficacité énergétique de 99 % lors du fonctionnement.

- La technologie de démarrage progressif évite la distorsion harmonique.

- Large gamme de modèles

- 20-1 250 A (nominal)

- 200-525 V CA

- 380-690 V CA

- Bipasse ou fonctionnement continu.

- Installation en ligne ou en triangle intérieur.

Large choix d’options d’entrée et de sortie

- Entrées de commande à distance (2 fixes, 2 programmables).

- Sorties relais (2 fixes, 2 programmables).

- Sortie analogique.

### Options de démarrage et d’arrêt flexibles

- Démarrage/arrêt programmé.

- Contrôle progressif.

- Courant constant.

- Rampe de courant.

- Nettoyage de la pompe.

- Arrêt progressif par rampe de tension programmée.

- Arrêt roue libre.

- Freinage CC.

- Freinage progressif.

- Direction inverse.

### Protection personnalisable

- Surcharge moteur.

- Temps de démarrage excessif.

- Sous-courant/surcourant.

- Sous-puissance/puissance excessive.

- Sous-tension/surtension

- Déséquilibre du courant.

- Déclenchement d’entrée.

- Thermistance du moteur.

<span id="page-15"></span>

![](_img/p0015-03.png){width=68px}

### Fonctionnalités supplémentaires pour applications avancées

- Cartes métier.

- Options de communication :

   - DeviceNet.

   - EtherNet/IP.

   - Modbus RTU.

   - Modbus TCP.

   - PROFIBUS.

   - PROFINET.

- Protection contre les défauts de terre.

## 3.2 Code de type

![](_img/p0015-15.png){width=406px}

![](_img/p0015-16.png){width=165px}

**Illustration 1: Type de code string**

## 3.3 Sélection de la taille du démarreur progressif

La taille du démarreur progressif doit correspondre au moteur et à l’application.

Sélectionner un démarreur progressif dont le courant nominal est au moins égal au courant nominal de pleine charge du moteur (voir la plaque signalétique du moteur) au démarrage.

Le courant nominal du démarreur progressif détermine la taille maximale du moteur avec lequel il peut être utilisé. Cette valeur dépend du nombre de démarrages par heure, de la durée et du niveau de courant du démarrage, ainsi que de la durée pendant laquelle le démarreur progressif est désactivé (pas de passage de courant) entre les démarrages.

Le courant nominal du démarreur progressif n’est valable que s’il est utilisé dans les conditions spécifiées dans le code AC53. Le démarreur progressif peut avoir un courant nominal supérieur ou inférieur en fonction des différentes conditions de fonctionnement.

## 3.4 Courants nominaux (valeurs nominales IEC)

## R E M A R Q U E

Contacter le fournisseur local pour connaître les valeurs nominales dans des conditions de fonctionnement non disponibles dans ces tableaux.

<span id="page-16"></span>

![](_img/p0016-03.png){width=68px}

![](_img/p0016-04.png){width=276px}

*Illustration 2: Format AC53b (courant nominal avec bipasse)*

*Illustration 3: Format AC53a (courant nominal sans bipasse)*

## R E M A R Q U E

Toutes les valeurs nominales sont calculées à une altitude de 1 000 m (3 280 pi) et à une température ambiante de 40 °C (104 °F).

**Tableau 2: Installation en ligne, bipasse interne, MCD6-0020B ~ MCD6-0042B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:350</strong></th><th><strong>3.5-15:345</strong></th><th><strong>4.0-10:350</strong></th><th><strong>4.0-20:340</strong></th><th><strong>5.0-5:355</strong></th></tr>
<tr><td>MCD6-0020B</td><td>24</td><td>20</td><td>19</td><td>16</td><td>16</td></tr>
<tr><td>MCD6-0034B</td><td>42</td><td>34</td><td>34</td><td>27</td><td>31</td></tr>
<tr><td>MCD6-0042B</td><td>52</td><td>42</td><td>39</td><td>34</td><td>34</td></tr>
</table>
</div>

**Tableau 3: Installation en ligne, bipasse interne, MCD6-0063B ~ MCD6-1250B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:590</strong></th><th><strong>3.5-15:585</strong></th><th><strong>4.0-10:590</strong></th><th><strong>4.0-20:580</strong></th><th><strong>5.0-5:595</strong></th></tr>
<tr><td>MCD6-0063B</td><td>64</td><td>62</td><td>60</td><td>50</td><td>53</td></tr>
<tr><td>MCD6-0069B</td><td>69</td><td>69</td><td>69</td><td>62</td><td>64</td></tr>
<tr><td>MCD6-0086B</td><td>105</td><td>86</td><td>84</td><td>68</td><td>76</td></tr>
<tr><td>MCD6-0108B</td><td>115</td><td>107</td><td>104</td><td>86</td><td>95</td></tr>
<tr><td>MCD6-0129B</td><td>135</td><td>129</td><td>126</td><td>103</td><td>115</td></tr>
<tr><td>MCD6-0144B</td><td>184</td><td>143</td><td>139</td><td>115</td><td>127</td></tr>
<tr><td>MCD6-0171B</td><td>200</td><td>170</td><td>165</td><td>138</td><td>150</td></tr>
<tr><td>MCD6-0194B</td><td>229</td><td>194</td><td>187</td><td>157</td><td>170</td></tr>
<tr><td>MCD6-0244B</td><td>250</td><td>244</td><td>230</td><td>200</td><td>202</td></tr>
<tr><td>MCD6-0287B</td><td>352</td><td>285</td><td>277</td><td>234</td><td>257</td></tr>
<tr><td>MCD6-0323B</td><td>397</td><td>322</td><td>311</td><td>262</td><td>288</td></tr>
<tr><td>MCD6-0410B</td><td>410</td><td>410</td><td>410</td><td>379</td><td>400</td></tr>
<tr><td>MCD6-0527B</td><td>550</td><td>526</td><td>505</td><td>427</td><td>462</td></tr>
<tr><td>MCD6-0579B</td><td>580</td><td>578</td><td>554</td><td>469</td><td>507</td></tr>
</table>
</div>

<span id="page-17"></span>

![](_img/p0017-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:590</strong></th><th><strong>3.5-15:585</strong></th><th><strong>4.0-10:590</strong></th><th><strong>4.0-20:580</strong></th><th><strong>5.0-5:595</strong></th></tr>
<tr><td>MCD6-0654B</td><td>835</td><td>654</td><td>630</td><td>535</td><td>592</td></tr>
<tr><td>MCD6-0736B</td><td>940</td><td>736</td><td>708</td><td>603</td><td>663</td></tr>
<tr><td>MCD6-0950B</td><td>1070</td><td>950</td><td>905</td><td>785</td><td>834</td></tr>
<tr><td>MCD6-1154B</td><td>1230</td><td>1154</td><td>1090</td><td>959</td><td>989</td></tr>
<tr><td>MCD6-1250B</td><td>1250</td><td>1250</td><td>1250</td><td>1155</td><td>1250</td></tr>
</table>
</div>

**Tableau 4: Installation en ligne, sans bipasse, MCD6-0160C~MCD6-1134C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:50-6</strong></th><th><strong>3.5-15:50-6</strong></th><th><strong>4.0-10:590</strong></th><th><strong>4.0-20:50-6</strong></th><th><strong>5.0-5:50-6</strong></th></tr>
<tr><td>MCD6-0160C</td><td>190</td><td>160</td><td>151</td><td>144</td><td>133</td></tr>
<tr><td>MCD6-0215C</td><td>260</td><td>215</td><td>205</td><td>180</td><td>192</td></tr>
<tr><td>MCD6-0275C</td><td>341</td><td>275</td><td>266</td><td>230</td><td>252</td></tr>
<tr><td>MCD6-0343C</td><td>404</td><td>343</td><td>322</td><td>296</td><td>291</td></tr>
<tr><td>MCD6-0448C</td><td>474</td><td>448</td><td>457</td><td>418</td><td>470</td></tr>
<tr><td>MCD6-0590C</td><td>735</td><td>590</td><td>572</td><td>492</td><td>542</td></tr>
<tr><td>MCD6-0667C</td><td>830</td><td>667</td><td>645</td><td>557</td><td>609</td></tr>
<tr><td>MCD6-0839C</td><td>1025</td><td>839</td><td>805</td><td>710</td><td>751</td></tr>
<tr><td>MCD6-0979C</td><td>1170</td><td>979</td><td>934</td><td>838</td><td>862</td></tr>
<tr><td>MCD6-1134C</td><td>1220</td><td>1134</td><td>1109</td><td>964</td><td>1075</td></tr>
</table>
</div>

## R E M A R Q U E

Les modèles MCD6-0590C~MCD6-1134C doivent être installés avec un contacteur de bipasse externe pour obtenir les valeurs de courant nominal de bipasse.

**Tableau 5: Installation en ligne, bipasse externe, MCD6-0590C~MCD6-1134C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:50-6</strong></th><th><strong>3.5-15:50-6</strong></th><th><strong>4.0-10:590</strong></th><th><strong>4.0-20:50-6</strong></th><th><strong>5.0-5:50-6</strong></th></tr>
<tr><td>MCD6-0590C</td><td>835</td><td>732</td><td>716</td><td>593</td><td>695</td></tr>
<tr><td>MCD6-0667C</td><td>940</td><td>822</td><td>803</td><td>667</td><td>776</td></tr>
<tr><td>MCD6-0839C</td><td>1210</td><td>1067</td><td>1033</td><td>874</td><td>982</td></tr>
<tr><td>MCD6-0979C</td><td>1430</td><td>1307</td><td>1252</td><td>1076</td><td>1170</td></tr>
<tr><td>MCD6-1134C</td><td>1620</td><td>1620</td><td>1616</td><td>1309</td><td>1620</td></tr>
</table>
</div>

**Tableau 6: Installation en triangle intérieur, bipasse interne, MCD6-0020B~MCD6-0042B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:350</strong></th><th><strong>3.5-15:345</strong></th><th><strong>4.0-10:350</strong></th><th><strong>4.0-20:340</strong></th><th><strong>5.0-5:355</strong></th></tr>
<tr><td>MCD6-0020B</td><td>36</td><td>30</td><td>29</td><td>24</td><td>24</td></tr>
<tr><td>MCD6-0034B</td><td>63</td><td>51</td><td>51</td><td>41</td><td>47</td></tr>
<tr><td>MCD6-0042B</td><td>78</td><td>62</td><td>59</td><td>51</td><td>51</td></tr>
</table>
</div>

<span id="page-18"></span>

![](_img/p0018-02.png){width=68px}

### Manuel d’utilisation

**Tableau 7: Installation en triangle intérieur, bipasse interne, MCD6-0063B~MCD6-1250B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:590</strong></th><th><strong>3.5-15:585</strong></th><th><strong>4.0-10:590</strong></th><th><strong>4.0-20:580</strong></th><th><strong>5.0-5:595</strong></th></tr>
<tr><td>MCD6-0063B</td><td>96</td><td>93</td><td>90</td><td>75</td><td>80</td></tr>
<tr><td>MCD6-0069B</td><td>104</td><td>104</td><td>104</td><td>93</td><td>96</td></tr>
<tr><td>MCD6-0086B</td><td>158</td><td>129</td><td>126</td><td>102</td><td>114</td></tr>
<tr><td>MCD6-0108B</td><td>173</td><td>161</td><td>156</td><td>129</td><td>143</td></tr>
<tr><td>MCD6-0129B</td><td>203</td><td>194</td><td>189</td><td>155</td><td>173</td></tr>
<tr><td>MCD6-0144B</td><td>276</td><td>215</td><td>209</td><td>173</td><td>191</td></tr>
<tr><td>MCD6-0171B</td><td>300</td><td>255</td><td>248</td><td>207</td><td>225</td></tr>
<tr><td>MCD6-0194B</td><td>344</td><td>291</td><td>281</td><td>236</td><td>255</td></tr>
<tr><td>MCD6-0244B</td><td>375</td><td>366</td><td>345</td><td>300</td><td>303</td></tr>
<tr><td>MCD6-0287B</td><td>528</td><td>428</td><td>415</td><td>351</td><td>386</td></tr>
<tr><td>MCD6-0323B</td><td>596</td><td>484</td><td>466</td><td>393</td><td>433</td></tr>
<tr><td>MCD6-0410B</td><td>615</td><td>615</td><td>615</td><td>568</td><td>600</td></tr>
<tr><td>MCD6-0527B</td><td>825</td><td>789</td><td>758</td><td>640</td><td>694</td></tr>
<tr><td>MCD6-0579B</td><td>870</td><td>868</td><td>832</td><td>704</td><td>760</td></tr>
<tr><td>MCD6-0654B</td><td>1253</td><td>981</td><td>945</td><td>803</td><td>888</td></tr>
<tr><td>MCD6-0736B</td><td>1410</td><td>1104</td><td>1062</td><td>905</td><td>995</td></tr>
<tr><td>MCD6-0950B</td><td>1605</td><td>1425</td><td>1358</td><td>1178</td><td>1251</td></tr>
<tr><td>MCD6-1154B</td><td>1845</td><td>1731</td><td>1635</td><td>1439</td><td>1484</td></tr>
<tr><td>MCD6-1250B</td><td>1875</td><td>1875</td><td>1875</td><td>1733</td><td>1875</td></tr>
</table>
</div>

**Tableau 8: Installation en triangle intérieur, sans bipasse, MCD6-0160C~MCD6-1134C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:50-6</strong></th><th><strong>3.5-15:50-6</strong></th><th><strong>4.0-10:50-6</strong></th><th><strong>4.0-20:50-6</strong></th><th><strong>5.0-5:50-6</strong></th></tr>
<tr><td>MCD6-0160C</td><td>285</td><td>240</td><td>227</td><td>216</td><td>200</td></tr>
<tr><td>MCD6-0215C</td><td>390</td><td>323</td><td>306</td><td>270</td><td>288</td></tr>
<tr><td>MCD6-0275C</td><td>512</td><td>413</td><td>399</td><td>345</td><td>378</td></tr>
<tr><td>MCD6-0343C</td><td>606</td><td>515</td><td>483</td><td>444</td><td>437</td></tr>
<tr><td>MCD6-0448C</td><td>711</td><td>672</td><td>686</td><td>627</td><td>705</td></tr>
<tr><td>MCD6-0590C</td><td>1103</td><td>885</td><td>858</td><td>738</td><td>813</td></tr>
<tr><td>MCD6-0667C</td><td>1245</td><td>1001</td><td>968</td><td>836</td><td>914</td></tr>
<tr><td>MCD6-0839C</td><td>1538</td><td>1259</td><td>1208</td><td>1065</td><td>1127</td></tr>
<tr><td>MCD6-0979C</td><td>1755</td><td>1469</td><td>1401</td><td>1257</td><td>1293</td></tr>
<tr><td>MCD6-1134C</td><td>1830</td><td>1701</td><td>1664</td><td>1446</td><td>1613</td></tr>
</table>
</div>

<span id="page-19"></span>

![](_img/p0019-03.png){width=68px}

**Tableau 9: Installation en triangle intérieur, bipasse externe, MCD6-0590C~MCD6-1134C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>3.0-10:50-6</strong></th><th><strong>3.5-15:50-6</strong></th><th><strong>4.0-10:50-6</strong></th><th><strong>4.0-20:50-6</strong></th><th><strong>5.0-5:50-6</strong></th></tr>
<tr><td>MCD6-0590C</td><td>1253</td><td>1098</td><td>1074</td><td>890</td><td>1043</td></tr>
<tr><td>MCD6-0667C</td><td>1410</td><td>1233</td><td>1205</td><td>1001</td><td>1164</td></tr>
<tr><td>MCD6-0839C</td><td>1815</td><td>1601</td><td>1550</td><td>1311</td><td>1473</td></tr>
<tr><td>MCD6-0979C</td><td>2145</td><td>1961</td><td>1878</td><td>1614</td><td>1755</td></tr>
<tr><td>MCD6-1134C</td><td>2430</td><td>2430</td><td>2424</td><td>1964</td><td>2430</td></tr>
</table>
</div>

## 3.5 Courants nominaux (valeurs nominales NEMA)

## R E M A R Q U E

Contacter le fournisseur local pour connaître les valeurs nominales dans des conditions de fonctionnement non disponibles dans ces tableaux.

## R E M A R Q U E

Toutes les valeurs nominales sont calculées à une altitude de 1 000 m (3 280 pi) et à une température ambiante de 50 °C (122 °F).

**Tableau 10: Courants nominaux, NEMA, en surcharge normale et forte, installation en ligne, avec bipasse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Normale 350 %, 30 s, 4 démarrages par heure</strong></th><th colspan="4"><strong>Forte 450 %, 30 s, 4 démarrages par heure</strong></th></tr>
<tr><td></td><td><strong>A</strong></td><td><strong>HP à</strong><br><strong>240 V CA</strong></td><td><strong>HP à</strong><br><strong>480 V CA</strong></td><td><strong>HP à</strong><br><strong>600 V CA</strong></td><td><strong>A</strong></td><td><strong>HP à</strong><br><strong>240 V CA</strong></td><td><strong>HP à</strong><br><strong>480 V CA</strong></td><td><strong>HP à</strong><br><strong>600 V CA</strong></td></tr>
<tr><td>MCD6-0020B</td><td>17</td><td>5</td><td>10</td><td>15</td><td>14</td><td>3</td><td>10</td><td>10</td></tr>
<tr><td>MCD6-0034B</td><td>28</td><td>10</td><td>20</td><td>25</td><td>22</td><td>7,5</td><td>15</td><td>20</td></tr>
<tr><td>MCD6-0042B</td><td>35</td><td>10</td><td>25</td><td>30</td><td>28</td><td>10</td><td>20</td><td>25</td></tr>
<tr><td>MCD6-0063B</td><td>52</td><td>15</td><td>40</td><td>40</td><td>40</td><td>10</td><td>25</td><td>30</td></tr>
<tr><td>MCD6-0069B</td><td>59</td><td>20</td><td>40</td><td>50</td><td>46</td><td>15</td><td>30</td><td>40</td></tr>
<tr><td>MCD6-0086B</td><td>77</td><td>25</td><td>60</td><td>60</td><td>52</td><td>15</td><td>40</td><td>50</td></tr>
<tr><td>MCD6-0108B</td><td>81</td><td>30</td><td>60</td><td>75</td><td>65</td><td>20</td><td>50</td><td>60</td></tr>
<tr><td>MCD6-0129B</td><td>99</td><td>30</td><td>75</td><td>100</td><td>77</td><td>25</td><td>60</td><td>75</td></tr>
<tr><td>MCD6-0144B</td><td>124</td><td>40</td><td>100</td><td>100</td><td>96</td><td>30</td><td>75</td><td>75</td></tr>
<tr><td>MCD6-0171B</td><td>131</td><td>50</td><td>100</td><td>125</td><td>104</td><td>40</td><td>75</td><td>100</td></tr>
<tr><td>MCD6-0194B</td><td>156</td><td>60</td><td>125</td><td>150</td><td>124</td><td>40</td><td>100</td><td>100</td></tr>
<tr><td>MCD6-0244B</td><td>195</td><td>75</td><td>150</td><td>200</td><td>156</td><td>60</td><td>125</td><td>150</td></tr>
<tr><td>MCD6-0287B</td><td>240</td><td>75</td><td>200</td><td>200</td><td>180</td><td>60</td><td>150</td><td>150</td></tr>
<tr><td>MCD6-0323B</td><td>261</td><td>100</td><td>200</td><td>250</td><td>203</td><td>75</td><td>150</td><td>200</td></tr>
<tr><td>MCD6-0410B</td><td>377</td><td>150</td><td>300</td><td>350</td><td>302</td><td>100</td><td>250</td><td>300</td></tr>
<tr><td>MCD6-0527B</td><td>414</td><td>150</td><td>350</td><td>450</td><td>321</td><td>125</td><td>250</td><td>300</td></tr>
</table>
</div>

<span id="page-20"></span>

![](_img/p0020-01.png){width=68px}

### Manuel d’utilisation

### Conception du système

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Normale 350 %, 30 s, 4 démarrages par heure</strong></th><th colspan="4"><strong>Forte 450 %, 30 s, 4 démarrages par heure</strong></th></tr>
<tr><td>MCD6-0579B</td><td>477</td><td>200</td><td>400</td><td>500</td><td>361</td><td>150</td><td>300</td><td>350</td></tr>
<tr><td>MCD6-0654B</td><td>515</td><td>200</td><td>450</td><td>500</td><td>414</td><td>150</td><td>300</td><td>350</td></tr>
<tr><td>MCD6-0736B</td><td>590</td><td>200</td><td>500</td><td>600</td><td>480</td><td>200</td><td>400</td><td>500</td></tr>
<tr><td>MCD6-0950B</td><td>797</td><td>300</td><td>600</td><td>800</td><td>620</td><td>250</td><td>500</td><td>600</td></tr>
<tr><td>MCD6-1154B</td><td>985</td><td>400</td><td>800</td><td>1000</td><td>768</td><td>300</td><td>600</td><td>800</td></tr>
<tr><td>MCD6-1250B</td><td>1180</td><td>500</td><td>900</td><td>1200</td><td>904</td><td>350</td><td>700</td><td>900</td></tr>
<tr><td>MCD6-0160C</td><td rowspan="5" colspan="8"></td></tr>
<tr><td>MCD6-0215C</td></tr>
<tr><td>MCD6-0275C</td></tr>
<tr><td>MCD6-0343C</td></tr>
<tr><td>MCD6-0448C</td></tr>
<tr><td>MCD6-0590C</td><td>551</td><td>200</td><td>450</td><td>500</td><td>429</td><td>150</td><td>350</td><td>450</td></tr>
<tr><td>MCD6-0667C</td><td>634</td><td>250</td><td>500</td><td>600</td><td>493</td><td>200</td><td>400</td><td>500</td></tr>
<tr><td>MCD6-0839C</td><td>882</td><td>350</td><td>700</td><td>900</td><td>686</td><td>250</td><td>500</td><td>700</td></tr>
<tr><td>MCD6-0979C</td><td>1100</td><td>450</td><td>900</td><td>1100</td><td>864</td><td>350</td><td>700</td><td>900</td></tr>
<tr><td>MCD6-1134C</td><td>1320</td><td>500</td><td>1100</td><td>1300</td><td>1030</td><td>450</td><td>800</td><td>1000</td></tr>
</table>
</div>

**Tableau 11: Courants nominaux, NEMA, en surcharge normale et forte, installation en ligne, sans bipasse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="4"><strong>Normale 350 %, 30 s, 4 démarrages par heure</strong></th><th colspan="4"><strong>Forte 450 %, 30 s, 4 démarrages par heure</strong></th></tr>
<tr><td></td><td><strong>A</strong></td><td><strong>HP à 240 V CA</strong></td><td><strong>HP à 480 V CA</strong></td><td><strong>HP à 600 V CA</strong></td><td><strong>A</strong></td><td><strong>HP à 240 V CA</strong></td><td><strong>HP à 480 V CA</strong></td><td><strong>HP à 600 V CA</strong></td></tr>
<tr><td>MCD6-0160C</td><td>146</td><td>50</td><td>100</td><td>150</td><td>118</td><td>40</td><td>75</td><td>100</td></tr>
<tr><td>MCD6-0215C</td><td>176</td><td>60</td><td>125</td><td>150</td><td>143</td><td>50</td><td>100</td><td>150</td></tr>
<tr><td>MCD6-0275C</td><td>233</td><td>75</td><td>150</td><td>200</td><td>185</td><td>60</td><td>150</td><td>150</td></tr>
<tr><td>MCD6-0343C</td><td>306</td><td>100</td><td>250</td><td>300</td><td>246</td><td>75</td><td>200</td><td>250</td></tr>
<tr><td>MCD6-0448C</td><td>354</td><td>125</td><td>250</td><td>350</td><td>335</td><td>125</td><td>250</td><td>350</td></tr>
<tr><td>MCD6-0590C</td><td>480</td><td>200</td><td>400</td><td>500</td><td>382</td><td>150</td><td>300</td><td>400</td></tr>
<tr><td>MCD6-0667C</td><td>576</td><td>200</td><td>450</td><td>600</td><td>431</td><td>150</td><td>350</td><td>450</td></tr>
<tr><td>MCD6-0839C</td><td>722</td><td>300</td><td>600</td><td>700</td><td>590</td><td>200</td><td>500</td><td>600</td></tr>
<tr><td>MCD6-0979C</td><td>864</td><td>350</td><td>700</td><td>900</td><td>722</td><td>300</td><td>600</td><td>700</td></tr>
<tr><td>MCD6-1134C</td><td>966</td><td>400</td><td>800</td><td>1000</td><td>784</td><td>300</td><td>600</td><td>800</td></tr>
</table>
</div>

<span id="page-21"></span>

![](_img/p0021-03.png){width=68px}

## 3.6 Dimensions et poids

![](_img/p0021-05.png){width=645px}

**Illustration 4: Dimensions et poids**

**Tableau 12: Dimensions et poids**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Largeur [mm (po)]</strong></th><th colspan="2"><strong>Hauteur [mm (po)]</strong></th><th><strong>Profondeur [mm (po)]</strong></th><th><strong>Poids [kg (lb)]</strong></th></tr>
<tr><td></td><td><strong>A</strong></td><td><strong>B</strong></td><td><strong>C</strong></td><td><strong>D</strong></td><td><strong>E</strong></td><td></td></tr>
<tr><td>MCD6-0020B</td><td rowspan="8">152 (6,0)</td><td rowspan="8">92 (3,6)</td><td rowspan="8">336 (13,2)</td><td rowspan="8">307 (12,1)</td><td rowspan="8">231 (9,1)</td><td rowspan="3">4,8 (10,7)</td></tr>
<tr><td>MCD6-0034B</td></tr>
<tr><td>MCD6-0042B</td></tr>
<tr><td>MCD6-0063B</td><td rowspan="2">4,9 (10,9)</td></tr>
<tr><td>MCD6-0069B</td></tr>
<tr><td>MCD6-0086B</td><td rowspan="3">5,5 (12,1)</td></tr>
<tr><td>MCD6-0108B</td></tr>
<tr><td>MCD6-0129B</td></tr>
<tr><td>MCD6-0144B</td><td rowspan="9">216 (8,5)</td><td rowspan="9">180 (7,1)</td><td rowspan="4">495 (19,5)</td><td rowspan="9">450 (17,7)</td><td rowspan="9">243 (9,6)</td><td rowspan="4">12,7 (28)</td></tr>
<tr><td>MCD6-0171B</td></tr>
<tr><td>MCD6-0194B</td></tr>
<tr><td>MCD6-0244B</td></tr>
<tr><td>MCD6-0287B</td><td rowspan="5">523 (20,6)</td><td rowspan="3">15,5 (34,2)</td></tr>
<tr><td>MCD6-0323B</td></tr>
<tr><td>MCD6-0410B</td></tr>
<tr><td>MCD6-0527B</td><td rowspan="2">19 (41,9)</td></tr>
<tr><td>MCD6-0579B</td></tr>
</table>
</div>

<span id="page-22"></span>

![](_img/p0022-01.png){width=68px}

### Manuel d’utilisation

### Conception du système

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Largeur [mm (po)]</strong></th><th colspan="2"><strong>Hauteur [mm (po)]</strong></th><th><strong>Profondeur [mm (po)]</strong></th><th><strong>Poids [kg (lb)]</strong></th></tr>
<tr><td>MCD6-0654B</td><td rowspan="5">447 (17,6)</td><td rowspan="5">287 (11,3)</td><td rowspan="5">618 (24,3)</td><td rowspan="5">525 (20,7)</td><td rowspan="5">310 (12,3)</td><td rowspan="2">51 (112,4)</td></tr>
<tr><td>MCD6-0736B</td></tr>
<tr><td>MCD6-0950B</td><td>62 (136,7)</td></tr>
<tr><td>MCD6-1154B</td><td>63 (138,9)</td></tr>
<tr><td>MCD6-1250B</td><td>65 (143,3)</td></tr>
<tr><td>MCD6-0160C</td><td rowspan="5">216 (17,6)</td><td rowspan="5">180 (11,3)</td><td rowspan="2">495 (19,5)</td><td rowspan="5">450 (17,7)</td><td rowspan="5">245 (12,3)</td><td rowspan="2">12,2 (26,9)</td></tr>
<tr><td>MCD6-0215C</td></tr>
<tr><td>MCD6-0275C</td><td rowspan="3">523 (20,6)</td><td rowspan="2">12,8 (28,2)</td></tr>
<tr><td>MCD6-0343C</td></tr>
<tr><td>MCD6-0448C</td><td>16 (35,3)</td></tr>
<tr><td>MCD6-0590C</td><td rowspan="5">447 (17,6)</td><td rowspan="5">287 (11,3)</td><td rowspan="5">618 (24,3)</td><td rowspan="5">525 (20,7)</td><td rowspan="5">310 (12,3)</td><td rowspan="2">47 (103,6)</td></tr>
<tr><td>MCD6-0667C</td></tr>
<tr><td>MCD6-0839C</td><td>58 (127,9)</td></tr>
<tr><td>MCD6-0979C</td><td>59 (130,1)</td></tr>
<tr><td>MCD6-1134C</td><td>61 (134,5)</td></tr>
</table>
</div>

## 3.7 Installation physique/dégagements de refroidissement

![](_img/p0022-06.png){width=644px}

**Illustration 5: Dégagements**

**Tableau 13: Dégagements de refroidissement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Dégagement entre les démarreurs progressifs</strong></th><th colspan="2"><strong>Dégagement vers des surfaces solides</strong></th></tr>
<tr><td><strong>A [mm (po)]</strong></td><td><strong>B [mm (po)]</strong></td><td><strong>C [mm (po)]</strong></td><td><strong>D [mm (po)]</strong></td></tr>
<tr><td>&gt;100 (3,9)</td><td>&gt;10 (0,4)</td><td>&gt;100 (3,9)</td><td>&gt;10 (0,4)</td></tr>
</table>
</div>

<span id="page-23"></span>

![](_img/p0023-03.png){width=68px}

## 3.8 Accessoires

### 3.8.1 Cartes d’extension

Le VLT® Soft Starter MCD 600 propose des cartes d’extension aux utilisateurs qui ont besoin d’entrées ou de sorties supplémentaires ou de fonctionnalités avancées. Chaque MCD 600 peut prendre en charge une carte d’extension maximum.

#### 3.8.1.1 Smart Card

La carte avancée a été conçue pour prendre en charge l’intégration des applications de pompage et fournit les entrées et sorties supplémentaires suivantes :

- 3 x entrées digitales ;

- 3 x entrées de transformateur 4-20 mA ;

- 1 x entrée RTD ;

- 1 x port USB-B ;

- un connecteur LCP à distance.

Référence : 175G0133

#### 3.8.1.2 Cartes d’extension de communication

Le VLT® Soft StarterMCD 600 prend en charge la communication réseau à l’aide de cartes d’extension de communication faciles à installer. Chaque carte de communication inclut un connecteur de LCP 601 à distance.

**Tableau 14: Cartes d’extension de bus de terrain avec références**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Carte option</strong></th><th><strong>Référence</strong></th></tr>
<tr><td>VLT® Soft Starter MCD 600 Modbus RTU</td><td>175G0127</td></tr>
<tr><td>VLT® Soft Starter MCD 600 PROFIBUS</td><td>175G0128</td></tr>
<tr><td>VLT® Soft Starter MCD 600 DeviceNet</td><td>175G0129</td></tr>
<tr><td>VLT® Soft Starter MCD 600 Modbus TCP</td><td>175G0130</td></tr>
<tr><td>VLT® Soft Starter MCD 600 EtherNet/IP</td><td>175G0131</td></tr>
<tr><td>VLT® Soft Starter MCD 600 PROFINET</td><td>175G0132</td></tr>
<tr><td>VLT® Soft Starter MCD 600 Application de pompe</td><td>175G0133</td></tr>
</table>
</div>

#### 3.8.1.3 Protection contre les défauts de terre

Le MCD 600 peut détecter un courant à la terre et se déclencher avant que l’équipement ne soit endommagé.

La protection contre les défauts de terre nécessite un transformateur de courant de 1000:1 ou 2000:1 5 VA (non fourni). La protection contre les défauts de terre est disponible en option avec des versions spécifiques des cartes d’extension Modbus RTU, Modbus TCP, Ethernet/IP et PROFINET.

### 3.8.2 LCP 601 à distance

Les démarreurs progressifs VLT® Soft Starter MCD 600 peuvent être utilisés avec un LCP à distance installé à une distance maximale de 3 mètres (9,8 pi) du démarreur progressif. Chaque carte d’extension inclut un connecteur de LCP ou une carte à connecteur de LCP dédié est disponible.

Référence de la carte d’extension du LCP 601 à distance : 175G0134.

### 3.8.3 Kit de protège-doigts

Des protège-doigts peuvent être spécifiés pour la sécurité de chacun. Ils s’adaptent aux bornes du démarreur progressif pour éviter tout contact accidentel avec les bornes sous tension. Les protège-doigts offrent une protection IP20 lorsqu’ils sont utilisés avec un câble d’un diamètre d’au moins 22 mm.

Les protège-doigts sont compatibles avec les modèles :

- Châssis de taille S2

<span id="page-24"></span>

![](_img/p0024-03.png){width=68px}

   - Référence : 175G0186

- Châssis de taille S3

   - 175G0202

### 3.8.4 Logiciel de gestion du démarreur progressif

Le VLT® Soft Starter MCD 600 dispose d’une interface flash USB installée. Le lecteur flash USB doit être formaté au format FAT32. Pour formater le lecteur flash, suivre les instructions qui s’affichent sur le PC lors de la connexion d’une clé USB standard (minimum 4 MB) à un port USB. Le VLT® Motion Control Tool MCT 10 transfère les fichiers de configuration sur la clé USB. Pour charger les fichiers de configuration sur le démarreur progressif, utiliser le LCP comme décrit au chapitre 6.7.1 Procédure d’enregistrement et de chargement.

Le VLT® Motion Control Tool MCT 10 peut aider à gérer le démarreur progressif. Contacter le fournisseur local pour de plus amples informations.

La documentation du VLT® Motion Control Tool MCT 10 peut être téléchargée su[r www.danfoss.com d](https://www.danfoss.com/en/service-and-support/downloads/dds/vlt-motion-control-tool-mct-10/)ans les sections Service et assistance/Téléchargements.

## 3.9 Contacteur principal

Un contacteur principal est recommandé pour protéger le démarreur progressif des perturbations de la tension sur le réseau pendant qu’il est à l’arrêt. Sélectionner un contacteur avec une caractéristique AC3 supérieure ou égale au FLC nominal du moteur raccordé.

Utiliser la sortie du contacteur principal (13, 14) pour contrôler le contacteur.

Pour raccorder le contacteur principal, voirl’Illustration 17 au chapitre 5.10.1 Installation avec bipasse interne.

## A V E R T I S S E M E N T

#### CHOC ÉLECTRIQUE

Lorsque le démarreur progressif est câblé avec une configuration en triangle intérieur, une partie des bobines du moteur est toujours raccordée à l’alimentation secteur (même lorsque le démarreur progressif est désactivé). Cette situation peut entraîner la mort ou des blessures graves.

- Toujours installer un contacteur principal ou un disjoncteur à déclencheur de dérivation lorsque le démarreur progressif est raccordé avec une configuration en triangle intérieur.

## 3.10 Disjoncteur

Un disjoncteur à déclencheur de dérivation peut être utilisé à la place du contacteur principal pour isoler le circuit du moteur en cas de déclenchement d’un démarreur progressif. Le mécanisme à déclencheur de dérivation doit être alimenté par le côté alimentation du disjoncteur ou par une alimentation de commande séparée.

## 3.11 Contacteur de bipasse externe

Les modèles MCD6-0590C~MCD6-1134C peuvent être installés avec un contacteur de bipasse externe. Le bipasse du démarreur progressif augmente le courant nominal maximal du démarreur progressif et permet au moteur de démarrer directement sur secteur (en direct) si le démarreur progressif est endommagé.

- Pour bipasser le démarreur progressif en cours de fonctionnement, utiliser un contacteur de bipasse externe avec une caractéristique AC1.

- Pour bipasser entièrement le démarreur progressif (pour permettre un démarrage direct sur secteur si le démarreur est endommagé), utiliser un contacteur de bipasse externe avec une caractéristique AC3.

## R E M A R Q U E

Les modèles MCD6-0160C~MCD6-0448C ne conviennent pas à une installation avec un contacteur de bipasse externe.

## 3.12 Correction du facteur de puissance

Si la correction du facteur de puissance est utilisée, utiliser un contacteur dédié pour activer les condensateurs.

Pour utiliser le VLT® Soft Starter MCD 600 afin de contrôler la correction du facteur de puissance, raccorder le contacteur de correction du facteur de puissance à un relais programmable réglé sur « Régime établi ». Lorsque le moteur atteint la pleine vitesse, le relais se ferme et la correction du facteur de puissance est activée.

<span id="page-25"></span>

![](_img/p0025-03.png){width=68px}

![](_img/p0025-04.png){width=324px}

**Illustration 6: Schéma de raccordement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Démarreur progressif<br>2 Sortie programmable (réglage = Régime établi)</td><td>3 Contacteur de correction du facteur de puissance 4 Correction du facteur de puissance</td></tr>
</table>
</div>

## A T T E N T I O N

#### DOMMAGES MATÉRIELS

Le raccordement des condensateurs de correction du facteur de puissance du côté sortie endommage le démarreur progressif.

- Toujours raccorder les condensateurs de correction du facteur de puissance du côté entrée du démarreur progressif.

- Ne pas utiliser la sortie relais du démarreur progressif pour directement activer la correction du facteur de puissance.

## 3.13 Dispositifs de protection contre les courts-circuits

Lors de la conception de schémas de protection du circuit moteur, la norme CEI 60947-4-1 relative aux démarreurs progressifs et aux contacteurs définit deux types de coordination en matière de démarreurs progressifs :

- Coordination de type 1.

- Coordination de type 2.

### 3.13.1 Coordination de type 1

Avec la coordination de type 1, en cas de court-circuit du côté sortie d’un démarreur progressif, il faut que le défaut soit éliminé sans risque de blessure pour le personnel et sans risque de détérioration des installations. Il n’est pas nécessaire que le démarreur progressif reste opérationnel après le défaut. Pour que le démarreur progressif soit à nouveau opérationnel, les pièces endommagées doivent être réparées ou remplacées.

Des fusibles HPC (tels que les fusibles Ferraz/Mersen AJT) peuvent être utilisés pour une coordination de type 1, conformément à la norme CEI 60947-4-2.

### 3.13.2 Coordination de type 2

Avec la coordination de type 2, en cas de court-circuit du côté sortie d’un démarreur progressif, il faut que le défaut soit éliminé sans risque de blessure pour le personnel et sans risque de détérioration du démarreur progressif.

La coordination de type 2 présente l’avantage de permettre au personnel autorisé, une fois le défaut résolu, de remplacer les fusibles fondus et de vérifier l’absence de soudure au niveau des contacteurs. Le démarreur progressif est alors à nouveau opérationnel. Les fusibles semi-conducteurs utilisés pour la protection du circuit de type 2 sont complémentaires aux fusibles HPC ou aux disjoncteurs à boîtier moulé qui font partie de la protection du circuit de dérivation du moteur.

## A T T E N T I O N

#### FREINAGE CC

Un réglage élevé du couple de freinage peut entraîner des courants de crête jusqu’au démarreur direct en ligne sollicité pendant l’arrêt du moteur.

- S’assurer que des fusibles de protection installés dans le circuit de dérivation du moteur sont sélectionnés de manière adéquate.

<span id="page-26"></span>

![](_img/p0026-02.png){width=68px}

### Conception du système

## A T T E N T I O N

#### PAS DE PROTECTION DU CIRCUIT DE DÉRIVATION

La protection intégrale contre les courts-circuits par semi-conducteurs n’assure pas la protection du circuit de dérivation.

- Prévoir une protection du circuit de dérivation conformément au National Electrical Code et aux réglementations locales supplémentaires.

## 3.14 Coordination CEI avec dispositifs de protection contre les courts-circuits

Ces fusibles ont été sélectionnés sur la base d’un courant de démarrage de 300 % du FLC pendant 10 s.

**Tableau 15: Modèles MCD6-0020B~MCD6-0579B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Valeur nominale [A]</strong></th><th><strong>SCR I<sup>2</sup>t (A<sup>2</sup>s)</strong></th><th><strong>Coordination de type 1, 480 V CA, fusibles Bussmann NH, 65 kA</strong></th><th><strong>Coordination de type 2, 690 V CA, Bussmann DIN 43 653, 65 kA</strong></th></tr>
<tr><td>MCD6-0020B</td><td>24</td><td>1150</td><td>40NHG000B</td><td>170M3010</td></tr>
<tr><td>MCD6-0034B</td><td>42</td><td rowspan="2">7200</td><td>63NHG000B</td><td rowspan="2">170M3013</td></tr>
<tr><td>MCD6-0042B</td><td>52</td><td>80NHG000B</td></tr>
<tr><td>MCD6-0063B</td><td>64</td><td rowspan="2">15000</td><td rowspan="2">100NHG000B</td><td rowspan="2">170M3014</td></tr>
<tr><td>MCD6-0069B</td><td>69</td></tr>
<tr><td>MCD6-0086B</td><td>105</td><td rowspan="2">80000</td><td rowspan="3">160NHG00B</td><td rowspan="2">170M3015</td></tr>
<tr><td>MCD6-0108B</td><td>115</td></tr>
<tr><td>MCD6-0129B</td><td>135</td><td>125000</td><td>170M3016</td></tr>
<tr><td>MCD6-0144B</td><td>184</td><td rowspan="4">320000</td><td rowspan="2">250NHG2B</td><td rowspan="3">170M3020</td></tr>
<tr><td>MCD6-0171B</td><td>200</td></tr>
<tr><td>MCD6-0194B</td><td>229</td><td rowspan="2">315NHG2B</td></tr>
<tr><td>MCD6-0244B</td><td>250</td><td>170M3021</td></tr>
<tr><td>MCD6-0287B</td><td>352</td><td rowspan="2">202000</td><td>355NHG2B</td><td rowspan="2">170M6009</td></tr>
<tr><td>MCD6-0323B</td><td>397</td><td>400NHG2B</td></tr>
<tr><td>MCD6-0410B</td><td>410</td><td>320000</td><td>425NHG2B</td><td>170M6010</td></tr>
<tr><td>MCD6-0527B</td><td>550</td><td rowspan="2">781000</td><td rowspan="2">630NHG3B</td><td rowspan="2">170M6012</td></tr>
<tr><td>MCD6-0579B</td><td>579</td></tr>
</table>
</div>

**Tableau 16: Modèles MCD6-0654B~MCD6-1250B/MCD6-0590C~MCD6-1134C, installation avec bipasse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Courant nominal [A]</strong></th><th><strong>SCR I<sup>2</sup>t (A<sup>2</sup>s)</strong></th><th><strong>Coordination de type 1,</strong><br><strong>500 V CA, 100 kA</strong></th><th><strong>Coordination de type 2, 690 V CA,</strong><br><strong>100 kA</strong></th></tr>
<tr><td>MCD6-0654B</td><td>835</td><td rowspan="3">2530000</td><td rowspan="2">1000NHG4G</td><td>170M6016</td></tr>
<tr><td>MCD6-0736B</td><td>940</td><td>170M6017</td></tr>
<tr><td>MCD6-0950B</td><td>1070</td><td>1200NHG4G</td><td rowspan="2">Indisponible</td></tr>
<tr><td>MCD6-1154B</td><td>1230</td><td>3920000</td><td rowspan="2">OFAA5GG1250</td></tr>
<tr><td>MCD6-1250B</td><td>1250</td><td>7220000</td><td>170M6019</td></tr>
<tr><td>MCD6-0590C</td><td>835</td><td>2530000</td><td>1000NHG4G</td><td>170M6016</td></tr>
</table>
</div>

<span id="page-27"></span>

![](_img/p0027-03.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Courant nominal [A]</strong></th><th><strong>SCR I<sup>2</sup>t (A<sup>2</sup>s)</strong></th><th><strong>Coordination de type 1,</strong><br><strong>500 V CA, 100 kA</strong></th><th><strong>Coordination de type 2, 690 V CA,</strong><br><strong>100 kA</strong></th></tr>
<tr><td>MCD6-0667C</td><td>940</td><td rowspan="2"></td><td></td><td>170M6017</td></tr>
<tr><td>MCD6-0839C</td><td>1210</td><td>OFAA5GG1250</td><td rowspan="2">Indisponible</td></tr>
<tr><td>MCD6-0979C</td><td>1430</td><td>3920000</td><td rowspan="2">OFAA5GG1600</td></tr>
<tr><td>MCD6-1134C</td><td>1620</td><td>7220000</td><td>170M6021 (à 500 V CA)</td></tr>
</table>
</div>

**Tableau 17: Modèles MCD6-0160C~MCD6-1134C, raccordement continu**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Courant nominal [A]</strong></th><th><strong>SCR I<sup>2</sup>t (A<sup>2</sup>s)</strong></th><th><strong>Coordination de type 1, 500 V CA, 100 kA</strong></th><th><strong>Coordination de type 2, 690 V CA, 100 kA</strong></th></tr>
<tr><td>MCD6-0654B</td><td>190</td><td rowspan="2">320000</td><td>250NHG2B</td><td>170M3020</td></tr>
<tr><td>MCD6-0736B</td><td>260</td><td>315NHG2B</td><td>170M3021</td></tr>
<tr><td>MCD6-0950B</td><td>350</td><td>202000</td><td>355NHG2B</td><td>170M6009</td></tr>
<tr><td>MCD6-1154B</td><td>475</td><td>320000</td><td>425NHG2B</td><td>170M6010</td></tr>
<tr><td>MCD6-1250B</td><td>565</td><td>781000</td><td>630NHG3B</td><td>170M6011</td></tr>
<tr><td>MCD6-0590C</td><td>735</td><td rowspan="3">2530000</td><td rowspan="2">1000NHG4G</td><td rowspan="2">170M6016</td></tr>
<tr><td>MCD6-0667C</td><td>830</td></tr>
<tr><td>MCD6-0839C</td><td>1025</td><td>1200NHG4G</td><td>170M6017</td></tr>
<tr><td>MCD6-0979C</td><td>1170</td><td>3920000</td><td rowspan="2">OFAA5GG1250</td><td>Indisponible</td></tr>
<tr><td>MCD6-1134C</td><td>1220</td><td>7220000</td><td>170M6019</td></tr>
</table>
</div>

## 3.15 Coordination UL avec dispositifs de protection contre les courts-circuits

### 3.15.1 Défaut de court-circuit standard

#### 3.15.1.1 Modèles MCD6-0020B~MCD6-0579B

Convient pour une utilisation dans un circuit limité au niveau indiqué d’ampères symétriques (RMS), 600 V CA maximum. Ces valeurs nominales sont basées sur un courant de démarrage de 300 % du FLC pendant 10 s.

**Tableau 18: Calibre de fusible maximal [A] – Courant de court-circuit de défaut standard**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Modèle</strong></th><th><strong>Valeur nominale [A]</strong></th><th><strong>Courant de court-circuit à 3 cycles à 600 V CA<sup>(1)</sup></strong></th></tr>
<tr><td>MCD6-0020B</td><td>24</td><td rowspan="2">5 kA</td></tr>
<tr><td>MCD6-0034B</td><td>42</td></tr>
<tr><td>MCD6-0042B</td><td>52</td><td rowspan="6">10 kA</td></tr>
<tr><td>MCD6-0063B</td><td>64</td></tr>
<tr><td>MCD6-0069B</td><td>69</td></tr>
<tr><td>MCD6-0086B</td><td>105</td></tr>
<tr><td>MCD6-0108B</td><td>120</td></tr>
<tr><td>MCD6-0129B</td><td>135</td></tr>
</table>
</div>

<span id="page-28"></span>

![](_img/p0028-01.png){width=68px}

### Manuel d’utilisation

### Conception du système

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Modèle</strong></th><th><strong>Valeur nominale [A]</strong></th><th><strong>Courant de court-circuit à 3 cycles à 600 V CA<sup>(1)</sup></strong></th></tr>
<tr><td>MCD6-0144B</td><td>184</td><td rowspan="6">18 kA</td></tr>
<tr><td>MCD6-0171B</td><td>225</td></tr>
<tr><td>MCD6-0194B</td><td>229</td></tr>
<tr><td>MCD6-0244B</td><td>250</td></tr>
<tr><td>MCD6-0287B</td><td>352</td></tr>
<tr><td>MCD6-0323B</td><td>397</td></tr>
<tr><td>MCD6-0410B</td><td>410</td><td rowspan="3">30 kA</td></tr>
<tr><td>MCD6-0527B</td><td>550</td></tr>
<tr><td>MCD6-0579B</td><td>580</td></tr>
</table>
</div>

> **1** Convient pour une utilisation dans un circuit avec indication du courant potentiel, lorsque le circuit est protégé par un des fusibles ou disjoncteurs répertoriés et dimensionnés conformément aux normes du NEC.

#### 3.15.1.2 Modèles MCD6-0654B~MCD6-1250B et MCD6-0590C~MCD6-1134C

Convient à une utilisation sur un circuit pouvant délivrer le courant de défaut indiqué, lorsqu’il est protégé par le disjoncteur spécifié ou par un fusible de classe L dimensionné conformément aux normes du NEC.

Ces valeurs nominales sont basées sur un courant de démarrage de 300 % du FLC pendant 10 s pour les modèles MCD6-0654B~MCD6-1250B et un courant de démarrage de 300 % à 50 % de service pour les modèles MCD6-0590C~MCD6-1134C.

**Tableau 19: Calibre de fusible maximal [A] – Courant de court-circuit de défaut standard**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Modèle</strong></th><th rowspan="2"><strong>Valeur nominale [A]</strong></th><th colspan="2"><strong>À 480 V CA/600 V CA</strong></th><th><strong>À 480 V CA</strong></th></tr>
<tr><td><strong>Courant nominal de défaut [kA]</strong></td><td><strong>Calibre de fusible [A]</strong></td><td><strong>Disjoncteur [A]</strong></td></tr>
<tr><td>MCD6-0654B</td><td>835</td><td rowspan="3">42</td><td rowspan="3">1350</td><td rowspan="3">1200</td></tr>
<tr><td>MCD6-0736B</td><td>940</td></tr>
<tr><td>MCD6-0950B</td><td>1070</td></tr>
<tr><td>MCD6-1154B</td><td>1230</td><td rowspan="2">85</td><td rowspan="2">2500</td><td rowspan="2">1200</td></tr>
<tr><td>MCD6-1250B</td><td>1250</td></tr>
<tr><td>MCD6-0590C</td><td>735</td><td rowspan="3">42</td><td rowspan="3">1350</td><td rowspan="3">1200</td></tr>
<tr><td>MCD6-0667C</td><td>830</td></tr>
<tr><td>MCD6-0839C</td><td>1025</td></tr>
<tr><td>MCD6-0979C</td><td>1170</td><td rowspan="2">85</td><td rowspan="2">2500</td><td rowspan="2">1200</td></tr>
<tr><td>MCD6-1134C</td><td>1220</td></tr>
</table>
</div>

### 3.15.2 Courants nominaux de court-circuit de défaut élevé

Convient à une utilisation sur un circuit pouvant délivrer le courant de défaut indiqué, lorsqu’il est protégé par le disjoncteur spécifié ou par un fusible de classe L dimensionné conformément aux normes du NEC.

Ces valeurs nominales sont basées sur un courant de démarrage de 300 % du FLC pendant 10 s.

- Les disjoncteurs dont les codes de modèle commencent par HFD/HJD/HKD/HLD proviennent d’Eaton.

- Les disjoncteurs dont les codes de modèle commencent par SELA/SFLA/SGLA proviennent de GE.

- Les disjoncteurs dont les codes de modèle commencent par UTS proviennent de LS Electric.

<span id="page-29"></span>

![](_img/p0029-02.png){width=68px}

### Conception du système

## R E M A R Q U E

Les modèles MCD6-0160C~MCD6-0448C ne sont pas répertoriés UL.

**Tableau 20: Calibre de fusible maximal [A] – Courant de court-circuit de défaut élevé**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Modèle</strong></th><th rowspan="2"><strong>Valeur nomi-nale [A]</strong></th><th colspan="4"><strong>À 480 V CA</strong></th></tr>
<tr><td><strong>Courant nom-inal de défaut [kA]</strong></td><td><strong>Calibre de fusible [A]</strong></td><td><strong>Classe de fusible</strong></td><td><strong>Valeur nominale du disjoncteur [A]</strong></td></tr>
<tr><td>MCD6-0020B</td><td>24</td><td rowspan="11">65</td><td>30</td><td rowspan="5">Tous (J, T, K-1, RK1, RK5)</td><td>HFD3030 (30)<br>SELA36AT0060 (60) UTS150H-xxU-040 (40)</td></tr>
<tr><td>MCD6-0034B</td><td>42</td><td>50</td><td>HFD3050 (50)<br>SELA36AT0060 (60) UTS150H-xxU-050 (50)</td></tr>
<tr><td>MCD6-0042B</td><td>52</td><td>60</td><td>HFD3060 (60)<br>SELA36AT0060 (60) UTS150H-xxU-060 (60)</td></tr>
<tr><td>MCD6-0063B</td><td>64</td><td>80</td><td>HFD3100 (100)<br>SELA36AT0150 (150) UTS150H-xxU-100 (100 A)</td></tr>
<tr><td>MCD6-0069B</td><td>69</td><td>80</td><td>HFD3100 (100)<br>SELA36AT0150 (150) UTS150H-xxU-100 (100)</td></tr>
<tr><td>MCD6-0086B</td><td>105</td><td>125</td><td rowspan="3">J, T, K-1, RK1</td><td>HFD3125 (125)<br>SELA36AT0150 (150) UTS150H-xxU-125 (125)</td></tr>
<tr><td>MCD6-0108B</td><td>115</td><td>125</td><td>HFD3125 (125)<br>SELA36AT0150 (150) UTS150H-xxU-125 (125)</td></tr>
<tr><td>MCD6-0129B</td><td>135</td><td>150</td><td>HFD3150 (150)<br>SELA36AT0150 (150) UTS150H-xxU-150 (150)</td></tr>
<tr><td>MCD6-0144B</td><td>184</td><td>200</td><td rowspan="3">J, T</td><td>HJD3250 (250)<br>SFLA36AT0250 (250) UTS250H-xxU-250 (250)</td></tr>
<tr><td>MCD6-0171B</td><td>225</td><td>225</td><td>HJD3250 (250)<br>SFLA36AT0250 (250) UTS250H-xxU-250 (250)</td></tr>
<tr><td>MCD6-0194B</td><td>229</td><td>250</td><td>HJD3250 (250)<br>SFLA36AT0250 (250) UTS250H-xxU-250 (250)</td></tr>
</table>
</div>

<span id="page-30"></span>

![](_img/p0030-01.png){width=68px}

### Manuel d’utilisation

### Conception du système

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Modèle</strong></th><th rowspan="2"><strong>Valeur nomi-nale [A]</strong></th><th colspan="4"><strong>À 480 V CA</strong></th></tr>
<tr><td><strong>Courant nom-inal de défaut [kA]</strong></td><td><strong>Calibre de fusible [A]</strong></td><td><strong>Classe de fusible</strong></td><td><strong>Valeur nominale du disjoncteur [A]</strong></td></tr>
<tr><td>MCD6-0244B</td><td>250</td><td rowspan="6"></td><td>300</td><td></td><td>HKD3300 (300)<br>SFLA36AT0400 (400) UTS400H-xxU-300 (300)</td></tr>
<tr><td>MCD6-0287</td><td>352</td><td>400</td><td rowspan="5">Tous (J, T, K-1, RK1, RK5)</td><td>HLD3400 (400)<br>SFLA36AT0600 (600) UTS400H-xxU-400 (400)</td></tr>
<tr><td>MCD6-0323B</td><td>397</td><td>450</td><td>HLD3400 (400)<br>SFLA36AT0600 (600) UTS400H-xxU-400 (400)</td></tr>
<tr><td>MCD6-0410B</td><td>410</td><td>450</td><td>HLD3600 (600)<br>SFLA36AT0600 (600) UTS600H-xxU-600 (600)</td></tr>
<tr><td>MCD6-0527B</td><td>550</td><td>600</td><td>HLD3600 (600)<br>SFLA36AT0600 (600) UTS800H-xxU-800 (800)</td></tr>
<tr><td>MCD6-0579B</td><td>580</td><td>600</td><td>HLD3600 (600)<br>SGLA36AT0600 (600) UTS800H-NGO-800 (800)</td></tr>
</table>
</div>

<span id="page-31"></span>

![](_img/p0031-03.png){width=68px}
