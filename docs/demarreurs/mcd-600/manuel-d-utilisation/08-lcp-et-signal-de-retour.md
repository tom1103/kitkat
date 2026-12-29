# 8 LCP et signal de retour

## 8.1 LCP local et signal de retour

![](_img/p0058-06.png){width=323px}

**Illustration 24: LCP local**

- 1 Affichage à quatre lignes pour indiquer l’état et les 3 Touches de navigation du menu<sup>**(1)**</sup> détails de programmation.

- 2 Voyants d’état.

**1**

- Back/Reset : permet de quitter le menu ou le paramètre, ou d’annuler un changement de paramètre. Cette touche permet également de réinitialiser un déclenchement.

- Menu/Store : permet d’entrer dans un menu ou un paramètre, ou d’enregistrer un changement de paramètre.

- Flèches : permettent de passer au menu ou paramètre précédent ou suivant, de changer le réglage du paramètre sélectionné ou de faire défiler les écrans d’état.

## 8.2 LCP à distance

Le LCP à distance peut être utilisé pour commander le démarreur progressif si le paramètre 1-1 Origine commande est réglé sur Clavier distant.

- Si le LCP à distance n’est pas sélectionné comme origine de commande, les touches [Start], [Stop] et [Reset] n’ont aucun effet.

- Sur le LCP à distance, l’écran et les touches de navigation des menus sont toujours actifs.

- Lorsqu’une touche est enfoncée sur le LCP local, l’écran du LCP à distance se met à jour pour que les deux concordent.

<span id="page-59"></span>

![](_img/p0059-02.png){width=68px}

### LCP et signal de retour

## R E M A R Q U E

Le LCP peut être raccordé ou retiré en toute sécurité lorsque le démarreur progressif fonctionne. Il n’est pas nécessaire de supprimer la tension réseau ou de commande.

## R E M A R Q U E

Si le paramètre 1-1 Source commande est réglé sur Clavier distant, la suppression du LCP à distance provoque un déclenchement.

![](_img/p0059-08.png){width=324px}

**Illustration 25: LCP à distance**

- 1 Affichage à quatre lignes pour indiquer l’état et les détails de programmation.

- 2 Voyants d’état.

- 3 Touches de navigation du menu<sup>**(1)**</sup>

- 4 Raccourci vers le menu Origine commande dans Outils de config.

- 5 Touches de commande locale.

- 6 Touches de raccourci pour un accès rapide aux tâches courantes :<sup>**(2)**</sup>

**1**

- Back : permet de quitter le menu ou le paramètre, ou d’annuler un changement de paramètre.

- Menu/Store : permet d’entrer dans un menu ou un paramètre, ou d’enregistrer un changement de paramètre.

- Touches fléchées : permettent de passer au menu ou paramètre précédent ou suivant, de changer le réglage du paramètre sélectionné ou de faire défiler les écrans d’état.

**2**

- Journal : ouvrir le menu Journaux.

- Graphique : sélectionner le graphique à afficher ou mettre en pause/redémarrer le graphique (maintenir enfoncé plus de 0,5 s).

- Outils : Ouvrir les Outils de configuration.

<span id="page-60"></span>

![](_img/p0060-03.png){width=68px}

## 8.3 Réglage du contraste de l’affichage

## R E M A R Q U E

Les LCP locaux et à distance peuvent être ajustés indépendamment l’un de l’autre.

**1.** Appuyer sur la touche [Back] et la maintenir enfoncée.

**2.** Appuyer sur [▵] pour éclaircir l’affichage ou sur [▿] pour l’assombrir.

## 8.4 Voyants d’état du démarreur progressif

![](_img/p0060-10.png){width=270px}

**Illustration 26: Voyants d’état sur le LCP**

**Tableau 27: Description des voyants**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom du voyant</strong></th><th><strong>Allumé</strong></th><th><strong>Clignote</strong></th></tr>
<tr><td>Ready (Prêt)</td><td>Le moteur est arrêté et le démarreur progressif est prêt à démarrer.</td><td>Le moteur est arrêté et le démarreur progressif n’est pas prêt à dé-marrer :<br>• En attente du délai de redémarrage (paramètre 5-16 Tempo re-démarrage).<br>• Les modèles thermiques indiquent que le démarreur progressif et/ou le moteur sont trop chauds pour démarrer en toute sé-curité.<br>• L’entrée de reset (RESET, COM +) est ouverte.</td></tr>
<tr><td>Run (Régime éta-bli)</td><td>Le moteur est en état de régime établi (réception de la pleine tension).</td><td>Le moteur démarre ou s’arrête.</td></tr>
<tr><td>Trip (Déclenche-ment)</td><td>Le démarreur progressif a disjoncté.</td><td>Le démarreur progressif est en état d’avertissement.</td></tr>
<tr><td>Local</td><td>Le démarreur progressif est contrôlé via un LCP à distance.</td><td>–</td></tr>
</table>
</div>

Si tous les voyants sont éteints, le démarreur progressif ne reçoit pas de tension de commande.

## 8.5 Écrans

### 8.5.1 Informations relatives au démarreur progressif

Lors de la mise sous tension, l’écran d’informations relatives au démarreur progressif donne des informations sur le calibre, les versions logicielles et le numéro de série du démarreur progressif.

![](_img/p0060-18.png){width=84px}

**Illustration 27: Écran d’accueil**

<span id="page-61"></span>

![](_img/p0061-01.png){width=68px}

### Manuel d’utilisation

### LCP et signal de retour

- 1 Versions du logiciel : Interface utilisateur, contrôle du moteur, LCP à distance (la version du logiciel du LCP à distance n’est affichée que lorsqu’un LCP à distance est connecté)

- 2 Code du modèle : Courant nominal, tension réseau, taille du châssis, tension de commande

### 8.5.2 Écrans de retour configurables

Sélectionner les informations à afficher à l’écran. Pour basculer entre les 2 écrans configurables, appuyer sur [▵] et [▿].

### 8.5.3 Écran de contrôle du fonctionnement

Les écrans de contrôle du fonctionnement indiquent le courant de fonctionnement du moteur dans la partie supérieure de l’écran. Pour sélectionner les informations affichées dans la moitié inférieure, appuyer sur [▵] et [▿].

- Courant secteur en temps réel sur chaque phase.

- Informations sur le dernier démarrage.

- Date et heure.

![](_img/p0061-13.png){width=224px}

**Illustration 28: Écran de contrôle du fonctionnement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Courant de fonctionnement du moteur<br>2 Durée du démarrage (secondes)</td><td>3 Courant de démarrage maximal tiré (en pourcent-age du courant de pleine charge du moteur) 4 Augmentation calculée de la température du mo-teur</td></tr>
</table>
</div>

### 8.5.4 Graphique de performance

Le graphique de performance fournit un affichage en temps réel des performances d’exploitation. Utiliser les paramètres 10-2 à 10-5 pour formater le graphique.

L’écran du LCP principal donne des informations sur le courant du moteur.

|000.0 A<br>0-400%|
|---|

|e77ha757.10|
|---|

Si un LCP à distance est raccordé, appuyer sur [Graph] pour modifier les données du graphique. Le graphique peut indiquer :

- le courant du moteur ;

- la température du moteur ;

- le facteur de puissance du moteur ;

- les données de l’entrée analogique de la carte avancée (si installée).

<span id="page-62"></span>

![](_img/p0062-03.png){width=68px}
