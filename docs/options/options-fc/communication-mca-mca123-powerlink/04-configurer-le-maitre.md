# 4 Configurer le maître

## 4.1 Importation du fichier XDD

Pour configurer un maître POWERLINK, l'outil de configuration a besoin d'un fichier XDD pour chaque type d'esclave sur le réseau. Le fichier XDD est un fichier texte contenant les données de process de communication nécessaires pour un esclave. Télécharger le fichier XDD pour les variateurs de fréquence de série FC à l'adresse [www.danfoss.com/BusinessAreas/DrivesSolutions/.](http://www.danfoss.com/BusinessAreas/DrivesSolutions/)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>15-61 Version logicielle option</td><td>Fichier</td></tr>
<tr><td>1.02</td><td>FC 301 : 0x0200008D_FC301_01.xdd<br>FC 302 : 0x0200008D_FC302_01.xdd</td></tr>
<tr><td rowspan="2">1.12</td><td>FC 301 : 0x0200008D_FC301_08.xdd<br>FC 302 : 0x0200008D_FC302_08.xdd</td></tr>
<tr><td>FCD 302 : FCD 302 : 0x0200008D_FCD302_08.xdd</td></tr>
</table>
</div>

Tableau 4.1 Fichier XDD par version logicielle POWERLINK

Les étapes suivantes montrent comment ajouter un dispositif à l'outil Automation Studio. Pour les outils venant d'autres fabricants, se reporter à leurs manuels.

1. Dans Automation Studio, sélectionner le menu [Outils] et [Importer dispositif bus].

![](_img/p0017-10.png){width=9px}

![](_img/p0017-11.png){width=277px}

Illustration 4.1 Automation Studio

2. Sélectionner un fichier XDD pour que Automation Studio l'importe dans sa bibliothèque. Pour enregistrer de nouvelles informations, sélectionner le menu [Enregistrer tout] ou l'icône à plusieurs disquettes.

![](_img/p0017-14.png){width=9px}

![](_img/p0017-15.png){width=274px}

Illustration 4.2 Sélection du fichier XDD

## 4.2 Configuration du maître

Sélectionner le maître E/S POWERLINK pour ouvrir l'interface POWERLINK dans le maître Automation Studio.

1. Cliquer droit et sélectionner [Ouvrir POWERLINK].

![](_img/p0017-20.png){width=274px}

![](_img/p0017-21.png){width=9px}

Illustration 4.3 Ouvrir POWERLINK

<span id="page-18"></span>

2. Cliquer droit sur l'icône réseau et sélectionner [Insérer].

![](_img/p0018-04.png){width=9px}

![](_img/p0018-05.png){width=276px}

Illustration 4.4 Aperçu physique

3. Sélectionner [Danfoss FC 302].

![](_img/p0018-08.png){width=281px}

Illustration 4.5 Sélection du module contrôleur

La série Danfoss FC est insérée dans le système maître POWERLINK.

4. Configurer les E/S, cliquer droit sur l'icône Danfoss et sélectionner [Ouvrir configuration E/S].

![](_img/p0018-13.png){width=7px}

![](_img/p0018-14.png){width=286px}

Illustration 4.6 Configuration E/S

5. Par défaut, l'option POWERLINK n'a aucune donnée de process attribuée à son mappage E/S. Attribuer les données de process en réglant les canaux (paramètre FC) sur lecture ou écriture. Sélectionner le signe [+] situé devant le menu des canaux pour développer la liste et sélectionner les paramètres. Dans l'exemple suivant, ont été sélectionnés :

   - Objet 2690 mot de contrôle 1 de bus de terrain

   - Objet 2692 référence 1 de bus de terrain

   - Objet 2643 mot d'état

   - Objet 2645 valeur effective principale

![](_img/p0018-21.png){width=293px}

Illustration 4.7 Sélection des paramètres

<span id="page-19"></span>

**AVIS!**

Vérifier qu'il y a au maximum dix canaux sélectionnés dans chaque direction. Sinon le PLC entame un redémarrage continu du réseau.

6. La configuration de POWERLINK contient désormais le variateur de fréquence de la série Danfoss FC comme esclave et communique avec les quatre mots. L'étape finale consiste à mapper les E/S aux variables du PLC, ce qui crée le mappage E/S. Sélectionner les mappages E/S en cliquant droit sur l'icône [Danfoss FC 302] et en sélectionnant [Ouvrir mappage E/S].

Les variables peuvent également être directement déclarées en sélectionnant le nom de canal pour chaque signal et en saisissant directement les attributs.

![](_img/p0019-07.png){width=8px}

![](_img/p0019-08.png){width=287px}

Illustration 4.10 Variables directement déclarées

![](_img/p0019-10.png){width=286px}

![](_img/p0019-11.png){width=8px}

Cette opération ajoute le Danfoss FC 302 dans le système B&R. Le variateur de fréquence peut désormais être contrôlé et supervisé via POWERLINK.

Illustration 4.8 Mappage des E/S aux variables du PLC

Le mappage peut désormais être lié directement aux variables déjà définies.

![](_img/p0019-15.png){width=285px}

![](_img/p0019-16.png){width=8px}

Illustration 4.9 Variables déjà définies

<span id="page-20"></span>
