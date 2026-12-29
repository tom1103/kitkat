# 4.9 Fonctionnement et maintenance

## 4.9.1 Vue d’ensemble des tests fonctionnels

Pour se conformer à la norme EN CEI 61800-5-2 et aux normes de sécurité au niveau du système et pour éviter l’accumulation de défauts de veille potentiels dans le variateur, il est nécessaire d’effectuer un test périodique de la fonction de sécurité, sur demande.

- Il est **obligatoire** pour PL e ou SIL 3 de réaliser un test fonctionnel tous les 3 mois afin de détecter toute panne ou tout dysfonctionnement de la fonction de sécurité.

- Il est **obligatoire** pour PL d ou SIL 2 de réaliser un test fonctionnel tous les 12 mois afin de détecter toute panne ou tout dysfonctionnement de la fonction de sécurité.

La durée de mission du système de sécurité du variateur est de 20 ans. Après 20 ans, l’ensemble de l’unité doit être remplacé.

Effectuer le test fonctionnel comme un test de mise en service, comme décrit dans 4.8.2 <u>Essai de mise en service.</u>

**REMARQUE**

Si le test fonctionnel échoue, un fonctionnement sûr ne peut pas être garanti.

**AVERTISSEMENT**

PANNE DE COMPOSANT DANS LES FONCTIONS LIÉES À LA SÉCURITÉ

En cas de panne d’un composant dans des fonctions liées à la sécurité, le variateur doit être remplacé par du personnel autorisé.

l Il est interdit de modifier ou de réparer le circuit de sécurité de quelque manière que ce soit.

## 4.9.2 Diagnostics

Les variateurs iC7 incluent de nombreuses fonctions de diagnostic pour garantir l’intégrité des fonctions de sécurité. Les diagnostics sont, par exemple, la surveillance de la température, la surveillance de la tension interne et la surveillance des fonctions de sécurité. Le variateur émet des codes de défaut liés à la sécurité fonctionnelle, le cas échéant. Pour connaître les codes de défaut liés à la sécurité, voir <u>4.10.4 Liste des événements.</u>

Diagnostic Test Interval (Intervalle de test de diagnostic) (DTI) dépend de la fonction de sécurité et de la fonction de diagnostic. Les valeurs maximales DTI et Fault Reaction Time (Temps de réaction en cas de défaut) (FRT) pour chaque fonction de sécurité sont indiquées dans <u>4.11.1 Normes et performances en matière de sécurité fonctionnelle.</u>

Si le diagnostic lié à la sécurité fonctionnelle détecte une panne, les fonctions de sécurité concernées sont toujours réglées sur un état de sécurité.

Plusieurs pannes matérielles non détectées peuvent mener à un mode dans lequel une demande de fonction STO externe n’entraîne pas la mise hors tension du moteur. Les valeurs PFH/PFD et MTTF indiquées dans <u>4.11.1 Normes et performances en matière de sécurité fonctionnelle reflètent la probabilité de ce défaut. Toute autre panne interne liée à la fonction STO entraîne directement une activation</u> non demandée de la fonction STO ou n’affecte qu’un seul des deux canaux STO redondants.

## 4.9.3 Installation et maintenance en haute altitude

Si le variateur est utilisé en haute altitude, des mesures supplémentaires doivent être prises pour garantir l’intégrité du système de sécurité. Étant donné que le système de sécurité comprend des contrôleurs qui sont affectés par le rayonnement cosmique, il faut tenir compte du fait que le flux de rayons cosmiques est plus élevé à haute altitude. Plus le flux de rayons cosmiques est élevé, plus le risque que le taux d’erreurs logiques (SER) affecte les contrôleurs est élevé.

Étant donné que le SER affecte les valeurs PFD et PFH du variateur, les performances du système de sécurité sont affectées par une haute altitude. Les valeurs PFD et PFH sont données pour différentes altitudes.

<span id="page-52"></span>

**Tableau 36: Valeurs PFD et PFH et altitude**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Altitude</strong></th><th><strong>Probabilité moyenne de pannes dange-reuses sur demande (PFDavg)</strong></th><th><strong>Fréquence moyenne de pannes dange-reuses par heure (1/h) (PFH)</strong></th></tr>
<tr><td>Jusqu’à 1 000 m (3 300 pieds)</td><td>2*10<sup>-4</sup></td><td>8*10<sup>-9</sup></td></tr>
<tr><td>Jusqu’à 2 000 m (6 600 pieds)</td><td>3*10<sup>-4</sup></td><td>1*10<sup>-8</sup></td></tr>
<tr><td>Jusqu’à 4 400 m (14 400 pieds)</td><td>5*10<sup>-4</sup></td><td>2*10<sup>-8</sup></td></tr>
</table>
</div>

## 4.9.4 Remplacement du variateur

Si un défaut interne entraîne un défaut permanent, le variateur doit être remplacé. Les composants du système de sécurité ne peuvent pas être réparés.

Une fois le variateur défectueux remplacé, il doit être mis en service. Se reporter aux guides spécifiques au produit pour plus de détails et d’instructions sur la mise en service du variateur, et suivre également les procédures décrites au chapitre <u>Mise en service.</u>
