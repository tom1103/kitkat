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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du groupe de paramètres</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Réseau</td><td>Contient des paramètres destinés à confi-gurer et à surveiller la source d’énergie du système du variateur. Généralement, la source d’énergie est le réseau. Le menu per-met également de configurer les réglages de protection du réseau et de visualiser l’état du réseau.</td></tr>
<tr><td>2</td><td>Conversion de puissance et bus CC</td><td>Contient les paramètres de configuration, de surveillance et de commande de la conversion de puissance du variateur. Le menu permet de configurer les réglages de protection du module de puissance et les réglages du redresseur, du bus CC et de l’onduleur.</td></tr>
<tr><td>3</td><td>Filtres et hacheur de freinage</td><td>Contient les paramètres de configuration, de surveillance et de commande des filtres d’entrée, des filtres de sortie, du hâcheur de freinage et des résistances de freinage.</td></tr>
<tr><td>4</td><td>Moteur</td><td>Contient les paramètres de configuration du moteur, du contrôle moteur et de la pro-tection du moteur.</td></tr>
<tr><td>5</td><td>Application</td><td>Contient les paramètres des fonctions spécifiques à l’application, notamment<br>le contrôle de process, la commande de vitesse, la commande de couple, la com-mande de frein mécanique.</td></tr>
<tr><td>6</td><td>Maintenance et entretien</td><td>Contient les paramètres liés exclusivement à l’état, aux événements, à la sauvegarde et à la restauration.</td></tr>
<tr><td>7</td><td>Sécurité fonctionnelle</td><td>Contient des paramètres indépendants de la sécurité pour configurer Safe Torque Off, ainsi que d’autres fonctions de sécurité.</td></tr>
<tr><td>8</td><td>Réglages de l’appareil</td><td>Contient les paramètres liés aux réglages généraux du variateur, tels que l’heure, les unités et les réglages du panneau de com-mande.</td></tr>
<tr><td>9</td><td>E/S</td><td>Contient des paramètres matériels permet-tant de configurer les E/S et leurs options.</td></tr>
<tr><td>10</td><td>Connectivité</td><td>Contient des paramètres permettant de configurer la communication intégrée et la communication optionnelle du système du variateur.</td></tr>
</table>
</div>

<span id="page-68"></span>

![](_img/p0068-02.png){width=545px}

**Illustration 49: Groupes de paramètres**

<span id="page-69"></span>
