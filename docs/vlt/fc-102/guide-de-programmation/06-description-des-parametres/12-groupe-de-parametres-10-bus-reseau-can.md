# 6.12 Groupe de paramètres 10- Bus réseau CAN

## 6.12.1 10-0* Réglages communs

#### 10-00 Protocole Can

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] DeviceNet</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

![](../_img/p0260-19.png){width=701px}

<span id="page-261"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le protocole actif CAN.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>DeviceNet</td><td></td></tr>
</table>
</div>

#### 10-01 Sélection de la vitesse de transmission

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la vitesse de transmission du bus de terrain. La sélection doit correspondre à la vitesse de transmission du maître et des autres nœuds de bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[16]</td><td>10 Kbps</td><td></td></tr>
<tr><td>[17]</td><td>20 Kbps</td><td></td></tr>
<tr><td>[18]</td><td>50 Kbps</td><td></td></tr>
<tr><td>[19]</td><td>100 Kbps</td><td></td></tr>
<tr><td>[20]</td><td>125 Kbps</td><td></td></tr>
<tr><td>[21]</td><td>250 Kbps</td><td></td></tr>
<tr><td>[22]</td><td>500 Kbps</td><td></td></tr>
</table>
</div>

#### 10-02 MAC ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 63</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’adresse station. Chaque poste connecté au réseau doit avoir une adresse unique.

#### 10-05 Cptr lecture erreurs transmis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre d’erreurs de transmission de commande CAN depuis la dernière mise sous tension.

#### 10-06 Cptr lecture erreurs reçues

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
</table>
</div>

<span id="page-262"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre d’erreurs de réception de commande CAN depuis la dernière mise sous tension.

#### 10-07 Cptr lectures val.bus désact.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre de désactivations de bus de terrain depuis la dernière mise sous tension.

## 6.12.2 10-1* DeviceNet

10-10 PID proc./Sélect.type données

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’instance (télégramme) de transmission des données. Ces instances disponibles dépendent du réglage du paramètre 8-10 Profil de ctrl. Lorsque le paramètre 8-10 Profil de ctrl est réglé sur [0] Profil FC, les options _[0] Instance 100/150_ et [1] Instance 101/151 de ce paramètre sont disponibles. Lorsque le paramètre 8-10 Profil de ctrl est réglé sur [5] ODVA, les options [2] Instance 20/70 et [3] Instance 21/71 de ce paramètre sont disponibles. Les instances 100/150 et 101/151 sont spécifiques. Les instances 20/70 et 21/71 sont des profils de moteur CA spécifiques à ODVA. Pour en savoir plus sur la sélection du télégramme, se reporter au _guide d’installation du VLT® DeciveNet MCA 104_ .

**REMARQUE**

Toute modification apportée à ce paramètre est exécutée immédiatement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Instance 100/150</td><td></td></tr>
<tr><td>[1]</td><td>Instance 101/151</td><td></td></tr>
<tr><td>[2]</td><td>Instance 20/70</td><td></td></tr>
<tr><td>[3]</td><td>Instance 21/71</td><td></td></tr>
</table>
</div>

#### 10-11 Proc./Ecrit.config.données:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-263"></span>

Sélectionner les données d’écriture de process pour les instances d’assemblage d’E/S 101/151. Les éléments [2] et [3] de ce tableau peuvent être sélectionnés. Les éléments [0] et [1] de ce tableau sont fixes.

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
</table>
</div>

![](../_img/p0263-03.png){width=720px}

<span id="page-264"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1685]</td><td>Mot ctrl.1 port FC</td><td></td></tr>
<tr><td>[1686]</td><td>Réf.1 port FC</td><td></td></tr>
</table>
</div>

10-12 Proc./Lect.config.donnéees

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner les données de lecture de process pour les instances d’assemblage d’E/S 101/151. Les éléments [2] et [3] de ce tableau peuvent être sélectionnés. Les éléments [0] et [1] de ce tableau sont fixes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[894]</td><td>Retour du bus 1</td><td></td></tr>
<tr><td>[895]</td><td>Retour du bus 2</td><td></td></tr>
<tr><td>[896]</td><td>Retour bus 3</td><td></td></tr>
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
</table>
</div>

