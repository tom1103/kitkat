# 6.6.9.10 Statisme (indice de menu 5.8.9)

## P 5.8.9.1 Mode de statisme

Sélectionner le mode de statisme de la charge – Uniquement disponible en mode FVC+.

|**Valeur par défaut :**|0 (Statique)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|670|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Statique|Statisme simple et robuste, mais qui entraînera une erreur de<br>vitesse en fonction de la charge.|
|1|Dynamique|Ce système fonctionne à la bonne vitesse indépendamment de<br>la charge, mais nécessite un démarrage et un arrêt synchronisés<br>pour éviter les écarts de couple entre les variateurs.|
|2|Combiné|Cette option exécutera une combinaison de statisme statique<br>et dynamique à vitesse faible, sinon identique au statisme<br>dynamique.|

## P 5.8.9.2 Statisme en %

Configurer le statisme en % de la vitesse nominale du moteur dans des conditions de charge nominale.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|671|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.9.3 Cste temps filtre passe bas statisme

Configurer la constante de temps du filtre passe-bas du statisme.

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 1000.00)|
|---|---|---|---|
|**Numéro de**|672|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.9.4 Cste temps filtre passe haut statisme

Configurer la constante de temps de filtrage passe-haut du statisme. Active uniquement en mode statisme dynamique.

|**Valeur par défaut :**<br>1000.00|**Type de paramètre :**<br>Plage (0.00 à 100000.00)|
|---|---|

<span id="page-211"></span>

|**Numéro de**|673|**Unité :**|ms|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**5.8.9.5 Mode de s**<br>électionner le mode|REAL<br>**uppression du statisme**<br>de suppression du statisme.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|0 (Statisme constant)|**Type de paramètre :**|Sélection|
|**Numéro de**|4581|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

## P 5.8.9.5 Mode de suppression du statisme

Sélectionner le mode de suppression du statisme.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Statisme constant|Si l’option Statisme constant est sélectionnée, le mode<br>suppression du statisme est désactivée. Il est même possible de<br>réduire la vitesse en sens inverse.|
|1|En dessous de la vitesse de suppression|Le gain de statisme est réduit de la vitesse de suppression à zéro.<br>Ce mode protège contre le fonctionnement en sens inverse de la<br>vitesse.|
|2|Linéaire en dessous de la vitesse nominale|Le gain de statisme est réduit de façon linéaire, de la fréquence<br>nominale du moteur à zéro.|

## P 5.8.9.6 Vitesse de suppression du statisme

Configurer la vitesse de transition de suppression du statisme.

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0.001 à 1000)|
|---|---|---|---|
|**Numéro de**|4582|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.9.15 Facteur statique amélioré

Configurer le pourcentage de chute statique à des vitesses inférieures à la valeur définie dans « 5.8.9.16 Vitesse basse de transition améliorée ». 0 % correspond à chute dynamique uniquement et 100 % à chute statique.

|**Valeur par défaut :**|1,5|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|675|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.9.16 Vitesse basse de transition améliorée

Configurer la vitesse à laquelle commence la transition entre le statisme combiné statique et dynamique et le statisme dynamique uniquement.

|**Valeur par défaut :**<br>589.999|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|

<span id="page-212"></span>

|**Numéro de**|676|**Unité :**|Hz|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## P 5.8.9.17 Vitesse haute de transition améliorée

Configurer la vitesse à laquelle la transition entre le statisme combiné statique et dynamique et le statisme dynamique uniquement est terminée.

|**Valeur par défaut :**|590|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|677|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
