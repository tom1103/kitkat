# 6.2.4 0-2* Ecran LCP

Définir les variables affichées sur le LCP. Pour obtenir des informations sur la manière d’écrire des textes affichés, se reporter aux :

- Paramètre 0-37 Affich. texte 1.

- Paramètre 0-38 Affich. texte 2.

- Paramètre 0-39 Affich. texte 3.

### 0-20 Affich. ligne 1.1 petit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner une variable à afficher sur la ligne 1, à gauche.

<span id="page-57"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td>Aucune valeur d’affichage sélectionnée.</td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[17]</td><td>Active fire mode setup</td><td></td></tr>
<tr><td>[37]</td><td>Affich. texte 1</td><td>Permet d’écrire une chaîne de texte individuelle à afficher sur le LCP ou à lire via la communication série.</td></tr>
<tr><td>[38]</td><td>Affich. texte 2</td><td>Permet d’écrire une chaîne de texte individuelle à afficher sur le LCP ou à lire via la communication série.</td></tr>
<tr><td>[39]</td><td>Affich. texte 3</td><td>Permet d’écrire une chaîne de texte individuelle à afficher sur le LCP ou à lire via la communication série.</td></tr>
<tr><td>[89]</td><td>Lecture date et heure</td><td>Indique la date et l’heure actuelles.</td></tr>
<tr><td>[953]</td><td>Mot d’avertissement PROFIBUS</td><td>Affiche les avertissements de communication PROFIBUS.</td></tr>
<tr><td>[1005]</td><td>Cptr lecture erreurs transmis.</td><td>Afficher le nombre d’erreurs de transmission de commande CAN depuis la dernière mise sous tension.</td></tr>
<tr><td>[1006]</td><td>Cptr lecture erreurs reçues</td><td>Afficher le nombre d’erreurs de réception de commande CAN depuis la dernière mise sous tension.</td></tr>
<tr><td>[1007]</td><td>Cptr lectures val.bus désact.</td><td>Indique le nombre de désactivations de bus depuis la dernière mise sous tension.</td></tr>
<tr><td>[1013]</td><td>Avertis.par</td><td>Indique un mot d’avertissement spécifique à DeviceNet. Un bit distinct est affecté à chaque avertissement.</td></tr>
<tr><td>[1115]</td><td>Mot avertis. LON</td><td></td></tr>
<tr><td>[1117]</td><td>Révision XIF</td><td></td></tr>
<tr><td>[1118]</td><td>Révision LonWorks</td><td></td></tr>
<tr><td>[1230]</td><td>Avertis.par</td><td>Affiche le mot d’état spécifique à EtherNet/IP.</td></tr>
<tr><td>[1397]</td><td>Alert Alarm Word</td><td>Afficher le mot d’alarme d’alerte en code hexadécimal.</td></tr>
<tr><td>[1398]</td><td>Alert Warning Word</td><td>Afficher le mot d’avertissement d’alerte en code hexadécimal.</td></tr>
<tr><td>[1399]</td><td>Alert Status Word</td><td>Afficher le mot d’état d’alerte en code hexadécimal.</td></tr>
<tr><td>[1500]</td><td>Heures mises ss tension</td><td>Afficher le nombre d’heures de fonctionnement du variateur. La valeur est enregistrée à la mise hors tension du variateur.</td></tr>
<tr><td>[1501]</td><td>Heures fonction.</td><td>Afficher le nombre d’heures de fonctionnement du moteur.</td></tr>
<tr><td>[1502]</td><td>Compteur kWh</td><td>Afficher la puissance réseau consommée en kWh.</td></tr>
<tr><td>[1580]</td><td>Heures de fct du ventilateur</td><td>Afficher le nombre d’heures de fonctionnement de la ventilation externe. La valeur est enregistrée à la mise hors tension du variateur.</td></tr>
<tr><td>[1587]</td><td>kWh Counter Hires</td><td>Afficher la puissance consommée moyenne du moteur par<br>heure en kWh. Réinitialiser le compteur dans le paramètre 15-06 Reset comp. kWh. Les décimales sont réinitialisées à la mise sous tension.</td></tr>
<tr><td>[1600]</td><td>Control Word</td><td>Afficher le mot de contrôle transmis par le variateur via le port de communication série en code hexadécimal.</td></tr>
</table>
</div>

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1601]</td><td>Réf. [unité]</td><td>Référence totale (somme des références digitales/analogiques/prédéfinies/bus/gel réf. et des valeurs de rattrapage et de ralentissement) dans l’unité sélectionnée.</td></tr>
<tr><td>[1602]</td><td>Référence %</td><td>Référence totale (somme des références digitales/analogiques/prédéfinies/bus/gel réf. et des valeurs de rattrapage et de ralentissement) en pourcentage.</td></tr>
<tr><td>[1603]</td><td>élargi</td><td>Mot d’état en cours.</td></tr>
<tr><td>[1605]</td><td>Valeur réelle princ. [%]</td><td>Afficher le mot à deux octets envoyé avec le mot d’état au maître bus communiquant la valeur réelle principale.</td></tr>
<tr><td>[1609]</td><td>Lect.Paramétr</td><td>Afficher les lectures définies par l’utilisateur aux :<br>• Paramètre 0-30 Unité lect. déf. par utilisateur<br>• Paramètre 0-31 Val.min.lecture déf.par utilis.<br>• Paramètre 0-32 Val.max. déf. par utilis.</td></tr>
<tr><td>[1610]</td><td>Puissance moteur [kW]</td><td>Puissance réelle absorbée par le moteur (en kW).</td></tr>
<tr><td>[1611]</td><td>Puissance moteur[CV]</td><td>Puissance réelle absorbée par le moteur (en CV).</td></tr>
<tr><td>[1612]</td><td>Tension moteur</td><td>Tension appliquée au moteur.</td></tr>
<tr><td>[1613]</td><td>Fréquence</td><td>Fréquence du moteur, c.-à-d. fréquence de sortie du variateur en Hz.</td></tr>
<tr><td>[1614]</td><td>Courant du moteur</td><td>Courant de phase du moteur (valeur efficace).</td></tr>
<tr><td>[1615]</td><td>Fréquence [%]</td><td>Fréquence du moteur, c.-à-d. fréquence de sortie du variateur en pourcentage.</td></tr>
<tr><td>[1616]</td><td>Couple [Nm]</td><td>Couple moteur réel en Nm.</td></tr>
<tr><td>[1617]</td><td>Vitesse moteur [tr/min]</td><td>Vitesse en tr/min (tours par minute), c.-à-d. la vitesse de l’arbre moteur en boucle fermée.</td></tr>
<tr><td>[1618]</td><td>Thermique moteur</td><td>Charge thermique du moteur, calculée par la fonction ETR.</td></tr>
<tr><td>[1619]</td><td>Température du capteur KTY</td><td>Renvoie la température réelle sur un capteur de thermistance KTY/Pt1000 intégré au moteur.</td></tr>
<tr><td>[1620]</td><td>Angle moteur</td><td>Afficher le décalage de l’angle du codeur/résolveur actuel par rapport à la position d’indice. La plage de valeurs 0 à 65535 correspond à 0 à 2 x pi (radians).</td></tr>
<tr><td>[1621]</td><td>Torque [%] High Res.</td><td>La valeur affichée correspond au couple en % du couple nominal, avec signe et une résolution de 0,1 %, appliqué à l’arbre moteur.</td></tr>
<tr><td>[1622]</td><td>Couple [%]</td><td>Charge du moteur en cours en pourcentage du couple moteur nominal.</td></tr>
<tr><td>[1623]</td><td>Motor Shaft Power [kW]</td><td>Afficher la puissance appliquée à l’arbre moteur. Il s’agit d’une estimation basée sur le couple de l’arbre moteur et la vitesse<br>du moteur. La vitesse du moteur est estimée, sauf en cas de fonctionnement en boucle fermée de vitesse.</td></tr>
<tr><td>[1624]</td><td>Calibrated Stator Resistance</td><td>Affiche la résistance stator étalonnée.</td></tr>
<tr><td>[1626]</td><td>Puissance filtrée[kW]</td><td></td></tr>
<tr><td>[1627]</td><td>Puissance filtrée[CV]</td><td></td></tr>
<tr><td>[1630]</td><td>DC Link Voltage</td><td>Tension du bus CC dans le variateur.</td></tr>
</table>
</div>

