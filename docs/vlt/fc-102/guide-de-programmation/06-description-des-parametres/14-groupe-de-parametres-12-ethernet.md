# 6.14 Groupe de paramètres 12- Ethernet

## 6.14.1 12-0* Réglages IP

#### 12-00 Attribution adresse IP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données : Uint8</td><td>Changement pendant l’exploitation : Vrai</td><td></td><td></td></tr>
</table>
</div>

Sélectionner la méthode d’attribution de l’adresse IP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Manuel</td><td>Régler l’adresse IP au paramètre 12-01 Adresse IP.</td></tr>
<tr><td>[1]</td><td>DHCP</td><td>Attribuer l’adresse IP via le serveur DHCP.</td></tr>
<tr><td>[2]</td><td>BOOTP</td><td>Attribuer l’adresse IP via le serveur BOOTP.</td></tr>
<tr><td>[3]</td><td>Désactiver</td><td></td></tr>
<tr><td>[10]</td><td>DCP</td><td>Attribuer l’adresse IP via le serveur DCP.</td></tr>
<tr><td>[20]</td><td>From node ID</td><td></td></tr>
</table>
</div>

#### 12-01 Adresse IP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Configurer l’adresse IP de l’option. Lecture seule si le paramètre 12-00 Attribution adresse IP est réglé sur [1] DHCP, [2] BOOTP ou via les commutateurs DIP.

#### 12-02 Masque sous-réseau

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Configurer le masque sous-réseau IP de l’option. Lecture seule si le paramètre 12-00 Attribution adresse IP est réglé sur [1] DHCP ou [2] BOOTP.

#### 12-03 Passerelle par défaut

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-275"></span>

Configure la passerelle IP par défaut de l’option. Lecture seule si le paramètre 12-00 Attribution adresse IP est réglé sur [1] DHCP ou [2] BOOTP. Dans un réseau non routé, cette adresse est réglée sur l’adresse IP du dispositif d’E/S.

#### 12-04 Serveur DHCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Un cycle de puissance est nécessaire après le réglage manuel des paramètres IP.

Ce paramètre est en lecture seule. Il affiche l’adresse IP du serveur DHCP ou BOOTP trouvé.

#### 12-05 Bail expire

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, dépend de la taille</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeDifferenceWithDateIndication</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il affiche le temps de bail pour l’adresse IP actuelle attribuée par DHCP.

#### 12-06 Serveurs nom

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295, tableau [2]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Adresses IP des serveurs de noms de domaine. Peut être automatiquement attribué si DHCP est utilisé.

#### 12-07 Nom de domaine

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 48</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[48]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Nom de domaine du réseau rattaché. Peut être automatiquement attribué si le réseau DHCP est utilisé.

#### 12-08 Nom d’hôte

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 48</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[48]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0275-18.png){width=720px}

<span id="page-276"></span>

**REMARQUE**

L’écran du variateur affiche uniquement les 19 premiers caractères, mais les autres caractères sont enregistrés dans le variateur.

Nom (donné) logique de l’option.

#### 12-09 Adresse physique

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 17</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[17]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il affiche l’adresse physique (MAC) de l’option.

## 6.14.2 12-1* Paramètres lien Ethernet

#### 12-10 État lien

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de lien</td><td>Type de paramètre :</td><td>Option, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il affiche l’état du lien des ports Ethernet. L’indice [0] est utilisé pour le port 1, et l’indice [1] est utilisé pour le port 2. Pour EtherCAT, l’indice [0] correspond au port d’entrée et l’indice [1] au port de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de lien</td><td></td></tr>
<tr><td>[1]</td><td>Lien</td><td></td></tr>
</table>
</div>

#### 12-11 Durée lien

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeDifferenceWithDateIndication</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la durée du lien actuel sur chaque port en jj:hh:mm:ss.

#### 12-12 Négociation auto

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Actif</td><td>Type de paramètre :</td><td>Option, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Configure la négociation auto des paramètres de la liaison Ethernet pour chaque port : actif ou inactif. La vitesse de lien et le lien duplex peuvent être configurés au paramètre 12-13 Vitesse lien et au paramètre 12-14 Lien duplex.

<span id="page-277"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td></td></tr>
<tr><td>[1]*</td><td>Actif</td><td></td></tr>
</table>
</div>

#### 12-13 Vitesse lien

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option, tableau [2]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Force la vitesse de lien pour chaque port sur 10 ou 100 Mbps. Si le paramètre 12-12 Négociation auto est réglé sur [0] On, ce paramètre est en lecture seule et affiche la vitesse de lien réelle. Si aucun lien n’est présent, Aucun s’affiche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>10 Mbps</td><td></td></tr>
<tr><td>[2]</td><td>100 Mbps</td><td></td></tr>
</table>
</div>

