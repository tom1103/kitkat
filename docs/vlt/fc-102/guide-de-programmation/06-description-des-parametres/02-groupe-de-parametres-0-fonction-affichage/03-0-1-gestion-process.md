# 6.2.3 0-1* Gestion process

Définir et contrôler les configurations des paramètres individuels. Le variateur propose quatre configurations de paramètres qui peuvent être programmées indépendamment les unes des autres. Cela rend le variateur très flexible et permet de résoudre des problèmes de fonctionnalité de contrôle avancé, tout en économisant souvent le coût d’un équipement de contrôle externe. Les configuration des paramètres peuvent être utilisées pour programmer le variateur pour qu’il fonctionne selon un schéma de contrôle dans un process (p. ex. moteur 1 pour mouvement horizontal) et un autre schéma de contrôle dans un autre process (p. ex. moteur 2 pour mouvement vertical). En outre, elles peuvent être utilisées lors de la fabrication de machines pour programmer à l’identique tous les variateurs installés en usine pour différents types de machines dans une plage de paramètres identiques. Lors de la production/mise en service, il suffit de sélectionner un process spécifique en fonction de la machine sur laquelle le variateur est installé.

Le process actif est le process dans lequel le variateur fonctionne actuellement. Le process actif peut être sélectionné au paramètre 0-10 Process actuel et s’affiche sur le LCP. En utilisant multi process, il est possible de basculer entre les process lorsque le variateur fonctionne, ou celui-ci peut être arrêté via des ordres d’entrée digitale ou de communication série. S’il est nécessaire de modifier des process pendant que le variateur fonctionne, s’assurer que le paramètre 0-12 Ce réglage lié à est programmé en conséquence. Le paramètre 0-11 Programmer process permet de modifier des paramètres dans n’importe quel process sans interrompre le fonctionnement du variateur dans son process actif. Si des réglages de paramètres similaires sont requis dans différents process, il est possible de copier des réglages entre les process pour accélérer la mise en service à l’aide du paramètre 0-51 Copie process.

Utiliser le paramètre 0-51 Copie process pour copier un process vers un ou vers tous les autres process. Arrêter le variateur avant de passer d’un process à l’autre lorsque les paramètres marqués comme FAUX dans le champ _Changement pendant l’exploitation_ ont des valeurs différentes. Pour éviter tout conflit de réglages d’un même paramètre dans deux process différents, lier les process ensemble à l’aide du paramètre 0-12 Ce réglage lié à. Les paramètres qui ne sont pas modifiables en cours de fonctionnement sont marqués comme FAUX dans le champ _Changement pendant l’exploitation_ .

### 0-10 Process actuel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Proc.1</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le process pour contrôler les fonctions du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Process usine</td><td>Ne peut pas être modifié. Renferme l’ensemble des données et peut être utilisé comme source lors du rétablissement des autres process à un état connu.</td></tr>
<tr><td>[1]*</td><td>Proc.1</td><td>[1] Proc.1 à [4] Proc.4 sont les quatre configurations de paramètres distinctes dans lesquelles tous les paramètres peuvent être programmés.</td></tr>
<tr><td>[2]</td><td>Proc.2</td><td></td></tr>
<tr><td>[3]</td><td>Proc.3</td><td></td></tr>
</table>
</div>

<span id="page-53"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Proc.4</td><td></td></tr>
<tr><td>[9]</td><td>Multi process</td><td>Sélections de process à distance en utilisant des entrées digitales et le port de communication série. Ce process utilise les réglages du paramètre 0-12 Ce réglage lié à. Arrêter le variateur avant d’effectuer des modifications sur les fonctions boucle ouverte et boucle fermée.</td></tr>
</table>
</div>

![](../../_img/p0053-02.png){width=682px}

*Illustration 27: Modification de process*

### 0-11 Programmer process

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[9] Process actuel</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner process à programmer pendant fct.

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Process usine</td><td>Ne peut pas être modifié. Renferme l’ensemble des données et peut être utilisé comme source lors du rétablissement des autres process à un état connu.</td></tr>
<tr><td>[1]</td><td>Proc.1</td><td></td></tr>
<tr><td>[2]</td><td>Proc.2</td><td></td></tr>
<tr><td>[3]</td><td>Proc.3</td><td></td></tr>
<tr><td>[4]</td><td>Proc.4</td><td></td></tr>
<tr><td>[9]</td><td>Process actuel</td><td></td></tr>
</table>
</div>

