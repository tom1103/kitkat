# 6.10 E/S (indice de menu 9)

## 6.10.1 Vue d’ensemble des E/S

Le groupe de paramètres 9 contient les paramètres de configuration matérielle des E/S comme les modes de borne, le filtrage des signaux électriques et les plages de signaux.

Ce guide d’application contient uniquement les descriptions des paramètres de l’E/S de base. Les informations sur les paramètres des cartes optionnelles comme l’option codeur/résolveur OC7M0 se trouvent dans le manuel d’utilisation des extensions fonctionnelles iC7.

## 6.10.2 Basic I/O

### 6.10.2.1 État Basic I/O (indice de menu 9.3)

#### P 9.3.1 État des entrées digitales

Affiche le mot d'état des entrées digitales. Chaque bit correspond à l’état d’une entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1614</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0305-20.png){width=701px}

<span id="page-306"></span>

##### Description des paramètres

|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|
|---|---|---|---|
|**P 9.3.2 État des sor**<br>Affiche le mot d'état d<br>**Valeur par défaut :**|**ties digitales**<br>es sorties digitales. Chaque bit repré<br>NA|sente une valeur demandée attribuée<br>**Type de paramètre :**|à une sortie digitale.<br>Plage (\* à \*)|
|**Numéro de**|1615|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|
|**P 9.3.3 Valeur sorti**<br>Affiche la valeur dema<br>**Valeur par défaut :**|**e analogique T31**<br>ndée attribuée à la borne.<br>NA|**Type de paramètre :**|Plage (0 à 20)|
|**Numéro de**<br>**paramètre :**|1613|**Unité :**|–|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**P 9.3.4 Valeur d’ent**<br>Affiche la valeur réelle|**rée analogique T33**<br>de la borne.|||
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-20 à 20)|
|**Numéro de**<br>**paramètre :**|1611|**Unité :**|–|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**P 9.3.5 Valeur d’ent**<br>Affiche la valeur réelle|**rée analogique T34**<br>de la borne.|||
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-20 à 20)|
|**Numéro de**|1612|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**P 9.3.6 Valeur de te**<br>Affiche la température|**mpérature T34**<br>mesurée de la borne.|||
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|**Numéro de**|1616|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

### 6.10.2.2 Entrées/sorties digitales (indice de menu 9.4)

#### 6.10.2.2.1 Entrée impulsions

Une entrée digitale peut être configurée comme entrée impulsion avec le paramètre de mode correspondant. L’entrée impulsions peut être utilisée comme référence de vitesse, de la même manière qu’un signal d’entrée analogique. L’entrée impulsion peut provenir d’un capteur, d’un codeur HTL ou d’autres appareils.

<span id="page-307"></span>

Lorsque le type d’entrée sélectionné est Entrée impulsions, les seuls paramètres actifs pour cette entrée sont Pulse min. et Max. frequency. Le filtre droit est sélectionné automatiquement pour le signal entrant du variateur, de sorte que les paramètres des filtres ne sont pas actifs lorsque l’entrée impulsions est sélectionnée.

Les fréquences d’impulsion minimale et maximale définies correspondent aux références de vitesse minimale et maximale définies dans le groupe de paramètres 5.8.4 Speed Reference.

![](../_img/p0307-04.png){width=682px}

**Illustration 81: Entrée impulsions**

#### 6.10.2.2.2 Réglages généraux (indice de menu 9.4.1)

##### P 9.4.1.1 Mode Entrée digitale

Configurer la logique de fonctionnement de toutes les entrées digitales.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 (mode PNP)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2261</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0307-10.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Mode NPN</td><td>NPN.</td></tr>
<tr><td>2</td><td>Mode PNP</td><td>PNP.</td></tr>
</table>
</div>

#### 6.10.2.2.3 Entrée T13 (indice de menu 9.4.2)

##### P 9.4.2.1 Mode borne T13

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Entrée digitale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2015</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-308"></span>

##### Description des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>3</td><td>Entrée dig.</td><td>La borne est configurée comme entrée booléenne (vrai/faux).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>La borne est configurée comme entrée impulsions. La fréquence représente une valeur analogique.</td></tr>
<tr><td>8</td><td>Entrée codeur A</td><td>La borne est configurée comme une piste de codeur incrémental A.</td></tr>
<tr><td>9</td><td>Entrée codeur B</td><td>La borne est configurée comme une piste de codeur incrémental B.</td></tr>
</table>
</div>

