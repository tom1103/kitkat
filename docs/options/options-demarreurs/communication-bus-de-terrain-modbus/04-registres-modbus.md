# 4 Registres Modbus

## 4.1 Configuration du PLC

Utiliser les tableaux dans 4.5 Mode standard pour mapper les registres dans le dispositif aux adresses dans le PLC.

**REMARQUE**

Toutes les références aux registres concernent les registres dans le dispositif sauf indication contraire.

## 4.2 Compatibilité

La Modbus RTU Card prend en charge 2 modes d'exploitation :

- En mode standard, le dispositif utilise des registres définis dans les spécifications du protocole Modbus.

- En mode antérieur, le dispositif utilise les mêmes registres que le module Modbus amovible fourni par Danfoss pour être utilisé avec des démarreurs progressifs antérieurs. Certains registres sont différents de ceux indiqués dans les spécifications du protocole Modbus.

## 4.3 Garantir une commande sûre et réussie

Les données écrites dans le dispositif restent dans ses registres jusqu'à ce qu'elles soient écrasées ou que le dispositif soit réinitialisé.

Si le démarreur progressif doit être commandé via le _paramètre 7-1 Command Override (Annul. ordre)_ ou désactivé via l'entrée Reset (bornes RESET, COM+), les ordres de bus de terrain doivent être effacés des registres. Si un ordre n'est pas effacé, il est renvoyé au démarreur progressif une fois que la commande de bus de terrain reprend.

## 4.4 Gestion des paramètres

Il est possible de lire et d'écrire des paramètre sur le démarreur progressif. La Modbus RTU peut lire ou écrire un maximum de 125 registres en une opération.

**REMARQUE**

Le nombre total de paramètres dans le démarreur progressif peut varier selon le modèle et la liste des paramètres du démarreur progressif. Toute tentative d'écrire sur un registre non associé à un paramètre génère un code d'erreur 02 (adresse de données illégale). Lire le registre 30602 pour déterminer le nombre total de paramètres dans le démarreur progressif.

**REMARQUE**

Ne pas modifier les valeurs par défaut des paramètres avancés ( _groupe de paramètres 20-** Advanced Parameters (Paramètres avancés)_ ). Si ces valeurs sont modifiées, le démarreur progressif pourrait avoir un comportement imprévisible.

<span id="page-10"></span>

![](_img/p0010-02.png){width=68px}

## 4.5 Mode standard

### 4.5.1 Registres d'ordre et de configuration (lecture/écriture)

**Tableau 2: Description des registres d'écriture/lecture**

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|40001|Ordre (écriture unique)|0–7|Pour envoyer un ordre au démarreur, écrire la valeur requise :<br>00000000 = Arrêt<br>00000001 = Démarrage<br>00000010 = Reset<br>00000100 = Arrêt rapide (arrêt en roue libre)<br>00001000 = Arrêt de communication forcé<br>00010000 = Démarrage à l'aide de l'ensemble de paramètres 1<br>00100000 = Démarrage à l'aide de l'ensemble de paramètres 2<br>01000000 = Réservé<br>10000000 = Réservé|
|||8–14|Réservé|
|||15|Doit = 1|
|40002|Réservé|||
|40003|Réservé|||
|40004|Réservé|||
|40005|Réservé|||
|40006|Réservé|||
|40007|Réservé|||
|40008|Réservé|||
|40009–40xxx|Gestion des paramètres (lec-<br>ture/écriture unique ou<br>multiple)|0–15|Gérer les paramètres programmables du démarreur progressif. Voir le man-<br>uel d'utilisation du VLT<sup>®</sup>Soft Starter MCD 600 pour une liste complète des<br>paramètres.|

### 4.5.2 Registres de rapports d'état (lecture seule)

**REMARQUE**

Pour les modèles MCD6-0063B et plus petits (ID de modèle de démarreur progressif 1~4), le courant rapporté par les registres de communication est 10 fois plus important que la valeur réelle.

