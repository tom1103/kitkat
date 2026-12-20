# 7.6.4 Commande (indice de menu 5.5)

## 7.6.4.1 Réglages généraux (indice de menu 5.5.1)

### P 5.5.1.1 Sélection source de commande

Utiliser ce paramètre pour sélectionner la source de commande de l’unité.

|**Valeur par défaut :**|0 [Digital. et mot ctrl.]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|801|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-149"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Digital. et mot ctrl.|Utiliser l’entrée digitale et le mot de contrôle.|
|1|Seulement digital|Utiliser l’entrée digitale uniquement.|
|2|Mot contr. seulement|Utiliser le mot de contrôle uniquement.|

### P 5.5.1.2 Source contrôle

Utiliser ce paramètre pour sélectionner la source du mot de contrôle.

|**Valeur par défaut :**|1 [Port FC]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|802|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Aucun|
|1|FC Port (Port FC)|

### P 5.5.1.6 Mot état configurable

Utiliser ce paramètre pour définir les bits du mot d’état. Les bits 5 et 12 à 15 du STW peuvent être configurés pour divers signaux d’état du variateur.

|**Valeur par défaut :**|1 [Profil par défaut]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|813|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|1|Profil par défaut|
|10|État DI T13|
|11|État DI T14|
|12|État DI T15|
|13|État DI T17|
|15|État DI T18|
|21|Avertis.thermiq.|
|30|Défaut frein (IGBT)|
|40|Hors plage de référence|
|54|Fonctionnement|
|59|À la référence|

![](../../_img/p0149-12.png){width=720px}

<span id="page-150"></span>

### P 5.5.1.7 Mot contrôle configurable

Utiliser ce paramètre pour définir les bits du mot de contrôle. Le mot de contrôle comporte 16 bits (0 à 15). Les bits 10 et 12 à 15 sont configurables.

|**Valeur par défaut :**|1 [Profil par défaut]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|814|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Aucun|
|1|Profil par défaut|
|2|CTW valide, actif à l’état bas|

### P 5.5.1.10 État exploi. à mise ss tension

Sélectionner le mode d’exploitation pour le redémarrage à la reconnexion du variateur au secteur après une mise hors tension. La fonction n’est active qu’en mode Local.

|**Valeur par défaut :**|1 [Arr.forcé, réf.mémor]|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|4|**Unité :**<br>–|
|**Type de données :**<br>oici les sélections po|enum<br>ur le paramètre.|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Redém auto|Redémarrer le variateur de fréquence en conservant les réglages<br>de démarrage ou d’arrêt à l’aide des boutons_START_ou_STOP_,<br>sélectionnés avant la mise hors tension du variateur de fréquence.|
|1|Arrêt forcé, réf.=mémor|Redémarrer le variateur de fréquence avec une référence locale<br>mémorisée, après réapparition de la tension réseau et après avoir<br>appuyé sur_START_.|
|2|Arrêt forcé, réf.=0|Remet la référence locale à 0 lors du redémarrage du variateur de<br>fréquence.|

Voici les sélections pour le paramètre.

### P 5.5.1.15 Bouton [REM/LOC]

Utiliser ce paramètre pour sélectionner la fonction du bouton REM/LOC. Pour éviter tout changement accidentel de LOC/REM du variateur, sélectionner [0] Désactivé. Le réglage peut être verrouillé à l’aide du P 6.6.20 Mot de passe.

|**Valeur par défaut :**|1 [Activé]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|46|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-151"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Désactivé|
|1|Activé|

## P 5.5.1.16 Bouton [Arrêt/Reset]

Utiliser ce paramètre pour sélectionner la fonction du bouton _Arrêt/Reset_ . Pour empêcher tout arrêt ou reset accidentel du variateur à partir du panneau de commande, sélectionner [0] Désactivé. Le réglage peut être verrouillé à l’aide du P 6.6.20 Mot de passe.

|**Valeur par défaut :**|1 [Activé]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|44|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Désactivé|
|1|Activé|
|7|Activ reset seulem|

## 7.6.4.2 Digital/Bus (indice de menu 5.5.2)