![](../../_img/p0058-02.png){width=701px}

<span id="page-59"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1631]</td><td>System Temp.</td><td>Afficher la mesure combinée (la plus élevée) de la température interne du système.</td></tr>
<tr><td>[1632]</td><td>Puis.Frein. /s</td><td>Puissance de freinage instantanée transmise à une résistance de freinage externe. Indiquée sous forme d’une valeur instantanée.</td></tr>
<tr><td>[1633]</td><td>Puis.Frein. /2 min</td><td>Puissance de freinage transmise à une résistance de freinage externe. La puissance moyenne est constamment calculée pour les 120 dernières secondes.</td></tr>
<tr><td>[1634]</td><td>Temp. radiateur</td><td>Température actuelle du radiateur du variateur. La limite de désactivation est de 95 ±5 °C (203 ±9 °F) ; le rétablissement intervient à 70 ±5 °C (158 ±9 °F).</td></tr>
<tr><td>[1635]</td><td>Thermique onduleur</td><td>Charge des onduleurs en pourcentage.</td></tr>
<tr><td>[1636]</td><td>InomVLT Inom VLT</td><td>Courant nominal de l’onduleur.</td></tr>
<tr><td>[1637]</td><td>ImaxVLT max VLT</td><td>Courant maximal de l’onduleur.</td></tr>
<tr><td>[1638]</td><td>Etat ctrl log avancé</td><td>État de l’événement exécuté par le contrôleur.</td></tr>
<tr><td>[1639]</td><td>Temp. carte ctrl.</td><td>Température de la carte de commande.</td></tr>
<tr><td>[1642]</td><td>Service Log Counter</td><td>Affiche le nombre de journaux enregistrés dans le fichier Service Log.</td></tr>
<tr><td>[1643]</td><td>État actions tempo</td><td>Voir le groupe de paramètres 23-0* Actions tempo.</td></tr>
<tr><td>[1645]</td><td>Motor Phase U Current</td><td>Affiche le courant de phase moteur U.</td></tr>
<tr><td>[1646]</td><td>Motor Phase V Current</td><td>Affiche le courant de phase moteur V.</td></tr>
<tr><td>[1647]</td><td>Motor Phase W Current</td><td>Affiche le courant de phase moteur W.</td></tr>
<tr><td>[1648]</td><td>Speed. Ref. After Ramp [RPM]</td><td>Ce paramètre affiche la référence donnée au variateur après la rampe de vitesse en tr/min.</td></tr>
<tr><td>[1650]</td><td>Réf.externe</td><td>Somme des références externes en pourcentage, c.-à-d. somme des réf. analogiques/impulsionnelles/bus.</td></tr>
<tr><td>[1652]</td><td>Signal de retour [Unité]</td><td>Valeur de référence des entrées digitales programmées.</td></tr>
<tr><td>[1653]</td><td>Référence pot. dig.</td><td>Afficher la contribution du potentiomètre digital au signal de retour de référence réel.</td></tr>
<tr><td>[1654]</td><td>Retour 1 [Unité]</td><td></td></tr>
<tr><td>[1655]</td><td>Retour 2 [Unité]</td><td></td></tr>
<tr><td>[1656]</td><td>Retour 3 [Unité]</td><td></td></tr>
<tr><td>[1658]</td><td>Sortie PID [%]</td><td></td></tr>
<tr><td>[1659]</td><td>Adjusted setpoint</td><td></td></tr>
<tr><td>[1660]</td><td>Entrée dig.</td><td>État du signal délivré par les 6 bornes digitales (18, 19, 27, 29,<br>32 et 33). Il existe 16 bits au total, mais seuls six d’entre eux sont utilisés. L’entrée 18 correspond au bit le plus à gauche parmi les bits utilisés. Signal faible = 0 ; signal haut = 1.</td></tr>
<tr><td>[1661]</td><td>Régl.commut.born.53</td><td>Réglage de la borne d’entrée 53. Courant = 0 ; tension = 1.</td></tr>
<tr><td>[1662]</td><td>Entrée ANA 53</td><td>Valeur réelle sur l’entrée 53 comme une valeur de référence ou de protection.</td></tr>
<tr><td>[1663]</td><td>Régl.commut.born.54</td><td>Réglage de la borne d’entrée 54. Courant = 0 ; tension = 1.</td></tr>
</table>
</div>

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1664]</td><td>Entrée ANA 54</td><td>Valeur réelle sur l’entrée 54 comme une valeur de référence ou de protection.</td></tr>
<tr><td>[1665]</td><td>Sortie ANA 42 [ma]</td><td>Valeur réelle en mA sur la sortie 42 en mA. Utiliser le paramètre 6-50 S.born.42 pour sélectionner la valeur à afficher.</td></tr>
<tr><td>[1666]</td><td>Sortie digitale [bin]</td><td>Valeur binaire de toutes les sorties digitales.</td></tr>
<tr><td>[1667]</td><td>Freq. Input #29 [Hz]</td><td>Valeur réelle de la fréquence appliquée sur la borne 29 comme entrée impulsionnelle.</td></tr>
<tr><td>[1668]</td><td>Freq. Input #33 [Hz]</td><td>Valeur réelle de la fréquence appliquée sur la borne 33 comme entrée impulsionnelle.</td></tr>
<tr><td>[1669]</td><td>Sortie impulsions 27 [Hz]</td><td>Valeur réelle des impulsions appliquées à la borne 27 en mode sortie digitale.</td></tr>
<tr><td>[1670]</td><td>Sortie impulsions 29 [Hz]</td><td>Valeur réelle des impulsions appliquées à la borne 29 en mode sortie digitale.</td></tr>
<tr><td>[1671]</td><td>Sortie relais [bin]</td><td>Afficher les réglages de tous les relais.</td></tr>
<tr><td>[1672]</td><td>Compteur A</td><td>Dépend de l’application (p. ex. contrôle SLC).</td></tr>
<tr><td>[1673]</td><td>Compteur B</td><td>Dépend de l’application (p. ex. contrôle SLC).</td></tr>
<tr><td>[1675]</td><td>Entrée ANA X30/11</td><td>Valeur réelle sur l’entrée X30/11 comme valeur de référence ou de protection.</td></tr>
<tr><td>[1676]</td><td>Entrée ANA X30/12</td><td>Valeur réelle sur l’entrée X30/12 comme valeur de référence ou de protection.</td></tr>
<tr><td>[1677]</td><td>Sortie ANA X30/8 [mA]</td><td>Valeur réelle en mA sur la sortie X30/8. Utiliser le paramètre 6-60 Sortie borne X30/8 pour sélectionner la valeur à afficher.</td></tr>
<tr><td>[1678]</td><td>Sortie ANA X45/1 [mA]</td><td>Renvoie la valeur de sortie sur la borne.</td></tr>
<tr><td>[1679]</td><td>Sortie ANA X45/3 [mA]</td><td>Renvoie la valeur de sortie sur la borne.</td></tr>
<tr><td>[1680]</td><td>Mot ctrl.1 bus</td><td>Mot de contrôle (CTW) reçu du maître bus.</td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td>Valeur de référence principale envoyée avec le mot de contrôle par le maître bus.</td></tr>
<tr><td>[1684]</td><td>Impulsion démarrage</td><td>Mot d’état élargi de l’option de communication du bus de terrain.</td></tr>
<tr><td>[1685]</td><td>Mot ctrl.1 port FC</td><td>Mot de contrôle (CTW) reçu du maître bus.</td></tr>
<tr><td>[1686]</td><td>Réf.1 port FC</td><td>Mot d’état (STW) envoyé au maître bus.</td></tr>
<tr><td>[1687]</td><td>Bus Readout Alarm/Warning</td><td>Afficher les numéros hexadécimaux d’alarme et d’avertissement lisibles par l’homme tel qu’affichés dans le journal des alarmes.</td></tr>
<tr><td>[1690]</td><td>Mot d’alarme</td><td>Une ou plusieurs alarmes en code hexadécimal.</td></tr>
<tr><td>[1691]</td><td>Mot d’alarme 2</td><td>Une ou plusieurs alarmes en code hexadécimal.</td></tr>
<tr><td>[1692]</td><td>Mot avertis.</td><td>Un ou plusieurs avertissements en code hexadécimal.</td></tr>
<tr><td>[1693]</td><td>Mot d’avertissement 2</td><td>Un ou plusieurs avertissements en code hexadécimal.</td></tr>
<tr><td>[1694]</td><td>Ext. élargi</td><td>Un ou plusieurs états en code hexadécimal.</td></tr>
<tr><td>[1695]</td><td>Ext. élargi 2</td><td>Un ou plusieurs états en code hexadécimal.</td></tr>
</table>
</div>

