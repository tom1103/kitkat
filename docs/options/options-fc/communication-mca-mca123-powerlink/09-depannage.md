# 9 Dépannage

![](_img/p0053-04.png){width=637px}

*Illustration 9.8 État LED S/E - Clignotement rouge (B)/vert (A)*

Illustration 9.1 État des voyants

|||Illustration 9.9 État LED S/E - Clignotement vert par groupes de<br>deux|
|---|---|---|
|Élémen|Description||
|t #|||
|1|Port 1 POWERLINK||
|2|Port 2 POWERLINK||
|3|État/Erreur|Illustration 9.10 État LED S/E - Clignotement vert par groupes de|
|4|Port 1 Liaison/Collision|trois|
|5|Port 2 Liaison/Collision||
|6|Commutateurs DIPpour l'identifiant du nœud||

Tableau 9.1 Légende de l'Illustration 9.1

Illustration 9.11 État LED S/E - Clignotement jaune

Illustration 9.2 État LED S/E - Hors tension ou état

![](_img/p0053-10.png){width=268px}

Illustration 9.3 État LED S/E - Clignotement vert (A)/rouge (B)

Illustration 9.4 État LED S/E - Scintillement vert

Illustration 9.5 État LED S/E - Vert continu

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de cligno-tement de la LED</td><td>État de l'option POWERLINK</td><td>Description</td></tr>
<tr><td>Hors tension ou état initial</td><td>NMT_GS, NMT_GS_INITIALISATION, NMT_CS_NOT_ACTIVE</td><td>Pas de puissance fournie au variateur ou initia-lisation</td></tr>
<tr><td>Scintil-lement vert</td><td>Mode Ethernet de base</td><td>L'interface POWERLINK est en mode Ethernet de base</td></tr>
<tr><td>Vert continu</td><td></td><td>L'interface POWERLINK est en état opérationnel</td></tr>
<tr><td>Cligno-tement vert</td><td>NMT_CS_Stopped</td><td>Le PLC est arrêté le réseau</td></tr>
</table>
</div>

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de cligno-tement de la LED</td><td>État de l'option POWERLINK</td><td>Description</td></tr>
<tr><td>Cligno-tement vert par groupes de un</td><td>NMT_CS_PRE_OPERATIONAL_1</td><td>L'interface POWERLINK est en état 1 du mode préopérationnel</td></tr>
<tr><td>Cligno-tement rouge/vert</td><td>NMT_CS_PRE_OPERATIONAL_1</td><td>Communication avec le PLC perdue</td></tr>
<tr><td>Cligno-tement vert par groupes de deux</td><td>NMT_CS_PRE_OPERATIONAL_2</td><td>L'interface POWERLINK est en état 2 du mode préopérationnel</td></tr>
<tr><td>Cligno-tement vert par groupes de trois</td><td>NMT_CS_READY_TO_OPERATE</td><td>L'interface POWERLINK est</td></tr>
<tr><td>Cligno-tement jaune</td><td>Commandement clignotante</td><td>Identification du nœud activée depuis le MCT10</td></tr>
</table>
</div>

Tableau 9.2 Éclairage de la LED S/E

Illustration 9.12 État de la LED L/C - Hors tension ou abs. de liaison

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de clignotement de la LED</td><td>État de l'option POWERLINK</td><td>Description</td></tr>
<tr><td>Hors tension ou abs. de liaison</td><td>NMT_GS, NMT_GS_INITIALISATION, NMT_CS_NOT_ACTIVE</td><td>Pas de puissance fournie au variateur ou initialisation</td></tr>
<tr><td>Liaison</td><td>NMT_GS_INITIALISATION</td><td>Uniquement indiqué une fois, à la mise sous tension</td></tr>
<tr><td>Mise sous tension</td><td>Divers états</td><td>Liaison établie</td></tr>
<tr><td>Collision</td><td></td><td></td></tr>
<tr><td>Cligno-tement jaune</td><td>Commandement clignotante</td><td>Identification du nœud activée depuis le Logiciel de programmation MCT 10</td></tr>
</table>
</div>

