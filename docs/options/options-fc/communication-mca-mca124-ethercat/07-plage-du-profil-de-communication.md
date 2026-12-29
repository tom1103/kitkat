# 7 Plage du profil de communication

La section décrit la disposition générale de la plage de communication EtherCAT prise en charge. Les objets de données de process sont définis dans cette plage.

## 7.2 1000-1FFF Plage des objets de communication

### 7.2.1 1000 - 1FFF Aperçu des objets de communication

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice (hex)</td><td>Objets (nom symbolique)</td><td>Nom</td><td>Type</td><td>Lecture/écriture</td></tr>
<tr><td>1000</td><td>VAR</td><td>Type de dispositif</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>1001</td><td>VAR</td><td>Registre d'erreur</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1002</td><td>VAR</td><td>Registre d'état du fabricant</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>1003</td><td>ARRAY</td><td>Champ d'erreur prédéfini</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>1008</td><td>VAR</td><td>Nom du dispositif du fabricant</td><td>VISIBLE_STRING</td><td>constant</td></tr>
<tr><td>1009</td><td>VAR</td><td>Version du matériel du fabricant</td><td>VISIBLE_STRING</td><td>constant</td></tr>
<tr><td>100A</td><td>VAR</td><td>Version du logiciel du fabricant</td><td>VISIBLE_STRING</td><td>constant</td></tr>
<tr><td>1010</td><td>ARRAY</td><td>Enregistrer les paramètres</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1011</td><td>ARRAY</td><td>Restaurer les paramètres par défaut</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1018</td><td>RECORD</td><td>Objet identité</td><td>Identité (23h)</td><td>ro</td></tr>
<tr><td>1100</td><td>VAR</td><td>Adresse EtherCAT</td><td>UNSIGNED16</td><td>ro</td></tr>
<tr><td>1110</td><td>ARRAY</td><td>Adresse MAC virtuelle</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1111</td><td>ARRAY</td><td>Info adresse IP virtuelle</td><td>UNSIGNED8</td><td>rw</td></tr>
<tr><td>1616</td><td>ARRAY</td><td>Recevoir les paramètres PDO</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1A16</td><td>ARRAY</td><td>Transmettre les paramètres PDO</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1C00</td><td>RECORD</td><td>Type de gestionnaire de synchronisation</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1C12</td><td>RECORD</td><td>Attribution RxPDO</td><td>UNSIGNED16</td><td>rw</td></tr>
<tr><td>1C13</td><td>RECORD</td><td>Attribution TxPDO</td><td>UNSIGNED16</td><td>rw</td></tr>
<tr><td>2000-5FFF</td><td></td><td>Plage spécifique au fournisseur</td><td>Voir la description</td><td></td></tr>
<tr><td>6040</td><td>VAR</td><td>Mot de contrôle</td><td>UNSIGNED16</td><td>rw</td></tr>
<tr><td>6041</td><td>VAR</td><td>Mot d'état</td><td>UNSIGNED16</td><td>ro</td></tr>
<tr><td>6042</td><td>VAR</td><td>Vl_vitesse_cible</td><td>SIGNED16</td><td>rw</td></tr>
<tr><td>6043</td><td>VAR</td><td>Vl_demande_vitesse</td><td>SIGNED16</td><td>ro</td></tr>
<tr><td>6044</td><td>VAR</td><td>Vl_valeur_réelle</td><td>SIGNED16</td><td>ro</td></tr>
<tr><td>6046</td><td>ARRAY</td><td>Vl_quantité_min_max_vitesse</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>6048</td><td>RECORD</td><td>Vl_accélération_vitesse</td><td>Voir la description</td><td>ro</td></tr>
<tr><td>6049</td><td>RECORD</td><td>Vl_accélération_vitesse</td><td>Voir la description</td><td>ro</td></tr>
<tr><td>604C</td><td>ARRAY</td><td>Vl_facteur_dimension</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>6060</td><td>VAR</td><td>Modes d'exploitation</td><td>UNSIGNED8</td><td>rw</td></tr>
<tr><td>6061</td><td>VAR</td><td>Modes d'affichage d'exploitation</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>6502</td><td>VAR</td><td>Mode de variateur de fréquence pris en charge</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>6504</td><td>VAR</td><td>Fabricant du variateur de fréquence</td><td>VISIBLE_STRING</td><td>ro</td></tr>
</table>
</div>

