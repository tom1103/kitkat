# 1 Introduction et sécurité

## 1.1 Objet de ce manuel de configuration

Ce manuel de configuration a été rédigé à l’attention du personnel qualifié, notamment :

- Ingénieurs projets et systèmes.

- Consultants en conception.

- Spécialistes applications et produits.

Le manuel de configuration fournit des informations techniques qui permettent de comprendre les capacités des Variateurs de fréquence iC2-Micro pour une intégration dans des systèmes de contrôle et de surveillance de moteurs. Son but est de proposer des considérations de conception et des données de planification pour l’intégration du variateur sur un système. Il s’applique à plusieurs variateurs et options destinés à diverses applications et installations. La consultation des informations détaillées du produit permet, lors de la conception, de développer un système optimal en termes de fonctionnalité et d’efficacité.

Ce guide s’adresse à un public mondial. Par conséquent, chaque fois que cela se produit, les unités SI et impériales sont affichées.

## 1.2 Ressources supplémentaires

Des ressources supplémentaires sont disponibles pour vous aider à comprendre les fonctionnalités, à installer et à utiliser les Variateurs de fréquence iC2-Micro en toute sécurité :

- Le manuel d’utilisation fournit des informations sur l’installation, la mise en service et la maintenance du variateur.

- Le guide d’application fournit des informations sur la programmation et une description complète des paramètres.

