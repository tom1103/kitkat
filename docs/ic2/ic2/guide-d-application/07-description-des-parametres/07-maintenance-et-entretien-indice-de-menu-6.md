# 7.7 Maintenance et entretien (indice de menu 6)

## 7.7.1 État (indice de menu 6.1)

#### P 6.1.1 N° dernier défaut

Utiliser ce paramètre pour afficher les mémoires des défauts. 10 mémoires des défauts peuvent être visualisées. 0 comprend le défaut le plus récent enregistré et 9 le défaut le plus ancien.

<span id="page-189"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-255)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1530</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.1.2 Heures de fonctionnement

Utiliser ce paramètre pour afficher le nombre d’heures de fonctionnement du variateur de fréquence. La valeur est enregistrée à la mise hors tension du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-2147483647)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1500</td><td><strong>Unité :</strong></td><td>h</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.1.3 Heures fonction.

Utiliser ce paramètre pour afficher le nombre d’heures de fonctionnement du moteur. Réinitialiser le compteur à l’aide du P 6.1.9 Reset compt. heures de fonction. La valeur est enregistrée à la mise hors tension du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-2147483647)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1501</td><td><strong>Unité :</strong></td><td>h</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.1.4 Compteur kWh

Enregistre la consommation du moteur sous forme de valeur moyenne sur une heure. Réinitialiser le compteur dans le P 6.1.8 Reset comp. kWh.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-2147483647)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1502</td><td><strong>Unité :</strong></td><td>kWh</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.1.5 Nombre de mises sous tension

Utiliser ce paramètre pour afficher le nombre de mises sous tension du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-2147483647)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1503</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.1.6 Nombre Surtemp.

Utiliser ce paramètre pour afficher le nombre de défauts de température du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1504</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0189-17.png){width=720px}

<span id="page-190"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.1.7 Nombre Surtensions

Utiliser ce paramètre pour afficher le nombre de surtensions pour le variateur de fréquence depuis la production.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1505</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.1.8 Reset comp. kWh

Utiliser ce paramètre pour remettre le compteur kWh à zéro (voir P 6.1.4 Compteur kWh).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Pas de reset]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1506</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections disponibles pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de reset</td></tr>
<tr><td>1</td><td>Reset compteur</td></tr>
</table>
</div>

#### P 6.1.9 Reset compt. heures de fonction.

Utiliser ce paramètre pour remettre le compteur d’heures de fonctionnement à zéro (voir P 6.1.3 Heures fonction.).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Pas de reset]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1507</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de reset</td></tr>
<tr><td>1</td><td>Reset compteur</td></tr>
</table>
</div>

#### P 6.1.10 Cause du défaut interne

Utiliser ce paramètre pour afficher une description de l’erreur. Ce paramètre est utilisé conjointement avec le défaut 38 Défaut interne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32767-32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1531</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

<span id="page-191"></span>

#### P 6.1.11 Mémoire déf. : Temps

Utiliser ce paramètre pour afficher l’heure à laquelle l’événement enregistré s’est produit. L’heure est mesurée en secondes dès le démarrage du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-2147483647)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1532</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

## 7.7.2 Informations sur le logiciel (indice de menu 6.2)

#### P 6.2.1 Version application

Utiliser ce paramètre pour afficher la version logicielle combinée composée du logiciel de puissance et du logiciel de commande.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1543</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.2.2 N°logic. carte ctrl.

Utiliser ce paramètre pour afficher le numéro de version logicielle de la carte de commande.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1549</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.2.3 N°logic. carte puis

Utiliser ce paramètre pour afficher le numéro de version logicielle de la carte de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1550</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.2.7 Vers.logic.ECP

Afficher le numéro d’identification ECP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1548</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

## 7.7.3 Ventilateur de refroidissement (indice de menu 6.5)

#### P 6.5.1 Mode commande ventilateur

Utiliser ce paramètre pour sélectionner le mode de commande du ventilateur.

