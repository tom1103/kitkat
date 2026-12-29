# 7.6.4 Commande (indice de menu 5.5)

## 7.6.4.1 Réglages généraux (indice de menu 5.5.1)

### P 5.5.1.1 Sélection source de commande

Utiliser ce paramètre pour sélectionner la source de commande de l’unité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Digital. et mot ctrl.]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>801</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-149"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Digital. et mot ctrl.</td><td>Utiliser l’entrée digitale et le mot de contrôle.</td></tr>
<tr><td>1</td><td>Seulement digital</td><td>Utiliser l’entrée digitale uniquement.</td></tr>
<tr><td>2</td><td>Mot contr. seulement</td><td>Utiliser le mot de contrôle uniquement.</td></tr>
</table>
</div>

### P 5.5.1.2 Source contrôle

Utiliser ce paramètre pour sélectionner la source du mot de contrôle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Port FC]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>802</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td></tr>
<tr><td>1</td><td>FC Port (Port FC)</td></tr>
</table>
</div>

### P 5.5.1.6 Mot état configurable

Utiliser ce paramètre pour définir les bits du mot d’état. Les bits 5 et 12 à 15 du STW peuvent être configurés pour divers signaux d’état du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Profil par défaut]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>813</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de fonction</td></tr>
<tr><td>1</td><td>Profil par défaut</td></tr>
<tr><td>10</td><td>État DI T13</td></tr>
<tr><td>11</td><td>État DI T14</td></tr>
<tr><td>12</td><td>État DI T15</td></tr>
<tr><td>13</td><td>État DI T17</td></tr>
<tr><td>15</td><td>État DI T18</td></tr>
<tr><td>21</td><td>Avertis.thermiq.</td></tr>
<tr><td>30</td><td>Défaut frein (IGBT)</td></tr>
<tr><td>40</td><td>Hors plage de référence</td></tr>
<tr><td>54</td><td>Fonctionnement</td></tr>
<tr><td>59</td><td>À la référence</td></tr>
</table>
</div>

![](../../_img/p0149-12.png){width=720px}

<span id="page-150"></span>

### P 5.5.1.7 Mot contrôle configurable

Utiliser ce paramètre pour définir les bits du mot de contrôle. Le mot de contrôle comporte 16 bits (0 à 15). Les bits 10 et 12 à 15 sont configurables.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Profil par défaut]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>814</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td></tr>
<tr><td>1</td><td>Profil par défaut</td></tr>
<tr><td>2</td><td>CTW valide, actif à l’état bas</td></tr>
</table>
</div>

### P 5.5.1.10 État exploi. à mise ss tension

Sélectionner le mode d’exploitation pour le redémarrage à la reconnexion du variateur au secteur après une mise hors tension. La fonction n’est active qu’en mode Local.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Arr.forcé, réf.mémor]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Redém auto</td><td>Redémarrer le variateur de fréquence en conservant les réglages de démarrage ou d’arrêt à l’aide des boutons START ou STOP, sélectionnés avant la mise hors tension du variateur de fréquence.</td></tr>
<tr><td>1</td><td>Arrêt forcé, réf.=mémor</td><td>Redémarrer le variateur de fréquence avec une référence locale mémorisée, après réapparition de la tension réseau et après avoir appuyé sur START.</td></tr>
<tr><td>2</td><td>Arrêt forcé, réf.=0</td><td>Remet la référence locale à 0 lors du redémarrage du variateur de fréquence.</td></tr>
</table>
</div>

### P 5.5.1.15 Bouton [REM/LOC]

Utiliser ce paramètre pour sélectionner la fonction du bouton REM/LOC. Pour éviter tout changement accidentel de LOC/REM du variateur, sélectionner [0] Désactivé. Le réglage peut être verrouillé à l’aide du P 6.6.20 Mot de passe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Activé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>46</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-151"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td></tr>
<tr><td>1</td><td>Activé</td></tr>
</table>
</div>

## P 5.5.1.16 Bouton [Arrêt/Reset]