Tableau 7.1 Aperçu des objets de communication

<span id="page-26"></span>

### 7.2.2 1000h Type de dispositif

Cet objet décrit le type de dispositif et sa fonctionnalité. Il comporte un champ de 16 bits décrivant le profil de dispositif utilisé et un autre champ de 16 bits fournissant des informations complémentaires sur la fonctionnalité optionnelle du dispositif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="2">Informations complémentaires</td><td>Numéro de profil de dispositif</td></tr>
<tr><td>Bits de mode</td><td>Bits de type</td><td>Bits</td></tr>
<tr><td>31.. 24</td><td>23.. 16</td><td>15.. 0</td></tr>
<tr><td>0</td><td>1 (variateurs de fréquence)</td><td>402</td></tr>
</table>
</div>

L'erreur actuelle est composé de deux mots de 16 bits, le plus important des deux indiquant si un avertissement ou une alarme sont définis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit 0</td><td>1, le mot d'alarme 1 indique une alarme active<br>(16-90 Mot d'alarme).</td></tr>
<tr><td>Bit 1</td><td>1, le mot d'alarme 2 indique une alarme active<br>(16-91 Mot d'alarme 2).</td></tr>
<tr><td>Bit 2</td><td>0, réservé</td></tr>
<tr><td>Bit 3</td><td>1, le mot d'avertissement 1 indique un avertissement actif (par. 16-92).</td></tr>
<tr><td>Bit 4</td><td>1, le mot d'avertissement 2 indique un avertissement actif (par. 16-93).</td></tr>
<tr><td>Bits 5-15</td><td>0, réservé</td></tr>
</table>
</div>

Tableau 7.2 1000h Type de dispositif

**Tableau 7.6**

### 7.2.3 1001h Registre d'erreur

Cet objet est le registre d'erreur du dispositif. Seul le bit 0 est pris en charge. Les autres informations sur les erreurs sont affichées dans l'objet 603Fh.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit</td><td>Signification</td></tr>
<tr><td>0</td><td>Erreur générique</td></tr>
</table>
</div>

Tableau 7.3 1001h Registre d'erreur

### 7.2.4 1002h Registre d'état du fabricant

Le contenu de cet objet dépend du fabricant et indique l'état du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur</td><td>Signification</td></tr>
<tr><td>1</td><td>Initialisation</td></tr>
<tr><td>2</td><td>Avant exploitation</td></tr>
<tr><td>3</td><td>Redémarrage</td></tr>
<tr><td>4</td><td>Fonctionnement sûr</td></tr>
<tr><td>5</td><td>Exploitation</td></tr>
</table>
</div>

Tableau 7.4 1002h Registre d'état du fabricant

### 7.2.5 1003h Champ d'erreur prédéfini

Contient l'erreur du variateur de fréquence. En réglant l'indice 0 sur 0, le champ est effacé. En désactivant l'activation de diagnostic (FC p807), l'affichage des valeurs de cet objet est désactivé (elles restent donc sur 0).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice</td><td>Signification</td></tr>
<tr><td>1003h 0</td><td>Nombre d'erreurs enregistrées</td></tr>
<tr><td>1003h 1</td><td>Erreur actuelle</td></tr>
</table>
</div>

