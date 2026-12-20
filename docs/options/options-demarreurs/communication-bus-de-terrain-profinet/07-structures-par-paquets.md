# 7 Structures par paquets

## 7.1 Garantir une commande sûre et réussie

Les données écrites dans le module PROFINET restent dans son registre jusqu'à ce qu'elles soient écrasées ou que le module soit réinitialisé. Le module PROFINET ne transfère pas d'ordres doubles consécutifs au démarreur progressif.

- Si le démarreur progressif est lancé par communication par bus de terrain mais arrêté par le LCP ou une entrée distante, un ordre de démarrage identique ne peut pas être utilisé pour redémarrer le démarreur progressif.

- Si le démarreur progressif est contrôlé par l'intermédiaire du LCP ou des entrées distantes (et par les communications de bus de terrain), un ordre de commande doit être immédiatement suivi d'une demande de statut pour confirmer que l'ordre a été traité.

**AVIS!**

**Fonctions disponibles uniquement dans le VLT**<sup>®</sup> **Soft Starter MCD 500 :**

- **Gestion des paramètres.**

- **Double commande de moteur.**

- **Entrées digitales.**

- **Jogging.**

- **Mesure du courant en ampères.**

- **Informations sur la puissance.**

- **Avertissements.**

![](_img/p0016-17.png){width=313px}

**Tableau 7.1 Structure de données E/S de commande**

## 7.3 Ordres d'état (lecture seule)

Les informations concernant l'état du démarreur progressif sont toujours disponibles lorsque le dispositif est raccordé à un démarreur progressif.

**AVIS!**

**Pour les modèles MCD5-0053B et plus petits (ID de modèle de démarreur progressif 1–4), le courant indiqué par l'intermédiaire des registres de communication est 10 fois plus élevé que la valeur réelle.**

**AVIS!**

**Les démarreurs progressifs à boucle ouverte VLT**<sup>®</sup> **Compact Starter MCD 201 ne prennent pas en charge les informations de courant et de température du moteur.**

## 7.2 Ordres de commande (écriture seule)

Utiliser les structures suivantes pour envoyer un ordre de commande au démarreur progressif :

### 7.3.1 Octets 0–1 : État du contrôle

|**Bits**|**Détails**|
|---|---|
|0–5|Courant du moteur (%FLC).|
|6|Source de l'ordre<br>0 = Hand On.<br>1 = Auto On.|
|7|1 = Rampe (démarrage ou arrêt en cours).|
|8|1 = Prêt.|
|9|1 = Démarrage, fonctionnement ou arrêt en cours.|
|10|1 = Arrêté.|
|11|1 = Avertissement.|
|12–15|Réservé.|

**Tableau 7.2 Description des octets 0–1**

<span id="page-17"></span>

### 7.3.2 Octets 2–3 : État du démarreur

### 7.3.6 Octets 10–59 : Informations supplémentaires

