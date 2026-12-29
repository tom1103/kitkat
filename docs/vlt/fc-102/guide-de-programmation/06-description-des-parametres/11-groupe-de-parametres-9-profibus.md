# 6.11 Groupe de paramètres 9- PROFIBUS

#### 9-00 Pt de cons.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre reçoit une référence cyclique d’un maître de classe 2. Si la priorité de contrôle est réglée sur maître de classe 2, la réf. pour le variateur est extraite de ce paramètre et la réf. cyclique est ignorée.

#### 9-07 Valeur réelle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre fournit la valeur réelle principale (MAV) du maître de classe 2. Il est valide si la priorité de contrôle est réglée sur maître de classe 2.

#### 9-15 Config. écriture PCD

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [200]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner les paramètres à attribuer aux PCD 3-10 des télégrammes. Le nombre de PCD disponibles dépend du type de télégramme. Les valeurs des PCD 3 à 10 sont écrites sur les paramètres sélectionnés sous forme de données. Pour les télégrammes PROFIBUS standard, voir le paramètre 9-22 Sélection Télégramme.

<span id="page-246"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[302]</td><td>Référence minimale</td><td></td></tr>
<tr><td>[303]</td><td>Référence maximale</td><td></td></tr>
<tr><td>[311]</td><td>Fréq.Jog. [Hz]</td><td></td></tr>
<tr><td>[319]</td><td>Fréq.Jog. [tr/min]</td><td></td></tr>
<tr><td>[341]</td><td>Temps d’accél. rampe 1</td><td></td></tr>
<tr><td>[342]</td><td>Temps décél. rampe 1</td><td></td></tr>
<tr><td>[351]</td><td>Temps d’accél. rampe 2</td><td></td></tr>
<tr><td>[352]</td><td>Temps décél. rampe 2</td><td></td></tr>
<tr><td>[380]</td><td>Tps rampe Jog.</td><td></td></tr>
<tr><td>[381]</td><td>Temps rampe arrêt rapide</td><td></td></tr>
<tr><td>[411]</td><td>Vit. mot., limite infér. [tr/min]</td><td></td></tr>
<tr><td>[412]</td><td>Vitesse moteur limite basse [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Vit.mot., limite supér. [tr/min]</td><td></td></tr>
<tr><td>[414]</td><td>Vitesse moteur limite haute [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Mode moteur limite couple</td><td></td></tr>
<tr><td>[417]</td><td>Mode générateur limite couple</td><td></td></tr>
<tr><td>[553]</td><td>Val.ret./Réf.haut.born.29</td><td></td></tr>
<tr><td>[558]</td><td>Val.ret./Réf.haut.born.33</td><td></td></tr>
<tr><td>[590]</td><td>Ctrl bus sortie dig.&amp;relais</td><td></td></tr>
<tr><td>[593]</td><td>Ctrl par bus sortie impulsions 27</td><td></td></tr>
<tr><td>[595]</td><td>Ctrl par bus sortie impulsions 29</td><td></td></tr>
<tr><td>[597]</td><td>Ctrl bus sortie impuls.X30/6</td><td></td></tr>
<tr><td>[615]</td><td>Val.ret./Réf.haut.born.53</td><td></td></tr>
<tr><td>[625]</td><td>Val.ret./Réf.haut.born.54</td><td></td></tr>
<tr><td>[653]</td><td>Ctrl bus sortie born. 42</td><td></td></tr>
<tr><td>[663]</td><td>Ctrl par bus sortie borne X30/8</td><td></td></tr>
<tr><td>[673]</td><td>Ctrl par bus sortie borne X45/1</td><td></td></tr>
<tr><td>[683]</td><td>Ctrl par bus sortie borne X45/3</td><td></td></tr>
<tr><td>[890]</td><td>Vitesse Bus Jog 1</td><td></td></tr>
<tr><td>[891]</td><td>Vitesse Bus Jog 2</td><td></td></tr>
<tr><td>[894]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[895]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[896]</td><td>Retour bus 3</td><td></td></tr>
<tr><td>[1680]</td><td>Mot ctrl.1 bus</td><td></td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

<span id="page-247"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1685]</td><td>Mot ctrl.1 port FC</td><td></td></tr>
<tr><td>[1686]</td><td>Réf.1 port FC</td><td></td></tr>
</table>
</div>

#### 9-18 Adresse station

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>126</td><td>Type de paramètre :</td><td>Plage, 1 à dépend de la taille</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir l’adresse de la station dans ce paramètre ou bien sur un commutateur. Pour ajuster l’adresse de la station dans ce paramètre, régler le commutateur sur 126 ou 127 (c.-à-d. tous les commutateurs sont réglés sur ON). Sinon, ce paramètre affiche le réglage réel du commutateur.

#### 9-22 Sélection Télégramme

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[100] Aucun</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner une configuration de télégramme PROFIBUS standard pour le variateur comme alternative aux télégrammes librement configurables dans le paramètre 9-15 Config. écriture PCD et le paramètre 9-16 Config. lecture PCD.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>Télégr. standard 1</td><td></td></tr>
<tr><td>[100]*</td><td>Aucun</td><td></td></tr>
<tr><td>[101]</td><td>PPO 1</td><td></td></tr>
<tr><td>[102]</td><td>PPO 2</td><td></td></tr>
<tr><td>[103]</td><td>PPO 3</td><td></td></tr>
<tr><td>[104]</td><td>PPO 4</td><td></td></tr>
<tr><td>[105]</td><td>PPO 5</td><td></td></tr>
<tr><td>[106]</td><td>PPO 6</td><td></td></tr>
<tr><td>[107]</td><td>PPO 7</td><td></td></tr>
<tr><td>[108]</td><td>PPO 8</td><td></td></tr>
<tr><td>[109]</td><td>PPO 9</td><td></td></tr>
</table>
</div>

#### 9-23 Signaux pour PAR

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-248"></span>

Ce paramètre contient une liste de signaux pouvant être sélectionnés au paramètre 9-15 Config. écriture PCD et au paramètre 9-16 Config. lecture PCD.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[302]</td><td>Référence minimale</td><td></td></tr>
<tr><td>[303]</td><td>Référence maximale</td><td></td></tr>
<tr><td>[311]</td><td>Fréq.Jog. [Hz]</td><td></td></tr>
<tr><td>[319]</td><td>Fréq.Jog. [tr/min]</td><td></td></tr>
<tr><td>[341]</td><td>Temps d’accél. rampe 1</td><td></td></tr>
<tr><td>[342]</td><td>Temps décél. rampe 1</td><td></td></tr>
<tr><td>[351]</td><td>Temps d’accél. rampe 2</td><td></td></tr>
<tr><td>[352]</td><td>Temps décél. rampe 2</td><td></td></tr>
<tr><td>[380]</td><td>Jog/homing ramp time jog ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Temps rampe arrêt rapide</td><td></td></tr>
<tr><td>[411]</td><td>Vit. mot., limite infér. [tr/min]</td><td></td></tr>
<tr><td>[412]</td><td>Vitesse moteur limite basse [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Vit.mot., limite supér. [tr/min]</td><td></td></tr>
<tr><td>[414]</td><td>Vitesse moteur limite haute [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Mode moteur limite couple</td><td></td></tr>
<tr><td>[417]</td><td>Mode générateur limite couple</td><td></td></tr>
<tr><td>[553]</td><td>Val.ret./Réf.haut.born.29</td><td></td></tr>
<tr><td>[558]</td><td>Val.ret./Réf.haut.born.33</td><td></td></tr>
<tr><td>[590]</td><td>Ctrl bus sortie dig.&amp;relais</td><td></td></tr>
<tr><td>[593]</td><td>Ctrl par bus sortie impulsions 27</td><td></td></tr>
<tr><td>[595]</td><td>Ctrl par bus sortie impulsions 29</td><td></td></tr>
<tr><td>[597]</td><td>Ctrl bus sortie impuls.X30/6</td><td></td></tr>
<tr><td>[615]</td><td>Val.ret./Réf.haut.born.53</td><td></td></tr>
<tr><td>[625]</td><td>Val.ret./Réf.haut.born.54</td><td></td></tr>
<tr><td>[653]</td><td>Ctrl bus sortie born. 42</td><td></td></tr>
<tr><td>[663]</td><td>Ctrl par bus sortie borne X30/8</td><td></td></tr>
<tr><td>[673]</td><td>Ctrl par bus sortie borne X45/1</td><td></td></tr>
<tr><td>[683]</td><td>Ctrl par bus sortie borne X45/3</td><td></td></tr>
<tr><td>[890]</td><td>Vitesse Bus Jog 1</td><td></td></tr>
<tr><td>[891]</td><td>Vitesse Bus Jog 2</td><td></td></tr>
<tr><td>[894]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[895]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[896]</td><td>Retour bus 3</td><td></td></tr>
</table>
</div>

![](../_img/p0248-03.png){width=701px}

<span id="page-249"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1500]</td><td>Heures mises ss tension</td><td></td></tr>
<tr><td>[1501]</td><td>Heures fonction.</td><td></td></tr>
<tr><td>[1502]</td><td>Compteur kWh</td><td></td></tr>
<tr><td>[1600]</td><td>Mot de contrôle</td><td></td></tr>
<tr><td>[1601]</td><td>Réf. [unité]</td><td></td></tr>
<tr><td>[1602]</td><td>Référence %</td><td></td></tr>
<tr><td>[1603]</td><td>Mot d’état</td><td></td></tr>
<tr><td>[1605]</td><td>Valeur réelle princ. [%]</td><td></td></tr>
<tr><td>[1609]</td><td>Lect.paramétr.</td><td></td></tr>
<tr><td>[1610]</td><td>Puissance moteur [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Puissance moteur[CV]</td><td></td></tr>
<tr><td>[1612]</td><td>Tension du moteur</td><td></td></tr>
<tr><td>[1613]</td><td>Fréquence</td><td></td></tr>
<tr><td>[1614]</td><td>Courant du moteur</td><td></td></tr>
<tr><td>[1615]</td><td>Fréquence [%]</td><td></td></tr>
<tr><td>[1616]</td><td>Couple [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Vitesse moteur [tr/min]</td><td></td></tr>
<tr><td>[1618]</td><td>Thermique moteur</td><td></td></tr>
<tr><td>[1619]</td><td>Température du capteur KTY</td><td></td></tr>
<tr><td>[1620]</td><td>Angle moteur</td><td></td></tr>
<tr><td>[1622]</td><td>Couple [%]</td><td></td></tr>
<tr><td>[1623]</td><td>Motor Shaft Power [kW]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td></td></tr>
<tr><td>[1626]</td><td>Puissance filtrée[kW]</td><td></td></tr>
<tr><td>[1627]</td><td>Puissance filtrée[CV]</td><td></td></tr>
<tr><td>[1630]</td><td>Tension DC bus</td><td></td></tr>
<tr><td>[1632]</td><td>Puis.Frein. /s</td><td></td></tr>
<tr><td>[1633]</td><td>Puis.Frein. /2 min</td><td></td></tr>
<tr><td>[1634]</td><td>Temp. radiateur</td><td></td></tr>
<tr><td>[1635]</td><td>Thermique onduleur</td><td></td></tr>
<tr><td>[1638]</td><td>Etat ctrl log avancé</td><td></td></tr>
<tr><td>[1639]</td><td>Temp. carte ctrl.</td><td></td></tr>
<tr><td>[1642]</td><td>Service log counter</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
</table>
</div>

<span id="page-250"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td></td></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>Réf.externe</td><td></td></tr>
<tr><td>[1652]</td><td>Signal de retour [Unité]</td><td></td></tr>
<tr><td>[1653]</td><td>Référence pot. dig.</td><td></td></tr>
<tr><td>[1654]</td><td>Retour 1 [Unité]</td><td></td></tr>
<tr><td>[1655]</td><td>Retour 2 [Unité]</td><td></td></tr>
<tr><td>[1656]</td><td>Retour 3 [Unité]</td><td></td></tr>
<tr><td>[1660]</td><td>Entrée dig.</td><td></td></tr>
<tr><td>[1661]</td><td>Régl.commut.born.53</td><td></td></tr>
<tr><td>[1662]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[1663]</td><td>Régl.commut.born.54</td><td></td></tr>
<tr><td>[1664]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[1665]</td><td>Sortie ANA 42 [mA]</td><td></td></tr>
<tr><td>[1666]</td><td>Sortie digitale [bin]</td><td></td></tr>
<tr><td>[1667]</td><td>Freq. input #29 [Hz]</td><td></td></tr>
<tr><td>[1668]</td><td>Freq. input #33 [Hz]</td><td></td></tr>
<tr><td>[1669]</td><td>Sortie impulsions 27 [Hz]</td><td></td></tr>
<tr><td>[1670]</td><td>Sortie impulsions 29 [Hz]</td><td></td></tr>
<tr><td>[1671]</td><td>Sortie relais [bin]</td><td></td></tr>
<tr><td>[1672]</td><td>Compteur A</td><td></td></tr>
<tr><td>[1673]</td><td>Compteur B</td><td></td></tr>
<tr><td>[1675]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Sortie ANA X30/8 [mA]</td><td></td></tr>
<tr><td>[1678]</td><td>Sortie ANA X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Sortie ANA X45/3 [mA]</td><td></td></tr>
<tr><td>[1680]</td><td>Mot ctrl.1 bus</td><td></td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1684]</td><td>Impulsion démarrage</td><td></td></tr>
<tr><td>[1685]</td><td>Mot ctrl.1 port FC</td><td></td></tr>
<tr><td>[1686]</td><td>Réf.1 port FC</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1690]</td><td>Mot d’alarme</td><td></td></tr>
<tr><td>[1691]</td><td>Mot d’alarme 2</td><td></td></tr>
<tr><td>[1692]</td><td>Mot d’alarme</td><td></td></tr>
</table>
</div>

<span id="page-251"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1693]</td><td>Mot d’alarme 2</td><td></td></tr>
<tr><td>[1694]</td><td>Mot état élargi</td><td></td></tr>
<tr><td>[1695]</td><td>Mot état élargi 2</td><td></td></tr>
<tr><td>[1696]</td><td>Mot maintenance</td><td></td></tr>
<tr><td>[1697]</td><td>Mot d’alarme 3</td><td></td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1830]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[1831]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[1832]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[1833]</td><td>Sortie ANA X42/7 [V]</td><td></td></tr>
<tr><td>[1834]</td><td>Sortie ANA X42/9 [V]</td><td></td></tr>
<tr><td>[1835]</td><td>Sortie ANA X42/11 [V]</td><td></td></tr>
<tr><td>[1836]</td><td>Entrée ANA X48/2 [mA]</td><td></td></tr>
<tr><td>[1837]</td><td>Entrée temp.X48/4</td><td></td></tr>
<tr><td>[1838]</td><td>Entrée temp.X48/7</td><td></td></tr>
<tr><td>[1839]</td><td>Entrée t° X48/10</td><td></td></tr>
<tr><td>[1840]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Sortie ANA X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Sortie ANA X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Sortie ANA X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>Sortie digit. X49 [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>Last warning</td><td></td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td></td></tr>
<tr><td>[1850]</td><td>Affichage ss capt. [unité]</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[2013]</td><td>Réf./retour minimum</td><td></td></tr>
<tr><td>[2014]</td><td>Réf./retour maximum</td><td></td></tr>
<tr><td>[2021]</td><td>Consigne 1</td><td></td></tr>
<tr><td>[2022]</td><td>Consigne 2</td><td></td></tr>
<tr><td>[2023]</td><td>Consigne 3</td><td></td></tr>
<tr><td>[2643]</td><td>Ctrl par bus sortie borne X42/7</td><td></td></tr>
<tr><td>[2653]</td><td>Ctrl par bus sortie borne X42/9</td><td></td></tr>
<tr><td>[2663]</td><td>Ctrl par bus sortie borne X42/11</td><td></td></tr>
</table>
</div>

<span id="page-252"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3126]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[3127]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[3128]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[3129]</td><td>Capteur de pression 4</td><td></td></tr>
<tr><td>[3130]</td><td>Press sens cmp state</td><td></td></tr>
<tr><td>[3136]</td><td>Bus feedback pressure 1</td><td></td></tr>
<tr><td>[3137]</td><td>Bus feedback pressure 2</td><td></td></tr>
<tr><td>[3138]</td><td>Bus feedback pressure 3</td><td></td></tr>
<tr><td>[3139]</td><td>Bus feedback pressure 4</td><td></td></tr>
<tr><td>[3151]</td><td>Pressure warning w2</td><td></td></tr>
<tr><td>[3159]</td><td>Current specific fan power</td><td></td></tr>
<tr><td>[3163]</td><td>Nominal pressure sensor 1</td><td></td></tr>
<tr><td>[3164]</td><td>Nominal pressure sensor 2</td><td></td></tr>
<tr><td>[3165]</td><td>Nominal pressure sensor 3</td><td></td></tr>
<tr><td>[3166]</td><td>Nominal pressure sensor 4</td><td></td></tr>
<tr><td>[3172]</td><td>Differential energy cost</td><td></td></tr>
<tr><td>[3173]</td><td>Differential kWh cost</td><td></td></tr>
<tr><td>[3175]</td><td>Differential energy cost per day</td><td></td></tr>
<tr><td>[3178]</td><td>Energy running hours</td><td></td></tr>
<tr><td>[3180]</td><td>Filter running hours</td><td></td></tr>
<tr><td>[3401]</td><td>Ecriture PCD 1 sur MCO</td><td></td></tr>
<tr><td>[3402]</td><td>Ecriture PCD 2 sur MCO</td><td></td></tr>
<tr><td>[3403]</td><td>Ecriture PCD 3 sur MCO</td><td></td></tr>
<tr><td>[3404]</td><td>Ecriture PCD 4 sur MCO</td><td></td></tr>
<tr><td>[3405]</td><td>Ecriture PCD 5 sur MCO</td><td></td></tr>
<tr><td>[3406]</td><td>Ecriture PCD 6 sur MCO</td><td></td></tr>
<tr><td>[3407]</td><td>Ecriture PCD 7 sur MCO</td><td></td></tr>
<tr><td>[3408]</td><td>Ecriture PCD 8 sur MCO</td><td></td></tr>
<tr><td>[3409]</td><td>Ecriture PCD 9 sur MCO</td><td></td></tr>
<tr><td>[3410]</td><td>Ecriture PCD 10 sur MCO</td><td></td></tr>
<tr><td>[3421]</td><td>Lecture MCO par PCD 1</td><td></td></tr>
<tr><td>[3422]</td><td>Lecture MCO par PCD 2</td><td></td></tr>
<tr><td>[3423]</td><td>Lecture MCO par PCD 3</td><td></td></tr>
<tr><td>[3424]</td><td>Lecture MCO par PCD 4</td><td></td></tr>
<tr><td>[3425]</td><td>Lecture MCO par PCD 5</td><td></td></tr>
<tr><td>[3426]</td><td>Lecture MCO par PCD 6</td><td></td></tr>
<tr><td>[3427]</td><td>Lecture MCO par PCD 7</td><td></td></tr>
</table>
</div>

