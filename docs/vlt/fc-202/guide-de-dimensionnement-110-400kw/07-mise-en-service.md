# 7 Mise en service

## 7.1 Mise sous tension

**AVERTISSEMENT**

#### DÉMARRAGE IMPRÉVU

**Lorsque le variateur est relié au secteur CA, à l’alimentation CC ou à la répartition de la charge, le moteur peut démarrer à tout moment, ce qui peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré en actionnant un commutateur externe, un ordre du bus de terrain, un signal de référence d’entrée à partir du LCP ou du LOP, par commande à distance à l’aide du logiciel de programmation MCT 10 ou suite à la suppression d’une panne.**

**Pour éviter un démarrage imprévu du moteur :**

- **Appuyer sur [Off] sur le LCP avant de programmer les paramètres.**

- **Débrancher le variateur du secteur si la sécurité des personnes l’exige, afin d’éviter un démarrage imprévu du moteur.**

- **Vérifier que le variateur, le moteur et tout équipement entraîné soient prêts à fonctionner.**

**AVIS!**

sectionneur, utiliser la position ON pour mettre le variateur sous tension.

## 7.2 Programmation du variateur

### 7.2.1 Vue d’ensemble des paramètres

Les paramètres incluent différents réglages servant à configurer et à utiliser le variateur et le moteur. Ces réglages des paramètres sont programmés dans le panneau de commande local (LCP) à l’aide de différents menus du LCP. Pour de plus amples informations sur les paramètres, consulter le guide de programmation spécifique au produit.

Une valeur par défaut est attribuée à chacun de ces réglages des paramètres en usine, mais ils peuvent être configurés en fonction de chaque application. Chaque paramètre a un nom et un numéro qui restent les mêmes quel que soit le mode de programmation.

En mode Menu principal, les paramètres sont répartis en groupes. Le premier chiffre du numéro de paramètre (en partant de la gauche) indique le numéro de groupe de paramètres. Le groupe de paramètres est ensuite divisé en sous-groupes, si nécessaire. Par exemple :

#### SIGNAL MANQUANT

**Si le statut en bas du LCP affiche AUTO REMOTE COASTING (ROUE LIBRE DISTANTE AUTO) ou si l’alarme 60 Verrouillage ext. apparaît, cela indique que l’unité est prête à fonctionner, mais qu’il lui manque un signal d’entrée, par exemple sur la borne 27. Voir le chapitre 5.9.4 Activation du fonctionnement du moteur (borne 27).**

Appliquer une tension au variateur en procédant comme suit :

1. S’assurer que la tension d’entrée est équilibrée avec une marge de 3 %. Si ce n’est pas le cas, corriger le déséquilibre de la tension d’entrée avant de continuer. Répéter la procédure après avoir corrigé la tension.

2. S’assurer que le câblage des équipements optionnels est adapté aux exigences de l’installation.

3. Veiller à ce que tous les dispositifs de l’opérateur soient réglés sur la position OFF.

4. Fermer et fixer tous les couvercles et toutes les portes du variateur.

5. Mettre l’unité sous tension, mais ne pas démarrer le variateur. Pour les unités munies d’un

|0-** Fonction./Affichage|Groupe de paramètres|
|---|---|
|0-0* Réglages de base|Sous-groupe de paramètres|
|Paramétre 0-01 Language|Paramètre|
|Paramétre 0-02 Motor Speed Unit|Paramètre|
|Paramétre 0-03 Regional Settings|Paramètre|

**Tableau 7.1 Exemple de hiérarchie de groupe de paramètres**

### 7.2.2 Navigation parmi les différents paramètres

Utiliser les touches suivantes du LCP pour naviguer parmi les paramètres :

- Appuyer sur [▲] [▼] pour défiler vers le haut ou le bas.

- Appuyer sur [◄] [►] pour se déplacer d’un espace vers la droite ou la gauche de la virgule décimale lors de la modification d’une valeur de paramètre décimale.

- Appuyer sur [OK] pour accepter la modification.

- Appuyer sur [Cancel] pour ignorer le changement et quitter le mode de modification.

<span id="page-74"></span>

- Appuyer deux fois sur [Back] pour revenir à l’écran d’état.

- Appuyer sur [Main Menu] une fois pour revenir au menu principal.

### 7.2.3 Saisie des informations du système

**AVIS!**

#### TÉLÉCHARGER LE LOGICIEL