<span id="page-192"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>7 [Actif lorsque l’onduleur est sous tension, sinon Inactif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1452</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>5</td><td>Mode marche constant</td></tr>
<tr><td>6</td><td>Mode arrêt constant</td></tr>
<tr><td>7</td><td>Actif lorsque l’onduleur est sous tension, sinon Inactif</td></tr>
</table>
</div>

## 7.7.4 Gestion des paramètres (indice de menu 6.6)

#### P 6.6.1 Process actif

Utiliser ce paramètre pour sélectionner le process permettant de commander les fonctions du variateur. Utiliser Multi process pour la sélection à distance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>10</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>1</td><td>Proc.1</td></tr>
<tr><td>2</td><td>Proc.2</td></tr>
<tr><td>9</td><td>Multi process</td></tr>
</table>
</div>

#### P 6.6.2 Programmation process

Utiliser ce paramètre pour sélectionner le process à modifier. Le process est configuré par le panneau de commande lors de son accès par le panneau de commande, et par RS-485 lors de son accès par RS-485.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>11</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>1</td><td>Proc.1</td></tr>
<tr><td>2</td><td>Proc.2</td></tr>
<tr><td>9</td><td>Process actuel</td></tr>
</table>
</div>

![](../_img/p0192-15.png){width=701px}

<span id="page-193"></span>

#### P 6.6.3 Liens Process

Utiliser ce paramètre pour relier ou dissocier les process. Le lien assure la synchronisation des paramètres qui ne peuvent pas être modifiés lorsque le moteur est en marche. Lorsque les process sont liés, il est possible de passer d’un process à un autre pendant le fonctionnement. Lors de la sélection d’un lien, les valeurs des paramètres de Modif. process sont écrasées par les valeurs de l’autre process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>12</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Non lié</td></tr>
<tr><td>20</td><td>Lié</td></tr>
</table>
</div>

#### P 6.6.4 Copie process

Utiliser ce paramètre pour copier les paramètres entre process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>51</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de copie</td></tr>
<tr><td>1</td><td>Copie de Process 1</td></tr>
<tr><td>2</td><td>Copie de Process 2</td></tr>
<tr><td>9</td><td>Copie du process d’usine</td></tr>
</table>
</div>

#### P 6.6.6 Mode reset

Utiliser ce paramètre pour déterminer si le variateur de fréquence attend un reset manuel ou s’il se réinitialise automatiquement après un arrêt. En mode reset manuel, appuyer sur le bouton _Arrêt/Reset_ ou utiliser les entrées digitales pour réinitialiser le variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1420</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

En mode de reset automatique, le moteur peut démarrer sans avertissement.

<span id="page-194"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Reset manuel</td><td>Effectuer un reset avec le bouton Arrêt/Reset ou les entrées digitales.</td></tr>
<tr><td>1</td><td>Reset auto. x 1</td><td></td></tr>
<tr><td>2</td><td>Reset auto. x 2</td><td></td></tr>
<tr><td>3</td><td>Reset auto. x 3</td><td></td></tr>
<tr><td>4</td><td>Reset auto. x 4</td><td></td></tr>
<tr><td>5</td><td>Reset auto. x 5</td><td></td></tr>
<tr><td>6</td><td>Reset auto. x 6</td><td></td></tr>
<tr><td>7</td><td>Reset auto. x 7</td><td></td></tr>
<tr><td>8</td><td>Reset auto. x 8</td><td></td></tr>
<tr><td>9</td><td>Reset auto. x 9</td><td></td></tr>
<tr><td>10</td><td>Reset auto. x 10</td><td></td></tr>
<tr><td>11</td><td>Reset auto. x 15</td><td></td></tr>
<tr><td>12</td><td>Reset auto. x 20</td><td></td></tr>
<tr><td>13</td><td>Reset auto. infini</td><td>Sélectionner pour un reset continu après un arrêt.</td></tr>
<tr><td>14</td><td>Reset à la mise sous tension</td><td></td></tr>
</table>
</div>

**REMARQUE**

Si le nombre spécifié de resets automatiques est atteint dans les 10 minutes, le variateur de fréquence passe en mode [0] Reset manuel. Une fois le reset manuel effectué, le réglage du P 6.6.6 Mode reset revient à la sélection initiale. Si le nombre de resets automatiques n’est pas atteint dans les 10 minutes, ou si un reset manuel est effectué, le compteur interne de resets automatiques est remis à zéro.

#### P 6.6.7 Temps redémar. auto.

Utiliser ce paramètre pour saisir l’intervalle de temps entre l’événement d’arrêt et le reset automatique. Ce paramètre est actif lorsque le P 6.6.6 Mode reset est réglé sur une sélection comprise entre [1] et [13].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-600)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1421</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

