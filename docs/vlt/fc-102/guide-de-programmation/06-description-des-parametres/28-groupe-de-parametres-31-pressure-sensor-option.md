# 6.28 Groupe de paramètres 31- Pressure Sensor Option

## 6.28.1 Présentation du groupe de paramètres 31- Pressure Sensor Option

Le variateur comprend une fonctionnalité de contrôle du débit d’air ou de la pression statique dans un groupe de traitement d’air (AHU) pour surveiller la synchronisation de filtre pour quatre filtres maximum. Ces valeurs sont accessibles sur le LCP, les sorties impulsionnelles et analogiques et via le bus de terrain.

Le variateur inclut également les informations de calcul des performances SFP pour répondre à l’exigence de la norme EN 16798. Les capteurs de pression peuvent être connectés à l’entrée analogique ou à un bus de terrain, par exemple le concept maître Modbus RTU.

La surveillance des filtres peut concerner jusqu’à quatre filtres individuels pouvant couvrir différentes parties de l’AHU. La surveillance des filtres fournit des informations sur le moment optimal pour remplacer le filtre. Un remplacement optimal du filtre minimise la consommation d’énergie supplémentaire pour fournir un air confortable.

<span id="page-594"></span>

Chaque entrée de capteur a ses propres niveaux de déclenchement individuels lorsque le niveau de pression passe en dessous ou audessus des valeurs de seuil définies. Il est possible de définir l’intervalle après lequel une notification informe du changement d’état de déclencheur de pression. Cet état peut être réinitialisé manuellement ou automatiquement lorsque les conditions de pression reviennent en dehors des niveaux de déclenchement. Les informations d’état de pression peuvent être utilisées de différentes manières, comme avertissements et alarmes, ou dans le cadre du contrôle de process via le SLC et le contrôleur du PID. Voir les paramètres du groupe de paramètres 20-** Boucl.fermé.variat. et du groupe de paramètres 22-** Fonctions application pour le calcul du contrôle air/ volume.

## 6.28.2 31-2* Configuration

31-20 Pressure/Speed Curve Adjustment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

L’état de la pression est basé sur des niveaux de seuil individuels qui sont déclenchés lorsque la pression passe au-dessus ou en dessous du seuil. Les valeurs minimale et maximale fonctionnent comme une désactivation de la fonction (indiquée sur le LCP). Les niveaux de déclenchement sont définis à la vitesse nominale de fonctionnement et sont ajustés à la vitesse réelle du variateur après différentes courbes de pression. Sélectionner le type individuel de courbe de réglage de la vitesse pour la valeur de seuil individuelle, définie à la vitesse nominale. Pour les options [1] Linear et [2] Square root, le seuil de pression à vitesse nulle est égal à 10 % de la valeur saisie au paramètre 31-21 Below level threshold ou au paramètre 31-22 Above Level Threshold.

![](../_img/p0594-06.png){width=682px}

**Illustration 114: Dépendance pression/vitesse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td>Le seuil de pression est constant et indépendant de la vitesse.</td></tr>
<tr><td>[1]</td><td>Linéaire</td><td>Le seuil de pression est proportionnel à la vitesse.</td></tr>
<tr><td>[2]</td><td>Racine carrée</td><td>Le seuil de pression dépend de la vitesse. La dépendance est quadratique.</td></tr>
<tr><td>[3]</td><td>Square</td><td></td></tr>
</table>
</div>

#### 31-21 Below Level Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -8000 à 5000 Pa, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

![](../_img/p0594-11.png){width=701px}

<span id="page-595"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur. Saisir le niveau de seuil le plus bas pour déclencher les notifications d’état du capteur de pression. Pour désactiver la fonction, sélectionner la valeur la plus basse.

#### 31-22 Above Level Threshold W1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -8000 à 5000 Pa, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur. Saisir le niveau de seuil le plus bas pour déclencher les notifications d’état du capteur de pression.

Tenir compte de la sélection du niveau de seuil W1 avec un seuil W2 supplémentaire dans le paramètre 31-50 Above Level Threshold W2. Il n’y a aucune dépendance entre W1 et W2.

Pour désactiver la fonction, sélectionner la valeur la plus haute.

