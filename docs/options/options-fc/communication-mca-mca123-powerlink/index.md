# MCA123 Powerlink

```{admonition} Document d'origine
:class: note

- **Gamme** : Options FC
- **Type** : Fiche technique
- **Langue** : Français
- **Pages** : 62
- **PDF officiel Danfoss** : <https://assets.danfoss.com/documents/latest/276804/document.pdf>
```

## Couverture et informations

<span id="page-1"></span>

![](_img/p0001-01.png){width=159px}

### Manuel d'utilisation MCA 123 POWERLINK

![](_img/p0001-03.png){width=794px}

<span id="page-2"></span>

<span id="page-3"></span>

### Sécurité

### Note de sécurité

### Droits d'auteur, limitation de responsabilité et droits de révision

La présente publication contient des informations propriétaires de Danfoss. En acceptant et en utilisant ce manuel, l'utilisateur accepte que les informations contenues dans ledit manuel soient seulement utilisées pour faire fonctionner l'équipement de Danfoss ou l'équipement provenant d'autres fournisseurs, à condition que cet équipement ait pour objectif la communication avec l'équipement de Danfoss sur une liaison de communication série. Cette publication est protégée par les lois de Copyright danoises ainsi que par celles de la plupart des autres pays.

Danfoss ne garantit en aucune manière qu'un logiciel produit selon les instructions fournies dans le présent manuel fonctionne correctement dans n'importe quel environnement physique, matériel ou logiciel.

Même si Danfoss a testé et révisé la documentation présente dans ce manuel, Danfoss n'apporte aucune garantie ni déclaration, expresse ou implicite, relative à la présente documentation, y compris quant à sa qualité, ses performances ou sa conformité vis-à-vis d'un objectif particulier.

En aucun cas, Danfoss ne pourra être tenue pour responsable de dommages consécutifs, accidentels, spéciaux, indirects ou directs provenant de l'utilisation ou de l'incapacité à utiliser des informations contenues dans ce manuel, même si la société est au courant que de tels dommages puissent survenir. En particulier, Danfoss ne peut être tenue pour responsable de tous les coûts, y compris mais sans s'y limiter, tous ceux issus d'une perte de bénéfices ou de revenus, d'une perte ou de dommages causés à un équipement, d'une perte de logiciels, d'une perte de données, du coût de remplacement de ceux-ci ou de toute plainte émise par des tierces parties.

##AVERTISSEMENT

### HAUTE TENSION

La tension dans le variateur de fréquence est dangereuse lorsque l'appareil est relié au secteur. Toute installation incorrecte du moteur, du variateur de fréquence ou du bus de terrain risque d'endommager l'appareil et de provoquer des blessures graves ou mortelles. Se conformer donc aux instructions de ce manuel et aux réglementations de sécurité locales et nationales.

### Réglementations de sécurité

1. L'alimentation électrique du variateur de fréquence doit impérativement être coupée avant toute réparation. S'assurer que l'alimentation secteur est bien coupée et que le temps nécessaire s'est écoulé avant de déconnecter les bornes du moteur et du secteur.

2. La commande OFF du bus série ne coupe pas l'alimentation électrique du matériel et ne doit en aucun cas être utilisée comme interrupteur de sécurité.

3. Une mise à la terre de protection adéquate de l'équipement doit être effectuée afin de protéger l'utilisateur contre la tension d'alimentation et le moteur contre les surcharges, conformément aux réglementations locales et nationales en vigueur.

4. Les courants de fuite à la terre sont supérieurs à 3,5 mA.

5. Ne pas déconnecter les bornes d'alimentation du moteur et du secteur lorsque le variateur de fréquence est connecté au secteur. S'assurer que l'alimentation secteur est bien coupée et que le temps nécessaire s'est écoulé avant de déconnecter les bornes du moteur et du secteur.

Danfoss se réserve le droit de réviser cette publication à tout moment et d'apporter des modifications à son contenu sans notification préalable ni obligation d'informer les précédents utilisateurs de ces révisions ou changements.

On suppose que tous les dispositifs sont installés derrière un pare-feu qui filtre les paquets et que l'environnement a mis en place des restrictions sur le logiciel qui peuvent fonctionner dans le pare-feu. Tous les nœuds sont considérés comme « sécurisés ».

<span id="page-4"></span>

### Avertissement vis-à-vis des démarrages imprévus

1. Le moteur peut être stoppé à l'aide des commandes de bus lorsque le variateur de fréquence est relié au secteur. Ces fonctions d'arrêt NE protègent PAS contre les démarrages imprévus.

2. Le moteur risque de se mettre en marche lors de la programmation des paramètres.

3. Des pannes électroniques du variateur de fréquence,

   - une surcharge temporaire,

   - des pannes de secteur, ou

   - un raccordement défectueux du moteur

peuvent provoquer un démarrage imprévu.

##AVERTISSEMENT

### DANGER ÉLECTRIQUE

Tout contact avec les parties électriques, même après la mise hors tension de l'appareil, peut causer des blessures graves ou mortelles.

<span id="page-5"></span>

<span id="page-6"></span>

<span id="page-7"></span>

## Sommaire

```{toctree}
:maxdepth: 2

01-introduction
02-installation
03-methode-de-configuration
04-configurer-le-maitre
05-comment-controler-le-variateur-de-frequence
06-plage-du-profil-de-communication
07-parametres
08-exemples-d-applications
09-depannage
```
