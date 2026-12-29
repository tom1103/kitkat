# 1 Installation

## 1.1 Sensibilisation à la sécurité et à l’installation

Un guide d’installation et un guide de sécurité sont fournis avec le variateur. Avant d’installer le variateur, lire toutes les consignes et précautions de sécurité figurant dans le guide de sécurité (BH319740379644). Pour plus de détails sur la cybersécurité, voir _Fonctionnalités de sécurité_ dans le _guide d’application de la série iC7 HVACR_ (AB528130368657) ou le _guide d’application de la série iC7 Aqua_ (AB493837940842). Il est possible de consulter de la documentation supplémentaire, y compris le manuel de configuration et le guide d’application, en scannant le QR code sur la page de couverture.

## 1.2 Outils nécessaires

- Aide au levage

- Mètre-ruban

- Clé avec rallonges et douilles de 8, 13, 17, 19 mm

- Tournevis Torx et vis à fente (T20, T25, SL1 et SL2)

- Pince à sertir

- Poinçon pour tôle et/ou pince pour plaque d’entrée des câbles

## 1.3 Vérication du paquet et de son contenu

Vérifier que les éléments fournis et les informations disponibles sur l’étiquette du produit correspondent bien à la commande. L’étiquette du produit se trouve en bas à droite de la porte extérieure et également sur l’intérieur du variateur. Utiliser un lecteur de codes-barres compatible Data Matrix ECC 200 pour obtenir le code du modèle, le code produit, le numéro de série ainsi que la date de fabrication à partir du code 2D sur l’étiquette du produit.

![](_img/p0012-14.png){width=683px}

**Illustration 1: Exemple d’étiquette de produit**

<span id="page-13"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Code du modèle (le code 2D indique le code complet du modèle)</td><td>2</td><td>Code produit, numéro de série et date de fabrication (AAMM)</td></tr>
<tr><td>3</td><td>Dimensionnement puissance</td><td>4</td><td>Tension d’entrée et de sortie, fréquence, courant</td></tr>
<tr><td>5</td><td>Code de conformité utilisé sur le certificat</td><td>6</td><td>Code 2D</td></tr>
<tr><td>7</td><td>Désignation du châssis</td><td>8</td><td>Désignation de la carte de commande</td></tr>
</table>
</div>

## 1.4 Installation conforme aux critères CEM

Pour une installation conforme aux critères CEM, voir le manuel de configuration ou d’utilisation et suivre les instructions d’installation électrique.

- Utiliser des câbles blindés pour le moteur (des câbles non blindés dans un conduit métallique sont acceptables) et le câblage de commande.

- Raccorder le blindage aux boîtiers aux deux extrémités. Si les points de raccordement du blindage présentent une différence de potentiel de tension, connecter un fil d’égalisation à faible impédance parallèlement au câble blindé. Sinon, rompre la connexion du blindage à une extrémité pour éviter les boucles de courant à la terre.

- Veiller à utiliser des câbles moteur aussi courts que possible pour réduire le niveau d’interférences émises par le système dans son ensemble.

- Prévoir au moins 200 mm (7,9 po) de séparation entre l’entrée réseau, les câbles moteur et les câbles de commande.

- Réacheminer les courants du blindage de câble moteur vers l’unité à l’aide d’une plaque CEM munie d’étriers de serrage ou de presse-étoupes. Assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu’au châssis du variateur.

**REMARQUE**

#### LIMITES D’ÉMISSION CEM

Ce variateur peut perturber la réception radio et ne respecte pas les limites d’émission de la catégorie C1. Lorsque le filtre RFI est déconnecté, le variateur respecte les limites de la catégorie C4, mais pas celles de la catégorie C2.

- Ne pas utiliser dans des zones résidentielles.

- Contacter Danfoss pour obtenir de l’aide sur la conformité C4.

## 1.5 Installation du variateur

L’emplacement d’installation est important. Le courant de sortie total est disponible lorsque les conditions d’installation suivantes sont remplies. Pour les températures et altitudes en dehors de cette plage, voir la section _Déclassement_ du manuel de configuration.