Il est impossible de régler une valeur de 0 s lorsque le P 6.6.6 Mode reset est réglé sur [13] Reset auto. infini.

#### P 6.6.8 Mod. exploitation

Utiliser ce paramètre pour sélectionner le mode de fonctionnement du variateur. Pour réinitialiser les paramètres du variateur à leurs valeurs par défaut, sélectionner [2] Initialisation. Les paramètres liés à la communication restent inchangés. Le variateur de fréquence se réinitialise à la prochaine mise sous tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Fonction. normal]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-195"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1422</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Fonctionnement normal</td></tr>
<tr><td>2</td><td>Initialisation</td></tr>
</table>
</div>

#### P 6.6.9 Code service

Ce paramètre est destiné uniquement aux techniciens d’entretien.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1429</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 6.6.12 Copie ECP

Utiliser ce paramètre pour sélectionner les fonctions de copie ECP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>50</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de copie</td><td>Ne copier aucun paramètre.</td></tr>
<tr><td>1</td><td>Lect.PAR.ECP</td><td>Copier tous les paramètres de tous les process du variateur vers l’ECP.</td></tr>
<tr><td>2</td><td>Ecrit.PAR.ECP</td><td>Copier tous les paramètres de tous les process de l’ECP vers le variateur.</td></tr>
<tr><td>3</td><td>Ecrit.ECP sans puis.</td><td>Copier uniquement les paramètres indépendants de la taille du moteur, sans perturber les données de moteur déjà définies.</td></tr>
</table>
</div>

#### P 6.6.20 Mot de passe

Utiliser ce paramètre pour définir le mot de passe d’accès au _Menu principal_ via le bouton _Accueil_ . Le réglage de la valeur sur 0 désactive la fonction du mot de passe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-999)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>60</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0195-14.png){width=720px}

<span id="page-196"></span>

#### P 6.6.26 Langue

Utiliser ce paramètre pour définir la langue qui sera utilisée pour l’affichage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Anglais</td></tr>
<tr><td>10</td><td>㆗⽂</td></tr>
</table>
</div>

## 7.7.5 Identification du variateur (indice de menu 6.7)

#### P 6.7.1 Type variateur

Utiliser ce paramètre pour afficher le type de produit du variateur. L’affichage est identique au champ de puissance de la série de variateurs de fréquence de la définition du code du modèle, caractères 1 à 6.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1540</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.7.2 Partie puiss.

Utiliser ce paramètre pour afficher le courant nominal du variateur. L’affichage est identique au champ de puissance de la série de variateurs de fréquence de la définition du code du modèle, caractères 7 à 10.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1541</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.7.3 Tension

Utiliser ce paramètre pour afficher la tension réseau du variateur. L’affichage est identique au champ de puissance de la série de variateurs de fréquence de la définition du code du modèle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1542</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.7.4 Code de modèle commandé

Utiliser ce paramètre pour afficher la chaîne de code de modèle utilisée pour commander à nouveau le variateur de fréquence dans sa configuration d’origine.

<span id="page-197"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1544</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.7.6 N° de commande variateur

Utiliser ce paramètre pour afficher le code produit utilisé pour commander à nouveau le variateur dans sa configuration d’origine.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1546</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.7.7 N° de série du variateur

Utiliser ce paramètre pour afficher le numéro de série du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1551</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 6.7.9 N° série carte puissance

Utiliser ce paramètre pour afficher le numéro de série de la carte de puissance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>–</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1553</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisibleString</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>
