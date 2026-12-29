# 4 Installation électrique

## 4.1 Consignes de sécurité

Consulter le chapitre 2 Sécurité pour connaître les consignes de sécurité générales.

**AVERTISSEMENT**

### TENSION INDUITE

**La tension induite des câbles moteur de sortie de divers variateurs de fréquence acheminés ensemble peut charger les condensateurs de l'équipement, même lorsque l'équipement est hors tension et verrouillé. Le fait de ne pas acheminer les câbles du moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner la mort ou des blessures graves.**

- **Acheminer séparément les câbles du moteur.**

- **Utiliser des câbles blindés.**

- **Verrouiller tous les variateurs de fréquence en même temps.**

### Caractéristiques et types de câbles

- L'ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante.

- Recommandations relatives au raccordement du câblage de puissance : fil de cuivre prévu pour 75 °C (167 °F) minimum.

Voir le chapitre 9.5 Spécifications du câble pour connaître les tailles et les types de câbles recommandés.

## 4.2 Installation selon critères CEM

Pour exécuter une installation conforme aux critères de la CEM, suivre les instructions fournies au chapitre 4.3 Mise à la terre, chapitre 4.4 Schéma de câblage, chapitre 4.6 Raccordement du moteur, et chapitre 4.8 Câblage de commande.

## 4.3 Mise à la terre

**AVERTISSEMENT**

### RISQUE DE COURANT DE FUITE

**AVERTISSEMENT**

### CHOC ÉLECTRIQUE

**Le variateur de fréquence peut entraîner un courant CC dans le conducteur PE et, par conséquent, mener à des blessures graves ou la mort.**

- **Lorsqu'un relais de protection différentielle (RCD) est utilisé comme protection contre les chocs électriques, seul un différentiel de type B est autorisé du côté alimentation de ce produit.**

**Le non-respect de la recommandation signifie que le RCD ne peut pas fournir la protection prévue.**

### Protection contre les surcourants

- Un équipement de protection supplémentaire tel qu'une protection thermique du moteur ou une protection contre les courts-circuits entre le variateur de fréquence et le moteur est requis pour les applications à moteurs multiples.

- Des fusibles d'entrée sont nécessaires pour assurer une protection contre les courts-circuits et les surcourants. S'ils ne sont pas installés en usine, les fusibles doivent être fournis par l'installateur. Voir les calibres maximaux des fusibles au chapitre 9.8 Fusibles et disjoncteurs.

**Les courants de fuite à la terre dépassent 3,5 mA. Le fait de ne pas mettre le variateur de fréquence à la terre peut entraîner le décès ou des blessures graves.**

- **L'équipement doit être correctement mis à la terre par un installateur électrique certifié.**

### Pour la sécurité électrique

- Mettre le variateur de fréquence à la terre conformément aux normes et directives en vigueur.

- Utiliser un fil de terre dédié pour l’alimentation d’entrée, la puissance du moteur et le câblage de commande.

- Ne pas mettre à la terre plusieurs variateurs de fréquence en guirlande (voir l'Illustration 4.1).

- Raccourcir au maximum les liaisons de mise à la terre.

- Respecter les exigences de câblage spécifiées par le fabricant du moteur.

- Section de câble minimale pour les fils de terre : 10 mm² (7 AWG).

- Deux fils de terre à terminaison séparée, conformes aux critères de dimension.

<span id="page-18"></span>

![](_img/p0018-03.png){width=278px}

**Illustration 4.1 Principe de mise à la terre**

**Pour une installation conforme aux critères CEM**

- Établir un contact électrique entre le blindage du câble et le boîtier du variateur de fréquence à l'aide de presse-étoupes métalliques ou des brides fournies avec l'équipement (voir le chapitre 4.6 Raccordement du moteur).

- Utiliser un câble à plusieurs brins pour réduire les rafales/transitoires.

- Ne pas utiliser de queues de cochon.

**AVIS!**

### ÉGALISATION DE POTENTIEL

**Risque de rafales/transitoires lorsque le potentiel de la terre entre le variateur de fréquence et le système de commande est différent. Installer des câbles d’égalisation entre les composants du système. Section de câble recommandée : 16 mm² (6 AWG).**

<span id="page-19"></span>

## 4.4 Schéma de câblage

Cette section décrit le câblage du variateur de fréquence.

![](_img/p0019-05.png){width=639px}

![](_img/p0019-06.png){width=263px}

*Illustration 4.2 Dessin schématique du câblage de base*

### A = analogique, D = digitale

- 1) Le hacheur de freinage intégré n'est disponible que sur les unités triphasées.

