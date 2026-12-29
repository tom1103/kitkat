# 2.1 Sûreté

## 2.1.1 Note de sécurité

**AVERTISSEMENT**

**La tension dans le variateur de fréquence est dangereuse lorsque l'appareil est relié au secteur. Toute installation incorrecte du moteur, du variateur de fréquence ou du bus de terrain risque d'endommager l'appareil et de provoquer des blessures graves ou mortelles. Se conformer donc aux instructions de ce manuel et aux réglementations de sécurité locales et nationales.**

## Réglementations de sécurité

1. Déconnecter le variateur de fréquence du secteur avant toute réparation. S'assurer que l'alimentation secteur est bien coupée et que le temps nécessaire s'est écoulé avant de déconnecter les bornes du moteur et du secteur.

2. La touche [Stop/Reset] sur le LCP du variateur de fréquence ne déconnecte pas l'équipement du secteur et ne doit donc en aucun cas être utilisée comme interrupteur de sécurité.

3. Protéger la mise à la terre du matériel, l'utilisateur contre la tension d'alimentation et le moteur contre les surcharges, conformément aux réglementations locales et nationales.

4. Les courants de fuite à la terre sont supérieurs à 3,5 mA.

5. La protection contre la surcharge moteur est définie au par. 1-90 Protect. thermique mot.Pour obtenir cette fonction, régler le par. 1-90 Protect. thermique mot. sur la valeur [ETR Alarme] (valeur par défaut) ou la valeur [ETR Avertis.]. Remarque : cette fonction est initialisée à 1,16 x courant nominal du moteur et à la fréquence nominale du moteur. Pour le marché d'Amérique du Nord : les fonctions ETR assurent la protection de classe 20 contre la surcharge du moteur en conformité avec NEC.

6. Ne pas déconnecter les bornes d'alimentation du moteur et du secteur lorsque le variateur de fréquence est connecté au secteur. S'assurer que l'alimentation secteur est bien coupée et que le temps nécessaire s'est écoulé avant de déconnecter les bornes du moteur et du secteur.

7. Attention : le variateur de fréquence comporte d'autres alimentations de tension que L1, L2 et L3 lorsque la répartition de charge (connexion de circuit intermédiaire CC) et l'alimentation externe 24 V CC sont installées. Vérifier que toutes les entrées de tension sont débranchées et que le temps nécessaire s'est écoulé avant de commencer la réparation.

## Installation à haute altitude

**ATTENTION**

**380-500 V, protections de types A, B et C : à des altitudes supérieures à 2000 m, contacter Danfoss en ce qui concerne la norme PELV. 525-690 V : à des altitudes supérieures à 2000 m, contacter Danfoss en ce qui concerne la norme PELV.**

**AVERTISSEMENT**

**Avertissement relatif aux démarrages imprévus**

**1. Le moteur peut être arrêté à l'aide des commandes digitales, des commandes de bus, des références ou d'un arrêt local lorsque le variateur de fréquence est relié au secteur. Ces modes d'arrêt ne sont pas suffisants lorsque la sécurité des personnes exige l'élimination de tout risque de démarrage imprévu.**

**2. Le moteur peut se mettre en marche lors de la programmation des paramètres. Il convient donc de toujours activer la touche [Reset] avant de modifier les données.**

**3. Un moteur à l'arrêt peut se mettre en marche en cas de panne des composants électroniques du variateur de fréquence ou après une surcharge temporaire, une panne de secteur ou un raccordement défectueux du moteur.**

**AVERTISSEMENT**

**Tout contact avec les parties électriques, même après la mise hors tension de l'appareil, peut causer des blessures graves ou mortelles.**

Veiller également à déconnecter d'autres entrées de tension comme l'alimentation externe 24 V CC, la répartition de la charge (connexion de circuit intermédiaire CC) et le raccordement moteur en cas de sauvegarde cinétique. Consulter le Manuel d'utilisation pour obtenir une description détaillée des règles de sécurité.

<span id="page-14"></span>

## 2.1.2 Avertissement

**AVERTISSEMENT**

**Les condensateurs du circuit intermédiaire du restent chargés après que l'alimentation a été déconnectée. Pour éviter tout risque d'électrocution, déconnecter le du secteur avant de commencer l'entretien. Attendre au moins pendant le temps indiqué ci-dessous avant de procéder à l'entretien du variateur de fréquence :**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Tension [V]</strong></th><th colspan="2"><strong>Temps d'attente min. (minutes)</strong></th></tr>
<tr><td><strong>4</strong></td><td><strong>15</strong></td></tr>
<tr><td>200-240</td><td>1,1-3,7 kW</td><td>5,5-45 kW</td></tr>
<tr><td>380-480</td><td>1,1-7,5 kW</td><td>11-90 kW</td></tr>
<tr><td>525-600</td><td>1,1-7,5 kW</td><td>11-90 kW</td></tr>
<tr><td>525-690</td><td></td><td>11-90 kW</td></tr>
<tr><td colspan="3">Noter que le circuit intermédiaire peut être soumis à une haute tension même si les voyants sont éteints.</td></tr>
</table>
</div>

**Tableau 2.1 Temps de décharge**

## Directive basse tension (2006/95/CE)

Dans le cadre de cette directive du 1er janvier 1997, le marquage CE doit être apposé sur les variateurs de fréquence. La directive s'applique à tous les matériels et appareils électriques utilisés dans les plages de tension allant de 50 à 1000 V CA et de 75 à 1500 V CC. Danfoss appose le marquage CE selon cette directive et délivre un certificat de conformité à la demande.