Utiliser ce paramètre pour sélectionner la fonction du bouton _Arrêt/Reset_ . Pour empêcher tout arrêt ou reset accidentel du variateur à partir du panneau de commande, sélectionner [0] Désactivé. Le réglage peut être verrouillé à l’aide du P 6.6.20 Mot de passe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Activé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>44</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td></tr>
<tr><td>1</td><td>Activé</td></tr>
<tr><td>7</td><td>Activ reset seulem</td></tr>
</table>
</div>

## 7.6.4.2 Digital/Bus (indice de menu 5.5.2)

## P 5.5.2.1 Sélect. roue libre

Utiliser ce paramètre pour choisir si la fonction roue libre doit être commandée via les bornes (entrée digitale) et/ou via le bus.

**REMARQUE**

|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0||] Digital. et mot ctrl.|
|---|---|---|---|
|**Valeur par défaut :**|3 [Digital ou bus]|**Type de paramètre :**|Sélection|
|**Numéro de**|850|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée digitale</td><td>Activer l’ordre de roue libre via une entrée digitale.</td></tr>
<tr><td>1</td><td>Bus</td><td>Activer l’ordre de roue libre via le port de communication série ou l’option bus de terrain.</td></tr>
<tr><td>2</td><td>Digital et bus</td><td>Activer l’ordre de roue libre via le bus de terrain/port de communication série et une entrée digitale supplémentaire.</td></tr>
<tr><td>3</td><td>Digital ou bus</td><td>Activer l’ordre de roue libre via le bus de terrain/port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

<span id="page-152"></span>

## P 5.5.2.2 Sélect. arrêt rapide

Utiliser ce paramètre pour déterminer si la fonction d’arrêt rapide est commandée via les bornes (entrée digitale) et/ou le bus.

|**REMARQUE**||
|---|---|
|Ce paramètre n’est actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**<br>3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**<br>851<br>**Unité :**|–|
|**paramètre :**||
|**Type de données :**<br>enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée digitale</td><td>Activer l’ordre d’arrêt rapide via une entrée digitale.</td></tr>
<tr><td>1</td><td>Bus</td><td>Activer l’ordre d’arrêt rapide via le port de communication série ou l’option bus de terrain.</td></tr>
<tr><td>2</td><td>Digital et bus</td><td>Activer l’ordre d’arrêt rapide via le bus de terrain/port de communication série et via l’une des entrées digitales.</td></tr>
<tr><td>3</td><td>Digital ou bus</td><td>Activer l’ordre d’arrêt rapide via le bus de terrain/port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

## P 5.5.2.3 Sélect. freinage CC

Utiliser ce paramètre pour choisir si le freinage CC est commandé via les bornes (entrée digitale) et/ou via le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|852<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée dig.</td><td>Activer l’ordre de freinage CC via une entrée digitale.</td></tr>
<tr><td>1</td><td>Bus</td><td>Activer l’ordre de freinage CC via le port de communication série ou l’option bus de terrain.</td></tr>
<tr><td>2</td><td>Digital et bus</td><td>Activer l’ordre de freinage CC via le bus de terrain/port de communication série et via l’une des entrées digitales.</td></tr>
<tr><td>3</td><td>Digital ou bus</td><td>Activer l’ordre de freinage CC via le bus de terrain/port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

![](../../_img/p0152-11.png){width=701px}

<span id="page-153"></span>

## P 5.5.2.4 Sélect.dém.

Utiliser ce paramètre pour choisir si la fonction au démarrage du variateur est commandée via les bornes (entrée digitale) et/ou via le bus de terrain. Ce paramètre n’est actif que lorsque le P 5.5.1.1 Sélection source de commande est réglé sur [0] Digital. et mot ctrl.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 [Digital ou bus]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>853</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée digitale</td><td>Une entrée digitale déclenche la fonction de démarrage.</td></tr>
<tr><td>1</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la fonction de démarrage.</td></tr>
<tr><td>2</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la fonction de démarrage.</td></tr>
<tr><td>3</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la fonction de démarrage.</td></tr>
</table>
</div>

## P 5.5.2.5 Sélect.Invers.