**Pour une mise en service par PC, installer le Logiciel de programmation MCT 10. Le logiciel peut être téléchargé (version de base) ou commandé (version avancée, numéro de code 130B1000). Pour plus d’informations et pour en savoir plus sur les téléchargements, voir [www.danfoss.com/en/service-and-support/downloads/dds/](http://www.danfoss.com/en/service-and-support/downloads/dds/vlt-motion-control-tool-mct-10/) **[vlt-motion-control-tool-mct-10/.](http://www.danfoss.com/en/service-and-support/downloads/dds/vlt-motion-control-tool-mct-10/)**

Pour saisir les informations de base du système dans le variateur, suivre les étapes ci-après. Les réglages des paramètres recommandés sont prévus à des fins de démarrage et de vérification. Les réglages de l’application peuvent varier.

**AVIS!**

**Bien que ces étapes supposent l’utilisation d’un moteur asynchrone, un moteur à magnétisation permanente peut être utilisé. Pour plus d’informations sur les types de moteur spécifiques, se reporter au guide de programmation du produit.**

1. Appuyer sur [Main Menu] sur le LCP.

2. Sélectionner 0-** Fonction./Affichage et appuyer sur [OK].

3. Sélectionner 0-0* Réglages de base et appuyer sur [OK].

4. Sélectionner le paramétre 0-03 Regional Settings puis appuyer sur [OK].

5. Sélectionner [0] International ou [1] Amérique Nord en fonction et appuyer sur [OK]. (Cela modifie les réglages par défaut de plusieurs paramètres de base).

6. Appuyer sur [Quick Menu] sur le LCP, puis sélectionner Q2 Config. rapide.

7. Modifier les réglages de paramètres suivants répertoriés dans le Tableau 7.2 si nécessaire. Les données du moteur se trouvent sur la plaque signalétique du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th></tr>
<tr><td>Paramétre 0-01 Language</td><td>Anglais</td></tr>
<tr><td>Paramétre 1-20 Motor Power [kW]</td><td>4,00 kW</td></tr>
<tr><td>Paramétre 1-22 Motor Voltage</td><td>400 V</td></tr>
<tr><td>Paramétre 1-23 Motor Frequency</td><td>50 Hz</td></tr>
<tr><td>Paramétre 1-24 Motor Current</td><td>9,00 A</td></tr>
<tr><td>Paramétre 1-25 Motor Nominal Speed</td><td>1 420 tr/min</td></tr>
<tr><td>Paramétre 5-12 Terminal 27 Digital Input</td><td>Lâchage</td></tr>
<tr><td>Paramétre 3-02 Minimum Reference</td><td>0,000 tr/min</td></tr>
<tr><td>Paramétre 3-03 Maximum Reference</td><td>1 500,000 tr/min</td></tr>
<tr><td>Paramétre 3-41 Ramp 1 Ramp Up Time</td><td>3,00 s</td></tr>
<tr><td>Paramétre 3-42 Ramp 1 Ramp Down Time</td><td>3,00 s</td></tr>
<tr><td>Paramétre 3-13 Reference Site</td><td>Mode hand/auto</td></tr>
<tr><td>Paramétre 1-29 Automatic Motor Adaptation (AMA)</td><td>Inactif</td></tr>
</table>
</div>

**Tableau 7.2 Réglages de la configuration rapide**

**AVIS!**

#### SIGNAL D’ENTRÉE MANQUANT

**Si le LCP affiche AUTO REMOTE COASTING (ROUE LIBRE DISTANTE AUTO) ou l’alarme 60 Verrouillage ext., l’unité est prête à fonctionner, mais il lui manque un signal d’entrée. Voir le chapitre 5.9.4 Activation du fonctionnement du moteur (borne 27) pour plus de précisions.**

### 7.2.4 Configuration de l’optimisation automatique de l’énergie

La fonction d’optimisation automatique de l’énergie (AEO) est une procédure qui minimise la tension du moteur, réduit la consommation d’énergie, la chaleur et le bruit.

1. Appuyer sur [Main Menu].

2. Sélectionner 1-** Charge et moteur et appuyer sur [OK].

3. Sélectionner 1-0* Réglages généraux et appuyer sur [OK].

4. Sélectionner le paramétre 1-03 Torque Characteristics puis appuyer sur [OK].

5. Sélectionner [2] Optim.AUTO énergie CT ou [3] Optim.AUTO énergie VT et appuyer sur [OK].

### 7.2.5 Configuration de l’adaptation automatique au moteur

L’adaptation automatique au moteur est une procédure qui optimise la compatibilité entre le variateur et le moteur.

Le variateur construit un modèle mathématique du moteur pour la régulation du courant de sortie du moteur. La procédure teste également l’équilibre de la phase d’entrée de l’alimentation électrique. Elle compare les caractéris-

<span id="page-75"></span>

tiques du moteur aux données saisies dans les paramètres 1-20 à 1-25.

**AVIS!**

**Si des avertissements ou des alarmes se produisent, consulter le chapitre 9.5 Liste des avertissements et alarmes. Certains moteurs ne peuvent pas effectuer une version complète du test. Si c’est le cas ou si un filtre de sortie est raccordé au moteur, sélectionner [2] AMA**

##### activée réduite.

Exécuter cette procédure sur un moteur froid pour de meilleurs résultats.

1. Appuyer sur [Main Menu].

2. Sélectionner 1-** Charge et moteur et appuyer sur [OK].

3. Sélectionner 1-2* Données moteur et appuyer sur [OK].

4. Sélectionner le paramétre 1-29 Automatic Motor Adaptation (AMA) puis appuyer sur [OK].

5. Sélectionner [1] AMA activée compl. et appuyer sur [OK].

6. Appuyer sur [Hand On] puis sur [OK]. Le test s’effectue automatiquement, puis un message indique la fin du test.

## 7.3 Tests avant le démarrage du système

**AVERTISSEMENT**

#### DÉMARRAGE DU MOTEUR

**Si le moteur, le système et tous les autres équipements reliés ne sont pas prêts à démarrer, les utilisateurs s'exposent à des risques de blessures ou à des dommages matériels. Avant le démarrage,**

- **s'assurer que l'équipement est prêt à fonctionner dans toutes les conditions ;**

- **s'assurer que le moteur, le système et tous les équipements rattachés sont prêts à démarrer.**

### 7.3.1 Rotation du moteur

1. Appuyer sur [Hand On].

2. Déplacer le curseur gauche à gauche de la virgule décimale à l’aide de la touche fléchée gauche puis saisir une valeur en tr/min qui permet au moteur de tourner lentement.

3. Appuyer sur [OK].

4. Si le sens de rotation du moteur est erroné, régler le paramétre 1-06 Clockwise Direction sur [1] Inverse.

### 7.3.2 Rotation du codeur

Si le retour codeur est utilisé, procéder aux étapes suivantes :

1. Sélectionner [0] Boucle ouverte au paramétre 1-00 Configuration Mode.

2. Sélectionner [1] Codeur 24 V au paramétre 7-00 Speed PID Feedback Source.

3. Appuyer sur [Hand On].

4. Appuyer sur [►] pour définir une référence de vitesse positive (paramétre 1-06 Clockwise Direction sur [0] Normal).

5. Vérifier au paramétre 16-57 Feedback [RPM] que le signal de retour est positif.

Pour plus d’informations sur l’option codeur, se référer au manuel de l’option.

**AVIS!**

#### RETOUR NÉGATIF

**Si le signal de retour est négatif, le raccordement du codeur est erroné. Utiliser le paramétre 5-71 Term 32/33 Encoder Direction ou le paramétre 17-60 Feedback Direction pour inverser le sens ou les câbles du codeur. Le Paramétre 17-60 Feedback Direction n’est disponible qu’avec l’option VLT**<sup>®</sup> **Encoder Input MCB 102.**

## 7.4 Démarrage du système

**AVERTISSEMENT**

#### DÉMARRAGE DU MOTEUR

**AVIS!**

**Si le moteur tourne dans le mauvais sens, cela peut endommager l’équipement. Avant de faire fonctionner l’unité, vérifier la rotation du moteur en le faisant tourner brièvement. Le moteur fonctionne un court instant à 5 Hz ou à la fréquence minimum réglée au paramétre 4-12 Motor Speed Low Limit [Hz].**

**Si le moteur, le système et tous les autres équipements reliés ne sont pas prêts à démarrer, les utilisateurs s'exposent à des risques de blessures ou à des dommages matériels. Avant le démarrage,**

- **s'assurer que l'équipement est prêt à fonctionner dans toutes les conditions ;**

- **s'assurer que le moteur, le système et tous les équipements rattachés sont prêts à démarrer.**

<span id="page-76"></span>

La procédure décrite dans cette partie exige que le câblage d’installation et la programmation de l’application soient terminés. La procédure suivante est recommandée une fois la configuration de l’application terminée.

1. Appuyer sur [Auto On].

2. Appliquer un ordre de marche externe. Voici des exemples d’ordre de marche externe : un commutateur, une touche ou un contrôleur logique programmable (PLC).

3. Ajuster la référence de la vitesse dans la plage de vitesse.

4. Vérifier le niveau sonore et de vibration du moteur afin de garantir que le système fonctionne comme prévu.

5. Arrêter l’ordre de marche externe.

Si des avertissements ou des alarmes se produisent, consulter le chapitre 9.5 Liste des avertissements et alarmes.

## 7.5 Réglage des paramètres

**AVIS!**

#### RÉGLAGES RÉGIONAUX

**Certains paramètres présentent des réglages par défaut différents pour l'international ou l'Amérique du Nord. Pour une liste des valeurs par défaut différentes, voir le chapitre 11.2 Réglage des paramètres par défaut selon International/Amérique Nord.**

### 7.5.1 Chargement et téléchargement des réglages des paramètres

Le variateur fonctionne à l’aide des paramètres enregistrés sur la carte de commande située dans le variateur. Les fonctions de chargement et téléchargement déplacent les paramètres entre la carte de commande et le LCP.

1. Appuyer sur [Off].

2. Accéder au paramétre 0-50 LCP Copy et appuyer sur [OK].

3. Sélectionner l’une des actions suivantes :

   - 3a Pour charger les données de la carte de commande vers le LCP, sélectionner [1] Lect.PAR.LCP.

   - 3b Pour télécharger les données du LCP vers la carte de commande, sélectionner [2] Ecrit.PAR.LCP.

4. Appuyer sur [OK]. Une barre de progression indique l’avancement du chargement ou du téléchargement.

5. Appuyer sur [Hand On] ou [Auto On].

### 7.5.2 Restauration des réglages par défaut d’usine

**AVIS!**

#### PERTE DE DONNÉES

La réalisation d’une programmation correcte des applications nécessite de régler les fonctions de plusieurs paramètres. Les détails des paramètres sont indiqués dans le guide de programmation.

Les réglages des paramètres sont enregistrés en interne dans le variateur, ce qui offre les avantages suivants :

- Les réglages des paramètres peuvent être chargés dans la mémoire du LCP et conservés comme sauvegarde.

- Il est possible de programmer rapidement plusieurs unités en raccordant le LCP à l’unité et en téléchargeant les réglages de paramètres sauvegardés.

- Les réglages enregistrés dans le LCP ne sont pas modifiés à la restauration des réglages par défaut.

- Les changements au niveau des réglages par défaut et la programmation saisie dans les paramètres sont enregistrés et disponibles pour une visualisation dans le menu rapide. Voir le chapitre 3.8 Menus LCP.

**La programmation, les données moteur, la localisation et les dossiers de surveillance sont perdus lors de la restauration des réglages par défaut. Pour réaliser une sauvegarde, charger les données vers le LCP avant l’initialisation. Se reporter au chapitre 7.5.1 Chargement et téléchargement des réglages des paramètres.**

Restaurer les réglages par défaut des paramètres en initialisant l’unité. L’initialisation peut se faire via le paramétre 14-22 Operation Mode ou manuellement.

Le Paramétre 14-22 Operation Mode ne réinitialise pas les réglages suivants :

- heures de fonctionnement

- options de communication série

- réglages du menu personnel

- mémoire des défauts, journal d’alarme et autres fonctions de surveillance.

<span id="page-77"></span>

##### Initialisation recommandée

1. Appuyer deux fois sur [Main Menu] pour accéder aux paramètres.

2. Accéder au paramétre 14-22 Operation Mode et appuyer sur [OK].

3. Aller jusqu’à Restaura° régl.usine puis appuyer sur [OK].

4. Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

5. Mettre l’unité sous tension. Les réglages des paramètres par défaut sont restaurés lors du démarrage. Le démarrage prend un peu plus de temps que d’habitude.

6. Après l’apparition de l’alarme 80, Init. variateur, appuyer sur [Reset].

##### Initialisation manuelle

L’initialisation manuelle réinitialise tous les réglages d’usine

à l’exception des suivants :

- Paramétre 15-00 Operating hours.

- Paramétre 15-03 Power Up's.

- Paramétre 15-04 Over Temp's.

- Paramétre 15-05 Over Volt's.

Pour procéder à l’initialisation manuelle :

1. Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

2. Appuyer simultanément sur [Status], [Main Menu] et [OK] lors de la mise sous tension de l’unité (environ 5 s ou jusqu’à ce qu’un clic retentisse et que le ventilateur démarre). Le démarrage prend un peu plus de temps que d’habitude.

<span id="page-78"></span>