<span id="page-61"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1696]</td><td>Mot maintenance</td><td>Les bits reflètent l’état des événements de maintenance préventive programmés dans le groupe de paramètres 23-1* Maintenance.</td></tr>
<tr><td>[1697]</td><td>Alarm Word 3</td><td>Affiche le mot d’alarme 3 sous forme de valeur hexadécimale.</td></tr>
<tr><td>[1698]</td><td>Warning Word 3</td><td>Affiche le mot d’avertissement 3 sous forme de valeur hexadécimale.</td></tr>
<tr><td>[1830]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[1831]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[1832]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[1833]</td><td>Entrée ANA X42/7</td><td></td></tr>
<tr><td>[1834]</td><td>Entrée ANA X42/9</td><td></td></tr>
<tr><td>[1835]</td><td>Entrée ANA X42/11</td><td></td></tr>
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
<tr><td>[1847]</td><td>Last warning</td><td>Ce paramètre affiche le dernier avertissement.</td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td>Ce paramètre indique combien de fois le dernier avertissement a été actif.</td></tr>
<tr><td>[1860]</td><td>Digital Input 2</td><td></td></tr>
<tr><td>[1870]</td><td>Mains Voltage</td><td>Afficher la mesure de la tension réseau.</td></tr>
<tr><td>[1871]</td><td>Mains Frequency</td><td>Afficher la mesure de la fréquence réseau.</td></tr>
<tr><td>[1872]</td><td>Mains Imbalance</td><td>Afficher le déséquilibre maximal mesuré pour les 3 mesures réseau phase à phase.</td></tr>
<tr><td>[1873]</td><td>Worst Inrush</td><td>Identifie la précharge active qui produit les données indiquées au paramètre 18-70 Mains Voltage, au paramètre 18-71 Mains Frequency, au paramètre 18-72 Mains Imbalance, et au paramètre 18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, etc.</td></tr>
<tr><td>[1874]</td><td>Inrush Mode</td><td>Mode rapporté de chaque carte de précharge/inrush.<br>Valeurs : 0 = unknown, 1 = inrush, 2 = running.<br>Indices : 0 = inrush 1, 1 = inrush 2, etc.</td></tr>
<tr><td>[1875]</td><td>Rectifier DC Volt.</td><td>Afficher la tension CC mesurée sur le module redresseur.</td></tr>
</table>
</div>

