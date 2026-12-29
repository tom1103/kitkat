# Manuel d'utilisation

```{admonition} Document d'origine
:class: note

- **Gamme** : FC-101
- **Type** : Manuel
- **Langue** : Français
- **Pages** : 4
- **PDF officiel Danfoss** : <https://assets.danfoss.com/documents/latest/611864/document.pdf>
```

## Manuel d'utilisation

<span id="page-1"></span>

## *130R1506*

![](_img/p0001-03.png){width=504px}

AQ556841237153fr-010101Manuel d’utilisation

## VLT® HVAC Basic Drive FC 101

### 1 Présentation

Ce manuel d’utilisation contient les informations nécessaires à l’installation et à la mise en service du variateur par du personnel qualifié. Lire et suivre les consignes pour utiliser le variateur en toute sécurité et de manière professionnelle.

Ne pas jeter d’équipement contenant des composants électriques avec les ordures ménagères. Un tel équipement doit être collecté séparément conformément à la législation locale en vigueur.

### 2 Sécurité

Faire particulièrement attention aux consignes de sécurité et aux avertissements d’ordre général afin d’éviter tout risque de décès, de blessures graves et de dégâts matériels.

**AVERTISSEMENT**

##### HAUTE TENSION

Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation réseau CA, à l’alimentation CC ou à la répartition de la charge.

 Pour éviter tout choc électrique, le variateur IP20 doit être installé dans une armoire ou avec un kit de conversion IP21. **DÉMARRAGE IMPRÉVU**

Le moteur peut démarrer à tout moment à partir du panneau de commande, des entrées E/S, du bus de terrain ou du VLT® Motion Control Tool MCT 10, lorsque le variateur est relié à l’alimentation de réseau CA, à l’alimentation CC ou aux bornes de répartition de charge.

##### COURANT DE FUITE

Les courants de fuite du variateur dépassent 3,5 mA. S’assurer que la taille minimale du conducteur de terre est conforme aux réglementations de sécurité locales relatives aux équipements à courant de contact élevé. **TEMPS DE DÉCHARGE**

|Le variateur contient des condensat<br>alimenté. Une haute tension peut êt<br>Arrêter le moteur, couper le réseau<br>compris les batteries de secours, le<br>Attendre que les condensateurs so<br>entretien ou à une réparation.<br>Le temps d’attente minimal est spé<br>signalétique située sur le dessus du|eurs de bus CC qui peuvent rester charg<br>re présente même lorsque les voyants d<br>CA et les moteurs à aimant permanent.<br>s alimentations UPS et les connexions d<br>ient complètement déchargés et le vérif<br>cifié dans le_tableau Temps de décharge_ <br>variateur.|és même lorsque le variateur n’est pas<br>’avertissement sont éteints.<br>Supprimer les alimentations du bus CC, y<br>u bus CC à d’autres variateurs.<br>ier par une mesure avant de procéder à un<br>et est également indiqué sur la plaque|
|---|---|---|
|**Tableau 1: Temps de décharge**<br>|||
|**Tension [V]**|**Plage de puissance [kW (ch)]**|**Temps d’attente minimum (minutes)**|
|3x200|0,25–3,7 (0,33–5)|4|
|3x200|5,5–45 (7–60)|15|
|3x400|0,37–7,5 (0,5–10)|4|
|3x400|11–90 (15–125)|15|
|3x600|2,2–7,5 (3–10)|4|
|3x600|11–90 (15–125)|15|

####REMARQUE

##### TRIANGLE MIS À LA TERRE OU RÉSEAU IT

Le variateur n’est pas conçu pour fonctionner sur un réseau triangle mis à la terre ou réseau IT.

### 3 Installation

####REMARQUE

 Pour les variateurs de tailles de coffret H1-H5 et I2-I4, les bornes +CC et -CC sont protégées par un insert de borne de répartition de la charge installé en usine qui ne doit PAS être retiré.

 Les bornes CC ne sont pas prises en charge dans les variateurs de tailles de coffret H6-H10 et I6-I8.

1. Vérifier que les éléments fournis et les informations figurant sur l’étiquette du produit correspondent bien à la commande, et identifier la taille du coffret. Voir la _Figure Étiquette du produit_ à la section _Illustrations_ .

2. Monter le variateur sur ou contre une surface de montage solide et non combustible, comme du béton ou du métal. Les dimensions de montage sont indiquées à la _Figure Encombrement_ dans la section _Illustrations_ .

3. Installer les câbles de puissance. Voir la _Figure Installation des câbles de terre, d’alimentation réseau et moteur_ à la section _Illustrations_ .

a. Raccorder les câbles de terre à la borne de terre.

- b. Raccorder les câbles moteur aux bornes U, V et W et serrer les vis aux couples décrits dans le manuel de configuration.

- c. Raccorder les câbles d’alimentation réseau aux bornes L1, L2 et L3, et serrer les vis aux couples décrits dans le manuel de configuration.

4. Retirer la protection borniers pour accéder aux bornes de commande. Voir la _Figure Bornes de commande_ à la section _Illustrations_ .

5. Connecter démarrage (borne 18), entre les bornes 12 et 27 et une référence analogique (bornes 53 ou 54 et 55). Le mode d’entrée digitale des bornes 18, 19 et 27 est réglé au paramètre 5-00 Digital Input Mode ([0] PNP est la valeur par défaut). Le mode d’entrée digitale 29 est réglé au paramètre 5-03 Digital Input 29 Mode ([0] PNP est la valeur par défaut).

### 4 Programmation

#### 4.1 Panneau de commande local (LCP)

Le variateur peut être programmé à partir du LCP ou d’un PC via le port RS-485 COM en installant le VLT® Motion Control Tool MCT 10. Le LCP est divisé en quatre sections fonctionnelles :

l A. Affichage l B. Touche Menu l C. Touches de navigation et voyants

l D. Touches d’exploitation et voyants

![](_img/p0001-39.png){width=467px}

**Illustration 1: Panneau de commande local (LCP 32)**

###### A. Affichage

L’écran graphique LCD est éclairé par un rétroéclairage blanc lumineux et peut afficher soit trois lignes pleines (en mode programmation), soit deux lignes pleines et deux lignes et demie (en mode état). Les tableaux suivants indiquent les informations pouvant s’afficher à l’écran.

**Tableau 2: Légende de la section A**

- **Numéro Description** 1 Numéro et nom du paramètre. 2 Valeur de paramètre. 3 Le numéro de process montre le process actif et le process modifié (uniquement dans le menu Status). Le chiffre hors des parenthèses correspond au process actif et le chiffre entre parenthèses correspond au process modifié. Par exemple, 1(2) signifie 1 pour le process actif et 2 pour le process modifié.

- 4 Le sens du moteur est indiqué par une petite flèche pointant dans le sens horaire ou antihoraire. 5 Le triangle indique si le LCP est dans Status, Quick Menu ou Main Menu.

###### B. Touche Menu

**Tableau 3: Légende de la section B Numéro Description** 6 La touche [ _Menu_ ] alterne entre Status, Quick Menu ou Main Menu.

**C. Touches de navigation et voyants Tableau 4: Légende de la section C Numéro Description** 7 Com. (voyantjaune) : clignote pendant la communication du bus.

- 8 On (voyant vert) : affiche l’état de la mise sous tension. 9 Warn. (voyantjaune) : indique un avertissement. 10 Alarm (voyant rouge) : indique une alarme. 11 [ _Back_ ] : Renvoie à l’étape ou au niveau précédent de la structure de navigation. 12 Touche fléchée vers le haut, touche fléchée vers le bas et touche fléchée droite : pour se déplacer entre les groupes de paramètres ou paramètres et au sein des paramètres. Elles peuvent aussi être utilisées pour régler la référence locale.

- 13 [ _OK_ ] :pour sélectionner unparamètre etpour accepter les changements des réglages desparamètres.

###### D. Touches d’exploitation et voyants

**Tableau 5: Légende de la section D**

**Numéro Description**

14 [ _Hand On_ ] : démarre le moteur et permet de commander le variateur via le LCP.

####REMARQUE

   - [2] Coast inverse constitue l’option par défaut pour le paramètre 5-12 Terminal 27 Digital Input. S’il n’y a pas une tension de 24 V sur la borne 27, [ _Hand On_ ] ne fait pas démarrer le moteur. Connecter la borne 12 à la borne 27.

- 15 [ _Off/Reset_ ] : arrête le compresseur. En mode alarme, l’alarme est réinitialisée. 16 [ _Auto On_ ] : Le variateurpeut être commandé via les bornes de commande ou via la communication série.

#### 4.2 Adaptation automatique au moteur (AMA)