|**Bits**<br>0–3|**Détails**<br>La valeur décimale des bits 0–3 indique l'état du|**Octet **|**Description**|**Bits**|**Détails**|
|---|---|---|---|---|---|
||<br>démarreur progressif :|10–11|Version|0–5|Réservé.|
||0 = Erreur de communication entre le dispositif et le|||6–8|Version de liste des paramètres|
||démarreur progressif.||||de produit.|
||1 = Prêt.<br>|||9–15|Code type de produit|
||2 = Démarrage en cours.||||4 = MCD 200|
||3 = Fonctionnement en cours.||||7 = MCD 500|
||4 = Arrêt en cours.|12–13|Détails du|||
||5 = Pas prêt (temporisation de redémarrage, vérification de||dispositif|||
||température de redémarrage).|14–15|Réservé|||
||6 = Arrêté.|16–17|Réservé|||
||7 = Menu ouvert (démarrage impossible).|18–19|État du|0–4|0 =Réservé.|
||8 = Jogging vers l'avant.<br>||démarreur||1 = Prêt.|
||9 = Jogging inverse.||progressif||2 = Démarrage en cours|
|4|0 = Séquence de phase négative.<br>1 = Séquence de phase positive.||||.<br>3 = Fonctionnement en cours.<br>4 = Arrêt en cours.|
|5|1 = Courant supérieur à FLC.||||5 = Pas prêt (temporisation de|
|6|0 = Non initialisé.||||redémarrage, vérification de|
||1 = Initialisé.||||température de redémarrage).|
|7|1 = Erreur de communication entre le dispositif et le||||6 = Arrêté.|
||démarreur progressif.||||7 = Mode de programmation.|
|8–15|Réservé.||||<br>8 = Jogging vers l'avant.<br>|
|**Tabl**|**eau 7.3 Description des octets 2–3**||||9 = Jogging inverse.<br>|
|||||5|1 = Avertissement.|
|||||6|0 = Non initialisé.|
|7.3.3|Octets 4–5 : Code d'arrêt||||1 = Initialisé.|
|||||7|0 = Hand On.|
|**Bits**|**Détails**||||1 = Auto On.|
|0–15|Voir lechapitre 7.5 Code d'arrêt.|||8|Réservé.|
|**Tabl**|**eau 7.4 Description des octets 4–5**|||9|0 = Séquence de phase<br>négative.|
||||||1 = Séquence de phase|
|7.3.4|Octets 6–7 : Courant moteur||||<br>positive.|
|||||10–15|Voir lechapitre 7.5 Code d'arrêt.|
|**Bits**|**Détails**|20–21|Courant|0–13|Courant moyen sur les 3|
|0–15|Courant efficace moyen sur les 3 phases.||||<br>phases.|
|||||14–15|Réservé.|
|**Tabl**|**au 7.5 Courant moteur**|22–23|Courant|0–9|Courant (% de FLC).|
|3|O 89  T°|||10–15|Réservé.|
|..|ctets – :  moteur|24–25|Température du|0–7|Mode thermique de moteur 1|
||||moteur||(%).|
|**Bits**|**Détails**|||8–15|Mode thermique de moteur 2|
|0–15|Modèle thermique de moteur 1 (%).||||<br>(%).|
|**Tabl**|**eau 7.6 Description des octets 8–9**|26–27|Puissance<sup>1)</sup>|0–11<br>|Puissance.<br>É|
|||||12–13 <br>14–15|chelle de puissance.<br> Réservé.|
|||28–29|Facteur de|0–7|100 % = Facteur de puissance|
||||puissance %||de 1.|
|||||8–15|Réservé.|
|||30–31|Réservé|||
|||32–33|Courant|0–13|Courant de phase 1 (efficace).|
|||||14–15|fi<br> Réservé.|

### 7.3.3 Octets 4–5 : Code d'arrêt

![](_img/p0017-07.png){width=232px}

![](_img/p0017-08.png){width=191px}

<span id="page-18"></span>

|**Octet **|**Description**|**Bits**|**Détails**|
|---|---|---|---|
|34–35|Courant|0–13|Courant de phase 2 (efficace).|
|||14–15|Réservé.|
|36–37|Courant|0–13|Courant de phase 3 (efficace).|
|||14–15|Réservé.|
|38–39|Réservé|||
|40–41|Réservé|||
|42–43|Réservé|||
|44–45|Numéro de<br>version de liste|0–7|Version mineure de liste des<br>paramètres.|
||des paramètres|8–15|Version majeure de liste des<br>paramètres.|
|46–47|État d'entrée<br>digitale|0–15|Pour toutes les entrées, 0 =<br>ouverte, 1 = fermée (court-<br>circuit).<br>0 = Démarrage.<br>1 = Arrêt.<br>2 = Reset.<br>3 = Entrée A.<br>4–15 =Réservé.|
|48–49|Code d'arrêt|0–15|Voir lechapitre 7.5 Code d'arrêt.|
|50–59|Réservé|||

**Tableau 7.7 Description des octets 10–59**

1) L'échelle de puissance fonctionne comme suit :

0 = Multiplier la puissance par 10 pour obtenir W.

1 = Multiplier la puissance par 100 pour obtenir W.

2 = Puissance (kW).

**ATTENTION**

### COMPORTEMENT IMPRÉVISIBLE

