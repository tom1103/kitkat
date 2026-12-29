# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans ce manuel :

## D A N G E R

Indique une situation dangereuse qui, si elle n’est pas évitée, entraînera des blessures graves ou le décès.

## A V E R T I S S E M E N T

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures graves ou le décès.

## A T T E N T I O N

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures superficielles à modérées.

**R E M A R Q U E**

Indique un message de dégâts matériels.

## 2.2 Personnel qualifié

Un transport, un stockage, une installation, une exploitation et une maintenance corrects et fiables sont nécessaires au fonctionnement en toute sécurité et sans problème du démarreur progressif. Seul du personnel qualifié est autorisé à installer ou utiliser cet équipement.

Par définition, le personnel qualifié est un personnel formé, autorisé à installer, mettre en service et maintenir l’équipement, les systèmes et les circuits conformément aux lois et aux réglementations en vigueur. En outre, il doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce manuel.

## 2.3 Précautions de sécurité

Les mesures de sécurité ne peuvent pas couvrir toutes les causes potentielles de dommages matériels, mais peuvent mettre en évidence les causes courantes de dommages. Il incombe à l’installateur de :

- lire et comprendre toutes les instructions de ce manuel avant d’installer, d’utiliser ou d’entretenir cet équipement ;

- respecter les bonnes pratiques électriques, notamment en ayant recours à un équipement de protection individuelle approprié ;

- demander conseil avant d’utiliser cet équipement d’une manière autre que celle décrite dans ce manuel.

## R E M A R Q U E

L’entretien du VLT® Soft Starter MCD 600 ne peut être réalisé par l’utilisateur. L’entretien de l’unité ne doit être réalisé que par du personnel d’entretien agréé. Toute altération non autorisée de l’unité entraînera l’annulation la garantie du produit.

**A V E R T I S S E M E N T**

#### RISQUE DE CHOC ÉLECTRIQUE

Le démarreur progressif contient des tensions dangereuses lorsqu’il est relié à la tension secteur. L’installation électrique doit uniquement être faite par un électricien qualifié. Toute installation incorrecte du moteur ou du démarreur progressif risque d’endommager l’appareil et de causer des blessures graves voire mortelles. Respecter les règles contenues dans ce manuel et les codes de sécurité électriques locaux.

- Modèles MCD5-0360C à MCD5-1600C : considérer que la barre omnibus et le dissipateur de chaleur sont sous tension dès que l’unité est reliée au secteur (notamment lorsque le démarreur progressif est arrêté ou en attente d’un ordre).

<span id="page-12"></span>

![](_img/p0012-03.png){width=68px}

## A V E R T I S S E M E N T

#### MISE À LA TERRE CORRECTE

Il incombe à l’installateur du démarreur progressif d’assurer une mise à la terre et une protection du circuit de dérivation correctes, conformément aux réglementations de sécurité électrique locales. Ne pas mettre à la terre correctement et ne pas protéger le circuit de dérivation peut entraîner la mort, des blessures corporelles ou des dommages matériels.

- Déconnecter le démarreur progressif de la tension secteur avant d’entreprendre toute réparation.

## A V E R T I S S E M E N T

#### DÉMARRAGE IMPRÉVU

Lorsque le démarreur progressif est connecté au secteur CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération de maintenance ou des travaux de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre de bus de terrain, un signal de référence d’entrée, à partir du LCP ou suite à la suppression d’une condition de panne.

   - Activer la touche [Off/Reset] sur le LCP avant de programmer les paramètres.

- Déconnecter le démarreur progressif du secteur.

- Câbler et assembler entièrement le démarreur progressif, le moteur et tous les équipements entraînés avant de connecter le démarreur progressif au secteur CA, à l’alimentation CC ou en répartition de la charge.

- Adapter l’alimentation au démarreur progressif à l’aide d’un commutateur isolant et d’un dispositif de coupure (p. ex. : un contacteur de puissance) pouvant être commandés par l’intermédiaire d’un système de sécurité externe (p. ex. : un arrêt d’urgence ou un détecteur de défaut).

## A T T E N T I O N

#### CORRECTION DU FACTEUR DE PUISSANCE

La connexion des condensateurs de correction du facteur de puissance sur le côté sortie endommagera le démarreur progressif.

- Ne pas relier de condensateurs de correction du facteur de puissance à la sortie du démarreur progressif. En cas d’utilisation d’une correction statique du facteur de puissance, celle-ci doit être branchée du côté alimentation du démarreur progressif.

## A T T E N T I O N

#### COURT-CIRCUIT

Le VLT® Soft Starter MCD 600 n’est pas protégé contre les courts-circuits.

- En cas de surcharge grave ou de court-circuit, le fonctionnement du MCD 600 doit être entièrement testé par un technicien service agréé.

## A T T E N T I O N

#### DOMMAGES MÉCANIQUES CAUSÉS PAR UN REDÉMARRAGE INATTENDU

Le moteur peut redémarrer une fois les problème à l’origine de l’arrêt résolus, ce qui peut être dangereux pour certaines machines ou installations.

- S'assurer que des dispositions appropriées sont prises pour empêcher le redémarrage après un arrêt non programmé du moteur.

<span id="page-13"></span>

![](_img/p0013-02.png){width=68px}

### Manuel d’utilisation

## A V E R T I S S E M E N T

#### SÉCURITÉ DU PERSONNEL

Le démarreur progressif n’est pas un dispositif de sécurité et ne permet pas l’isolation électrique ou la déconnexion de l’alimentation.

- Si une isolation est nécessaire, le démarreur progressif doit être muni d’un contacteur principal.

- La sécurité du personnel ne doit pas reposer sur les fonctions de démarrage et d’arrêt. Tout défaut de l’alimentation secteur, du raccordement du moteur ou des composants électroniques du démarreur progressif peut entraîner des démarrages ou des arrêts du moteur.

- En cas de panne des pièces électroniques du démarreur progressif, un moteur arrêté peut démarrer. Une panne temporaire de l’alimentation secteur ou une interruption du raccordement du moteur peut également entraîner le démarrage d’un moteur arrêté.

- Pour assurer la sécurité du matériel et du personnel, commander le dispositif d’isolation via un système de sécurité externe.

## R E M A R Q U E

- Avant de modifier le réglage d’un paramètre, enregistrer le réglage du paramètre actuel dans un fichier en utilisant le logiciel PC ou la fonction « Enreg. Réglages ».

## R E M A R Q U E

- Utiliser la fonction de démarrage automatique avec précaution. Lire toutes les remarques relatives au démarrage automatique avant utilisation.

### Avis de non-responsabilité

Les exemples et les schémas sont inclus dans ce manuel uniquement à des fins d'illustration. Les informations contenues dans le présent manuel peuvent être modifiées à tout moment et sans préavis. Aucune responsabilité ne pourra être acceptée pour les dommages directs, indirects ou consécutifs, dérivés de l'utilisation ou de l'application de cet équipement.

<span id="page-14"></span>

![](_img/p0014-03.png){width=68px}