Grâce à l’exécution d’une AMA en mode VVC+, le variateur construit un modèle mathématique du moteur afin d’optimiser la compatibilité entre le variateur et le moteur et d’améliorer ainsi la performance de contrôle du moteur.

1. Régler les données du moteur conformément à la plaque signalétique du moteur.

2. Si nécessaire, définir la longueur du câble moteur dans le paramètre 1-42 Motor Cable Length.

3. Sélectionner [1] Enable Complete AMA ou [2] Enable Reduced AMA dans le paramètre 1-29 Automatic Motor Adaption (AMA), et appuyer sur[ _Hand On_ ] pour activer la fonction AMA. Après le parcours normal, l’écran affiche : Appuyer sur [ _OK_ ] pour terminer l’AMA.

4. Appuyer sur [ _OK_ ], le variateur est alors prêt à fonctionner.

### 5 Dépannage

|**Tableau 6:**<br>|**Liste des cod**<br>|**es d’alarme/avertis**<br>|**sement**<br>||||
|---|---|---|---|---|---|---|
|**N° défaut**|**Numéro**<br>**de bit**<br>**d’avertissem**<br>**ent/alarme**|**Texte de défaut**|**Avertisse**<br>**ment**|**Alarme**|**Alarme**<br>**verrouill**<br>**ée**|**Cause du problème**|
|2|16|Erreur absence de<br>signal|X|X|–|Le signal sur la borne 53 ou 54 est deux fois<br>moins important que la valeur définie au pa-<br>ramètre6-10 Terminal 53 Low Voltage, au|

|**Tableau 6: Liste des codes d’alarme/avertissement**|||||||
|---|---|---|---|---|---|---|
|**N° défaut Numéro**|**de bit**<br>**d’avertissem**<br>**ent/alarme**|**Texte de défaut**|**Avertisse**<br>**ment**|**Alarme**|**Alarme**<br>**verrouill**<br>**ée**|**Cause du problème**<br>paramètre 6-12 Terminal 53 Low Current , au<br>paramètre 6-20 Terminal 54 Low Voltage , ou au<br>paramètre 6-22 Terminal 54 Low Current . Voir<br>aussi le groupe de paramètres 6-0* Analog I/O<br>Mode .|
|3|15/72|Pas de moteur|X|X|–|Aucun moteur n’est connecté à la sortie du varia-<br>teur.|
|4|14|Absence phase<br>réseau|X|X|X|Absence de l’une des phases réseau ou fluctua-<br>tions trop importantes de la tension. Vérifier la<br>tension d’alimentation. Voir le paramètre 14-12<br>Function at Mains Imbalance .|
|7|11|Surtension CC|X|X|–|La tension du bus CC dépasse la limite.|
|8|10|Sous tension CC|X|X|–|La tension du bus CC chute en dessous de la li-<br>mite d’avertissement de tension basse.|
|9|9|Surcharge ondu-<br>leur.|X|X|–|Durée trop longue de charge supérieure à 100 %.|
|10|8|Surcharge ETR<br>Moteur|X|X|–|le moteur est trop chaud en raison d’une charge<br>de plus de 100 % trop longue. Voir le paramètre<br>1-90 Motor Thermal Protection .|
|11|7|Surcharge Th mo-<br>teur|X|X|–|La thermistance ou la liaison de la thermistance<br>est interrompue. Voir le paramètre 1-90 Motor<br>Thermal Protection .|
|13|5|Surcourant|X|X|X|La limite de courant de pointe de l’onduleur est<br>dépassée.|
|14|2|Défaut terre|X|X|X|Présence de fuite à la terre d’une phase de sortie.|
|16|12|Court-circuit|–|X|X|Court-circuit dans le moteur ou aux bornes du<br>moteur.|
|17|4|Temporisation<br>Mot de Contrôle|X|X|–|Aucune communication avec le variateur. Voir le<br>groupe de paramètres 8-0* General Settings .|
|18|42|Échec au démar-<br>rage|–|X|–|Vitesse programmée pas atteinte dans le temps<br>spécifié. Cause possible : rotor bloqué. Régler le<br>paramètre 1-78 Compressor Start Max Speed [Hz]<br>et le paramètre 1-79 Compressor Start Max Time<br>to Trip pour ajuster la vitesse et le temps atten-<br>dus.|
|24|50|Défaut ventila-<br>teur|X|X|–|Le ventilateur de refroidissement du radiateur ne<br>fonctionne pas.|
|30|19|Manque phase U|–|X|X|Phase moteur U absente. Vérifier la phase. Voir le<br>paramètre 4-58 Missing Motor Phase Function .|
|31|20|Manque phase V|–|X|X|Phase moteur V absente. Vérifier la phase. Voir le<br>paramètre 4-58 Missing Motor Phase Function .|
|32|21|Manque phase W –||X|X|Phase moteur W absente. Vérifier la phase. Voir le<br>paramètre 4-58 Missing Motor Phase Function .|
|36|24|Panne secteur|X|X|–|Cet avertissement/alarme n’est actif que si la ten-<br>sion d’alimentation du variateur est perdue et si<br>le paramètre 14-10 Mains Failure n’est pas réglé<br>sur [0] No Function .|
|38|17|Défaut interne|–|X|X|Contacter le fournisseur local.|
|44|48|Défaut terre|–|X|X||

Présence fuite à la masse d’une phase de sortie, à l’aide de la valeur du paramètre 15-31 InternalFaultReason si possible. Tension de commande basse. Contacter le fournisseur local. L’alimentation 24 V CC est peut-être en surcharge. Contacter le fournisseur local.

|||DESAT|||||
|---|---|---|---|---|---|---|
|46|33|Gate drive Vol-<br>tage Fault|–|X|X||
|47|23|Alimentation 24<br>V basse|X|X|X||
|50|–|Défaut calibration<br>AMA|–|X|–||
|51|15|AMA U nom /I nom|–|X|–|La configuration de la tension, du courant et de<br>la puissance du moteur est fausse. Vérifier les ré-<br>glages.|
|52|–|AMA I nom bas|–|X|–|Le courant du moteur est trop bas. Vérifier les ré-<br>glages.|
|53|–|AMA moteur trop<br>gros|–|X|–|Le moteur est trop gros pour réaliser l’AMA.|
|54|–|AMA moteur trop<br>petit|–|X|–|Le moteur utilisé est trop petit pour réaliser<br>l’AMA.|
|55|–|AMA données<br>hors plage|–|X|–|Les valeurs des paramètres détectés pour le mo-<br>teur sont hors de la plage admissible.|
|56|–|AMA interrompue –||X|–|L’AMA a été interrompue par l’utilisateur.|
|57|–|AMA temps dé-<br>passé|–|X|–|Essayer de recommencer plusieurs fois l’AMA<br>jusqu’à ce qu’elle s’exécute.|
|58|–|AMA défaut in-<br>terne|–|X|–|Contacter le fournisseur local.|
|59|25/57|Limite de courant X||X|–|Le courant est supérieur à la valeur du paramètre<br>4-18 Current Limit .|
|60|44|Verrouillage ex-<br>terne|–|X|–|Fonction de verrouillage externe activée. Pour<br>reprendre un fonctionnement normal, appli-<br>quer 24 V CC à la borne programmée pour le ver-<br>rouillage externe et réinitialiser le variateur (via la<br>communication série, les E/S digitales ou en ap-<br>puyant sur la touche [ Reset ] du LCP).|
|69|1|Puissance Tempé-<br>rature carte|X|X|X|Le capteur de température de la carte de puis-<br>sance dépasse la limite inférieure ou supérieure.|
|70|36|Configuration FC<br>illégale|–|X|X|La carte de commande et la carte de puissance<br>sont incompatibles.|
|79|–|Configuration PS<br>illégale|X|X|–|Erreur interne. Contacter le fournisseur local.|
|80|29|Variateur réinitia-<br>lisé|–|X|–|Tous les réglages des paramètres sont initialisés<br>aux réglages par défaut.|
|87|47|Freinage CC auto|X|–|–|Le variateur freine par injection de CC.|

<span id="page-2"></span>