P 9.4.2.2 Inversion du signal T13

Permet de choisir si le signal de la borne est inversé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Non inversé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2291</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0308-06.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Non inversé</td><td>Le signal n’est pas inversé.</td></tr>
<tr><td>1</td><td>Inversé</td><td>Le signal est inversé logiquement.</td></tr>
</table>
</div>

P 9.4.2.3 Temps de filtrage anti-rebond rapide T13

Configurer le temps de filtrage anti-rebond rapide pour la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 63.50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2285</td><td><strong>Unité :</strong></td><td>μs</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.2.4 Temps de filtrage anti-rebond standard T13

Configurer le temps de filtrage anti-rebond standard de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 127.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2024</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.2.5 Temps de réaction T13

Sélectionner le délai de réponse du filtre anti-rebond.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Temps de réaction standard (1 ms))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-309"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>2025</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Temps de réaction standard (1 ms)</td><td>Utiliser l’entrée digitale de la même manière que les autres entrées.</td></tr>
<tr><td>1</td><td>Temps de réaction rapide (0,5 µs)</td><td>Permet un temps de réaction rapide pour certains événements via une entrée digitale.</td></tr>
</table>
</div>

##### P 9.4.2.6 Mode de déclenchement T13

Sélectionner le mode de déclenchement de l’entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2026</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun déclencheur d’événement.</td></tr>
<tr><td>1</td><td>Front montant</td><td>Déclenchement d’un événement au niveau du front montant.</td></tr>
<tr><td>2</td><td>Front descendant</td><td>Déclenchement d’un événement au niveau du front descendant.</td></tr>
<tr><td>3</td><td>Deux fronts</td><td>Déclenchement d’un événement au niveau des fronts montant et descendant.</td></tr>
</table>
</div>

P 9.4.2.7 Fréquence impulsions minimum T13

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2027</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.2.8 Fréquence impulsions maximum T13

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>110000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2028</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-310"></span>

#### 6.10.2.2.4 Entrée T14 (indice de menu 9.4.3)

P 9.4.3.1 Mode borne T14

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Entrée digitale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2016</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>3</td><td>Entrée dig.</td><td>La borne est configurée comme entrée booléenne (vrai/faux).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>La borne est configurée comme entrée impulsions. La fréquence représente une valeur analogique.</td></tr>
<tr><td>8</td><td>Entrée codeur A</td><td>La borne est configurée comme une piste de codeur incrémental A.</td></tr>
<tr><td>9</td><td>Entrée codeur B</td><td>La borne est configurée comme une piste de codeur incrémental B.</td></tr>
</table>
</div>

P 9.4.3.2 Inversion du signal T14

Permet de choisir si le signal de la borne est inversé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Non inversé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2292</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0310-11.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Non inversé</td><td>Le signal n’est pas inversé.</td></tr>
<tr><td>1</td><td>Inversé</td><td>Le signal est inversé logiquement.</td></tr>
</table>
</div>

P 9.4.3.3 Temps de filtrage anti-rebond rapide T14

Configurer le temps de filtrage anti-rebond rapide pour la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 63.50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2286</td><td><strong>Unité :</strong></td><td>μs</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.3.4 Temps de filtrage anti-rebond standard T14

Configurer le temps de filtrage anti-rebond standard de la borne.

<span id="page-311"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 127.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2029</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.3.5 Temps de réaction T14

Sélectionner le délai de réponse du filtre anti-rebond.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Temps de réaction standard (1 ms))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2030</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Temps de réaction standard (1 ms)</td><td>Utiliser l’entrée digitale de la même manière que les autres entrées.</td></tr>
<tr><td>1</td><td>Temps de réaction rapide (0,5 µs)</td><td>Permet un temps de réaction rapide pour certains événements via une entrée digitale.</td></tr>
</table>
</div>

P 9.4.3.6 Mode de déclenchement T14