#### 31-23 On Delay Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>60 s</td><td>Type de paramètre :</td><td>Plage, 0 à 3600 s, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur. Un retard d’activation individuel garantit que les conditions réelles sont actives avant le changement d’état. Saisir le retard d’activation. Des notifications se déclenchent lorsque la valeur de pression actuelle reste au-dessus ou en dessous du seuil après le retard d’activation.

#### 31-24 Reset Delay Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>9999 s</td><td>Type de paramètre :</td><td>Plage, 0 à 9999 s, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur. Un retard de reset permet un reset automatique lorsque les conditions disparaissent après un certain temps. Le reset d’état peut également être géré par un reset manuel local via le LCP ou l’interface de bus de terrain. Saisir le retard de reset comme la période pendant laquelle la valeur réelle doit être désactivée avant de réinitialiser l’état. Lors de la saisie de la valeur la plus élevée, la fonction est désactivée et un reset manuel via le LCP ou le bus de terrain est nécessaire.

#### 31-25 Pressure Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1 s</td><td>Type de paramètre :</td><td>Plage, 0,01 à 60 s, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
</table>
</div>

<span id="page-596"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur. Une constante de temps de filtrage de pression règle la dynamique de la réaction à l’entrée de pression réelle pour garantir une génération d’état fiable et stable. Saisir la constante de temps de filtrage de pression. Une valeur plus élevée rend le signal de pression plus stable mais moins dynamique. Une valeur plus faible rend le système plus dynamique et permet aux pics de signal d’affecter le contrôle.

## 6.28.3 31-2* Readouts

Les paramètres de ce groupe contiennent les niveaux de pression réels et les informations d’état. Le LCP peut être configuré pour afficher les valeurs de ces paramètres sur différentes lignes d’affichage. Utiliser le paramètre 0-20 Affich. ligne 1.1 petit jusqu’au paramètre 0-24 Affich. ligne 3 grand lors de la configuration du LCP pour afficher différentes valeurs de pression. La fonction de basculement permet d’afficher plusieurs signaux de pression sur la même ligne du LCP. Chacun des capteurs peut avoir un texte personnalisé individuel suivi du numéro du capteur et de la valeur de pression réelle. Les lignes d’état indiquent l’état des quatre capteurs ou des capteurs individuels, 1 indiquant un état actif en cours.

![](../_img/p0596-05.png){width=310px}

**Illustration 115: Données du capteur de pression sur le LCP**

#### 31-26 Pressure Sensor 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La valeur réelle et la plage de valeurs du capteur 1 sont actualisées à la mise sous tension. Montre l’affichage du capteur de pression 1.

#### 31-27 Pressure Sensor 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La valeur réelle et la plage de valeurs du capteur 2 sont actualisées à la mise sous tension. Affiche l’affichage du capteur de pression 2.

#### 31-28 Pressure Sensor 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
</table>
</div>

<span id="page-597"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La valeur réelle et la plage de valeurs du capteur 3 sont actualisées à la mise sous tension. Affiche l’affichage du capteur de pression 3.

#### 31-29 Pressure Sensor 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La valeur réelle et la plage de valeurs du capteur 4 sont actualisées à la mise sous tension. Montre l’affichage du capteur de pression 4.

#### 31-30 Press Sens Cmp State

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique la valeur W1 pour les quatre capteurs. L’état est une valeur binaire à huit chiffres où 1 indique un état actif (Actif) et 0 indique un état inactif (Inactif). De droite à gauche, les quatre premiers chiffres indiquent les avertissements W1 pour le seuil de niveau inférieur et les quatre derniers chiffres indiquent les avertissements W1 pour le seuil de niveau supérieur. Par exemple, en comptant de droite à gauche, le capteur 1 pour le seuil de niveau inférieur est en position 1 et le capteur 1 pour le seuil de niveau supérieur en position 5. Les informations d’état incluent les sorties digitales ou le bus de terrain comme pour la fonction de commande SLC. Les informations peuvent inclure tous les capteurs ou une sélection de capteurs individuels via la fonction du SLC.

#### 31-31 Press Sens Toggle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 21</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[21]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Les capteurs de pression peuvent être configurés pour l’affichage. La fonction de basculement du capteur de pression permet d’inclure tous les capteurs actifs dans un affichage où l’affichage bascule entre les capteurs définis en boucle, en allant du capteur 1 jusqu’au capteur 4. Les informations de chaque capteur sont affichées avec le texte, le numéro et la valeur du capteur. Le numéro du capteur est suivi d’un croisillon.