<span id="page-253"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3428]</td><td>Lecture MCO par PCD 8</td><td></td></tr>
<tr><td>[3429]</td><td>Lecture MCO par PCD 9</td><td></td></tr>
<tr><td>[3430]</td><td>Lecture MCO par PCD 10</td><td></td></tr>
<tr><td>[3644]</td><td>Ctrl par bus sortie borne X49/7</td><td></td></tr>
<tr><td>[3654]</td><td>Ctrl par bus sortie borne X49/9</td><td></td></tr>
<tr><td>[3664]</td><td>Ctrl par bus sortie borne X49/11</td><td></td></tr>
<tr><td>[4520]</td><td>Type</td><td></td></tr>
<tr><td>[4521]</td><td>État</td><td></td></tr>
<tr><td>[4523]</td><td>Baseline failure</td><td></td></tr>
<tr><td>[4590]</td><td>Stator [%]</td><td></td></tr>
<tr><td>[4591]</td><td>Load [%]</td><td></td></tr>
<tr><td>[4592]</td><td>Sensor 1 [%]</td><td></td></tr>
<tr><td>[4593]</td><td>Sensor 1 [unit]</td><td></td></tr>
<tr><td>[4594]</td><td>Sensor 2 [%]</td><td></td></tr>
<tr><td>[4595]</td><td>Sensor 3 [unit]</td><td></td></tr>
<tr><td>[4596]</td><td>Sensor 3 [%]</td><td></td></tr>
<tr><td>[4597]</td><td>Sensor 3 [unit]</td><td></td></tr>
<tr><td>[4598]</td><td>Sensor 4 [%]</td><td></td></tr>
<tr><td>[4599]</td><td>Sensor 4 [unit]</td><td></td></tr>
</table>
</div>