- Température ambiante maximale pour un fonctionnement en surcharge faible : 40<sup>º</sup> C (104<sup>º</sup> F) en moyenne sur 24 h et 45<sup>º</sup> C (113<sup>º</sup> F) pendant 1 h. En surcharge élevée, température ambiante maximale : 45<sup>º</sup> C (113<sup>º</sup> F) en moyenne sur 24 h et 50<sup>º</sup> C (122<sup>º</sup> F) pendant 1 h.

- l

- l

- Température minimale de l’air ambiant : -30<sup>°</sup> C (-22<sup>°</sup> F).

- Altitude < 1 000 m (3 280 pi) au-dessus du niveau de la mer.

1. Identifier les désignations du châssis et de la carte de commande. Voir **<u>Illustration</u>** <u>1.</u>

2. S’assurer que l’environnement de fonctionnement et l’installation électrique répondent aux normes suivantes.

   - a. Intérieur non climatisé/degré de pollution 2.

   - b. Catégorie de surtension 3.

3. Vérifier le schéma de câblage en fonction de la désignation de la carte de commande. Voir l’étape 1 de la section _Illustrations_ .

<span id="page-14"></span>

L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Des raccordements desserrés peuvent être à l’origine de défauts de l’équipement ou d’une baisse des performances. Serrer les bornes en respectant le couple de serrage approprié à l’étape 8 de la section _Illustrations_ .

4. Consulter les spécifications des fusibles. Voir l’étape 2 de la section _Illustrations_ .

Ce produit peut être utilisé sur un circuit capable de délivrer un courant de court-circuit (SCCR) allant jusqu’à 100 kA, à la tension nominale respective du variateur. Pour plus de détails, consulter l’étiquette du produit. Pour connaître le courant nominal de court-circuit des variantes avec interrupteur-sectionneur ou disjoncteur/contrôleur de moteur combinés, consulter le manuel de configuration. Pour les installations CEI à fusibles semi-conducteurs, utiliser une protection du circuit de puissance appropriée conformément aux réglementations locales.

5. Consulter les spécifications du câble de puissance. Voir l’étape 3 de la section _Illustrations_ .

Utiliser un fil de cuivre d’une valeur nominale minimale de 70<sup>°</sup> C (158<sup>°</sup> F). Pour un fil en aluminium, voir le manuel de configuration.

6. Installer le variateur en suivant les étapes numérotées de la section _Illustrations_ . Certaines illustrations/étapes se rapportent à la désignation du châssis et sont signalées comme telles. Si l’illustration ou l’étape s’applique à toutes les variantes, le 2<sup>e</sup> caractère de la désignation du châssis est remplacé par un x. Par exemple, Fx09 indique FA09, FB09a, FB09c, FK09a et FK09c. Dans les cas où les désignations de châssis FK09 ou FK10 sont utilisées, l’illustration/l’étape comprend à la fois les variantes de hauteur standard (a) et de hauteur étendue (c).

- a. Retirer ou ouvrir le panneau/la porte avant à l’aide d’un tournevis T25.

- b. Retirer tout panneau de protection éventuel.

- c. Fixer les éléments du sac d’accessoires au variateur (étape 4 de l’illustration).

Pour cette étape, les composants du sac d’accessoires sont représentés en grisé dans l’illustration.

- d. Monter le variateur sur ou contre une surface de montage solide et non combustible, comme du béton ou du métal. Voir l’étape 5 de la section _Illustrations_ . En cas de configuration avec l’option de panneau d’accès au radiateur, prévoir un dégagement pour le panneau d’accès.

Les modèles FK09a/FB09a, FK09c/FB09c et FK10a/FB10a peuvent être autonomes s’ils sont installés avec le kit de socle en option.

   - e. Assurer un refroidissement correct en laissant le dégagement nécessaire autour du variateur. Le montage mural nécessite un dégagement supérieur et inférieur de 225 mm (8,9 po), tandis que le montage au sol nécessite uniquement un dégagement supérieur de 225 mm (8,9 po).

   - f. Créer les ouvertures dans la plaque d’entrée des câbles. Voir l’étape 6 de la section _Illustrations_ .

   - g. Identifier les bornes pour les extensions fonctionnelles, le bus de terrain, l’alimentation et la mise à la terre. Voir l’étape 7 de la section _Illustrations_ .

   - h. Installer le câblage du moteur, du réseau et de terre de protection. Voir l’étape 8 de la section _Illustrations_ .

   - i. Installer le câblage de commande. Voir l’étape 9 de la section _Illustrations_ .

   - j. Acheminer les câbles de commande vers le côté gauche du boîtier à l’aide des colliers de câblage. Voir l’étape 10 de la section _Illustrations_ .

   - k. Remonter les panneaux de protection.