Le mot le moins important représente les erreurs éventuelles suivantes :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Code (hex)</td><td>Signification</td></tr>
<tr><td>0</td><td>Pas de panne</td></tr>
<tr><td>1000</td><td>Panne générale</td></tr>
<tr><td>2130</td><td>Court-circuit</td></tr>
<tr><td>2213</td><td>Surcourant pendant démarrage</td></tr>
<tr><td>2240</td><td>Court-circuit à la terre</td></tr>
<tr><td>2310</td><td>Surcourant continu</td></tr>
<tr><td>2311</td><td>Courant à l'intérieur du dispositif, n° 1</td></tr>
<tr><td>3100</td><td>Tension secteur</td></tr>
<tr><td>3130</td><td>Panne de phase</td></tr>
<tr><td>3210</td><td>Surtension dans le dispositif</td></tr>
<tr><td>3220</td><td>Sous-tension dans le dispositif</td></tr>
<tr><td>3300</td><td>Tension de sortie</td></tr>
<tr><td>4210</td><td>Température dispositif excessive</td></tr>
<tr><td>4310</td><td>Température variateur de fréquence excessive</td></tr>
<tr><td>5110</td><td>Alimentation tension basse</td></tr>
<tr><td>5112</td><td>Alimentation +24 V</td></tr>
<tr><td>5210</td><td>Mesures du circuit</td></tr>
<tr><td>6100</td><td>Panne logicielle interne</td></tr>
<tr><td>7110</td><td>Hacheur de freinage</td></tr>
<tr><td>8100</td><td>Communication</td></tr>
<tr><td>8302</td><td>Limite de couple</td></tr>
</table>
</div>

**Tableau 7.7**

### 7.2.6 1008h Nom du dispositif du fabricant

Cet objet contient le nom du dispositif tel que défini au par. 15-40 Type. FC.

### 7.2.7 1009h Version du matériel du fabricant

Tableau 7.5 1003h Champ d'erreur prédéfini

Cet objet contient la version du matériel FC Danfoss.

<span id="page-27"></span>

### 7.2.8 100Ah Version du logiciel du fabricant

Cet objet contient la version du logiciel Danfoss telle qu'indiquée au par. 15-49 N°logic.carte ctrl..

### 7.2.9 1010h Enregistrer les paramètres

En configuration standard, le contenu des paramètres écrits via le bus de terrain est enregistré dans la mémoire volatile, ce qui signifie que les données modifiées seront perdues après un cycle de puissance. Cet indice permet le stockage non volatile de l'ensemble des paramètres modifiés du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1010h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1010h 1</td><td>Enregistrer les paramètres de l'option</td></tr>
<tr><td>1010h 2</td><td>Enregistrer les paramètres de l'option communication</td></tr>
<tr><td>1010h 3</td><td>Réservé</td></tr>
<tr><td>1010h 4</td><td>Enregistrer les modifications de process</td></tr>
<tr><td>1010h 5</td><td>Enregistrer les paramètres/tous les process du variateur de fréquence</td></tr>
</table>
</div>

Tableau 7.8 1010h Enregistrer les paramètres

En écrivant la valeur « save » (0x65766c173) dans le sousindice 1, tous les paramètres du variateur de fréquence de l'ensemble des process sont sauvegardés dans la mémoire non volatile et toutes les autres valeurs sont rejetées. Le sous-indice 4 fait la même chose pour la modification du process. Cette fonction est gérée dans le par. 12-28 Stock.val.données.

### 7.2.10 1011h Restaurer les paramètres par défaut

Pour restaurer les réglages par défaut d'usine :

1. Écrire la valeur « load » dans le sous-indice 1.

2. Lancer le cycle de puissance suivant manuellement.

3. La valeur par défaut est restaurée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1011h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1011h 1</td><td>Restaurer tous les paramètres par défaut et redémarrer</td></tr>
<tr><td>1011h 2</td><td>Restaurer les paramètres liés à la communi-cation</td></tr>
</table>
</div>

Tableau 7.9 1011h Restaurer les paramètres par défaut

process sont sauvegardés dans la mémoire non volatile, toutes les autres valeurs sont rejetées et le code d'erreur 0x08000020 est renvoyé. Le variateur de fréquence doit subir un cycle de puissance avant que les modifications soient actives. Ces objets exécutent un ordre d'initialisation dans le par. 14-22 Mod. exploitation.

### 7.2.11 1018h Objet identité

Cet objet contient des informations générales sur le dispositif.

L'identifiant du fournisseur (sous-indice 1h) contient une valeur unique attribuée à chaque fabricant.

Le code produit spécifique au fabricant (sous-indice 2h) identifie une version de dispositif précise.

Le numéro de révision spécifique au fabricant (sous-indice 3h) comporte un numéro de révision majeur et un numéro de révision mineur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1018h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1018h 1</td><td>Identifiant du fournisseur</td></tr>
<tr><td>1018h 2</td><td>Code produit</td></tr>
<tr><td>1018h 3</td><td>Numéro de révision (numéro de révision majeur et numéro de révision mineur)</td></tr>
<tr><td>1018h 4</td><td>Numéro de série</td></tr>
</table>
</div>

