# 8.6 Refroidissement et perte de puissance

## 8.6.1 Perte de puissance

Le variateur de fréquence dissipe la chaleur due à une perte de puissance lors de la mise sous tension et du fonctionnement. Les principales sources de dissipation de chaleur sont :

- Radiateur (refroidissement des IGBT et des thyristors)

- Bobine d’induction du bus CC

- Condensateurs du bus CC

- Barres bus (applicables aux modèles Fx09-Fx12)

Les variateurs de fréquence peuvent être montés côte à côte, et un ventilateur à vitesse variable est utilisé pour le refroidissement pulsé.

Les pertes de puissance du variateur de fréquence sont répertoriées au <u>Tableau 43. Les données de perte de puissance à d’autres points</u> de fonctionnement conformément à la norme CEI 61800-9-2 sont disponibles dans MyDrive® ecoSmart™.

**Tableau 43: Perte de puissance par unité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="2"><strong>Surcharge faible</strong></th><th colspan="2"><strong>Surcharge élevée</strong></th><th colspan="2"><strong>Surcharge élevée avec usage inten-sif</strong></th></tr>
<tr><td><strong>Ptyp</strong>(2)(2) <strong>[W]</strong></td><td><strong>Pmax</strong>(3)(3) <strong>[W]</strong></td><td><strong>Ptyp</strong>(2) <strong>[W]</strong></td><td><strong>Pmax</strong>(3) <strong>[W]</strong></td><td><strong>Ptyp</strong>(2) <strong>[W]</strong></td><td><strong>Pmax</strong>(3) <strong>[W]</strong></td></tr>
<tr><td>05-01A3</td><td>26</td><td>31</td><td>26</td><td>31</td><td>24</td><td>27</td></tr>
<tr><td>05-01A8</td><td>29</td><td>36</td><td>29</td><td>36</td><td>26</td><td>31</td></tr>
<tr><td>05-02A4</td><td>31</td><td>44</td><td>31</td><td>44</td><td>29</td><td>36</td></tr>
<tr><td>05-03A0</td><td>35</td><td>52</td><td>35</td><td>52</td><td>32</td><td>45</td></tr>
<tr><td>05-04A0</td><td>40</td><td>67</td><td>40</td><td>67</td><td>37</td><td>58</td></tr>
<tr><td>05-05A6</td><td>50</td><td>83</td><td>50</td><td>83</td><td>43</td><td>66</td></tr>
<tr><td>05-07A2</td><td>59</td><td>105</td><td>59</td><td>105</td><td>49</td><td>82</td></tr>
<tr><td>05-09A2</td><td>69</td><td>126</td><td>69</td><td>126</td><td>63</td><td>109</td></tr>
<tr><td>05-12A5</td><td>76</td><td>175</td><td>76</td><td>175</td><td>71</td><td>130</td></tr>
<tr><td>05-16A0</td><td>92</td><td>221</td><td>92</td><td>221</td><td>77</td><td>171</td></tr>
</table>
</div>

<span id="page-74"></span>