#### 9-27 Edition param.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Les paramètres peuvent être modifiés via :

l PROFIBUS

l L’interface RS485 standard

l LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

#### 9-28 CTRL process

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Maître cycl.activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-254"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Le contrôle de process (définition du mot de contrôle, de la référence de vitesse et des données de process) est possible soit via PROFIBUS, soit via le bus standard, mais pas via les deux en même temps. La commande locale reste possible via le LCP. Le contrôle de process est possible via les bornes ou le bus de terrain en fonction des réglages du paramètre 8-50 Sélect.roue libre au paramètre 8-56 Sélect. réf. par défaut.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactiver</td><td></td></tr>
<tr><td>[1]*</td><td>Maître cycl.activé</td><td></td></tr>
</table>
</div>

#### 9-44 Compt. message déf.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique le nombre d’événements de défaut actuellement enregistrés au paramètre 9-45 Code déf.. Capacité du tampon = 8 éléments d’erreur max. Le tampon et le compteur sont mis à 0 par un reset ou une mise sous tension.

#### 9-45 Code déf.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0 N/A</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce tampon contient le mot d’alarme de toutes les alarmes et de tous les avertissements survenus depuis le dernier reset ou la dernière mise sous tension. Capacité du tampon = 8 éléments d’erreur max.