![](../../_img/p0061-02.png){width=720px}

<span id="page-62"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1876]</td><td>Mains Voltage2</td><td>Afficher la mesure de la tension réseau.<br>Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, etc.</td></tr>
<tr><td>[1877]</td><td>Mains Frequency2</td><td>Afficher la mesure de la fréquence réseau.<br>Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, etc.</td></tr>
<tr><td>[1878]</td><td>Mains Imbalance2</td><td>Afficher le déséquilibre maximal mesuré pour les 3 mesures réseau phase à phase.<br>Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, etc.</td></tr>
<tr><td>[1879]</td><td>Rectifier DC Volt.2</td><td>Afficher la tension CC mesurée sur le module redresseur.<br>Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, etc.</td></tr>
<tr><td>[2117]</td><td>Réf. ext. 1 [unité]</td><td></td></tr>
<tr><td>[2118]</td><td>Retour ext. 1 [unité]</td><td></td></tr>
<tr><td>[2119]</td><td>Sortie ext. 1 [%]</td><td></td></tr>
<tr><td>[2137]</td><td>Réf. ext. 2 [unité]</td><td></td></tr>
<tr><td>[2138]</td><td>Retour ext. 2 [unité]</td><td></td></tr>
<tr><td>[2139]</td><td>Sortie ext. 2 [%]</td><td></td></tr>
<tr><td>[2157]</td><td>Réf. ext. 3 [unité]</td><td></td></tr>
<tr><td>[2158]</td><td>Retour ext. 3 [unité]</td><td></td></tr>
<tr><td>[2159]</td><td>Sortie ext. [%]</td><td></td></tr>
<tr><td>[2230]</td><td>Puiss. sans débit</td><td></td></tr>
<tr><td>[2316]</td><td>Texte maintenance</td><td>Affichage de messages personnalisés pour l’élément et l’action de maintenance.</td></tr>
<tr><td>[2580]</td><td>État cascade</td><td></td></tr>
<tr><td>[2581]</td><td>État pompes</td><td></td></tr>
<tr><td>[3110]</td><td>Mot état bipasse</td><td>Afficher l’état du bipasse en valeur hexadécimale.</td></tr>
<tr><td>[3111]</td><td>Heures fct bipasse</td><td>Afficher le nombre d’heures de fct du moteur en mode bipasse. Le compteur peut être réinitialisé au paramètre 15-07 Reset compt. heures de fonction. La valeur est enregistrée à la mise hors tension du variateur.</td></tr>
<tr><td>[3126]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[3127]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[3128]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[3129]</td><td>Capteur de pression 4</td><td></td></tr>
<tr><td>[3130]</td><td>Pressure sens cmp state</td><td></td></tr>
<tr><td>[3131]</td><td>Pressure sens toggle</td><td></td></tr>
<tr><td>[3401]</td><td>Ecriture PCD 1 sur MCO</td><td></td></tr>
<tr><td>[3402]</td><td>Ecriture PCD 2 sur MCO</td><td></td></tr>
</table>
</div>