Utiliser ce paramètre pour choisir si la fonction d’inversion du variateur est commandée via les bornes (entrée digitale) et/ou via le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|854<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée digitale</td><td>Une entrée digitale déclenche la fonction d’inversion.</td></tr>
<tr><td>1</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la fonction d’inversion.</td></tr>
<tr><td>2</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la fonction d’inversion.</td></tr>
<tr><td>3</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la fonction d’inversion.</td></tr>
</table>
</div>

## P 5.5.2.6 Sélect.proc.

<span id="page-154"></span>

Utiliser ce paramètre pour déterminer si la sélection de configuration du variateur est commandée via les bornes (entrée digitale) et/ou via le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|855<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée digitale</td><td>Une entrée digitale déclenche la sélection de process.</td></tr>
<tr><td>1</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la sélection de process.</td></tr>
<tr><td>2</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la sélection de process.</td></tr>
<tr><td>3</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la sélection de process.</td></tr>
</table>
</div>

## P 5.5.2.7 Sélect. réf. prédéfinie

Utiliser ce paramètre pour déterminer si la sélection de référence prédéfinie du variateur est commandée via les bornes (entrée digitale) et/ou le bus de terrain.

||**REMARQUE**||
|---|---|---|
|Ce paramètre n’est|actif que lorsque leP 5.5.1.1 Sélection source de commandeest réglé sur[0|] Digital. et mot ctrl.|
|**Valeur par défaut :**|3 [Digital ou bus]<br>**Type de paramètre :**|Sélection|
|**Numéro de**|856<br>**Unité :**|–|
|**paramètre :**|||
|**Type de données :**|enum<br>**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Entrée digitale</td><td>Une entrée digitale déclenche la sélection de référence prédéfinie.</td></tr>
<tr><td>1</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la sélection de référence prédéfinie.</td></tr>
<tr><td>2</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la sélection de référence prédéfinie.</td></tr>
<tr><td>3</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la sélection de référence prédéfinie.</td></tr>
</table>
</div>

![](../../_img/p0154-10.png){width=701px}

<span id="page-155"></span>

## 7.6.4.3 Référence (indice de menu 5.5.3)

## P 5.5.3.1 Plage de référence

Utiliser ce paramètre pour sélectionner la plage du signal de référence et du signal de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Min-Max]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>300</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Min-Max</td><td>Sélectionner la plage du signal de référence et du signal de retour. Les valeurs de signal peuvent être positives uniquement ou positives et négatives.</td></tr>
<tr><td>1</td><td>-Max–Max</td><td>Pour les valeurs positives et négatives (dans les deux sens), par rapport au P 5.8.1 Sens de rotation.</td></tr>
</table>
</div>

## P 5.5.3.2 Unité référence/retour

Utiliser ce paramètre pour sélectionner l’unité à utiliser dans les références et le retour du régulateur PID de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 [Hz]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>301</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td></tr>
<tr><td>1</td><td>%</td></tr>
<tr><td>2</td><td>tr/min</td></tr>
<tr><td>3</td><td>Hz</td></tr>
<tr><td>4</td><td>Nm</td></tr>
<tr><td>5</td><td>PPM</td></tr>
<tr><td>10</td><td>l/min</td></tr>
<tr><td>12</td><td>Imp/s</td></tr>
<tr><td>20</td><td>l/s</td></tr>
<tr><td>21</td><td>l/min</td></tr>
<tr><td>22</td><td>l/h</td></tr>
<tr><td>23</td><td>m³/s</td></tr>
<tr><td>24</td><td>m³/min</td></tr>
<tr><td>25</td><td>m³/h</td></tr>
</table>
</div>

![](../../_img/p0155-12.png){width=720px}

