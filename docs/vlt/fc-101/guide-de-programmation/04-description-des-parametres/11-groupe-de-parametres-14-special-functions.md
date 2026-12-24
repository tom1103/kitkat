# 4.11 Groupe de paramètres 14- Special Functions

## 4.11.1 14-0* Inverter Switching

Paramètres de configuration de la fréquence et du type de commutation.

#### 14-01 Switching Frequency

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fréquence de commutation de l’onduleur. Il est possible de minimiser le bruit acoustique du moteur en réglant la fréquence de commutation.

**REMARQUE**

La valeur de la fréquence de sortie du variateur ne peut jamais être supérieure à 1/10<sup>e</sup> de la fréquence de commutation. Régler la fréquence de commutation au paramètre 14-01 Switching Frequency jusqu’à ce que le moteur tourne à son niveau sonore min.

**REMARQUE**

Les fréquences de commutation élevées augmentent la génération de chaleur dans le variateur et peuvent réduire sa durée de vie.

**REMARQUE**

Tous les choix ne sont pas disponibles dans toutes les tailles.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Ran3|Modulation d’impulsions en durée réellement aléatoire 3 kHz|
|||(bruit blanc).|
|[1]|Ran5|Modulation d’impulsions en durée réellement aléatoire 5 kHz|
|||(bruit blanc).|

<span id="page-143"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|2.0 kHz|Sélectionner 2.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[3]|3.0 kHz|Sélectionner 3.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[4]|4.0 kHz|Sélectionner 4.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[5]|5.0 kHz|Sélectionner 5.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[6]|6.0 kHz|Sélectionner 6.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[7]|8.0 kHz|Sélectionner 8.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[8]|10.0 kHz|Sélectionner 10.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[9]|12.0 kHz|Sélectionner 12.0 kHz comme fréquence de commutation de<br>l’onduleur.|
|[10]|16.0 kHz|Sélectionner 16.0 kHz comme fréquence de commutation de<br>l’onduleur.|

#### 14-03 Overmodulation

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**<br>Option|
|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**<br>–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>False|
|**Option**|**Nom**|**Description**|
|[0]*|Off|Sélectionner[0] Offafin d’empêcher toute ondulation du couple<br>sur l’arbre moteur.|
|[1]|On|Sélectionner[1] Onpour obtenir une tension du bus CC et un<br>couple supplémentaires sur l’arbre moteur.|
|[3]|Limit Output Voltage|La sélection de[3] Limit Output Voltagesignifie que la tension<br>du moteur peut être configurée comme la tension du moteur de<br>sortie du variateur.|

#### 14-07 Dead Time Compensation Level

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Niveau de compensation de temps mort appliquée en pourcentage. Un haut niveau (>90 %) optimise la réponse dynamique du moteur. Un niveau compris entre 50 et 90 % convient à la minimisation de l’ondulation du couple moteur et à la dynamique du moteur. Un niveau 0 désactive la compensation du temps mort.

<span id="page-144"></span>

#### 14-08 Damping Gain Factor

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0–100%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Régler le coefficient d’amortissement pour la compensation de la tension du bus CC. Voir le paramètre 14-51 DC-Link Voltage Compensation.

#### 14-09 Dead Time Bias Current Level

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0–100%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Pour ajouter au signal de détection du courant pour la compensation du temps mort de certains moteurs, définir un signal de polarité (en pourcentage).

## 4.11.2 14-1* Mains Failure

Paramètres de configuration de surveillance et de gestion des défauts réseau.

#### 14-10 Mains Failure

|**Valeur par défaut :**|[0] No function|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Configurer l’action du variateur lorsque la tension réseau est inférieure à la limite de tension réseau configurée au paramètre 14-11 Mains Fault Voltage Level.

|**Option**|**Nom**|
|---|---|
|[0]*|No function|
|[1]|Ctrl. ramp-down|
|[2]|Ctrl. ramp-down, trip|
|[3]|Coasting|
|[4]|Kinetic back-up|
|[5]|Kinetic back-up, trip|
|[6]|Alarm|
|[7]|Kin. back-up, trip w recovery|