- 2) La borne 53 peut également servir d'entrée digitale.

- 3) Le commutateur S801 (borne du bus) peut être utilisé pour permettre la terminaison sur le port RS485 (bornes 68 et 69).

- 4) Se reporter au chapitre 6 Safe Torque Off (STO) pour le câblage adéquat de la fonction STO.

- 5) Le variateur de fréquence S2 (monophasé 200-240 V) ne prend pas en charge l'application de répartition de la charge.

- 6) La tension maximale est de 17 V pour la borne 27 utilisée comme sortie analogique.

<span id="page-20"></span>

![](_img/p0020-03.png){width=39px}

![](_img/p0020-04.png){width=649px}

**Illustration 4.3 Raccordement électrique typique**

<span id="page-21"></span>

## 4.5 Accès

- Retirer le couvercle à l'aide d'un tournevis. Voir l’Illustration 4.4.

![](_img/p0021-05.png){width=109px}

![](_img/p0021-06.png){width=6px}

**Illustration 4.4 Accès aux câbles de commande**

## 4.6 Raccordement du moteur

**AVERTISSEMENT**

### TENSION INDUITE

**La tension induite des câbles du moteur de sortie acheminés ensemble peut charger les condensateurs de l'équipement, même lorsque ce dernier est hors tension et verrouillé. Le fait de ne pas acheminer les câbles du moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner la mort ou des blessures graves.**

- Acheminer séparément les câbles du moteur de sortie.

- Utiliser des câbles blindés.

- Respecter les réglementations locales et nationales pour les sections de câble. Pour les sections de câble maximales, voir le

   - chapitre 9.1 Données électriques.

- Respecter les exigences de câblage spécifiées par le fabricant du moteur.

- Des caches amovibles pour câbles moteur ou des panneaux d'accès sont prévus en bas des unités IP21/de type 1.

- Ne pas câbler un dispositif d'amorçage ou à pôles commutables (p. ex. un moteur Dahlander ou un moteur à bagues à induction) entre le variateur de fréquence et le moteur.

### Procédure

1. Dénuder une section de l’isolation extérieure du câble.

2. Placer le fil dénudé sous l'étrier de serrage afin d'établir une fixation mécanique et un contact électrique entre le blindage de câble et la terre.

3. Relier le câble de terre à la borne de mise à la terre la plus proche conformément aux instructions de mise à la terre fournies au chapitre 4.3 Mise à la terre. Voir l’Illustration 4.5.

4. Raccorder le câblage du moteur triphasé aux bornes 96 (U), 97 (V) et 98 (W) comme indiqué sur l'Illustration 4.5.

5. Serrer les bornes en respectant les informations fournies dans le chapitre 9.7 Couples de serrage des raccords.

![](_img/p0021-25.png){width=292px}

![](_img/p0021-27.png){width=141px}

**Illustration 4.5 Raccordement du moteur**

Le raccordement du secteur et du moteur, et la mise à la terre des variateurs de fréquence monophasés et triphasés sont représentés sur l'Illustration 4.6, l'Illustration 4.7 et l'Illustration 4.8 respectivement. Les configurations réelles peuvent varier selon les types d'unités et les équipements optionnels.

<span id="page-22"></span>

**Illustration 4.6 Mise à la terre et raccordement du secteur et du moteur des unités monophasées**

![](_img/p0022-04.png){width=8px}

![](_img/p0022-05.png){width=289px}

![](_img/p0022-06.png){width=8px}

**Illustration 4.8 Mise à la terre et raccordement du secteur et du moteur des unités triphasées (K4, K5)**