<span id="page-156"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>30</td><td>kg/s</td></tr>
<tr><td>31</td><td>kg/min</td></tr>
<tr><td>32</td><td>kg/h</td></tr>
<tr><td>33</td><td>t/min</td></tr>
<tr><td>34</td><td>t/h</td></tr>
<tr><td>40</td><td>m/s</td></tr>
<tr><td>41</td><td>m/min</td></tr>
<tr><td>45</td><td>m</td></tr>
<tr><td>60</td><td>°C</td></tr>
<tr><td>70</td><td>mbar</td></tr>
<tr><td>71</td><td>bar</td></tr>
<tr><td>72</td><td>Pa</td></tr>
<tr><td>73</td><td>kPa</td></tr>
<tr><td>74</td><td>m WG</td></tr>
<tr><td>80</td><td>kW</td></tr>
<tr><td>120</td><td>GPM</td></tr>
<tr><td>121</td><td>gal/s</td></tr>
<tr><td>122</td><td>gal/min</td></tr>
<tr><td>123</td><td>gal/h</td></tr>
<tr><td>124</td><td>CFM</td></tr>
<tr><td>125</td><td>pi³/s</td></tr>
<tr><td>126</td><td>pi³/min</td></tr>
<tr><td>127</td><td>pi³/h</td></tr>
<tr><td>130</td><td>lb/s</td></tr>
<tr><td>131</td><td>lb/min</td></tr>
<tr><td>132</td><td>lb/h</td></tr>
<tr><td>140</td><td>pi/s</td></tr>
<tr><td>141</td><td>pi/min</td></tr>
<tr><td>145</td><td>pi</td></tr>
<tr><td>150</td><td>lb pi</td></tr>
<tr><td>160</td><td>°F</td></tr>
<tr><td>170</td><td>psi</td></tr>
<tr><td>171</td><td>lb/po²</td></tr>
<tr><td>172</td><td>po WG</td></tr>
<tr><td>173</td><td>pi WG</td></tr>
<tr><td>180</td><td>ch</td></tr>
</table>
</div>

<span id="page-157"></span>

## P 5.5.3.3 Référence maximale

Utiliser ce paramètre pour définir la référence maximale. La référence maximale est la valeur maximum pouvant être obtenue en additionnant toutes les références. L’unité de la référence maximale correspond à la configuration du P 5.4.2 Mode Config.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>303</td><td><strong>Unité :</strong></td><td>Unité référence/retour</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.3.4 Référence minimale

Utiliser ce paramètre pour définir la référence minimale. La référence minimale est la valeur minimum pouvant être obtenue en additionnant toutes les références. La référence minimale est uniquement active lorsque le P 5.5.3.1 Plage de référence est défini sur [0] Min.- Max. L’unité de la référence minimale correspond au choix de configuration du P 5.4.2 Mode Config.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>302</td><td><strong>Unité :</strong></td><td>Unité référence/retour</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.3.5 Fonction référence

Utiliser ce paramètre pour sélectionner la source de référence à utiliser. Pour additionner les sources de référence prédéfinie et externe, sélectionner [0] Somme. Pour utiliser la source de référence prédéfinie ou externe, sélectionner [1] Externe/prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Somme]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>304</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Somme</td><td>Additionner les sources de référence prédéfinies et externes.</td></tr>
<tr><td>1</td><td>Externe/prédéfinie</td><td>Utiliser la source de référence externe ou prédéfinie. Le passage entre externe et prédéfinie s’effectue via un ordre ou une entrée digitale.</td></tr>
</table>
</div>

## P 5.5.3.6 Emplacement de la référence

Utiliser ce paramètre pour sélectionner l’emplacement de la référence à activer. Sélectionner [0] Lié à Loc./Dis. pour utiliser la référence locale en mode local ou la référence distante en mode distant. Pour utiliser la même réf. dans les modes distant et local, sélectionner [1] Distant ou [2] Local respectivement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Lié à Loc./Dis.]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>313</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-158"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Lié à loc./dis.</td></tr>
<tr><td>1</td><td>A distance</td></tr>
<tr><td>2</td><td>Local</td></tr>
</table>
</div>

## P 5.5.3.7 Source référence 1

