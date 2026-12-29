# 6.22 Groupe de paramètres 22- Fonctions Fonctions

## 6.22.1 22-0* Divers

22-00 Retard verrouillage ext.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le retard de l’ordre de verrouillage externe.

22-01 Tps filtre puissance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0.50 s</td><td>Type de paramètre :</td><td>Plage, 0,02 à 10 s</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler constante de tps pour affichage puiss. filtrée. Une valeur plus élevée assure un affichage plus stable mais une réponse plus lente du système aux changements.

## 6.22.2 22-1* Air Pres. to Flow

22-10 Air Pressure to Flow Signal Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de fonction</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-492"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la source de signal à utiliser pour mesurer la différence de pression à partir de laquelle le débit d’air est calculé. En cas d’utilisation d’entrées analogiques, la mise à l’échelle doit être utilisée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Pas de fonction</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[15]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[16]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Entrée ANA X49/5</td><td></td></tr>
<tr><td>[19]</td><td>Pressure 3</td><td></td></tr>
<tr><td>[20]</td><td>Pressure 4</td><td></td></tr>
</table>
</div>

#### 22-11 Air Pressure to Flow Fan k-factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1000</td><td>Type de paramètre :</td><td>Plage, 1 à 10000</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser le facteur k pour calculer le débit d’air. Saisir le facteur k du ventilateur conformément à la valeur fournie par le fabricant du ventilateur.

#### 22-12 Air Pressure to Flow Air Density

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1,2</td><td>Type de paramètre :</td><td>Plage, 0,001 à 10</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser la densité de l’air pour calculer le débit d’air. Saisir la densité de l’air dans les environnements avec flux d’air.

#### 22-13 Air Pressure to Flow Fan Flow Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] m<sup>3</sup>/h</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

![](../_img/p0492-12.png){width=701px}

<span id="page-493"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’unité dans laquelle le débit d’air calculé est affiché.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[1]</td><td>m<sup>3</sup>/s</td><td></td></tr>
</table>
</div>

#### 22-14 Air Pressure to Flow Signal Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’unité de la source de signal à utiliser pour mesurer la différence de pression.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Aucun</td><td>Une unité de référence/retour est utilisée à la place d’une unité de signal.</td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm Hg</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/po<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>po WG</td><td></td></tr>
<tr><td>[173]</td><td>pi WG</td><td></td></tr>
<tr><td>[174]</td><td>in Hg</td><td></td></tr>
</table>
</div>

<span id="page-494"></span>

## 6.22.3 22-2* Détect.abs. débit

![](../_img/p0494-02.png){width=682px}

**Illustration 82: Schéma de détection d’absence de débit**

Le variateur inclut des fonctions de détection des conditions de charge du système permettant d’arrêter le moteur :

- Détection de puissance faible

- Détection de vitesse basse

L’un de ces 2 signaux doit être actif pendant un temps déterminé (paramètre 22-24 Retard abs. débit) avant que l’action sélectionnée ne s’exécute. Les actions suivantes sont disponibles au paramètre 22-23 Fonct. abs débit :

- Aucune action

- Avertissement

- Alarme

- Mode veille

#### Détection d’absence de débit

Cette fonction permet de détecter l’absence de débit dans des systèmes de pompe où toutes les soupapes peuvent être fermées. La fonction peut être appliquée au régulateur PI intégré et à un régulateur PI externe. Programmer la configuration au paramètre 1-00 Mode Config.

Mode de configuration du

- régulateur PI intégré : boucle fermée

- régulateur PI externe : boucle ouverte

**REMARQUE**

Toujours procéder à l’ajustement d’absence de débit avant de configurer les paramètres du régulateur PI.

<span id="page-495"></span>

![](../_img/p0495-01.png){width=682px}

**Illustration 83: Détect.abs. débit**

![](../_img/p0495-03.png){width=682px}

**Illustration 84: Courbe de détection d’absence de débit**

La détection d’absence de débit repose sur la mesure de la vitesse et de la puissance. À une certaine vitesse, le variateur évalue la puissance en l’absence de débit. Cette cohérence est établie selon le réglage de deux ensembles de vitesse et de leur puissance associée sans débit. En surveillant la puissance, il est possible de détecter des conditions d’absence de débit dans des systèmes présentant une pression d’aspiration variable ou des systèmes de pompe présentant une caractéristique plate à basse vitesse.

Les deux ensembles de données doivent être basés sur la mesure de la puissance à environ 50 % et 85 % de la vitesse maximum avec les soupapes fermées. Les données sont programmées dans le _groupe de paramètres 22-3* Régl.puiss.abs débit_ . Il est également possible d’exécuter [0] Config. auto puiss.faible (sélectionné au paramètre 22-20 Config. auto puiss.faible). Cette sélection effectue pas à pas la procédure de mise en service et enregistre les données mesurées. Lors de la configuration automatique, sélectionner [0] Boucle ouverte au paramètre 1-00 Mode Config., voir le _groupe de paramètres 22-3* Régl.puiss.abs débit_ .

<span id="page-496"></span>

**REMARQUE**

En cas d’utilisation du régulateur PI intégré, procéder au réglage en l’absence de débit avant de configurer les paramètres du régulateur PI.

#### Détection de vitesse basse

La détection de basse vitesse émet un signal si le moteur fonctionne à la vitesse minimale définie au paramètre 4-11 Vit. mot., limite infér. [tr/min] ou au paramètre 4-12 Vitesse moteur limite basse [Hz]. Les actions sont communes à la détection d’absence de débit (sélection individuelle impossible).

La détection de vitesse basse n’est pas limitée aux systèmes présentant une situation sans débit, mais peut être appliquée à un système où l’exploitation à une vitesse minimum permet l’arrêt du moteur tant que la charge ne nécessite pas une vitesse supérieure à la vitesse minimum, par exemple les systèmes avec ventilateurs et compresseurs.