Sélectionner le mode de déclenchement de l’entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2031</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun déclencheur d’événement.</td></tr>
<tr><td>1</td><td>Front montant</td><td>Déclenchement d’un événement au niveau du front montant.</td></tr>
<tr><td>2</td><td>Front descendant</td><td>Déclenchement d’un événement au niveau du front descendant.</td></tr>
<tr><td>3</td><td>Deux fronts</td><td>Déclenchement d’un événement au niveau des fronts montant et descendant.</td></tr>
</table>
</div>

P 9.4.3.7 Fréquence impulsions minimum T14

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2032</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-312"></span>

P 9.4.3.8 Fréquence impulsions maximum T14

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>110000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2033</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.10.2.2.5 Entrée/sortie T15 (indice de menu 9.4.4)

P 9.4.4.1 Mode borne T15

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Entrée digitale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2022</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>1</td><td>Sortie digitale</td><td>Configure la borne comme sortie booléenne vrai/faux.</td></tr>
<tr><td>2</td><td>Sortie impulsions</td><td>Configure la borne comme sortie analogique en fonction de la fréquence d’impulsion.</td></tr>
<tr><td>3</td><td>Entrée dig.</td><td>La borne est configurée comme entrée booléenne (vrai/faux).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>La borne est configurée comme entrée impulsions. La fréquence représente une valeur analogique.</td></tr>
<tr><td>8</td><td>Entrée codeur A</td><td>La borne est configurée comme une piste de codeur incrémental A.</td></tr>
<tr><td>9</td><td>Entrée codeur B</td><td>La borne est configurée comme une piste de codeur incrémental B.</td></tr>
</table>
</div>

P 9.4.4.2 Inversion du signal T15

Permet de choisir si le signal de la borne est inversé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Non inversé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2295</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-313"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Non inversé</td><td>Le signal n’est pas inversé.</td></tr>
<tr><td>1</td><td>Inversé</td><td>Le signal est inversé logiquement.</td></tr>
</table>
</div>

P 9.4.4.3 Temps de filtrage anti-rebond rapide T15

Configurer le temps de filtrage anti-rebond rapide pour la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 63.50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2289</td><td><strong>Unité :</strong></td><td>μs</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.4.4 Temps de filtrage anti-rebond standard T15

Configurer le temps de filtrage anti-rebond standard de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 127.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2297</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.4.5 Temps de réaction T15

Sélectionner le délai de réponse du filtre anti-rebond.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Temps de réaction standard (1 ms))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2299</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Temps de réaction standard (1 ms)</td><td>Utiliser l’entrée digitale de la même manière que les autres entrées.</td></tr>
<tr><td>1</td><td>Temps de réaction rapide (0,5 µs)</td><td>Permet un temps de réaction rapide pour certains événements via une entrée digitale.</td></tr>
</table>
</div>

P 9.4.4.6 Mode de déclenchement T15

Sélectionner le mode de déclenchement de l’entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2044</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-314"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun déclencheur d’événement.</td></tr>
<tr><td>1</td><td>Front montant</td><td>Déclenchement d’un événement au niveau du front montant.</td></tr>
<tr><td>2</td><td>Front descendant</td><td>Déclenchement d’un événement au niveau du front descendant.</td></tr>
<tr><td>3</td><td>Deux fronts</td><td>Déclenchement d’un événement au niveau des fronts montant et descendant.</td></tr>
</table>
</div>

P 9.4.4.7 Fréquence impulsions minimum T15

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2045</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.4.8 Fréquence impulsions maximum T15

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>110000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2046</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.4.4.9 Logique Sortie digitale T15

Sélectionner la logique de fonctionnement de la sortie digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Trois états)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2047</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Trois états</td><td>Désactiver la sortie (impédance élevée).</td></tr>
<tr><td>1</td><td>NPN</td><td>NPN.</td></tr>
<tr><td>2</td><td>PNP</td><td>PNP.</td></tr>
<tr><td>3</td><td>Push pull</td><td>La borne peut être à la fois une charge et une source.</td></tr>
</table>
</div>

P 9.4.4.10 Fréquence impulsions minimum sortie T15

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2048</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
</table>
</div>

![](../_img/p0314-16.png){width=701px}

