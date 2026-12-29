# 1 Introduction et sécurité

## 1.1 Objectif du présent guide d’application

Ce guide d’application est destiné au personnel qualifié tel que :

- Ingénieurs en automatisation

- Spécialistes des applications et des produits expérimentés dans le paramétrage et ayant des connaissances de base sur les variateurs de fréquence.

Le guide d’application fournit des informations sur les paramètres permettant de configurer et de commander le variateur de fréquence, sur les procédures d’utilisation des interfaces utilisateur des Variateurs de fréquence iC2-Micro, sur les exemples d’applications types avec les réglages recommandés, et sur le dépannage des défauts et des avertissements qui peuvent se produire.

## 1.2 Ressources supplémentaires

Des ressources supplémentaires sont fournies ci-dessous pour permettre de mieux comprendre les fonctions, d’installer et d’utiliser en toute sécurité les Variateurs de fréquence iC2-Micro.

- Le manuel d’utilisation fournit des informations sur l’installation, la mise en service et la maintenance des Variateurs de fréquence iC2-Micro.

- Le manuel de configuration fournit des informations techniques qui permettent de comprendre les capacités des Variateurs de fréquence iC2-Micro pour une intégration dans des systèmes de contrôle et de surveillance de moteurs.

## 1.3 Historique des versions

Ce guide est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues.

L’original de ce guide a été rédigé en anglais.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version du guide</strong></th><th><strong>Remarques</strong></th></tr>
<tr><td>AB413939445838, version 04</td><td>Les informations contenues dans cette version du guide s’appliquent à la version logicielle 1.30.</td></tr>
</table>
</div>

## 1.4 Symboles de sécurité

Les symboles suivants sont utilisés dans la documentation et les produits Danfoss.

**DANGER**

Indique une situation dangereuse qui, si elle n’est pas évitée, entraînera des blessures graves, voire mortelles.

**AVERTISSEMENT**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures graves, voire mortelles.

**ATTENTION**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures superficielles à modérées.

**REMARQUE**

Donne des informations considérées comme importantes, mais ne présentant pas de danger (p. ex. messages concernant des dégâts matériels).

<span id="page-12"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>Symbole d’avertissement ISO pour les avertissements généraux</td></tr>
<tr><td></td><td>Symbole d’avertissement ISO pour les surfaces chaudes et le risque de brûlure</td></tr>
<tr><td></td><td>Symbole d’avertissement ISO pour la haute tension et les chocs électriques</td></tr>
<tr><td></td><td>Symbole indiquant le temps de décharge requis pour les condensateurs dans le produit.</td></tr>
<tr><td></td><td>Symbole d’action ISO pour référence aux instructions</td></tr>
</table>
</div>

## 1.5 Considérations générales de sécurité

Lors de l’installation ou de l’utilisation du variateur, respecter les informations de sécurité fournies dans les instructions. Pour plus d’informations sur les consignes de sécurité relatives au montage et au fonctionnement, se reporter au manuel d’utilisation du variateur.

##### Consignes de fonctionnement sécurisé

- Le variateur ne convient pas comme seul dispositif de sécurité dans le système. S’assurer que des dispositifs de contrôle et de protection complémentaires sur les variateurs, les moteurs et les accessoires sont installés conformément aux consignes de sécurité et aux réglementations de prévention des accidents de la région.

- Avant d’activer des fonctions de reset automatique des défauts ou de modifier des valeurs limites, s’assurer qu’aucune situation dangereuse ne peut se produire après le redémarrage. Si la fonction de reset automatique est activée, le moteur démarre automatiquement après un reset automatique de défaut.

- Maintenir toutes les portes et tous les capots fermés et les borniers vissés pendant le fonctionnement du variateur et lorsque l’alimentation réseau est connectée.

- Les composants et accessoires du variateur peuvent toujours être sous tension et raccordés au réseau, même lorsque les indicateurs de fonctionnement ne sont plus allumés.

**AVERTISSEMENT**

##### ABSENCE DE SENSIBILISATION À LA SÉCURITÉ

Ce guide contient des informations importantes visant à éviter les blessures et les dommages causés à l’équipement ou au système. Si ces informations ne sont pas prises en compte, cela risque d’entraîner des blessures graves voire mortelles, ou des dommages importants sur l’équipement.

- Veiller à bien comprendre les dangers et les mesures de sécurité liés à l’application concernée.

- Avant d’effectuer des travaux d’électricité sur le variateur, verrouiller et étiqueter toutes les sources d’alimentation du variateur.

**AVERTISSEMENT**

##### TENSION DANGEREUSE

Les variateurs contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner des blessures graves, voire mortelles.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

<span id="page-13"></span>

**AVERTISSEMENT**

##### TEMPS DE DÉCHARGE

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

- Arrêter le moteur, couper le réseau CA et les moteurs à magnétisation permanente, et supprimer les alimentations du bus CC, y compris les batteries de secours, les alimentations sans interruption et les connexions du bus CC à d’autres variateurs.

- Attendre que les condensateurs soient complètement déchargés et le vérifier par une mesure avant de procéder à un entretien ou à une réparation.

- Le temps d’attente minimum est indiqué dans le tableau _Temps de décharge_ .

**Tableau 1: Temps de décharge**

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

l Avant la mise sous tension, s’assurer que tous les caches de sécurité sont en place et fermement fixés.

**ATTENTION**

##### SURFACES CHAUDES

Le variateur contient des composants métalliques qui restent chauds même après la mise hors tension du variateur. Le non-respect du symbole de température élevée (triangle jaune) sur le variateur peut entraîner des brûlures graves.

- Garder à l’esprit que les composants internes, tels que les barres bus, peuvent être extrêmement chauds même après la mise hors tension du variateur.

- Ne pas toucher les zones extérieures portant le symbole de température élevée (triangle jaune). Ces zones sont très chaudes lorsque le variateur est en cours d’utilisation et juste après sa mise hors tension.

## 1.6 Personnel qualifié

Pour assurer un fonctionnement en toute sécurité et sans problème de l’unité, cet équipement ne peut être transporté, stocké, assemblé, installé, programmé, mis en service, entretenu et mis hors service que par un personnel qualifié aux compétences éprouvées. Les personnes aux compétences éprouvées :

- Sont des ingénieurs électriciens qualifiés ou des personnes ayant été formées par des ingénieurs électriciens qualifiés et possédant l’expérience adéquate pour exploiter des dispositifs, des systèmes, des installations ou des machines conformément aux lois et règlementations pertinentes.

- Maîtrisent les réglementations de base concernant la santé, la sécurité et la prévention des accidents.

- Ont lu et assimilé les consignes de sécurité figurant dans tous les guides fournis avec l’unité, en particulier les instructions données dans le manuel d’utilisation de l’unité.

<span id="page-14"></span>

- Possèdent une bonne connaissance des normes générales et spécialisées applicables à l’application spécifique.

<span id="page-15"></span>