#### 14-11 Mains Fault Voltage Level

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (100–800 V)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|

<span id="page-145"></span>

|**Type de données :**<br>Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|

Utiliser ce paramètre pour définir la tension CA à laquelle la fonction sélectionnée au paramètre 14-10 Mains Fault Voltage Level doit être activée.

#### 14-12 Response to Mains Imbalance

|**Valeur par défaut :**|[0] Trip|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Un fonctionnement dans des conditions de déséquilibre important réduit la durée de vie du moteur. Les conditions sont considérées comme sévères si le moteur fonctionne continuellement à hauteur de la charge nominale. Si un déséquilibre réseau important est détecté, sélectionner l’une des fonctions disponibles.

**REMARQUE**

La sélection de l’option [2] Disabled peut réduire la durée de vie du variateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Trip|Arrête le variateur.|
|[1]|Warning|Émet un avertissement.|
|[2]|Disabled|Aucune action.|
|[3]|Derate|Le variateur déclasserait.|

#### 14-15 Kin. Back-up Trip Recovery Level

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.000–60000.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le niveau de récupération après sauvegarde cinétique avec arrêt pour l’application. Ce niveau de récupération correspond à la vitesse minimale du moteur à laquelle le variateur doit accélérer.

## 4.11.3 14-2* Reset Functions

Paramètres de configuration de la gestion du reset automatique, de l’arrêt spécial et du test automatique ou de l’initialisation de la carte de commande.

#### 14-20 Reset Mode

|**Valeur par défaut :**|[0] Manual reset|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Déterminer si le variateur attend un reset manuel ou s’il se réinitialise automatiquement après un arrêt. En mode de reset manuel, appuyer sur [ _Reset_ ] ou utiliser les entrées digitales pour réinitialiser le variateur.

<span id="page-146"></span>

**REMARQUE**

En mode de reset automatique, le moteur peut démarrer sans avertissement.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Manual reset|Sélectionner cette option pour réinitialiser le variateur via [_Reset_]<br>ou via les entrées digitales.|
|[1]|Automatic reset x 1|Sélectionner cette option pour effectuer un reset automatique<br>après un arrêt.|
|[2]|Automatic reset x 2|Sélectionner cette option pour effectuer entre deux resets<br>automatiques après un arrêt.|
|[3]|Automatic reset x 3|Sélectionner cette option pour effectuer entre trois resets<br>automatiques après un arrêt.|
|[4]|Automatic reset x 4|Sélectionner cette option pour effectuer entre quatre resets<br>automatiques après un arrêt.|
|[5]|Automatic reset x 5|Sélectionner cette option pour effectuer entre cinq resets<br>automatiques après un arrêt.|
|[6]|Automatic reset x 6|Sélectionner cette option pour effectuer entre six resets<br>automatiques après un arrêt.|
|[7]|Automatic reset x 7|Sélectionner cette option pour effectuer entre sept resets<br>automatiques après un arrêt.|
|[8]|Automatic reset x 8|Sélectionner cette option pour effectuer entre huit resets<br>automatiques après un arrêt.|
|[9]|Automatic reset x 9|Sélectionner cette option pour effectuer entre neuf resets<br>automatiques après un arrêt.|
|[10]|Automatic reset x 10|Sélectionner cette option pour effectuer entre 10 resets<br>automatiques après un arrêt.|
|[11]|Automatic reset x 15|Sélectionner cette option pour effectuer entre 15 resets<br>automatiques après un arrêt.|
|[12]|Automatic reset x 20|Sélectionner cette option pour effectuer entre 20 resets<br>automatiques après un arrêt.|
|[13]|Infinite auto reset|Sélectionner cette option pour un reset continu après un arrêt.|

#### 14-21 Automatic Restart Time