## Directive CEM (2004/108/CE)

CEM est l'abréviation de compatibilité électromagnétique. On parle de compatibilité électromagnétique lorsque les interférences mutuelles des divers composants et appareils ne nuisent pas à leur bon fonctionnement.

La directive CEM est en vigueur depuis le 1er janvier 1996. Danfoss appose le marquage CE selon cette directive et délivre un certificat de conformité à la demande. Pour procéder à une installation correcte du point de vue de la CEM, se reporter aux instructions du Manuel de configuration. En outre, Danfoss précise les normes respectées par nos produits. Danfoss propose les filtres indiqués dans les caractéristiques techniques et apporte son aide afin d'obtenir le meilleur résultat possible en termes de CEM.

## 2.1.3 Instruction de mise au rebut

Cet équipement contient des composants électriques et ne peut pas être jeté avec les ordures ménagères. Il doit être collecté séparément avec les déchets électriques et électroniques conformément à la législation locale en vigueur.

Dans la plupart des cas, le variateur de fréquence est utilisé par des professionnels en tant que composant complexe intégré à un plus vaste ensemble (appareil, système ou installation). Nous attirons l'attention du lecteur sur le fait que la mise en conformité définitive de l'unité, du système ou de l'installation en matière de CEM incombe à l'installateur.

## 2.2.2 Champ d'application

## 2.2 Marquage CE

## 2.2.1 Conformité et marquage CE

Dans ses Principes d'application de la directive du Conseil 2004/108/CE, l'UE prévoit trois types d'utilisation d'un variateur de fréquence.

## Qu'est-ce que la conformité et le marquage CE ?

Le marquage CE a pour but de réduire les barrières commerciales et techniques au sein de l'AELE et de l'UE. L'UE a instauré la marque CE pour indiquer de manière simple que le produit satisfait aux directives spécifiques de l'UE. La marque CE n'est pas un label de qualité ni une homologation des caractéristiques du produit. Les variateurs de fréquence sont concernés par trois directives de l'Union européenne :

## Directive machines (2006/42/CE)

Les variateurs de fréquence à fonction de sécurité intégrée entrent désormais dans le cadre de la directive machines. Danfoss appose le marquage CE selon cette directive et délivre un certificat de conformité à la demande. Les variateurs de fréquence sans fonction de sécurité ne sont pas concernés par cette directive. Cependant, si un variateur de fréquence est livré pour une machine, nous précisons les règles de sécurité applicables au variateur de fréquence.

1. Le variateur de fréquence est vendu directement à l'utilisateur final. Aux termes de la directive CEM, ce variateur de fréquence doit porter le marquage CE.

2. Le variateur de fréquence vendu fait partie d'un système. Il est commercialisé en tant que système complet. Il peut s'agir, par exemple, d'un système de conditionnement d'air. Aux termes de la directive CEM, l'ensemble du système doit porter le marquage CE. Le fabricant peut assurer le marquage CE prévu dans les dispositions de la directive CEM en contrôlant la CEM du système. Les composants du système ne doivent pas être marqués CE.

<span id="page-15"></span>

3. Le variateur de fréquence est vendu pour une installation dans une usine. Il peut s'agir d'une installation de production ou d'un groupe de chauffage/ventilation conçu et mis en place par des professionnels. Aux termes de la directive CEM, le variateur de fréquence doit être marqué CE. L'installation finie ne doit pas porter le marquage CE. L'installation doit toutefois satisfaire aux exigences essentielles prévues dans la directive. On peut s'en assurer en utilisant des appareils et des systèmes marqués CE conformément aux dispositions de la directive CEM.

## 2.2.3 Variateur de fréquence Danfoss et marquage CE

Le marquage CE vise à faciliter les échanges au sein de l'UE et de l'AELE.

Mais le marquage CE peut couvrir des réalités fort différentes. Analyser au cas par cas ce qui se cache derrière une marque CE donnée.

Les spécifications couvertes peuvent s'avérer très différentes et une marque CE peut donc donner à tort à l'installateur un sentiment de sécurité si le variateur de fréquence est un simple composant intervenant dans un système ou dans un appareil.

Danfoss appose le marquage CE sur ses variateurs de fréquence conformément aux dispositions de la directive basse tension. Danfoss garantit donc que le variateur satisfait à la directive basse tension si son montage a été correctement effectué. Danfoss délivre un certificat de conformité qui atteste le marquage CE selon la directive basse tension.

Cette marque CE est également reconnue par la directive CEM sous réserve d'avoir suivi les instructions CEM relatives au filtrage et à l'installation. La déclaration de conformité prévue dans la directive CEM est délivrée sur cette base.

Le Manuel de configuration prévoit une notice exhaustive afin de garantir une installation conforme aux recommandations en matière de CEM. En outre, Danfoss précise les normes respectées par ses différents produits.

Danfoss peut aider à atteindre le meilleur résultat possible en termes de CEM.

## 2.2.4 Conformité avec la directive CEM 2004/108/CE

Comme cela a déjà été mentionné, le variateur de fréquence est le plus souvent utilisé par des professionnels en tant que composant complexe intégré à un plus vaste ensemble (appareil, système ou installation). Noter que la mise en conformité définitive de l'unité, du système ou de l'installation en matière de CEM incombe à l'installateur. Afin d'aider l'installateur dans son travail, Danfoss a rédigé, pour son système de commande motorisé, un manuel d'installation permettant de satisfaire à la réglementation CEM. Les normes et valeurs d'essais des systèmes de commande motorisés sont satisfaites à condition de respecter les instructions d'installation spécifiques à la CEM, voir .