**REMARQUE**

Dans les systèmes de pompe, s’assurer que la vitesse minimale du paramètre 4-11 Vit. mot., limite infér. [tr/min] ou du paramètre 4-12 Vitesse moteur limite basse [Hz] a été définie à un niveau suffisamment élevé pour la détection, car la pompe peut fonctionner à une vitesse supérieure même avec les soupapes fermées.

#### Détection de pompe à sec

Si la pompe est désamorcée (faible puissance consommée-vitesse élevée), la détection d’absence de débit peut également être utilisée pour la détection. La fonction peut être utilisée avec le régulateur PI intégré et le régulateur PI externe.

Deux conditions déclenchent un signal de pompe à sec :

- puissance consommée inférieure au niveau d’absence de débit

- pompe fonctionnant en boucle ouverte à la vitesse ou référence maximale (la plus basse des deux).

Le signal doit être actif pendant un temps déterminé (paramètre 22-27 Retar.pomp.à sec) avant que l’action sélectionnée ne s’exécute. Les actions suivantes sont disponibles (paramètre 22-26 Fonct.pompe à sec) :

- Avertissement

- Alarme

Activer et mettre en service la détection d’absence de débit dans le paramètre 22-23 Fonct. abs débit et dans le _groupe de paramètres 22-3* Régl.puiss.abs débit_ .

#### 22-20 Config. auto puiss.faible

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Démarrage de la configuration automatique des données de puissance pour régler la puissance sans débit.

<span id="page-497"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0*]|Inactif|||
|[1]|Activé|atteint sa température de service normale.<br>limite supér. [tr/min] ou le paramètre 4-14 Vitesse moteur limite haute<br>[Hz] sur la vitesse de fonctionnement maximale du moteur.<br>le régulateur PI intégré car les réglages sont réinitialisés lors du passage<br>de boucle fermée à boucle ouverte au paramètre 1-00 Mode Config .<br>réglages dans le paramètre 1-03 Caract.couple que ceux pour<br>l’exploitation ultérieure.<br>Une séquence de configuration automatique est activée, réglant<br>automatiquement la vitesse à environ 50 % et 85 % de la vitesse<br>nominale du moteur ( paramètre 4-13 Vit.mot., limite supér. [tr/<br>min] et paramètre 4-14 Vitesse moteur limite haute [Hz] ). À ces 2<br>vitesses, la puissance consommée est automatiquement mesurée<br>et enregistrée.<br>Avant d’activer la configuration auto :<br>l<br>l|REMARQUE : Effectuer la configuration auto lorsque le système a<br>REMARQUE : Il est important de régler le paramètre 4-13 Vit.mot.,<br>REMARQUE : Effectuer la configuration auto avant de configurer<br>REMARQUE : Procéder à l’ajustement en utilisant les mêmes<br>Fermer les vannes afin de créer une condition d’absence de<br>débit.<br>Régler le variateur en boucle ouverte ( paramètre 1-00<br>Mode Config. ). Il est également important de configurer le<br>paramètre 1-03 Caract.couple .|

#### 22-21 Détect.puiss.faible

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour activer/désactiver la détection d’absence de débit sur la base de la puissance du moteur mesurée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>Activé</td><td>Pour régler les paramètres du groupe de paramètres 22-3* Régl.puiss.abs débit à des fins d’exploitation correcte, mettre la détection de faible puissance en service.</td></tr>
</table>
</div>

#### 22-22 Détect. fréq. basse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-498"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour activer/désactiver la détection d’absence de débit en fonction du fonctionnement à la vitesse moteur limite basse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]</td><td>Activé</td><td>Détecte lorsque le moteur fonctionne à une vitesse définie au paramètre 4-11 Vit. mot., limite infér. [tr/min] ou au paramètre 4-12 Vitesse moteur limite basse [Hz].</td></tr>
</table>
</div>

#### 22-23 Fonct. abs débit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Actions communes à Détection de faible puissance et Détection de vitesse basse (sélections individuelles impossibles).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Inactif</td><td><strong>REMARQUE</strong><br>Ne pas régler le paramètre 14-20 Mode reset sur [13] Reset auto infini lorsque le paramètre 22-23 Fonct. abs débit est<br>réglé sur [3] Alarme. Cela entraîne un cycle continu de fonctionnement et d’arrêt du variateur en cas de détection d’absence de débit.<br><strong>REMARQUE</strong><br>Désactiver la fonction bipasse automatique du bipasse si<br>• le variateur dispose d’un bipasse à vitesse constante<br>avec une fonction de bipasse automatique qui<br>démarre le bipasse en cas de condition d’alarme persistante, ET<br>• [3] Alarme est sélectionnée en tant que fonction d’absence de débit.</td></tr>
<tr><td>[1]</td><td>Mode veille</td><td>Le variateur passe en mode veille et s’arrête lorsqu’une condition d’absence de débit est détectée. Voir le groupe de paramètres 22-4* Mode veille pour connaître les options de programmation du mode veille.</td></tr>
</table>
</div>

<span id="page-499"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Avertissement</td><td>Le variateur continue de fonctionner, mais émet un avertissement d’absence de débit (avertissement 92, Abs. de débit). Une sortie digitale ou un bus de communication série peut transmettre un avertissement à un autre équipement.</td></tr>
<tr><td>[3]</td><td>Alarme</td><td>Le variateur cesse de fonctionner et émet une alarme d’absence de débit (alarme 92, Abs. de débit). Une sortie digitale du variateur ou un bus de communication série peut transmettre une alarme à un autre équipement.</td></tr>
</table>
</div>

22-24 Retard abs. débit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 1 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la durée de détection continue d’une puissance faible/vitesse basse avant activation d’un signal permettant de prendre des mesures. Si la détection disparaît avant la fin de la temporisation, cette dernière est réinitialisée.

