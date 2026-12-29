# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans ce document :

**AVERTISSEMENT**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures graves ou le décès.**

**ATTENTION**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures superficielles à modérées. Ce signe peut aussi être utilisé pour mettre en garde contre des pratiques non sûres.**

**AVIS!**

**Indique des informations importantes, y compris des situations qui peuvent entraîner des dégâts matériels.**

## 2.2 Personnel qualifié

Un transport, un stockage, une installation, une exploitation et une maintenance corrects et fiables sont nécessaires au fonctionnement en toute sécurité et sans problème du variateur de fréquence. Seul du personnel qualifié est autorisé à installer ou utiliser cet équipement.

Par définition, le personnel qualifié est un personnel formé, autorisé à installer, mettre en service et maintenir l'équipement, les systèmes et les circuits conformément aux lois et aux réglementations en vigueur. En outre, il doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce document.

## 2.3 Précautions de sécurité

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs de fréquence contiennent des tensions élevées lorsqu'ils sont reliés à l'alimentation secteur CA. Le non-respect de cette instruction peut entraîner la mort ou des blessures graves.**

- **L'installation, le démarrage et la maintenance doivent être effectués uniquement par du personnel qualifié.**

**AVERTISSEMENT**

#### DÉMARRAGE IMPRÉVU

**Lorsque le variateur de fréquence est relié au secteur, le moteur peut démarrer à tout moment, ce qui peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre du bus série, un signal de référence d'entrée, via le LCP ou après la suppression d'une condition de panne.**

**1. Déconnecter le variateur de fréquence du secteur si la sécurité des personnes l'exige, afin d'éviter un démarrage imprévu du moteur.**

**2. Appuyer sur [Off] sur le LCP, avant de programmer les paramètres.**

**3. Le variateur de fréquence, le moteur et tous les équipements entraînés doivent être fonctionnels lorsque le variateur est raccordé au secteur.**

<span id="page-16"></span>

**AVERTISSEMENT**

#### TEMPS DE DÉCHARGE

**Le variateur de fréquence contient des condensateurs dans le circuit intermédiaire qui peuvent rester chargés même lorsque le variateur de fréquence n'est plus alimenté. Le non-respect du temps d'attente spécifié après la mise hors tension avant un entretien ou une réparation peut entraîner le décès ou des blessures graves.**

**1. Arrêter le moteur.**

**2. Déconnecter le secteur CA, tous les moteurs à aimant permanent et toutes les alimentations à distance du circuit CC y compris les batteries de secours, les alimentations sans interruption et les connexions du circuit CC aux autres variateurs de fréquence.**

**3. Attendre que les condensateurs soient complètement déchargés avant de procéder à un entretien ou à une réparation. Le temps d'attente est indiqué dans le Tableau 2.1.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Tension [V]</strong></th><th colspan="3"><strong>Temps d'attente minimum (minutes)</strong></th></tr>
<tr><td><strong>4</strong></td><td><strong>7</strong></td><td><strong>15</strong></td></tr>
<tr><td>200-240</td><td>0,25-3,7 kW</td><td></td><td>5,5-37 kW</td></tr>
<tr><td>380-500</td><td>0,25-7,5 kW</td><td></td><td>11-75 kW</td></tr>
<tr><td>525-600</td><td>0,75-7,5 kW</td><td></td><td>11-75 kW</td></tr>
<tr><td>525-690</td><td></td><td>1,5-7,5 kW</td><td>11-75 kW</td></tr>
<tr><td colspan="4">Une haute tension peut être présente même lorsque les voyants d'avertissement sont éteints.</td></tr>
</table>
</div>

**Tableau 2.1 Temps de décharge**

**AVERTISSEMENT**

#### DANGERS LIÉS À L'ÉQUIPEMENT

**Tout contact avec les arbres tournants et les matériels électriques peut entraîner des blessures graves voire mortelles.**

- **L'installation, le démarrage et la maintenance doivent être effectués par du personnel qualifié uniquement.**

- **Veiller à ce que tous les travaux électriques soient conformes aux réglementations électriques locales et nationales.**

- **Suivre les procédures décrites dans ce manuel.**

**ATTENTION**

#### FONCTIONNEMENT EN MOULINET

**La rotation imprévue des moteurs à magnétisation permanente expose à un risque de blessures et de dégâts matériels.**

- **Vérifier que les moteurs à magnétisation permanente sont bien bloqués afin d'empêcher toute rotation imprévue.**

**ATTENTION**

**DANGER POTENTIEL EN CAS DE PANNE INTERNE Risque de blessure si le variateur de fréquence n'est pas fermé correctement.**

- **Avant d'appliquer de la puissance, s'assurer que tous les caches de sécurité sont en place et fermement fixés.**

**AVERTISSEMENT**

#### RISQUE DE COURANT DE FUITE

**Les courants de fuite à la terre dépassent 3,5 mA. Le fait de ne pas mettre le variateur de fréquence à la terre peut entraîner le décès ou des blessures graves.**

- **Veiller à la mise à la terre correcte de l'équipement par un installateur électrique certifié.**

<span id="page-17"></span>