**Tableau 43: Perte de puissance par unité - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Code produit</strong><sup>(1)(1)</sup></th><th colspan="2"><strong>Surcharge faible</strong></th><th colspan="2"><strong>Surcharge élevée</strong></th><th colspan="2"><strong>Surcharge élevée avec usage inten-sif</strong></th></tr>
<tr><td><strong>Ptyp</strong>(2)(2) <strong>[W]</strong></td><td><strong>Pmax</strong>(3)(3) <strong>[W]</strong></td><td><strong>Ptyp</strong>(2) <strong>[W]</strong></td><td><strong>Pmax</strong>(3) <strong>[W]</strong></td><td><strong>Ptyp</strong>(2) <strong>[W]</strong></td><td><strong>Pmax</strong>(3) <strong>[W]</strong></td></tr>
<tr><td>05-24A0</td><td>128</td><td>315</td><td>128</td><td>315</td><td>95</td><td>207</td></tr>
<tr><td>05-31A0</td><td>162</td><td>397</td><td>162</td><td>397</td><td>133</td><td>305</td></tr>
<tr><td>05-38A0</td><td>197</td><td>484</td><td>197</td><td>484</td><td>169</td><td>391</td></tr>
<tr><td>05-43A0</td><td>220</td><td>541</td><td>220</td><td>541</td><td>195</td><td>462</td></tr>
<tr><td>05-61A0</td><td>269</td><td>650</td><td>269</td><td>650</td><td>207</td><td>460</td></tr>
<tr><td>05-73A0</td><td>320</td><td>817</td><td>320</td><td>817</td><td>269</td><td>647</td></tr>
<tr><td>05-90A0</td><td>406</td><td>992</td><td>406</td><td>992</td><td>344</td><td>766</td></tr>
<tr><td>05-106A</td><td>461</td><td>1204</td><td>461</td><td>1204</td><td>395</td><td>977</td></tr>
<tr><td>05-147A</td><td>659</td><td>1682</td><td>659</td><td>1682</td><td>499</td><td>1155</td></tr>
<tr><td>05-170A</td><td>708</td><td>1845</td><td>708</td><td>1845</td><td>620</td><td>1546</td></tr>
<tr><td>05-206A</td><td>976</td><td>2316</td><td>827</td><td>1867</td><td>738</td><td>1604</td></tr>
<tr><td>05-245A</td><td>1114</td><td>2651</td><td>955</td><td>2172</td><td>817</td><td>1771</td></tr>
<tr><td>05-302A</td><td>1369</td><td>3438</td><td>1118</td><td>2658</td><td>959</td><td>2180</td></tr>
<tr><td>05-385A</td><td>1648</td><td>4053</td><td>1357</td><td>3041</td><td>1139</td><td>2434</td></tr>
<tr><td>05-395A</td><td>1764</td><td>4061</td><td>1445</td><td>3029</td><td>1233</td><td>2468</td></tr>
<tr><td>05-480A</td><td>2117</td><td>5123</td><td>1732</td><td>3969</td><td>1453</td><td>3052</td></tr>
<tr><td>05-588A</td><td>2570</td><td>6348</td><td>2111</td><td>4975</td><td>1733</td><td>3889</td></tr>
<tr><td>05-658A</td><td>3235</td><td>7576</td><td>2940</td><td>6698</td><td>2500</td><td>5433</td></tr>
<tr><td>05-736A</td><td>3578</td><td>8553</td><td>3242</td><td>7539</td><td>2948</td><td>6676</td></tr>
<tr><td>05-799A</td><td>3854</td><td>9339</td><td>3400</td><td>7962</td><td>3242</td><td>7495</td></tr>
<tr><td>05-893A</td><td>4438</td><td>10547</td><td>4045</td><td>9321</td><td>3788</td><td>8538</td></tr>
<tr><td>05-1 000</td><td>4869</td><td>11823</td><td>4357</td><td>10207</td><td>4022</td><td>9179</td></tr>
<tr><td>05-1 120</td><td>5152</td><td>13354</td><td>4622</td><td>11638</td><td>4164</td><td>10197</td></tr>
<tr><td>05-1 260</td><td>5772</td><td>15402</td><td>5042</td><td>12981</td><td>4602</td><td>11564</td></tr>
</table>
</div>

_1) Le code produit se compose du code de tension réseau et du code de courant nominal du code du modèle. Pour plus d’informations, voir 12.2.1 Vue d’ensemble._

_2) Perte de puissance absolue à 50 % de la fréquence de sortie nominale et 50 % du couple nominal_

_3) Perte de puissance absolue à 100 % de la fréquence de sortie nominale et 100 % du couple nominal_

## 8.6.2 Débit d’air et niveaux sonores

Pour assurer un refroidissement correct du variateur, un débit d’air correct est nécessaire. Les valeurs indiquent le débit maximal à pleine vitesse du ventilateur pour chaque châssis.

Pendant le fonctionnement, le variateur émet du bruit. Le niveau de pression acoustique dépend de la taille du variateur, de la charge réelle et des conditions environnantes. La principale source de bruit est le ventilateur de refroidissement du variateur. Pour les châssis Fx09-Fx12, les données de débit d’air sont indiquées à la fois pour le ventilateur du radiateur et pour le ventilateur supérieur ou de porte. Le ventilateur du radiateur est le ventilateur principal fournissant un débit d’air sur le radiateur, et le ventilateur supérieur ou de porte fournit un débit d’air supplémentaire dans l’électronique de commande.

<span id="page-75"></span>

Respecter les réglementations locales relatives à l’environnement de travail et à la protection du personnel en ce qui concerne les niveaux de bruit acoustique.

