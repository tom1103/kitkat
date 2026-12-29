# 4.6 Installation

## 4.6.1 Installation des variateurs de fréquence avec STO, SS1-t et prise en charge du bus de terrain de sécurité (+BEF2)

##### Conditions préalables:

Pour le raccordement du moteur, la connexion au réseau CA et le câblage de commande, suivre les consignes d’installation sûre se trouvant dans la documentation fournie avec le variateur.

Tout le câblage lié à la sécurité fonctionnelle doit être effectué sur les borniers X31 et X32. Voir l’Illustration 16 pour connaître l’emplacement des bornes.

<span id="page-42"></span>

**REMARQUE**

Si des câbles multibrins sont utilisés au cours de l’installation, des embouts ou d’autres moyens appropriés doivent être utilisés pour éviter qu’un seul brin ne court-circuite les broches voisines.

![](../_img/p0042-03.png){width=682px}

**Illustration 16: Bornes de sécurité fonctionnelle**

**Tableau 32: Bornes d’E/S de sécurité fonctionnelle dans les variateurs de fréquence**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Borne X31</strong></th><th colspan="3"><strong>Borne X32</strong></th></tr>
<tr><td><strong>Numérotation</strong></td><td><strong>Nom de la borne</strong></td><td><strong>Fonctions</strong></td><td><strong>Numérotation</strong></td><td><strong>Nom de la borne</strong></td><td><strong>Fonctions</strong></td></tr>
<tr><td>41</td><td>24 V</td><td>+ Sortie 24 V CC</td><td>45</td><td>GND</td><td>0 V/GND</td></tr>
<tr><td>42</td><td>S.INA+</td><td>+ Entrée de sécurité canal A</td><td>46</td><td>S.INA-</td><td>- Entrée de sécurité canal A</td></tr>
<tr><td>43</td><td>S.INB+</td><td>+ Entrée de sécurité canal B</td><td>47</td><td>S.INB-</td><td>- Entrée de sécurité canal B</td></tr>
<tr><td>44</td><td>S.FB+</td><td>+ Retour STO</td><td>48</td><td>S.FB-</td><td>- Retour STO</td></tr>
</table>
</div>

Le variateur de fréquence est livré sans aucun câble aux bornes d’E/S de sécurité fonctionnelle. Par conséquent, toutes les entrées de sécurité sont mises hors tension et la fonction STO est active dans la configuration par défaut.

1. Si la fonction de sécurité STO n’est pas nécessaire :

   - Câbler le bornier comme indiqué à l’Illustration 17, ou utiliser les cavaliers STO du sac d’accessoires et les monter sur X31 et

<span id="page-43"></span>

X32. Cela garantit que les deux entrées de sécurité sont alimentées en 24 V CC pour permettre un fonctionnement normal.

![](../_img/p0043-02.png){width=627px}

**Illustration 17: Bornier câblé (à gauche) et cavalier STO (à droite)**

- Configurer le paramètre de la fonction STO Activation Configuration (A) (Configuration activation) sur Energized (Function always off) (Sous tension (fonction toujours désactivée)). Pour plus d’informations sur le paramètre, voir <u>4.4.2 Paramètres généraux de sécurité fonctionnelle.</u>

## 4.6.2 Exemples de raccordement

En raison de l’isolation galvanique des entrées STO, divers raccordements et différentes polarités sont possibles dans le câblage. Par exemple, raccorder un actionneur de sécurité aux bornes d’entrée STO, et régler les références de tension comme indiqué sur l’Illustration 18 et l’Illustration 19. Les configurations avec le même niveau de tension sur les deux canaux (+24 V) sont prises en charge, mais aussi celles avec des niveaux de tension différents (+24 V et GND).

**REMARQUE**

#### NIVEAU DE TENSION DANGEREUX

- Pour éviter l’accumulation et le décalage des tensions à un niveau dangereux, la PELV GND du variateur et le dispositif de sécurité externe doivent être interconnectés.

![](../_img/p0043-10.png){width=682px}

**Illustration 18: Exemple de raccordement STO utilisant les mêmes polarités (canal A et canal B = 24 V)**

<span id="page-44"></span>

![](../_img/p0044-01.png){width=682px}

**Illustration 19: Exemple de raccordement STO utilisant différentes polarités**

Pour d’autres exemples de câblage, se reporter à la documentation de l’application logicielle.