## 4.7 Raccordement au secteur CA

![](_img/p0022-09.png){width=8px}

- Dimensionner les câbles selon le courant d'entrée du variateur de fréquence. Pour les sections de câble maximales, consulter le chapitre 9.1 Données électriques.

- Respecter les réglementations locales et nationales pour les sections de câble.

### Procédure

1. Brancher les câbles de puissance d'entrée CA aux bornes N et L pour les unités monophasées (voir l'Illustration 4.6) ou aux bornes L1, L2 et L3 pour les unités triphasées (voir l'Illustration 4.7).

2. En fonction de la configuration de l'équipement, relier l'alimentation d'entrée aux bornes d'entrée du secteur ou à un sectionneur d'entrée.

3. Relier le câble à la terre conformément aux instructions de mise à la terre fournies au chapitre 4.3 Mise à la terre.

**Illustration 4.7 Mise à la terre et raccordement du secteur et du moteur des unités triphasées (K1, K2, K3)**

4. Lorsque l'alimentation provient d'une source secteur isolée (secteur IT ou triangle isolé de la terre) ou d'un secteur TT/TN-S avec triangle mis à la terre, s'assurer que la vis du filtre RFI est ôtée, afin d'éviter tout dommage au circuit intermédiaire et de réduire les courants à effet de masse selon la norme CEI 61800-3 (voir l'Illustration 9.2, la vis du filtre RFI se situe sur le côté du variateur de fréquence).

<span id="page-23"></span>

## 4.8 Câblage de commande

### 4.8.1 Types de bornes de commande

L'Illustration 4.9 montre les connecteurs amovibles du variateur de fréquence. Les fonctions des bornes et leurs réglages par défaut sont résumés dans le Tableau 4.1 et le Tableau 4.2.

![](_img/p0023-06.png){width=221px}

![](_img/p0023-07.png){width=175px}

**Illustration 4.9 Emplacement des bornes de commande**

![](_img/p0023-09.png){width=285px}

**Illustration 4.10 Numéros des bornes**

Voir le chapitre 9.6 Entrée/sortie de commande et données de commande pour avoir des précisions sur les valeurs nominales des bornes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="4"><strong>E/S digitales, E/S impulsions, codeur</strong></td></tr>
<tr><td>12, 13</td><td>–</td><td>+24 V CC</td><td>Tension d'alimen-tation 24 V CC. Le courant de sortie maximal est de 100 mA pour toutes les charges de 24 V.</td></tr>
<tr><td>18</td><td>Paramétre 5-10 E.digit.born.18</td><td>[8] Démarrage</td><td rowspan="2">Entrées digitales.</td></tr>
<tr><td>19</td><td>Paramétre 5-11 E.digit.born.19</td><td>[10] Inversion</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>27</td><td>Paramétre 5-01 Mode born.27 Paramétre 5-12 E.digit.born.27 Paramétre 5-30 S.digit.born.27</td><td>Entrée digitale [2] Lâchage Sortie digitale [0] Inactif</td><td>Peut être sélectionné pour une entrée ou une sortie digitale, ou une sortie impulsions. Le réglage par défaut est entrée digitale.</td></tr>
<tr><td>29</td><td>Paramétre 5-13 E.digit.born.29</td><td>[14] Jogging</td><td>Entrée digitale.</td></tr>
<tr><td>32</td><td>Paramétre 5-14 E.digit.born.32</td><td>[0] Inactif</td><td rowspan="2">Entrée digitale, codeur 24 V. La borne 33 peut également servir d'entrée impulsions.</td></tr>
<tr><td>33</td><td>Paramétre 5-15 E.digit.born.33</td><td>[0] Inactif</td></tr>
<tr><td>37, 38</td><td>–</td><td>STO</td><td>Entrées de sécurité fonctionnelle.</td></tr>
<tr><td colspan="4"><strong>Entrées/sorties analogiques</strong></td></tr>
<tr><td>42</td><td>Paramétre 6-91 Sortie ANA borne 42</td><td>[0] Inactif</td><td>Sortie analogique programmable. Le signal analogique est de 0-20 mA ou 4-20 mA à un maximum de<br>500 Ω. Peut aussi être conﬁguré comme sorties digitales.</td></tr>
<tr><td>50</td><td>–</td><td>+10 V CC</td><td>Tension d'alimen-tation analogique de 10 V CC. Un maximum de<br>15 mA est généra-lement utilisé pour un potentiomètre ou une thermistance.</td></tr>
<tr><td>53</td><td>Groupe de paramètres 6-1* Entrée ANA 53</td><td>–</td><td>Entrée analogique. Seul le mode tension est pris en charge. Peut également être utilisé comme entrée digitale.</td></tr>
<tr><td>54</td><td>Groupe de paramètres 6-2* Entrée ANA 54</td><td>–</td><td>Entrée analogique. Peut être sélectionnée pour le mode tension ou courant.</td></tr>
</table>
</div>