#### 12-14 Lien duplex

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Duplex intégral</td><td>Type de paramètre :</td><td>Option, tableau [2]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Force le duplex pour chaque port sur Duplex intégral/semi-duplex. Si le paramètre 12-12 Négociation auto est réglé sur [1] Actif, ce paramètre est en lecture seule.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Semi-duplex</td><td></td></tr>
<tr><td>[1]*</td><td>Duplex intégral</td><td></td></tr>
</table>
</div>

#### 12-18 Supervisor MAC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [2]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[6]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Adresses MAC des superviseurs actuellement actifs.

#### 12-19 Supervisor IP Addr.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [2]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-278"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Adresses IP des superviseurs actuellement actifs.

## 6.14.3 12-2* Données de process

#### 12-20 Instance de ctrl

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il indique la liaison avec le maître.

- Sur EtherNET/IP : Si aucune connexion CIP n’est présente, Aucun s’affiche.

- Sur EtherCAT : Si aucune connexion n’est active, Aucun s’affiche, ou le PDO actif est indiqué.

#### 12-21 Proc./Ecrit.config.données

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Option, tableau [20]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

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
<tr><td>[380]</td><td>Jog/homing ramp time jog ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Temps rampe arrêt rapide</td><td></td></tr>
<tr><td>[411]</td><td>Vit. mot., limite infér. [tr/min]</td><td></td></tr>
<tr><td>[412]</td><td>Vitesse moteur limite basse [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Vit.mot., limite supér. [tr/min]</td><td></td></tr>
<tr><td>[414]</td><td>Vitesse moteur limite haute [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Mode moteur limite couple</td><td></td></tr>
<tr><td>[417]</td><td>Mode générateur limite couple</td><td></td></tr>
</table>
</div>

![](../_img/p0278-12.png){width=701px}

<span id="page-279"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[1685]</td><td>Mot ctrl.1 port FC</td><td></td></tr>
<tr><td>[1686]</td><td>Réf.1 port FC</td><td></td></tr>
</table>
</div>

#### 12-22 Proc./Lect.config.données

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Option, tableau [20]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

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
</table>
</div>

![](../_img/p0279-04.png){width=720px}

<span id="page-280"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[1644]</td><td>Speed error [RPM]</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td></td></tr>
</table>
</div>

<span id="page-281"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
</table>
</div>

<span id="page-282"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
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
</table>
</div>

#### 12-27 Maître principal

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295, tableau [2]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[4]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Contient les adresses IP valides pour les maîtres autorisés à contrôler cet esclave. Si les deux indices sont réglés sur 0.0.0.0, tous les maîtres ont accès.

#### 12-28 Stock.val.données

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-283"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre active une fonction qui enregistre toutes les valeurs de paramètre dans la mémoire non volatile (EEPROM) pour conserver les valeurs de paramètre à la mise hors tension. Le paramètre revient à [0] Inactif.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Stock.tous les proc.||
|[2]|Stock.tous les proc.||
|12-29 Toujours stocker|||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Active une fonction qui enregistre toujours les données de paramètre reçues dans la mémoire non volatile (EEPROM).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

## 6.14.4 12-3* EtherNet/IP

12-30 Avertis.par.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il affiche le mot d’état à 16 bits spécifique EtherNet/IP.

**Tableau 38: Mot d’état 16 bits, EtherNet/IP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Possédé</td></tr>
<tr><td>1</td><td>Inutilisé</td></tr>
<tr><td>2</td><td>Configuré</td></tr>
<tr><td>3</td><td>Inutilisé</td></tr>
<tr><td>4</td><td>Inutilisé</td></tr>
<tr><td>5</td><td>Inutilisé</td></tr>
<tr><td>6</td><td>Inutilisé</td></tr>
<tr><td>7</td><td>Inutilisé</td></tr>
<tr><td>8</td><td>Panne réparable mineure</td></tr>
</table>
</div>

<span id="page-284"></span>

**Tableau 38: Mot d’état 16 bits, EtherNet/IP -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>9</td><td>Panne irrémédiable mineure</td></tr>
<tr><td>10</td><td>Panne réparable majeure</td></tr>
<tr><td>11</td><td>Panne irrémédiable majeure</td></tr>
<tr><td>12</td><td>Inutilisé</td></tr>
<tr><td>13</td><td>Inutilisé</td></tr>
<tr><td>14</td><td>Inutilisé</td></tr>
<tr><td>15</td><td>Inutilisé</td></tr>
</table>
</div>

#### 12-31 Réf.NET

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la source de référence dans l’instance 21/71.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

#### 12-32 Ctrl.NET

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uin8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la source de contrôle dans l’instance 21/71.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

#### 12-33 Révision CIP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il affiche la version CIP de l’option logicielle.

<span id="page-285"></span>

#### 12-34 Code produit CIP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Affiche le code produit CIP.

#### 12-35 Paramètre EDS

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [1000]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est utilisé pour configurer le variateur via DeviceNet et construire le fichier EDS.

#### 12-37 Retard inhibition COS

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Retard inhibition COS en lecture seule. Si l’option est définie pour fct COS, régler retard inhibit° dans télégramme Forward Open pour éviter que les changements continus des données PCD ne génèrent un trafic réseau important. Retard d’inhibit° en ms, 0=désactivé.

#### 12-38 Filtre COS

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Filtres PCD de changement d’état. Crée un masque filtre pour chaque mot de données de traitement en fct en mode COS. Les bits seuls dans les PCD sont filtrés en entrée/sortie.

## 6.14.5 12-4* Modbus TCP

#### 12-40 Paramètre d’état

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il affiche le mot d’état à 16 bits spécifique du Modbus TCP.

<span id="page-286"></span>

**Tableau 39: Mot d’état 16 bits, Modbus TCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Bit = [0]</strong></th><th><strong>Bit = [1]</strong></th></tr>
<tr><td>0</td><td>État lien port 1</td><td>Déconnecté</td><td>Connecté</td></tr>
<tr><td>1</td><td>État lien port 2</td><td>Déconnecté</td><td>Connecté</td></tr>
<tr><td>2</td><td>Vitesse de connexion</td><td>0/10 Mbps</td><td>100 Mbps</td></tr>
<tr><td>3</td><td>Lien duplex</td><td>Semi</td><td>Intégral</td></tr>
<tr><td>4</td><td>Communication port 502</td><td>Non</td><td>Oui</td></tr>
<tr><td>5</td><td>INUTILISÉ</td><td>–</td><td>–</td></tr>
<tr><td>6</td><td>Adresse IP valide</td><td>Non</td><td>Oui</td></tr>
<tr><td>7</td><td>Tempo Modbus (30 s)</td><td>Non</td><td>Oui</td></tr>
<tr><td>8</td><td>IP double</td><td>Non</td><td>Oui</td></tr>
<tr><td>9</td><td>Erreur registre 7</td><td>Non</td><td>Oui</td></tr>
<tr><td>10</td><td>Serveur FTP</td><td>Désactivé</td><td>Activé</td></tr>
<tr><td>11</td><td>Serveur HTTP</td><td>Désactivé</td><td>Activé</td></tr>
<tr><td>12</td><td>Serveur SMTP</td><td>Désactivé</td><td>Activé</td></tr>
<tr><td>13</td><td>Diagnostic du câble</td><td>Désactivé</td><td>Activé</td></tr>
<tr><td>14</td><td>Croisement auto</td><td>Désactivé</td><td>Activé</td></tr>
<tr><td>15</td><td>IPMG</td><td>Désactivé</td><td>Activé</td></tr>
</table>
</div>

#### 12-41 Compt.message esclave

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Il affiche le nombre de messages Modbus reçus et traités par le variateur suiveur.

#### 12-42 Comptage message exception esclave

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Indique le nombre de messages Modbus pour lesquels le suiveur a envoyé une réponse d’exception.

## 6.14.6 12-4* Fieldbus Extension

#### 12-49 Ethernet Extended Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0xFFFFFFFF, tableau [8]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

![](../_img/p0286-12.png){width=701px}

<span id="page-287"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre fournit des informations supplémentaires à partir de la communication Ethernet.

## 6.14.7 12-8* Autres services Ethernet

#### 12-80 Serveur FTP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Active/désactive le serveur FTP intégré.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td>Désactiver le serveur FTP intégré.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>Activer le serveur FTP intégré.</td></tr>
<tr><td>[2]</td><td>Enabled with TLS</td><td></td></tr>
</table>
</div>

#### 12-81 Serveur HTTP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

##### Active/désactive le serveur (Web) HTTP intégré.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td>Désactiver le serveur (Web) HTTP intégré.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>Activer le serveur (Web) HTTP intégré.</td></tr>
</table>
</div>

#### 12-82 Service SMTP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Active/désactive le service (e-mail) SMTP intégré de l’option.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td>Désactiver le service (e-mail) SMTP de l’option.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>Activer le service (e-mail) SMTP de l’option.</td></tr>
</table>
</div>

<span id="page-288"></span>

#### 12-83 SNMP Agent

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour activer ou désactiver l’agent SNMP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Désactiver l’agent SNMP.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td>Activer l’agent SNMP.</td></tr>
</table>
</div>

#### 12-84 Address Conflict Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour détecter et résoudre les conflits d’adresse IP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

#### 12-85 ACD Last Conflict

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>OctStr[35]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Nom de l’adresse IP à l’origine du conflit d’adresse le plus récent.

#### 12-89 Port canal fiche transparent

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Configure le n° de port TCP pour le canal fiche transitoire. Permet d’envoyer des télégrammes FC de façon transitoire sur Ethernet via TCP. La valeur par défaut de 4000,0 indique désactivé.

<span id="page-289"></span>

## 6.14.8 12-9* Services Ethernet avancés

#### 12-90 Diagnostic câble

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Active/désactive la fonction de diagnostic de câble avancée. Si activée, la distance jusqu’aux erreurs de câble peut être consultée au paramètre 12-93 Longueur erreur câble. Le paramètre revient au réglage par défaut [0] Désactivé une fois le diagnostic fini.

**REMARQUE**

La fonction de diagnostic câble est uniquement émise sur les ports sans lien (voir le paramètre 12-10 État lien).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>Activé</td><td></td></tr>
</table>
</div>

#### 12-91 Croisement auto

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

La désactivation de cette fonction de croisement automatique exige des câbles Ethernet croisés pour connecter en série les options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>Activé</td><td></td></tr>
</table>
</div>

#### 12-92 Surveillance IGMP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

L’activation de la fonction de surveillance IGMP évite l’inondation de la pile de protocoles Ethernet. Les paquets multidiffusion sont uniquement transférés aux ports qui sont membres du groupe multidiffusion.

<span id="page-290"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>La fonction de surveillance IGMP est désactivée.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td>La fonction de surveillance IGMP est activée.</td></tr>
</table>
</div>

#### 12-93 Longueur erreur câble

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [2]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Si le diagnostic des câbles est activé au paramètre 12-90 Diagnostic câble, une commutation intégrée est possible par réflectométrie avec indication temporelle (TDR). Il s’agit d’une technique de mesure qui détecte des problèmes de câblage courants (ex. : circuits ouverts, court-circuits, impédance incorrecte ou rupture des câbles de transmission). La distance de l’option à l’erreur s’affiche en mètres avec une précision de ±2 m (6,6 pi). 0 = aucune erreur n’est détectée.

#### 12-94 Protection tempête de diffusion

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-1</td><td>Type de paramètre :</td><td>Plage, -1 à 20 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le commutateur intégré permet d’éviter que le système ne reçoive trop de paquets de diffusion qui peuvent épuiser les ressources réseau La valeur indique un pourcentage de la largeur de bande totale qui est autorisée pour les messages de diffusion. Exemple : Inactif signifie que le filtre a été désactivé ; tous les messages de diffusion sont transmis. La valeur 0 % signifie qu’aucun message de diffusion n’est transmis. Une valeur de 10 % signifie que 10 % de la largeur de bande totale est autorisée pour les messages de diffusion. Si la quantité de messages de diffusion dépasse le seuil de 10 %, ces messages sont bloqués.

#### 12-95 Filtre tempête de diffusion

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>120</td><td>Type de paramètre :</td><td>Plage, 0 à 3600</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

S’applique au paramètre 12-94 Protection tempête de diffusion si la protection contre les tempêtes de diffusion inclut également les télégrammes multidiffusion.

#### 12-96 Config. port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Activer ou désactiver la fonction de duplication de port. La fonction est utilisée pour le dépannage avec outil d’analyse de réseau.

<span id="page-291"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Normal</td><td></td></tr>
<tr><td>[1]</td><td>Dupliquer port 1 &gt; 2</td><td></td></tr>
<tr><td>[2]</td><td>Dupliquer port 2 &gt; 1</td><td></td></tr>
<tr><td>[10]</td><td>Port 1 désactivé</td><td></td></tr>
<tr><td>[11]</td><td>Port 2 désactivé</td><td></td></tr>
<tr><td>[254]</td><td>Dupliquer port int. &gt; 1</td><td></td></tr>
<tr><td>[255]</td><td>Dupliquer port int. &gt; 2</td><td></td></tr>
</table>
</div>

#### 12-97 QoS Priority

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 63, tableau [7]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Chaque indice définit la valeur DSCP de différents types de messages prioritaires QoS.

#### 12-98 Compteurs interface

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967296, tableau [11]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Les compteurs interface avancés provenant du commutateur intégré peuvent servir au dépannage de 1<sup>er</sup> niveau. Le paramètre montre une somme port 1 + port 2.

#### 12-99 Compteurs médias

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967296, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est en lecture seule. Les compteurs interface avancés provenant du commutateur intégré peuvent servir au dépannage de 1<sup>er</sup> niveau. Le paramètre montre une somme port 1 + port 2.