Tableau 7.10 1018h Objet identité

### 7.2.12 1100h Adresse EtherCAT

Cet objet contient l'adresse EtherCAT du dispositif attribuée par le maître.

### 7.2.13 1110h Adresse MAC virtuelle

Cet objet contient l'adresse MAC virtuelle nécessaire à la communication EoE.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1110h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1110h 1</td><td>Octet 0 de l'adresse MAC (LSB)</td></tr>
<tr><td>1110h 2</td><td>Octet 1 de l'adresse MAC</td></tr>
<tr><td>1110h 3</td><td>Octet 2 de l'adresse MAC</td></tr>
<tr><td>1110h 4</td><td>Octet 3 de l'adresse MAC</td></tr>
<tr><td>1110h 5</td><td>Octet 4 de l'adresse MAC</td></tr>
<tr><td>1110h 6</td><td>Octet 5 de l'adresse MAC (MSB)</td></tr>
</table>
</div>

Tableau 7.11 1110h Adresse MAC virtuelle

En écrivant la valeur « load » (0x64616F6C), tous les paramètres du variateur de fréquence de l'ensemble des

<span id="page-28"></span>

### 7.2.14 1111h Info adresse IP virtuelle

Cet objet contient les objets d'information adresse IP virtuelle concernant les adresses IP, les passerelles, les DNS, etc.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td><td>Type de données</td></tr>
<tr><td>1111h 0</td><td>Nombre de sous-indices pris en charge</td><td>UNSIGNED8</td></tr>
<tr><td>1111h 1</td><td>Adresse IP</td><td>UNSIGNED32</td></tr>
<tr><td>1111h 2</td><td>Masque sous-réseau</td><td>UNSIGNED32</td></tr>
<tr><td>1111h 3</td><td>Passerelle par défaut</td><td>UNSIGNED32</td></tr>
<tr><td>1111h 4</td><td>Serveur DNS</td><td>UNSIGNED32</td></tr>
<tr><td>1111h 5</td><td>Nom DNS</td><td>CHAÎNE</td></tr>
</table>
</div>

Tableau 7.12 1111h Info adresse IP virtuelle

Pour le nom DNS, la longueur de chaîne maximale est de 97 caractères. Ce nom est composé du nom de l'hôte et du nom DNS séparés par un point.

### 7.2.15 1C00h Type de gestionnaire de synchronisation

Cet objet contient une liste de tous les gestionnaires de synchronisation configurés et de leurs types.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1C00h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1C00h 1</td><td>Type de gestionnaire de synchronisation Canal 1 : écriture boîte aux lettres</td></tr>
<tr><td>1C00h 2</td><td>Type de gestionnaire de synchronisation Canal 2 : lecture boîte aux lettres</td></tr>
<tr><td>1C00h 3</td><td>Type de gestionnaire de synchronisation Canal 3 : écriture données de process (sorties)</td></tr>
<tr><td>1C00h 4</td><td>Type de gestionnaire de synchronisation Canal 4 : lecture données de process (entrées)</td></tr>
</table>
</div>

### 7.2.17 1C13h Attribution TxPDO

Le gestionnaire de synchronisation 3 est utilisé pour les données d'entrée de process. Plusieurs RxPDO peuvent être mappés vers ce gestionnaire de synchronisation. L'objet 1C13h contient la liste de tous les TxPDO.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1C00h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1C00h 1</td><td>RxPDO configurable</td></tr>
</table>
</div>

Tableau 7.15 1C13h Attribution TxPDO

## 7.3 2000-5FFF Plage des objets spécifiques à Danfoss

### 7.3.1 2000h-5FFFh Plage des objets spécifiques à Danfoss

