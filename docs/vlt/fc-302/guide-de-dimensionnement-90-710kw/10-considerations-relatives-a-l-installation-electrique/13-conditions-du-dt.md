# 10.13 Conditions dU/dt

**AVIS!**

**Pour éviter le vieillissement prématuré des moteurs non prévus pour l'exploitation d'un variateur, par exemple les moteurs sans papier d'isolation de phase ou autre renforcement d'isolation, Danfoss recommande vivement de placer un filtre dU/dt ou un filtre sinus à la sortie du variateur. Pour plus d'informations sur les filtres dU/dt et sinus, se reporter au manuel de configuration des filtres de sortie.**

<span id="page-166"></span>

## 10.13.1 Résultats des essais dU/dt pour D1h-D8h

### Résultats des essais pour 380-500 V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">90–132 (125–200)</td><td>30 (98)</td><td>500</td><td>0,26</td><td>1180</td><td>2109</td></tr>
<tr><td>150 (492)</td><td>500</td><td>0,21</td><td>1423</td><td>3087</td></tr>
<tr><td>300 (984)</td><td>500</td><td>0,56</td><td>1557</td><td>1032</td></tr>
<tr><td rowspan="3">160–250 (250–350)</td><td>30 (98)</td><td>500</td><td>0,63</td><td>1116</td><td>843</td></tr>
<tr><td>150 (492)</td><td>500</td><td>0,80</td><td>1028</td><td>653</td></tr>
<tr><td>300 (984)</td><td>500</td><td>0,71</td><td>835</td><td>651</td></tr>
</table>
</div>

**Tableau 10.25 Résultats des essais dU/dt NEMA pour D1h-D8h avec câbles non blindés et sans filtre de sortie, 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">90–132 (125–200)</td><td>30 (98)</td><td>500</td><td>0,71</td><td>1180</td><td>1339</td></tr>
<tr><td>150 (492)</td><td>500</td><td>0,76</td><td>1423</td><td>1497</td></tr>
<tr><td>300 (984)</td><td>500</td><td>0,91</td><td>1557</td><td>1370</td></tr>
<tr><td rowspan="3">160–250 (250–350)</td><td>30 (98)</td><td>500</td><td>1,10</td><td>1116</td><td>815</td></tr>
<tr><td>150 (492)</td><td>500</td><td>2,53</td><td>1028</td><td>321</td></tr>
<tr><td>300 (984)</td><td>500</td><td>1,29</td><td>835</td><td>517</td></tr>
</table>
</div>

**Tableau 10.26 Résultats des essais dU/dt CEI pour D1h-D8h avec câbles non blindés et sans filtre de sortie, 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">90–132 (125–200)</td><td>30 (98)</td><td>500</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>500</td><td>0,28</td><td>1418</td><td>2105</td></tr>
<tr><td>300 (984)</td><td>500</td><td>0,21</td><td>1530</td><td>2450</td></tr>
<tr><td rowspan="3">160–250 (250–350)</td><td>30 (98)</td><td>500</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>500</td><td>0,23</td><td>1261</td><td>2465</td></tr>
<tr><td>300 (984)</td><td>500</td><td>0,96</td><td>1278</td><td>597</td></tr>
</table>
</div>

**Tableau 10.27 Résultats des essais dU/dt NEMA pour D1h-D8h avec câbles blindés et sans filtre de sortie, 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">90–132 (125–200)</td><td>30 (98)</td><td>500</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>500</td><td>0,66</td><td>1418</td><td>1725</td></tr>
<tr><td>300 (984)</td><td>500</td><td>0,96</td><td>1530</td><td>1277</td></tr>
<tr><td rowspan="3">160–250 (250–350)</td><td>30 (98)</td><td>500</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>500</td><td>0,56</td><td>1261</td><td>1820</td></tr>
<tr><td>300 (984)</td><td>500</td><td>0,78</td><td>1278</td><td>1295</td></tr>
</table>
</div>

**Tableau 10.28 Résultats des essais dU/dt CEI pour D1h-D8h avec câbles blindés et sans filtre de sortie, 380-500 V**

<span id="page-167"></span>

### Résultats des essais pour 525-690 V

NEMA ne fournit pas les résultats dU/dt pour 690 V.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">55–132 (60–150)</td><td>30 (98)</td><td>690</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>690</td><td>1,11</td><td>2135</td><td>1535</td></tr>
<tr><td>300 (984)</td><td>690</td><td>1,28</td><td>2304</td><td>1433</td></tr>
<tr><td rowspan="3">160–315 (200–350)</td><td>30 (98)</td><td>690</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>690</td><td>0,42</td><td>996</td><td>1885</td></tr>
<tr><td>300 (984)</td><td>690</td><td>1,38</td><td>2163</td><td>1253</td></tr>
</table>
</div>

