# 6.19 Groupe de paramètres 18- Data Readouts 2

## 6.19.1 18-0* Journal mainten.

Ce groupe de paramètres contient les 10 derniers événements de maintenance préventive. Le journal de maintenance 0 correspond au journal le plus récent et le journal de maintenance 9 au plus ancien. En sélectionnant l’un des journaux et en appuyant sur [ _OK_ ], l’élément, l’action et l’heure de maintenance sont affichés dans le paramètre 18-00 Journal mainten.: élément - paramètre 18-03 Journal mainten.: date et heure.

18-00 Journal mainten.: Élément

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique le code de défaut. Voir les différents éléments de maintenance au paramètre 23-10 Élément entretenu.

#### 18-01 Journal mainten.: Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-428"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique le code de défaut. Voir les différentes actions de maintenance au paramètre 23-11 Action de mainten.

18-02 Journal mainten.: heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 s, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique le moment où l’événement enregistré s’est produit. Le temps est mesuré en secondes depuis la dernière mise sous tension.

18-03 Journal mainten.: Régler date&heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique le moment où l’événement enregistré s’est produit.

**REMARQUE**

Ceci implique que la date et l’heure soient programmées au paramètre 0-70 Régler date&heure.

Le format de la date dépend du réglage défini au paramètre 0-71 Format date, alors que le format de l’heure dépend du réglage du paramètre 0-72 Format heure.

**REMARQUE**

Le variateur ne comporte pas de sauvegarde de la fonction horloge. Le réglage de la date et de l’heure est réinitialisé à la valeur par défaut (01-01-2000 00:00) après une mise hors tension, sauf si un module d’horloge en temps réel avec sauvegarde est installé. Le paramètre 0-79 Déf.horloge permet de programmer un avertissement au cas où l’horloge n’aurait pas été correctement réglée, par exemple après une mise hors tension. Tout réglage incorrect de l’horloge a une incidence sur l’horodatage des événements de maintenance.

**REMARQUE**

Lors du montage d’une carte option VLT® Analog I/O MCB 109, une alimentation de secours pour la date et l’heure est incluse.

## 6.19.2 18-1* Journal mode incendie

Le journal incendie couvre le fonctionnement du mode incendie avec les activités de démarrage et d’arrêt et indique si des alarmes critiques sont supprimées pendant le mode incendie. Le journal contient les 10 dernières activations du mode incendie ou le numéro de l’alarme critique qui a été supprimée, car cela affecte la garantie du variateur. Les numéros d’alarme supprimés sont enregistrés et peuvent être réinitialisés uniquement dans le cadre d’une inspection de maintenance Danfoss.

18-10 Journal mode incendie: Événement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 255, tableau [10]</td></tr>
</table>
</div>

<span id="page-429"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre contient un tableau de 10 éléments. Le nombre affiché représente un code de défaut, qui correspond à une alarme spécifique. Se reporter au _chapitre Liste des codes d’alarme/d’avertissement_ .

18-11 Journal mode incendie: heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647 s, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre indique l’heure à laquelle l’événement enregistré s’est produit. L’heure est mesurée en secondes à partir du démarrage du variateur.

18-12 Journal mode incendie: Régler date&heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre indique la date et l’heure auxquelles l’événement enregistré s’est produit. La date et l’heure dépendent de l’horloge interne dans le _groupe de paramètres 0-7* Régl. horloge_ .

## 6.19.3 18-1* Parameter Log

#### 18-13 Parameter Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 N/A</td><td>Type de paramètre :</td><td>Plage, 0 à 0xFFFF S/O, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche le paramètre modifié pour la dernière fois. L’indice 0 indique la dernière modification du paramètre.

#### 18-14 Parameter Index

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 N/A</td><td>Type de paramètre :</td><td>Plage, 0 à 0xFFFF S/O, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre indique l’indice du paramètre qui a été modifié.

<span id="page-430"></span>

#### 18-15 Change Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche la date et l’heure auxquelles un paramètre a été modifié pour la dernière fois. Il est recommandé de régler l’heure et la date dans le variateur pour s’assurer que l’heure correcte est enregistrée.

#### 18-16 Operating Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique les heures de mise sous tension du variateur lorsque le paramètre a été modifié.

#### 18-17 Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique les heures de fonctionnement du moteur lorsque le paramètre est modifié.