Utiliser ce paramètre pour sélectionner l’entrée du premier signal de référence. Les paramètres P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et P 5.5.3.9 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Entrée ANA 33]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>315</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de fonction</td></tr>
<tr><td>1</td><td>Entrée ANA 33</td></tr>
<tr><td>2</td><td>Entrée ANA 34</td></tr>
<tr><td>8</td><td>Entrée fréquence 18</td></tr>
<tr><td>11</td><td>Référence bus locale</td></tr>
<tr><td>20</td><td>Potentiomètre digital</td></tr>
<tr><td>21</td><td>Potentiomètre</td></tr>
</table>
</div>

## P 5.5.3.8 Source référence 2

Utiliser ce paramètre pour sélectionner l’entrée du deuxième signal de référence. Les paramètres P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et P 5.5.3.9 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 [Entrée ANA 34]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>316</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de fonction</td></tr>
<tr><td>1</td><td>Entrée ANA 33</td></tr>
<tr><td>2</td><td>Entrée ANA 34</td></tr>
<tr><td>8</td><td>Entrée fréquence 18</td></tr>
</table>
</div>

![](../../_img/p0158-13.png){width=701px}

<span id="page-159"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>11</td><td>Référence bus locale</td></tr>
<tr><td>20</td><td>Potentiomètre digital</td></tr>
<tr><td>21</td><td>Potentiomètre</td></tr>
</table>
</div>

## P 5.5.3.9 Source référence 3

Utiliser ce paramètre pour sélectionner l’entrée du troisième signal de référence. P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et P 5.5.3.9 Source référence 3 définissent jusqu’à trois signaux de référence différents. La somme de ces signaux de référence définit la référence réelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>11 [Référence bus locale]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>317</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de fonction</td></tr>
<tr><td>1</td><td>Entrée ANA 33</td></tr>
<tr><td>2</td><td>Entrée ANA 34</td></tr>
<tr><td>8</td><td>Entrée fréquence 18</td></tr>
<tr><td>11</td><td>Référence bus locale</td></tr>
<tr><td>20</td><td>Potentiomètre digital</td></tr>
<tr><td>21</td><td>Potentiomètre</td></tr>
</table>
</div>

## P 5.5.3.10 Référence prédéfinie

Utiliser ce paramètre, un tableau [8], pour déterminer les références prédéfinies. Saisir jusqu’à huit références prédéfinies différentes. Pour activer une référence prédéfinie, utiliser l’entrée digitale et sélectionner parmi [16] Réf. prédéfinie bit 0, [17] Réf. prédéfinie bit 1 ou [18] Réf. prédéfinie bit 2 dans le paramètre correspondant du groupe de paramètres P 9.4.1 Entrée digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100,00-100,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>310</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.3.11 Réf. prédéf. relative

Utiliser ce paramètre, un tableau [8], pour définir une valeur fixe à ajouter à la valeur variable définie au P 5.5.3.12 Source réf. mise à éch. relative. Leur somme est multipliée par la référence réelle. Le produit est ensuite ajouté à la référence réelle pour donner la référence réelle résultante.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (-100,00-100,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>314</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0159-13.png){width=720px}

<span id="page-160"></span>

![](../../_img/p0160-01.png){width=682px}

**Illustration 77: Réf. prédéf. relative**

![](../../_img/p0160-03.png){width=682px}

**Illustration 78: Référence réelle**

## P 5.5.3.12 Source réf. mise à éch. relative

Utiliser ce paramètre pour définir une valeur variable à ajouter à la valeur fixe définie au P 5.5.3.11 Réf. prédéf. relative. Leur somme est multipliée par la référence réelle. Le produit est ensuite ajouté à la référence réelle pour donner la référence réelle résultante.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>318</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de fonction</td></tr>
<tr><td>1</td><td>Entrée ANA 33</td></tr>
<tr><td>2</td><td>Entrée ANA 34</td></tr>
<tr><td>8</td><td>Entrée fréquence 18</td></tr>
<tr><td>11</td><td>Référence bus locale</td></tr>
<tr><td>21</td><td>Potentiomètre</td></tr>
</table>
</div>

## P 5.5.3.13 Gel delta progressif haut/bas