## P 5.5.2.1 Sélect. roue libre

Utiliser ce paramètre pour choisir si la fonction roue libre doit être commandée via les bornes (entrée digitale) et/ou via le bus.

**REMARQUE**

|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélec|tion source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|---|---|---|---|
|**Valeur par défaut :**|3 [Digital ou bus]|**Type de paramètre :**|Sélection|
|**Numéro de**|850|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée digitale|Activer l’ordre de roue libre via une entrée digitale.|
|1|Bus|Activer l’ordre de roue libre via le port de communication série ou<br>l’option bus de terrain.|
|2|Digital et bus|Activer l’ordre de roue libre via le bus de terrain/port de<br>communication série et une entrée digitale supplémentaire.|
|3|Digital ou bus|Activer l’ordre de roue libre via le bus de terrain/port de<br>communication série ou via l’une des entrées digitales.|

<span id="page-152"></span>

## P 5.5.2.2 Sélect. arrêt rapide

Utiliser ce paramètre pour déterminer si la fonction d’arrêt rapide est commandée via les bornes (entrée digitale) et/ou le bus.

|**REMARQUE**||
|---|---|
|Ce paramètre n’est actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**<br>3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**<br>851<br>**Unité :**|–|
|**paramètre :**||
|**Type de données :**<br>enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée digitale|Activer l’ordre d’arrêt rapide via une entrée digitale.|
|1|Bus|Activer l’ordre d’arrêt rapide via le port de communication série ou<br>l’option bus de terrain.|
|2|Digital et bus|Activer l’ordre d’arrêt rapide via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|3|Digital ou bus|Activer l’ordre d’arrêt rapide via le bus de terrain/port de<br>communication série ou via l’une des entrées digitales.|

## P 5.5.2.3 Sélect. freinage CC

Utiliser ce paramètre pour choisir si le freinage CC est commandé via les bornes (entrée digitale) et/ou via le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|852<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée dig.|Activer l’ordre de freinage CC via une entrée digitale.|
|1|Bus|Activer l’ordre de freinage CC via le port de communication série<br>ou l’option bus de terrain.|
|2|Digital et bus|Activer l’ordre de freinage CC via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|3|Digital ou bus|Activer l’ordre de freinage CC via le bus de terrain/port de<br>communication série ou via l’une des entrées digitales.|

![](../../_img/p0152-11.png){width=701px}

<span id="page-153"></span>

## P 5.5.2.4 Sélect.dém.

Utiliser ce paramètre pour choisir si la fonction au démarrage du variateur est commandée via les bornes (entrée digitale) et/ou via le bus de terrain. Ce paramètre n’est actif que lorsque le P 5.5.1.1 Sélection source de commande est réglé sur [0] Digital. et mot ctrl.

|**Valeur par défaut :**|3 [Digital ou bus]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|853|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée digitale|Une entrée digitale déclenche la fonction de démarrage.|
|1|Bus|Un port de communication série ou le bus de terrain déclenche la<br>fonction de démarrage.|
|2|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la fonction de démarrage.|
|3|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenche la fonction de démarrage.|

## P 5.5.2.5 Sélect.Invers.

Utiliser ce paramètre pour choisir si la fonction d’inversion du variateur est commandée via les bornes (entrée digitale) et/ou via le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|854<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée digitale|Une entrée digitale déclenche la fonction d’inversion.|
|1|Bus|Un port de communication série ou le bus de terrain déclenche la<br>fonction d’inversion.|
|2|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la fonction d’inversion.|
|3|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenche la fonction d’inversion.|

## P 5.5.2.6 Sélect.proc.

<span id="page-154"></span>

Utiliser ce paramètre pour déterminer si la sélection de configuration du variateur est commandée via les bornes (entrée digitale) et/ou via le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|855<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée digitale|Une entrée digitale déclenche la sélection de process.|
|1|Bus|Un port de communication série ou le bus de terrain déclenche la<br>sélection de process.|
|2|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la sélection de process.|
|3|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenche la sélection de process.|

## P 5.5.2.7 Sélect. réf. prédéfinie