La plage 2000h à 5FFFh contient les indices permettant l'accès aux paramètres du FC Danfoss. Tous les paramètres du variateur de fréquence sont liés aux indices de cette plage. Le premier indice disponible est l'indice 2001h. Il est lié au paramètre 1 du variateur de fréquence (langue). Le reste des indices EtherCAT suivent la même règle : ils correspondent au numéro de paramètre du variateur de fréquence ajouté à 2000h. Par exemple, l'affichage des heures de fonctionnement au par. 15-01 Heures fonction. est calculée de la manière suivante : 2000h + numéro de paramètre en base hexadécimale = 2000h + 5DD = indice 25DD. Le fichier xml ne contient qu'un sous-ensemble des paramètres du variateur de fréquence. Ce sous-ensemble comporte les indices nécessaires à la configuration de la communication par PDO. Si la liste complète est requise, elle peut être lue à partir du variateur de fréquence. Cette liste offre accès à tous les paramètres. Cela génère les informations adéquates concernant l'option installée aux emplacements B et C. Le Tableau 7.16 présente quelques indices et leur mappage.

Tableau 7.13 1C00h Type de gestionnaire de synchronisation

### 7.2.16 1C12h Attribution RxPDO

Le gestionnaire de synchronisation 2 est utilisé pour les données de sortie de process. Plusieurs RxPDO peuvent être mappés vers ce gestionnaire de synchronisation. L'objet 1C12h contient la liste de tous les RxPDO.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1C00h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1C00h 1</td><td>RxPDO configurable</td></tr>
</table>
</div>

Tableau 7.14 1C12h Attribution RxPDO

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice</td><td>Paramètre</td></tr>
<tr><td>2001h</td><td>0-01 Langue</td></tr>
<tr><td>2002h</td><td>0-02 Unité vit. mot.</td></tr>
<tr><td>2003h</td><td>0-03 Réglages régionaux</td></tr>
<tr><td>..</td><td></td></tr>
<tr><td>2078h</td><td>1-20 Puissance moteur [kW]</td></tr>
<tr><td>2079h</td><td>1-22 Tension moteur</td></tr>
<tr><td>..</td><td></td></tr>
<tr><td>24B1h</td><td>12-01 Adresse IP</td></tr>
<tr><td>24B2h</td><td>12-02 Masque sous-réseau</td></tr>
</table>
</div>

Tableau 7.16 2000h-5FFFh Plage des objets spécifiques aux fournisseur

<span id="page-29"></span>

## 7.4 6000- Plage des objets du profil du dispositif

### 7.4.1 6000h-9FFFh Plage du profil standard du dispositif

La plage 6000h à 9FFFh contient les indices spécifiés par l'ETG (groupe d'utilisateurs EtherCAT) pour divers profils de dispositif. L'EtherCAT Danfoss prend en charge trois

profils : le profil FC, le profil MCO et le profil DS 402 en mode vitesse. Le profil est sélectionné au par. 8-10 Profil mot contrôle (Profil mot contrôle) ou via l'indice 6060h Modes d'exploitation. La plage des profils comporte jusqu'à 13 indices en fonction de la sélection effectuée au par. 8-10 Profil mot contrôle.

Le Tableau 7.17 présente les indices pris en charge en fonction du réglage du par. 8-10 Profil mot contrôle (indice 6060h).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice</td><td>Nom</td><td>8-10 Profil mot contrôle = Profil FC</td><td>8-10 Profil mot contrôle = MCO</td><td>8-10 Profil mot contrôle = DS 402</td></tr>
<tr><td>6040h</td><td>Mot de contrôle</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6041h</td><td>Mot d'état</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6042h</td><td>Vl_vitesse_cible</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6043h</td><td>Vl_demande_vitesse</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6044h</td><td>Vl_effort_vitesse</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6046h</td><td>Vl_quantité_min_max_vitesse</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6048h</td><td>Vl_accélération_vitesse</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6049h</td><td>Vl_décélération_vitesse</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>604Ch</td><td>Vl_facteur_dimension</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6060h</td><td>Modes d'exploitation</td><td>√</td><td>√</td><td>√</td></tr>
<tr><td>6061h</td><td>Modes d'affichage d'exploitation</td><td>√</td><td>√</td><td>√</td></tr>
<tr><td>6502h</td><td>Mode de variateur de fréquence pris en charge</td><td>√</td><td>√</td><td>√</td></tr>
<tr><td>6504h</td><td>Fabricant du variateur de fréquence</td><td>√</td><td>√</td><td>√</td></tr>
</table>
</div>

