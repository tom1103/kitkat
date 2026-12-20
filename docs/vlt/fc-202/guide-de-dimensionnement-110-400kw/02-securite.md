# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans ce manuel :

**AVERTISSEMENT**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures graves ou le décès.**

**ATTENTION**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures superficielles à modérées. Ce signe peut aussi être utilisé pour mettre en garde contre des pratiques non sûres.**

## 2.3 Précautions de sécurité

**AVERTISSEMENT**

### HAUTE TENSION

**Les variateurs contiennent des tensions élevées lorsqu'ils sont reliés à l'alimentation secteur CA, à l'alimentation CC, à la répartition de la charge ou à des moteurs à aimants permanents. La non-utilisation de personnel qualifié pour l'installation, le démarrage et la maintenance du variateur peut entraîner la mort ou des blessures graves.**

- **L'installation, le démarrage et la maintenance du variateur doivent être effectués uniquement par du personnel qualifié.**

**AVIS!**

**Fournit des informations importantes, notamment sur les situations qui peuvent entraîner des dégâts matériels.**

## 2.2 Personnel qualifié

Un transport, un stockage, une installation, une exploitation et une maintenance corrects et fiables sont nécessaires au fonctionnement en toute sécurité et sans problème du variateur. Seul du personnel qualifié est autorisé à installer ou utiliser cet équipement. Seul le personnel agréé est autorisé à entretenir et à réparer cet équipement.

Par définition, le personnel qualifié est un personnel formé, autorisé à installer, mettre en service et maintenir l’équipement, les systèmes et les circuits conformément aux lois et aux réglementations en vigueur. En outre, il doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce manuel.

Le personnel agréé regroupe le personnel qualifié qui a été formé par Danfoss à l'entretien de produits Danfoss.

**AVERTISSEMENT**

### DÉMARRAGE IMPRÉVU

**Lorsque le variateur est connecté au secteur CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d’entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre du bus de terrain, un signal de référence d’entrée à partir du LCP ou du LOP, par commande à distance à l’aide du Logiciel de programmation MCT 10 ou suite à la suppression d’une condition de panne.**

**Pour éviter un démarrage imprévu du moteur :**

- **Activer la touche [Off/Reset] sur le LCP avant de programmer les paramètres.**

- **Déconnecter le variateur du secteur.**

- **Câbler et assembler entièrement le variateur, le moteur et tous les équipements entraînés avant de connecter le variateur au secteur CA, à l’alimentation CC ou en répartition de la charge.**

<span id="page-10"></span>

**AVERTISSEMENT**

### TEMPS DE DÉCHARGE

**Le variateur contient des condensateurs dans le circuit intermédiaire qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints. Le non-respect du temps d’attente spécifié après la mise hors tension avant un entretien ou une réparation peut entraîner le décès ou des blessures graves.**

**AVERTISSEMENT**

### ROTATION MOTEUR IMPRÉVUE FONCTIONNEMENT EN MOULINET

**La rotation imprévue des moteurs à aimant permanent crée des tensions et peut charger l'appareil, ce qui pourrait entraîner la mort, des blessures ou des dommages matériels graves.**

   - **Vérifier que les moteurs à magnétisation permanente sont bien bloqués afin d'empêcher toute rotation imprévue.**

- **Arrêter le moteur.**

- **Déconnecter le secteur CA et les alimentations à distance du circuit intermédiaire, y compris les batteries de secours, les alimentations sans interruption et les connexions du circuit intermédiaire aux autres variateurs.**

- **Déconnecter ou verrouiller le moteur PM.**

- **Attendre que les condensateurs soient complètement déchargés. Le temps d’attente minimum est de 20 minutes.**

- **Avant tout entretien ou toute réparation, utiliser un dispositif de mesure de tension approprié pour s’assurer que les condensateurs sont complètement déchargés.**

**AVERTISSEMENT**

### RISQUE DE COURANT DE FUITE

**Les courants de fuite à la terre dépassent 3,5 mA. Le fait de ne pas mettre le variateur à la terre peut entraîner le décès ou des blessures graves.**

- **L’équipement doit être correctement mis à la terre par un installateur électrique certifié.**

**AVERTISSEMENT**

### DANGERS LIÉS À L’ÉQUIPEMENT

**Tout contact avec les arbres tournants et les matériels électriques peut entraîner des blessures graves voire mortelles.**

- **L’installation, le démarrage et la maintenance du variateur doivent être effectués par du personnel formé et qualifié uniquement.**

- **Veiller à ce que tous les travaux électriques soient conformes aux réglementations électriques locales et nationales.**

- **Suivre les procédures décrites dans ce manuel.**

**AVERTISSEMENT**

### DANGER DE PANNE INTERNE

**Dans certaines circonstances, une panne interne peut entraîner l'explosion d'un composant. Le fait de ne pas laisser le boîtier fermé et correctement verrouillé peut entraîner le décès ou des blessures graves.**

- **Ne pas utiliser le variateur avec la porte ouverte ou les panneaux enlevés.**

- **S'assurer que le boîtier est correctement fermé et verrouillé pendant le fonctionnement.**

**ATTENTION**

### SURFACES CHAUDES

**Le variateur contient des composants métalliques qui restent chauds même après la mise hors tension du variateur. Le non-respect du symbole de température élevée (triangle jaune) sur le variateur peut entraîner des brûlures graves.**

- **Garder à l’esprit que les composants internes, tels que les barres omnibus, peuvent être extrêmement chauds même après la mise hors tension du variateur.**

- **Les zones extérieures marquées par le symbole de température élevée (triangle jaune) sont chaudes pendant l’utilisation du variateur et immédiatement après sa mise hors tension.**

**AVIS!**

### OPTION DE SÉCURITÉ BLINDAGE SECTEUR

**Une option de blindage secteur est disponible pour les boîtiers de protection IP21/IP54 (type 1/type 12). Le blindage secteur est un cache installé dans le boîtier en guise de protection contre le contact involontaire avec les bornes d’alimentation, conformément à BGV A2, VBG 4.**

<span id="page-11"></span>