**Tableau 44: Débit d’air et niveaux sonores pour châssis IP20/UL type ouvert (FA02-FA12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Châssis</strong></th><th colspan="2"><strong>Débit d’air (m<sup>3</sup>/h [cfm])</strong></th><th colspan="3"><strong>Niveau sonore dB(A)</strong></th></tr>
<tr><td><strong>Ventilateur du radiateur</strong></td><td><strong>Ventilateur supérieur/de porte</strong></td><td><strong>Vitesse du ventila-teur à 40 %</strong></td><td><strong>Vitesse du ventila-teur à 80 %</strong></td><td><strong>Vitesse du ventila-teur à 100 %</strong></td></tr>
<tr><td>FA02</td><td>50 (29)</td><td>–</td><td>41</td><td>49</td><td>52</td></tr>
<tr><td>FA03</td><td>100 (59)</td><td>–</td><td>35</td><td>50</td><td>56</td></tr>
<tr><td>FA04</td><td>165 (97)</td><td>–</td><td>40</td><td>55</td><td>59</td></tr>
<tr><td>FA05</td><td>280 (165)</td><td>–</td><td>46</td><td>61</td><td>65</td></tr>
<tr><td>FA06</td><td>280 (165)</td><td>–</td><td>46</td><td>57</td><td>62</td></tr>
<tr><td>FA07</td><td>280 (165)</td><td>–</td><td>50</td><td>64</td><td>71</td></tr>
<tr><td>FA08</td><td>370 (218)</td><td>–</td><td>54</td><td>65</td><td>71</td></tr>
<tr><td>FA09</td><td>638 (375)</td><td>150 (88)</td><td>63</td><td>75</td><td>78</td></tr>
<tr><td>FA10</td><td>638 (375)</td><td>150 (88)</td><td>57</td><td>72</td><td>79</td></tr>
<tr><td>FA11</td><td>994 (585)</td><td>660 (390)</td><td>61</td><td>71</td><td>76</td></tr>
<tr><td>FA12</td><td>1 206 (710)</td><td>660 (390)</td><td>62</td><td>74</td><td>78</td></tr>
</table>
</div>

**Tableau 45: Débit d’air et niveaux sonores pour châssis IP21/type 1 (FK06-FK12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Châssis</strong></th><th colspan="2"><strong>Débit d’air (m<sup>3</sup>/h [cfm])</strong></th><th colspan="3"><strong>Niveau sonore dB(A)</strong></th></tr>
<tr><td><strong>Ventilateur du radiateur</strong></td><td><strong>Ventilateur supérieur/de porte</strong></td><td><strong>Vitesse du ventila-teur à 40 %</strong></td><td><strong>Vitesse du ventila-teur à 80 %</strong></td><td><strong>Vitesse du ventila-teur à 100 %</strong></td></tr>
<tr><td>FK06</td><td>280 (165)</td><td>–</td><td>46</td><td>57</td><td>62</td></tr>
<tr><td>FK07</td><td>280 (165)</td><td>–</td><td>50</td><td>64</td><td>71</td></tr>
<tr><td>FK08</td><td>370 (218)</td><td>–</td><td>54</td><td>65</td><td>71</td></tr>
<tr><td>FK09</td><td>638 (375)</td><td>144 (85)</td><td>57</td><td>73</td><td>77</td></tr>
<tr><td>FK10</td><td>638 (375)</td><td>204 (120)</td><td>57</td><td>72</td><td>79</td></tr>
<tr><td>FK11</td><td>994 (585)</td><td>595 (350)</td><td>63</td><td>73</td><td>79</td></tr>
<tr><td>FK12</td><td>1 206 (710)</td><td>1 020 (600)</td><td>71</td><td>75</td><td>79</td></tr>
</table>
</div>

**Tableau 46: Débit d’air et niveaux sonores pour châssis IP54/UL type 12 (FB09-FB12)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Châssis</strong></th><th colspan="2"><strong>Débit d’air (m<sup>3</sup>/h [cfm])</strong></th><th colspan="3"><strong>Niveau sonore dB(A)</strong></th></tr>
<tr><td><strong>Ventilateur du radiateur</strong></td><td><strong>Ventilateur supérieur/de porte</strong></td><td><strong>Vitesse du ventila-teur à 40 %</strong></td><td><strong>Vitesse du ventila-teur à 80 %</strong></td><td><strong>Vitesse du ventila-teur à 100 %</strong></td></tr>
<tr><td>FB09</td><td>638 (375)</td><td>144 (85)</td><td>57</td><td>73</td><td>77</td></tr>
<tr><td>FB10</td><td>638 (375)</td><td>204 (120)</td><td>57</td><td>72</td><td>79</td></tr>
<tr><td>FB11</td><td>994 (585)</td><td>595 (350)</td><td>63</td><td>73</td><td>79</td></tr>
<tr><td>FB12</td><td>1 206 (710)</td><td>1 020 (600)</td><td>71</td><td>75</td><td>79</td></tr>
</table>
</div>

<span id="page-76"></span>