Utiliser ce paramètre pour déterminer si la sélection de référence prédéfinie du variateur est commandée via les bornes (entrée digitale) et/ou le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|856<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée digitale|Une entrée digitale déclenche la sélection de référence prédéfinie.|
|1|Bus|Un port de communication série ou le bus de terrain déclenche la<br>sélection de référence prédéfinie.|
|2|Digital et bus|Le bus de terrain/port de communication série et une entrée<br>digitale déclenchent la sélection de référence prédéfinie.|
|3|Digital ou bus|Le bus de terrain/port de communication série ou une entrée<br>digitale déclenche la sélection de référence prédéfinie.|

![](../../_img/p0154-10.png){width=701px}

<span id="page-155"></span>

## 7.6.4.3 Référence (indice de menu 5.5.3)

## P 5.5.3.1 Plage de référence

Utiliser ce paramètre pour sélectionner la plage du signal de référence et du signal de retour.

|**Valeur par défaut :**|0 [Min-Max]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|300|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Min-Max|Sélectionner la plage du signal de référence et du signal de retour.<br>Les valeurs de signal peuvent être positives uniquement ou<br>positives et négatives.|
|1|-Max–Max|Pour les valeurs positives et négatives (dans les deux sens), par<br>rapport auP 5.8.1 Sens de rotation.|

## P 5.5.3.2 Unité référence/retour

Utiliser ce paramètre pour sélectionner l’unité à utiliser dans les références et le retour du régulateur PID de process.

|**Valeur par défaut :**|3 [Hz]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|301|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Aucun|
|1|%|
|2|tr/min|
|3|Hz|
|4|Nm|
|5|PPM|
|10|l/min|
|12|Imp/s|
|20|l/s|
|21|l/min|
|22|l/h|
|23|m³/s|
|24|m³/min|
|25|m³/h|

![](../../_img/p0155-12.png){width=720px}

<span id="page-156"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|30|kg/s|
|31|kg/min|
|32|kg/h|
|33|t/min|
|34|t/h|
|40|m/s|
|41|m/min|
|45|m|
|60|°C|
|70|mbar|
|71|bar|
|72|Pa|
|73|kPa|
|74|m WG|
|80|kW|
|120|GPM|
|121|gal/s|
|122|gal/min|
|123|gal/h|
|124|CFM|
|125|pi³/s|
|126|pi³/min|
|127|pi³/h|
|130|lb/s|
|131|lb/min|
|132|lb/h|
|140|pi/s|
|141|pi/min|
|145|pi|
|150|lb pi|
|160|°F|
|170|psi|
|171|lb/po²|
|172|po WG|
|173|pi WG|
|180|ch|

<span id="page-157"></span>

## P 5.5.3.3 Référence maximale

Utiliser ce paramètre pour définir la référence maximale. La référence maximale est la valeur maximum pouvant être obtenue en additionnant toutes les références. L’unité de la référence maximale correspond à la configuration du P 5.4.2 Mode Config.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|303|**Unité :**|Unité référence/retour|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

## P 5.5.3.4 Référence minimale

Utiliser ce paramètre pour définir la référence minimale. La référence minimale est la valeur minimum pouvant être obtenue en additionnant toutes les références. La référence minimale est uniquement active lorsque le P 5.5.3.1 Plage de référence est défini sur [0] Min.- Max. L’unité de la référence minimale correspond au choix de configuration du P 5.4.2 Mode Config.

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|302|**Unité :**|Unité référence/retour|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

## P 5.5.3.5 Fonction référence

Utiliser ce paramètre pour sélectionner la source de référence à utiliser. Pour additionner les sources de référence prédéfinie et externe, sélectionner [0] Somme. Pour utiliser la source de référence prédéfinie ou externe, sélectionner [1] Externe/prédéfinie.

|**Valeur par défaut :**|0 [Somme]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|304|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Somme|Additionner les sources de référence prédéfinies et externes.|
|1|Externe/prédéfinie|Utiliser la source de référence externe ou prédéfinie. Le passage<br>entre externe et prédéfinie s’effectue via un ordre ou une entrée<br>digitale.|

## P 5.5.3.6 Emplacement de la référence