18-18 Value Before Change as Integer

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -2147483648 à 2147483647, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche la valeur précédente du paramètre sous forme de nombre entier, sans mise à l’échelle ni conversion d’unité. Le paramètre affiche uniquement des nombres entiers.

#### 18-19 Value Before Change

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 30, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[30]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche la valeur précédente du paramètre avec les unités. Applicable uniquement pour les nombres entiers.

<span id="page-431"></span>

## 6.19.4 18-3* Entrées&sorties

Les paramètres de ce groupe de paramètres affichent des données relatives aux entrées analogiques.

#### 18-30 Entrée ANA X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -20 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affichage de la valeur du signal appliqué à la borne X42/1 sur la carte d’E/S analogiques. Les unités de la valeur affichée sur le LCP correspondent au mode sélectionné au paramètre 26-00 Mode borne X/42-1.

#### 18-31 Entrée ANA X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -20 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affichage de la valeur du signal appliqué à la borne X42/3 sur la carte d’E/S analogique. Les unités de la valeur affichée sur le LCP correspondent au mode sélectionné au paramètre 26-01 Mode borne X/42/3.

#### 18-32 Entrée ANA X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -20 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affichage de la valeur du signal appliqué à la borne X42/5 sur la carte d’E/S analogiques. Les unités de la valeur affichée sur le LCP correspondent au mode sélectionné au paramètre 26-02 Mode borne X42/5.

#### 18-33 Entrée ANA X42/7 [V]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>Int16</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affichage de la valeur du signal appliqué à la borne X42/7 sur la carte d’E/S analogiques. La valeur indiquée dépend du choix fait au paramètre 26-40 Sortie borne X42/7.

#### 18-34 Entrée ANA X42/9 [V]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

![](../_img/p0431-17.png){width=720px}

<span id="page-432"></span>

Affichage de la valeur du signal appliqué à la borne X42/9 sur la carte d’E/S analogiques. La valeur indiquée dépend du choix fait au paramètre 26-50 Sortie borne X42/9.

18-35 Entrée ANA X42/11 [V]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation.</td><td>Faux</td></tr>
</table>
</div>

Affichage de la valeur du signal appliqué à la borne X42/11 sur la carte d’E/S analogiques. La valeur indiquée dépend du choix fait au paramètre 26-60 Sortie borne X42/11.

#### 18-36 Entrée ANA X48/2 [mA]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -20 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le courant réel mesuré sur entrée X48/2.

18-37 Entrée temp.X48/4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -500 à 500</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la t° réelle mesurée à l’entrée X48/4. L’unité de température est basée sur la sélection du paramètre 35-00 Unité temp. born.X48/4.

#### 18-38 Entrée temp.X48/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -500 à 500</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la t° réelle mesurée à l’entrée X48/7. L’unité de t° est basée sur la sélection du paramètre 35-02 Unité temp. born.X48/7.

#### 18-39 Entrée t° X48/10

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -500 à 500</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la t° réelle mesurée à l’entrée X48/10. L’unité de t° est basée sur la sélection du paramètre 35-04 Unité temp. born.X48/10.

<span id="page-433"></span>

## 6.19.5 18-4* Lecture données ESPG

Paramètres de configuration de l’affichage du VLT® Programmable I/O MCB 115.

#### 18-40 Entrée ANA X49/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -20 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la val. réelle sur l’entrée X49/1 comme val. de tension, de courant ou de t°.

#### 18-41 Entrée ANA X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -20 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur réelle sur l’entrée X49/3 comme val. de tension, de courant ou de t°.

#### 18-42 Entrée ANA X49/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -20 à 20</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la val. réelle sur l’entrée X49/5 comme val. de tension, de courant ou de t°.

#### 18-43 Entrée ANA X49/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique la valeur réelle en sortie de la borne X49/7 en V ou mA. La valeur indiquée dépend du choix fait au paramètre 36-40 Sortie ANA borne X49/7.

#### 18-44 Entrée ANA X49/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique la valeur réelle en sortie de la borne X49/9 en V ou mA. La valeur indiquée dépend du choix fait au paramètre 36-50 Sortie ANA borne X49/9.

<span id="page-434"></span>