![](../../_img/p0062-02.png){width=701px}

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3403]</td><td>Ecriture PCD 3 sur MCO</td><td></td></tr>
<tr><td>[3404]</td><td>Ecriture PCD 4 sur MCO</td><td></td></tr>
<tr><td>[3405]</td><td>Ecriture PCD 5 sur MCO</td><td></td></tr>
<tr><td>[3406]</td><td>Ecriture PCD 6 sur MCO</td><td></td></tr>
<tr><td>[3407]</td><td>Ecriture PCD 7 sur MCO</td><td></td></tr>
<tr><td>[3408]</td><td>Ecriture PCD 8 sur MCO</td><td></td></tr>
<tr><td>[3409]</td><td>Ecriture PCD 9 sur MCO</td><td></td></tr>
<tr><td>[3410]</td><td>Ecriture PCD 10 sur MCO</td><td></td></tr>
<tr><td>[3421]</td><td>Lecture PCD 1 de MCO</td><td></td></tr>
<tr><td>[3422]</td><td>Lecture PCD 2 de MCO</td><td></td></tr>
<tr><td>[3423]</td><td>Lecture MCO par PCD 3</td><td></td></tr>
<tr><td>[3424]</td><td>Lecture MCO par PCD 4</td><td></td></tr>
<tr><td>[3425]</td><td>Lecture MCO par PCD 5</td><td></td></tr>
<tr><td>[3426]</td><td>Lecture MCO par PCD 6</td><td></td></tr>
<tr><td>[3427]</td><td>Lecture MCO par PCD 7</td><td></td></tr>
<tr><td>[3428]</td><td>Lecture MCO par PCD 8</td><td></td></tr>
<tr><td>[3429]</td><td>Lecture MCO par PCD 9</td><td></td></tr>
<tr><td>[3430]</td><td>Lecture MCO par PCD 10</td><td></td></tr>
<tr><td>[4521]</td><td>État</td><td></td></tr>
<tr><td>[4522]</td><td>Progress</td><td></td></tr>
<tr><td>[4523]</td><td>Baseline Failure</td><td></td></tr>
<tr><td>[4590]</td><td>Stator [%]</td><td></td></tr>
<tr><td>[4591]</td><td>Load [%]</td><td></td></tr>
<tr><td>[4592]</td><td>Sensor 1 [%]</td><td></td></tr>
<tr><td>[4593]</td><td>Sensor 1 [unit]</td><td></td></tr>
<tr><td>[4594]</td><td>Sensor 2 [%]</td><td></td></tr>
<tr><td>[4595]</td><td>Sensor 2 [unit]</td><td></td></tr>
<tr><td>[4596]</td><td>Sensor 3 [%]</td><td></td></tr>
<tr><td>[4597]</td><td>Sensor 3 [unit]</td><td></td></tr>
<tr><td>[4598]</td><td>Sensor 4 [%]</td><td></td></tr>
<tr><td>[4599]</td><td>Sensor 4 [unit]</td><td></td></tr>
</table>
</div>

### 0-21 Affich. ligne 1.2 petit

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 1, au milieu.

<span id="page-64"></span>

### 0-22 Affich. ligne 1.3 petit

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 1, à droite.

### 0-23 Affich. ligne 2 grand

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 2.

### 0-24 Affich. ligne 3 grand

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 3.

### 0-25 Mon menu personnel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [20]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir jusqu’à 50 paramètres qui apparaîtront dans _Q1 Menu personnel_ accessible via la touche [Quick Menu] sur le LCP. Les paramètres sont affichés dans _Q1 Personal Menu_ selon l’ordre programmé dans ce paramètre de tableau. Supprimer des paramètres en réglant la valeur sur 0000. Par exemple, cela peut être utilisé pour offrir un accès simple et rapide à 50 paramètres maximum, devant être modifiés régulièrement (pour des raisons de maintenance de l’installation p. ex.).