Utiliser ce paramètre pour sélectionner l’emplacement de la référence à activer. Sélectionner [0] Lié à Loc./Dis. pour utiliser la référence locale en mode local ou la référence distante en mode distant. Pour utiliser la même réf. dans les modes distant et local, sélectionner [1] Distant ou [2] Local respectivement.

|**Valeur par défaut :**|0 [Lié à Loc./Dis.]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|313|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-158"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Lié à loc./dis.|
|1|A distance|
|2|Local|

## P 5.5.3.7 Source référence 1

Utiliser ce paramètre pour sélectionner l’entrée du premier signal de référence. Les paramètres P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et P 5.5.3.9 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

|**Valeur par défaut :**|1 [Entrée ANA 33]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|315|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|1|Entrée ANA 33|
|2|Entrée ANA 34|
|8|Entrée fréquence 18|
|11|Référence bus locale|
|20|Potentiomètre digital|
|21|Potentiomètre|

## P 5.5.3.8 Source référence 2

Utiliser ce paramètre pour sélectionner l’entrée du deuxième signal de référence. Les paramètres P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et P 5.5.3.9 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

|**Valeur par défaut :**|2 [Entrée ANA 34]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|316|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|1|Entrée ANA 33|
|2|Entrée ANA 34|
|8|Entrée fréquence 18|

![](../../_img/p0158-13.png){width=701px}

<span id="page-159"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|11|Référence bus locale|
|20|Potentiomètre digital|
|21|Potentiomètre|

## P 5.5.3.9 Source référence 3

Utiliser ce paramètre pour sélectionner l’entrée du troisième signal de référence. P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et P 5.5.3.9 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

|**Valeur par défaut :**|11 [Référence bus locale]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|317|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|1|Entrée ANA 33|
|2|Entrée ANA 34|
|8|Entrée fréquence 18|
|11|Référence bus locale|
|20|Potentiomètre digital|
|21|Potentiomètre|

## P 5.5.3.10 Référence prédéfinie

Utiliser ce paramètre, un tableau [8], pour déterminer les références prédéfinies. Saisir jusqu’à huit références prédéfinies différentes. Pour activer une référence prédéfinie, utiliser l’entrée digitale et sélectionner parmi [16] Réf. prédéfinie bit 0, [17] Réf. prédéfinie bit 1 ou [18] Réf. prédéfinie bit 2 dans le paramètre correspondant du groupe de paramètres P 9.4.1 Entrée digitale.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (-100,00-100,00)|
|---|---|---|---|
|**Numéro de**|310|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

## P 5.5.3.11 Réf. prédéf. relative

Utiliser ce paramètre, un tableau [8], pour définir une valeur fixe à ajouter à la valeur variable définie au P 5.5.3.12 Source réf. mise à éch. relative. Leur somme est multipliée par la référence réelle. Le produit est ensuite ajouté à la référence réelle pour donner la référence réelle résultante.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (-100,00-100,00)|
|---|---|---|---|
|**Numéro de**|314|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0159-13.png){width=720px}

<span id="page-160"></span>

![](../../_img/p0160-01.png){width=682px}

**Illustration 77: Réf. prédéf. relative**

![](../../_img/p0160-03.png){width=682px}

**Illustration 78: Référence réelle**

## P 5.5.3.12 Source réf. mise à éch. relative

Utiliser ce paramètre pour définir une valeur variable à ajouter à la valeur fixe définie au P 5.5.3.11 Réf. prédéf. relative. Leur somme est multipliée par la référence réelle. Le produit est ensuite ajouté à la référence réelle pour donner la référence réelle résultante.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|318|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|1|Entrée ANA 33|
|2|Entrée ANA 34|
|8|Entrée fréquence 18|
|11|Référence bus locale|
|21|Potentiomètre|

## P 5.5.3.13 Gel delta progressif haut/bas

Utiliser ce paramètre pour saisir une valeur de pourcentage (relative) à ajouter ou retrancher à la référence réelle de rattrapage ou ralentissement, respectivement.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (0,00-100,00)|
|---|---|---|---|
|**Numéro de**|312|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture/écriture|