<span id="page-24"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>55</td><td>–</td><td>–</td><td>Commune aux entrées digitales et analogiques.</td></tr>
</table>
</div>

**Tableau 4.1 Description des bornes – Entrées/sorties digitales, Entrées/sorties analogiques**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="4"><strong>Communication série</strong></td></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Filtre RC intégré pour le blindage des câbles. UNIQUEMENT pour la connexion du blindage en cas de problèmes de CEM.</td></tr>
<tr><td>68 (+)</td><td>Groupe de paramètres 8-3* FC Port Settings</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur de carte de commande est fourni pour la résistance de la terminaison.</td></tr>
<tr><td>69 (-)</td><td>Groupe de paramètres 8-3* FC Port Settings</td><td>–</td></tr>
<tr><td colspan="4"><strong>Relais</strong></td></tr>
<tr><td>01, 02, 03</td><td>Paramétre 5-40 Fonction relais</td><td>[1] Comm.prete</td><td>Sortie relais en forme de C. Ces relais se trouvent à diﬀérents emplacements en fonction de la conﬁguration du variateur de fréquence et de sa taille. Utilisable pour une tension CA ou CC et des charges résistives ou inductives.</td></tr>
</table>
</div>

**Tableau 4.2 Description des bornes – Communication série**

### 4.8.2 Câblage vers les bornes de commande

Les connecteurs des bornes de commande peuvent être débranchés du variateur de fréquence pour faciliter l'installation, comme indiqué sur l'Illustration 4.9.

Pour plus d'informations sur le câblage de la fonction STO, se reporter au chapitre 6 Safe Torque Off (STO).

**AVIS!**

**Raccourcir au maximum les câbles de commande et les séparer des câbles de puissance élevée afin de minimiser les interférences.**

1. Desserrer les vis pour les bornes.

2. Insérer les câbles de commande avec manchon dans les fentes.

3. Serrer les vis pour les bornes.

4. S'assurer que le contact est bien établi et n'est pas desserré. Un câblage de commande mal serré peut être source de pannes ou d'un fonctionnement non optimal.

Voir le chapitre 9.5 Spécifications du câble sur les tailles de câble des bornes de commande et le chapitre 7 Exemples d'applications sur les raccordements typiques des câbles de commande.

### 4.8.3 Activation du fonctionnement du moteur (borne 27)

Un cavalier est nécessaire entre la borne 12 (ou 13) et la borne 27 pour que le variateur de fréquence fonctionne si les valeurs de programmation d'usine par défaut sont utilisées.

- La borne d’entrée digitale 27 est conçue pour recevoir un ordre de verrouillage externe de 24 V CC.

- Si aucun dispositif de verrouillage n’est utilisé, installer un cavalier entre la borne de commande 12 (recommandée) ou 13 et la borne 27. Le cavalier fournit un signal 24 V interne sur la borne 27.

- Uniquement pour le GLCP : lorsque la ligne d'état en bas du LCP affiche ROUE LIBRE DISTANTE AUTO, ceci indique que l'unité est prête à fonctionner, mais qu'il lui manque un signal d'entrée sur la borne 27.

<span id="page-25"></span>

**AVIS!**

### INCAPABLE DE DÉMARRER