<span id="page-315"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.4.11 Fréquence impulsions maximum sortie T15

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2049</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.10.2.2.6 Entrée/Sortie T16 (indice de menu 9.4.5)

P 9.4.5.1 Mode borne T16

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Entrée digitale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2298</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>1</td><td>Sortie digitale</td><td>Configure la borne comme sortie booléenne vrai/faux.</td></tr>
<tr><td>2</td><td>Sortie impulsions</td><td>Configure la borne comme sortie analogique en fonction de la fréquence d’impulsion.</td></tr>
<tr><td>3</td><td>Entrée dig.</td><td>La borne est configurée comme entrée booléenne (vrai/faux).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>La borne est configurée comme entrée impulsions. La fréquence représente une valeur analogique.</td></tr>
<tr><td>8</td><td>Entrée codeur A</td><td>La borne est configurée comme une piste de codeur incrémental A.</td></tr>
<tr><td>9</td><td>Entrée codeur B</td><td>La borne est configurée comme une piste de codeur incrémental B.</td></tr>
</table>
</div>

P 9.4.5.2 Inversion du signal T16

Permet de choisir si le signal de la borne est inversé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Non inversé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2296</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-316"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Non inversé</td><td>Le signal n’est pas inversé.</td></tr>
<tr><td>1</td><td>Inversé</td><td>Le signal est inversé logiquement.</td></tr>
</table>
</div>

P 9.4.5.3 Temps de filtrage anti-rebond rapide T16

Configurer le temps de filtrage anti-rebond rapide pour la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 63.50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2290</td><td><strong>Unité :</strong></td><td>μs</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.5.4 Temps de filtrage anti-rebond standard T16

Configurer le temps de filtrage anti-rebond standard de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 127.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2260</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.5.5 Temps de réaction T16

Sélectionner le délai de réponse du filtre anti-rebond.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Temps de réaction standard (1 ms))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2052</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Temps de réaction standard (1 ms)</td><td>Utiliser l’entrée digitale de la même manière que les autres entrées.</td></tr>
<tr><td>1</td><td>Temps de réaction rapide (0,5 µs)</td><td>Permet un temps de réaction rapide pour certains événements via une entrée digitale.</td></tr>
</table>
</div>

P 9.4.5.6 Mode de déclenchement T16

Sélectionner le mode de déclenchement de l’entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2053</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-317"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun déclencheur d’événement.</td></tr>
<tr><td>1</td><td>Front montant</td><td>Déclenchement d’un événement au niveau du front montant.</td></tr>
<tr><td>2</td><td>Front descendant</td><td>Déclenchement d’un événement au niveau du front descendant.</td></tr>
<tr><td>3</td><td>Deux fronts</td><td>Déclenchement d’un événement au niveau des fronts montant et descendant.</td></tr>
</table>
</div>

P 9.4.5.7 Fréquence impulsions minimum T16

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2054</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.5.8 Fréquence impulsions maximum T16

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>110000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2055</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.5.9 Type de sortie digitale T16

Sélectionner la logique de fonctionnement de la sortie digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Trois états)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2056</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Trois états</td><td>Désactiver la sortie (impédance élevée).</td></tr>
<tr><td>1</td><td>NPN</td><td>NPN.</td></tr>
<tr><td>2</td><td>PNP</td><td>PNP.</td></tr>
<tr><td>3</td><td>Push pull</td><td>La borne peut être à la fois une charge et une source.</td></tr>
</table>
</div>

P 9.4.5.10 Fréquence impulsions minimum sortie T16

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2051</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
</table>
</div>

![](../_img/p0317-16.png){width=701px}

<span id="page-318"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.5.11 Fréquence impulsions maximum sortie T16

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2050</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.10.2.2.7 Entrée T17 (indice de menu 9.4.6)

P 9.4.6.1 Mode borne T17

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Entrée digitale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2017</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>3</td><td>Entrée dig.</td><td>La borne est configurée comme entrée booléenne (vrai/faux).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>La borne est configurée comme entrée impulsions. La fréquence représente une valeur analogique.</td></tr>
<tr><td>8</td><td>Entrée codeur A</td><td>La borne est configurée comme une piste de codeur incrémental A.</td></tr>
<tr><td>9</td><td>Entrée codeur B</td><td>La borne est configurée comme une piste de codeur incrémental B.</td></tr>
</table>
</div>