<span id="page-11"></span>

![](_img/p0011-02.png){width=68px}

**Tableau 3: Description des registres de lecture**

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|30003|Réservé|||
|30004|Réservé|||
|30005|Réservé|||
|30006|Réservé|||
|30007|Réservé|||
|30008|Réservé|||
|30600|Version|0–5|Version du protocole binaire|
|||6–8|Version majeure de liste des paramètres|
|||9–15|Code type de produit : 15 = MCD 600|
|30601|Numéro de modèle|0–7|Réservé|
|||8–15|ID de modèle de démarreur progressif|
|30602|Numéro de paramètre modi-<br>fié|0–7|0 = Aucun paramètre n'a été modifié<br>1–255 = Numéro d'indice du dernier paramètre modifié|
|||8–15|Nombre total de paramètres disponibles dans le démarreur progressif|
|30603|Valeur de paramètre modifié|0–15|Valeur du dernier paramètre qui a été modifié, comme indiquée dans le<br>registre 30602|

<span id="page-12"></span>

![](_img/p0012-02.png){width=68px}

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|30604|État du démarreur|0–4|0 = Réservé<br>1 = Prêt<br>2 = Démarrage en cours<br>3 = Fonctionne<br>4 = Arrêt en cours<br>5 = Pas prêt (temporisation de redémarrage, vérification de température<br>de redémarrage, simulation de fonctionnement, entrée Reset ouverte)<br>6 = Arrêté|
||||7 = Mode de programmation|
||||8 = Jogging vers l'avant<br>9 = Jogging inverse|
|||5|1 = Avertissement|
|||6|0 = Non initialisé<br>1 = Initialisé|
|||7|Source de l'ordre<br>0 = Clavier à distance, entrée digitale, horloge<br>1 = Réseau|
|||8|0 = Des paramètres ont été modifiés depuis la dernière lecture de para-<br>mètre<br>1 = Aucun paramètre n'a été modifié|
|||9|0 = Séquence de phase négative<br>1 = Séquence de phase positive|
|||10–15|Réservé|
|30605|Courant|0–13|Courant efficace moyen sur les 3 phases|
|||14–15|Réservé|
|30606|Courant|0–9|Courant (% de FLC du moteur)|
|||10–15|Réservé|
|30607|Température du moteur|0–7|Modèle thermique du moteur (%)|
|||8–15|Réservé|

<span id="page-13"></span>

![](_img/p0013-02.png){width=68px}

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|30608|Alimentation|0–11|Alimentation|
|||12–13|Échelle de puissance<br>0 = Multiplier la puissance par 10 pour obtenir W<br>1 = Multiplier la puissance par 100 pour obtenir W<br>2 = Puissance (kW)<br>3 = Multiplier la puissance par 10 pour obtenir kW|
|||14–15|Réservé|
|30609|Facteur de puissance %|0–7|100 % = facteur de puissance de 1|
|||8–15|Réservé|
|30610|Tension|0–13|Tension efficace moyenne sur les 3 phases|
|||14–15|Réservé|
|30611|Courant|0–13|Courant de phase 1 (efficace)|
|||14–15|Réservé|
|30612|Courant|0–13|Courant de phase 2 (efficace)|
|||14–15|Réservé|
|30613|Courant|0–13|Courant de phase 3 (efficace)|
|||14–15|Réservé|
|30614|Tension|0–13|Tension de phase 1|
|||14–15|Réservé|
|30615|Tension|0–13|Tension de phase 2|
|||14–15|Réservé|
|30616|Tension|0–13|Tension de phase 3|
|||14–15|Réservé|
|30617|Numéro de version de liste<br>|0–7|Révision mineure de liste des paramètres|
||des paramètres|8–15|Version majeure de liste des paramètres|
|30618|État d'entrée digitale|0–15|Pour toutes les entrées, 0 = ouverte, 1 = fermée (court-circuit)<br>0 = Marche/arrêt<br>1 = Réservé<br>2 = Reset<br>3 = Entrée A|
||||4 = Entrée B<br>5 à 15 = Réservé|