**Le variateur de fréquence ne peut pas fonctionner sans signal à la borne 27 à moins que la borne 27 ne soit reprogrammée.**

### 4.8.4 Commande de frein mécanique

**Dans les applications de levage/abaissement, il est nécessaire de commander un frein électromécanique.**

- Contrôler le frein à l'aide d'une sortie relais ou d'une sortie digitale (borne 27).

## 4 4

- La sortie doit rester fermée (hors tension) pendant tout le temps où le variateur de fréquence n'est pas capable de maintenir le moteur en veille, p. ex. à cause d'une charge trop lourde.

- Sélectionner [32] Ctrl frein mécanique dans le groupe de paramètres 5-4* Relais pour les applications dotées d'un frein électromécanique.

- Le frein est relâché lorsque le courant du moteur dépasse la valeur réglée au paramétre 2-20 Activation courant frein.

- Le frein est serré lorsque la fréquence de sortie est inférieure à la fréquence définie au paramétre 2-22 Activation vit. Frein[Hz] et seulement si le variateur de fréquence exécute un ordre d'arrêt.

Si le variateur de fréquence est dans une des situations suivantes, le frein mécanique se ferme immédiatement.

- En mode alarme.

- En situation de surtension.

- La fonction STO est activée.

- Un ordre de roue libre est émis.

<span id="page-26"></span>

![](_img/p0026-03.png){width=604px}

![](_img/p0026-04.png){width=10px}

2) Only support in some products.

**Illustration 4.11 Frein mécanique**

Le variateur de fréquence n'est pas un dispositif de sécurité. Il incombe au concepteur du système d'intégrer des dispositifs de sécurité conformément aux réglementations nationales relatives aux grues et aux systèmes de levage.

![](_img/p0026-08.png){width=305px}

**Illustration 4.12 Connexion du frein mécanique au variateur de fréquence**

<span id="page-27"></span>

### 4.8.5 Communication de données par USB

![](_img/p0027-04.png){width=282px}

![](_img/p0027-05.png){width=7px}

![](_img/p0027-06.png){width=305px}

**Illustration 4.14 Schéma de câblage de la communication série**

![](_img/p0027-08.png){width=170px}

*Illustration 4.13 Liste de bus réseau*

Lorsque le câble USB est débranché, le variateur de fréquence connecté par le port USB est supprimé de la liste de bus Réseau.

**AVIS!**

**Un bus USB ne permet ni réglage d'adresse ni configuration du nom de bus. Si plusieurs variateurs de fréquence sont connectés par USB, le nom du bus est automatiquement suivi du numéro suivant dans la liste de bus Réseau du Logiciel de programmation MCT 10. Le raccordement de plusieurs variateurs de fréquence par câble USB entraîne souvent la génération d'une exception et d'un plantage sur les ordinateurs sous Windows XP. Il est par conséquent recommandé de ne connecter qu'un seul variateur de fréquence par USB à l'ordinateur.**

### 4.8.6 Communication série RS485

Raccorder le câblage de la communication série RS485 aux bornes (+) 68 et (-) 69.

Pour un réglage de base de la communication série, sélectionner les éléments suivants :

1. Type de protocole au paramétre 8-30 Protocole.

2. Adresse du variateur de fréquence au paramétre 8-31 Adresse.

3. Vitesse de transmission au paramétre 8-32 Vit. transmission.

Deux protocoles de communication sont intégrés au variateur de fréquence. Respecter les exigences de câblage spécifiées par le fabricant du moteur.

- Danfoss FC.

- Modbus RTU.

Les fonctions peuvent être programmées à distance à l'aide du logiciel de protocole et de la connexion RS485 ou dans le groupe de paramètres 8-** Comm. and Options.

La sélection d'un protocole de communication spécifique modifie de nombreux réglages de paramètres par défaut pour s'adapter aux spécifications du protocole et rend disponibles des paramètres spécifiques au protocole supplémentaires.

- Un câble de communication série blindé est recommandé.

- Consulter le chapitre 4.3 Mise à la terre pour réaliser correctement la mise à la terre.

<span id="page-28"></span>

## 4.9 Liste de contrôle avant l'installation