#### 22-26 Fonct.pompe à sec

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action pour le fonctionnement à sec de la pompe. Pour utiliser la détection de pompe à sec :

- Activer la détection de faible puissance dans le paramètre 22-21 Détect.puiss.faible.

- Mettre la détection de puissance faible en service en utilisant le _groupe de paramètres 22-3* Régl.puiss.abs débit_ ou le paramètre 22-20 Config. auto puiss.faible.

**REMARQUE**

Ne pas régler le paramètre 14-20 Mode reset sur [13] Reset auto. infini lorsque le paramètre 22-26 Fonct.pompe à sec est réglé sur [2] Alarme. Cela entraîne un cycle continu de fonctionnement et d’arrêt du variateur en cas de détection de pompe à sec.

**REMARQUE**

Pour les variateurs équipés d’un bipasse à vitesse constante : Si une fonction de bipasse automatique démarre le bipasse dans des conditions d’alarme persistantes, désactiver la fonction de bipasse automatique si l’option _[2] Alarme_ ou _[3] Alarme reset man._ est sélectionnée comme fonction de pompe à sec.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Avertissement</td><td>Le variateur continue de fonctionner, mais émet un avertissement de pompe à sec (avertissement 93, Pompe à sec). Une sortie digitale du variateur ou un bus de communication série peut transmettre un avertissement à un autre équipement.</td></tr>
</table>
</div>

![](../_img/p0499-15.png){width=720px}

<span id="page-500"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Arrêt</td><td>Le variateur s’arrête et émet une alarme de pompe à sec.</td></tr>
<tr><td>[3]</td><td>Alarme reset man.</td><td>Le variateur s’arrête et émet une alarme d’absence de débit (alarme 92, Abs. de débit). Une sortie digitale du variateur ou un bus de communication série peut transmettre une alarme à un autre équipement.</td></tr>
<tr><td>[4]</td><td>Arrêt et alarme</td><td></td></tr>
</table>
</div>

#### 22-27 Retar.pomp.à sec

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la durée d’activation de la pompe à sec avant l’émission d’un avertissement ou d’une alarme. Le variateur attend que la temporisation d’absence de débit (paramètre 22-24 Retard abs. débit) expire avant le démarrage de la temporisation de la pompe à sec.

#### 22-28 Vit. faible sans débit [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 4-11 à par. 4-13 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la référence de vitesse sans débit en tr/min.

#### 22-29 Vit. faible sans débit [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 4-12 à par. 4-14 [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la référence de vitesse sans débit en Hz.

## 6.22.4 22-3* Régl.puiss.abs débit

**REMARQUE**

Régler le paramètre 1-03 Caract.couple avant l’ajustement.

Si le réglage automatique est désactivé au paramètre 22-20 Config. auto puiss.faible, la séquence de réglage est la suivante :

1. Fermer la vanne principale pour arrêter le débit.

2. Faire fonctionner le moteur jusqu’à ce que le système atteigne la température de service normale.

3. Appuyer sur [ _Hand On_ ] et régler la vitesse à environ 85 % de la vitesse nominale. Noter la vitesse exacte.

<span id="page-501"></span>

4. Relever la puissance consommée en consultant la puissance réelle dans la ligne de données du LCP ou en observant l’un des paramètres suivants dans le Menu principal :

   - a. Paramètre 16-10 Puissance moteur [kW] ou

   - b. Paramètre 16-11 Puissance moteur[CV]

5. Noter la puissance affichée.

6. Modifier la vitesse à environ 50 % de la vitesse nominale. Noter la vitesse exacte.

7. Relever la puissance consommée en consultant la puissance réelle dans la ligne de données du LCP ou en observant l’un des paramètres suivants dans le Menu principal :

   - a. Paramètre 16-10 Puissance moteur [kW] ou

   - b. Paramètre 16-11 Puissance moteur[CV]

8. Noter la puissance affichée.

9. Programmer les vitesses utilisées aux :

   - a. paramètre 22-32 Vit. faible [tr/min]

   - b. paramètre 22-33 Vit. faible [Hz]

   - c. paramètre 22-36 Vit.élevée [tr/min]

   - d. paramètre 22-37 Vit.élevée [Hz]

10. Programmer les valeurs de puissance associées aux :

   - a. paramètre 22-34 Puiss.vit.faible [kW]

   - b. paramètre 22-35 Puiss.vit.faible [CV]

   - c. paramètre 22-38 Puiss.vit.élevée [kW]

   - d. paramètre 22-39 Puiss.vit.élevée [CV]

11. Revenir en arrière à l’aide des touches [ _Auto On_ ] ou [ _Off_ ].

#### 22-30 Puiss. sans débit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 kW</td><td>Type de paramètre :</td><td>Plage, 0 à 0 kW</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lecture de puissance sans débit calculée à vitesse réelle. Si la puissance chute à la valeur affichée, le variateur considère la condition comme une situation d’absence de débit.

#### 22-31 Correct. facteur puiss.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 1 à 400 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Apporter des corrections à la puissance calculée au paramètre 22-30 Puiss. sans débit. Si l’absence de débit est détectée alors que cela ne devrait pas être le cas, diminuer le réglage. Cependant, si l’absence de débit n’est pas détectée alors que cela devrait être le cas, augmenter le réglage au-delà de 100 %.

<span id="page-502"></span>

#### 22-32 Vit. faible [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 22-36 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre si le paramètre 0-02 Unité vit. mot. est réglé sur [0] Tr/min (paramètre non visible si [1] Hz est sélectionné). Régler la vitesse utilisée à 50 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

#### 22-33 Vit. faible [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 22-37 [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre si le paramètre 0-02 Unité vit. mot. est réglé sur [1] Hz (paramètre non visible si [0] Tr/min est sélectionné). Régler la vitesse utilisée à 50 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

