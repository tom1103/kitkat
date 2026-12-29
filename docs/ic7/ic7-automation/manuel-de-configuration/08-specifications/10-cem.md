# 8.10 CEM

## 8.10.1 Niveaux de conformité CEM

Les variateurs sont conçus et testés pour être conformes aux normes CEM pertinentes. Le niveau de performance dépend du variateur et du niveau de conformité CEM sélectionné.

Les niveaux de conformité CEM sont testés dans les conditions suivantes :

- Variateur (avec options le cas échéant)

- Câbles de commande et de communication blindés

- Commande externe avec E/S digitale et commande analogique

- Moteur unique connecté avec un câble blindé : Lapp Ölflex Classic 100CY (câble unique) pour Fx02-Fx08, et Helukabel Top Serv 109 pour Fx09-Fx12

- Câbles de répartition de la charge et de frein

- Réglages standard du variateur

<span id="page-81"></span>

**REMARQUE**

Selon la directive CEM, un système est défini comme une combinaison de plusieurs types d’équipements, de produits finis et/ ou de composants combinés, conçus et/ou assemblés par la même personne (fabricant du système) et destinés à être mis sur le marché en tant qu’unité fonctionnelle unique pour un utilisateur final et destinés à être installés et utilisés ensemble pour effectuer une tâche spécifique.

La directive CEM s’applique aux produits/systèmes et aux installations, mais si l’installation est constituée de produits/systèmes marqués CE, elle peut également être considérée comme conforme à la directive CEM. Les installations ne portent pas le marquage CE.

Conformément à la directive CEM, , en tant que constructeur de produits/systèmes, est responsable de l’obtention des exigences essentielles de la directive CEM et de l’apposition du marquage CE. Pour les systèmes utilisant la répartition de la charge et d’autres bornes CC, ne peut garantir la conformité à la directive CEM que lorsque des combinaisons de produits sont raccordées comme décrit dans la documentation technique.

Si des produits tiers sont connectés à la répartition de la charge ou à d’autres bornes CC sur les variateurs de fréquence, ne peut pas garantir que les exigences CEM sont respectées.

S’il est installé dans des environnements résidentiels et non conforme à la catégorie C1, le variateur peut ne pas fournir une protection adéquate à la réception radio dans ces endroits. Dans ces cas-là, des mesures d’atténuation supplémentaires peuvent être nécessaires, par exemple l’utilisation d’un blindage ou l’augmentation de la distance entre les produits concernés.

Si le variateur n’est pas conforme à la catégorie C1 ou C2, il ne doit pas être installé dans un réseau public basse tension alimentant des locaux résidentiels. Des interférences radioélectriques peuvent se produire lors d’une utilisation sur ce type de réseau. Suivre les instructions d’installation fournies dans le guide d’installation spécifique au produit.

Si les filtres RFI du variateur sont désactivés, le variateur satisfait à la catégorie C4. Dans ce cas, le variateur est destiné à être utilisé dans une installation alimentée par une alimentation qui ne rayonne pas, par exemple un transformateur ou un générateur dédié, ou des lignes souterraines basse tension. Si les instructions d’installation ne sont pas suivies attentivement, des interférences radioélectriques peuvent se produire.

## 8.10.2 Exigences d’émission

Conformément à la norme produit CEM pour les variateurs de fréquence, EN/CEI 61800-3, les exigences CEM dépendent de l’utilisation prévue du variateur. Quatre catégories sont définies dans la norme produit CEM. Les définitions des quatre catégories de conformité sont données au <u>Tableau 51.</u>

**Tableau 51: Catégorie de conformité et utilisation prévue du variateur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie de conformité</strong></th><th><strong>Utilisation prévue du variateur</strong></th></tr>
<tr><td>C1</td><td>Variateurs installés dans des environnements résidentiels, commerciaux ou industriels légers, avec une ten-sion d’alimentation inférieure à 1 000 V.</td></tr>
<tr><td>C2</td><td>Variateurs avec une tension d’alimentation inférieure à 1 000 V, qui ne sont ni enfichables ni amovibles et ne sont pas destinés à être utilisés dans des zones résidentielles. En cas d’installation dans des environne-ments commerciaux ou industriels légers, ils doivent être installés et mis en service par un professionnel.</td></tr>
<tr><td>C3</td><td>Variateurs installés dans des environnements industriels et non destinés à être utilisés dans des environne-ments résidentiels, commerciaux ou industriels légers, avec une tension d’alimentation inférieure à 1 000 V.</td></tr>
<tr><td>C4</td><td>Variateurs installés dans des systèmes complexes dans un environnement industriel, ou avec une tension d’alimentation supérieure ou égale à 1 000 V, ou des courants nominaux supérieurs ou égaux à 400 A.</td></tr>
</table>
</div>

Les variateurs sont conçus pour être conformes à l’une des quatre catégories suivantes, définies dans la norme produit CEM EN/CEI 61800-3.

<span id="page-82"></span>

**Tableau 52: Niveaux de conformité CEM à la longueur maximale du câble moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="4"><strong>Catégorie CEM (code du modèle)</strong></th><th rowspan="4"><strong>Châssis</strong></th><th colspan="6"><strong>Catégorie de conformité EN/CEI 61800-3</strong></th></tr>
<tr><td colspan="3"><strong>Émission transmise</strong></td><td colspan="3"><strong>Émission par rayonne-ment</strong></td></tr>
<tr><td><strong>C1</strong></td><td><strong>C2</strong></td><td><strong>C3</strong></td><td><strong>C1</strong></td><td><strong>C2</strong></td><td><strong>C3</strong></td></tr>
<tr><td colspan="6"><strong>Longueur de câble [m (pi)]</strong></td></tr>
<tr><td>F1 – Filtre combiné C1 et C2</td><td>Fx02-Fx08</td><td>50 (164)</td><td>150 (492)</td><td>150 (492)</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td rowspan="2">F2 – Filtre C2</td><td>Fx02-Fx08</td><td>–</td><td>150 (492)</td><td>150 (492)</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td>Fx09-Fx12</td><td>–</td><td>150 (492)</td><td>150 (492)</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td rowspan="3">F3 – Filtre C3</td><td>Fx02-Fx05</td><td>–</td><td>–</td><td>250 (820)</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td>Fx06-Fx08</td><td>–</td><td>–</td><td>300 (984)</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td>Fx09-Fx12</td><td>–</td><td>–</td><td>150 (492)</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td>F4 – Pas de filtre</td><td>Fx02-Fx12</td><td>–</td><td>–</td><td>–</td><td>Non</td><td>Non</td><td>Non</td></tr>
</table>
</div>

Pour les châssis Fx02-Fx08, les niveaux d’émission sont mesurés avec un seul câble moteur et ne s’appliquent pas aux câbles moteur parallèles. L’utilisation de câbles plus longs que la longueur maximale spécifiée peut entraîner un dépassement des limites de niveau d’émission.

## 8.10.3 Exigences d’immunité

Les variateurs de fréquence sont spécifiés et testés pour répondre aux exigences industrielles en matière d’immunité électromagnétique. La conformité aux limites domestiques est assurée avec une marge de sécurité, car les exigences d’immunité sont inférieures à celles des installations industrielles.

<span id="page-83"></span>
