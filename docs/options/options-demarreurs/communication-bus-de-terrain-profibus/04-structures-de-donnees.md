# 4 Structures de données

## 4.1 Modes d'exploitation

Le fichier GSD contient 3 modes d'exploitation, prenant en charge les structures d'E/S de données suivantes :

|**Structure de données**|**Mode de base**|**Mode élargi**|**Mode de chargement/**<br>**téléchargement de**<br>**paramètres**|
|---|---|---|---|
|Structure de données d'E/S de commande du démarreur progressif|✓|✓|✓|
|Structure de données d'E/S de surveillance du démarreur progressif|✗|✓|✓|
|Structure de données d'E/S de programmation du démarreur<br>progressif|✗|✗|✓|

Le mode de base permet le démarrage et l'arrêt du démarreur progressif, ainsi que la lecture d'informations limitées concernant l'état d'exploitation.

Le mode élargi définit davantage d'octets, ce qui permet de lire les variables d'exploitation du démarreur progressif, comme les valeurs actuelles de courant et de température du moteur.

Le mode de chargement/téléchargement de paramètres permet de lire et d'écrire des valeurs de paramètre de démarreur progressif.

## 4.2 Structure de données d'E/S de commande du démarreur progressif

**Tableau 2: Structure du mot de contrôle maître/esclave**

|**Octet**|**Bits**|**Détails**|
|---|---|---|
|0|0–1|Réservé|
||2–3|0=Utiliser l'entrée distante du démarreur progressif pour sélectionner le réglage de moteur|
|||1=Utiliser un réglage de moteur primaire au démarrage|
|||2=Utiliser un réglage de moteur secondaire au démarrage|
|||4=Réservé|
||4|0=L'action d'arrêt est un arrêt progressif (comme sélectionné sur le démarreur progressif)|
|||1=L'action d'arrêt est un arrêt rapide (arrêt en roue libre)|
||5–7|Réservé|
|1|0|0=Arrêt|
|||1=Démarrage|
||1–2|Réservé|
||3|1=Reset|
||4–7|Réservé|

<span id="page-9"></span>

![](_img/p0009-02.png){width=68px}

**REMARQUE**

Le bit 4 de l'octet 0 doit être réglé sur 0 pour que le démarreur progressif puisse démarrer.

**Tableau 3: Structure du mot d'état maître/esclave**

|**Octet**|**Bits**|**Détails**|
|---|---|---|
|0|0–5|Motor current (%FLC) (Courant du moteur (% FLC)<sup>_(1)_</sup>|
||6|Source de l'ordre|
|||0=LCP à distance, entrée digitale, horloge|
|||1=Réseau|
||7|1=Rampe (démarrage ou arrêt en cours)|
|1|0|1=Prêt|
||1|1=Démarrage, fonctionnement ou arrêt en cours|
||2|1=Arrêté|
||3|1=Avertissement|
||4–7|Réservé|

**1** _Motor current (%FLC) (Courant du moteur (% FLC) montre le courant sous forme de pourcentage du courant de pleine charge réglé du moteur. Une valeur de 63 représente 200 % du courant de pleine charge. Pour convertir cette valeur en un pourcentage lisible, diviser par 0,315. Pour les modèles MCD6-0063B et plus petits, cette valeur est 10 fois plus grande que la valeur affichée sur le LCP._

## 4.3 Structure de données d'E/S de surveillance du démarreur progressif

**Tableau 4: Structure de la structure d'octets de sortie maître/esclave**

|**Octet 2**|
|---|
|Demande de variables d'exploitation (numéros de demande de données 1–16)|

**Tableau 5: Structure d'octets d'entrée maître/esclave en réponse à une demande de variables d'exploitation**

|**Octet**<br>**Bit**|
|---|
|**Octet 2**|
|Numéro de demande de données d'écho|
|**Octet 3**|
|Bits 7–1 Réservés<br>Bit 0=1 : Numéro de demande de données non valide|
|**Octet 4**|
|Valeur de données (octet de poids fort)|
|**Octet 5**|
|Valeur de données (octet de poids faible)|

<span id="page-10"></span>

![](_img/p0010-02.png){width=68px}

**REMARQUE**

Un numéro de demande de données non valide entraîne le réglage du bit de numéro de demande de données non valide sur 1.

**Tableau 6: Définition des valeurs de données**

|**Numéro de**<br>**demande de**<br>**données**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|0|Réservé|||
|1|Informations de production|0–7|Réservé|
|||8–15|Code type de produit :|
||||15=MCD 600|
|2|État du démarreur|0–3|1=Prêt|
||||2=Démarrage en cours|
||||3=Fonctionne|
||||4=Arrêt en cours (y compris freinage)|
||||5=Pas prêt (temporisation de redémarrage, vérification de température<br>de redémarrage, simulation de fonctionnement, entrée Reset ouverte).|
||||6=Arrêté|
||||7=Mode de programmation|
||||8=Jogging vers l'avant|
||||9=Jogging inverse|
|||4|0=Séquence de phase négative|
||||1=Séquence de phase positive (uniquement valide si le bit 6 = 1)|
|||5|1=Courant dépasse FLC|
|||6|0=Non initialisé|
||||1=Initialisé|
|||7|1=Erreur de communication entre le dispositif et le démarreur progressif|
|||8–15|Voir les<br>4.5<br>Codes d'arrêt|
|3|Courant du moteur|0–7|Courant efficace moyen sur toutes les phases (octet de poids faible)|
|||8–15|Courant efficace moyen sur les 3 phases (octet de poids fort)|
|4|Température du moteur|0–7<br>8–15|Modèle thermique du moteur (%)<br>Réservé|

<span id="page-11"></span>

![](_img/p0011-02.png){width=68px}

|**Numéro de**<br>**demande de**<br>**données**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|5|Facteur de puissance %|0–7|100 % = facteur de puissance de 1|
|||8–15|Réservé|
|6|Puissance (kW)|0–11|Puissance|
|||12–15|Échelle de puissance|
||||0=Multiplier la puissance par 10 pour obtenir W<br>1=Multiplier la puissance par 100 pour obtenir W<br>2=Puissance (kW)|
||||3=Multiplier la puissance par 10 pour obtenir kW|
|7|Puissance (kVA)|0–11|Puissance|
|||12–15|Échelle de puissance<br>0=Multiplier la puissance par 10 pour obtenir VA<br>1=Multiplier la puissance par 100 pour obtenir VA<br>2=Puissance (kVA)<br>3=Multiplier la puissance par 10 pour obtenir kVA|
|8|Tension|0–13|Tension efficace moyenne sur les 3 phases|
|||14–15|Réservé|
|9|Courant|0–13|Courant de phase 1 (efficace)|
|||14–15|Réservé|
|10|Courant|0–13|Courant de phase 2 (efficace)|
|||14–15|Réservé|
|11|Courant|0–13|Courant de phase 3 (efficace)|
|||14–15|Réservé|
|12|Tension|0–13|Tension de phase 1|
|||14–15|Réservé|
|13|Tension|0–13|Tension de phase 2|
|||14–15|Réservé|
|14|Tension|0–13|Tension de phase 3|
|||14–15|Réservé|
|15|Version|0–7|Numéro de version logicielle mineure|
|||8–15|Numéro de version logicielle majeure|

<span id="page-12"></span>

![](_img/p0012-02.png){width=68px}

|**Numéro de**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|**demande de**<br>**données**||||
|16|État d'entrée digitale||Pour toutes les entrées, 0=ouverte, 1=fermée (en court-circuit)|
|||0|Marche/arrêt|
|||1|Réservé|
|||2|Reset|
|||3|Entrée A|
|||4|Entrée B|
|||5–15|Réservé|

## 4.4 Structure de données d'E/S de programmation du démarreur progressif

La structure de données d'E/S de programmation du démarreur progressif permet le chargement (lecture) et le téléchargement (écriture) de valeurs de paramètre du démarreur dans l'ensemble du réseau.

**REMARQUE**

Ne pas modifier les valeurs par défaut des paramètres avancés ( _groupe de paramètres 20-** Advanced Parameters (Paramètres avancés)_ ). Si ces valeurs sont modifiées, le démarreur progressif pourrait avoir un comportement imprévisible.

### 4.4.1 Sorties

**Tableau 7: Structure des octets de sortie maître/esclave**

|**Octet**|**Bits**|**Détails**|
|---|---|---|
|3|0–7|Numéro de paramètre à lire/écrire|
|4|0|Réservé|
||1|1=Lire le paramètre|
||2|1=Écrire le paramètre|
||3–7|Réservé|
|5|0–7|Valeur de paramètre d'octet de poids fort à écrire dans le démarreur progressif/0 valeur de données à lire|
|6|0–7|Valeur de paramètre d'octet de poids faible à écrire dans le démarreur progressif/0 valeur de données à lire|

### 4.4.2 Entrées

**Tableau 8: Structure des octets d'entrée maître/esclave**

|**Octet**|**Bits**|**Détails**|
|---|---|---|
|6|0–7|Numéro de paramètre d'écho|

<span id="page-13"></span>

![](_img/p0013-02.png){width=68px}

|**Octet**|**Bits**|**Détails**|
|---|---|---|
|7|0|1=Numéro de paramètre non valide|
||1|1=Valeur de paramètre non valide|
||2–7|Réservé|
|8|0–7|Valeur de paramètre d'octet de poids fort lue dans le démarreur progressif|
|9|0–7|Valeur de paramètre d'octet de poids faible lue dans le démarreur progressif|

<span id="page-14"></span>

![](_img/p0014-02.png){width=68px}

## 4.5 Codes d'arrêt

|**Code**|**Description**|
|---|---|
|0|Pas d'arrêt|
|1|Temps de démarrage excessif|
|2|Surcharge moteur|
|3|Thermistance moteur|
|4|Déséquilibre du courant|
|5|Fréquence|
|6|Séquence de phase|
|7|Surcourant instantané|
|8|Perte de puissance|
|9|Sous-courant|
|10|Surtempérature du dissipateur de chaleur|
|11|Raccordement du moteur|
|12|Déclenchement de l'entrée A|
|13|FLC trop élevé|
|14|Option non prise en charge (fonction non disponible en triangle intérieur)|
|15|Panne de carte de communication|
|16|Arrêt de réseau forcé|
|17|Erreur interne|
|18|Surtension|
|19|Sous-tension|
|23|Paramètre hors gamme|
|24|Déclenchement de l'entrée B|
|26|Perte de phase L1|
|27|Perte de phase L2|
|28|Perte de phase L3|
|29|L1-T1 en court-circuit|
|30|L2-T2 en court-circuit|
|31|L3-T3 en court-circuit|
|33|Temps - surcourant (surcharge bipasse)|

<span id="page-15"></span>

![](_img/p0015-02.png){width=68px}

|**Code**|**Description**|
|---|---|
|34|Surtempérature thyristor|
|35|Batterie/horloge|
|36|Circuit de thermistance|
|47|Surpuissance|
|48|Sous-puissance|
|56|LCP débranché|
|57|Détection de vitesse nulle|
|58|ITSM thyristor|
|59|Surcourant instantané|
|60|Capacité nominale|
|70|Erreur lecture courant L1|
|71|Erreur lecture courant L2|
|72|Erreur lecture courant L3|
|73|Couper tension secteur (tension secteur branchée en simulation de fonctionnement)|
|74|Raccordement du moteur T1|
|75|Raccordement du moteur T2|
|76|Raccordement du moteur T3|
|77|Échec d'allumage P1|
|78|Échec d'allumage P2|
|79|Échec d'allumage P3|
|80|Échec VZC P1|
|81|Échec VZC P2|
|82|Échec VZC P3|
|83|Tension de commande faible|
|84–96|Erreur interne x. Contacter le fournisseur local en lui indiquant le code de défaut (x).|

<span id="page-16"></span>

![](_img/p0016-02.png){width=68px}