Utiliser ce paramètre pour saisir une valeur de pourcentage (relative) à ajouter ou retrancher à la référence réelle de rattrapage ou ralentissement, respectivement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-100,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>312</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.3.14 Fenêtre sur référence

Utiliser ce paramètre pour définir l’écart maximal avant que sur référence ne soit acceptée.

<span id="page-161"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,000–999999,999)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>305</td><td><strong>Unité :</strong></td><td>ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.3.20 Activer potentiomètre

Utiliser ce paramètre pour activer ou désactiver le potentiomètre. Le réglage peut être verrouillé à l’aide du P 6.6.20 Mot de passe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Désactivé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>45</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td></tr>
<tr><td>1</td><td>Activée</td></tr>
</table>
</div>

## 7.6.4.4 Rampe (indice de menu 5.5.4)

## P 5.5.4.1 Sélect. type rampe 1

Utiliser ce paramètre pour sélectionner le type de rampe selon les spécifications d’accél./décél. Une rampe linéaire assure une accélération constante au cours de la rampe. Rampe S et Rampe S 2 assurent une accélération non linéaire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Linéaire]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>340</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Linéaire</td><td></td></tr>
<tr><td>1</td><td>Rampe S</td><td></td></tr>
<tr><td>2</td><td>Rampe S 2</td><td>Rampe S basée sur les valeurs définies au P 5.5.4.2 Temps<br>d’accél. rampe 1 et P 5.5.4.3 Temps de décél. rampe 1 (à utiliser uniquement avec le mode de contrôle de vitesse).</td></tr>
</table>
</div>

## P 5.5.4.2 Temps d’accél. rampe 1

Utiliser ce paramètre pour saisir le temps d’accélération. Les valeurs vont de 0 Hz à la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale. Sélectionner un temps de rampe d’accélération tel que le courant de sortie ne dépasse pas la limite de courant du P 2.7.1 Limite de courant de sortie % au cours de la rampe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-3600,00)</td></tr>
</table>
</div>

<span id="page-162"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>341</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.4.3 Temps de décél. rampe 1

Utiliser ce paramètre pour saisir le temps de décélération. Les valeurs vont de la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale à 0 Hz. Sélectionner un temps de rampe de décélération tel que le mode régénérateur du moteur n’occasionne pas de surtension dans l’onduleur et tel que le courant généré ne dépasse pas la limite de courant définie au P 2.7.1 Limite de courant de sortie %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-3600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>342</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.4.8 Sélect. type rampe 2

Utiliser ce paramètre pour sélectionner le type de rampe selon les spécifications d’accél./décél. Une rampe linéaire assure une accélération constante au cours de la rampe. Rampe S et Rampe S 2 assurent une accélération non linéaire.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Linéaire]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>350</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Linéaire</td><td></td></tr>
<tr><td>1</td><td>Rampe S</td><td></td></tr>
<tr><td>2</td><td>Rampe S 2</td><td>Rampe S basée sur les valeurs définies au P 5.5.4.9 Temps<br>d’accél. rampe 2 et P 5.5.4.10 Temps de décél. rampe 2 (à utiliser uniquement avec le mode de contrôle de vitesse).</td></tr>
</table>
</div>

## P 5.5.4.9 Temps d’accél. rampe 2

Utiliser ce paramètre pour saisir le temps d’accélération. Les valeurs vont de 0 Hz à la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale. Sélectionner un temps de rampe d’accélération tel que le courant de sortie ne dépasse pas la limite de courant du P 2.7.1 Limite de courant de sortie % au cours de la rampe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-3600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>351</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.5.4.10 Temps de décél. rampe 2

<span id="page-163"></span>

Utiliser ce paramètre pour saisir le temps de décélération. Les valeurs vont de la fréquence du moteur définie au P 4.2.2.4 Fréquence nominale à 0 Hz. Sélectionner un temps de rampe de décélération tel que le mode régénérateur du moteur n’occasionne pas de surtension dans l’onduleur et tel que le courant généré ne dépasse pas la limite de courant définie au P 2.7.1 Limite de courant de sortie %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-3600,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>352</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
