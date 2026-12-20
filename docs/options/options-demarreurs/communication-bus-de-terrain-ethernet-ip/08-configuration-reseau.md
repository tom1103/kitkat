# 8 Configuration réseau

Le module Ethernet/IP prend en charge les topologies en étoile, en bus et en anneau.

## 8.1 Topologie en étoile

Dans un réseau en étoile, tous les contrôleurs et les dispositifs se connectent à un commutateur de réseau central.

**AVIS!**

**Le module Ethernet/IP comporte un commutateur intégré pour permettre aux données de passer par la topologie en bus. Le module Ethernet/IP doit recevoir l'alimentation de commande du démarreur progressif pour que le commutateur fonctionne.**

**AVIS!**

![](_img/p0023-10.png){width=7px}

**Si la connexion entre 2 dispositifs est interrompue, le contrôleur ne peut pas communiquer avec les dispositifs après le point de coupure.**

**AVIS!**

**Chaque connexion retarde la communication avec le module suivant. Le nombre maximal de dispositifs dans un réseau en bus est de 32. Il ne faut pas dépasser ce nombre au risque de réduire la fiabilité du réseau.**

## 8.3 Topologie en anneau

**Illustration 8.1 Topologie de réseau en étoile**

## 8.2 Topologie en bus

Dans un réseau en bus, le contrôleur se connecte directement à un port du premier module Ethernet/IP. Le 2<sup>e</sup> port Ethernet du module Ethernet/IP se connecte à un autre module, qui se connecte à son tour à un autre module jusqu'à ce que tous les dispositifs soient raccordés.

![](_img/p0023-18.png){width=7px}

Dans un réseau en anneau, le contrôleur se connecte au 1<sup>er</sup> module Ethernet/IP par le biais d'un commutateur de réseau. Le 2<sup>e</sup> port Ethernet du module Ethernet/IP se connecte à un autre module, qui se connecte à son tour à un autre module jusqu'à ce que tous les dispositifs soient raccordés. Le module final se connecte à nouveau au commutateur.

Le module Ethernet/IP prend en charge la configuration de nœuds d'anneau avec balise.

![](_img/p0023-21.png){width=8px}

**Illustration 8.3 Topologie de réseau en anneau**

**Illustration 8.2 Topologie de réseau en bus**

<span id="page-24"></span>

**AVIS!**

**Le commutateur de réseau doit prendre en charge la détection de perte de phase.**

## 8.4 Topologies combinées

Un même réseau peut comporter des composants en étoile et des composant en bus.

![](_img/p0024-07.png){width=8px}

**Illustration 8.4 Topologie combinée de réseau en étoile/en bus**

<span id="page-25"></span>