- Bon à savoir sur les variateurs de fréquence, téléchargeable sur <u>[http://www.danfoss.com.](http://www.danfoss.com)</u>

- [D’autres publications, schémas et guides supplémentaires sont disponibles sur https://www.danfoss.com/en/service-and-support/](https://www.danfoss.com/en/service-and-support/documentation/) <u>[documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

Les dernières versions de la documentation produit de Danfoss peuvent être téléchargées sur <u>[http://drives.danfoss.com/downloads/](http://drives.danfoss.com/downloads/portal)</u>

<u>[portal.](http://drives.danfoss.com/downloads/portal)</u>

## 1.3 Matériel d’aide à la planification et à la conception

Danfoss permet d’accéder à un environnement produit consolidé qui peut être pris en charge tout au long de la durée de vie du produit.

#### Documents

Le manuel d’utilisation, le guide d’application et le manuel de configuration pour Variateurs de fréquence iC2-Micro sont disponibles au téléchargement sur <u>[www.danfoss.com. Il est également possible de commander des guides imprimés.](http://www.danfoss.com)</u>

#### Schémas

Pour chaque variateur, des dessins 2D et 3D et des schémas de câblage sont disponibles dans des formats de fichier standard.

#### Logiciel

Des fichiers de configuration pour Variateurs de fréquence iC2-Micro sont disponibles. MyDrive® Suite fournit des outils qui prennent en charge l’ensemble du cycle de vie du variateur, de la conception du système à l’entretien. MyDrive® Suite est disponible sur <u>[https://](https://suite.mydrive.danfoss.com/) [suite.mydrive.danfoss.com/.](https://suite.mydrive.danfoss.com/)</u>

#### Configurateur

Le configurateur de produit facilite la sélection des produits. Une fois le processus terminé, le configurateur de produit propose une liste des documents et accessoires pertinents.

<span id="page-10"></span>

## 1.4 Historique des versions

Ce guide est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues.

L’original de ce guide a été rédigé en anglais.

**Tableau 1: Historique des versions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarques</strong></th></tr>
<tr><td>AJ402315027937, version 0401</td><td>Mise à jour pour la version générale 4.</td></tr>
</table>
</div>

## 1.5 Symboles de sécurité

Les symboles suivants sont utilisés dans la documentation Danfoss.

**DANGER**

Indique une situation dangereuse qui, si elle n’est pas évitée, entraînera des blessures graves, voire mortelles.

**AVERTISSEMENT**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures graves, voire mortelles.

**ATTENTION**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures superficielles à modérées.

**REMARQUE**

Donne des informations considérées comme importantes, mais ne présentant pas de danger (p. ex. messages concernant des dégâts matériels).

Le guide comprend également des symboles d’avertissement ISO relatifs aux surfaces chaudes et au risque de brûlure, à la haute tension et aux chocs électriques, ainsi que des références aux instructions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>Symbole d’avertissement ISO pour les surfaces chaudes et le risque de brûlure</td></tr>
<tr><td></td><td>Symbole d’avertissement ISO pour la haute tension et les chocs électriques</td></tr>
<tr><td></td><td>Symbole d’action ISO pour référence aux instructions</td></tr>
</table>
</div>

## 1.6 Dispositifs médicaux

**AVERTISSEMENT**

##### INTERFÉRENCES ÉLECTROMAGNÉTIQUES

Les variateurs de fréquence et les filtres peuvent générer des interférences électromagnétiques jusqu’à 300 GHz qui risquent d’affecter la fonctionnalité des stimulateurs cardiaques et d’autres dispositifs médicaux implantés.

<span id="page-11"></span>

## 1.7 Considérations générales de sécurité

Lors de l’installation ou de l’utilisation du variateur de fréquence, respecter les informations de sécurité fournies dans les instructions. Pour plus d’informations sur les consignes de sécurité relatives au montage et au fonctionnement, se reporter au manuel d’utilisation du variateur.

#### Consignes de fonctionnement sécurisé

- Le variateur ne convient pas comme seul dispositif de sécurité dans le système. S’assurer que des dispositifs de contrôle et de protection complémentaires sur les variateurs, les moteurs et les accessoires sont installés conformément aux consignes de sécurité et aux réglementations de prévention des accidents de la région.

- Avant d’activer des fonctions de reset automatique des défauts ou de modifier des valeurs limites, s’assurer qu’aucune situation dangereuse ne peut se produire après le redémarrage. Si la fonction de reset automatique est activée, le moteur démarre automatiquement après un reset automatique de défaut.

- Maintenir toutes les portes et tous les capots fermés et les borniers vissés pendant le fonctionnement du variateur et lorsque l’alimentation réseau est connectée.

- Les composants et accessoires du variateur peuvent toujours être sous tension et raccordés au réseau, même lorsque les indicateurs de fonctionnement ne sont plus allumés.

**AVERTISSEMENT**

##### ABSENCE DE SENSIBILISATION À LA SÉCURITÉ

Ce guide contient des informations importantes visant à éviter les blessures et les dommages causés à l’équipement ou au

système. Si ces informations ne sont pas prises en compte, cela risque d’entraîner des blessures graves voire mortelles, ou des dommages importants sur l’équipement.

- Veiller à bien comprendre les dangers et les mesures de sécurité liés à l’application concernée.

- Avant d’effectuer des travaux d’électricité sur le variateur, verrouiller et étiqueter toutes les sources d’alimentation du variateur.

**AVERTISSEMENT**

##### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

**AVERTISSEMENT**

##### TEMPS DE DÉCHARGE

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

- Arrêter le moteur, couper le réseau CA et les moteurs à magnétisation permanente, et supprimer les alimentations du bus CC, y compris les batteries de secours, les alimentations sans interruption et les connexions du bus CC à d’autres variateurs.

- Attendre que les condensateurs soient complètement déchargés et le vérifier par une mesure avant de procéder à un entretien ou à une réparation.

- Le temps d’attente minimum est indiqué dans le tableau _Temps de décharge_ .

<span id="page-12"></span>

**Tableau 2: Temps de décharge**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille du boîtier de protection</strong></th><th><strong>Temps d’attente minimum (minutes)</strong></th></tr>
<tr><td>MA01c–MA02c et MA01a–MA03a</td><td>4</td></tr>
<tr><td>MA04a–MA05a</td><td>15</td></tr>
</table>
</div>

**ATTENTION**

##### DANGER DE PANNE INTERNE

Une panne interne dans le variateur peut entraîner des blessures graves si le variateur n’est pas correctement fermé.

- Avant d’appliquer de la puissance, s’assurer que tous les caches de sécurité sont en place et fermement fixés.

**ATTENTION**

##### SURFACES CHAUDES

Le variateur contient des composants métalliques qui restent chauds même après la mise hors tension du variateur. Le non-respect du symbole de température élevée (triangle jaune) sur le variateur peut entraîner des brûlures graves.

- Garder à l’esprit que les composants internes, tels que les barres bus, peuvent être extrêmement chauds même après la mise hors tension du variateur.

- Ne pas toucher les zones extérieures portant le symbole de température élevée (triangle jaune). Ces zones sont très chaudes lorsque le variateur est en cours d’utilisation et juste après sa mise hors tension.

## 1.8 Personnel qualifié

Pour assurer un fonctionnement en toute sécurité et sans problème de l’unité, cet équipement ne peut être transporté, stocké, assemblé, installé, programmé, mis en service, entretenu et mis hors service que par un personnel qualifié aux compétences éprouvées.

Les personnes aux compétences éprouvées :

- Sont des ingénieurs électriciens qualifiés ou des personnes ayant été formées par des ingénieurs électriciens qualifiés et possédant l’expérience adéquate pour exploiter des dispositifs, des systèmes, des installations ou des machines conformément aux lois et règlementations pertinentes.

- Maîtrisent les réglementations de base concernant la santé, la sécurité et la prévention des accidents.

- Ont lu et assimilé les consignes de sécurité figurant dans tous les guides fournis avec l’unité, en particulier les instructions données dans le manuel d’utilisation de l’unité.

- Possèdent une bonne connaissance des normes générales et spécialisées applicables à l’application spécifique.

<span id="page-13"></span>