<span id="page-14"></span>

![](_img/p0014-02.png){width=68px}

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|30619|Code d'arrêt|0–15|Voir les<br>4.8<br>Codes d'arrêt|
|||8–15|Réservé|
|30620–30631|Réservé|||

**REMARQUE**

La lecture du registre 30603 (Valeur de paramètre modifié) réinitialise les registres 30602 (Numéro de paramètre modifié) et 30604 (Des paramètres ont été modifiés). Toujours lire les registres 30602 et 30604 avant de lire le registre 30603.

## 4.6 Mode antérieur

### 4.6.1 Registres

**REMARQUE**

Pour les modèles MCD6-0063B et plus petits (ID de modèle de démarreur progressif 1~4), le courant rapporté par les registres de communication est 10 fois plus important que la valeur réelle.

**REMARQUE**

Le mode antérieur signale des informations d'état en lecture seule dans les registres 40003 et suivants qui correspondent aux définitions de registres du module Modbus amovible. Des données identiques sont également disponibles via les registres 30003 et suivants.

**Tableau 4: Description des registres en mode antérieur**

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|40001|Réservé|||
|40002|Ordre (écriture unique)|0–2|Pour envoyer un ordre au démarreur, écrire la valeur requise :|
||||1 = Démarrage|
||||2 = Arrêt|
||||3 = Reset|
||||4 = Arrêt rapide (arrêt en roue libre)|
||||5 = Arrêt de communication forcé|
||||6 = Démarrage à l'aide de l'ensemble de paramètres 1|
||||7 = Démarrage à l'aide de l'ensemble de paramètres 2|
|||3–15|Réservé|

<span id="page-15"></span>

![](_img/p0015-02.png){width=68px}

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|40003|État du démarreur progressif|0–3|1 = Prêt|
||||2 = Démarrage en cours<br>3 = Fonctionne<br>4 = Arrêt en cours (y compris freinage)<br>5 = Temporisation de redémarrage (y compris contrôle de température)<br>6 = Arrêté|
||||7 = Mode de programmation<br>8 = Jogging vers l'avant<br>9 = Jogging inverse|
|||4|1 = Séquence de phase positive (uniquement valide si le bit 6 = 1)|
|||5|1 = Courant dépasse FLC|
|||6|0 = Non initialisé<br>1 = Initialisé|
|||7–15|Réservé|
|40004|Réservé|||
|40005|Courant du moteur|0–7|Courant du moteur triphasé moyen (A)|
|||8–15|Réservé|
|40006|Température du moteur|0–7|Modèle thermique du moteur (%)|
|||8–15|Réservé|
|40007|Réservé|||
|40008|Réservé|||
|40009–<br>40xxx|Gestion des paramètres (lec-<br>ture/écriture unique ou multi-<br>ple)|0–7|Gérer les paramètres programmables du démarreur progressif. Voir le<br>manuel d'utilisation du VLT<sup>®</sup>Soft Starter MCD 600 pour une liste com-<br>plète des paramètres.|
|||8–15|Réservé|
|40600|Version|0–5|Version du protocole binaire|
|||6–8|Numéro de version de liste des paramètres|
|||9–15|Code type de produit :|
||||15 = MCD 600|
|40601|Numéro de modèle|0–7|Réservé|
|||8–15|ID de modèle de démarreur progressif|

<span id="page-16"></span>