#### 9-47 N° déf.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0 N/A</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce tampon contient le mot d’alarme de toutes les alarmes et de tous les avertissements survenus depuis le dernier reset ou la dernière mise sous tension. Capacité du tampon = 8 éléments d’erreur max.

#### 9-52 Compt. situation déf.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 1000</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-255"></span>

Affiche le nombre d’événements de défaut survenus depuis le dernier reset ou la dernière mise sous tension.

#### 9-53 Mot d’avertissement profibus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>V2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre affiche les avertissements de communication PROFIBUS.

**Tableau 35: Mot d’avertissement PROFIBUS**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>La connexion avec le maître DP n’est pas OK.</td></tr>
<tr><td>1</td><td>Inutilisé.</td></tr>
<tr><td>2</td><td>Le FDL (couche de liaison de données du bus de terrain) n’est pas OK.</td></tr>
<tr><td>3</td><td>Ordre d’effacement de données reçu.</td></tr>
<tr><td>4</td><td>Valeur réelle non actualisée.</td></tr>
<tr><td>5</td><td>Recherche de la vitesse de transmission</td></tr>
<tr><td>6</td><td>Le PROFIBUS ASIC ne transmet pas.</td></tr>
<tr><td>7</td><td>Initialisation incorrecte du PROFIBUS.</td></tr>
<tr><td>8</td><td>Le variateur s’arrête.</td></tr>
<tr><td>9</td><td>Erreur CAN interne.</td></tr>
<tr><td>10</td><td>Données de configuration erronées en provenance du PLC</td></tr>
<tr><td>11</td><td>ID incorrecte transmise par le PLC</td></tr>
<tr><td>12</td><td>Une erreur interne s’est produite.</td></tr>
<tr><td>13</td><td>Non configuré.</td></tr>
<tr><td>14</td><td>Temporisation active.</td></tr>
<tr><td>15</td><td>Avertissement 34, Fieldbus Fault is active.</td></tr>
</table>
</div>