Tableau 9.3 Éclairage de la LED L/C

- 9.2 Problèmes de communication

### 9.2.1 Absence de communication avec le variateur de fréquence

S'il n'y a aucune communication avec le variateur de fréquence, effectuer les contrôles suivants :

#### Contrôle 1 : le câblage est-il correct ?

Illustration 9.13 État de la LED L/C - Liaison

![](_img/p0054-13.png){width=291px}

*Illustration 9.14 État de la LED L/C - Mise sous tension Vert (A)/*

![](_img/p0054-14.png){width=292px}

*Illustration 9.15 État de la LED L/C - Collision Rouge (B)/vert (A)*

Vérifier que le câble est correctement raccordé. Vérifier que la LED L/C correspondante indique l'activité de la liaison.

Contrôle 2 : la configuration matérielle convient-elle ? S'assurer que le par. 12-60 Node ID est configuré à la même valeur dans le PLC. Pour une fonction correcte, l'identifiant du nœud doit être réglé correctement. Ce paramètre peut également être réglé à partir des commutateurs DIP. Si les commutateurs DIP sont réglés, ils sont prioritaires sur le paramètre.
Contrôle 3 : le fichier XDD installé est-il correct ?Télécharger le fichier XDD approprié à l'adresse [www.danfoss.com/BusinessAreas/DrivesSolutions/. Vérifier](http://www.danfoss.com/BusinessAreas/DrivesSolutions/) que les données de process correspondent au profil actif du variateur.

#### Contrôle 4 : quelle est la valeur du par. 12-69 Ethernet PowerLink Status ?

![](_img/p0054-19.png){width=259px}

*Illustration 9.16 État de la LED L/C - Clignotement jaune*

Le par. 12-69 Ethernet PowerLink Status contient 32 bits liés chacun aux informations internes. Les différents bits offrent un aperçu des erreurs possibles.

<span id="page-55"></span>

![](_img/p0055-03.png){width=311px}

![](_img/p0055-04.png){width=313px}

Tableau 9.4 Bits POWERLINK

<span id="page-56"></span>

### 9.2.2 L'avertissement 34 apparaît même lorsque la communication est établie

Si le maître est en mode d'arrêt, Avertissement 34 apparaît. Vérifier que le maître est en mode de fonctionnement. Si le variateur de fréquence n'est pas en état opérationnel, l'avertissement 34 apparaîtra (60 s après la mise sous tension ou immédiatement si le variateur de fréquence était précédemment en état opérationnel).

### 9.2.3 Le variateur de fréquence ne répond pas aux signaux de contrôle

Contrôle 1 : le mot de contrôle est-il valable ? Si le bit 10 du mot de contrôle = 0, le variateur de fréquence n'accepte pas le mot de contrôle.

Contrôle 2 : le rapport entre les bits entre le mot de contrôle et les bornes d'E/S est-il correct ? Contrôler le rapport logique dans le variateur de fréquence.

Définir le rapport logique désiré aux par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut, selon la plage d'options suivante. Sélectionner le mode de contrôle FC, l'entrée digitale et/ou la communication série à l'aide des par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut.

Si le par. 8-01 Type contrôle est réglé sur Digital seulement, le variateur de fréquence ne réagit pas aux ordres envoyés via le mot de contrôle.

Les Tableau 9.5 à Tableau 9.12 montrent l'effet d'un ordre de roue libre sur le variateur de fréquence pour la plage complète des réglages du par. 8-50 Sélect.roue libre.

L'effet du mode de contrôle sur la fonction des par. 8-50 Sélect.roue libre, 8-51 Sélect. arrêt rapide et 8-52 Sélect.frein CC est le suivant :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de roue libre et de freinage par injection de courant continu.

**AVIS!**

Les fonctions Roue libre, Arrêt rapide et Freinage par injection de courant continu sont actives en cas de logique 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 9.5 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 9.6 [1] Communication série

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 9.7 [2] Digital et bus

<span id="page-57"></span>

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>0</td><td>1</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>0</td><td>Roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
<tr><td>1</td><td>1</td><td>Pas de roue libre/Freinage par injection de courant continu/Arrêt rapide</td></tr>
</table>
</div>

Tableau 9.8 [3] Digital ou bus

Effet du mode de contrôle sur la fonction des par. 8-53 Sélect.dém. et 8-54 Sélect.Invers. :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de démarrage et d'inversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 06/15</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>0</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

Tableau 9.9 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>0</td><td>Démarrage/Sens horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

Tableau 9.12 [3] Digital ou bus

Effet du mode de contrôle sur la fonction des par. 8-55 Sélect.proc. et 8-56 Sélect. réf. par défaut :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de process et de référence prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="2">Borne</td><td colspan="2">Bit 00/01, 13/14</td><td>Fonction</td></tr>
<tr><td>Msb</td><td>Lsb</td><td>Msb</td><td>Lsb</td><td>Réf. prédéfinie N° process</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

Tableau 9.13 [0] Entrée dig.

Tableau 9.10 [1] Communication série

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Borne</td><td>Bit 02/03/04</td><td>Fonction</td></tr>
<tr><td>0</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>0</td><td>1</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>0</td><td>Arrêt/Sens anti-horaire</td></tr>
<tr><td>1</td><td>1</td><td>Démarrage/Sens horaire</td></tr>
</table>
</div>

Tableau 9.11 [2] Digital et bus

<span id="page-58"></span>

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

![](_img/p0058-04.png){width=311px}

Tableau 9.14 [1] Communication série

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="2">Borne</td><td colspan="2">Bit 00/01, 13/14</td><td>Fonction</td></tr>
<tr><td>Msb</td><td>Lsb</td><td>Msb</td><td>Lsb</td><td>Réf. prédéfinie N° process</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
</table>
</div>

Tableau 9.15 [2] Digital et bus

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="2">Borne</td><td colspan="2">Bit 00/01, 13/14</td><td>Fonction</td></tr>
<tr><td>Msb</td><td>Lsb</td><td>Msb</td><td>Lsb</td><td>Réf. prédéfinie, N° process</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>0</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>4</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>4</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>4</td></tr>
</table>
</div>

Tableau 9.16 [3] Digital ou bus

### 9.2.4 Cycle continu de mise hors tension/ sous tension

Contrôle 1 : est-ce que le variateur de fréquence est réglé sur Nœud contrôlé = Actif dans Automation Studio ? Le PLC peut forcer le variateur de fréquence à effectuer en continu des cycles de mise hors tension/sous tension. Régler la valeur sur Inactif.

#### Le fichier XDD est-il correct ?

Vérifier que le fichier XDD et le micrologiciel de l'option utilisés sont corrects. Voir la section 4.1 Importation du fichier XDD pour plus d'informations.

## 9.3 Avertissements et alarmes

### 9.3.1 Mots d'alarme et d'avertissement

Mot d'alarme, mot d'avertissement et mot d'état POWERLINK sont affichés en format hexadécimal. En présence de plusieurs avertissements ou alarmes, leur total est affiché. Mot d'alarme, mot d'avertissement et mot d'état POWERLINK peuvent également être affichés via le bus série aux par. 16-90 Mot d'alarme, 16-92 Mot avertis. et 12-69 Ethernet PowerLink Status.

<span id="page-59"></span>

|Bit (Hex)|Bit de<br>diagnostic<br>de l'unité|Mot d'alarme<br>(16-90 Mot d'alarme)|N° alarme|Bit (Hex)|Bit de<br>diagnostic<br>de l'unité|Mot d'avertissement<br>(16-92 Mot avertis.)|N° alarme|
|---|---|---|---|---|---|---|---|
|00000001|48|Ctrl freinage|28|00000001|112|Ctrl freinage|28|
|00000002|49|Surtempérature carte de<br>puissance|29|00000002|113|Surtempérature carte de<br>puissance|29|
|00000004|50|Défaut de mise à la terre|14|00000004|114|Défaut de mise à la terre|14|
|00000008|51|Surtempérature carte de|65|00000008|115|Carte de commande|65|
|||commande||00000010|116|Dépas. tps mot de|18|
|00000010|52|Dépas. tps mot de|18|||contrôle||
|||contrôle||00000020|117|Surcourant|13|
|00000020|53|Surcourant|13|00000040|118|Limite de couple|12|
|00000040|54|Limite de couple|12|00000080|119|Surchauffe therm. mot.|11|
|00000080|55|Surchauffe therm. mot.|11|00000100|104|Surchauffe ETR mot.|10|
|00000100|40|Surchauffe ETR mot.|10|00000200|105|Surcharge onduleur|9|
|00000200|41|Surcharge onduleur|9|00000400|106|Soustension CC|8|
|00000400|42|Soustension CC|8|00000800|107|Surtension CC|7|
|00000800|43|Surtension CC|7|00001000|108|Tension CC bus basse|6|
|00001000|44|Court-circuit|16|00002000|109|Tension DC bus haute|5|
|00002000|45|Erreur charge|33|00004000|110|Pertephase secteur|4|
|00004000|46|Pertephase secteur|4|00008000|111|Pas de moteur|3|
|00008000|47|AMApas OK|50|00010000|96|Déf zéro signal|2|
|00010000|32|Déf zéro signal|2|00020000|97|10 V bas|1|
|00020000|33|Erreur interne|38|00040000|98|Frein surcharge|26|
|00040000|34|Frein surcharge|26|00080000|99|Court-circuit résistance de|25|
|00080000|35|Phase U abs.|30|||freinage||
|00100000|36|Phase V abs.|31|00100000|100|Panne hacheur de freinage|27|
|00200000|37|Phase W abs.|32|00200000|101|Limite vit.|49|
|00400000|38|Défaut communication|34|00400000|102|Défaut communication bus|34|
|||bus||00800000|103|Panne alimentation 24 V|47|
|00800000|39|Panne alimentation 24 V|47|01000000|88|Défaut secteur|36|
|01000000|24|Défaut secteur|36|02000000|89|Limite de courant|59|
|02000000|25|Panne alimentation 1,8 V|48|04000000|90|Temp. basse|66|
|04000000|26|Court-circuit résistance de|25|08000000|91|Limite tension|64|
|||freinage||10000000|92|Perte codeur|61|
|08000000|27|Panne hacheur de|27|20000000|93|Limite fréquence de sortie|62|
|||freinage||40000000|94|Inutilisé|-|
|10000000|28|Modif. option|67|80000000|95|Mot d'avertissement 2|-|
|20000000|29|Init. variateur|80|||(mot d'état élargi)||
|40000000|30|Arrêt de sécurité|68|||||
|80000000|31|Frein mécanique bas|63|Tableau 9.|18 Bits de mot d'avertissement|||

Tableau 9.17 Bits de mot d'alarme

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit (Hex)</td><td>Impulsion démarrage (16-84 Impulsion démarrage)</td></tr>
<tr><td>00000001</td><td>Paramétrage ok</td></tr>
<tr><td>00000002</td><td>Configuration ok</td></tr>
<tr><td>00000004</td><td>Mode d'effacement actif</td></tr>
<tr><td>00000008</td><td>Recherche vitesse de transmission</td></tr>
<tr><td>00000010</td><td>Attente de paramétrage</td></tr>
<tr><td>00000020</td><td>Attente de configuration</td></tr>
<tr><td>00000040</td><td>Dans l'échange de données</td></tr>
<tr><td>00000080</td><td>Inutilisé</td></tr>
<tr><td>00000100</td><td>Inutilisé</td></tr>
<tr><td>00000200</td><td>Inutilisé</td></tr>
<tr><td>00000400</td><td>Inutilisé</td></tr>
<tr><td>00000800</td><td>MCL2/1 connecté</td></tr>
<tr><td>00001000</td><td>MCL2/2 connecté</td></tr>
<tr><td>00002000</td><td>MCL2/3 connecté</td></tr>
<tr><td>00004000</td><td>Transport de données actif</td></tr>
<tr><td>00008000</td><td>Inutilisé</td></tr>
</table>
</div>

Tableau 9.19 Bits de mot d'état

**AVIS!**

Le par. 16-84 Impulsion démarrage ne fait pas partie du diagnostic étendu.

### 9.3.2 Messages d'avertissement et d'alarme

Il y a une distinction nette entre les avertissements et les alarmes. Une alarme fait passer le variateur de fréquence en condition de panne. Une fois la cause de l'alarme réglée, le maître doit acquitter le message d'alarme pour que le variateur de fréquence puisse recommencer à fonctionner. Une condition d'avertissement déclenche un avertissement, qui disparaît lorsque la condition redevient normale, sans interférence avec le processus.

#### Avertissements

Un seul bit dans un mot d’avertissement représente les avertissements dans le variateur de fréquence. L'état [0] FALSE du bit indique une absence d'avertissement ; l'état [1] TRUE indique un avertissement. Tout changement de bit dans le mot d'avertissement est notifié par un changement au bit 7 du mot d'état.

#### Alarmes

À la suite du message d'alarme, le variateur de fréquence entre en condition de panne. Une fois la panne supprimée et le message d'alarme acquitté par le contrôleur (par définition du bit 7 du mot de contrôle), le variateur de fréquence peut reprendre son activité. Un seul bit dans un mot d'alarme représente les alarmes dans le variateur de fréquence L'état [0] FALSE du bit indique une absence de panne ; l'état [1] TRUE indique une panne.

<span id="page-61"></span>

#### Indice

### Indice

|A|
|---|
|Abréviations.............................................................................................. 4|
|Absence De Communication........................................................... 50|
|Aperçu......................................................................................................... 6|
|Aucune Réponse Aux Signaux De Contrôle................................ 52|
|C|
|Câblage.................................................................................................... 43|
|Communication Par PDO................................................................... 16|
|Configuration...................................................................... 36, 38, 41, 4|
|Connaissances Préliminaires............................................................... 3|
|D|

|Mot|
|---|
|D'alarme.............................................................................................. 54|
|D'avertissement................................................................................ 54|

|P|
|---|
|Paramètres|
|Paramètres.................................................................................... iv, 11|
|Du VLT.................................................................................................. 11|
|Précautions CEM................................................................................... 10|
|Profibus....................................................................................................... 3|
|Profil De Contrôle................................................................................. 18|

### R

|Référence................................................................................................... 4|
|---|
|Réglages IP.............................................................................................. 11|
|Réseau............................................................................................. 3, 10, 6|

|DeviceNet.................................................................................................. 3||
|---|---|
|Documentation Technique................................................................. 3|S|
|Données|Secours CC................................................................................................. 3<br>|
|De Contrôle De Process................................................................. 16|Sécurité...................................................................................................... iii|
|D'état Du Process............................................................................. 17||
||T|
|E|Topologie................................................................................................... 9|
|E/S................................................................................................................. 4||
|É||
|État Des Voyants................................................................................... 49||
|E||
|EtherCAT.................................................................................................... 3||
|Ethernet..................................................................................... 10, 41, 43||
|F||
|Fonctionnement Du Contrôle De Process................................... 18||
|H||
|Hypothèses De Départ.......................................................................... 3||
|I||
|Installation....................................................................................... iii, 3, 5||
|IP21/Type 1................................................................................................ 3||
|L||
|LED............................................................................................................... 4||
|M||
|Matériel................................................................................................. iii, 3||

<span id="page-62"></span>

![](_img/p0062-00.png){width=140px}

![](_img/p0062-01.png){width=209px}

www.danfoss.com/drives

MG92C204

*MG92C204*