![](_img/p0016-02.png){width=68px}

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|40602|Numéro de paramètre modi-<br>fié|0–7|0 = Aucun paramètre n'a été modifié|
||||1–255 = Numéro d'indice du dernier paramètre modifié|
|||8–15|Nombre total de paramètres disponibles dans le démarreur progressif|
|40603|Valeur de paramètre modifié|0–15|Valeur du dernier paramètre qui a été modifié, comme indiquée dans le<br>registre 40602|
|40604|État du démarreur|0–4|0 = Réservé|
||||1 = Prêt|
||||2 = Démarrage en cours|
||||3 = Fonctionne<br>4 = Arrêt en cours|
||||5 = Pas prêt (temporisation de redémarrage, vérification de température<br>de redémarrage, simulation de fonctionnement, entrée Reset ouverte)|
||||6 = Arrêté|
||||7 = Mode de programmation|
||||8 = Jogging vers l'avant|
||||9 = Jogging inverse|
|||5|1 = Avertissement|
|||6|0 = Non initialisé|
||||1 = Initialisé|
|||7|Source de l'ordre|
||||0 = Clavier à distance, entrée digitale, horloge<br>1 = Réseau|
|||8|0 = Des paramètres ont été modifiés depuis la dernière lecture de para-<br>mètre|
||||1 = Aucun paramètre n'a été modifié|
|||9|0 = Séquence de phase négative<br>1 = Séquence de phase positive|
|||10–15|Réservé|
|40605|Courant|0–13|Courant efficace moyen sur les 3 phases|
|||14–15|Réservé|
|40606|Courant|0–9|Courant (% de FLC du moteur)|
|||10–15|Réservé|

<span id="page-17"></span>

![](_img/p0017-02.png){width=68px}

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|40607|Température du moteur|0–7|Modèle thermique du moteur (%)|
|||8–15|Réservé|
|40608|Alimentation|0–11|Alimentation|
|||12–13|Échelle de puissance<br>0 = Multiplier la puissance par 10 pour obtenir W<br>1 = Multiplier la puissance par 100 pour obtenir W<br>2 = Puissance (kW)|
||||3 = Multiplier la puissance par 10 pour obtenir kW|
|||14–15|Réservé|
|40609|Facteur de puissance %|0–7|100 % = facteur de puissance de 1|
|||8–15|Réservé|
|40610|Tension|0–13|Tension efficace moyenne sur les 3 phases|
|||14–15|Réservé|
|40611|Courant|0–13|Courant de phase 1 (efficace)|
|||14–15|Réservé|
|40612|Courant|0–13|Courant de phase 2 (efficace)|
|||14–15|Réservé|
|40613|Courant|0–13|Courant de phase 3 (efficace)|
|||14–15|Réservé|
|40614|Tension|0–13|Tension de phase 1|
|||14–15|Réservé|
|40615|Tension|0–13|Tension de phase 2|
|||14–15|Réservé|
|40616|Tension|0–13|Tension de phase 3|
|||14–15|Réservé|
|40617|Numéro de version de liste<br>des paramètres|0–7<br>8–15|Révision mineure de liste des paramètres<br>Version majeure de liste des paramètres|

<span id="page-18"></span>

![](_img/p0018-02.png){width=68px}

|**Registre**|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|40618|État d'entrée digitale|0–15|Pour toutes les entrées, 0 = ouverte, 1 = fermée (court-circuit)|
||||0 = Marche/arrêt|
||||1 = Réservé|
||||2 = Reset|
||||3 = Entrée A|
||||4 = Entrée B|
||||5–15 = Réservé|
|40619|Code d'arrêt|0–7|Voir les<br>4.8<br>Codes d'arrêt|
|||8–15|Réservé|
|40620–<br>40631|Réservé|||

**REMARQUE**

La lecture du registre 40603 (Valeur de paramètre modifié) réinitialise les registres 40602 (Numéro de paramètre modifié) et 40604 (Des paramètres ont été modifiés). Toujours lire les registres 40602 et 40604 avant de lire le registre 40603.

## 4.7 Exemples

**Tableau 5: Ordre : Démarrage**