#### 9-63 Vit. Trans. réelle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[255] Pas vit. trans. trouv.</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre affiche la vitesse de transmission réelle du PROFIBUS. Le maître PROFIBUS règle automatiquement la vitesse de transmission.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>9,6 kbit/s</td><td></td></tr>
<tr><td>[1]</td><td>19,2 kbit/s</td><td></td></tr>
</table>
</div>

![](../_img/p0255-11.png){width=720px}

<span id="page-256"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>93,75 kbit/s</td><td></td></tr>
<tr><td>[3]</td><td>187,5 kbit/s</td><td></td></tr>
<tr><td>[4]</td><td>500 kbit/s</td><td></td></tr>
<tr><td>[6]</td><td>1500 kbit/s</td><td></td></tr>
<tr><td>[7]</td><td>3000 kbit/s</td><td></td></tr>
<tr><td>[8]</td><td>6000 kbit/s</td><td></td></tr>
<tr><td>[9]</td><td>12000 kbit/s</td><td></td></tr>
<tr><td>[10]</td><td>31,25 kbit/s</td><td></td></tr>
<tr><td>[11]</td><td>45,45 kbit/s</td><td></td></tr>
<tr><td>[255]*</td><td>Pas vit. trans. trouv.</td><td></td></tr>
</table>
</div>

