# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans ce document :

**AVERTISSEMENT**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures graves ou le décès.**

**ATTENTION**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures superficielles à modérées. Ce signe peut aussi être utilisé pour mettre en garde contre des pratiques non sûres.**

**AVIS!**

**Fournit des informations importantes, notamment sur les situations qui peuvent entraîner des dégâts matériels.**

## 2.2 Personnel qualifié

Un transport, un stockage, une installation, une exploitation et une maintenance corrects et fiables sont nécessaires au fonctionnement en toute sécurité et sans problème du variateur de fréquence. Seul du personnel qualifié est autorisé à installer ou utiliser cet équipement.

Par définition, le personnel qualifié est un personnel formé, autorisé à installer, mettre en service et maintenir l’équipement, les systèmes et les circuits conformément aux lois et aux réglementations en vigueur. En outre, il doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce manuel.

## 2.3 Précautions de sécurité

**AVERTISSEMENT**

### HAUTE TENSION

**Les variateurs de fréquence contiennent des tensions élevées lorsqu'ils sont reliés à l'alimentation secteur CA, à l'alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l'installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.**

- **L'installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.**

- **Avant tout entretien ou toute réparation, utiliser un dispositif de mesure de tension approprié pour s'assurer que le variateur de fréquence est complètement déchargé.**

**AVERTISSEMENT**

### DÉMARRAGE IMPRÉVU

**Lorsque le variateur de fréquence est connecté au secteur CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d'entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre du bus série, un signal de référence d'entrée, à partir du LCP, par commande à distance à l'aide du Logiciel de programmation MCT 10 ou suite à la suppression d'une condition de panne.**

**Pour éviter un démarrage imprévu du moteur :**

- **Déconnecter le variateur de fréquence du secteur.**

- **Activer la touche [Off/Reset] sur le LCP avant de programmer les paramètres.**

- **Câbler et assembler entièrement le variateur de fréquence, le moteur et tous les équipements entraînés avant de connecter le variateur de fréquence au secteur CA, à l'alimentation CC ou en répartition de la charge.**

<span id="page-12"></span>

**AVERTISSEMENT**

### TEMPS DE DÉCHARGE

**Le variateur de fréquence contient des condensateurs dans le circuit intermédiaire qui peuvent rester chargés même lorsque le variateur de fréquence n'est pas alimenté. Une haute tension peut être présente même lorsque les voyants d'avertissement sont éteints. Le nonrespect du temps d'attente spécifié après la mise hors tension avant un entretien ou une réparation peut entraîner le décès ou des blessures graves.**

- **Arrêter le moteur.**

- **Déconnecter le secteur CA et les alimentations à distance du circuit CC, y compris les batteries de secours, les alimentations sans interruption et les connexions du circuit CC aux autres variateurs de fréquence.**

**AVERTISSEMENT**

### DANGERS LIÉS À L'ÉQUIPEMENT

**Tout contact avec les arbres tournants et les matériels électriques peut entraîner des blessures graves voire mortelles.**

- **L'installation, le démarrage et la maintenance doivent être effectués par du personnel qualifié uniquement.**

- **Veiller à ce que tous les travaux électriques soient conformes aux réglementations électriques locales et nationales.**

- **Suivre les procédures décrites dans ce manuel.**

**ATTENTION**

### DANGER DE PANNE INTERNE

- **Déconnecter ou verrouiller les moteurs PM.**

- **Attendre que les condensateurs soient complètement déchargés. Le temps d'attente minimum est indiqué dans le Tableau 2.1.**

- **Avant tout entretien ou toute réparation, utiliser un dispositif de mesure de tension approprié pour s'assurer que les condensateurs sont complètement déchargés.**

**Une panne interne dans le variateur de fréquence peut entraîner des blessures graves si le variateur de fréquence n’est pas correctement fermé.**

- **Avant d’appliquer de la puissance, s’assurer que tous les caches de sécurité sont en place et fermement fixés.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension [V]</strong></th><th><strong>Plage de puissance [kW (HP)]</strong></th><th><strong>Temps d'attente minimum (minutes)</strong></th></tr>
<tr><td>200–240</td><td>0,37–3,7 (0,5–5)</td><td>4</td></tr>
<tr><td rowspan="2">380–480</td><td>0,37–7,5 (0,5–10)</td><td>4</td></tr>
<tr><td>11–22 (15–30)</td><td>15</td></tr>
</table>
</div>

**Tableau 2.1 Temps de décharge**

**AVERTISSEMENT**

### RISQUE DE COURANT DE FUITE

**Les courants de fuite à la terre dépassent 3,5 mA. Le fait de ne pas mettre le variateur à la terre peut entraîner le décès ou des blessures graves.**

- **L'équipement doit être correctement mis à la terre par un installateur électrique certifié.**

<span id="page-13"></span>