Tableau 7.17 6000h-9FFFh Plage du profil standard du dispositif

### 7.4.2 6040h Mot de contrôle

### 7.4.5 6043h Vl_demande_vitesse

Cet objet contient le mot de contrôle conformément au DS 402. Le mot de contrôle est composé de 16 bits utilisés pour commander le variateur de fréquence (p. ex. démarrage, arrêt, réinitialisation). Le mot de contrôle est décrit à la section 6.4 Profil de contrôle DS 402.

L'indice Vl_demande_vitesse est la vitesse du système après le contrôleur de rampe. La vitesse est indiquée en tr/min et est mise à l'échelle par le facteur de dimension de l'indice 604Ch.

### 7.4.6 6044h Vl_valeur_réelle

### 7.4.3 6041h Mot d'état

Cet objet contient le mot d'état conformément au DS 402. Le mot de contrôle est composé de 16 bits utilisés pour indiquer l'état du variateur de fréquence (p. ex. marche, rampe, vitesse). Le mot d'état est décrit à la section 6.4 Profil de contrôle DS 402.

### 7.4.4 6042h Vl_vitesse_cible

L'indice Vl_vitesse_cible est la vitesse requise du système. La vitesse est indiquée en tr/min et est mise à l'échelle par le facteur de dimension de l'indice 604Ch.

L'indice Vl_valeur_réelle est la vitesse au niveau de l'arbre moteur. Elle est indiquée en tr/min et est obtenue à partir du par. 16-17 Vitesse moteur [tr/min].

### 7.4.7 6046h Vl_quantité_min_max_vitesse

L'indice Vl_quantité_min_max_vitesse représente les vitesses minimale et maximale en tr/min au niveau de l'arbre moteur. Ces deux valeurs sont obtenues à partir des par. 3-02 Référence minimale et 3-03 Réf. max.. Les valeurs affichées aux par. 3-02 Référence minimale et 3-03 Réf. max. sont tronquées.

<span id="page-30"></span>

### 7.4.8 6048h Vl_accélération_vitesse

L'indice Vl_accélération_vitesse spécifie la pente de la rampe d'accélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-41 Temps d'accél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence. La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1048h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1048h 1</td><td>Différence de vitesse</td></tr>
<tr><td>1048h 2</td><td>Différence de temps</td></tr>
</table>
</div>

### 7.4.11 6060h Modes d'exploitation

Cet indice sert à sélectionner le profil FC Danfoss, le profil MCO ou le profil DS 402. Il est lié directement au par. 8-10 Profil mot contrôle. Si cette valeur est modifiée en cours de fonctionnement, l'option indique l'état « Erreur PREOP ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, valeur 6060h</td><td>Signification</td></tr>
<tr><td>-2</td><td>Profil MCO (possible uniquement si MCO305 est monté)</td></tr>
<tr><td>-1</td><td>Profil FC</td></tr>
<tr><td>2</td><td>Profil DS 402</td></tr>
</table>
</div>

Tableau 7.21 6060h Modes d'exploitation

### 7.4.12 6061h Modes d'affichage d'exploitation

Tableau 7.18 6048h Vl_accélération_vitesse

### 7.4.9 6049h Vl_décélération_vitesse

L'indice Vl_décélération_vitesse spécifie la pente de la rampe de décélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-42 Temps décél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence. La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1049h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1049h 1</td><td>Différence de vitesse</td></tr>
<tr><td>1049h 2</td><td>Différence de temps</td></tr>
</table>
</div>

Tableau 7.19 6049h Vl_décélération_vitesse

### 7.4.10 604Ch Vl_facteur_dimension

L'indice Vl_facteur_dimension configure le numérateur et le dénominateur du facteur. Il permet d'inclure l'engrenage dans le calcul ou de mettre à l'échelle des unités spécifiques de l'utilisateur. Il influe sur les indices Vl_vitesse_cible et sur ceux de type Vl_..._vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>104Ch 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>104Ch 1</td><td>Numérateur</td></tr>
<tr><td>104Ch 2</td><td>Dénominateur</td></tr>
</table>
</div>

