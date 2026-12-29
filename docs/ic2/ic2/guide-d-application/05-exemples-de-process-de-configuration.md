# 5 Exemples de process de configuration

## 5.1 Présentation et conditions préalables

La section couvre les étapes de configuration de base d’un variateur. Utiliser les rubriques suivantes comme référence lors de la configuration/mise en service du variateur :

- Pour plus d’informations sur le panneau de commande, voir 3.2.4.1 <u>Vue d’ensemble de la configuration de base du panneau de commande..</u>

- Pour plus d’informations sur l’utilisation de MyDrive® Insight, voir 3.3.1 <u>Vue d’ensemble de MyDrive® Insight.</u>

- Des informations détaillées sur les paramètres sont décrites au chapitre _Descriptions des paramètres_ .

Un schéma de câblage type pour Variateurs de fréquence iC2-Micro est illustré.

![](_img/p0049-08.png){width=681px}

**Illustration 35: Schéma de câblage**

<span id="page-50"></span>

- 1 Self CC dans MA05a.

- 2 Le hacheur de freinage intégré s’applique uniquement aux variateurs dans la plage de puissance de 3x380-480 V 2,2 kW (3,0 HP) et au-dessus, et 3x200-240 V 1,5 kW (2 HP) et au-dessus.

- 3 Pas de bornes BR pour les variateurs 1x100-120 V, 1x200-240 V, 3x200-240 V 0,37-0,75 kW (0,5-1,0 HP), et 3x380-480 V 0,37-1,5 kW (0,5-2,0 HP).

- 4 Sélectionner le mode PNP ou NPN via le paramètre P9.4.1.1 Mode E/S digitale (PNP=Source, NPN=Radiateur).

- 5 Utiliser le commutateur S640 (borne du bus) pour permettre la terminaison sur le port RS-485 (bornes 68 et 69).

## 5.2 Configuration de base d’un variateur

La procédure couvre la configuration de base d’un variateur.

###### Condition préalable :

- S’assurer que le variateur est monté de manière sûre, comme décrit dans le _Variateurs de fréquence iC2-MicroManuel d’utilisation_ .