#### 22-34 Puiss.vit.faible [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 5,50 kW</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre si le paramètre 0-03 Réglages régionaux est réglé sur [0] International (paramètre non visible si [1] Amérique Nord est sélectionné). Régler la puissance consommée au niveau de vitesse de 50 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

#### 22-35 Puiss.vit.faible [CV]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 7,50 CV</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre si le paramètre 0-03 Réglages régionaux est réglé sur [1] Amérique Nord (paramètre non visible si [0] International est sélectionné). Régler la puissance consommée au niveau de vitesse de 50 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

#### 22-36 Vit.élevée [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 4-13 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-503"></span>

Utiliser ce paramètre si le paramètre 0-02 Unité vit. mot. est réglé sur [0] Tr/min (paramètre non visible si [1] Hz est sélectionné). Régler la vitesse utilisée à 85 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

#### 22-37 Vit.élevée [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 4-14 [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre si le paramètre 0-02 Unité vit. mot. est réglé sur [1] Hz (paramètre non visible si [0] Tr/min est sélectionné). Régler la vitesse utilisée à 85 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

#### 22-38 Puiss.vit.élevée [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 5,50 kW</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre si le paramètre 0-03 Réglages régionaux est réglé sur [0] International (paramètre non visible si [1] Amérique Nord est sélectionné). Régler la puissance consommée au niveau de vitesse de 85 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

#### 22-39 Puiss.vit.élevée [CV]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 7,50 CV</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre si le paramètre 0-03 Réglages régionaux est réglé sur [1] Amérique Nord (paramètre non visible si [0] International est sélectionné). Régler la puissance consommée au niveau de vitesse de 85 %. Cette fonction permet de mémoriser les valeurs requises pour ajuster la détection d’absence de débit.

## 6.22.5 22-4* Mode veille

Si la charge sur le système permet d’arrêter le moteur et qu’elle est surveillée, le moteur peut être arrêté en activant la fonction de mode veille. Il ne s’agit pas d’une commande d’arrêt normale, mais elle décélère le moteur jusqu’à 0 tr/min et cesse de l’alimenter. En mode veille, certaines conditions sont surveillées afin de déceler le moment où la charge a de nouveau été appliquée au système.

Le mode veille peut être activé via la détection d’absence de débit/détection de vitesse minimale (programmation à l’aide des paramètres de détection d’absence de débit, voir le diagramme de fluence au _groupe de paramètres 22-2* Détect.abs. débit_ ) ou par le biais d’un signal externe appliqué à l’une des entrées digitales (programmation à l’aide des paramètres de configuration des entrées digitales, _groupe de paramètres 5-1* Entrées digitales_ , en sélectionnant [66] Mode veille). Le mode veille est uniquement activé lorsqu’aucune condition de réveil n’est présente. Pour pouvoir utiliser un contacteur débitmétrique électromécanique, par exemple, afin de détecter une condition d’absence de débit et d’activer le mode veille, l’action doit s’exécuter sur le front montant du signal externe appliqué (sinon le variateur ne quittera pas le mode veille une fois le signal connecté en permanence).

<span id="page-504"></span>

**REMARQUE**

Si le mode veille s’appuie sur la détection d’absence de débit/vitesse minimale, sélectionner [1] Mode veille au paramètre 22-23 Fonct. abs débit.

Si le paramètre 25-26 Arrêt en abs. débit est configuré sur [1] Activé, l’activation du mode veille envoie un ordre au contrôleur de cascade (si activé) pour amorcer l’arrêt des pompes décalées (vitesse fixe) avant d’arrêter la pompe principale (vitesse variable).

Lors de l’accès au mode veille, la ligne d’état inférieure du LCP affiche _Mode veille_ .

Voir également le diagramme de fluence du _groupe de paramètres 22-2* Détect.abs. débit_ . Il existe plusieurs modes d’utilisation de la fonction de mode veille.

<span id="page-505"></span>

![](../_img/p0505-01.png){width=682px}

**Illustration 85: Fonction de mode veille**

1. Systèmes où le régulateur PI intégré permet de contrôler la pression ou la température, par exemple, systèmes de suralimentation avec un signal de retour de pression appliqué au variateur par un capteur de pression. Définir le _paramètre 1-00 Mode Config._ sur _[3] Boucle fermée_ et configurer le régulateur PI pour les signaux de référence et de retour souhaités.

![](../_img/p0505-04.png){width=661px}

**Illustration 86: Exemple avec système de suralimentation**

Si aucun débit n’est détecté, le variateur augmente la consigne de la pression de manière à garantir une légère surpression dans le système (suralimentation à régler au _paramètre 22-45 Consign.surpres._ ). Le retour du capteur de pression est surveillé, puis cette

<span id="page-506"></span>

pression a chuté d’un pourcentage défini en dessous de la consigne normale pour la pression (Pset). Le moteur accélère à nouveau et la pression atteint la valeur réglée (P set ).

![](../_img/p0506-02.png){width=661px}

**Illustration 87: Système de suralimentation**

2. Dans les systèmes où la pression ou la température est commandée par un régulateur PI externe, les conditions de réveil ne peuvent pas reposer sur le retour du capteur de pression/température, étant donné que la consigne est inconnue. Dans l’exemple avec un système de suralimentation, la pression souhaitée (Pset) n’est pas connue. Régler le paramètre 1-00 Mode Config. sur [0] Boucle ouverte.

![](../_img/p0506-05.png){width=661px}

**Illustration 88: Exemple avec système de suralimentation**

Lors d’une détection de faible puissance ou de vitesse basse, le moteur est arrêté, mais le signal de référence (fref) émis par le contrôleur externe est toujours sous surveillance. En raison de la basse pression générée, le contrôleur augmente le signal de référence pour gagner en pression. Une fois que le signal de référence a atteint une valeur définie fwake, le moteur redémarre. La vitesse est réglée manuellement par un signal de référence externe (référence distante). Utiliser les réglages par défaut ( _groupe de paramètres 22-3* Régl.puiss.abs débit_ ) pour ajuster la fonction d’absence de débit.