## 6.28.4 31-3* Input and Readout Config.

31-32 Toggled Readout Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0597-15.png){width=720px}

<span id="page-598"></span>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur.

Utiliser ce paramètre pour configurer les capteurs affichés au paramètre 31-31 Press Sens Toggle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Le capteur adressé n’est pas indiqué au paramètre 31-31 Press Sens Toggle.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td>Le capteur adressé est indiqué au paramètre 31-31 Press Sens Toggle.</td></tr>
</table>
</div>

#### 31-33 Toggled Readout Text

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 12, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[12]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur. Chacun des capteurs permet un texte personnalisé jusqu’à 11 caractères. La personnalisation du texte permet une meilleure compréhension du signal de pression du capteur. Le texte s’affiche au paramètre 31-31 Press Sens Toggle.

#### 31-34 Plage de pression

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 8000 Pa, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur.

Le paramètre contient la pression maximale pour l’entrée de pression. Si des données de pression sont utilisées, par exemple en sortie analogique, utiliser la valeur de ce paramètre pour la mise à l’échelle.

#### 31-35 Pressure Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur.

Utiliser le paramètre pour sélectionner le signal d’entrée pour les entrées de pression.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
</table>
</div>

![](../_img/p0598-16.png){width=701px}

<span id="page-599"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[23]</td><td>PTU 025</td><td></td></tr>
<tr><td>[24]</td><td>Bus Fdb. Pres. [3136]</td><td></td></tr>
<tr><td>[25]</td><td>Bus Fdb. Pres. [3137]</td><td></td></tr>
<tr><td>[26]</td><td>Bus Fdb. Pres. [3138]</td><td></td></tr>
<tr><td>[27]</td><td>Bus Fdb. Pres. [3139]</td><td></td></tr>
</table>
</div>

#### 31-36 Bus Feedback Pressure 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation.</td><td>Vrai</td></tr>
</table>
</div>

Si des données de pression sont envoyées via le bus de terrain, écrire la pression dans ce paramètre. Cette connexion est établie lors de la sélection du capteur de pression via le maître Modbus RTU.

#### 31-37 Bus Feedback Pressure 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation.</td><td>Vrai</td></tr>
</table>
</div>

Si des données de pression sont envoyées via le bus de terrain, écrire la pression dans ce paramètre. Cette connexion est établie lors de la sélection de la solution de capteur de pression via le maître Modbus RTU.

#### 31-38 Bus Feedback Pressure 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation.</td><td>Vrai</td></tr>
</table>
</div>

Si des données de pression sont envoyées via le bus de terrain, écrire la pression dans ce paramètre. Cette connexion est établie lors de la sélection de la solution de capteur de pression via le maître Modbus RTU.

<span id="page-600"></span>

#### 31-39 Bus Feedback Pressure 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation.</td><td>Vrai</td></tr>
</table>
</div>

Si des données de pression sont envoyées via le bus de terrain, écrire la pression dans ce paramètre. Cette connexion est établie lors de la sélection de la solution de capteur de pression via le maître Modbus RTU.

## 6.28.5 31-5* Pressure Warnings

31-50 Above Level Threshold W2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur. Saisir le niveau de seuil le plus bas pour déclencher les notifications d’état du capteur de pression. Aligner la sélection du seuil sur W1 au paramètre 31-22 Above Level Threshold. Pour désactiver la fonction, sélectionner la valeur la plus haute.

#### 31-51 Pressure Warning W2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique la valeur W2 pour les quatre capteurs. L’état est une valeur binaire à huit chiffres où 1 indique un état actif (Actif) et 0 indique un état inactif (Inactif). De droite à gauche, les quatre premiers chiffres indiquent les avertissements W2 pour le seuil de niveau inférieur et les quatre derniers chiffres indiquent les avertissements W1 pour le seuil de niveau supérieur. Par exemple, en comptant de droite à gauche, le capteur 1 pour le seuil de niveau inférieur est en position 1 et le capteur 1 pour le seuil de niveau supérieur en position 5. Les informations d’état incluent les sorties digitales ou le bus de terrain comme pour la fonction de commande SLC. Les informations peuvent inclure tous les capteurs ou une sélection de capteurs individuels via la fonction du SLC.

