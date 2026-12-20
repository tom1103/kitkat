# 4 Structure et vue d’ensemble de l’application logicielle

## 4.1 Explication des principes de la structure des paramètres

Le principe de conception de base de la structure des paramètres et de la hiérarchie associée dans l’application logicielle fait référence à un système de variateur de fréquence à moteur type avec un variateur iC7.

Une structure de paramètres similaire est réutilisée sur l’ensemble des produits de la série iC7. Cela signifie que certains groupes de paramètres ou paramètres dédiés peuvent ne pas être visibles pour toutes les applications. Par conséquent, les indices des paramètres peuvent ne pas se suivre. Ce principe de conception permet de maintenir une homogénéité entre les différents logiciels d’application de la série iC7. Le logiciel d’application est conçu de cette manière pour avoir la même apparence sur différents produits de la série iC7 et permettre un dépannage plus facile et plus rapide.

![](_img/p0066-06.png){width=683px}

**Illustration 48: Vue d’ensemble de la structure des paramètres du logiciel d’application**

## 4.2 Groupes de paramètres et leur contenu

La structure détaillée et hiérarchique au sein des groupes de paramètres peut varier en fonction de l’objectif du groupe de paramètres et du nombre total de paramètres. Cependant, le principe de conception de la structure est de maintenir la séquence globale logique pendant la mise en service ou la configuration du variateur. Par exemple, le groupe de paramètres État, qui est intégré dans chaque groupe principal (le cas échéant) pour faciliter et accélérer l’accès aux informations d’état en temps réel des paramètres dans ce groupe.

- Il est possible d’accéder à tous les réglages génériques, notamment Réseau, Conversion de puissance, bus CC, Filtres, Hacheur de freinage et Moteur, via les groupes de paramètres 1 à 4.

- Il est possible d’accéder à la plupart des paramètres spécifiques à l’application et à la configuration des signaux de commande externes via le groupe de paramètres 5 Application.

- Les fonctionnalités et fonctions, comme Maintenance et Entretien, Sécurité fonctionnelle et Réglages de l’appareil, sont accessibles via les groupes de paramètres 6, 7 et 8.

- La configuration matérielle de l’interface E/S, des options et des interfaces de communication s’effectue dans les groupes de paramètres 9 et 10.

- Les fonctions et les paramètres associés sont rassemblés dans des groupes de paramètres individuels. Chaque fonction dispose de son propre groupe de paramètres.

- Les informations d’état de chaque groupe de paramètres sont disponibles séparément pour faciliter l’accès.

- La visibilité de certains paramètres et groupes de paramètres dépend du matériel utilisé dans le variateur.

<span id="page-67"></span>

Le tableau suivant fournit des informations sur les groupes de paramètres.

**Tableau 14: Groupes de paramètres**

|**Indice**|**Nom du groupe de paramètres**|**Description**|
|---|---|---|
|1|Réseau|Contient des paramètres destinés à confi-<br>gurer et à surveiller la source d’énergie du<br>système du variateur. Généralement, la<br>source d’énergie est le réseau. Le menu per-<br>met également de configurer les réglages<br>de protection du réseau et de visualiser<br>l’état du réseau.|
|2|Conversion de puissance et bus CC|Contient les paramètres de configuration,<br>de surveillance et de commande de la<br>conversion de puissance du variateur. Le<br>menu permet de configurer les réglages<br>de protection du module de puissance et<br>les réglages du redresseur, du bus CC et de<br>l’onduleur.|
|3|Filtres et hacheur de freinage|Contient les paramètres de configuration,<br>de surveillance et de commande des filtres<br>d’entrée, des filtres de sortie, du hâcheur de<br>freinage et des résistances de freinage.|
|4|Moteur|Contient les paramètres de configuration<br>du moteur, du contrôle moteur et de la pro-<br>tection du moteur.|
|5|Application|Contient les paramètres des fonctions<br>spécifiques à l’application, notamment<br>le contrôle de process, la commande de<br>vitesse, la commande de couple, la com-<br>mande de frein mécanique.|
|6|Maintenance et entretien|Contient les paramètres liés exclusivement<br>à l’état, aux événements, à la sauvegarde et<br>à la restauration.|
|7|Sécurité fonctionnelle|Contient des paramètres indépendants de<br>la sécurité pour configurer Safe Torque Off,<br>ainsi que d’autres fonctions de sécurité.|
|8|Réglages de l’appareil|Contient les paramètres liés aux réglages<br>généraux du variateur, tels que l’heure, les<br>unités et les réglages du panneau de com-<br>mande.|
|9|E/S|Contient des paramètres matériels permet-<br>tant de configurer les E/S et leurs options.|
|10|Connectivité|Contient des paramètres permettant de<br>configurer la communication intégrée et la<br>communication optionnelle du système du<br>variateur.|

<span id="page-68"></span>

![](_img/p0068-02.png){width=545px}

**Illustration 49: Groupes de paramètres**

<span id="page-69"></span>