|**Tableau 6:**|**Liste des codes d’alarme/avertissement - (**|||**suite)**|||
|---|---|---|---|---|---|---|
|**N° défaut**|**Numéro**<br>**de bit**<br>**d’avertissem**<br>**ent/alarme**|**Texte de défaut**|**Avertisse**<br>**ment**|**Alarme**|**Alarme**<br>**verrouill**<br>**ée**|**Cause du problème**|
|92|37|Absence de débit|X|X|–|Un état d’absence de débit a été détecté dans le<br>système. Le paramètre22-23 No-Flow Function<br>est réglé sur alarme.|
|93|38|Pompe à sec|X|X|–|Un état de pompe à sec a été détecté dans le sys-<br>tème. Le paramètre22-26 Dry Pump Functionest<br>réglé sur alarme.|
|94|39|Fin de courbe|X|X|–|Une condition de fin de courbe a été détectée<br>dans le système. Le paramètre22-50 End of Curve<br>Functionest réglé sur alarme.|
|95|40|Courroie cassée|X|X|–|Le couple est inférieur au niveau de couple défini<br>pour une absence de charge indiquant une cour-<br>roie cassée. Voir le groupe de paramètres22-6*<br>Broken Belt Detection.|
|99|54|Rotor bloqué|–|X|–|Le rotor est verrouillé.|
|101|47|Information Dé-<br>bit/pression man-<br>quante|–|X|–|Tableau de pompe sans capteur absent ou er-<br>roné. Télécharger de nouveau le tableau de<br>pompe sans capteur.|
|126|–|Moteur tourne|–|X|–|Haute tension FCEM. Arrêter le rotor du moteur<br>PM.|
|127|61|FCEM trop élevée|X|–|–|Cet avertissement s’applique uniquement aux<br>moteurs PM. Lorsque la FCEM est supérieure à<br>90 % x Uinvmax(seuil de surtension) et ne revient<br>pas à un niveau normal au bout de 5 s, cet aver-<br>tissement apparaît. L’avertissement reste jusqu’à<br>ce que la FCEM revienne à un niveau normal.|
|159|36|Défaut clapet|X|–|–|Lorsque le variateur n’est pas en marche, un cla-<br>pet anti-retour cassé entraîne le fonctionnement<br>du moteur en sens inverse. Le paramètre22-04<br>Check Valve Monitorest réglé sur avertissement.|
|200|–|Mode incendie|X|–|–|Le mode incendie a été activé.|
|202|–|Limite mode in-<br>cendie dépassée|X|–|–|Le mode incendie a supprimé une ou plusieurs<br>alarmes annulant lagarantie.|
|203|42|Multi-moteurs<br>sous-charge|X|–|–|Moteur manquant dans un système multi-mo-<br>teurs, voir le groupe de paramètres24-9* Multi-<br>Motor Funct.|
|204|43|Multi-moteurs<br>surcharge|X|–|–|Rotor bloqué dans un système multi-moteurs,<br>voir le groupe de paramètres24-9* Multi-Motor<br>Funct.|
|250|35|Nouvelle pièce<br>détachée|–|X|X|Échange de l’alimentation ou du mode de com-<br>mutation. Contacter le fournisseur local.|
|251|34|Nouveau code<br>type|–|X|X|Le variateur a un nouveau code de type. Contac-<br>ter le fournisseur local.|