<span id="page-507"></span>

**Tableau 49: Vue d’ensemble de la configuration**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Régulateur PI interne (</strong>paramètre 1-00 Mode Config. : boucle fermée<strong>)</strong></th><th colspan="2"><strong>Régulateur PI externe ou contrôle manuel (</strong>paramètre 1-00 Mode Config. : boucle ouverte<strong>)</strong></th></tr>
<tr><td></td><td><strong>Mode veille</strong></td><td><strong>Réveil</strong></td><td><strong>Mode veille</strong></td><td><strong>Réveil</strong></td></tr>
<tr><td>Détection d’absence de débit (pompes unique-ment)</td><td>Oui</td><td>–</td><td>Oui (sauf réglage manuel de la vitesse)</td><td>–</td></tr>
<tr><td>Détection de vitesse basse</td><td>Oui</td><td>–</td><td>Oui</td><td>–</td></tr>
<tr><td>Signal externe</td><td>Oui</td><td>–</td><td>Oui</td><td>–</td></tr>
<tr><td>Pression/température (transmise)</td><td>–</td><td>Oui</td><td>–</td><td>Non</td></tr>
<tr><td>Fréquence de sortie</td><td>–</td><td>Non</td><td>–</td><td>Oui</td></tr>
</table>
</div>

**REMARQUE**

Le mode veille n’est pas actif tant que la référence locale l’est (régler manuellement la vitesse à l’aide des touches de navigation). Voir le paramètre 3-13 Type référence. Le mode veille ne fonctionne pas en mode Hand on. Effectuer la configuration auto en boucle ouverte avant de régler l’entrée/sortie en boucle fermée.

#### 22-40 Tps de fct min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la durée de fonctionnement minimale souhaitée pour le moteur après une commande de démarrage (entrée digitale ou bus de terrain) avant l’accès au mode veille.

#### 22-41 Tps de veille min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le temps de maintien minimum en mode veille. Ce réglage est prioritaire sur les conditions de réveil.

#### 22-42 Vit. réveil [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 4-11 à par. 4.13 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-508"></span>

À utiliser si le paramètre 0-02 Unité vit. mot. a été réglé sur [0] Tr/min (paramètre non visible si [1] Hz est sélectionné). À utiliser uniquement si le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte et si la référence de vitesse est appliquée par un contrôleur externe. Régler la vitesse de référence au niveau correspondant à l’annulation du mode veille.

#### 22-43 Vit. réveil [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 4-12 à par. 4-14 [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

À utiliser si le paramètre 0-02 Unité vit. mot. a été réglé sur [1] Hz (paramètre non visible si [0] Tr/min est sélectionné). À utiliser uniquement si le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte et si la référence de vitesse est appliquée par un contrôleur externe chargé de la pression. Régler la vitesse de référence au niveau correspondant à l’annulation du mode veille.

#### 22-44 Différence réf./ret. réveil

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

À utiliser uniquement si le paramètre 1-00 Mode Config. est réglé sur [3] Boucle fermée et si le régulateur PI intégré est utilisé pour contrôler la pression. Régler la chute de pression autorisée en pourcentage de la consigne de pression (Pset) avant d’annuler le mode veille.

#### 22-45 Consign.surpres.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, -100 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

À utiliser uniquement si le paramètre 1-00 Mode Config. est réglé sur [3] Boucle fermée et si le régulateur PI intégré est utilisé. Dans un système avec contrôle permanent de la pression par exemple, il est intéressant d’augmenter la pression du système avant l’arrêt du moteur. Cela prolonge le temps d’arrêt du moteur et contribue à éviter les démarrages/arrêts fréquents. Régler la surpression/ surtempérature en pourcentage de la consigne de pression (Pset)/température avant d’accéder au mode veille. Si elle est réglée sur 5 %, la pression de suralimentation correspond à Pset x 1,05. Il est possible d’utiliser des valeurs négatives, pour le contrôle de tour de refroidissement par exemple, où un changement négatif est nécessaire.

#### 22-46 Tps surpression max.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>60 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

À utiliser uniquement si le paramètre 1-00 Mode Config. est réglé sur [3] Boucle fermée et si le régulateur PI intégré est utilisé pour contrôler la pression. Régler la durée maximum admissible du mode de suralimentation. Si la durée définie est dépassée, le mode veille s’active, sans attendre l’obtention de la pression de suralimentation établie.

<span id="page-509"></span>

## 6.22.6 22-5* Fin de courbe

Les conditions de fin de courbe se produisent lorsqu’une pompe produit un volume trop important pour garantir la pression définie. Cette situation peut se produire en cas de fuite dans le système des conduites de distribution après la pompe. Une telle fuite entraîne le fonctionnement de la pompe à la fin de la caractéristique de pompe valide pour la vitesse maximale définie au paramètre 4-13 Vit.mot., limite supér. [tr/min] ou au paramètre 4-14 Vitesse moteur limite haute [Hz]. Si le retour est en dessous de la consigne pour la pression requise pendant une durée définie (paramètre 22-51 Retard fin courbe) et que la pompe fonctionne à la vitesse maximale définie au paramètre 4-14 Vitesse moteur limite haute [Hz], la fonction sélectionnée au paramètre 22-50 Fonction fin courbe est exécutée. Il est possible d’obtenir un signal sur l’une des sorties digitales en sélectionnant [192] Fin de courbe dans le _groupe de paramètres 5-3* Sorties digitales_ et/ou _le groupe de paramètres 5-4* Relais_ . Le signal est présent lorsqu’une condition de fin de courbe apparaît et que la sélection au paramètre 22-50 Fonction fin courbe est différente de [0] Inactif. La fonction Fin de courbe peut être utilisée uniquement lors de l’exploitation avec le contrôleur PID intégré ([3] Boucle fermée au paramètre 1-00 Mode Config.).

