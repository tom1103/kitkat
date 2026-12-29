# 1 Installation

## 1.1 Sensibilisation à la sécurité et à l’installation

Un guide d’installation rapide et un guide de sécurité sont fournis avec le variateur. Avant de commencer l’installation, lire toutes les consignes et précautions de sécurité figurant dans le guide de sécurité (136R0243). Pour plus de détails sur la cybersécurité, voir _Fonctionnalités de sécurité_ dans le guide d’application (136R0283). Le manuel de configuration et le guide d’application peuvent être téléchargés sur <u>[https://www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Outils nécessaires

- Aide au levage

- Mètre-ruban

- Clé avec rallonges et douilles de 8, 17, 19 mm

- Tournevis Torx et vis à fente (T25, SL1 et SL2)

- Pince à sertir

- Poinçon pour tôle et/ou pince pour plaque d’entrée des câbles

## 1.3 Vérication du paquet et de son contenu

Vérifier que les éléments fournis et les informations disponibles sur l’étiquette du produit correspondent bien à la commande. L’étiquette du produit se trouve en bas à droite de la porte extérieure et également sur l’intérieur du variateur.

![](_img/p0011-14.png){width=682px}

Illustration **1: Exemple d’étiquette de produit**

![](_img/p0011-16.png){width=696px}

<span id="page-12"></span>

- 5 Date de fabrication (AAMM) 6 Code 2D – consultable à l’aide d’un lecteur de codesbarres compatible Datamatrix ECC 200 – contenant le code du modèle, le code produit, le numéro de série et la date de fabrication

- 7 Désignation du châssis 8 Code de conformité

## 1.4 Installation conforme aux critères CEM

Pour une installation conforme aux critères CEM, voir le manuel de configuration ou d’utilisation et suivre les instructions d’installation électrique.

- Utiliser des câbles blindés pour le moteur (des câbles non blindés dans un conduit métallique sont acceptables) et le câblage de commande.

- Raccorder le blindage aux boîtiers aux deux extrémités. Si les points de raccordement du blindage présentent une différence de potentiel de tension, connecter un fil d’égalisation à faible impédance parallèlement au câble blindé. Sinon, rompre la connexion du blindage à une extrémité pour empêcher les boucles de courant à la terre.

- Veiller à utiliser des câbles moteur aussi courts que possible pour réduire le niveau d’interférences émises par le système dans son ensemble.

- Prévoir au moins 200 mm (7,9 po) de séparation entre l’entrée réseau, les câbles moteur et les câbles de commande.

- Réacheminer les courants vers l’unité à l’aide d’une plaque de montage métallique. Assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu’au châssis du variateur.

## 1.5 Installation du variateur

**AVERTISSEMENT**

#### RISQUE DE CHOC

Tout contact avec un moteur non couvert, l’alimentation réseau, une fiche de raccordement CC ou une borne peut entraîner des blessures graves, voire mortelles.

- Tous les connecteurs et capots de protection des bornes pour les connexions du moteur, du réseau et CC doivent être installés dans la protection IP20 pour assurer une classe de protection IP20. Si la fiche et les caches du bornier ne sont pas installés, la classe de protection est considérée IP00.

L’emplacement d’installation est important. Le courant de sortie total est disponible lorsque les conditions d’installation suivantes sont remplies. Pour les températures et altitudes en dehors de cette plage, voir la section _Déclassement_ du manuel de configuration.

- Température maximale de l’air ambiant pour un fonctionnement en surcharge élevée : 45 °C (113 °F) en moyenne sur 24 h et 50 °C (122 °F) pendant 1 h. En faible surcharge, température maximale de l’air ambiant : 40 °C (104 °F) en moyenne sur 24 h et 45 °C (113 °F) pendant 1 h.

- Température minimale de l’air ambiant : -30 °C (-22 °F).

- Altitude < 1 000 m (3 280 pi) au-dessus du niveau de la mer.

   1. Identifier la désignation du châssis. Voir Illustration <u>1.</u>

   2. S’assurer que l’environnement de fonctionnement et l’installation électrique répondent aux normes suivantes.

      - a. Intérieur non climatisé/degré de pollution 2.

      - b. Catégorie de surtension 3.

   3. Consulter le schéma de câblage. Voir l’étape 1 de l’illustration.

<span id="page-13"></span>

L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Des raccordements desserrés peuvent être à l’origine de défauts de l’équipement ou d’une baisse des performances. Serrer les bornes en respectant le couple de serrage approprié indiqué à l’étape 8 de l’illustration.

4. Consulter les spécifications des fusibles. Voir l’étape 2 de l’illustration.

Le variateur peut être utilisé sur un circuit capable de délivrer un courant de court-circuit (SCCR) allant jusqu’à 100 kA, à la tension nominale respective du variateur. Pour les caractéristiques nominales SCCR de l’interrupteur-sectionneur secteur, voir le manuel de configuration.

5. Consulter les spécifications du câble de puissance. Voir l’étape 3 de l’illustration.

Utiliser un fil de cuivre d’une valeur nominale minimale de 70 °C (158 °F). Pour un fil en aluminium, voir le manuel de configuration.

6. Installer le variateur en suivant les étapes numérotées de la section _Illustrations_ . Certaines illustrations/étapes se rapportent à la désignation du châssis et sont signalées comme telles. Si l’illustration ou l’étape s’applique à toutes les variantes, le 2<sup>e</sup> caractère de la désignation du châssis est remplacé par un x. Par exemple, Fx09 indique FA09, FB09a, FB09c, FK09a et FK09c. Dans les cas où les désignations de châssis FK09 ou FK10 sont utilisées, l’illustration/l’étape comprend à la fois les variantes de hauteur standard (a) et de hauteur étendue (c).

   - a. Fixer les éléments du sac d’accessoires au variateur (étape 4 de l’illustration).

   - b. Monter le variateur sur ou contre une surface de montage solide et non combustible, comme du béton ou du métal (étape 5 de l’illustration). En cas de configuration avec l’option de panneau d’accès au radiateur, prévoir un dégagement pour le panneau d’accès.

      - Les modèles FK09a/FB09a, FK09c/FB09c et FK10a/FB10a peuvent être autonomes s’ils sont installés avec le kit de socle en option.

   - c. Assurer un refroidissement correct en laissant le dégagement nécessaire autour du variateur. Le montage mural nécessite un dégagement supérieur et inférieur de 225 mm (8,9 po), tandis que le montage au sol nécessite uniquement un dégagement supérieur de 225 mm (8,9 po).

   - d. Créer des ouvertures dans la plaque d’entrée des câbles (étape 6 de l’illustration).

   - e. Identifier les bornes pour les extensions fonctionnelles, le bus de terrain, l’alimentation et la mise à la terre (étape 7 de l’illustration).

   - f. Installer le câblage de commande (étape 8 de l’illustration).

   - g. Installer le câblage du moteur, du réseau et de terre de protection (étape 9 de l’illustration).

   - h. Acheminer les câbles de commande (étape 10 de l’illustration).

7. Fixer solidement le capot au variateur.

8. Effectuer la configuration initiale du variateur et du moteur. Consulter le _guide d’application Industrie de la série iC7_ .

9. Configurer le bus de terrain. Consulter le _guide d’application de bus de terrain de la série iC7_ .

## 1.6 Sécurité fonctionnelle (Safe Torque Off)

Le variateur est livré avec toutes les entrées de sécurité hors tension. Sans câblage supplémentaire vers les borniers d’E/S de sécurité (X31 et X32), la fonction STO est toujours active et le moteur ne tourne pas. Pour plus d’informations, voir le _Manuel d’utilisation de la sécurité fonctionnelle de la série iC7_ (136R0268).

- Pour désactiver la fonction STO, installer des fils cavaliers sur les bornes X31 et X32. Voir l’étape 7.

<span id="page-14"></span>

- Pour utiliser la fonction STO, raccorder un dispositif de sécurité à l’un des borniers d’E/S de sécurité ou aux deux. Voir l’étape 1. Pour éviter les défauts ou les avertissements erronés, il convient de désactiver les borniers d’E/S de sécurité inutilisés à l’aide de fils cavaliers ou d’une pince cavalier. Une pince cavalier est incluse dans le sac d’accessoires.

**AVERTISSEMENT**

#### ROTATION RÉSIDUELLE

La fonction STO peut être utilisée pour les moteurs synchrones, asynchrones et les moteurs à magnétisation permanente. Deux défauts peuvent survenir dans le semi-conducteur de puissance du variateur. Lorsque des moteurs synchrones ou des moteurs à magnétisation permanente sont utilisés, une rotation résiduelle peut provenir de défaillances. La rotation peut être calculée comme suit : angle = 360/(nombre de pôles). L’application utilisant des moteurs synchrones ou à magnétisation permanente doit tenir compte de cette rotation résiduelle et veiller à ce qu’il n’y ait pas de risque en termes de sécurité. Cette situation ne concerne pas les moteurs asynchrones.

**REMARQUE**

Un essai de mise en service réussi de la fonction STO est nécessaire après l’installation initiale et après chaque modification ultérieure de l’installation ou de l’application utilisant la fonction STO.

#### Essai de mise en service

Il existe deux types d’essais de mise en service selon que le paramètre STO est réglé pour un redémarrage manuel (M) ou automatique (A). Pour plus d’informations sur le paramètre STO, voir le guide d’application.

- Si le _paramètre 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , effectuer les étapes marquées d’un « M ».

- Si le _paramètre 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , effectuer les étapes marquées d’un « A ».

Tableau **1: Essai de mise en service de la fonctionnalité STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’essai</strong></th><th><strong>Étapes de mise en service</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Mettre le variateur de fréquence sous tension.</td><td></td></tr>
<tr><td>M/A</td><td>Vérifier qu’il n’y a pas de défaut de sécurité.</td><td></td></tr>
<tr><td>M/A</td><td>Démarrer le moteur.</td><td></td></tr>
<tr><td>M/A</td><td>Sans interrompre l’alimentation réseau, couper l’alimentation 24 V CC des deux bornes d’entrée STO à l’aide du dispositif de sécurité.</td><td></td></tr>
<tr><td>M/A</td><td>Vérifier que le moteur tourne en roue libre. Ce processus peut prendre un certain temps.</td><td></td></tr>
<tr><td>M/A</td><td>Vérifier que STO activé s’affiche sur le panneau de commande ou dans le journal des événements.</td><td></td></tr>
<tr><td>M/A</td><td>Si le retour STO est utilisé, vérifier que la fonction STO est activée en vérifiant l’état du retour STO.</td><td></td></tr>
<tr><td>M/A</td><td>Rétablir l’alimentation 24 V CC aux deux bornes d’entrée STO.</td><td></td></tr>
<tr><td>M/–</td><td>Vérifier que le moteur demeure en état de roue libre et que tous les relais raccordés restent acti-vés.</td><td></td></tr>
<tr><td>M/–</td><td>Envoyer un signal de reset via le bus de terrain, l’E/S numérique ou le panneau de commande.</td><td></td></tr>
<tr><td>M/A</td><td>Vérifier que le moteur démarre et tourne dans la plage de vitesse d’origine.</td><td></td></tr>
</table>
</div>

## 1.7 Pertes de puissance et efficacité

Pour les données de perte de puissance, y compris les pertes à charge partielle, voir <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-15"></span>