#### 18-45 Entrée ANA X49/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 30</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique la valeur réelle en sortie de la borne X49/11 en V ou mA. La valeur indiquée dépend de la sélection effectuée au paramètre 36-60 Sortie ANA borne X49/11.

18-46 Sortie digit. X49 [bin]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 15</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Affiche la valeur binaire de toutes les sorties digitales d’E/S programmables.

## 6.19.6 18-4* Last Warning

#### 18-47 Last Warning

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre affiche le dernier avertissement.

#### 18-48 Last Warning Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique combien de fois le dernier avertissement a été actif.

## 6.19.7 18-5* Active Alarms/Warnings

Les paramètres de ce groupe de paramètres indiquent les entrées de référence et de retour.

#### 18-50 Affichage ss capt. [unité]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 SensorlessUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 SensorlessUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

![](../_img/p0434-18.png){width=701px}

<span id="page-435"></span>

Ce paramètre affiche la pression ou le débit sur la base des calculs sans capteur. Cette valeur n’est pas utilisée pour le contrôle et sera actualisée uniquement si les données sans capteur prennent en charge le débit et la pression.

#### 18-55 Active Alarm Numbers

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [20]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre contient un tableau des 20 alarmes actuellement actives. « 0 » = aucune alarme.

#### 18-56 Active Warning Numbers

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [20]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre contient un tableau de 20 d’avertissements max. qui sont actuellement actifs. « 0 » = aucun avertissement.

## 6.19.8 18-5* Flow Calculation

#### 18-57 Air Pressure to Flow Air Flow

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 AirPresToFlowUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999 AirPresToFlowUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le débit d’air qui est calculé sur la base de la différence de pression mesurée.

## 6.19.9 18-6* Inputs & Outputs 2

#### 18-60 Digital Input 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique les états des signaux des entrées digitales actives.

- 0 = Pas de signal

- 1 = Signal connecté

<span id="page-436"></span>

## 6.19.10 18-6* Diagnosis Readout 2

#### 18-67 Alarm Word 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le mot d’alarme 4 sous forme de valeur hexadécimale.

#### 18-68 Warning Word 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 4294967295</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le mot d’avertissement 4 sous forme de valeur hexadécimale.

## 6.19.11 18-7* Rectifier Status

#### 18-70 Mains Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 1000 V, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique la tension réseau.

#### 18-71 Mains Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Hz</td><td>Type de paramètre :</td><td>Plage, -100 à 100 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la fréquence réseau.

#### 18-72 Mains Imbalance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique le déséquilibre maximal pour les 3 mesures réseau phase à phase.

<span id="page-437"></span>

#### 18-73 Worst Inrush

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 10000</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre identifie quelle précharge active produit les données indiquées au paramètre 18-70 Mains Voltage, au paramètre 18-71 Mains Frequency, au paramètre 18-72 Mains Imbalance, et au paramètre 18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, etc.

#### 18-74 Inrush Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 1000, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le mode rapporté de chaque carte de précharge/inrush. Les valeurs sont :

- 0 = unknown

- 1 = inrush

- 2 = running

Les indices sont les suivants :

- 0 = inrush1

- 1 = inrush2

- 2 = inrush3

- 3 = inrush4

#### 18-75 Rectifier DC Volt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 10000 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la tension CC mesurée sur le module redresseur.

#### 18-76 Mains Voltage 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 1000 V, tableau [16]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher les mesures réseau phase à phase. Les valeurs sont RMS. Les indices sont les suivants :

- 0 = inrush1 average

- 1 = inrush2 average

- 4 = inrush1 L1

<span id="page-438"></span>

- 5 = inrush2 L1

- 8 = inrush1 L2

- 9 = inrush2 L2

- = inrush1 L3

- = inrush2 L3

#### 18-77 Mains Frequency 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Hz</td><td>Type de paramètre :</td><td>Plage, -100 à 100 Hz, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la mesure de la fréquence réseau. Les indices sont les suivants :

- 0 = inrush1

- 1 = inrush2

#### 18-78 Mains Imbalance 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher le déséquilibre maximal mesuré pour les 3 mesures réseau phase à phase. Les indices sont les suivants :

- 0 = inrush1

- 1 = inrush2

#### 18-79 Rectifier DC Volt. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 1000 V, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la tension CC mesurée sur le module redresseur. Les indices sont les suivants :

- 0 = inrush1

- 1 = inrush2