##### P 9.4.6.2 Inversion du signal T17

Permet de choisir si le signal de la borne est inversé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Non inversé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2293</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0318-14.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Non inversé</td><td>Le signal n’est pas inversé.</td></tr>
<tr><td>1</td><td>Inversé</td><td>Le signal est inversé logiquement.</td></tr>
</table>
</div>

![](../_img/p0318-17.png){width=701px}

<span id="page-319"></span>

##### P 9.4.6.3 Temps de filtrage anti-rebond rapide T17

Configurer le temps de filtrage anti-rebond rapide pour la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 63.50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2287</td><td><strong>Unité :</strong></td><td>μs</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.6.4 Temps de filtrage anti-rebond standard T17

Configurer le temps de filtrage anti-rebond standard de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 127.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2034</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.6.5 Temps de réaction T17

Sélectionner le délai de réponse du filtre anti-rebond.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Temps de réaction standard (1 ms))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2035</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Temps de réaction standard (1 ms)</td><td>Utiliser l’entrée digitale de la même manière que les autres entrées.</td></tr>
<tr><td>1</td><td>Temps de réaction rapide (0,5 µs)</td><td>Permet un temps de réaction rapide pour certains événements via une entrée digitale.</td></tr>
</table>
</div>

P 9.4.6.6 Mode de déclenchement T17

Sélectionner le mode de déclenchement de l’entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2036</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun déclencheur d’événement.</td></tr>
<tr><td>1</td><td>Front montant</td><td>Déclenchement d’un événement au niveau du front montant.</td></tr>
</table>
</div>

<span id="page-320"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>2</td><td>Front descendant</td><td>Déclenchement d’un événement au niveau du front descendant.</td></tr>
<tr><td>3</td><td>Deux fronts</td><td>Déclenchement d’un événement au niveau des fronts montant et descendant.</td></tr>
</table>
</div>

P 9.4.6.7 Fréquence impulsions minimum T17

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2037</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.6.8 Fréquence impulsions maximum T17

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>110000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2038</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.10.2.2.8 Entrée T18 (indice de menu 9.4.7)

P 9.4.7.1 Mode borne T18

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Entrée digitale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2018</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>3</td><td>Entrée dig.</td><td>La borne est configurée comme entrée booléenne (vrai/faux).</td></tr>
<tr><td>4</td><td>Pulse input</td><td>La borne est configurée comme entrée impulsions. La fréquence représente une valeur analogique.</td></tr>
<tr><td>8</td><td>Entrée codeur A</td><td>La borne est configurée comme une piste de codeur incrémental A.</td></tr>
<tr><td>9</td><td>Entrée codeur B</td><td>La borne est configurée comme une piste de codeur incrémental B.</td></tr>
</table>
</div>

P 9.4.7.2 Inversion du signal T18

Permet de choisir si le signal de la borne est inversé.

<span id="page-321"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Non inversé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2294</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0321-03.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Non inversé</td><td>Le signal n’est pas inversé.</td></tr>
<tr><td>1</td><td>Inversé</td><td>Le signal est inversé logiquement.</td></tr>
</table>
</div>

P 9.4.7.3 Temps de filtrage anti-rebond rapide T18

Configurer le temps de filtrage anti-rebond rapide pour la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 63.50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2288</td><td><strong>Unité :</strong></td><td>μs</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.7.4 Temps de filtrage anti-rebond standard T18

Configurer le temps de filtrage anti-rebond standard de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 127.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2039</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.4.7.5 Temps de réaction T18

Sélectionner le délai de réponse du filtre anti-rebond.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Temps de réaction standard (1 ms))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2040</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Temps de réaction standard (1 ms)</td><td>Utiliser l’entrée digitale de la même manière que les autres entrées.</td></tr>
<tr><td>1</td><td>Temps de réaction rapide (0,5 µs)</td><td>Permet un temps de réaction rapide pour certains événements via une entrée digitale.</td></tr>
</table>
</div>

P 9.4.7.6 Mode de déclenchement T18

Sélectionner le mode de déclenchement de l’entrée digitale.