#### 22-50 Fonction fin courbe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Un redémarrage automatique réinitialise l’alarme et démarre à nouveau le système.

**REMARQUE**

Ne pas régler le paramètre 14-20 Mode reset sur [13] Reset auto. infini lorsque le paramètre 22-50 Fonction fin de courbe est réglé sur [2] Alarme. Cela entraînerait un cycle continu de fonctionnement et d’arrêt du variateur lorsqu’une condition de fin de courbe est détectée.

**REMARQUE**

Si le variateur est équipé d’un bipasse à vitesse constante avec une fonction de bipasse automatique activant le bipasse en cas de conditions d’alarme persistantes, désactiver la fonction de bipasse automatique si [2] Alarme ou [3] Alarme reset man. est sélectionné comme fonction de fin de courbe.

**Option Nom Description** [0*] Inactif Surveillance de fin de courbe inactive. [1] Avertissement Le variateur continue de fonctionner, mais il émet un avertissement de fin de courbe (avertissement 94, Fin de courbe). Une sortie digitale du variateur ou un bus de terrain peut transmettre un avertissement à un autre équipement. [2] Alarme Le variateur cesse de fonctionner et émet une alarme de fin de courbe (alarme 94, Fin de courbe). Une sortie digitale du variateur ou un bus de terrain peut transmettre une alarme à un autre équipement.

<span id="page-510"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Alarme reset man.</td><td>Le variateur cesse de fonctionner et émet une alarme de fin de courbe (alarme 94, Fin de courbe). Une sortie digitale du variateur ou un bus de terrain peut transmettre une alarme à un autre équipement.</td></tr>
<tr><td>[4]</td><td>Arrêt et alarme</td><td></td></tr>
</table>
</div>

#### 22-51 Retard fin courbe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lors de la détection d’une condition de fin de courbe, une temporisation est activée. À l’expiration de la temporisation définie dans ce paramètre, et lorsque la condition de fin de courbe est constante sur la totalité de la période, la fonction réglée au paramètre 22-50 Fonction fin courbe est activée. Si la condition disparaît avant l’expiration de la temporisation, cette dernière est réinitialisée.

#### Paramètre 22-52 End of Curve Tolerance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>2,5 %</td><td>Type de paramètre :</td><td>Plage, 0,5 à 20,0 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir la tolérance requise pour la fonction de fin de courbe.

## 6.22.7 22-6* Détect.courroi.cassée

La détection de courroie cassée peut être utilisée aussi bien dans des systèmes en boucle fermée qu’en boucle ouverte pour des pompes, ventilateurs et compresseurs. Si le couple moteur estimé est inférieur à la valeur de couple de courroie cassée (paramètre 22-61 Coupl.courroi.cassée) et que la fréquence de sortie du variateur est supérieure ou égale à 15 Hz, la fonction de courroie cassée (paramètre 22-60 Fonct.courroi.cassée) s’exécute.

#### 22-60 Fonct.courroi.cassée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ne pas régler le paramètre 14-20 Mode reset sur [13] Reset auto. infini lorsque le paramètre 22-60 Fonct.courroi.cassée est réglé sur [2] Arrêt. Cela entraînerait un cycle continu de fonctionnement et d’arrêt du variateur en cas de détection de courroie cassée.

<span id="page-511"></span>

**REMARQUE**

Si le variateur est équipé d’un bipasse à vitesse constante avec une fonction de bipasse automatique activant le bipasse en cas de conditions d’alarme persistantes, désactiver la fonction de bipasse automatique si [2] Arrêt est sélectionné comme fonction de courroie cassée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Surveillance de fin de courbe inactive.</td></tr>
<tr><td>[1]</td><td>Avertissement</td><td>Le variateur continue de fonctionner, mais il émet un avertissement de courroie cassée (avertissement 95, Courroie cassée). Une sortie digitale du variateur ou un bus de terrain peut transmettre un avertissement à un autre équipement.</td></tr>
<tr><td>[2]</td><td>Arrêt</td><td>Le variateur cesse de fonctionner et émet une alarme de courroie cassée (alarme 95, Courroie cassée). Une sortie digitale du variateur ou un bus de terrain peut transmettre une alarme à un autre équipement.</td></tr>
</table>
</div>

#### 22-61 Coupl.courroi.cassée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle le couple de courroie cassée sous forme de pourcentage du couple moteur nominal.

#### 22-62 Retar.courroi.cassée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle le temps pendant lequel les conditions de courroie cassée doivent être actives avant que l’action sélectionnée au paramètre 22-60 Fonct.courroi.cassée ne soit exécutée.

## 6.22.8 22-7* Protect. court-circuit

Lors du contrôle de compresseurs de réfrigération, il est souvent nécessaire de limiter le nombre de démarrages. Pour ce faire, une méthode consiste à garantir une durée de fonctionnement minimum (temps imparti entre un démarrage et un arrêt), ainsi qu’un intervalle minimum entre les démarrages. Cela signifie que toute commande d’arrêt normale peut être annulée par la fonction de temps de fonctionnement minimum (paramètre 22-77 Tps de fct min.). Les commandes de démarrage normales (démarrage/jogging/ gel) peuvent être annulées par l’intervalle entre les fonctions au démarrage (paramètre 22-76 Tps entre 2 démarrages). Aucune de ces deux fonctions n’est active si le mode Hand on ou Off a été sélectionné via le LCP. En cas de sélection de [ _Hand On_ ] ou [ _Off_ ], les deux temporisations sont réinitialisées à 0 et ne commencent pas le décompte tant que la touche [ _Auto_ ] n’est pas actionnée et qu’une commande de démarrage active n’est pas appliquée.