|6 Spécifications<br>**Tableau 7: Alimentation réseau 3 x 200 Y/**<br>|**115-240**<br>|**Y/139**<br>|**V CA, 0,2**<br>|**5-7,5 k**<br>|**W (0,33-10,0**<br>|**ch), coffre**<br>|**ts de ta**<br>|**ille H**|**1-H4**<br>|
|---|---|---|---|---|---|---|---|---|---|
|**Variateur**|**PK25**|**PK37**|**PK75**|**P1K5**|**P2K2**|**P3K7**|**P5K5**||**P7K5**|
|Sortie d’arbre typique [kW]|0,25|0,37|0,75|1,5|2,2|3,7|5,5||7,5|
|Sortie d’arbre typique [ch]|0,33|0,5|1,0|2,0|3,0|5,0|7,5||10,0|
|Protection nominale IP20/type ouvert|H1|H1|H1|H1|H2|H3|H4||H4|
|Taille max. du câble aux bornes (réseau,<br>moteur) [m<sup>2</sup>(AWG)]|4 (10)|4 (10)|<br>4 (10)|4 (10)|4 (10)|4 (10)|16 (6)||16 (6)|
|**Courant de sortie - température ambiante de 40**||**°C (104**|**°F)**|||||||
|Continu (3 x 200-240 V) [A]|1,5|2,2|4,2|6,8|9,6|15,2|22||28|
|Intermittent (3 x 200-240 V) [A]|1,7|2,4|4,6|7,5|10,6|16,7|24,2||30,8|
|**Courant d’entrée maximum**||||||||||
|Continu (3 x 200 Y/115–240 Y/139 V) [A]|1,1|1,6|2,8|5,6|8.6/7.2|14,1/12|21/18||28,3/24|
|Intermittent (3x200 Y/115–240 Y/139 V)<br>[A]|1,2|1,8|3,1|6,2|9.5/7.9|15.5/13.2|23.1/|19.8|31.1/26.4|
|Poids, protection nominale IP20 [kg (lb)]|2,0|2,0|2,0|2,1|3,4 (7,5)|4,5 (9,9)|7,9 (1|7,4)|7,9 (17,4)|
||(4,4)|(4,4)|(4,4)|(4,6)||||||
|**Courant de sortie - température ambiante de 50**||**°C (122**|**°F)**|||||||
|Continu (3 x 200-240 V) [A]|1,5|1,9|3,5|6,8|9,6|13|19,8||23|
|Intermittent (3 x 200-240 V) [A]|1,7|2,1|3,9|7,5|10,6|14,3|21,8||25,3|
|**Tableau 8: Alimentation réseau 3 x 200 Y/**|**115-240**|**Y/139**|**V CA, 11,**|**0-45,0**|**kW (15,0-60**|**,0 ch), coffrets de taille**|||**H5-H8**|
|**Variateur**|**P11K**||**P15K**|**P18K**|**P22K**|**P30K**|**P37K**||**P45K**|
|Sortie d’arbre typique [kW]|11||15|18,5|22|30|37||45|
|Sortie d’arbre typique [ch]|15||20|25|30|40|50||60|
|Protection nominale IP20/type ouvert|H5||H6|H6|H7|H7|H8||H8|
|Taille max. du câble aux bornes (réseau m|o-<br>16 (6|)<br>|35 (2)|35 (2)|50 (1)|50 (1)|95 (0||120 (4/0)|
|,<br>teur) [m<sup>2</sup>(AWG)]|<br>|<br>||||||||
|<br>Courant de sortie - température ambiante de 40||**°C (104**|**°F)**|||||||
|Continu (3 x 200-240 V) [A]|42||59,4|74,8|88|115|143||170|
|Intermittent (3 x 200-240 V) [A]|46,2||65,3|82,3|96,8|126,5|157,3||187|
|**Courant d’entrée maximum**||||||||||
|Continu (3 x 200 Y/115–240 Y/139 V) [A]|41/3|8,2<br>|52,7|65|76|103,7|127,9||153|
|Intermittent (3x200 Y/115–240 Y/139 V) [A|]<br>45,1/|42<br>|58|71,5|83,7|114,1|140,7||168,3|
|Poids, protection nominale IP20 [kg(lb)]|9,5 (2|0,9)<br>|24,5 (54)|24,5 (5|4)<br>36 (79,4|)<br>36 (79,4)|<br>51 (1|12,4)|51 (112,4)|
|<br>**Courant de sortie - température ambiant**|<br>**e de 50**|<br> <br>**°C (122**|<br>**°F)**||<br>|<br>|<br>|||
|Continu (3 x 200-240 V) [A]|33||41,6|52,4|61,6|80,5|100,1||119|
|Intermittent (3 x 200-240 V) [A]|36,3||45,8|57,6|67,8|88,6|110,1||130,9|
|<br>**Tableau 9: Alimentation réseau 3 x 380Y/**|**220-480**|**Y/277 V**|**CA, 0,37**|**-15,0 kW (0,5-20,0**||**ch), coffret**|**s de taille H1**||**-H4**|
|**Variateur**|**PK37**|**PK75**|**P1K5**|**P2K2**|**P3K0**<br>**P4K**|**0**<br>**P5K5**|**P7K5**|**P11**|**K**<br>**P15K**|
|Sortie d’arbre typique [kW]|0,37|0,75|1,5|2,2|3,0<br>4,0|5,5|7,5|11|15|
|Sortie d’arbre typique [ch]|0,5|1,0|2,0|3,0|4,0<br>5,0|7,5|10|15|20|
|Protection nominale IP20/type ouvert|H1|H1|H1|H2|H2<br>H2|H3|H3|H4|H4|

|**Tableau 9: Alimentation réseau 3**<br>**Variateur**|**x**|**380Y/22**|**0-**<br>**PK**|**48**<br>**37**|**0Y**<br>|**/2**<br>**PK**|**77 V C**<br>**75**|**A, 0,**<br>**P1K5**|**37**<br>|**-15**<br>**P2**|**,0 kW (**<br>**K2**<br>**P3**|**0,5-20,0 ch), coffre**<br>**K0**<br>**P4K0**<br>**P5K5**|**ts de taille**<br>**P7K5**<br>|**H1-**<br>**P11K**|**H4**<br>**P15K**|**Tableau 12: Alimentation réseau 3 x 380–480 V CA, 22–90 kW (30-125 ch), coffrets de taille I6-I8**<br>**Variateur**<br>**P22K**<br>**P30K**<br>**P37K**<br>**P45K**<br>**P55K**|<br>**P7**|**5K**|**P90K**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Taille max. du câble aux bornes (a<br>tion réseau, moteur) [mm<sup>2</sup>(AWG)|lim<br>]|enta-|4|(10|)|4 (|10)|4 (10|)|4 (|10)<br>4 (|10)<br>4 (10)<br>4 (10)|<br>4 (10)<br>|16 (6)|<br>16 (6)|Intermittent (3 x 441-480 V) [A]<br>44<br>57,2<br>71,5<br>88<br>115,5<br>**Ct d’té i**|14|3|176|
|<br>**Courant de sortie - température**<br>Cti 3  380440 V A|<br>ambiante||**de**<br>1|**40**<br>|**°**|**C (**<br>2|**104 °F**<br>|**)**<br>37||5|7|90<br>12|155<br>|3|31|**ouran enre maxmum**<br>Continu (3 x 380-440 V) [A]<br>41,8<br>57<br>70,3<br>84,2<br>102,9<br> <br><br><br><br><br>|14<br>|0,3<br>|165,6<br>|
|onnu ( x - ) []<br>Intermittent (3 x 380-440 V) [A]|||,<br>1,|3||,<br>2,|4|,<br>4,1||,<br>5,8|,<br><br>7,9|,<br><br><br>9,9<br>13,2|,<br><br>17,1<br>|25,3|34|Intermittent (3 x 380-440 V) [A]<br>46<br>62,7<br>77,4<br>92,6<br>113,1<br>Continu (3 x 441-480 V) [A]<br>36<br>49,2<br>60,6<br>72,5<br>88,6|15<br>12|4,3<br>0,9|182,2<br>142,7|
|Continu (3 x 441-480 V) [A]|||1,|1||2,|1|3,4||4,8|6,3|8,2<br>11|14<br>|21|27|Intermittent (3 x 441-480 V) [A]<br>39,6<br>54,1<br>66,7<br>79,8<br>97,5|13|2,9|157|
|Intermittent (3 x 441-480 V) [A]<br>**Courant d’entrée maximum**|||1,|2||2,|3|3,7||5,3|6,9|9,0<br>12,1|15,4<br>|23,1|29,7|<br><br><br><br><br><br>Poids, protection nominale IP54 [kg]<br>(lb)<br>27 (59,5)<br>27 (59,5)<br>27 (59,5)<br>45 (99,2)<br>45 (99,2)|65|(143|,3)<br>65 (143,3)|
|<br>Continu (3 x 380 Y/220-440 Y/254<br>Intermittent (3 x 380 Y/220–440 Y<br>A|V)<br>/2|[A]<br>54 V)|1,<br>1,|2<br>3||2,<br>2,|1<br>3|3,5<br>3,9||4,7<br>5,2|6,3<br><br>6,9|8,3<br>11,2<br><br>9,1<br>12,3|15,1<br><br>16,6<br>|22,1<br>24,3|29,9<br>32,9|**Courant de sortie - température ambiante de 50 °C (122 °F)**<br>Continu (3 x 380-440 V) [A]<br>35,2<br>48,8<br>58,4<br>63<br>74,2<br> <br><br><br><br><br>|10<br>|2,9<br>|123,9<br>|
|[]<br>||||||||||||||||Intermittent (3 x 380-440 V) [A]<br>38,7<br>53,9<br>64,2<br>69,3<br>81,6|11|3,2|136,3|
|Continu (3 x 441 Y/255-480 Y/277<br>Intermittent (3 x 441 Y/255-480 Y<br>|V<br>/27|[A]<br>7 V)|1,<br>1,|0<br>1||1,<br>2,|8<br>0|2,9<br>3,2||3,<br>4,3|5,3<br><br>5,8|6,8<br>9,4<br><br>7,5<br>10,3|12,6<br><br>13,9<br>|18,4<br>20,2|24,7<br>27,2|Continu (3 x 441-480 V) [A]<br>32<br>41,6<br>52<br>56<br>73,5<br>Intermittent (3 x 441-480 V) [A]<br>35,2<br>45,8<br>57,2<br>61,6<br>80,9|91<br>10|0,1|112<br>123,2|
|[A]<br>Poids, protection nominale IP20 [|kg|(lb)]|2,<br>(4|0<br>,4)||2,<br>(4|0<br>,4)|2,1<br>(4,6)||3,3<br>(7,|3)<br>3,3<br>(7,|3)<br>3,4<br>(7,5)<br>4,3<br>(9,5)|4,5<br>(9,9)<br><br>|7,9<br>(17,4)|7,9<br>(17,4)|**Tableau 13: Alimentation réseau 3 x 525–600 V CA, 18,5–90 kW (25–125 ch), coffrets de taille H**<br>**Variateur**<br>**P18K**<br>**P22K**<br>**P30K**<br>**P37K**<br>**P45K**<br>**P55K**|**6–H8**<br>|**P75K**|**P90K**|
|**Courant de sortie - température**<br>Continu (3 x 380-440 V) [A]|**ambiante**||**de**<br>1,|**50**<br>04|**°**|**C (**<br>1,|**122 °F**<br>93|**)**<br>3,7||4,8|5<br>6,3|8,4<br>10,9|14<br>|20,9|28|Sortie d’arbre typique [kW]<br>18,5<br>22<br>30<br>37<br>45<br>55<br>Sortie d’arbre tiue [ch]<br>25<br>30<br>40<br>50<br>60<br>70||75<br>100|90<br>125|
|<br>Intermittent (3 x 380-440 V) [A]|||1|1||2|1|407||5|69|92<br>12|154<br>|23|308|ypq<br><br><br><br><br><br><br>IP <br>H<br>H<br>H<br>H<br>H<br>H|||H|
|<br>Continu (3 x 441-480 V) [A]<br>|||,<br>1,<br>|0<br>||,<br>1,<br>|8<br>|,<br>3,4<br>||,<br>4,4<br>|,<br><br>5,5<br><br>|,<br><br><br>7,5<br>10<br><br><br>|,<br><br>12,6<br><br><br>|19,1<br>|,<br>24<br>|20/type ouvert<br>6<br>6<br>6<br>7<br>7<br>7<br>Taille max. du câble aux bornes<br> <br>35 (2)<br>35 (2)<br>35 (2)<br>50 (1)<br>50 (1)<br>50 (1)||8<br>95 (0)|8<br> <br>120 (4/0)|
|Intermittent (3 x 441-480 V) [A]|||1,|1||2,|0|3,7||4,8|6,1|8,3<br>11|13,9<br>|21|26,4|(alimentation réseau, moteur)<br><sup>2</sup>||||
|**Tableau 10: Alimentation réseau**<br>|**3x**|**380Y/2**|**20-**<br>|**48**<br>|**0Y**<br>|**/2**<br>|**77 V**<br>|**CA, 1**<br>|**8,5**<br>|**-9**<br>|**0,0 kW (**<br>|**25,0-125,0 ch), cof**<br><br>|**frets de ta**<br><br>|**ille H**<br>|**5-H8**<br>|[mm(AWG)]<br>**Courant de sortie - température ambiante de 40 °C (104 °F)**<br>Continu (3 x 525-550 V) [A]<br>28<br>36<br>43<br>54<br>65<br>87||105|137|
|**Variateur**<br>|||**P**<br>|**18**<br>|||**P22K**<br>|**P**<br>|**30**<br>||**P37K**<br>|**P45K**<br>**P55**<br><br>|**P75**<br>||**P90K**<br>|Intermittent (3 x 525-550 V) [A]<br>30,8<br>39,6<br>47,3<br>59,4<br>71,5<br>95,7||115,5|150,7|
|Sortie d’arbre typique [kW]|||1|8,5|||22|3|0||37|45<br>55|75||90|Continu (3 x 551-600 V) [A]<br>27<br>34<br>41<br>52<br>62<br>83||100|131|
|Sortie d’arbre typique [ch]<br>Protection nominale IP20/type ou|ve|rt|2<br>H|5<br>5|||30<br>H5|4<br>H|0<br>6||50<br>H6|60<br>75<br>H6<br>H7|100<br>H7||125<br>H8|<br><br><br><br><br><br><br>Intermittent (3 x 551-600 V) [A]<br>29,7<br>37,4<br>45,1<br>57,2<br>68,2<br>91,3<br>**’**||110|144,1|
|<br>Taille max. du câble aux bornes (a<br>tion réseau, moteur) [mm<sup>2</sup>(AWG)|<br>lim<br>]|<br>enta-|1|6 (|6)||16 (6)|<br>3|5 (|2)|35 (2)|35 (2)<br>50 (|1)<br>95 (0|)|120<br>(250 MCM)|**Courant dentrée maximum**<br>Continu (3 x 525-550 V) [A]<br>27<br>33,1<br>45,1<br>54,7<br>66,5<br>81,3||109|130,9|
|<br>**Courant de sortie - température**|<br>**a**|**biante**|**de**|**4**|**°**|**(**|**04 °**|**)**||||||||Intermittent (3 x 525-550 V) [A]<br>29,7<br>36,4<br>49,6<br>60,1<br>73,1<br>89,4||119,9|143,9|
|<br>Ci    V A|||<br>|<br>||<br>|<br>2|<br>||||||||Continu (3 x 551-600 V) [A]<br>25,7<br>31,5<br>42,9<br>52<br>63,3<br>77,4||103,8|124,5|
|ontnu (3 x 380-440 ) []<br>|||3<br>||||,5<br>|6<br>|||73<br>|90<br>106<br><br>|147<br>||177<br>|<br><br><br><br><br><br>Intermittent (3 x 551-600 V) [A]<br>283<br>346<br>472<br>572<br>696<br>851||1142|137|
|Intermittent (3 x 380-440 V) [A]|||4|0,7|||46,8|6|7,1||80,3|99<br>116|161||194|<br>,<br>,<br>,<br>,<br>,<br>,<br>Pid tti il IP20/<br>245 54<br>245 54<br>245 54<br>36 793<br>36 793<br>36 79|3<br>|,<br>1 1|24<br>51 1124|
|Continu (3 x 441-480 V) [A]|||3|4|||40|5|2||65|80<br>105|130||160|os, proecon nomnae<br>te ouvert [k(lb)]<br>, ()<br>, ()<br>, ()<br>(,)<br>(,)<br>(|,)<br>|(|,)<br>(,)|
|Intermittent (3 x 441-480 V) [A]|||3|7,4|||44|5|7,2||71,5|88<br>115|143||176|ypg <br>**°  °**||||
|**Courant d’entrée maximum**||||||||||||||||**Courant de sortie - température ambiante de 50 C (122 F)**<br> <br><br><br><br><br><br>||||
|Continu (3 x 380 Y/220-440 Y/254|V|[A]|3|52|||415|5|7||70|84<br>103|140||166|Continu (3 x 525-550 V) [A]<br>19,6<br>25,2<br>30,1<br>37,8<br>45,5<br>60,9||73,5|95,9|
|<br>Intermittent (3 x 380 Y/220–440 Y<br>A|<br>/2|<br>54 V)|3|,<br>8,7|||,<br>45,7|6|2,7||77|92,4<br>113|154||182|Intermittent (3 x 525-550 V) [A]<br>21,6<br>27,7<br>33,1<br>41,6<br>50<br>67<br>Continu (3 x 551-600 V) [A]<br>18,9<br>23,8<br>28,7<br>36,4<br>43,3<br>58,1||80,9<br>70|105,5<br>91,7|
|[]<br>||||||||||||||||Intermittent (3 x 551-600 V) [A]<br>208<br>262<br>316<br>40<br>477<br>639||77|1009|
|Continu (3 x 441 Y/255-480 Y/277|V|[A]|2|9,3|||34,6|4|9,2||60,6|72,5<br>88,6|120,||142,7|<br>,<br>,<br>,<br><br>,<br>,|||,|
|Intermittent (3 x 441 Y/255-480 Y|/27|7 V) [A]|3|2,2|||38,1|5|4,1||66,7|79,8<br>97,5|132,|9|157|**Tableau 14: Alimentation réseau 3 x 525–600 V CA, 2,2–15 kW (3,0–20 ch), coffrets de taille H9–**|**H10**|||
|Poids, protection nominale IP20 [|kg|(lb)]|9,|5|||9,5|2|4,5||24,5 (|54)<br>24,5 (54)<br>36 (|79,4)<br>36 (7|9,4)|51 (112,4)|**Variateur**<br>**P2K2**<br>**P3K0**<br>**P3K7**<br>**P5K5**<br>**P7K5**|**P1**|**1K**|**P15K**|
|**Courant de sortie - température**<br>Continu (3 x 380-440 V) [A]|**ambiante**||(2<br>**de**<br>3|0,<br>**50**<br>41|9)<br>**°**<br>|**C (**<br>|(20,9)<br>**122 °F**<br>38|(5<br>**)**<br>4|4)<br>88||584|72<br>742|102|9|1239|Sortie d’arbre typique [kW]<br>2,2<br>3,0<br>3,7<br>5,5<br>7,5<br>Sortie d’arbre typique [ch]<br>3,0<br>4,0<br>5,0<br>7,5<br>10<br> <br><br><br><br><br>|11<br>15<br>||15<br>20<br>|
|<br>Intermittent (3 x 380-440 V) [A]<br>|||3<br>|,<br>7,5<br>|||41,8<br>|5<br>|,<br>3,7<br>||,<br>64,2<br>|,<br>79,2<br>81,6<br><br>|,<br><br>113,<br><br>|2|,<br>136,3<br>|IP20/type ouvert<br>H9<br>H9<br>H9<br>H9<br>H9<br>Taille max. du câble aux bornes (ali-<br> <br>4 (10)<br>4 (10)<br>4 (10)<br>4 (10)<br>4 (10)|H1<br>10|0<br>(8)|H10<br>10 (8)|
|Continu (3 x 441-480 V) [A]<br>Intermittent (3 x 441-480 V) [A]|||3<br>3|1,3<br>4,4|||35<br>38,5|4<br>4|1,6<br>5,8||52<br>57,2|64<br>73,5<br>70,4<br>80,9|91<br><br>100,|1|112<br>123,2|mentation réseau, moteur) [mm<sup>2</sup><br>(AWG)]||||
|**Tbl 11 Alitti é**|**3**|**3804**|**0**|**V**|**A**|**0**|**751**|**5 k**||**1**|**25 h)**|**fft d till**|**2I4**|||**Courant de sortie - température ambiante de 40 °C (104 °F)**||||
|**aeau : menaon rseau**<br><br>|<br>|**–**<br><br>|<br>|<br>|**,**<br>|**,**<br>|**–**<br>|**,**<br>|<br>|**,**<br>|**- c**<br>|**, cores e ae**<br><br>|**-**<br>|||Continu (3 x 525-550 V) [A]<br>4,1<br>5,2<br>6,4<br>9,5<br>11,5|19||23|
|**Variateur**<br><br>Sortie d’arbre typique [kW]<br>|**PK**<br>0,7|**75**<br>**P**<br>5<br>1|**1K**<br>,5|**5**||**P2**<br>2,2|**K2**<br>|**P3K**<br>3,0|**0**||**P4KO**<br>4,0|**P5K5**<br>**P7K5**<br>5,5<br>7,5|**P11K**<br>11|**P15K**<br>15|**P18K**<br>18,5|Intermittent (3 x 525-550 V) [A]<br>4,5<br>5,7<br>7,0<br>10,5<br>12,7<br>Continu (3 x 551-600 V) [A]<br>39<br>49<br>61<br>90<br>11|20<br>18|,9|25,3<br>22|
|Sortie d’arbre typique [ch]<br>|1,0|2|,0|||3,0||4,0|||5,0|7,5<br>10|15|20|25|<br>,<br>,<br>,<br>,<br><br> <br><br><br><br><br>||||
|Protection nominale IP54<br>|I2|I2||||I2||I2|||I2|I3<br>I3|I4|I4|I4|Intermittent (3 x 551-600 V) [A]<br>4,3<br>5,4<br>6,7<br>9,9<br>12,1<br>|19|,8|24,2|
|<br><br>Taille max du câble aux bornes<br>|4 (|0)<br>4|(1|)||4 (|10)|4 (1|0)||4 (10)|4 (10)<br>4 (10)|16 (6)|16 (6|<br>16 (6)|**Courant d’entrée maximum**||||
|.<br>(alimentation réseau, moteur)<br>[mm<sup>2</sup>(AWG)]<br>||<br>||||||||||<br>|||<br>|Continu (3 x 525-550 V) [A]<br>3,7<br>5,1<br>5.9<br>8,7<br>11,9<br>Intermittent (3 x 525-550 V) [A]<br>4,1<br>5,6<br>6,5<br>9,6<br>13,1|16<br>18|,5<br>,2|22,5<br>24,8|
|<br>**Courant de sortie - temérature**|**a**|**biante**|**de**|**40**|**°C**|**(1**|**04 °F**|**)**||||||||Continu (3 x 551-600 V) [A]<br>35<br>48<br>56<br>83<br>114|15|7|214|
|**p**<br>Continu (3 x 380-440 V) [A]<br><br> <br>|<br>2,2<br>|<br><br>3<br><br>|<br>,7<br>||<br><br>|<br>5,3<br>|<br><br>|<br>7,2<br>|||9,0<br>|12<br>15,5<br><br>|23<br>|31<br>|37<br>|<br>,<br>,<br>,<br>,<br>,<br>Intermittent (3 x 551-600 V) [A]<br>3,9<br>5,3<br>6,2<br>9,2<br>12,5<br> <br> <br> <br> <br> <br>|17<br>|,<br>,3<br>|,<br>23,6<br> <br>|
|Intermittent (3 x 380-440 V) [A]<br>|2,4|4|,1|||5,8||7,9|||9,9|13,2<br>17,1|25,3|34|40,7|Poids, protection nominale IP20/<br>  <br>6,6 (14,6)<br>6,6 (14,6)<br>6,6 (14,6)<br>6,6 (14,6)<br>6,6 (14,6)|11|,5 (25|,3)<br>11,5 (25,3)|
|Continu (3 x 441-480 V) [A]<br><br>Intermittent (3 x 441-480 V) [A]<br>|2,1<br>2,3|3<br><br>3|,4<br>,7|||4,8<br>5,3||6,3<br>6,9|||8,2<br>9,0|11<br>14<br>12,1<br>15,4|21<br>23,1|27<br>29,7|34<br>37,4|type ouvert [kg(lb)]<br>**Courant de sortie - température ambiante de 50 °C (122 °F)**||||
|**Courant d’entrée maximum**<br>Ci 3  380440 V A<br>||3|5|||||63|||83|112<br>151|221|299|352|Continu (3 x 525-550 V) [A]<br>2,9<br>3,6<br>4,5<br>6,7<br>8,1<br>Intermittent (3 x 525-550 V) [A]<br>3,2<br>4,0<br>4,9<br>7,4<br>8,9|13<br>14|,3<br>,6|16,1<br>17,7|
|ontnu ( x - ) []<br><br> <br>|,<br>||,<br>|||,<br>||,<br>|||,<br>|,<br>,<br><br>|,<br>|,<br>|,<br>|Continu (3 x 551-600 V) [A]<br>27<br>34<br>43<br>63<br>77|12|6|154|
|Intermittent (3 x 380-440 V) [A]<br><br>Continu (3 x 441-480 V) [A]<br>|2,3<br>1,8|3<br><br>2|,9<br>,9|||5,2<br>3,9||6,9<br>5,3|||9,1<br>6,8|12,3<br>16,6<br>9,4<br>12,6|24,3<br>18,4|32,9<br>24,7|38,7<br>29,3|<br>,<br>,<br>,<br>,<br>,<br>Intermittent (3 x 551-600 V) [A]<br>3,0<br>3,7<br>4,7<br>6,9<br>8,5|13|,<br>,9|,<br>16,9|
|Intermittent (3 x 441-480 V) [A]<br>|2,0|3|,2|||4,3||5,8|||7,5|10,3<br>13,9|20,2|27,2|32,2|7 Conditions ambiantes||||
|Poids, protection nominale IP54<br>|5,3|5|,3|||5,3||5,3|||5,3|7,2<br>7,2|13,8|13,8|13,8|<br>**’ ’**||||
|<br>[kg] (lb)<br><br>|(11|,7)<br><br>(1|1,|7)||(11|,7)|(11,|7)||(11,7)|(15,9)<br><br>(15,9)|(30,4)|(30,4|)<br><br>(30,4)|**Tableau 15: Spécifications relatives à lenvironnement dexploitation**||||
|**Courant de sortie - température**|**ambiante**||**de**|**5**|**°**|**C (**|**22 °F**|**)**||||||||Classe de protection<br>IP20/type ouvert, IP54||||
|<br>Continu (3 x 380-440 V) [A]<br><br> <br>|<br>1,9<br>|<br>3<br>3<br><br>|<br>,7<br>|<br>|<br><br>|<br>4,8<br>|<br>5<br>|<br>6,3<br>|||7,5<br>|10,9<br>14<br><br>|20,9<br>|28<br>|33<br>|Kit de coffret disponible<br>IP21, Type 1<br>Température de fonctionnement<br>H1-H5 et I2-I4 : -20 °C+50 °C (-4 °F+122 °F)||||
|Intermittent (3 x 380-440 V) [A]<br><br> <br>|2,1<br>|4<br><br>|,07<br>|||5,4<br>||6,9<br>|||9,2<br>|12<br>15,4<br><br>|23<br>|30,8<br>|36,3<br>|<br>...   ...<br>° °  ° °||||
|Continu (3 x 441-480 V) [A]<br>|1,8|3|,4|||4,4||5,5|||6,8|10<br>12,6|19,1|24|30|H6–H10 et I6–I8 : -10 C...+50 C (+14 F...+122 F)<br> <br>||||
|Intermittent (3 x 441-480 V) [A]<br><br>|2,0<br>|3<br>|,7<br>|||4,8<br>||6,1<br>|||8,3<br>|11<br>13,9<br>|21<br>|26,4|33|Température durant le stockage/trans-<br>port<br>-30 °C...+65/+70 °C (-22 °F...+149/+158 °F)<br> <br>||||
|**Tableau 12: Alimentation réseau**|**3 x**|**380–4**|**0**|**V**|**A,**|**2**|**–90**|**W (**|**0-**|**12**|**ch), coffrets de taille I6-I**||**8**|||Température ambiante min. en pleine<br><br>0 °C (32 °F)||||
|**Variateur**||**P22K**|||**P**|**30**|**K**|**P3**|**7K**||**P4**|**5K**<br>**P55K**|**P75K**||**P90K**|exploitation||||
|Sortie d’arbre typique [kW]||22|||3|0||37|||45|55|75||90|Humidité relative<br>5-95 % (CEI 60721-3-3 ; classe 3K3 (sans condensation) p<br>|enda|nt le|fonctionne-|
|Sortie d’arbre typique [ch]<br>Protection nominale IP54||30<br>I6|||4<br>I6|0<br>||50<br>I6|||60<br>I7|70<br>I7|100<br>I8||125<br>I8|ment)<br>Altitude<br>Altitude max. au-dessus du niveau de la mer sans décl|asse|ment|: 1 000 m|
|<br>Taille max. du câble aux bornes (a<br>mentation réseau, moteur) [mm<sup>2</sup><br>(AWG)]|li-|35 (2)|||3|5 (|2)|35|(2|)|50|(1)<br>50 (1)|95 (3/0|)|120 (4/0)|(3 281 pi)<br>Altitude max. au-dessus du niveau de la mer avec décl<br>(9 843 pi)|asse|ment|: 3 000 m|
|**Courant de sortie - température**<br>|**ambiante<br>**||**de**|**40**|**°**<br>|**C (**<br>|**104 °F**|**)**<br>||||||||<br>Degré de contamination<br>Environnement agressif (CEI 60721-3-3)<br>ff d ll  dd||l|l|
|Continu (3 x 380-440 V) [A]<br>Intermittent (3 x 380-440 V) [A]||44<br>48,4|||6<br>6|1<br>7,1||73<br>80|,3||90<br>99|106<br>116,6|147<br>161,7||177<br>194,7|Corets e taie H1-H5 (stanar) et H6-H10 (option)<br>Coffrets de taille H6-H10 et I2-I8 non tropicalisés : Clas|ropi<br>se 3C|aisé<br>2|s : Casse 3C3|
|Continu (3 x 441-480 V) [A]||40|||5|2||65|||80|105|130||160|||||

<span id="page-3"></span>

### 8 Compatibilité CEM et longueur du câble moteur

La norme produit CEM pour les variateurs définit 4 catégories (C1, C2, C3 et C4) avec des exigences spécifiques pour les émissions et l’immunité. Le tableau suivant fournit la définition des 4 catégories et la classification équivalente de la norme EN 55011.

|**Tableau 16: Corrélation entre la norme CEI 61800-3 et la norme EN 55011**|||
|---|---|---|
|**Catégorie de la**<br>**norme EN/CEI**<br>**61800-3**|**Définition**|**Classe d’émission équivalente dans la**<br>**norme EN 55011**|
|C1|Variateurs installés dans le 1er environnement (habitat et com-<br>merce) avec une tension d’alimentation inférieure à 1 000 V.|Classe B|
|C2|Variateurs installés dans le 1er environnement (habitat et com-<br>merce) avec une tension d’alimentation inférieure à 1 000 V, qui ne<br>sont ni enfichables ni amovibles et prévus pour être installés et mis<br>en service par un professionnel.|Classe A groupe 1|
|C3|Variateurs installés dans le 2e environnement (industriel) avec une<br>tension d’alimentation inférieure à 1 000 V.|Classe A groupe 2|
|C4|Variateurs installés dans le 2e environnement avec une tension<br>d’alimentation égale ou supérieure à 1 000 V ou un courant nomi-<br>nal égal ou supérieur à 400 A ou prévus pour un usage dans des<br>systèmes complexes.|Aucune limite. Établir un plan CEM.|

Lorsque les normes d’émissions génériques (transmises) sont utilisées, les variateurs doivent être conformes aux limites définies dans le tableau suivant.

**Tableau 17: Corrélation entre la norme d’émission générique et la norme EN 55011 Environnement Norme d’émission générique Classe d’émission équivalente dans la norme EN 55011** Premier environnement Norme EN/CEI 61000-6-3 concernant les émissions Classe B (habitat et commerce) dans les environnements résidentiels, commerciaux et de l’industrie légère. Second environnement Norme EN/CEI 61000-6-4 concernant les émissions Classe A groupe 1 (environnement indusdans les environnements industriels. triel)

Pour plus de détails, consultez le manuel de configuration.

### 9 Fusibles

Les fusibles recommandés dans le tableau suivant conviennent pour une utilisation sur un circuit capable de délivrer 100 000 Arms (symétriques), 240 V ou 480 V en fonction de la tension nominale du variateur. Avec des fusibles adaptés, le courant nominal de court-circuit du variateur (SCCR) s’élève à 100 000 Arms.

|**Tableau 18**|**: Fusibles et disjoncteurs recommandés pour**|||**les types UL**|**508C**||||
|---|---|---|---|---|---|---|---|---|
|**FC 101**||**Disjoncteur**<sup>(1)</sup>||**Fusible**|||||
|||**UL508C**|**Non UL**|**UL508C**||||**Non UL**|
|**Taille du**<br>**coffret**|**Dimension**<br>**nement**<br>**puissance**<br>|**–**|**–**|**Bussmann**|**Bussmann**|**Bussmann**|**Bussmann**|**Taille**<br>**maximale des**<br>**fusibles**|
||**[kW (ch)]**|||**Type RK5**|**Type RK1**|**Type J**|**Type T**|**Type G**|
|SCCR minimal||1/3/5/10 kA|1/3/5/10 kA(2)<sup>(2)</sup>|5 kA<sup>(3)</sup>||||1/3/5/10 kA<sup>(2)</sup>|
|SCCR maximal||100 kA(4)<sup>(4)</sup>|5/100 kA<sup>(5)</sup>|100 kA<sup>(4)</sup>||||5/100 kA<sup>(6)</sup>|
|**3 x 200-24**|**0 V IP20/type**|**ouvert**|||||||
|H1|0,25–1,5<br>(0,33–2,0)|–|–|FRS-R-10|KTN-R-10|JKS-10|JJN-10|10|
|H2|2,2 (3,0)|–|–|FRS-R-15|KTN-R-15|JKS-15|JJN-15|16|
|H3|3,7 (5,0)|–|–|FRS-R-25|KTN-R-25|JKS-25|JJN-25|25|
|H4|5,5-7,5<br>(7,5-10)|–|–|FRS-R-50|KTN-R-50|JKS-50|JJN-50|50|
|H5|11 (15)|–|–|FRS-R-80|KTN-R-80|JKS-80|JJN-80|63|
|H6|15–18,5<br>(20–25)|Cutler-Hammer<br>EGE3100FFG|Moeller<br>NZMB1- A125|FRS-R-100|KTN-R-100|JKS-100|JJN-100|125|
|H7|22–30 (30–<br>40)|Cutler-Hammer<br>JGE3150FFG|Moeller<br>NZMB1- A160|FRS-R-150|KTN-R-150|JKS-150|JJN-150|160|
|H8|37 – 45 (50<br>– 60)|Cutler-Hammer<br>JGE3200FFG|Moeller<br>NZMB1- A200|FRS-R-200|KTN-R-200|JKS-200|JJN-200|200|
|**3 x 380-48**|<br>**0 V IP20/type**|**ouvert**|||||||
|H1|0,37-1,5<br>(0,5-2,0)|–|–|FRS-R-10|KTS-R-10|JKS-10|JJS-10|10|
|H2|2,2–4,0<br>(3,0–5,0)|–|–|FRS-R-15|KTS-R-15|JKS-15|JJS-15|16|
|H3|5,5-7,5<br>(7,5-10)|–|–|FRS-R-25|KTS-R-25|JKS-25|JJS-25|25|
|H4|11-15<br>(15-20)|–|–|FRS-R-50|KTS-R-50|JKS-50|JJS-50|50|
|H5|18,5-22<br>(25-30)|–|–|FRS-R-80|KTS-R-80|JKS-80|JJS-80|63|
|H6|30 (40)<br>37 (50)<br>45 (60)|Cutler-Hammer<br>EGE3125FFG|Moeller<br>NZMB1- A125|FRS-R-125|KTS-R-125|JKS-125|JJS-125|80<br>100<br>125|
|H7|55 (70)<br>75 (100)|Cutler-Hammer<br>JGE3200FFG|Moeller<br>NZMB1- A200|FRS-R-200|KTS-R-200|JKS-200|JJS-200|150<br>200|
|H8|90 (125)|Cutler-Hammer<br>|Moeller<br>|FRS-R-250|KTS-R-250|JKS-250|JJS-250|250|
|||JGE3250FFG|NZMB2- A250||||||
|**3 x 525-60**|**0 V IP20/type**|**ouvert**|||||||
|H9|2,2–7,5<br>(3,0–10)|–|–|FRS-R-20|KTS-R-20|JKS-20|JJS-20|20|
|H10|11-15<br>(15-20)|–|–|FRS-R-30|KTS-R-30|JKS-30|JJS-30|35|
|H6|18,5 – 30<br>(25 – 40)|Cutler-Hammer<br>EGE3080FFG|Cut-<br>ler-Hammer<br>EGE3080FFG|FRS-R-80|KTS-R-80|JKS-80|JJS-80|80|
|H7|37–55 (50–<br>70)|Cutler-Hammer<br>JGE3125FFG|Cut-<br>ler-Hammer<br>JGE3125FFG|FRS-R-125|KTS-R-125|JKS-125|JJS-125|125|

|**Tableau 18**<br>|**: Fusibles et disjoncteurs reco<br>**||**mmandés pour**|**les types UL5**<br>|**08C**||||
|---|---|---|---|---|---|---|---|---|
|**FC 101**||**Disjoncteur**<sup>(1)</sup>||**Fusible**|||||
|||**UL508C**|**Non UL**|**UL508C**||||**Non UL**|
|**Taille du**<br>**coffret**|**Dimension**<br>**nement**<br>**puissance**<br>|**–**|**–**|**Bussmann**|**Bussmann**|**Bussmann**|**Bussmann**|**Taille**<br>**maximale des**<br>**fusibles**|
||**[kW (ch)]**|||**Type RK5**|**Type RK1**|**Type J**|**Type T**|**Type G**|
|H8|75–90<br>(100–125)|Cutler-Hammer<br>JGE3200FAG|Cut-<br>ler-Hammer<br>JGE3200FAG|FRS-R-200|KTS-R-200|JKS-200|JJS-200|200|
|**3 x 380-48**<br>|**0 V IP54**<br>||||||||
|I2|0,75–4,0<br>(1,0–5,0)|–|PKZM0-16|–|–|–|–|16|
|I3|5,5-7,5<br>(7,5-10)|–|PKZM0-25|–|–|–|–|25|
|I4|11–18,5<br>(15–25)|–|PKZM4-63|–|–|–|–|63|
|I6|22–37 (30–<br>50)|–|–|–|–|–|–|125|
|I7|45–55 (60–<br>70)|–|–|–|–|–|–|160|
|I8|75–90<br>(100–125)|–|–|–|–|–|–|200|
|_1) Les variate_|_urs H1-H5 ne pre_|_nnent pas en charge l_|_es disjoncteurs._||||||

- _2) La valeur nominale est de 1 kA pour un courant d’entrée continu maximal allant jusqu’à 16 A, de 3 kA pour un courant d’entrée continu maximal de plus de 16 A à 63 A, de 5 kA pour un courant d’entrée continu maximal de plus de 63 A à 125 A et de 10 kA pour un courant d’entrée continu maximal de plus de 125 A à 315 A._

- _3) La valeur nominale est de 5 kA pour les variateurs H1-H5._