Avant de terminer l’installation de l’unité, inspecter l’ensemble de l’installation de la façon décrite dans le Tableau 4.3. Cocher les éléments une fois l’inspection finie.

|**À inspecter**|**Description**<br>☑|
|---|---|
|Équipement<br>auxiliaire|**•** <sup>Rechercher les équipements auxiliaires, commutateurs, sectionneurs ou fusibles d'entrée/disjoncteurs qui</sup><br>peuvent se trouver du côté de la puissance d'entrée du variateur de fréquence ou du côté sortie du<br>moteur. S’assurer qu’ils sont prêts pour une exploitation à plein régime.<br>**•** <sup>Vérifier la fonction et l'installation des capteurs utilisés pour le signal de retour vers le variateur de</sup><br>fréquence.<br>**•** <sup>Retirer les condensateurs de correction du facteur de puissance du ou des moteur(s).</sup><br>**•** <sup>Ajuster les condensateurs de correction du facteur de puissance du côté secteur et s'assurer qu'ils sont</sup><br>atténués.|
|Passage des câbles|**•** <sup>Vérifier que les câbles du moteur et les câbles de commande sont séparés, blindés ou placés dans 3</sup><br>conduits métalliques distincts pour obtenir une isolation des interférences haute fréquence.|
|Câblage de<br>commande|**•** <sup>Rechercher d’éventuels fils cassés ou endommagés et des branchements desserrés.</sup><br>**•** <sup>Vérifier que le câblage de commande est isolé de l'alimentation et du câble moteur pour l'immunité au</sup><br>bruit.<br>**•** <sup>Vérifier la source de tension des signaux si nécessaire.</sup><br>L'utilisation de câble blindé ou de paire torsadée est recommandée. Vérifier que le blindage est correctement<br>terminé.|
|Dégagement pour<br>le refroidissement|**•** <sup>Veiller à ce que le dégagement en haut et en bas soit adéquat pour assurer la circulation de l'air à des fins</sup><br>de refroidissement. Voir lechapitre 3.3 Installation.|
|Conditions<br>ambiantes|**•** <sup>Vérifier que les critères des conditions ambiantes sont respectés.</sup>|
|Fusibles et<br>disjoncteurs|**•** <sup>Vérifier que les fusibles et les disjoncteurs sont adaptés.</sup><br>**•** <sup>Vérifier que tous les fusibles sont correctement insérés et en bon état et que tous les disjoncteurs sont en</sup><br>position ouverte.|
|Mise à la terre|**•** <sup>Vérifier que les mises à la terre sont suffisantes, étanches et exemptes d'oxydation.</sup><br>**•** <sup>Il ne faut pas mettre à la terre vers un conduit, ni monter le panneau arrière sur une surface métallique.</sup>|
|Câble de puissance<br>d’entrée et de sortie|**•** <sup>Rechercher d’éventuelles connexions desserrées.</sup><br>**•** <sup>Vérifier que les câbles moteur et secteur passent par des conduits ou des câbles blindés séparés.</sup>|
|Intérieur du<br>panneau|**•** <sup>Vérifier que l’intérieur de l’unité est exempt de saletés, de particules métalliques, d’humidité et de</sup><br>corrosion.<br>**•** <sup>Vérifier que l'unité est montée sur une surface métallique non peinte.</sup>|
|Commutateurs|**•** <sup>Vérifier que les paramètres du commutateur et du sectionneur sont réglés correctement.</sup>|
|Vibration|**•** <sup>Vérifier que l'unité est montée solidement ou que des supports amortisseurs sont utilisés si nécessaire.</sup><br>**•** <sup>Rechercher tout niveau de vibrations inhabituel.</sup>|

**Tableau 4.3 Liste de contrôle avant l'installation**

**ATTENTION**

### DANGER POTENTIEL EN CAS DE PANNE INTERNE

**Risque de blessure si le variateur de fréquence n'est pas fermé correctement.**

- **Avant d'appliquer de la puissance, s'assurer que tous les caches de sécurité sont en place et fermement fixés.**

<span id="page-29"></span>