<span id="page-512"></span>

**REMARQUE**

Un ordre de roue libre ou un signal d’autorisation de marche manquant annule les fonctions de temps de fonctionnement min. et d’intervalle entre les fonctions au démarrage.

#### 22-75 Protect. court-circuit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0*]</td><td>Désactivé</td><td>La temporisation définie au paramètre 22-76 Tps entre 2 démarrages est désactivée.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>La temporisation définie au paramètre 22-76 Tps entre 2 démarrages est activée.</td></tr>
</table>
</div>

#### 22-76 Tps entre 2 démarrages

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Réglages du par. 22-77</td><td>Type de paramètre :</td><td>Plage, par. 22-77 à 3600 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler l’intervalle minimum entre 2 démarrages. Toute commande de démarrage normal (démarrage/jogging/gel) est ignorée jusqu’à l’expiration de la temporisation.

#### 22-77 Tps de fct min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0 à par. 22-76 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne fonctionne pas en mode cascade.

Règle la durée de fonctionnement minimum après une commande de démarrage normale (démarrage/jogging/gel). Toute commande d’arrêt normale est ignorée jusqu’à l’expiration de la durée définie. La temporisation commence le décompte après une commande de démarrage normale (démarrage/jogging/gel). Elle est annulée par un ordre de lâchage ou de verrouillage externe.

#### 22-78 Annul. tps de fct min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

![](../_img/p0512-15.png){width=701px}

<span id="page-513"></span>

**REMARQUE**

|Ce paramètre fonctionne uniquement dans les systèmes à contrôle PID inversé.||||
|---|---|---|---|
|**Option**|**Nom**|**Description**||
|[0]*|Désactivé|Le retour n’annule pas le temps de fonctionnement minimum.||
|[1]|Activé|Le retour annule le temps de|fonctionnement minimum.|
|22-79 Valeur annul|. tps de fct min.|||
|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999 à<br>999999,999 ProcessCtrlUnit|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Définir la valeur de retour à laquelle la temporisation de temps de fonctionnement minimum doit être annulée. Lorsque le signal de retour chute en dessous de cette valeur, le moteur est arrêté même si la temporisation de temps de fonctionnement minimum n’a pas expiré.

## 6.22.9 22-8* Compensa° du débit

Il n’est pas toujours possible de placer un capteur de pression à un point distant du système et il est seulement possible de le placer à proximité de la sortie ventilateur/pompe. La compensation du débit fonctionne en ajustant la consigne en fonction de la fréquence de sortie, qui est presque proportionnelle au débit, ce qui compense ainsi les pertes élevées à hauts débits.

HDESIGN (pression requise) est la consigne pour le fonctionnement en boucle fermée (PI) du variateur, qui est définie pour un fonctionnement en boucle fermée sans compensation du débit. Il est recommandé d’utiliser la compensation du glissement et les tr/min comme unité.

![](../_img/p0513-07.png){width=682px}

**Illustration 89: Compensa. débit**

**REMARQUE**

Lorsque la compensation du débit est utilisée avec le contrôleur de cascade ( _groupe de paramètres 25-** Contrôleur cascade_ ), la consigne réelle ne dépend pas de la vitesse (débit) mais du nombre de pompes activées.

<span id="page-514"></span>

![](../_img/p0514-01.png){width=682px}

**Illustration 90: Compensation de débit avec contrôleur de cascade**

Deux méthodes peuvent être employées, selon que l’on connaît ou non la vitesse au point de travail de conception du système.

**Tableau 50: Consigne définie par le nombre de pompes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre utilisé</strong></th><th><strong>Vitesse au point de fonctionne-ment CONNUE</strong></th><th><strong>Vitesse au point de fonctionne-ment INCONNUE</strong></th><th><strong>Contrôleur de cascade</strong></th></tr>
<tr><td>Paramètre 22-80 Compensat. débit</td><td>+</td><td>+</td><td>+</td></tr>
<tr><td>Paramètre 22-81 Approx. courbe linéaire-quadratique</td><td>+</td><td>+</td><td>–</td></tr>
<tr><td>Paramètre 22-82 Calcul pt de travail</td><td>+</td><td>+</td><td>–</td></tr>
<tr><td>Paramètre 22-83 Vit abs débit [tr/min]/paramètre 22-84 Vit. abs. débit [Hz]</td><td>+</td><td>+</td><td>–</td></tr>
<tr><td>Paramètre 22-85 Vit pt<br>de fonctionnement [tr/min]/paramètre 22-86 Vit. à pt de fonctionnement [Hz]</td><td>+</td><td>–</td><td>–</td></tr>
<tr><td>Paramètre 22-87 Pression à vit. ss débit</td><td>+</td><td>+</td><td>+</td></tr>
<tr><td>Paramètre 22-88 Pression à vit. nominal</td><td>–</td><td>+</td><td>–</td></tr>
<tr><td>Paramètre 22-89 Débit pt de fonctionnement</td><td>–</td><td>+</td><td>–</td></tr>
<tr><td>Paramètre 22-90 Débit à vit. nom.</td><td>–</td><td>+</td><td>–</td></tr>
</table>
</div>

#### 22-80 Compensat. débit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-515"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0*]|Désactivé|La compensation de la consigne n’est pas active.|
|[1]|Activé|La compensation de la consigne est active et permet un|
|||fonctionnement de la consigne à compensation de débit.|
|22-81 Approx.|courbe linéaire-quadratique||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est invisible en mode cascade.

**Exemple 1 :** Le réglage de ce paramètre permet d’ajuster la forme de la courbe de contrôle.

- 0 % = linéaire

- 100 % = forme idéale (théorique)

![](../_img/p0515-08.png){width=682px}

**Illustration 91: Approx. courbe linéaire-quadratique**