#### 9-64 Identific. dispositif

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est pas visible par le biais du panneau de commande.

Paramètre d’identification du dispositif. Le type de données est tableau [n] unsigned16. L’attribution des premiers sous-indices est définie et représentée dans le tableau suivant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Contenu</strong></th><th><strong>Valeur</strong></th></tr>
<tr><td>[0]</td><td>Fabricant</td><td>128 (pour )</td></tr>
<tr><td>[1]</td><td>Device type</td><td>1</td></tr>
<tr><td>[2]</td><td>Version</td><td>xxyy</td></tr>
<tr><td>[3]</td><td>Firmware date year</td><td>aaaa</td></tr>
<tr><td>[4]</td><td>Firmware date month</td><td>jjmm</td></tr>
<tr><td>[5]</td><td>No. of axes</td><td>Variable</td></tr>
<tr><td>[6]</td><td>Vendor specific: PB version</td><td>xxyy</td></tr>
<tr><td>[7]</td><td>Vendor specific: Database version</td><td>xxyy</td></tr>
<tr><td>[8]</td><td>Vendor specific: Version AOC</td><td>xxyy</td></tr>
<tr><td>[9]</td><td>Vendor specific: Version MOC</td><td>xxyy</td></tr>
</table>
</div>

#### 9-65 N° profil

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-257"></span>