**Changer les valeurs du groupe de paramètres 20-** Factory Parameters (paramètres d'usine) peut entraîner un comportement imprévisible du démarreur progressif.**

- **Ne pas changer les valeurs par défaut des paramètres du groupe de paramètres 20-** Factory Parameters (paramètres d'usine).**

### 7.4.1 Sortie

Utiliser les octets de sortie 2–5 pour lire ou écrire un paramètre dans le démarreur progressif.

|**Octet **|**Bits **|**Détails**|
|---|---|---|
|2|0–7|Numéro de paramètre à lire/écrire.|
|3|0|Réservé.|
||1|1 = Lire le paramètre.|
||2|1 = Écrire le paramètre.|
||3–7|Réservé.|
|4|0–7|Valeur de paramètre d'octet basse pour écrire dans<br>le démarreur progressif/mettre à zéro les valeurs de<br>données à lire.|
|5|0–7|Valeur de paramètre d'octet élevée pour écrire dans<br>le démarreur progressif/mettre à zéro les valeurs de<br>données à lire.|

3 = Multiplier la puissance par 10 pour obtenir kW.

**Tableau 7.8 Structure des octets de sortie maître à esclave**

## 7.4 Gestion des paramètres (lecture/ écriture)

Le module PROFINET peut lire et écrire des valeurs de paramètres dans le démarreur progressif. Le module gère 1 paramètre à la fois.

Le dispositif référence les paramètres en fonction de leur position dans la liste des paramètres du démarreur progressif.

- Le paramètre numéro 1 correspond au paramètre 1-1 Motor Full Load Current (courant de pleine charge du moteur).

- Le VLT<sup>®</sup> Soft Starter MCD 500 comporte 112 paramètres. Le paramètre 112 correspond au paramètre 20-6 Pedestal Detect (détection de socle).

### 7.4.2 Entrée

Les données de gestion des paramètres provenant du démarreur progressif sont indiquées dans les octets d'entrée 60–53.

|**Octet **|**Bits **|**Détails**|
|---|---|---|
|60|0–7|Écho de numéro de paramètre.|
|61|0|1 = Numéro de paramètre non valide.|
||1|1 = Valeur de paramètre non valide.|
||2–7|Réservé.|
|62|0–7|Valeur de paramètre d'octet basse lue dans le<br>démarreur progressif.|
|63|0–7|Valeur de paramètre d'octet élevée lue dans le<br>démarreur progressif.|

**Tableau 7.9 Structure des octets d'entrée maître à esclave**

<span id="page-19"></span>

## 7.5 Code d'arrêt

Les codes d'arrêt sont rapportés dans les registres 30241 et 30254 (mode standard) et le registre 40604 (mode antérieur).

|**Code**|**Description**|**MCD**|**MCD**|**MCD**|
|---|---|---|---|---|
|**d'arrêt**||**201**|**202**|**500**|
|0|Pas d'arrêt|✓|✓|✓|
|1|Temps de démarrage excessif||✓|✓|
|2|Surcharge moteur||✓|✓|
|3|Thermistance moteur||✓|✓|
|4|Déséquilibre du courant||✓|✓|
|5|Fréquence moteur|✓|✓|✓|
|6|Séquence de phase||✓|✓|
|7|Surcourant instantané|||✓|
|8|Perte de puissance|✓|✓|✓|
|9|Sous-courant|||✓|
|10|Surtempérature du<br>dissipateur de chaleur|||✓|
|11|Raccordement du moteur|||✓|
|12|Déclenchement de l'entrée A|||✓|
|13|FLC trop élevé|||✓|
|14|Option non acceptée<br>(fonction non disponible en<br>triangle intérieur)|||✓|
|15|Communication de<br>démarreur progressif (entre<br>le dispositif et le démarreur<br>progressif)|✓|✓|✓|
|16|Communication de réseau<br>(entre le dispositif et le<br>démarreur progressif)|✓|✓|✓|
|17|Erreur interne x (où x est le<br>code de défaut indiqué dans<br>leTableau 7.11)|||✓|
|23|Paramètre hors gamme|||✓|
|25|Échec de bipasse (contacteur<br>de bipasse)|||✓|
|26|Perte de phase L1|||✓|
|27|Perte de phase L2|||✓|
|28|Perte de phase L3|||✓|
|29|L1-T1 en court-circuit|||✓|
|30|L2-T2 en court-circuit|||✓|
|31|L3-T3 en court-circuit|||✓|
|33<sup>1)</sup>|Temps - surcourant<br>(surcharge bipasse)||✓|✓|
|35|Batterie/horloge|||✓|
|36|Circuit de thermistance|||✓|

### 7.5.1 Erreur interne X

|**Erreur interne **|**Message affiché sur le LCP**|
|---|---|
|70–72|Erreur lecture courant Lx|
|73|ATTENTION ! Couper l'alimentation secteur|
|74–76|Raccordement du moteur Tx|
|77–79|Échec d'allumage Px|
|80–82|Échec VZC Px|
|83|Tension de commande faible|
|84–98|Erreur interne x<br>Contacter le fournisseur local en lui indiquant le<br>code de défaut (X).|

**Tableau 7.11 Code d'erreur interne associé au code d'arrêt 17**

**Tableau 7.10 Codes d'arrêt**

1) Pour le MCD 500, la protection temps - surcourant n'est disponible que sur les modèles à bipasse interne.

<span id="page-20"></span>