- _4) La valeur nominale est de 100 kA pour les variateurs H6-H10._

- _5) La valeur nominale est de 5 kA pour les variateurs I2-H4 et de 100 kA pour les variateurs H6-H10 et I6-I8._

- _6) La valeur nominale est de 5 kA pour les variateurs H1-H5 et I2-H4, et de 100 kA pour les variateurs H6-H10 et I6-I8._

|**Tableau 19: Dimensions**<br>|**minimales de l’armoire pour les types UL508C**<br>||
|---|---|---|
|**Taille du coffret**|**Dimensions minimales de l’armoire [H x l x P] [mm (po)]**|**Volume minimum de l’armoire**<br>**[L]**|
|H1–H3|500 x 400 x 260 (19,7 x 15,7 x 10,2)|52|
|H4–H6, H10, I2–I4|800 x 400 x 300 (31,5 x 15,7 x 11,8)|96|
|H7–H8|1 200 x 800 x 400 (47,2 × 31,5 × 15,7)|384|
|H9|500 x 400 x 250 (19,7 × 15,7 × 9,8)|50|
|I6–I8|–|–|

### 10 Accessoires et pièces détachées

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Accessoires</strong></th><th><strong>Code produit</strong></th></tr>
<tr><td>VLT® Control Panel LCP 31</td><td>132B0200</td></tr>
<tr><td>VLT® Control Panel LCP 32</td><td>132B9221</td></tr>
<tr><td>VLT® Mains-Free Interface</td><td>132B9222</td></tr>
<tr><td>Convertisseur prise RJ45 LCP</td><td>132B0203</td></tr>
<tr><td>Kit de montage pour LCP, comprenant fixations, câble de 3 m et joint</td><td>132B0201</td></tr>
<tr><td>Vis et bouchons pour coffrets de tailles H1-H5</td><td>132B5907</td></tr>
</table>
</div>