Cet indice sert à afficher le mode du variateur de fréquence. Ce mode peut être modifié via l'indice 6060. Les valeurs sont identiques à celles utilisées pour l'indice 6060.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, valeur 6061h</td><td>Signification</td></tr>
<tr><td>-1</td><td>Affichage du mode par défaut</td></tr>
</table>
</div>

Tableau 7.22 6061h Modes d'affichage d'exploitation

### 7.4.13 6502h Mode de variateur de fréquence pris en charge

Cet indice signale à l'utilisateur le mode d'exploitation que le variateur de fréquence peut utiliser. Le bit 1 indique que le variateur de fréquence peut fonctionner en mode vitesse DS 402, le bit 16 en profil FC et le bit 17 en profil MCO.

### 7.4.14 6504h Fabricant du variateur de fréquence

Les données sont codées sous forme de chaîne.

### Objet d'urgence

Cette section décrit la disposition générale de l'objet d'urgence EtherCAT. L'objet d'urgence sert à indiquer les états d'erreur du variateur de fréquence au maître. Le variateur de fréquence peut être programmé automatiquement pour envoyer l'objet d'urgence en cas d'activation d'une alarme ou d'un avertissement. Il renvoie l'objet d'urgence si l'une des alarmes ou l'un des avertissements est supprimé.

Tableau 7.20 604Ch Vl_facteur_dimension

<span id="page-31"></span>

Aperçu des objets de communication L'objet d'urgence est toujours composé de 8 octets de données, voir le Tableau 7.23 :

![](_img/p0031-04.png){width=311px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit 0</td><td>1, le mot d'alarme 1 indique une alarme active<br>(16-90 Mot d'alarme)</td></tr>
<tr><td>Bit 1</td><td>1, le mot d'alarme 2 indique une alarme active<br>(16-91 Mot d'alarme 2)</td></tr>
<tr><td>Bit 2</td><td>0, réservé</td></tr>
<tr><td>Bit 3</td><td>1, le mot d'avertissement 1 indique un avertissement actif (par. 16-92).</td></tr>
<tr><td>Bit 4</td><td>1, le mot d'avertissement 2 indique un avertissement actif (par. 16-93).</td></tr>
<tr><td>Bits 5-15</td><td>0, réservé</td></tr>
</table>
</div>

Tableau 7.26 Octet 3

![](_img/p0031-07.png){width=37px}

Tableau 7.27 Octets 4 à 7

Tableau 7.23 Aperçu des objets de communication

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Code (hex)</td><td>Signification</td></tr>
<tr><td>0</td><td>Pas de panne</td></tr>
<tr><td>1000</td><td>Panne générale</td></tr>
<tr><td>2130</td><td>Court-circuit</td></tr>
<tr><td>2213</td><td>Surcourant pendant démarrage</td></tr>
<tr><td>2240</td><td>Court-circuit à la terre</td></tr>
<tr><td>2310</td><td>Surcourant continu</td></tr>
<tr><td>2311</td><td>Courant à l'intérieur du dispositif, n° 1</td></tr>
<tr><td>3100</td><td>Tension secteur</td></tr>
<tr><td>3130</td><td>Panne de phase</td></tr>
<tr><td>3210</td><td>Surtension dans le dispositif</td></tr>
<tr><td>3220</td><td>Sous-tension dans le dispositif</td></tr>
<tr><td>3300</td><td>Tension de sortie</td></tr>
<tr><td>4210</td><td>Température dispositif excessive</td></tr>
<tr><td>4310</td><td>Température variateur de fréquence excessive</td></tr>
<tr><td>5110</td><td>Alimentation tension basse</td></tr>
<tr><td>5112</td><td>Alimentation +24 V</td></tr>
<tr><td>5210</td><td>Mesures du circuit</td></tr>
<tr><td>6100</td><td>Panne logicielle interne</td></tr>
<tr><td>7110</td><td>Hacheur de freinage</td></tr>
<tr><td>8100</td><td>Communication</td></tr>
<tr><td>8302</td><td>Limite de couple</td></tr>
</table>
</div>

Tableau 7.24 Octets 0 et 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>0</td><td>Pas d'erreur</td></tr>
<tr><td>1</td><td>Erreur active</td></tr>
</table>
</div>

Tableau 7.25 Octet 2

<span id="page-32"></span>