#### 31-52 Filter Monitoring Preference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Vitesse</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau avec quatre éléments, un pour chaque capteur.

Utiliser ce paramètre pour sélectionner la préférence pour la surveillance du filtre.

<span id="page-601"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Vitesse</td><td>Sélectionner [0] Speed pour les applications sans information sur le volume d’air.</td></tr>
<tr><td>[1]</td><td>Air volume</td><td>[1] Le volume d’airdonne le signal le plus correct sur la surveillance du filtre, mais cela nécessite un capteur de pression sur le ventilateur pour calculer le volume d’air.</td></tr>
</table>
</div>

### 31-53 Normal Air Flow

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 AirPresToFlowUnit</td><td>Type de paramètre :</td><td>Plage, -999999 à 999999 AirPresToFlowUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le débit d’air nominal à la fréquence nominale maximale définie dans le paramètre 4-14 Vitesse moteur limite haute [Hz] pour définir le débit d’air réel pour la surveillance du volume d’air du filtre.

### 31-54 Min Limit Monitoring

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 %</td><td>Type de paramètre :</td><td>Plage, 1 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir le % de la vitesse maximale ou du volume d’air où la correction de courbe passe à une valeur minimale fixe comme niveau fixe.

## 6.28.6 31-5* SFP Readouts

La fonction SFP couvre la puissance spécifique du ventilateur conformément à la définition de la norme EN 16798 pour calculer la puissance du ventilateur nécessaire pour déplacer 1 m<sup>3</sup> d’air.

Outre le calcul de la puissance consommée réelle, cette fonction surveille également la puissance consommée réelle et émet un avertissement si elle est trop élevée.

### 31-59 Current Specific Fan Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Wh</td><td>Type de paramètre :</td><td>Plage, 0 à 99999 Wh</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit du SPF réel en Wh pour déplacer 1 m<sup>3</sup> d’air. Cette valeur peut être affichée sur le LCP et collectée via le bus de terrain.

## 6.28.7 31-6* SFP Monitoring

### 31-60 Nominal SFP Trigger

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

![](../_img/p0601-17.png){width=720px}

<span id="page-602"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lors de l’activation de la fonction de capture au paramètre 31-61 Captured Air Flow, le débit d’air réel et la vitesse du variateur sont enregistrés et créent la référence opérationnelle pour surveiller la consommation d’énergie supplémentaire.

Parallèlement, la pression différentielle nominale sur les capteurs configurés est enregistrée. Ces valeurs sont utilisées à titre de comparaison lorsque la consommation d’énergie réelle augmente.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Capture</td><td></td></tr>
</table>
</div>

### 31-61 Captured Air Flow

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 AirPresToFlowUnit</td><td>Type de paramètre :</td><td>Plage, 0 à 99999 AirPresToFlowUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Pour définir la valeur de ce paramètre, la saisir manuellement ou la collecter via la fonction de capture du variateur.

### 31-62 Nominal Specific Fan Power

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Wh</td><td>Type de paramètre :</td><td>Plage, 0 à 99999 Wh</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Pour définir la valeur de puissance du ventilateur de capture, la saisir manuellement ou la collecter via la fonction de capture du variateur.

### 31-63 Nominal Pressure Sensor 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Valeurs d’affichage du capteur de pression nominale 1 lorsque le déclencheur de capture SFP est actif et que le capteur 1 est configuré.

### 31-64 Nominal Pressure Sensor 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Valeurs d’affichage du capteur de pression nominale 2 lorsque le déclencheur de capture SFP est actif et que le capteur 2 est configuré.

<span id="page-603"></span>

### 31-65 Nominal Pressure Sensor 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Valeurs d’affichage du capteur de pression nominale 3 lorsque le déclencheur de capture SFP est actif et que le capteur 3 est configuré.

31-66 Nominal Pressure Sensor 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>-8000 Pa</td><td>Type de paramètre :</td><td>Plage, -8000 à 8000 Pa</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Valeurs d’affichage du capteur de pression nominale 4 lorsque le déclencheur de capture SFP est actif et que le capteur 4 est configuré.