### 11 Autres ressources

D’autres ressources sont disponibles pour bien comprendre les fonctions avancées et la programmation des variateurs.

l Le _VLT® HVAC Basic Drive FC 101 Guide de programmation_ fournit des informations sur la programmation et comporte une description complète des paramètres.

- Le _VLT® HVAC Basic Drive FC 101 Manuel de configuration_ fournit toutes les informations techniques sur le variateur. Il donne aussi la liste des options et des accessoires.

[Les documents techniques sous format numérique sont disponibles en ligne sur www.danfoss.com.](https://www.danfoss.com)

### 12 Illustrations

![](_img/p0003-25.png){width=506px}

*Illustration 2: Étiquette du produit (exemple)*

![](_img/p0003-26.png){width=462px}

**Illustration 3: Encombrement**

|**Tableau 20: Encombrement, coffrets de taille H1–H5**|||||
|---|---|---|---|---|
|**mm (po)**|**H1**|**H2**<br>**H3**|**H4**|**H5**|
|**H**|195 (7,7)|227 (8,9)<br>255 (10,0)|296 (11,7)|334 (13,1)|
|**H**<sup>(1)</sup>|273 (10,7)|303 (11,9)<br>329 (13,0)|359 (14,1)|402 (15,8)|
|**H1**|183 (7,2)|212 (8,3)<br>240 (9,4)|275 (10,8)|314 (12,4)|
|**L**|75 (3,0)|90 (3,5)<br>100 (3,9)|135 (5,3)|150 (5,9)|
|**W1**|56 (2,2)|65 (2,6)<br>74 (2,9)|105 (4,1)|120 (4,7)|
|**P**|168 (6,6)|190 (7,5)<br>206 (8,1)|241 (9,5)|255 (10)|
|**C**|100 (4,0)|100 (4,0)<br>100 (4,0)|100 (4,0)|100 (4,0)|
|**A1**|9 (0,35)|11 (0,43)<br>11 (0,43)|12,6 (0,50)|12,6 (0,50)|
|**A2**|4,5 (0,18)|5,5 (0,22)<br>5,5 (0,22)|7 (0,28)|7 (0,28)|
|**A3**|5,3 (0,21)|7,4 (0,29)<br>8,1 (0,32)|8,4 (0,33)|8,5 (0,33)|
|**Poids maximal kg (lb)**|2,1 (4,6)|3,4 (7,5)<br>4,5 (9,9)|7,9 (17,4)|9,5 (20,9)|
|_1) plaque de connexion à la terr_|_e incluse._||||
|**Tableau 21: Encombrement, coffrets de taille H6–H8**|||||
|**mm (po)**|**H6**|**H7**<br>**H8**|**H9**|**H10**|
|**H**|518 (20,4)|550 (21,7)<br>660 (26)|269 (10,6)|399 (15,7)|
|**H**<sup>(1)</sup>|595 (23,4)/635<br>(25), 45 kW|630 (24,8)/690<br>(27,2), 75 kW<br>800 (31,5)|374 (14,7)|419 (16,5)|
|**H1**|495 (19,5)|521 (20,5)<br>631 (24,8)|257 (10,1)|380 (15)|
|**L**|239 (9,4)|313 (12,3)<br>375 (14,8)|130 (5,1)|165 (6,5)|
|**W1**|200 (7,9)|270 (10,6)<br>330 (13)|110 (4,3)|140 (5,5)|
|**P**|242 (9,5)|335 (13,2)<br>335 (13,2)|205 (8,0)|248 (9,8)|
|**C**|200 (7,9)|200 (7,9)<br>225 (8,9)|100 (4)|200 (7,9)|
|**A1**|–|–<br>–|11 (0,43)|12 (0,47)|
|**A2**|8,5 (0,33)|8,5 (0,33)<br>8,5 (0,33)|5,5 (0,22)|6,8 (0,27)|
|**A3**|15 (0,6)|17 (0,67)<br>17 (0,67)|9 (0,35)|7,5 (0,30)|
|**Poids maximal kg (lb)**|24,5 (54)|36 (79)<br>51 (112)|6,6 (14,6)|12 (26,5)|
|_1) plaque de connexion à la terr_<br>**Tableau 22: Encombreme**|_e incluse._<br>nt, coffrets de taille I2–I8||||
|**mm (po)**|**I2**|**I3**<br>**I4**<br>**I6**|**I7**|**I8**|
|**H**|332 (13,1)|368 (14,5)<br>476 (18,7)<br>650 (25,6|)<br>680 (26,8)|770 (30)|
|**H1**|318,5 (12,53)|354 (13,9)<br>460 (18,1)<br>624 (24,6|)<br>648 (25,5)|739 (29,1)|
|L|115 (4,5)|135 (5,3)<br>180 (7,0)<br>242 (9,5)|308 (12,1)|370 (14,6)|
|**W1**|74 (2,9)|89 (3,5)<br>133 (5,2)<br>210 (8,3)|272 (10,7)|334 (13,2)|
|**P**|225 (8,9)|237 (9,3)<br>290 (11,4)<br>260 (10,2|)<br>310 (12,2)|335 (13,2)|
|**C**|100 (4)|100 (4)<br>100 (4)<br>200 (7,9)|200 (7,9)|225 (8,9)|
|**A1**|11 (0,43)|12 (0,47)<br>12 (0,47)<br>19 (0,75)|19 (0,75)|19 (0,75)|
|**A2**|5,5 (0,22)|6,5 (0,26)<br>6,5 (0,26)<br>9 (0,35)|9 (0,35)|9 (0,35)|
|**A3**|9 (0,35)|9,5 (0,37)<br>9,5 (0,37)<br>9 (0,35)|9,8 (0,39)|9,8 (0,39)|
|**Poids maximal kg (lb)**|5,3 (11,7)|7,2 (15,9)<br>13,8 (30,42)<br>27 (59,5)|45 (99,2)|65 (143,3)|

<span id="page-4"></span>

![](_img/p0004-01.png){width=457px}

**Illustration 4: Installation des câbles de terre, d’alimentation réseau et moteur**

1 Réseau 2 Moteur 3 Relais Se reporter au manuel de configuration pour les schémas d’installation des câbles de terre, d’alimentation réseau et moteur pour les autres tailles de coffret.

![](_img/p0004-04.png){width=462px}

**Illustration 5: Bornes de commande**

###### Danfoss A/S

Ulsnaes 1, DK-6300 Graasten                                                                                                                                                       drives.danfoss.com

![](_img/p0004-09.png){width=104px}

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.