## P 5.5.3.14 Fenêtre sur référence

Utiliser ce paramètre pour définir l’écart maximal avant que sur référence ne soit acceptée.

<span id="page-161"></span>

|**Valeur par défaut :**|0,100|**Type de paramètre :**|Plage (0,000–999999,999)|
|---|---|---|---|
|**Numéro de**|305|**Unité :**|ReferenceFeedbackUnit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

## P 5.5.3.20 Activer potentiomètre

Utiliser ce paramètre pour activer ou désactiver le potentiomètre. Le réglage peut être verrouillé à l’aide du P 6.6.20 Mot de passe.

|**Valeur par défaut :**|0 [Désactivé]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|45|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Désactivé|
|1|Activée|

## 7.6.4.4 Rampe (indice de menu 5.5.4)

## P 5.5.4.1 Sélect. type rampe 1

Utiliser ce paramètre pour sélectionner le type de rampe selon les spécifications d’accél./décél. Une rampe linéaire assure une accélération constante au cours de la rampe. Rampe S et Rampe S 2 assurent une accélération non linéaire.

|**Valeur par défaut :**|0 [Linéaire]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|340|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Linéaire||
|1|Rampe S||
|2|Rampe S 2|Rampe S basée sur les valeurs définies auP 5.5.4.2 Temps<br>d’accél. rampe 1etP 5.5.4.3 Temps de décél. rampe 1(à utiliser<br>uniquement avec le mode de contrôle de vitesse).|

## P 5.5.4.2 Temps d’accél. rampe 1

Utiliser ce paramètre pour saisir le temps d’accélération. Les valeurs vont de 0 Hz à la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale. Sélectionner un temps de rampe d’accélération tel que le courant de sortie ne dépasse pas la limite de courant du P 2.7.1 Limite de courant de sortie % au cours de la rampe.

|**Valeur par défaut :**<br>Dépend de la taille|**Type de paramètre :**<br>Plage (0,01-3600,00)|
|---|---|

<span id="page-162"></span>

|**Numéro de**|341|**Unité :**|s|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

## P 5.5.4.3 Temps de décél. rampe 1

Utiliser ce paramètre pour saisir le temps de décélération. Les valeurs vont de la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale à 0 Hz. Sélectionner un temps de rampe de décélération tel que le mode régénérateur du moteur n’occasionne pas de surtension dans l’onduleur et tel que le courant généré ne dépasse pas la limite de courant définie au P 2.7.1 Limite de courant de sortie %.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,01-3600,00)|
|---|---|---|---|
|**Numéro de**|342|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

## P 5.5.4.8 Sélect. type rampe 2

Utiliser ce paramètre pour sélectionner le type de rampe selon les spécifications d’accél./décél. Une rampe linéaire assure une accélération constante au cours de la rampe. Rampe S et Rampe S 2 assurent une accélération non linéaire.

|**Valeur par défaut :**|0 [Linéaire]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|350|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Linéaire||
|1|Rampe S||
|2|Rampe S 2|Rampe S basée sur les valeurs définies auP 5.5.4.9 Temps<br>d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2(à utiliser<br>uniquement avec le mode de contrôle de vitesse).|

## P 5.5.4.9 Temps d’accél. rampe 2

Utiliser ce paramètre pour saisir le temps d’accélération. Les valeurs vont de 0 Hz à la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale. Sélectionner un temps de rampe d’accélération tel que le courant de sortie ne dépasse pas la limite de courant du P 2.7.1 Limite de courant de sortie % au cours de la rampe.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,01-3600,00)|
|---|---|---|---|
|**Numéro de**|351|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

## P 5.5.4.10 Temps de décél. rampe 2

<span id="page-163"></span>

Utiliser ce paramètre pour saisir le temps de décélération. Les valeurs vont de la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale à 0 Hz. Sélectionner un temps de rampe de décélération tel que le mode régénérateur du moteur n’occasionne pas de surtension dans l’onduleur et tel que le courant généré ne dépasse pas la limite de courant définie au P 2.7.1 Limite de courant de sortie %.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,01-3600,00)|
|---|---|---|---|
|**Numéro de**|352|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|