<span id="page-322"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2041</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun déclencheur d’événement.</td></tr>
<tr><td>1</td><td>Front montant</td><td>Déclenchement d’un événement au niveau du front montant.</td></tr>
<tr><td>2</td><td>Front descendant</td><td>Déclenchement d’un événement au niveau du front descendant.</td></tr>
<tr><td>3</td><td>Deux fronts</td><td>Déclenchement d’un événement au niveau des fronts montant et descendant.</td></tr>
</table>
</div>

##### P 9.4.7.7 Fréquence impulsions minimum T18

Configurer la fréquence représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2042</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.4.7.8 Fréquence impulsions maximum T18

Configurer la fréquence représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>110000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 110000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2043</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.10.2.2.9 Configuration de codeur (indice de menu 9.4.8)

##### P 9.4.8.1 Résolution du codeur

Configurer la résolution du codeur en impulsions par rotation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1024</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2262</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.4.8.2 Inversion sens rotation codeur

Le sens de rotation du codeur peut être inversé pour correspondre au sens de rotation du moteur sans modifier le câblage du codeur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (désactivé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2269</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0322-18.png){width=701px}

<span id="page-323"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

6.10.2.3 **Entrées/sorties analogiques (indice de menu 9.5)** 6.10.2.3.1 **Sortie T31 (indice de menu 9.5.1)**

P 9.5.1.1 Mode borne T31

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5 (Sortie analogique)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2019</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0323-08.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>5</td><td>Sortie analogique</td><td>Configure la borne comme sortie analogique.</td></tr>
</table>
</div>

##### P 9.5.1.2 Type de borne T31

Sélectionner le type de borne. Si la tension est sélectionnée, l’unité est V. Si le courant est sélectionné, l’unité est mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Inactif)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2284</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0323-14.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Tension</td><td>Borne réglée sur le mode tension.</td></tr>
<tr><td>2</td><td>Courant</td><td>Borne réglée sur le mode actuel.</td></tr>
</table>
</div>

P 9.5.1.3 Valeur minimale T31

Configurer la tension ou le courant représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 20)</td></tr>
</table>
</div>

<span id="page-324"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>2283</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.1.4 Valeur maximale T31

Configurer la tension ou le courant représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2282</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.10.2.3.2 Entrée T33 (indice de menu 9.5.2)

P 9.5.2.1 Mode borne T33

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>6 (Entrée analogique)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2020</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>6</td><td>Entrée analogique</td><td>Configure la borne comme entrée analogique.</td></tr>
</table>
</div>

##### P 9.5.2.2 Type de borne T33

Sélectionner le type de borne. Si la tension est sélectionnée, l’unité est V. Si le courant est sélectionné, l’unité est mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Tension)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2273</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0324-14.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Tension</td><td>Borne réglée sur le mode tension.</td></tr>
<tr><td>2</td><td>Courant</td><td>Borne réglée sur le mode actuel.</td></tr>
</table>
</div>

##### P 9.5.2.3 Valeur minimale T33

Configurer la tension ou le courant représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-20 à 20)</td></tr>
</table>
</div>

<span id="page-325"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>2272</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.5.2.4 Valeur maximale T33

Configurer la tension ou le courant représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-20 à 20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2271</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.5.2.5 Temps de filtrage T33

Configurer le temps de filtrage de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 60000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2270</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.2.6 Valeur seuil zéro signal T33

Configurer la valeur du seuil zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-20 à 20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2274</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.5.2.7 Valeur temporisation zéro signal T33

Configurer la valeur de temporisation zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 60)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2275</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### 6.10.2.3.3 Entrée T34 (indice de menu 9.5.3)

P 9.5.3.1 Mode borne T34

Sélectionner le mode de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>6 (Entrée analogique)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2021</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-326"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>6</td><td>Entrée analogique</td><td>Configure la borne comme entrée analogique.</td></tr>
<tr><td>7</td><td>Entrée de température</td><td>Configure la borne en tant qu’entrée de capteur de température.</td></tr>
</table>
</div>

###### P 9.5.3.2 Type de borne T34