<span id="page-265"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[1644]</td><td>Speed error [RPM]</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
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
</table>
</div>

<span id="page-266"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1670]</td><td>Sortie impulsions 29 [Hz]</td><td></td></tr>
<tr><td>[1671]</td><td>Sortie relais [bin]</td><td></td></tr>
<tr><td>[1672]</td><td>Compteur A</td><td></td></tr>
<tr><td>[1673]</td><td>Compteur B</td><td></td></tr>
<tr><td>[1675]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Sortie ANA X30/8 [mA]</td><td></td></tr>
<tr><td>[1678]</td><td>Sortie ANA X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Sortie ANA X45/3 [mA]</td><td></td></tr>
<tr><td>[1684]</td><td>Impulsion démarrage</td><td></td></tr>
<tr><td>[1685]</td><td>Mot ctrl.1 port FC</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1690]</td><td>Mot d’alarme</td><td></td></tr>
<tr><td>[1691]</td><td>Mot d’alarme 2</td><td></td></tr>
<tr><td>[1692]</td><td>Mot d’alarme</td><td></td></tr>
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
</table>
</div>

<span id="page-267"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1846]</td><td>Sortie digit. X49 [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>Last warning</td><td></td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td></td></tr>
<tr><td>[1850]</td><td>Affichage ss capt. [unité]</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[3126]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[3127]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[3128]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[3129]</td><td>Capteur de pression 4</td><td></td></tr>
<tr><td>[3130]</td><td>Press sens cmp state</td><td></td></tr>
<tr><td>[3136]</td><td>Bus feedback pressure 1</td><td></td></tr>
<tr><td>[3137]</td><td>Bus feedback pressure 2</td><td></td></tr>
<tr><td>[3138]</td><td>Bus feedback pressure 3</td><td></td></tr>
<tr><td>[3139]</td><td>Bus feedback pressure 4</td><td></td></tr>
<tr><td>[3151]</td><td>Pressure warning 2</td><td></td></tr>
<tr><td>[3159]</td><td>Current specific fan power</td><td></td></tr>
<tr><td>[3163]</td><td>Nominal pressure sensor 1</td><td></td></tr>
<tr><td>[3164]</td><td>Nominal pressure sensor 2</td><td></td></tr>
<tr><td>[3165]</td><td>Nominal pressure sensor 3</td><td></td></tr>
<tr><td>[3166]</td><td>Nominal pressure sensor 4</td><td></td></tr>
<tr><td>[3172]</td><td>Differential energy cost</td><td></td></tr>
<tr><td>[3173]</td><td>Differential kWh counter</td><td></td></tr>
<tr><td>[3175]</td><td>Differential energy cost per day</td><td></td></tr>
<tr><td>[3178]</td><td>Energy running hours</td><td></td></tr>
<tr><td>[3180]</td><td>Filter running hours</td><td></td></tr>
<tr><td>[3421]</td><td>Lecture MCO par PCD 1</td><td></td></tr>
<tr><td>[3422]</td><td>Lecture MCO par PCD 2</td><td></td></tr>
<tr><td>[3423]</td><td>Lecture MCO par PCD 3</td><td></td></tr>
<tr><td>[3424]</td><td>Lecture MCO par PCD 4</td><td></td></tr>
<tr><td>[3425]</td><td>Lecture MCO par PCD 5</td><td></td></tr>
<tr><td>[3426]</td><td>Lecture MCO par PCD 6</td><td></td></tr>
<tr><td>[3427]</td><td>Lecture MCO par PCD 7</td><td></td></tr>
<tr><td>[3428]</td><td>Lecture MCO par PCD 8</td><td></td></tr>
<tr><td>[3429]</td><td>Lecture MCO par PCD 9</td><td></td></tr>
<tr><td>[3430]</td><td>Lecture MCO par PCD 10</td><td></td></tr>
</table>
</div>

<span id="page-268"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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

10-13 Avertis.par.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique un mot d’avertissement spécifique à DeviceNet. Un bit est affecté à chaque avertissement. Se reporter au Guide d’installation du VLT® DeviceNet MCA 104 pour plus d’informations.

**Tableau 36: Bits d’avertissement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Bus inactif</td></tr>
<tr><td>1</td><td>Temporisation de connexion explicite</td></tr>
<tr><td>2</td><td>Connexion E/S</td></tr>
<tr><td>3</td><td>Limite de réessai atteinte</td></tr>
<tr><td>4</td><td>Valeur réelle non mise à jour</td></tr>
<tr><td>5</td><td>Bus CAN inactif</td></tr>
<tr><td>6</td><td>Erreur d’émission E/S</td></tr>
<tr><td>7</td><td>Erreur initialisation</td></tr>
<tr><td>8</td><td>Bus non alimenté</td></tr>
<tr><td>9</td><td>Bus inactif</td></tr>
<tr><td>10</td><td>Passif à l’erreur</td></tr>
<tr><td>11</td><td>Notification d’erreur</td></tr>
<tr><td>12</td><td>Erreur de duplication d’ID MAC</td></tr>
<tr><td>13</td><td>Débordement de file RX</td></tr>
</table>
</div>

<span id="page-269"></span>

**Tableau 36: Bits d’avertissement -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>14</td><td>Débordement de file TX</td></tr>
<tr><td>15</td><td>Débordement de CAN</td></tr>
</table>
</div>

#### 10-14 Réf.NET

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la source de référence dans les instances 21/71 et 20/70.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

#### 10-15 Ctrl.NET

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la source de contrôle dans les instances 21/71 et 20/70.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

## 6.12.3 10-2* Filtres COS

#### 10-20 Filtre COS 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Configure le masque de filtrage pour le mot d’état. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits du mot d’état qui, s’ils changent, ne doivent pas être envoyés.

#### 10-21 Filtre COS 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

![](../_img/p0269-17.png){width=720px}

<span id="page-270"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Configure le masque de filtrage pour la valeur réelle principale. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits de la valeur réelle principale qui, s’ils changent, ne doivent pas être envoyés.

#### 10-22 Filtre COS 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Configure le masque de filtrage pour le PCD 3. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits du PCD 3 qui, s’ils changent, ne doivent pas être envoyés.

#### 10-23 Filtre COS 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Configure le masque de filtrage pour le PCD 4. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits du PCD 4 qui, s’ils changent, ne doivent pas être envoyés.

## 6.12.4 10-3* Accès param.

#### 10-30 Indice de tableau

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher les paramètres de tableau. Ce paramètre est uniquement valable lorsqu’un VLT® DeviceNet MCA 104 est installé.

#### 10-31 Stockage des valeurs de données

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est utilisé pour activer une fonction qui enregistre toutes les valeurs de paramètres dans la mémoire non volatile pour conserver, à la mise hors tension, les valeurs de paramètres modifiées.

<span id="page-271"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Désactive la fonction de stockage non volatile.</td></tr>
<tr><td>[1]</td><td>Stock.tous les proc.</td><td>Enregistre toutes les valeurs de paramètres des process actifs dans la mémoire non volatile. Une fois toutes les valeurs enregistrées, la sélection revient à [0] Inactif.</td></tr>
<tr><td>[2]</td><td>Stock.tous les proc.</td><td>Enregistre toutes les valeurs de paramètres de tous les process dans la mémoire non volatile. Une fois toutes les valeurs de paramètres enregistrées, la sélection revient à [0] Inactif.</td></tr>
</table>
</div>

#### 10-32 Révision DeviceNet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le numéro de révision DeviceNet. Ce paramètre est utilisé pour la création de fichiers ESD.

#### 10-33 Toujours stocker

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Valeur de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre sert à indiquer si les données paramètre reçues via l’option DeviceNet doivent ou non être systématiquement enregistrées dans la mémoire non volatile .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Désactive le stockage non volatile des données.</td></tr>
<tr><td>[1]</td><td>Actif</td><td>Enregistre les données paramètre reçues via VLT® DeviceNet MCA 104 dans la mémoire non volatile EEPROM par défaut.</td></tr>
</table>
</div>

#### 10-34 Code produit DeviceNet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>120</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour afficher le code produit DeviceNet réel.

#### 10-39 Paramètres Devicenet F

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [1000]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0271-14.png){width=720px}

<span id="page-272"></span>

Ce paramètre est utilisé pour configurer le variateur via DeviceNet et construire le fichier EDS.