7. Fixer solidement le capot au variateur à l’aide d’un tournevis T25. Serrer les fixations au couple de 2,3 Nm (20 po-lb).

<span id="page-15"></span>

8. Effectuer la configuration initiale du variateur et du moteur. Consulter le _guide d’application de la série iC7 Aqua_ ou le _guide d’application iC7 HVACR_ .

9. Configurer le bus de terrain. Consulter le manuel d’utilisation du bus de terrain iC7 approprié.

## 1.6 Sécurité fonctionnelle (Safe Torque Off)

Le variateur est livré avec toutes les entrées de sécurité hors tension. Sans câblage supplémentaire vers les borniers d’E/S de sécurité (X31 et X32), la fonction STO est toujours active et le moteur ne tourne pas. Pour plus d’informations, voir le _manuel d’utilisation de la sécurité fonctionnelle iC7-Aqua and iC7-HVACR_ (136R0448).

- Pour désactiver la fonction STO, installer des fils cavaliers sur les bornes X31 et X32. Voir l’étape 9 de la section _Illustrations_ .

- Pour utiliser la fonction STO, raccorder un dispositif de sécurité à l’un des borniers d’E/S de sécurité ou aux deux. Voir l’étape 1 de la section _Illustrations_ . Pour éviter les défauts ou les avertissements erronés, il convient de désactiver les borniers d’E/S de sécurité inutilisés à l’aide de fils cavaliers ou d’une pince cavalier. Une pince cavalier est incluse dans le sac d’accessoires.

**AVERTISSEMENT**

#### ROTATION RÉSIDUELLE

La fonction STO peut être utilisée pour tous les types de moteurs. Deux défauts peuvent survenir dans le semi-conducteur de puissance du variateur. Une rotation résiduelle peut provenir de défauts. La rotation peut être calculée comme suit : angle = 360/ (nombre de paires de pôles).

- S’assurer que cette rotation résiduelle ne présente aucun risque pour la sécurité. Cette situation ne concerne pas les moteurs à induction.

**REMARQUE**

Un essai de mise en service réussi de la fonction STO est nécessaire après l’installation initiale et après chaque modification ultérieure de l’installation ou de l’application utilisant la fonction STO.

#### Essai de mise en service

Il existe deux types d’essais de mise en service selon que le paramètre STO est réglé pour un redémarrage manuel (M) ou automatique (A). Pour plus d’informations sur le paramètre STO, voir le guide d’application.

- Si le _paramètre 7.3.1 Réaction STO (Arrêt sécurisé du couple)_ = _Défaut, réinitialisation requise_ , effectuer les étapes marquées d’un « M ».

- Si le _paramètre 7.3.1 Réaction STO (Arrêt sécurisé du couple)_ = _Avertissement, aucune réinitialisation requise_ , effectuer les étapes marquées d’un « A ».

**Tableau 1: Essai de mise en service de la fonctionnalité STO**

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
</table>
</div>

<span id="page-16"></span>

**Tableau 1: Essai de mise en service de la fonctionnalité STO - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’essai</strong></th><th><strong>Étapes de mise en service</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/–</td><td>Vérifier que le moteur demeure en état de roue libre et que tous les relais raccordés restent acti-vés.</td><td></td></tr>
<tr><td>M/–</td><td>Envoyer un signal de reset via le bus de terrain, l’E/S numérique ou le panneau de commande.</td><td></td></tr>
<tr><td>M/A</td><td>Vérifier que le moteur démarre et tourne dans la plage de vitesse d’origine.</td><td></td></tr>
</table>
</div>

## 1.7 Pertes de puissance et efficacité

Pour les données de perte de puissance, y compris les pertes à charge partielle, voir <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-17"></span>