|**Message**|**Adresse du démarreur progressif**|**Code de fonction**|**Adresse du registre**|**Données**|**CRC**|
|---|---|---|---|---|---|
|Entrée|20|06|40002|1|CRC1, CRC2|
|Sortie|20|06|40002|1|CRC1, CRC2|

**Tableau 6: État du démarreur progressif : Fonctionne**

|**Message**|**Adresse du démarreur progressif**|**Code de fonction**|**Adresse du registre**|**Données**|**CRC**|
|---|---|---|---|---|---|
|Entrée|20|03|40003|1|CRC1, CRC2|
|Sortie|20|03|2|xxxx0011|CRC1, CRC2|

**Tableau 7: Code d'arrêt : Surcharge moteur**

|**Message**|**Adresse du démarreur progressif**|**Code de fonction**|**Adresse du registre**|**Données**|**CRC**|
|---|---|---|---|---|---|
|Entrée|20|03|40004|1|CRC1, CRC2|
|Sortie|20|03|2|00000010|CRC1, CRC2|

<span id="page-19"></span>

![](_img/p0019-02.png){width=68px}

**Tableau 8: Télécharger le paramètre du démarreur progressif – Lire le paramètre 5 (paramètre 1-5 Locked Rotor Current (Courant de rotor verrouillé)), 600 %**

|**Message**|**Adresse du démarreur progressif**|**Code de fonction**|**Registre**|**Données**|**CRC**|
|---|---|---|---|---|---|
|Entrée|20|03|40013|1|CRC1, CRC2|
|Sortie|20|03|2 (octets)|600|CRC1, CRC2|

**Tableau 9: Charger un seul paramètre sur le démarreur progressif – Écrire le paramètre 61 (paramètre 2-9 Stop Mode (Mode d'arrêt)), régler = 1**

|**Message**|**Adresse du démarreur progressif**|**Code de fonction**|**Registre**|**Données**|**CRC**|
|---|---|---|---|---|---|
|Entrée|20|06|40024|1|CRC1, CRC2|
|Sortie|20|06|40024|1|CRC1, CRC2|

**Tableau 10: Charger de multiples paramètres sur le démarreur progressif – Écrire les paramètres 9, 10, 11 (paramètres 2-2 à 2-4), régler aux valeurs de 15 s, 300 % et 350 %, respectivement**

|**Message**|**Adresse du démarreur progressif**|**Code de fonction**|**Registre**|**Données**|**CRC**|
|---|---|---|---|---|---|
|Entrée|20|16|40017, 3|15, 300, 350|CRC1, CRC2|
|Sortie|20|16|40017, 3|15, 300, 350|CRC1, CRC2|

**REMARQUE**

Cette fonction peut uniquement être utilisée pour charger des paramètres consécutifs. Le champ Register (Registre) indique le nombre de paramètres à charger et le numéro du registre du 1er paramètre.

<span id="page-20"></span>

![](_img/p0020-02.png){width=68px}

## 4.8 Codes d'arrêt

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

<span id="page-21"></span>

![](_img/p0021-02.png){width=68px}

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

<span id="page-22"></span>

![](_img/p0022-02.png){width=68px}

## 4.9 Codes d'erreur Modbus

|**Code**|**Description**|**Exemple**|
|---|---|---|
|1|Code de fonction illégale|L'adaptateur ou le démarreur progressif ne prend pas en charge la fonction demandée.|
|2|Adresse de données illégale|L'adaptateur ou le démarreur progressif ne prend pas en charge l'adresse de registre spécifiée.|
|3|Valeur de données illégale|L'adaptateur ou le démarreur progressif ne prend pas en charge une des valeur de données<br>reçues.|
|4|Erreur de dispositif esclave|Une erreur s'est produite au cours de la tentative d'exécution de la fonction demandée.|
|6|Dispositif esclave occupé|L'adaptateur est occupé (par exemple, écriture de paramètres sur le démarreur progressif).|

<span id="page-23"></span>

![](_img/p0023-02.png){width=68px}