- Pour utiliser MyDrive® Insight pour la configuration, installer <u>[MyDrive® Insight](https://suite.mydrive.danfoss.com/content/tools)</u> à partir de l’application MyDrive® Suite.

La configuration de base d’un variateur comprend les étapes suivantes.

1. Configuration des réglages du réseau et du module de puissance (type de réseau et classe de tension).

2. Réglage du mode de fonctionnement.

3. Configuration de la source de commande.

4. Configuration de la communication via bus de terrain, le cas échéant.

Les étapes sont décrites en détail comme suit :

1. Configurer les réglages du réseau d’alimentation à l’aide du paramètre suivant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>1.2.2</td><td>Type de réseau</td><td>[12] 380-440V/50Hz</td><td>6</td></tr>
</table>
</div>

2. Configurer le mode de fonctionnement à l’aide du paramètre suivant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>5.4.2</td><td>Mod. exploitation.</td><td>[0] Boucle ouv. vit.</td><td>100</td></tr>
</table>
</div>

3. Configurer les réglages de la source de commande à l’aide des paramètres suivants.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>5.5.1.1</td><td>Type contrôle</td><td>[0] Digital. et mot ctrl.</td><td>801</td></tr>
<tr><td>5.5.1.2</td><td>Source contrôle</td><td>[1] FC Port (Port FC)</td><td>802</td></tr>
<tr><td>5.5.3.5</td><td>Fonction référence</td><td>[0] Somme</td><td>304</td></tr>
<tr><td>5.5.3.6</td><td>Emplacement de la référence</td><td>[0] Lié à loc./dis.</td><td>313</td></tr>
<tr><td>5.5.3.7</td><td>Source référence 1</td><td>[1] Entrée ANA 33</td><td>315</td></tr>
<tr><td>5.5.3.8</td><td>Source référence 2</td><td>[2] Entrée ANA 34</td><td>316</td></tr>
<tr><td>5.5.3.9</td><td>Source référence 3</td><td>[11] Référence bus locale</td><td>317</td></tr>
<tr><td>5.5.2.1</td><td>Sélect.roue libre</td><td>[3] Digital ou bus</td><td>850</td></tr>
<tr><td>5.5.2.2</td><td>Sélect. arrêt rapide</td><td>[3] Digital ou bus</td><td>851</td></tr>
</table>
</div>

![](_img/p0050-23.png){width=701px}

<span id="page-51"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>5.5.2.4</td><td>Sélect.dém.</td><td>[3] Digital ou bus</td><td>853</td></tr>
<tr><td>5.5.2.5</td><td>Sélect.Invers.</td><td>[3] Digital ou bus</td><td>854</td></tr>
<tr><td>9.4.1.2</td><td>Entrée DIG T13</td><td>[8] Démarrage</td><td>510</td></tr>
<tr><td>9.4.1.3</td><td>Entrée DIG T14</td><td>[10] Inversion</td><td>511</td></tr>
<tr><td>9.4.1.4</td><td>Entrée DIG T15</td><td>[1] Reset</td><td>512</td></tr>
<tr><td>9.4.1.5</td><td>Entrée DIG T17</td><td>[14] Jogging</td><td>513</td></tr>
</table>
</div>

## 5.3 Configuration du variateur par accès rapide via le panneau de commande

Les étapes suivantes montrent le process d’accès rapide.

1. Mettre le variateur sous tension.

2. Appuyer sur le bouton _Home/Menu_ du panneau de commande pour accéder à la structure du menu.

3. Sélectionner _QACC_ et saisir **q1 Données moteur** pour sélectionner d’abord le type de moteur à l’aide du P 4.2.1.1 Type de moteur.

4. Régler la valeur des paramètres des données du moteur dans l’ordre, en fonction du type de moteur sélectionné.

5. Exécuter l’adaptation automatique au moteur (AMA), si nécessaire. Voir 5.4.5 <u>Adaptation automatique au moteur (AMA).</u>

6. Sélectionner le type d’application dans **q2 Sélection d’application** et raccorder les bornes d’E/S en fonction. Pour plus d’informations, voir 5.5.1 <u>Vue d’ensemble de la sélection d’application.</u>

7. Entrer **q3 Contrôle moteur** pour configurer les limites de référence, les limites de sortie et le temps de rampe.

8. Appuyer sur _REM/LOC_ pour régler le variateur en fonctionnement à distance.

9. Démarrer le variateur via les bornes d’E/S.

## 5.4 Configuration du moteur

### 5.4.1 Vue d’ensemble de la configuration du moteur

Ce chapitre décrit des exemples de configuration du moteur.

**REMARQUE**

Les paramètres spécifiés dans la configuration du moteur ne peuvent pas être ajustés lorsque le moteur est en marche.

Le process de configuration contient l’indice de menu, le nom du paramètre, le réglage recommandé des paramètres et le numéro de paramètre. Le numéro de paramètre est une référence d’identification unique du paramètre. Pour une description détaillée d’un paramètre, se reporter au chapitre _Descriptions des paramètres_ .

### 5.4.2 Configuration de moteur asynchrone

1. Pour configurer le moteur asynchrone, régler les paramètres suivants :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage recommandé</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>4.2.2.1</td><td>Puissance nominale</td><td>Comme indiqué sur la plaque signalétique.</td><td>120</td></tr>
<tr><td>4.2.2.2</td><td>Tension nominale</td><td>Comme indiqué sur la plaque signalétique.</td><td>122</td></tr>
</table>
</div>

<span id="page-52"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage recommandé</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>4.2.2.4</td><td>Fréquence nominale</td><td>Comme indiqué sur la plaque signalétique.</td><td>123</td></tr>
<tr><td>4.2.2.3</td><td>Courant nominal</td><td>Comme indiqué sur la plaque signalétique.</td><td>124</td></tr>
<tr><td>4.2.2.5</td><td>Vitesse nominale</td><td>Comme indiqué sur la plaque signalétique.</td><td>125</td></tr>
</table>
</div>

2. Régler les paramètres suivants pour une performance optimale en mode VVC+ ; des données de moteur supplémentaires sont nécessaires pour le réglage des paramètres suivants.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage recommandé</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>4.2.3.1</td><td>Résistance du stator (Rs)</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>130</td></tr>
<tr><td>4.2.3.2</td><td>Résistance du rotor (Rr)</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>131</td></tr>
<tr><td>4.2.3.4</td><td>Réactance de fuite du stator -Xls</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>133</td></tr>
<tr><td>4.2.3.6</td><td>Réactance de magnétisation - Xm</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>135</td></tr>
</table>
</div>

VVC+ est le mode de commande le plus robuste. Dans la plupart des situations, il assure un fonctionnement optimal sans nécessiter aucun autre réglage. Lancer une AMA complète pour assurer une performance optimale. Voir 5.4.5 <u>Adaptation automatique au moteur (AMA).</u>

### 5.4.3 Configuration de moteur PM en VVC+

###### Conditions préalables

1. Régler P 4.2.1.1 Type de moteur sur les options suivantes pour activer le fonctionnement du moteur PM :

   - ¢ [1] PM, SPM non saillant ou [3] PM, IPM saillant.

2. Sélectionner [0] Boucle ouv. vit. dans P 5.4.2 Mod. exploitation.

###### Procédure

1. Régler les paramètres suivants à l’aide de la plaque signalétique du moteur et de la fiche technique du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage recommandé</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>4.2.2.3</td><td>Courant nominal</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>124</td></tr>
<tr><td>4.2.3.7</td><td>Couple nominal cont. moteur</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>126</td></tr>
<tr><td>4.2.2.5</td><td>Vitesse nominale</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>125</td></tr>
<tr><td>4.2.1.2</td><td>Nombre de pôles</td><td>Comme indiqué sur la fiche technique du moteur.</td><td>139</td></tr>
</table>
</div>

<span id="page-53"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage recommandé</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>4.2.3.1</td><td>Résistance du stator (Rs)</td><td>Saisir la résistance des enroulements du stator de la phase au commun (Rs). Si seules les données entre phases sont disponibles, diviser la valeur<br>par 2 pour obtenir la valeur de<br>la phase au point étoile. Il est aussi possible de mesurer la valeur avec un ohmmètre, qui tient également compte de la résistance du câble. Diviser la valeur mesurée par 2 et saisir le résultat.</td><td>130</td></tr>
<tr><td>4.2.4.3</td><td>Inductance axe d (Ld)</td><td>Saisir l’inductance de l’axe<br>direct moteur PM de la phase<br>au point commun. Si seules<br>les données entre phases sont disponibles, diviser la valeur<br>par 2 pour obtenir la valeur de<br>la phase au point étoile. Il est aussi possible de mesurer la valeur avec un inductancemètre, qui tient également compte de l’inductance du câble. Diviser la valeur mesurée par 2 et saisir le résultat.</td><td>137</td></tr>
<tr><td>4.2.4.1</td><td>FCEM à 1 000 tr/min</td><td>Saisir la force contre-électromotrice (FCEM) du moteur PM phase à phase à la vitesse mécanique de 1 000 tr/min (valeur RMS). La FCEM est la tension générée par un moteur PM lorsqu’aucun variateur de fréquence n’est connecté et que l’arbre est tourné vers l’extérieur. Généralement, la FCEM est spécifiée comme mesure entre deux phases pour la vitesse nominale du moteur ou pour<br>1 000 tr/min. Si la valeur n’est pas disponible pour une vitesse de moteur de 1 000 tr/min, calculer la valeur correcte comme suit : Par exemple, si la FCEM à 1 800 tr/min est de 320 V, la FCEM à 1 000 tr/min se calcule comme suit : FCEM = (tension / tr/min) * 1 000 = (320/1 800) * 1 000 = 178.</td><td>140</td></tr>
</table>
</div>

<span id="page-54"></span>

VVC+ est le mode de commande le plus robuste. Dans la plupart des situations, il assure un fonctionnement optimal sans nécessiter aucun autre réglage. Lancer une AMA complète pour assurer une performance optimale. Voir 5.4.5 <u>Adaptation automatique au moteur (AMA).</u>

2. Pour tester le fonctionnement du moteur, démarrer le moteur à vitesse faible (100 à 200 tr/min). Si le moteur ne tourne pas, vérifier l’installation, la configuration générale des paramètres et les données de moteur.

3. Effectuer l’opération de parking en réglant P 5.6.14 Sync. courant de parking moteur % et P 5.6.13 Sync. temps de parking moteur. Les valeurs de réglage d’usine des paramètres peuvent être ajustées et augmentées pour les applications à forte inertie. Démarrer le moteur à vitesse nominale. Si l’application ne fonctionne pas bien, vérifier les réglages PM VVC+. Le tableau suivant donne des recommandations en fonction des applications.

**Tableau 12: Recommandations en fonction des applications**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Application</strong></th><th><strong>Réglages</strong></th></tr>
<tr><td>Applications à faible inertie ICharge/IMoteur&lt;5</td><td>• Augmenter la valeur de P 4.4.4.10 Const. temps de filtre tension d’un facteur de 5-10.<br>• Diminuer la valeur de P 4.4.4.7 Gain d’amortissement.<br>• Diminuer la valeur (&lt;100 %) de P 4.4.4.14 Courant min. à faible vitesse.</td></tr>
<tr><td>Applications à inertie moyenne 50&gt;ICharge/IMoteur&gt;5</td><td>Conserver les valeurs calculées.</td></tr>
<tr><td>Applications à forte inertie ICharge/IMoteur&gt;50</td><td>Augmenter les valeurs de P 4.4.4.7 Gain d’amortissement, P 4.4.4.9 Const. temps de filtre faible vitesse et P 4.4.4.8 Const. temps de filtre vitesse élevée.</td></tr>
<tr><td>Charge élevée à faible vitesse &lt;30 % (vitesse nominale)</td><td>Augmenter la valeur de P 4.4.4.10 Const. temps de filtre tension. Augmenter la valeur de P 4.4.4.14 Courant min. à faible vitesse (si elle est &gt;100 % trop longtemps, cela peut provoquer une surchauffe du moteur).</td></tr>
</table>
</div>

Si le moteur commence à osciller à une certaine vitesse, augmenter P 4.4.4.7 Gain d’amortissement. Augmenter la valeur par petits incréments. Le couple de démarrage peut être réglé au P 4.4.4.14 Courant min. à faible vitesse. 100 % fournit un couple de démarrage égal au couple nominal.

### 5.4.4 Configuration de la commande de vitesse avec E/S utilisant le réglage par défaut

1. Aller au groupe de paramètres 5 Application et spécifier ce qui suit :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglages recommandés</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>5.4.3</td><td>Principe de contrôle du moteur</td><td>Utiliser le réglage par défaut : [1] VVC+. Dans la plupart des situations, VVC+ assure un fonctionnement optimal sans nécessiter aucun autre réglage.</td><td>101</td></tr>
<tr><td>5.4.2</td><td>Mod. exploitation.</td><td>Utiliser le réglage par défaut : [0] Boucle ouv. vit.</td><td>100</td></tr>
<tr><td>9.4.1.2</td><td>Entrée DIG T13</td><td>Utiliser le réglage par défaut : [8] Démarrage</td><td>510</td></tr>
<tr><td>9.4.1.3</td><td>Entrée DIG T14</td><td>Utiliser le réglage par défaut : [10] Inversion</td><td>511</td></tr>
<tr><td>9.4.1.4</td><td>Entrée DIG T15</td><td>Utiliser le réglage par défaut : [1] Reset</td><td>512</td></tr>
<tr><td>9.4.1.5</td><td>Entrée DIG T17</td><td>Utiliser le réglage par défaut : [14] Jogging</td><td>513</td></tr>
</table>
</div>

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglages recommandés</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>5.5.3.7</td><td>Source référence 1</td><td>[1] Entrée ANA 33</td><td>315</td></tr>
<tr><td>9.5.1.2</td><td>Sortie ANA T31</td><td>Utiliser le réglage par défaut : [100] Fréquence sortie</td><td>691</td></tr>
<tr><td>9.4.3.1</td><td>Fonction relais</td><td>Utiliser le réglage par défaut : [9] Défaut</td><td>540</td></tr>
<tr><td>5.5.3.3</td><td>Référence maximale</td><td>Utiliser le réglage par défaut : 50</td><td>303</td></tr>
<tr><td>5.5.3.4</td><td>Référence minimale</td><td>Utiliser le réglage par défaut : 0</td><td>302</td></tr>
<tr><td>5.5.4.2</td><td>Temps d’accél. rampe 1</td><td>Régler la valeur en fonction de l’application réelle.</td><td>341</td></tr>
<tr><td>5.5.4.3</td><td>Temps de décél. rampe 1</td><td>Régler la valeur en fonction de l’application réelle.</td><td>342</td></tr>
</table>
</div>

### 5.4.5 Adaptation automatique au moteur (AMA)

- Grâce à l’exécution d’une AMA en mode VVC+, le variateur construit un modèle mathématique du moteur afin d’optimiser la compatibilité entre le variateur et le moteur et d’améliorer ainsi la performance de contrôle du moteur.

- Il est parfois impossible d’effectuer une version complète du test sur certains moteurs. Dans ce cas, sélectionner [2] Activer AMA réduite au paramètre P 4.2.1.3 Mode AMA.

- L’AMA se termine en 5 minutes. Pour de meilleurs résultats, exécuter la procédure suivante sur un moteur froid.

###### Procédure

1. Régler les données du moteur conformément à la plaque signalétique du moteur.

2. Si nécessaire, définir la longueur du câble moteur dans le paramètre P 4.2.1.4 Longueur câble moteur.

3. Définir [1] Activer AMA complète ou [2] Activer AMA réduite pour le paramètre P 4.2.1.3 Mode AMA. L’écran principal affiche _Démarrage de l’AMA_ .

4. Appuyer sur le bouton _Start_ . Le test s’effectue automatiquement, puis l’écran principal indique qu’il est terminé.

5. Une fois l’AMA terminée, appuyer sur n’importe quel bouton pour quitter et revenir au mode de fonctionnement normal.

![](_img/p0055-12.png){width=638px}

*Illustration 36: Indication d’état de l’AMA*

![](_img/p0055-13.png){width=652px}

## 5.5 Sélection d’application

### 5.5.1 Vue d’ensemble de la sélection d’application

La sélection d’application permet de configurer rapidement le variateur pour certains des réglages d’application les plus courants. La sélection d’application peut être définie par _Accès rapide_ ou directement à l’aide du P 5.4.1 Sélection d’application.

Toutes les valeurs de paramètre par défaut préconfigurées pour chaque sélection d’application s’appliquent à une configuration de commande spécifique. La sélection d’application s’applique uniquement lorsque le variateur est en mode distant.

<span id="page-56"></span>

**REMARQUE**

Lorsqu’une application est sélectionnée, les paramètres correspondants sont réglés automatiquement. Une configuration spécifique au client de tous les paramètres en fonction d’exigences spécifiques est possible.

**REMARQUE**

Avant de définir une sélection d’application, il est recommandé d’initialiser le variateur à l’aide du paramètre P 6.6.8 Mod. exploitation ou du reset à 2 doigts.

Les Variateurs de fréquence iC2-Micro disposent de 5 modes standard comportant des paramètres préconfigurés et sont réglés automatiquement. <u>Tableau 13 récapitule les divers modes et les applications correspondantes.</u>

**Tableau 13: Modes standards et application correspondante**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Mode de sélection d’application</strong></th><th><strong>Application correspondante</strong></th></tr>
<tr><td>Mode de commande de vitesse</td><td>Mode par défaut de la fonction de sélection d’application des Variateurs de fréquence iC2-Micro. Le mode est utilisé dans les applications de commande de vitesse types pour fonctionner à une vitesse stable, et le variateur de fréquence est commandé par une en-trée analogique comme signal de référence.</td></tr>
<tr><td>Mode de contrôle de process</td><td>Ce mode convient aux applications qui nécessitent une surveillance et une régulation, p, ex., de la température, de la pression et de la vitesse, qui doivent être maintenues à un ni-veau souhaité à l’aide du signal de retour du capteur.</td></tr>
<tr><td>Mode de commande de vitesses multiples</td><td>Le mode convient aux applications à 4 vitesses distinctes à l’aide de 2 entrées digitales. L’utilisation d’une entrée digitale supplémentaire permet d’utiliser 8 vitesses.</td></tr>
<tr><td>Mode de commande à 3 fils</td><td>Le mode convient aux applications de commande de vitesse types où le démarrage ou l’arrêt est commandé à l’aide de 2 boutons-poussoirs.</td></tr>
<tr><td>Mode de commande de couple</td><td>Convient aux applications de commande de couple qui nécessitent un contrôle moteur via le couple.</td></tr>
</table>
</div>

### 5.5.2 Configuration du mode de commande de vitesse

La section décrit la configuration de base du mode de commande de vitesse.

- Le mode de commande de vitesse est la sélection d’application par défaut du variateur iC2-Micro.

- Le réglage des paramètres par défaut et les connexions de commande permettent de démarrer rapidement le variateur commandé par E/S en boucle ouverte.

- Cette sélection d’application est couramment utilisée pour les pompes, les ventilateurs, les extrudeuses, les convoyeurs, etc.

<span id="page-57"></span>

![](_img/p0057-01.png){width=682px}

**Illustration 37: Connexions par défaut**

1. Régler P 5.4.1 Sélection d’application sur [20] Mode commande de vitesse.

Lorsque [20] Mode commande de vitesse est sélectionné, les paramètres suivants sont automatiquement réglés sur les valeurs indiquées dans le tableau.

**Tableau 14: Réglages par défaut**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>Mode de fonctionne-ment</td><td>5.4.2</td><td>Mod. exploitation.</td><td>[0] Boucle ouv. vit.</td><td>100</td></tr>
<tr><td>DI 1-T13</td><td>9.4.1.2</td><td>Entrée DIG T13</td><td>[8] Démarrage</td><td>510</td></tr>
<tr><td>DI 2-T14</td><td>9.4.1.3</td><td>Entrée DIG T14</td><td>[10] Inversion</td><td>511</td></tr>
<tr><td>DI/O-T15</td><td>9.4.1.4</td><td>Entrée DIG T15</td><td>[1] Reset</td><td>512</td></tr>
<tr><td>DI 3-T17</td><td>9.4.1.5</td><td>Entrée DIG T17</td><td>[14] Jogging</td><td>513</td></tr>
<tr><td>DI 4-T18</td><td>9.4.1.6</td><td>Entrée DIG T18</td><td>[0] Inactif</td><td>515</td></tr>
<tr><td rowspan="5">AI1-T33</td><td>9.5.2.1</td><td>Mode T33</td><td>[1] Mode tension</td><td>619</td></tr>
<tr><td>9.5.2.2</td><td>Ech.max.U/born.33</td><td>10 V</td><td>611</td></tr>
<tr><td>9.5.2.3</td><td>Ech.min.U/born.33</td><td>0.07 V (0,07 V)</td><td>610</td></tr>
<tr><td>9.5.2.6</td><td>Val.ret./réf.haut.born. 33</td><td>50</td><td>615</td></tr>
<tr><td>9.5.2.7</td><td>Val.ret./réf.bas.born. 33</td><td>0</td><td>614</td></tr>
</table>
</div>

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td rowspan="2">AO1-T42</td><td>9.5.1.1</td><td>Mode T31</td><td>[0] 0-20 mA</td><td>690</td></tr>
<tr><td>9.5.1.2</td><td>Sortie ANA T31</td><td>*[100] Fréquence de sortie</td><td>691</td></tr>
<tr><td>Relais</td><td>9.4.3.1</td><td>Fonction relais</td><td>[9] Défaut</td><td>540</td></tr>
<tr><td rowspan="4">Réf.externe</td><td>5.5.3.5</td><td>Fonction référence</td><td>[0] Somme</td><td>304</td></tr>
<tr><td>5.5.3.7</td><td>Source référence 1</td><td>[1] Entrée ANA 33</td><td>315</td></tr>
<tr><td>5.5.3.8</td><td>Source référence 2</td><td>[2] Entrée ANA 34</td><td>316</td></tr>
<tr><td>5.5.3.9</td><td>Source référence 3</td><td>[11] Référence bus lo-cale</td><td>317</td></tr>
<tr><td rowspan="2">Jogging</td><td>5.9.2</td><td>Réf. jogging</td><td>* 5,0</td><td>311</td></tr>
<tr><td>5.9.1</td><td>Tps rampe Jog.</td><td>* 3 s</td><td>380</td></tr>
<tr><td rowspan="2">Limites de réf.</td><td>5.5.3.3</td><td>Référence maximale</td><td>50. Si [1] Amérique Nord est sélectionné pour P 1.2.1 Réglages régionaux, la valeur par défaut est 60.</td><td>303</td></tr>
<tr><td>5.5.3.4</td><td>Référence minimale</td><td>0</td><td>302</td></tr>
</table>
</div>

### 5.5.3 Configuration du mode de contrôle de process

Le mode de contrôle de process convient aux applications qui nécessitent de surveiller et réguler un process pour obtenir le résultat souhaité. Avec le contrôle de process, le variateur de fréquence est largement utilisé pour assurer une maintenance de qualité, optimiser les performances, augmenter le rendement et réduire les coûts.

**REMARQUE**

Dans les configurations requises pour l’application et le système, s’assurer de régler les paramètres P 5.5.3.2 Unité référence/ retour, P 5.5.3.3 Référence maximale, P 5.5.3.4 Référence minimale, P 9.5.2.6 Val.ret./réf.haut.born.33 , P 9.5.2.7 Val.ret./ réf.bas.born. 33, P 9.5.3.6 Val.ret./réf.haut.born.34, et P 9.5.3.7 Val.ret./réf.bas.born.34 correctement. Régler ces paramètres en fonction des exigences de l’application.

<span id="page-59"></span>

![](_img/p0059-01.png){width=682px}

**Illustration 38: Connexions par défaut pour le contrôle de process**

1. Régler P 5.4.1 Sélection d’application sur [21] Mode de contrôle de process.

Lorsque [21] Mode de contrôle de process est sélectionné, les paramètres suivants sont automatiquement réglés sur les valeurs indiquées dans le tableau.

**Tableau 15: Réglages par défaut du mode de contrôle de process**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>Mode de fonctionne-ment</td><td>5.4.2</td><td>Mod. exploitation.</td><td>[3] Process boucle fer-mée</td><td>100</td></tr>
<tr><td>DI 1-T13</td><td>9.4.1.2</td><td>Entrée DIG T13</td><td>[8] Démarrage</td><td>510</td></tr>
<tr><td>DI 2-T14</td><td>9.4.1.3</td><td>Entrée DIG T14</td><td>[0] Inactif</td><td>511</td></tr>
<tr><td>DI/O-T15</td><td>9.4.1.4</td><td>Entrée DIG T15</td><td>[1] Reset</td><td>512</td></tr>
<tr><td>DI 3-T17</td><td>9.4.1.5</td><td>Entrée DIG T17</td><td>[14] Jogging</td><td>513</td></tr>
<tr><td>DI 4-T18</td><td>9.4.1.6</td><td>Entrée DIG T18</td><td>[0] Inactif</td><td>515</td></tr>
</table>
</div>

<span id="page-60"></span>

**Tableau 15: Réglages par défaut du mode de contrôle de process -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td rowspan="5">AI1-T33</td><td>9.5.2.1</td><td>Mode T33</td><td>[1] Mode tension</td><td>619</td></tr>
<tr><td>9.5.2.2</td><td>Ech.max.U/born.33</td><td>10 V</td><td>611</td></tr>
<tr><td>9.5.2.3</td><td>Ech.min.U/born.33</td><td>0.07 V</td><td>610</td></tr>
<tr><td>9.5.2.6</td><td>Val.ret./réf.haut.born. 33</td><td>50</td><td>615</td></tr>
<tr><td>9.5.2.7</td><td>Val.ret./réf.bas.born. 33</td><td>0</td><td>614</td></tr>
<tr><td rowspan="5">AI2-T34</td><td>9.5.3.1</td><td>Mode T34</td><td>[0] Mode courant</td><td>629</td></tr>
<tr><td>9.5.3.4</td><td>Ech.max.I/born.34</td><td>20.00 mA</td><td>623</td></tr>
<tr><td>9.5.3.5</td><td>Ech.min.I/born.34</td><td>4.00 mA</td><td>622</td></tr>
<tr><td>9.5.3.6</td><td>Val.ret./réf.haut.born. 34</td><td>50. Si [1] Amérique Nord est sélec-<br>tionné pour le P 1.2.1 Réglages régionaux, la valeur par défaut est 60.</td><td>625</td></tr>
<tr><td>9.5.3.7</td><td>Val.ret./réf.bas.born. 34</td><td>0</td><td>624</td></tr>
<tr><td rowspan="2">AO1-T42</td><td>9.5.1.1</td><td>Mode T31</td><td>[0] 0-20 mA</td><td>690</td></tr>
<tr><td>9.5.1.2</td><td>Sortie ANA T31</td><td>[100] Fréquence de sor-tie</td><td>691</td></tr>
<tr><td>Relais</td><td>9.4.3.1</td><td>Fonction relais</td><td>[9] Défaut</td><td>540</td></tr>
<tr><td rowspan="2">PID</td><td>5.12.4.1</td><td>Source retour 1</td><td>[2] Entrée ANA 34</td><td>720</td></tr>
<tr><td>5.12.5.7</td><td>Contrôle normal/inversé PID</td><td>[0] Normal</td><td>730</td></tr>
<tr><td rowspan="2">Jogging</td><td>5.9.2</td><td>Réf. jogging</td><td>5,0</td><td>311</td></tr>
<tr><td>5.9.1</td><td>Tps rampe Jog.</td><td>3 s</td><td>380</td></tr>
<tr><td rowspan="4">Réf.externe</td><td>5.5.3.5</td><td>Fonction référence</td><td>[0] Somme</td><td>304</td></tr>
<tr><td>5.5.3.7</td><td>Source référence 1</td><td>[1] Entrée ANA 33</td><td>315</td></tr>
<tr><td>5.5.3.8</td><td>Source référence 2</td><td>[0] Fonction</td><td>316</td></tr>
<tr><td>5.5.3.9</td><td>Source référence 3</td><td>[0] Fonction</td><td>317</td></tr>
</table>
</div>

### 5.5.4 Configuration du mode de commande de vitesses multiples

Le mode de commande de vitesses multiples permet d’utiliser 2 entrées digitales pour 4 vitesses différentes. L’utilisation d’une entrée digitale supplémentaire permet d’utiliser 8 vitesses.

<span id="page-61"></span>

![](_img/p0061-01.png){width=682px}

**Illustration 39: Connexions par défaut**

1. Régler P 5.4.1 Sélection d’application sur [22] Mode commande vit. multi..

Lorsque [22] Mode commande vit. multi. est sélectionné, les paramètres suivants sont automatiquement réglés sur les valeurs indiquées dans le tableau.

**Tableau 16: Réglages par défaut**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>Mod. exploitation</td><td>5.4.2</td><td>Mod. exploitation</td><td>[0] Boucle ouv. vit.</td><td>100</td></tr>
<tr><td>DI 1-T13</td><td>9.4.1.2</td><td>Entrée DIG T13</td><td>[8] Démarrage</td><td>510</td></tr>
<tr><td>DI 2-T14</td><td>9.4.1.3</td><td>Entrée DIG T14</td><td>[10] Inversion</td><td>511</td></tr>
<tr><td>DI/O-T15</td><td>9.4.1.4</td><td>Entrée DIG T15</td><td>[1] Reset</td><td>512</td></tr>
<tr><td>DI 3-T17</td><td>9.4.1.5</td><td>Entrée DIG T17</td><td>[16] Réf. prédéfinie bit 0</td><td>513</td></tr>
<tr><td>DI 4-T18</td><td>9.4.1.6</td><td>Entrée DIG T18</td><td>[17] Réf. prédéfinie bit 1</td><td>515</td></tr>
<tr><td rowspan="2">AO1-T42</td><td>9.5.1.1</td><td>Mode T31</td><td>[0] 0-20 mA</td><td>690</td></tr>
<tr><td>9.5.1.2</td><td>Sortie ANA T31</td><td>[100] Fréquence de sor-tie</td><td>691</td></tr>
<tr><td>Relais</td><td>9.4.3.1</td><td>Fonction relais</td><td>[9] Défaut</td><td>540</td></tr>
</table>
</div>

<span id="page-62"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td rowspan="3">Réf.externe</td><td>5.5.3.7</td><td>Source référence 1</td><td>[0] Pas de fonction</td><td>315</td></tr>
<tr><td>5.5.3.8</td><td>Source référence 2</td><td>[0] Pas de fonction</td><td>316</td></tr>
<tr><td>5.5.3.9</td><td>Source référence 3</td><td>[0] Pas de fonction</td><td>317</td></tr>
<tr><td>Réf. prédéfinie</td><td>5.5.3.10</td><td>Référence prédéfinie</td><td><strong>Remarque :</strong> Définir comme type de ta-bleau, Tableau 17.</td><td>310</td></tr>
<tr><td rowspan="2">Jogging</td><td>5.9.2</td><td>Réf. jogging</td><td>5,0</td><td>311</td></tr>
<tr><td>5.9.1</td><td>Tps rampe Jog.</td><td>3 s</td><td>380</td></tr>
<tr><td rowspan="2">Limites de réf.</td><td>5.5.3.3</td><td>Référence maximale</td><td>50. Si [1] Amérique Nord est sélec-<br>tionné pour le P 1.2.1 Réglages régionaux, la valeur par défaut est 60.</td><td>303</td></tr>
<tr><td>5.5.3.4</td><td>Référence minimale</td><td>0</td><td>302</td></tr>
</table>
</div>

**Tableau 17: Réglage du paramètre** P 5.5.3.10 Référence prédéfinie **(type tableau)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Référence</strong></th><th><strong>DI4 (borne 18)</strong></th><th><strong>DI3 (borne 17)</strong></th></tr>
<tr><td>[17] Réf. prédéfinie bit [1]</td><td>[16] Réf. prédéfinie bit [0]</td></tr>
<tr><td>Référence prédéfinie 0</td><td>0</td><td>0</td></tr>
<tr><td>Référence prédéfinie 1</td><td>0</td><td>1</td></tr>
<tr><td>Référence prédéfinie 2</td><td>1</td><td>0</td></tr>
<tr><td>Référence prédéfinie 3</td><td>1</td><td>1</td></tr>
</table>
</div>

### 5.5.5 Configuration du mode de commande câblé

Le mode de commande à 3 fils du variateur permet d’imiter le circuit de commande du contacteur commun pour commander le moteur. Pour ce faire, utiliser deux boutons-poussoirs pour commander le démarrage et l’arrêt du moteur. L’inversion est commandée par une entrée digitale.

<span id="page-63"></span>

![](_img/p0063-01.png){width=682px}

**Illustration 40: Connexions par défaut**

1. Régler P 5.4.1 Sélection d’application sur [23] Mode commande à 3 fils.

Lorsque [23] Mode commande à 3 fils est sélectionné, les paramètres suivants sont automatiquement réglés sur les valeurs indiquées dans le tableau.

**Tableau 18: Réglages par défaut**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>Mod. exploitation</td><td>5.4.2</td><td>Mod. exploitation</td><td>[0] Boucle ouv. vit.</td><td>100</td></tr>
<tr><td>DI 1-T13</td><td>9.4.1.2</td><td>Entrée DIG T13</td><td>[9] Démarrage par im-pulsion</td><td>510</td></tr>
<tr><td>DI 2-T14</td><td>9.4.1.3</td><td>Entrée DIG T14</td><td>[10] Inversion</td><td>511</td></tr>
<tr><td>DI/O-T15</td><td>9.4.1.4</td><td>Entrée DIG T15</td><td>[1] Reset</td><td>512</td></tr>
<tr><td>DI 3-T17</td><td>9.4.1.5</td><td>Entrée DIG T17</td><td>[14] Jogging</td><td>513</td></tr>
<tr><td>DI 4-T18</td><td>9.4.1.6</td><td>Entrée DIG T18</td><td>[6] Arrêt NF</td><td>515</td></tr>
<tr><td rowspan="5">AI1-T33</td><td>9.5.2.1</td><td>Mode T33</td><td>[1] Mode tension</td><td>619</td></tr>
<tr><td>9.5.2.2</td><td>Ech.max.U/born.33</td><td>10 V</td><td>611</td></tr>
<tr><td>9.5.2.3</td><td>Ech.min.U/born.33</td><td>0,07 V</td><td>610</td></tr>
<tr><td>9.5.2.6</td><td>Val.ret./réf.haut.born. 33</td><td>50</td><td>615</td></tr>
<tr><td>9.5.2.7</td><td>Val.ret./réf.bas.born. 33</td><td>0</td><td>614</td></tr>
</table>
</div>

<span id="page-64"></span>

|**Catégorie**|**Indice de**|**paramètre**|**Nom du paramètre**|**Réglage par défaut**|**Numéro de paramètre**|
|---|---|---|---|---|---|
|AO1-T42|9.5.1.1||Mode T31|[0] 0-20 mA|690|
||9.5.1.2||Sortie ANA T31|[100] Fréquence de sor-<br>tie|691|
|Relais|9.4.3.1||Fonction relais|[9] Défaut|540|
|Réf.externe|5.5.3.5||Fonction référence|[0] Somme|304|
||5.5.3.7||Source référence 1|[1] Entrée ANA 33|315|
||5.5.3.8||Source référence 2|[0] Pas de fonction|316|
||5.5.3.9||Source référence 3|[0] Pas de fonction|317|
|Jogging|5.9.2||Réf. jogging|5,0|311|
||5.9.1||Tps rampe Jog.|3 s|380|
|Limites de réf.|5.5.3.3||Référence maximale|50. Si[1] Amérique<br>Nordest sélec-<br>tionné pour leP 1.2.1<br>Réglages régionaux, la<br>valeur par défaut est<br>60.|303|
||5.5.3.4||Référence minimale|0|302|
|D11<br>|Démarrer front montant||Ordre ignoré|Démarrer front<br>montant<br>03.10||
|Démarrage||||Arrêter front<br>0bk1||
|D14||||<br>descendant<br>e3||
|Arrêt||Sens arrière|Sens|arrière||
|DI2||||||
|Sens arrière||||||
|Fr-out max.||||||
|Sortie en<br>||||||
|0 Hz<br>-Fr-out max.<br>fréquence||||||

**Illustration 41: Exemple**

### 5.5.6 Configuration du mode de commande de couple

En mode de commande de couple, les réglages des paramètres préconfigurés nécessitent de commander le moteur via le couple. Le couple moteur suit une référence de couple donnée par une entrée analogique au variateur de fréquence. L’entrée analogique 1 est utilisée comme référence de couple ; l’entrée analogique 2 est utilisée comme source de limite de vitesse maximale pour la commande de couple.

###### À noter :

- Le mode de commande de couple est uniquement pris en charge en mode VVC+, et seulement pour la commande [0] Moteur à induction asynchrone, IM sélectionnée au P 4.2.1.1 Type de moteur.

- La valeur de référence de couple pour P 5.5.3.3 Référence maximale est calculée automatiquement sur la base des données du moteur saisies conformément à la plaque signalétique du moteur.

- S’assurer que le P 9.5.2.6 Val.ret./réf.haut.born.33  est défini en fonction des exigences de l’application. Généralement, la valeur du P 9.5.2.6 Val.ret./réf.haut.born.33  est égale à la valeur du P 5.5.3.3 Référence maximale.

<span id="page-65"></span>

- Si le fonctionnement ne nécessite pas de vitesse limite en commande de couple, régler le P 5.10.3 Com.couple mode limite vit. sur [0] Pas de fonction.

![](_img/p0065-02.png){width=682px}

**Illustration 42: Connexions par défaut**

1. Régler le P 5.4.1 Sélection d’application sur [24] Mode commande de couple.

Lorsque [24] Mode commande de couple est sélectionné, les paramètres suivants sont automatiquement réglés sur les valeurs indiquées dans le tableau.

**Tableau 19: Réglages par défaut**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>Mod. exploitation</td><td>5.4.2</td><td>Mod. exploitation</td><td>[4] Boucl. ouverte couple</td><td>100</td></tr>
<tr><td>DI 1-T13</td><td>9.4.1.2</td><td>Entrée DIG T13</td><td>[8] Démarrage</td><td>510</td></tr>
<tr><td>DI 2-T14</td><td>9.4.1.3</td><td>Entrée DIG T14</td><td>[0] Inactif</td><td>511</td></tr>
<tr><td>DI/O-T15</td><td>9.4.1.4</td><td>Entrée DIG T15</td><td>[1] Reset</td><td>512</td></tr>
<tr><td>DI 3-T17</td><td>9.4.1.5</td><td>Entrée DIG T17</td><td>[14] Jogging</td><td>513</td></tr>
<tr><td>DI 4-T18</td><td>9.4.1.6</td><td>Entrée DIG T18</td><td>[0] Inactif</td><td>515</td></tr>
</table>
</div>

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Catégorie</strong></th><th><strong>Indice de paramètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td rowspan="5">AI1-T33</td><td>9.5.2.1</td><td>Mode T33</td><td>[1] Mode tension</td><td>619</td></tr>
<tr><td>9.5.2.2</td><td>Ech.max.U/born.33</td><td>10V</td><td>611</td></tr>
<tr><td>9.5.2.3</td><td>Ech.min.U/born.33</td><td>0.07V</td><td>610</td></tr>
<tr><td>9.5.2.6</td><td>Val.ret./réf.haut.born. 33</td><td>La valeur doit être ré-glée manuellement en fonction des exigences de l’application.</td><td>615</td></tr>
<tr><td>9.5.2.7</td><td>Val.ret./réf.bas.born. 33</td><td>0</td><td>614</td></tr>
<tr><td rowspan="5">AI2-T34</td><td>9.5.3.1</td><td>Mode T34</td><td>[0] Mode courant</td><td>629</td></tr>
<tr><td>9.5.3.4</td><td>Ech.max.I/born.34</td><td>20,00 mA</td><td>623</td></tr>
<tr><td>9.5.3.5</td><td>Ech.min.I/born.34</td><td>4,00 mA</td><td>622</td></tr>
<tr><td>9.5.3.6</td><td>Val.ret./réf.haut.born. 34</td><td>50. Si [1] Amérique Nord est sélec-<br>tionné pour le P 1.2.1 Réglages régionaux, la valeur par défaut est 60.</td><td>625</td></tr>
<tr><td>9.5.3.7</td><td>Val.ret./réf.bas.born. 34</td><td>0</td><td>624</td></tr>
<tr><td rowspan="2">AO1-T42</td><td>9.5.1.1</td><td>Mode T31</td><td>[0] 0-20 mA</td><td>690</td></tr>
<tr><td>9.5.1.2</td><td>Sortie ANA T31</td><td>[100] Fréquence de sor-tie</td><td>691</td></tr>
<tr><td>Relais</td><td>9.4.3.1</td><td>Fonction relais</td><td>[9] Défaut</td><td>540</td></tr>
<tr><td rowspan="4">Réf.externe</td><td>5.5.3.5</td><td>Fonction référence</td><td>[0] Somme</td><td>304</td></tr>
<tr><td>5.5.3.7</td><td>Source référence 1</td><td>[1] Entrée ANA 33</td><td>315</td></tr>
<tr><td>5.5.3.8</td><td>Source référence 2</td><td>[0] Pas de fonction</td><td>316</td></tr>
<tr><td>5.5.3.9</td><td>Source référence 3</td><td>[11] Pas de fonction</td><td>317</td></tr>
<tr><td>Vitesse limite</td><td>5.10.3</td><td>Com.couple mode limite vit.</td><td>[0] Pas de fonction</td><td>421</td></tr>
<tr><td rowspan="2">Jogging</td><td>5.9.2</td><td>Réf. jogging</td><td>5,0 Hz</td><td>311</td></tr>
<tr><td>5.9.1</td><td>Tps rampe Jog.</td><td>3 s</td><td>380</td></tr>
<tr><td rowspan="2">Limites de réf.</td><td>5.5.3.3</td><td>Référence maximale</td><td>La valeur est calculée automatiquement en fonction des données du moteur.</td><td>303</td></tr>
<tr><td>5.5.3.4</td><td>Référence minimale</td><td>0</td><td>302</td></tr>
</table>
</div>

<span id="page-67"></span>

## 5.6 Utilisation des références

### 5.6.1 Référence locale/distante

##### Référence locale

La référence locale est active lorsque le variateur fonctionne, et est réglée par les boutons _Haut_ et _Bas_ du panneau de commande.

##### Référence distante

Le système d’utilisation des références permettant de calculer la référence distante est illustré à la <u>Illustration 43.</u>

![](_img/p0067-07.png){width=682px}

**Illustration 43: Référence distante**

<span id="page-68"></span>

La référence distante est calculée à chaque intervalle de balayage et comporte initialement deux types d’entrée de référence :

- X (référence externe) : Somme (voir P 5.5.3.5 Ech.min.I/born.34) de quatre références maximum sélectionnées en externe, comprenant toute combinaison (déterminée par le réglage des paramètres P 5.5.3.7 Source référence 1, P 5.5.3.8 Source référence 2 et _P 5.5.3.9 Source référence 3_ ) d’une référence prédéfinie fixe (P 5.5.3.10 Référence prédéfinie), de références analogiques variables, de références d’impulsions digitales variables et de références de bus de terrain variables dans toute unité que le variateur surveille ([Hz], [tr/min], [Nm], etc.).

- Y (référence relative) : Somme d’une référence prédéfinie fixe (P 5.5.3.11 Réf. prédéf. relative et d’une référence analogique variable (P 5.5.3.12 Source réf. mise à éch. relative) en [%].

Les deux types d’entrée de référence sont associés dans le calcul suivant :

Référence distante = X + X * Y/100 %

Si la référence relative n’est pas utilisée, régler P 5.5.3.12 Source réf. mise à éch. relative sur [0] Pas de fonction et P 5.5.3.11 Réf. prédéf. relative sur 0 %. Les fonctions de rattrapage/ralentissement et de référence gelée peuvent toutes deux être activées par les entrées digitales sur le variateur.

### 5.6.2 Limites de référence

La plage de référence, la référence minimale et la référence maximale déterminent la plage autorisée de la somme de toutes les références. Cette dernière est verrouillée si nécessaire. La relation entre la référence résultante (après verrouillage) et la somme de toutes les références est représentée sur la <u>Illustration 44</u> et la <u>Illustration 45.</u>

Plage de référence = minimale à maximale

![](_img/p0068-10.png){width=332px}

**Illustration 44: La plage de référence est réglée sur 0**

![](_img/p0068-12.png){width=682px}

**Illustration 45: La plage de référence est réglée sur 1**

<span id="page-69"></span>

La référence minimale ne peut pas être réglée sur une valeur inférieure à 0, sauf si le mode de configuration est réglé sur Process. Dans ce cas, les relations entre la référence résultante (après verrouillage) et la somme de toutes les références sont telles que présentées sur la <u>Illustration 46.</u>

![](_img/p0069-02.png){width=682px}

**Illustration 46: Somme de toutes les références lorsque Mode Config. est réglé sur Process**

### 5.6.3 Mise à l’échelle des références prédéfinies et des références de bus

Les références prédéfinies sont mises à l’échelle selon les règles suivantes :

- Lorsque P 5.5.3.1 Plage de référence est réglé sur [0] Min-Max, la référence 0 % est égale à 0 [unité] où une unité peut être toute unité (à savoir tr/min, m/s, bar, etc.), et la référence 100 % est égale au maximum (valeur absolue de P 5.5.3.3 Référence maximale, valeur absolue de P 5.5.3.4 Référence minimale).

- Lorsque P 5.5.3.3 Plage de référence est réglé sur [1] -Max-+Max, la référence 0 % est égale à 0 [unité] et la référence 100 % est égale à la référence maximale.

Les références de bus sont mises à l’échelle selon les règles suivantes :

- Lorsque P 5.5.3.1 Plage de référence est réglé sur [0] Min-Max, la référence 0 % est égale à la référence minimale et la référence 100 % est égale à la référence maximale.

- Lorsque P 5.5.3.1 Plage de référence est réglé sur [1] -Max-+Max, la référence -100 % est égale à la référence -maximale et la référence 100 % est égale à la référence maximale.

### 5.6.4 Mise à l’échelle des références analogiques et d’impulsions, et du signal de retour

Les références et le signal de retour sont mis à l’échelle à partir des entrées analogiques et d’impulsions de la même façon. La seule différence est que les références au-dessus ou en dessous des valeurs limites minimum et maximum spécifiées (P1 et P2 sur la <u>Illustration 47) sont verrouillées, contrairement aux signaux de retour au-dessus ou en dessous de ces limites.</u>

<span id="page-70"></span>

![](_img/p0070-01.png){width=682px}

![](_img/p0070-02.png){width=247px}

*Illustration 47: Valeurs limites minimum et maximum*

Les valeurs limites P1 et P2 sont définies dans le Tableau 20 en fonction de l’entrée utilisée.

**Tableau 20: Valeurs limites P1 et P2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Entrée</strong></th><th><strong>Mode tension AI 33</strong></th><th><strong>Mode tension AI 34</strong></th><th><strong>Mode courant AI 34</strong></th><th><strong>Entrée impulsions 18</strong></th></tr>
<tr><td colspan="5">P1 = (valeur d’entrée minimale, valeur de référence minimale)</td></tr>
<tr><td>Valeur de référence mini-male</td><td>P 9.5.2.7 Val.ret./réf.bas.born. 33</td><td>P 9.5.3.7 Val.ret./réf.bas.born. 34</td><td>P 9.5.3.7 Val.ret./réf.bas.born. 34</td><td>P 9.4.4.4 Val.ret./réf.bas.born. 18</td></tr>
<tr><td>Valeur d’entrée minimale</td><td>P 9.5.2.3 Ech.min.U/born.33</td><td>P 9.5.3.3 Ech.min.U/born.34</td><td>P 9.5.3.5 Ech.min.I/born.34</td><td>P 9.4.4.2 F.bas born.18</td></tr>
<tr><td colspan="5">P2 = (valeur d’entrée maximale, valeur de référence maximale)</td></tr>
<tr><td>Valeur de référence maxi-male</td><td>P 9.5.2.6 Val.ret./réf.haut.born. 33</td><td>P 9.5.3.6 Val.ret./réf.haut.born. 34</td><td>P 9.5.3.6 Val.ret./réf.haut.born. 34</td><td>P 9.4.4.3 Val.ret./réf.haut.born. 18</td></tr>
<tr><td>Valeur d’entrée maximale</td><td>P 9.5.2.2 Ech.max.U/born.33</td><td>P 9.5.3.2 Ech.max.U/born.34</td><td>P 9.5.3.4 Ech.max.I/born.34</td><td>P 9.4.4.1 F.haut. born.18</td></tr>
</table>
</div>

### 5.6.5 Zone morte autour de zéro

Parfois, la référence (dans de rares cas, le signal de retour aussi) doit présenter une zone morte autour de zéro pour assurer l’arrêt de la machine lorsque la référence est proche de zéro.

Pour activer la zone morte et en définir la largeur, procéder comme suit :

- Régler la valeur de la référence minimale (voir le Tableau 20 pour les paramètres concernés) ou de la référence maximale sur 0. En d’autres termes, P1 ou P2 doit se trouver sur l’axe X dans la Illustration 48.

- S’assurer que les deux points définissant le graphique de mise à l’échelle se trouvent dans le même quadrant.

- P1 ou P2 définit les dimensions de la zone morte comme illustré à la Illustration 48.

<span id="page-71"></span>

![](_img/p0071-01.png){width=682px}

*Illustration 48: Dimensions de la zone morte*

*Illustration 49: Verrouillage de l’entrée de référence avec des limites comprises entre Min et Max*

<span id="page-72"></span>

Cas 2 : référence positive avec zone morte, entrée digitale pour déclencher inversion, partie II

La <u>Illustration 50</u> indique comment l’entrée de référence, dont les limites ne sont pas comprises entre -Max et +Max, est verrouillée par rapport aux limites d’entrée haute et basse avant l’ajout à la consigne externe, ainsi que comment la consigne externe est verrouillée sur -Max à +Max par l’algorithme de référence.

![](_img/p0072-03.png){width=682px}

**Illustration 50: Verrouillage de l’entrée de référence avec des limites en dehors de -Max à +Max**

<span id="page-73"></span>