**Tableau 10.29 Résultats des essais dU/dt CEI pour D1h-D8h avec câbles non blindés et sans filtre de sortie, 525-690 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">55–132 (60–150)</td><td>30 (98)</td><td>690</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>690</td><td>1,03</td><td>2045</td><td>1590</td></tr>
<tr><td>300 (984)</td><td>690</td><td>1,41</td><td>2132</td><td>1217</td></tr>
<tr><td rowspan="3">160–315 (200–350)</td><td>30 (98)</td><td>690</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>690</td><td>1,00</td><td>2022</td><td>1617</td></tr>
<tr><td>300 (984)</td><td>690</td><td>1,15</td><td>2097</td><td>1459</td></tr>
</table>
</div>

**Tableau 10.30 Résultats des essais dU/dt CEI pour D1h-D8h avec câbles blindés et sans filtre de sortie, 525-690 V**

## 10.13.2 Résultats des essais dU/dt pour E1h-E4h

### Résultats des essais pour 380-500 V

**10 10**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="4">315–400 (450–550)</td><td>5 (16)</td><td>460</td><td>0,23</td><td>1038</td><td>2372</td></tr>
<tr><td>30 (98)</td><td>460</td><td>0,72</td><td>1061</td><td>644</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,46</td><td>1142</td><td>1160</td></tr>
<tr><td>300 (984)</td><td>460</td><td>1,84</td><td>1244</td><td>283</td></tr>
<tr><td rowspan="4">450–500 (600–650)</td><td>5 (16)</td><td>460</td><td>0,42</td><td>1042</td><td>1295</td></tr>
<tr><td>30 (98)</td><td>460</td><td>0,57</td><td>1200</td><td>820</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,63</td><td>1110</td><td>844</td></tr>
<tr><td>300 (984)</td><td>460</td><td>2,21</td><td>1175</td><td>239</td></tr>
</table>
</div>

**Tableau 10.31 Résultats des essais dU/dt NEMA pour E1h-E4h avec câbles non blindés et sans filtre de sortie, 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="4">315–400 (450–550)</td><td>5 (16)</td><td>460</td><td>0,33</td><td>1038</td><td>2556</td></tr>
<tr><td>30 (98)</td><td>460</td><td>1,27</td><td>1061</td><td>668</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,84</td><td>1142</td><td>1094</td></tr>
<tr><td>300 (984)</td><td>460</td><td>2,25</td><td>1244</td><td>443</td></tr>
<tr><td rowspan="4">450–500 (600–650)</td><td>5 (16)</td><td>460</td><td>0,53</td><td>1042</td><td>1569</td></tr>
<tr><td>30 (98)</td><td>460</td><td>1,22</td><td>1200</td><td>1436</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,90</td><td>1110</td><td>993</td></tr>
<tr><td>300 (984)</td><td>460</td><td>2,29</td><td>1175</td><td>411</td></tr>
</table>
</div>

**Tableau 10.32 Résultats des essais dU/dt CEI pour E1h-E4h avec câbles non blindés et sans filtre de sortie, 380-500 V**

<span id="page-168"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">315–400 (450–550)</td><td>5 (16)</td><td>460</td><td>0,17</td><td>1017</td><td>3176</td></tr>
<tr><td>30 (98)</td><td>460</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,41</td><td>1268</td><td>1311</td></tr>
<tr><td rowspan="3">450–500 (600–650)</td><td>5 (16)</td><td>460</td><td>0,17</td><td>1042</td><td>3126</td></tr>
<tr><td>30 (98)</td><td>460</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,22</td><td>1233</td><td>2356</td></tr>
</table>
</div>

**Tableau 10.33 Résultats des essais dU/dt NEMA pour E1h-E4h avec câbles blindés et sans filtre de sortie, 380-500 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">315–400 (450–550)</td><td>5 (16)</td><td>460</td><td>0,26</td><td>1017</td><td>3128</td></tr>
<tr><td>30 (98)</td><td>460</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,70</td><td>1268</td><td>1448</td></tr>
<tr><td rowspan="3">450–500 (600–650)</td><td>5 (16)</td><td>460</td><td>0,27</td><td>1042</td><td>3132</td></tr>
<tr><td>30 (98)</td><td>460</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>150 (492)</td><td>460</td><td>0,52</td><td>1233</td><td>1897</td></tr>
</table>
</div>