|**Valeur par défaut :**|10 s|**Type de paramètre :**|Plage (0–600 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Pour démarrer le mode de reset automatique, saisir l’intervalle de temps depuis l’arrêt. Ce paramètre est actif lorsque le paramètre 14-20 Reset Mode est réglé sur [1] - [13] Automatic reset.

|**REMARQUE**|
|---|

Il est impossible de régler une valeur de 0 s lorsque le paramètre 14-20 Reset Mode est réglé sur l’option [13] Infinite auto reset.

<span id="page-147"></span>

#### 14-22 Operation Mode

|**Valeur par défaut :**|[0] Normal operation|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Pour revenir aux valeurs par défaut pour tous les paramètres, sélectionner [2] Initialization.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Normal operation|Sélectionner cette option pour le fonctionnement normal du<br>variateur avec le moteur dans l’application sélectionnée.||
|[2]|Initialization|Sélectionner cette option pour réinitialiser toutes les valeurs<br>des paramètres aux réglages par défaut, sauf les paramètres de<br>communication bus, le groupe de paramètres 15-0* Operating<br>Data , et le groupe de paramètres 15-3* Alarm Log . Le variateur se<br>réinitialise à la prochaine mise sous tension. Le paramètre 14-22<br>Operation Mode revient également au réglage par défaut [0]<br>Normal operation .||

#### 14-23 Typecode Setting

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–255), tableau [21]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Réservé à l’intervention.

#### 14-24 Trip Delay at Current Limit

|**Valeur par défaut :**|60 s|**Type de paramètre :**|Plage (0–60 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le retard d’arrêt de la limite de courant en s. Un avertissement se déclenche lorsque le courant de sortie atteint la limite de courant (paramètre 4-18 Current Limit). Si l’avertissement de limite de courant est présent en permanence pour la période spécifiée dans ce paramètre, le variateur s’arrête. Pour que le variateur fonctionne en permanence dans la limite de courant sans s’arrêter, régler le paramètre sur 60 s. La surveillance thermique du variateur reste active.

#### 14-27 Action At Inverter Fault

|**Valeur par défaut :**|[1] Warning|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner comment le variateur agit en cas de surtension, surcourant, court-circuit ou erreurs de mise à la terre.

<span id="page-148"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]|Trip|Désactiver les filtres de protection et arrêter au 1er défaut.||
|[1]*|Warning|Exécuter les filtres de protection normalement.||

#### 14-28 Production Settings

|**Valeur par défaut :**|[0] No action|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

##### Réservé à l’intervention.

|**Option**<br>**Nom**|
|---|
|[0]*<br>No action|
|[1]<br>Service reset|
|[3]<br>Software reset|

#### 14-29 Service Code

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–0x7FFFFFFF)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

##### Réservé à l’intervention.

## 4.11.4 14-3* Current Limit Ctrl.

Paramètres de configuration du contrôleur de limite de courant, qui est activé lorsque le courant du moteur dépasse les limites de courant prédéfinies (voir le paramètre 4-18 Current Limit). Ces paramètres sont utilisés pour réduire le couple aussi vite que possible sans perdre le contrôle du moteur.

#### 14-30 Current Lim Ctrl, Proportional Gain