### 31-67 Nominal SFP History

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la date et l’heure de la dernière capture nominale. Il est nécessaire de saisir la date et l’heure auxquelles le déclencheur SFP nominal est désactivé.

### 31-68 SFP Threshold W1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 9999 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lorsque la consommation de courant réelle dépasse le niveau de seuil W1 % au-dessus de la référence SFP, le variateur génère un avertissement de consommation d’énergie élevée W1.

### 31-69 SFP Threshold W2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 9999 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lorsque la consommation de courant réelle dépasse le niveau de seuil W2 % au-dessus de la référence SFP, le variateur génère un avertissement de consommation d’énergie élevée W2.

<span id="page-604"></span>

## 6.28.8 31-7* Energy Cost Filter

Sur la base de la gestion de l’énergie SFP, le variateur calcule un moment optimal pour remplacer les filtres. La consommation d’énergie supplémentaire réelle par rapport au coût de remplacement du filtre est également prise en compte dans le calcul.

### 31-70 Filter Replacement Cost

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1</td><td>Type de paramètre :</td><td>Plage, 0 à 99999,99</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le coût prévu pour le remplacement du filtre. Envisager s’il convient de remplacer d’autres filtres en même temps.

### 31-71 Cost Per KWH Energy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1</td><td>Type de paramètre :</td><td>Plage, 0 à 999999,99</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le coût énergétique réel d’un kWh.

### 31-72 Differential Energy Cost

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1</td><td>Type de paramètre :</td><td>Plage, 0 à 999999,99</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage indiquant le coût cumulé de l’énergie au-dessus de la valeur de référence nominale du SFP. Réinitialiser le compteur au paramètre 31-74 Reset Function.

### 31-73 Differential KWh Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 kWh</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 kWh</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>75</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage indiquant la consommation de kWh cumulée au-dessus de la valeur de référence nominale du SFP. Le compteur peut être réinitialisé au paramètre 31-74 Reset Function.

### 31-74 Reset Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de reset</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-605"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de reset</td><td></td></tr>
<tr><td>[1]</td><td>Reset energy data</td><td>Cette sélection remet les paramètres suivants à 0 :<br>• Differential kWh counter<br>• Differential energy cost<br>• Differential energy costs per day<br>• Replacement days<br>• Energy running hours<br>De plus, la date de réinitialisation de l’énergie est capturée.</td></tr>
<tr><td>[2]</td><td>Reset filter data</td><td>Cette sélection met à jour la date de remplacement du filtre avec la date de réinitialisation du filtre, et les heures de fonctionnement du filtre sont réinitialisées.</td></tr>
<tr><td>[3]</td><td>Reset energy and filter data</td><td>Cette sélection effectue toutes les opérations de [1] Reset energy data et [2] Reset filter data.</td></tr>
</table>
</div>

### 31-75 Differential Energy Cost Per Day

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 999999,99</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le coût de l’énergie par jour est utilisé pour prédire le temps de remplacement prévu du filtre. Il est calculé comme une moyenne du coût de l’énergie sur une base de 24 heures en fonction des informations capturées depuis la dernière réinitialisation.

### 31-76 Replacement Days

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -99999 à 99999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le nombre de jours calculé avant le remplacement prévu du filtre. Le calcul est basé sur le coût énergétique moyen le plus élevé sur une base de 24 heures par rapport au coût de remplacement du filtre.

### 31-77 Energy Reset Date

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la date de réinitialisation de l’accumulation d’énergie. La date est réinitialisée au paramètre 31-74 Reset Function.

### 31-78 Energy Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 h</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
</table>
</div>

![](../_img/p0605-13.png){width=720px}

<span id="page-606"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affichage du nombre d’heures de fonctionnement du moteur depuis que [1] Reset energy data a été sélectionné au paramètre 31-74 Reset Function.

### 31-79 Filter Reset Date

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affichage de la date de réinitialisation de la surveillance du filtre. La date peut être réinitialisée au paramètre 31-74 Reset Function.

### 31-80 Filter Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 h</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 h</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>74</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affichage du nombre d’heures de fonctionnement du filtre depuis que [2] Reset filter data a été sélectionné au paramètre 31-74 Reset Function.