**Tableau 10.34 Résultats des essais dU/dt CEI pour E1h-E4h avec câbles blindés et sans filtre de sortie, 380-500 V**

Les graphiques suivants (Illustration 10.17-Illustration 10.20) montrent le taux caractéristique de montées et de pics de tension aux bornes du moteur pour les câbles blindés et non blindés dans différentes configurations.

Ces valeurs sont conformes au fonctionnement en état stable et à la plage de tension d'entrée RMS du variateur Vline. Lorsque le variateur fonctionne en mode de freinage, la tension intermédiaire du circuit intermédiaire augmente de 20 %. Cet effet est similaire à une augmentation de la tension secteur de 20 %. Tenir compte de cette augmentation de la tension lors de l'analyse de l'isolation du moteur pour les applications de freinage.

![](../_img/p0168-09.png){width=642px}

|1|Câble non blindé sans filtre|
|---|---|
|2|Câble blindé sans filtre|
|3|Câble non blindé avec filtre dU/dt|
|4|Câble blindé avec filtre dU/dt|

**Illustration 10.17 dU/dt aux bornes du moteur pour les boîtiers E1h/E3h, 380-500 V**

|1|Câble non blindé avec filtre dU/dt|
|---|---|
|2|Câble blindé avec filtre dU/dt|
|3|Câble blindé sans filtre|
|4|Câble non blindé sans filtre|

<span id="page-169"></span>

![](../_img/p0169-02.png){width=649px}

**Illustration 10.20 Pics de tension aux bornes du moteur pour les boîtiers E2h/E4h, 380-500 V**

### Résultats des essais pour 525-690 V

NEMA ne fournit pas les résultats dU/dt pour 690 V.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="2">355–560 (400–600)</td><td>30 (98)</td><td>690</td><td>0,37</td><td>1625</td><td>3494</td></tr>
<tr><td>50 (164)</td><td>690</td><td>0,86</td><td>2030</td><td>1895</td></tr>
<tr><td rowspan="3">630–710 (650–750)</td><td>5 (16)</td><td>690</td><td>0,25</td><td>1212</td><td>3850</td></tr>
<tr><td>20 (65)</td><td>690</td><td>0,33</td><td>1525</td><td>3712</td></tr>
<tr><td>50 (164)</td><td>690</td><td>0,82</td><td>2040</td><td>1996</td></tr>
</table>
</div>

**Tableau 10.35 Résultats des essais dU/dt CEI pour E1h-E4h avec câbles non blindés et sans filtre de sortie, 525-690 V**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Puissance [kW (HP)]</strong></th><th><strong>Câble [m (pi)]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>µ<strong>s]</strong></th><th><strong>Pic de tension [V]</strong></th><th><strong>dU/dt [V/</strong>µ<strong>s]</strong></th></tr>
<tr><td rowspan="3">355–560 (400–600)</td><td>5 (16)</td><td>690</td><td>0,23</td><td>1450</td><td>5217</td></tr>
<tr><td>48 (157)</td><td>690</td><td>0,38</td><td>1637</td><td>3400</td></tr>
<tr><td>150 (492)</td><td>690</td><td>0,94</td><td>1762</td><td>1502</td></tr>
<tr><td rowspan="3">630–710 (650–750)</td><td>5 (16)</td><td>690</td><td>0,26</td><td>1262</td><td>3894</td></tr>
<tr><td>48 (157)</td><td>690</td><td>0,46</td><td>1625</td><td>2826</td></tr>
<tr><td>150 (492)</td><td>690</td><td>0,94</td><td>1710</td><td>1455</td></tr>
</table>
</div>

**Tableau 10.36 Résultats des essais dU/dt CEI pour E1h-E4h avec câbles blindés et sans filtre de sortie, 525-690 V**

Les graphiques ci-dessus (Illustration 10.21-Illustration 10.24) montrent le taux caractéristique de montées et de pics de tension aux bornes du moteur pour les câbles blindés et non blindés dans différentes configurations.

Ces valeurs sont conformes au fonctionnement en état stable et à la plage de tension d'entrée RMS du variateur Vline. Lorsque le variateur fonctionne en mode de freinage, la tension intermédiaire du circuit intermédiaire augmente de 20 %.

<span id="page-170"></span>

Cet effet est similaire à une augmentation de la tension secteur de 20 %. Tenir compte de cette augmentation de la tension lors de l'analyse de l'isolation du moteur pour les applications de freinage.

![](../_img/p0170-04.png){width=649px}

*Illustration 10.21 dU/dt aux bornes du moteur pour les Illustration 10.23 Pics de tension aux bornes du moteur pour*

<span id="page-171"></span>