Type de données : OctStr[2] Changement pendant Vrai l’exploitation :

**REMARQUE**

Ce paramètre n’est pas visible par le biais du panneau de commande.

Ce paramètre contient l’identification de profil. L’octet 1 contient le numéro de profil. L’octet 2 contient le numéro de profil.

#### 9-67 Mot de Contrôle 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>V2</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre accepte le mot de contrôle d’un maître de classe 2 au même format que le PCD 1.

#### 9-68 Mot d’Etat 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>V2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre fournit le mot d’état pour un maître de classe 2 dans le même format que le PCD 2.

#### 9-70 Programming Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[9] Active set-up 1</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner process à programmer pendant fct.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Process usine</td><td></td></tr>
<tr><td>[1]</td><td>Proc.1</td><td></td></tr>
<tr><td>[2]</td><td>Proc.2</td><td></td></tr>
<tr><td>[3]</td><td>Proc.3</td><td></td></tr>
<tr><td>[4]</td><td>Proc.4</td><td></td></tr>
<tr><td>[9]*</td><td>Process actuel</td><td></td></tr>
</table>
</div>

#### 9-71 Sauv.Données Profibus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

![](../_img/p0257-16.png){width=720px}

<span id="page-258"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Les valeurs de paramètres modifiées via RS485 ne sont pas automatiquement stockées dans une mémoire non volatile. Utiliser ce paramètre pour activer une fonction qui stocke toutes les valeurs de paramètres dans la mémoire non volatile EEPROM pour conserver, à la mise hors tension, les valeurs de paramètres modifiées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Stock.tous les proc.</td><td></td></tr>
<tr><td>[2]</td><td>Stock.tous les proc.</td><td></td></tr>
</table>
</div>

#### 9-72 Reset Var.Profibus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucune action</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Réinitialise l’option VLT® PROFIBUS DP-V1 MCA 101 uniquement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucune action</td><td></td></tr>
<tr><td>[1]</td><td>Res.rem.ss tens</td><td></td></tr>
<tr><td>[3]</td><td>Reset option comm.</td><td></td></tr>
</table>
</div>

#### 9-80 Paramètres définis (1)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-81 Paramètres définis (2)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

<span id="page-259"></span>

#### 9-82 Paramètres définis (3)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-83 Paramètres définis (4)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-84 Paramètres définis (5)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-85 Defined Parameters (6)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-90 Paramètres modifiés (1)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-91 Paramètres modifiés (2)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-260"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-92 Paramètres modifiés (3)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Changement pendant l’exploitation :</td><td>Faux</td><td></td><td></td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-93 Paramètres modifiés (4)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-94 Paramètres modifiés (5)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [116]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-99 Compteur révision Profibus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lecture compteur révision