#### 22-82 Calcul pt de travail

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-516"></span>

![](../_img/p0516-01.png){width=682px}

**Illustration 92: Exemple 1 : Vitesse au point de travail connu de conception du système**

À partir de la fiche technique indiquant les caractéristiques à différentes vitesses de l’équipement concerné, la lecture simple des points HDESIGN et QDESIGN permet de trouver le point A qui est le point de travail de conception du système. Les caractéristiques de la pompe à ce point doivent être identifiées et la vitesse associée programmée. Fermer les vannes et ajuster la vitesse jusqu’à ce que HMIN soit atteint pour identifier la vitesse au point d’absence de débit. Le réglage du paramètre 22-81 Approx. courbe linéaire-quadratique permet alors d’ajuster indéfiniment la forme de la courbe de contrôle.

![](../_img/p0516-04.png){width=682px}

**Illustration 93: Exemple 2 : Vitesse au point de travail inconnu de conception du système**

La vitesse au point de travail de conception du système n’est pas connue : Lorsque la vitesse au point de travail de conception du système n’est pas connue, un autre point de référence sur la courbe de contrôle doit être déterminé à l’aide de la fiche technique. La vitesse nominale sur la courbe et le tracé de la pression de fonctionnement (HDESIGN, point C) permettent de déterminer le débit à cette pression, QRATED. De même, le tracé du débit de fonctionnement (QDESIGN, point D) permet de déterminer la pression HDESIGN à ce débit. À partir de ces deux points sur la courbe de la pompe, ainsi que de HMIN tel que décrit, le variateur peut calculer le point de référence B et donc tracer la courbe de contrôle qui inclut aussi le point de travail de conception du système A.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactivé</td><td>Le calcul du point de travail n’est pas actif. À utiliser si la vitesse au point de conception est connue.</td></tr>
<tr><td>[1]</td><td>Activé</td><td>Le calcul du point de travail est actif. L’activation de ce paramètre permet de calculer le point de travail inconnu de conception du système à la vitesse de 50/60 Hz, à partir des données d’entrée définies aux :<br>• Paramètre 22-83 Vit abs débit [tr/min]<br>• Paramètre 22-84 Vit. abs. débit [Hz]<br>• Paramètre 22-87 Pression à vit. ss débit<br>• Paramètre 22-88 Pression à vit. nominal<br>• Paramètre 22-89 Débit pt de fonctionnement<br>• Paramètre 22-90 Débit à vit. nom.</td></tr>
</table>
</div>

<span id="page-517"></span>

#### 22-83 Vit abs débit [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 22-85 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Modifications au cours du fonctionnement :</td><td>Vrai</td></tr>
</table>
</div>

Résolution 1 tr/min. Saisir la vitesse du moteur en tr/min, à laquelle le débit est nul et la pression minimale HMIN est obtenue. Sinon, saisir la vitesse en Hz dans le paramètre 22-84 Vit. abs. débit [Hz]. Si le paramètre 0-02 Unité vit. moteur est réglé sur Tr/min, le paramètre 22-85 Vit pt de fonctionnement [tr/min] doit également être utilisé. Fermer les vannes et réduire la vitesse jusqu’à ce que la pression minimale HMIN soit obtenue pour déterminer cette valeur.

#### 22-84 Vit. abs. débit [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à par. 22-86 [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Résolution 0,033 Hz. Saisir la vitesse du moteur en Hz à laquelle le débit a effectivement cessé et la pression minimale HMIN est obtenue. Sinon, saisir la vitesse en tr/min au paramètre 22-83 Vit abs débit [tr/min]. Si le paramètre 0-02 Unité vit. mot. est réglé sur Hz, le paramètre 22-86 Vit. à pt de fonctionnement [Hz] doit également être utilisé. Fermer les vannes et réduire la vitesse jusqu’à ce que la pression minimale HMIN soit obtenue pour déterminer cette valeur.

22-85 Vit pt de fonctionnement [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 22-83 à 60000 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Résolution 1 tr/min. Uniquement visible lorsque le paramètre 22-82 Calcul pt de travail est réglé sur [0] Désactivé. Saisir la vitesse moteur en tr/min à laquelle le point de travail de conception du système est obtenu. Sinon, saisir la vitesse en Hz dans le paramètre 22-86 Vit. à pt de fonctionnement [Hz]. Si le paramètre 0-02 Unité vit. mot. est réglé sur Tr/min, le paramètre 22-83 Vit abs débit [tr/min] doit également être utilisé.

22-86 Vit. à pt de fonctionnement [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 22-84 à par. 4-19 [Hz]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Résolution 0,033 Hz. Uniquement visible lorsque le paramètre 22-82 Calcul pt de travail est réglé sur [0] Désactivé. Saisir la vitesse moteur en Hz à laquelle le point de travail de conception du système est obtenu. Sinon, saisir la vitesse en tr/min dans le paramètre 22-85 Vit pt de fonctionnement [tr/min]. Si le paramètre 0-02 Unité vit. moteur est réglé sur Hz, le paramètre 22-83 Vit abs débit [tr/min] doit également être utilisé.

<span id="page-518"></span>

#### 22-87 Pression à vit. ss débit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à par. 22-88</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la pression HMIN correspondant à la vitesse sans débit en unités de référence/retour.

#### 22-88 Pression à vit. nominal

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>999999,999</td><td>Type de paramètre :</td><td>Plage, par. 22-87 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur correspondant à la pression à vitesse nominale en unités de référence/retour. Cette valeur peut être définie à l’aide de la fiche technique de la pompe.

#### 22-89 Débit pt de fonctionnement

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur correspondant au débit au point de fonctionnement. Aucune unité n’est requise.

22-90 Débit à vit. nom.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 999999999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur correspondant au débit à vitesse nominale. Cette valeur peut être définie à l’aide de la fiche technique de la pompe.