### 0-12 Ce réglage lié à

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Non lié</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Pour permettre des modifications sans conflit de l’un des process vers l’autre en cours de fonctionnement, lier les process contenant des paramètres qui ne sont pas modifiables en cours de fonctionnement. La liaison assure la synchronisation des valeurs de paramètre non modifiables en cours de fonctionnement lorsque l’on passe d’un process à un autre en cours de fonctionnement. Les paramètres non modifiables en cours de fonctionnement sont signalés FAUX dans le champ _Changement pendant l’exploitation_ . Le paramètre 0-12 Ce réglage lié à est utilisé par [9] Multi process au paramètre 0-10 Process actuel. Multi process est utilisé pour passer d’un process à un autre en cours de fonctionnement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Non lié</td><td></td></tr>
<tr><td>[1]</td><td>Proc.1</td><td></td></tr>
<tr><td>[2]</td><td>Proc.2</td><td></td></tr>
<tr><td>[3]</td><td>Proc.3</td><td></td></tr>
<tr><td>[4]</td><td>Proc.4</td><td></td></tr>
</table>
</div>

#### Exemple

Utiliser multi process pour passer du process 1 au process 2 pendant que le moteur tourne. Programmer sur Proc.1, puis s’assurer que le process 1 et le process 2 sont synchronisés (ou liés). La synchronisation peut se faire suivant deux procédures :

- Sélectionner les options suivantes :

   - ¢ [2] Proc.2 au paramètre 0-11 Programmer process

   - ¢ Régler le paramètre 0-12 Ce réglage lié à sur [1] Proc.1.

<span id="page-55"></span>

![](../../_img/p0055-01.png){width=638px}

**Illustration 28: Proc.1**

l Tout en étant sur Proc.1, copier le process 1 vers le process 2. Régler ensuite le paramètre 0-12 Ce réglage lié à sur [2] Proc.2.

![](../../_img/p0055-04.png){width=661px}

**Illustration 29: Proc.2**

### 0-13 Lecture: Réglages joints

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255, tableau [5]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher une liste de tous les process liés les uns aux autres à l’aide du paramètre 0-12 Ce réglage lié à. Le paramètre comporte un indice pour chaque configuration des paramètres. La valeur pour chaque indice représente les process liés à chaque configuration des paramètres.

**Tableau 12: Exemple de liaison de configuration**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Valeur LCP</strong></th></tr>
<tr><td>0</td><td>{0}</td></tr>
<tr><td>1</td><td>{1,2}</td></tr>
<tr><td>2</td><td>{1,2}</td></tr>
<tr><td>3</td><td>{3}</td></tr>
<tr><td>4</td><td>{4}</td></tr>
</table>
</div>

0-14 Lecture: Prog. process/canal

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -2147483648 à 2147483647</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

![](../../_img/p0055-13.png){width=720px}

<span id="page-56"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le réglage du paramètre 0-11 Programmer process pour chacun des quatre canaux de communication différents. Lorsque l’affichage est hexadécimal, comme c’est le cas dans le LCP, chaque numéro représente un canal. Les numéros 1 à 4 représentent un numéro de process ; F correspond au réglage d’usine et A au process actif. Les canaux sont, de droite à gauche : LCP, FC bus, USB, HPFB1-5.

#### Exemple

Le nombre AAAAAA21h signifie :

- Le variateur a reçu le réglage de process 2 via un canal de bus de terrain. La sélection est reflétée dans le paramètre 0-11 Programmer process.

- Un utilisateur a sélectionné Proc.1 via le LCP.

- Tous les autres canaux utilisent le process actif.

### 0-15 Readout: Actual Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Permet d’afficher le process actif, même quand [9] Multi process est sélectionné au paramètre 0-10 Process actuel.

### 0-17 Active Fire Mode Setup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Relever la configuration du mode incendie actif sélectionné via les entrées digitales ou le bus de terrain.