|**Valeur par défaut :**|100%|**Type de paramètre :**|Plage (0–500%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le gain proportionnel du contrôleur de limite de courant. Plus la valeur est élevée, plus le contrôleur réagit rapidement. Un réglage trop élevé entraîne une instabilité du contrôleur.

#### 14-31 Current Lim Ctrl, Integration Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.002–2.000 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

<span id="page-149"></span>

Contrôler le temps d’intégration du contrôleur de limite de courant. En lui donnant une valeur plus faible, cela le fait réagir plus vite. Une valeur trop faible entraîne une instabilité du contrôleur.

#### 14-32 Current Lim Ctrl, Filter Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (1.0–100.0 ms)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Régler constante de tps pour filtre passe-bas du contrôleur de limite de courant. Une période plus courte permet au contrôleur de réagir plus vite aux variations de courant.

## 4.11.5 14-4* Energy Optimising

Paramètres d’adaptation du niveau d’optimisation de l’énergie en mode Couple variable (VT) et Optimisation automatique de l’énergie (AEO). L’optimisation automatique de l’énergie est active uniquement si le paramètre 1-03 Torque Characteristics est réglé sur [3] Auto Energy Optim.

#### 14-40 VT Level

|**Valeur par défaut :**|90%|**Type de paramètre :**|Plage (40–90%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Saisir le niveau de magnétisation du moteur à faible vitesse. Les valeurs faibles réduisent les pertes d’énergie dans le moteur, mais également la capacité de charge.

#### 14-41 AEO Minimum Magnetization

|**Valeur par défaut :**|40%|**Type de paramètre :**|Plage (10–100%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la magnétisation minimale autorisée pour l’AEO. Les valeurs faibles réduisent les pertes d’énergie dans le moteur, mais également la résistance aux changements soudains de charge.

## 4.11.6 14-5* Environment

Ces paramètres contribuent au fonctionnement du variateur dans des conditions environnementales spéciales.

#### 14-50 RFI Filter

|**Valeur par défaut :**|[1] On|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Ce paramètre est uniquement valide pour les coffrets de taille H6–H10 et I6–I8 du variateur.

<span id="page-150"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Off|Sélectionner[0] Offuniquement lorsque le variateur est alimenté|
|||par une source réseau isolée (réseau IT). Dans ce mode, les|
|||condensateurs internes du filtre RFI entre le châssis et le circuit du|
|||filtre RFI sont coupés pour réduire les courants à effet de masse.|
|[1]*|On|Sélectionner[1] Onpour s’assurer que le variateur est conforme|
|||aux normes CEM.|

#### 14-51 DC-Link Voltage Compensation

|**Valeur par défaut :**|[1] On|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Activer la compensation du bus CC pour réduire les ondulations dans la tension du bus CC (recommandé pour la plupart des applications).

|**Option**|**Nom**|
|---|---|
|[0]|Off|
|[1]*|On|

|**14-52 Fan Control**||||
|---|---|---|---|
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Option|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Ce paramètre permet de sélectionner le mode d’exploitation de la commande du ventilateur. Le bruit acoustique du variateur est différent lors d’un fonctionnement à charge lourde (haute température du radiateur) et à charge légère ou en mode veille.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Auto|Le ventilateur fonctionne à pleine vitesse pendant une courte<br>durée, puis règle automatiquement la vitesse en fonction de la<br>charge et de la température ambiante. Le ventilateur fonctionne<br>également à la vitesse minimum même si la référence est de 0 Hz<br>en raison de la chaleur générée par l’IGBT. Le ventilateur s’arrête<br>si la fonction de mode veille est activée. Il s’agit du réglage par<br>défaut pour tous les variateurs, sauf les coffrets de taille H1.|
|[4]|Auto Low Temp Env.|Le variateur fonctionne dans des environnements à basse<br>température sans déclencher l’avertissement de basse<br>température. Le ventilateur ne démarre pas à pleine charge.<br>Uniquement valable pour les coffrets de taille H6–H10 et I6–I8.|
|[5]|Constant-on mode|Pour tester le ventilateur sur site ou si le ventilateur doit<br>fonctionner constamment à une vitesse de 100 %. Uniquement<br>valable pour les coffrets de taille H1–H5 et I2–I4.|

<span id="page-151"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[6]|Mode arrêt constant|Si le refroidissement par convection est suffisant ou si le variateur<br>est monté sur un panneau de démonstration, d’exhibition, etc.<br>Le variateur s’arrête en cas de surtempérature du radiateur si sa<br>charge est supérieure à la charge autorisée par le refroidissement<br>par convection. Uniquement valable pour les coffrets de taille H1–<br>H5 et I2–I4.|
|[7]|On-when-Inverter-is-on-else-off Mode|Le ventilateur fonctionne à vitesse maximum en mode Hand on<br>ou si la référence est supérieure à 0 Hz. Le ventilateur s’arrête si<br>le mode veille est actif. Il s’agit du réglage par défaut pour les<br>coffrets de taille H1 uniquement, mais il peut également être<br>sélectionné pour les coffrets de taille H2–H5 et I2–I4.|

|**14-53 Fan Monitor**||||
|---|---|---|---|
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Option|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner comment le variateur doit réagir en cas de défaut du ventilateur. Ce paramètre est uniquement valide pour les coffrets de taille H6–H10 et I6–I8 du variateur.

![](../_img/p0151-04.png){width=366px}

|**Option**|**Nom**|
|---|---|
|[0]|Disabled|
|[1]|Warning|
|[2]|Trip|

![](../_img/p0151-06.png){width=364px}

#### 14-55 Output Filter

|**Valeur par défaut :**|[0] No Filter|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Sélectionner le type de filtre de sortie connecté. Ce paramètre est uniquement valide pour les coffrets de taille H6–H10 et I6–I8 du variateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|No Filter|Aucun filtre sélectionné.|
|[1]|Sine-wave filter|Compatibilité avec les versions antérieures uniquement.|
|[3]|Sine-wave filter with Feedback|Filtre sinus avec retour sélectionné.|
|[4]|dv/dt|Filtre dv/dt sélectionné.|

## 4.11.7 14-6* Auto Derate

Groupe de paramètres pour configurer le déclassement automatique en fonction de la fréquence de sortie du variateur.

<span id="page-152"></span>

#### 14-61 Function at Inverter Overload

|**Valeur par défaut :**|[0] Trip|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Si le variateur émet un avertissement de surcharge d’onduleur, choisir entre continuer et probablement arrêter le variateur ou déclasser le courant de sortie.

|**Option**|**Nom**|
|---|---|
|[0]*|Trip|
|[1]|Derate|

#### 14-63 Min Switch Frequency

|**Valeur par défaut :**|[2] 2.0 kHz|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

![](../_img/p0152-07.png){width=366px}

Régler la fréq. de commutat° min. permise par l’applicat°.

|**Option**|**Nom**|
|---|---|
|[2]*|2.0 kHz|
|[3]|3.0 kHz|
|[4]|4.0 kHz|
|[5]|5.0 kHz|
|[6]|6.0 kHz|
|[7]|8.0 kHz|
|[8]|10.0 kHz|
|[9]|12.0 kHz|
|[10]|16.0 kHz|

![](../_img/p0152-10.png){width=364px}

#### 14-64 Dead Time Compensation Zero Current Level

|**Valeur par défaut :**|[0] Disabled|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Si un câble moteur long est utilisé, régler le paramètre sur [1] Enabled pour minimiser l’ondulation du couple moteur.

|**Option**|**Nom**|
|---|---|
|[0]*|Disabled|
|[1]|Enabled|

<span id="page-153"></span>

#### 14-65 Speed Derate Dead Time Compensation

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (20–1000 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|False|

Le niveau de compensation du temps mort est réduit linéairement du niveau maximal de la fréquence de sortie, défini au paramètre 14-07 Dead Time Compensation Level au niveau minimal de la fréquence de sortie, défini dans ce paramètre.

## 4.11.8 14-9* Fault Settings

Le groupe de paramètres pour les réglages personnalisés des pannes.

#### 14-90 Fault Level

|**Valeur par défaut :**|[3] Trip lock|**Type de paramètre :**|Option, tableau [32]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|False|

Utiliser ce paramètre pour personnaliser les niveaux de panne. Seul l’indice 7, signe de pannes de surcourant, est pris en charge.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]*|Trip lock|L’alarme est réglée sur le niveau d’alarme verrouillée.|
|[4]|Trip w. delayed reset|L’alarme est configurée en alarme d’arrêt, pouvant être réinitialisée<br>après une temporisation. Par exemple, si une alarme de<br>surcourant est définie sur cette option, elle peut être réinitialisée<br>3 minutes après le signalement de l’alarme.|
|[5]|Fly start|Le variateur essaie de rattraper un moteur qui tourne à vide lors<br>du démarrage. Si cette option est sélectionnée, leparamètre 1-73<br>Flying Startest réglé sur[1] Enabled.|