Sélectionner le type de borne. Si la tension est sélectionnée, l’unité est V. Si le courant est sélectionné, l’unité est mA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Tension)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2279</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0326-07.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Tension</td><td>Borne réglée sur le mode tension.</td></tr>
<tr><td>2</td><td>Courant</td><td>Borne réglée sur le mode actuel.</td></tr>
</table>
</div>

###### P 9.5.3.3 Valeur minimale T34

Configurer la tension ou le courant représentant 0 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-20 à 20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2278</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

###### P 9.5.3.4 Valeur maximale T34

Configurer la tension ou le courant représentant 100 % du signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-20 à 20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2277</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

###### P 9.5.3.5 Temps de filtrage T34

Configurer le temps de filtrage de la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 60000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2276</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 9.5.3.6 Valeur seuil zéro signal T34

<span id="page-327"></span>

Configurer la valeur du seuil zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>-10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-20 à 20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2280</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

###### P 9.5.3.7 Valeur temporisation zéro signal T34

Configurer la valeur de temporisation zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 60)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2281</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

###### P 9.5.3.8 Type de capteur de température T34

Sélectionner le type de capteur de température connecté à la borne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun capteur)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1617</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de capteur</td><td>Aucun capteur sélectionné.</td></tr>
<tr><td>4</td><td>Pt1000</td><td>Capteur de température Pt1000 (1 kΩ à une température ambiante de 0 °C).</td></tr>
<tr><td>5</td><td>Ni1000Tk5000</td><td>Capteur de température standard Ni1000Tk5000 TC5 (1 kΩ à une température ambiante de 0 °C).</td></tr>
<tr><td>6</td><td>Ni1000Tk6180</td><td>Capteur de température standard Ni1000Tk6180 DIN43760 (1 kΩ à une température ambiante de 0 °C).</td></tr>
<tr><td>7</td><td>KTY84-1x0</td><td>Capteur de température KTY84-1x0 (1 kΩ à une température ambiante de 100 °C).</td></tr>
<tr><td>8</td><td>KTY84-151</td><td>Capteur de température KTY84-151 (950 à 1 000 Ω à une température ambiante de 100 °C).</td></tr>
<tr><td>9</td><td>KTY84-152</td><td>Capteur de température KTY84-152 (1 000 à 1 050 Ω à une température ambiante de 100 °C).</td></tr>
<tr><td>10</td><td>KTY81/82-1x0</td><td>Capteur de température KTY81/82-1x0 (1 kΩ à une température ambiante de 25 °C).</td></tr>
<tr><td>11</td><td>KTY81/82-121</td><td>Capteur de température KTY81/82-121 (980 à 1 000 Ω à une température ambiante de 25 °C).</td></tr>
</table>
</div>

<span id="page-328"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>12</td><td>KTY81/82-122</td><td>Capteur de température KTY81/82-122 (1 000 à 1 020 Ω à une température ambiante de 25 °C).</td></tr>
<tr><td>13</td><td>KTY81/82-151</td><td>Capteur de température KTY81/82-151 (950 à 1 000 Ω à une température ambiante de 25 °C).</td></tr>
<tr><td>14</td><td>KTY81/82-152</td><td>Capteur de température KTY81/82-152 (1 000 à 1 050 Ω à une température ambiante de 25 °C).</td></tr>
<tr><td>15</td><td>KTY81/82-2x0</td><td>Capteur de température KTY81/82-2x0 (2 kΩ à une température ambiante de 25 °C).</td></tr>
<tr><td>16</td><td>KTY81/82-221</td><td>Capteur de température KTY81/82-221 (1 960 à 2 000 Ω à une température ambiante de 25 °C).</td></tr>
<tr><td>17</td><td>KTY81/82-222</td><td>Capteur de température KTY81/82-222 (2 000 à 2 040 Ω à une température ambiante de 25 °C).</td></tr>
<tr><td>18</td><td>KTY81/82-251</td><td>Capteur de température KTY81/82-251 (1 900 à 2 000 Ω à une température ambiante de 25 °C).</td></tr>
<tr><td>19</td><td>KTY81/82-252</td><td>Capteur de température KTY81/82-252 (2 000 à 2 100 Ω à une température ambiante de 25 °C).</td></tr>
</table>
</div>
