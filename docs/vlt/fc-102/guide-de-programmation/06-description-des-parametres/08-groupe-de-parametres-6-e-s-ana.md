# 6.8 Groupe de paramètres 6- E/S ana.

## 6.8.1 6-0* Mode E/S ana.

Les entrées analogiques peuvent être attribuées à la tension (0 à 10 V) ou à l’entrée de courant (0/4 à 20 mA).

**REMARQUE**

Les thermistances peuvent être raccordées à une entrée analogique ou digitale.

#### 6-00 Temporisation/60

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 1 à 99 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la temporisation zéro signal en s. La temporisation zéro signal est active pour les entrées analogiques, c’est-à-dire la borne 53 ou 54, utilisées en référence ou en retour. Si la valeur du signal de référence associée à l’entrée de courant sélectionnée passe en dessous de 50 % de la valeur définie aux :

- Paramètre 6-10 Ech.min.U/born.53

- Paramètre 6-12 Ech.min.I/born.53

- Paramètre 6-20 Ech.min.U/born.54

- Paramètre 6-22 Ech.min.I/born.54

pendant une durée supérieure à celle définie au paramètre 6-00 Temporisation/60, la fonction sélectionnée au paramètre 6-01 Fonction/ Tempo60 est activée.

#### 6-01 Fonction/Tempo60

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-195"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de temporisation. Si le signal d’entrée sur les bornes 53 ou 54 est inférieur à 50 % de la valeur des :

- Paramètre 6-10 Ech.min.U/born.53

- Paramètre 6-12 Ech.min.I/born.53

- Paramètre 6-20 Ech.min.U/born.54

- Paramètre 6-22 Ech.min.I/born.54

pendant une durée définie au paramètre 6-00 Temporisation/60, la fonction définie au paramètre 6-01 Fonction/Tempo60 est activée. Si plusieurs temporisations se produisent simultanément, le variateur établit l’ordre suivant entre les fonctions de temporisation :

- Paramètre 6-01 Fonction/Tempo60

- Paramètre 8-04 Contrôle Fonct.dépas.tps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Gel sortie</td><td>Gel à la valeur actuelle.</td></tr>
<tr><td>[2]</td><td>Arrêt</td><td>Passage à l’arrêt.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Passage à la vitesse de jogging.</td></tr>
<tr><td>[4]</td><td>Vitesse max.</td><td>Passage à la vitesse maximale.</td></tr>
<tr><td>[5]</td><td>Arrêt et alarme</td><td>Passage à l’arrêt suivi d’une alarme.</td></tr>
<tr><td>[30]</td><td>Warning only</td><td></td></tr>
</table>
</div>

#### 6-02 Fonction/tempo60 mode incendie

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de temporisation quand le mode incendie est actif. La fonction définie dans ce paramètre est activée si le signal d’entrée sur les entrées analogiques est inférieur à 50 % de la valeur basse pendant une durée définie au paramètre 6-00 Temporisation/60.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Gel sortie</td><td>Gel à la valeur actuelle.</td></tr>
<tr><td>[2]</td><td>Arrêt</td><td>Passage à l’arrêt.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Passage à la vitesse de jogging.</td></tr>
<tr><td>[4]</td><td>Vitesse max.</td><td>Passage à la vitesse maximale.</td></tr>
</table>
</div>

## 6.8.2 6-1* Entrée ANA 1

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 1 (borne 53).

<span id="page-196"></span>

![](../_img/p0196-01.png){width=682px}

*Illustration 53: Entrée ANA 1*

#### 6-10 Ech.min.U/born.53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,07 V</td><td>Type de paramètre :</td><td>Plage, 0 à par. 6-11 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle doit correspondre à la valeur de référence minimale définie au paramètre 6-14 Val.ret./Réf.bas.born.53 .

#### 6-11 Ech.max.U/born.53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, par. 6-10 V à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique doit correspondre à la valeur de retour de référence haute définie au paramètre 6-15 Val.ret./Réf.haut.born.53.

#### 6-12 Ech.min.I/born.53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>4 mA</td><td>Type de paramètre :</td><td>Plage, 0-par. 6-13 mA</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-5</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de courant faible. Ce signal de référence doit correspondre à la valeur de référence minimale définie au paramètre 3-02 Référence minimale. Régler la valeur au-dessus de 2 mA pour activer la fonction de temporisation zéro signal au paramètre 6-01 Fonction/tempo60.

#### 6-13 Ech.max.I/born.53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>20 mA</td><td>Type de paramètre :</td><td>Plage, par. 6-12 mA à 20 mA</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-5</td></tr>
</table>
</div>

<span id="page-197"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de courant haut correspondant à la valeur de référence/signal de retour haut définie au paramètre 6-15 Val.ret./ Réf.haut.born.53 .

#### 6-14 Val.ret./Réf.bas.born.53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur de basse tension/courant faible définie au paramètre 6-10 Ech.min.U/born.53 et au paramètre 6-12 Ech.min.I/born.53.

#### 6-15 Val.ret./Réf.haut.born.53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur de retour de référence maximale définie au paramètre 6-11 Ech.max.U/born.53 et au paramètre 6-13 Ech.max.I/born.53.

#### 6-16 Const.tps.fil.born.53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Cette constante est une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre qui permet de supprimer le bruit électrique sur la borne 53. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

#### 6-17 Zéro signal borne 53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-198"></span>

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (si elles sont utilisées pour alimenter un système de gestion des bâtiments avec des données et ne font pas partie de fonctions de commande liées au variateur).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

## 6.8.3 6-2* Entrée ANA 2

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 2 (borne 54).

#### 6-20 Ech.min.U/born.54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,07 V</td><td>Type de paramètre :</td><td>Plage, 0 à par. 6-21 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension basse. La valeur de mise à l’échelle de l’entrée analogique doit correspondre à la valeur de la référence minimale définie au paramètre 3-02 Référence minimale.

#### 6-21 Ech.max.U/born.54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, par. 6-20 V à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique doit correspondre à la valeur de retour de référence haute définie au paramètre 6-25 Val.ret./Réf.haut.born.54.

#### 6-22 Ech.min.I/born.54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>4 mA</td><td>Type de paramètre :</td><td>Plage, 0 à par. 6-23 mA</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-5</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de courant faible. Ce signal de référence doit correspondre à la valeur de référence minimale définie au paramètre 3-02 Référence minimale. Saisir la valeur au-dessus de 2 mA pour activer la fonction de temporisation zéro signal au paramètre 6-01 Fonction/ tempo60.

#### 6-23 Ech.max.I/born.54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>20 mA</td><td>Type de paramètre :</td><td>Plage, par. 6-22 mA à 20 mA</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-5</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-199"></span>

Saisir la valeur de courant haut correspondant à la valeur de retour de référence haute définie au paramètre 6-25 Val.ret./ Réf.haut.born.54.

#### 6-24 Val.ret./Réf.bas.born.54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur du signal de retour de la référence minimale définie au paramètre 3-02 Référence minimale.

#### 6-25 Val.ret./Réf.haut.born.54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur du signal de retour de la référence maximale définie au paramètre 3-03 Réf. max.

#### 6-26 Const.tps.fil.born.54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Cette constante est une constante de tps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne 54. Une valeur élevée améliore l’atténuation mais accroît aussi le retard via le filtre.

#### 6-27 Zéro signal borne 54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (si elles sont utilisées pour alimenter un système de gestion des bâtiments avec des données et ne font pas partie de fonctions de commande liées au variateur).

<span id="page-200"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

## 6.8.4 6-3* Analog Input 3 General Purpose I/O MCB 101

Utiliser les paramètres de ce groupe de paramètres pour configurer la mise à l’échelle et les limites de l’entrée analogique 3 (X30/11) dans le VLT® General Purpose I/O MCB 101.

#### 6-30 Ech.min.U/born. X30/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,07 V</td><td>Type de paramètre :</td><td>Plage, 0 à par. 6-31 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la valeur de mise à l’échelle de l’entrée analogique pour qu’elle corresponde à la valeur de retour de référence basse (définie au paramètre 6-34 Val.ret./Réf.bas.born.X30/11).

#### 6-31 Ech.max.U/born. X30/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, par. 6-30 V à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la valeur de mise à l’échelle de l’entrée analogique pour qu’elle corresponde à la valeur de retour de référence haute (définie au paramètre 6-35 Val.ret./Réf.haut.born.X30/11).

#### 6-34 Val. ret./Réf.bas.born.X30/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension (définie au paramètre 6-30 Ech.min.U/born. X30/11).

#### 6-35 Val. ret./Réf.haut.born.X30/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définit la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension (définie au paramètre 6-31 Ech.max.U/born. X30/11.

<span id="page-201"></span>

#### 6-36 Constante tps filtre borne X30/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X30/11. Une valeur élevée améliore l’atténuation mais accroît aussi le retard via le filtre.

#### 6-37 Zéro sign. born X30/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (lorsqu’une sortie analogique ne remplit aucune fonction de commande, mais alimente un appareil de stockage de données).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

## 6.8.5 6-4* Entrée ANA X30/12

Utiliser les paramètres de ce groupe pour configurer la mise à l’échelle et les limites de l’entrée analogique 4 (X30/12) dans le VLT® General Purpose I/O MCB 101.

#### 6-40 Ech.min.U/born. X30/12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,07 V</td><td>Type de paramètre :</td><td>Plage, 0 à par. 6-41 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur du signal de retour de la référence basse définie au paramètre 6-44 Val. ret./Réf.bas.born.X30/12.

#### 6-41 Ech.max.U/born. X30/12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, par. 6-40 V à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-202"></span>

Règle la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur du signal de retour de la référence haute définie au paramètre 6-45 Val. ret./Réf.haut.born.X30/12 .

#### 6-44 Val. ret./Réf.bas.born.X30/12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la valeur de mise à l’échelle de la sortie analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 6-40 Ech.min.U/born. X30/12.

#### 6-45 Val. ret./Réf.haut.born.X30/12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définit la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie au paramètre 6-41 Ech.max.U/born. X30/12.

#### 6-46 Constante tps filtre borne X30/12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X30/12. Une valeur élevée améliore l’atténuation mais accroît aussi le retard via le filtre.

#### 6-47 Zéro sign. born X30/12

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (lorsqu’une sortie analogique ne remplit aucune fonction de commande, mais alimente un appareil de stockage de données).

<span id="page-203"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

## 6.8.6 6-5* Sortie ANA 1

Paramètres de configuration de la mise à l’échelle et des limites de la sortie analogique 1 (borne 43). Les sorties analogiques sont des sorties de courant de 0/4-20 mA. La borne commune (borne 39) correspond à la même borne et au même potentiel électrique que la connexion commune digitale et commune analogique. La résolution sur la sortie analogique est de 12 bits.

#### 6-50 S.born.42

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Les valeurs de réglage de la référence minimale se trouvent dans le paramètre 3-02 Référence minimale en boucle ouverte et dans le paramètre 20-13 Réf./retour minimum en boucle fermée. Les valeurs de référence maximale pour la boucle ouverte se trouvent dans le paramètre 3-03 Réf. max. et pour la boucle fermée, dans le paramètre 20-12 Maximum Reference/Feedb.

Sélectionner la fonction de la borne 42 comme sortie de courant analogique. En fonction de la sélection, la sortie est comprise entre 0 et 20 mA ou 4 et 20 mA. La valeur du courant peut être consultée sur le LCP au paramètre 16-65 Sortie ANA 42 [ma].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>Absence de signal sur la sortie analogique.</td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[87]</td><td>Capteur de pression 1 (4–20 mA)</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[89]</td><td>Capteur de pression 2 (4–20 mA)</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[94]</td><td>Capteur de pression 3 (4–20 mA)</td><td></td></tr>
<tr><td>[100]</td><td>Fréquence de sortie</td><td>0 Hz = 0 mA ; 100 Hz = 20 mA.</td></tr>
<tr><td>[101]</td><td>Référence</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 0 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 0 mA ; 0 % = 10 mA ; +100 % = 20 mA.</td></tr>
<tr><td>[102]</td><td>Retour</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum,<br>(0-20 mA).</td></tr>
</table>
</div>

<span id="page-204"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[103]</td><td>Courant moteur 0-IMAX</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant max. de l’onduleur (160 % du courant nominal) est égal à 20 mA. <strong>Exemple :</strong> courant nominal de l’onduleur (11 kW) = 24 A. 160 % = 38,4 A. Courant nominal du moteur = 22 A. Affichage 11,46 mA. Lorsque le courant nominal du moteur est égal à 20 mA, le réglage de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
<tr><td>[104]</td><td>Couple 0-Tlim</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[105]</td><td>Couple 0-Tnom</td><td>Le couple dépend du réglage du couple moteur.</td></tr>
<tr><td>[106]</td><td>Puissance (0–Pnom)</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
<tr><td>[107]</td><td>Vitesse</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
<tr><td>[121]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[122]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[130]</td><td>Frq.sortie max4-20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
<tr><td>[131]</td><td>Référence 4-20 mA</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 4 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 4 mA ; 0 % = 12 mA ; +100 % = 20 mA.</td></tr>
<tr><td>[132]</td><td>Retour 4-20 mA</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum</td></tr>
<tr><td>[133]</td><td>Courant mot. 4-20 mA</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à 16 mA. Exemple : Courant normal de l’onduleur (11 kW) = 24 A. 160 % = 38,4 A. Courant normal du moteur = 22 A. Affichage 13,17 mA.<br>Si le courant nominal du moteur est égal à 20 mA, le réglage de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
<tr><td>[134]</td><td>Lim% couple 4-20mA</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[135]</td><td>Nom% couple4-20mA</td><td>Le réglage du couple dépend de celui du couple moteur.</td></tr>
<tr><td>[136]</td><td>Puissance 4-20 mA</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
</table>
</div>

<span id="page-205"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[137]</td><td>Vit. 4-20 mA</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[139]</td><td>Ctrl bus</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
<tr><td>[140]</td><td>Ctrl bus 4-20 mA</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
<tr><td>[141]</td><td>Tempo. ctrl bus</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[142]</td><td>Tempo. ctrl bus 4-20</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[143]</td><td>BCL CL 1 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[144]</td><td>BCL CL 2 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[145]</td><td>BCL CL 3 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
<tr><td>[187]</td><td>Capteur de pression 4 (4-20 mA)</td><td></td></tr>
<tr><td>[210]</td><td>Sensorless signal</td><td></td></tr>
</table>
</div>

#### 6-51 Echelle min s.born.42

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mise à l’échelle de la valeur minimale de sortie (0 ou 4 mA) du signal analogique à la borne 42. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière de la variable sélectionnée dans le paramètre 6-50 S.born.42.

#### 6-52 Echelle max s.born.42

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne 42. Régler la valeur à la valeur maximale pour le signal du courant de sortie. La sortie peut être mise à l’échelle pour donner un courant inférieur à 20 mA à l’échelle totale ; ou égal à 20 mA pour une sortie inférieure à 100 % de la valeur de signal maximale. Si 20 mA est le courant de sortie requis pour une valeur

<span id="page-206"></span>

comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 20 mA. Si un courant compris entre 4 et 20 mA est requis comme sortie maximale (100 %), la valeur du pourcentage est calculée de la façon suivante : 20 mA/courant maximal souhaité x 100 %

![](../_img/p0206-02.png){width=682px}

![](../_img/p0206-03.png){width=196px}

*Illustration 54: Échelle maximale de sortie*

**Exemple 1**

Valeur de variable = fréquence de sortie, plage = 0 à 100 Hz. Plage requise pour la sortie = 50 à 100 Hz. Signal de sortie de 0 mA ou 4 mA requis à 0 Hz (0 % de la plage). Régler le paramètre 6-51 Echelle min s.born.42 sur 0 %. Signal de sortie de 20 mA requis à 50 Hz (50 % de la plage). Régler 6-52 Echelle max s.born.42 sur 50 %.

![](../_img/p0206-06.png){width=682px}

*Illustration 55: Exemple 1, Echelle max s.born.52*

**Exemple 2**

Variable = signal de retour, plage = -200 % à +200 %. Plage requise pour la sortie = 0 à 100 %. Signal de sortie de 0 mA ou 4 mA requis à 0 % (50 % de la plage). Régler le paramètre 6-51 Echelle min s.born.42. Signal de sortie de 20 mA requis à 100 % (75 % de la plage). Régler 6-52 Echelle max s.born.42 sur 75 %.

<span id="page-207"></span>

![](../_img/p0207-01.png){width=682px}

**Exemple 3**

Valeur variable = référence, plage = référence minimale à référence maximale. Plage requise pour la sortie = référence minimale (0 %) à référence maximale (100 %), 0 à 10 mA. Signal de sortie de 0 mA requis à la référence maximale (100 % de la plage). Régler 6-52 Echelle max s.born.42 sur 200 % (20 mA/10 mA x 100 % = 200 %).

![](../_img/p0207-04.png){width=682px}

6-53 Ctrl bus sortie born. 42

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la sortie 42 si contrôlée par le bus.

#### 6-54 Tempo préréglée sortie born. 42

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
</table>
</div>

<span id="page-208"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau préréglé de la sortie 42. Si une fonction de temporisation est sélectionnée au paramètre 6-50 S.born.42, la sortie est prédéfinie à ce niveau en cas de temporisation du bus de terrain.

#### 6-55 Filtre sortie ANA

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Les paramètres d’affichage suivants sélectionnés au paramètre 6-50 S.born.42 ont un filtre sélectionné lorsque le paramètre 6-55 Filtre sortie ANA est activé.

**Tableau 33: Paramètres d’affichage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Sélection</strong></th><th><strong>0-20 mA</strong></th><th><strong>4-20 mA</strong></th></tr>
<tr><td>Courant moteur (Imax)</td><td>[103]</td><td>[133]</td></tr>
<tr><td>Couple rel./limit (0–Tlim)</td><td>[104]</td><td>[134]</td></tr>
<tr><td>Couple rel./Evaluer (0–Tnom)</td><td>[105]</td><td>[135]</td></tr>
<tr><td>Puissance (0–Pnom)</td><td>[106]</td><td>[136]</td></tr>
<tr><td>Vitesse (0–Vitessemax)</td><td>[107]</td><td>[137]</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Filtre inactif</td></tr>
<tr><td>[1]</td><td>Actif</td><td>Filtre actif</td></tr>
</table>
</div>

## 6.8.7 6-6* Sortie ANA 2 MCB 101

Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La borne commune (borne X30/8) correspond à la même borne et au même potentiel électrique que la communication commune analogique. La résolution sur la sortie analogique est de 12 bits.

#### 6-60 Sortie borne X30/8

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de la borne X30/8 comme sortie de courant analogique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Absence de signal sur la sortie analogique.</td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td></td></tr>
</table>
</div>

![](../_img/p0208-14.png){width=701px}

<span id="page-209"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[87]</td><td>Capteur de pression 1 (4–20 mA)</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[89]</td><td>Capteur de pression 2 (4–20 mA)</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[94]</td><td>Capteur de pression 3 (4–20 mA)</td><td></td></tr>
<tr><td>[100]</td><td>Fréquence de sortie</td><td>0 Hz = 0 mA ; 100 Hz = 20 mA.</td></tr>
<tr><td>[101]</td><td>Référence</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 0 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 0 mA ; 0 % = 10 mA ; +100 % = 20 mA.</td></tr>
<tr><td>[102]</td><td>Retour</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum,<br>(0-20 mA).</td></tr>
<tr><td>[103]</td><td>Courant moteur 0-IMAX</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant max. de l’onduleur (160 % du courant nominal) est égal à 20 mA. <strong>Exemple :</strong> courant nominal de l’onduleur (11 kW) = 24 A. 160 % = 38,4 A. Courant nominal du moteur = 22 A. Affichage 11,46 mA. Lorsque le courant nominal du moteur est égal à 20 mA, le réglage de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
<tr><td>[104]</td><td>Couple 0-Tlim</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[105]</td><td>Couple 0-Tnom</td><td>Le couple dépend du réglage du couple moteur.</td></tr>
<tr><td>[106]</td><td>Puissance (0–Pnom)</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
<tr><td>[107]</td><td>Vitesse</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
<tr><td>[121]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[122]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[130]</td><td>Frq.sortie max4-20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
<tr><td>[131]</td><td>Référence 4-20 mA</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 4 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 4 mA ; 0 % = 12 mA ; +100 % = 20 mA.</td></tr>
</table>
</div>

![](../_img/p0209-02.png){width=720px}

<span id="page-210"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[132]</td><td>Retour 4-20 mA</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum</td></tr>
<tr><td>[133]</td><td>Courant mot. 4-20 mA</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à 16 mA. Exemple : Courant normal de l’onduleur (11 kW) = 24 A. 160 % = 38,4 A. Courant normal du moteur = 22 A. Affichage 13,17 mA.<br>Si le courant nominal du moteur est égal à 20 mA, le réglage de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
<tr><td>[134]</td><td>Lim% couple 4-20mA</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[135]</td><td>Nom% couple4-20mA</td><td>Le réglage du couple dépend de celui du couple moteur.</td></tr>
<tr><td>[136]</td><td>Puissance 4-20 mA</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
<tr><td>[137]</td><td>Vit. 4-20 mA</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[139]</td><td>Ctrl bus</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
<tr><td>[140]</td><td>Ctrl bus 4-20 mA</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
<tr><td>[141]</td><td>Tempo. ctrl bus</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[142]</td><td>Tempo. ctrl bus 4-20</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[143]</td><td>Ext. CL 1 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[144]</td><td>Ext. CL 2 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[145]</td><td>Ext. CL 3 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
<tr><td>[187]</td><td>Capteur de pression 4 (4-20 mA)</td><td></td></tr>
<tr><td>[210]</td><td>Sensorless signal</td><td></td></tr>
</table>
</div>

6-61 Mise échelle min. borne X30/8

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0210-04.png){width=701px}

<span id="page-211"></span>

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X30/8. Mettre à l’échelle la valeur min. comme % de la valeur max. du signal. Par exemple, saisir la valeur 25 % si la sortie doit être 0 mA à 25 % de la valeur maximale de sortie. La valeur ne peut jamais être supérieure au réglage correspondant du paramètre 6-62 Mise échelle max. borne X30/8 si la valeur est inférieure à 100 %. Ce paramètre est actif lorsque le VLT® General Purpose I/O MCB 101 est installé sur le variateur.

#### 6-62 Mise échelle max. borne X30/8

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X30/8. Mettre la valeur à l’échelle selon la valeur maximale souhaitée pour le signal du courant de sortie. La sortie peut être mise à l’échelle pour donner un courant inférieur à 20 mA à l’échelle totale ou égal à 20 mA pour une sortie inférieure à 100 % pour la valeur de signal maximale. Si 20 mA est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 20 mA. Si un courant compris entre 4 et 20 mA est requis comme sortie maximale (100 %), la valeur du pourcentage est calculée de la façon suivante : 20 mA/courant maximal souhaité x 100 %

#### 6-63 Ctrl par bus sortie borne X30/8

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la sortie X30/8 si contrôlée par le bus.

6-64 Tempo prédéfinie sortie borne X30/8

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau préréglé de la sortie X30/8. Si une fonction de temporisation est sélectionnée au paramètre 6-60 Sortie borne X30/8, la sortie est prédéfinie à ce niveau en cas de temporisation du bus de terrain.

## 6.8.8 6-7* Sortie ANA 3 MCB 113

Paramètres de configuration de la mise à l’échelle et des limites de la sortie analogique 3, bornes X45/1 et X45/2. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur les sorties analogiques est de 11 bits.

#### 6-70 Sortie borne X45/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0211-15.png){width=720px}

<span id="page-212"></span>

Sélectionner la fonction de la borne X45/1 comme sortie de courant analogique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Absence de signal sur la sortie analogique.</td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[87]</td><td>Capteur de pression 1 (4–20 mA)</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[89]</td><td>Capteur de pression 2 (4–20 mA)</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[94]</td><td>Capteur de pression 3 (4–20 mA)</td><td></td></tr>
<tr><td>[100]</td><td>Fréquence de sortie</td><td>0 Hz = 0 mA ; 100 Hz = 20 mA.</td></tr>
<tr><td>[101]</td><td>Référence</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 0 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 0 mA ; 0 % = 10 mA ; +100 % = 20 mA.</td></tr>
<tr><td>[102]</td><td>Retour</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum,<br>(0-20 mA).</td></tr>
<tr><td>[103]</td><td>Courant moteur 0-IMAX</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant max. de l’onduleur (160 % du courant nominal) est égal à 20 mA. <strong>Exemple :</strong> courant nominal de l’onduleur (11 kW) = 24 A.<br>160 % = 38,4 A. Courant nominal du moteur = 22 A. Affichage 11,46 mA.<br>Lorsque le courant nominal du moteur est égal à 20 mA, le réglage de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
<tr><td>[104]</td><td>Couple 0-Tlim</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[105]</td><td>Couple 0-Tnom</td><td>Le couple dépend du réglage du couple moteur.</td></tr>
<tr><td>[106]</td><td>Puissance (0–Pnom)</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
<tr><td>[107]</td><td>Vitesse</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
<tr><td>[121]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[122]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[130]</td><td>Frq.sortie max4-20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
</table>
</div>

<span id="page-213"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[131]</td><td>Référence 4-20 mA</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 4 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 4 mA ; 0 % = 12 mA ; +100 % = 20 mA.</td></tr>
<tr><td>[132]</td><td>Retour 4-20 mA</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum</td></tr>
<tr><td>[133]</td><td>Courant mot. 4-20 mA</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à<br>16 mA. Exemple : Courant normal de l’onduleur (11 kW) = 24 A. 160 % = 38,4 A. Courant normal du moteur = 22 A. Affichage 13,17 mA.<br>Si le courant nominal du moteur est égal à 20 mA, le réglage<br>de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
<tr><td>[134]</td><td>Lim% couple 4-20mA</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[135]</td><td>Nom% couple4-20mA</td><td>Le réglage du couple dépend de celui du couple moteur.</td></tr>
<tr><td>[136]</td><td>Puissance 4-20 mA</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
<tr><td>[137]</td><td>Vit. 4-20 mA</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[139]</td><td>Ctrl bus</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
<tr><td>[140]</td><td>Ctrl bus 4-20 mA</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
<tr><td>[141]</td><td>Tempo. ctrl bus</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[142]</td><td>Tempo. ctrl bus 4-20</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[143]</td><td>Ext. CL 1 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[144]</td><td>Ext. CL 2 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[145]</td><td>Ext. CL 3 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
<tr><td>[187]</td><td>Capteur de pression 4 (4-20 mA)</td><td></td></tr>
<tr><td>[210]</td><td>Sensorless signal</td><td></td></tr>
</table>
</div>

6-71 Mise échelle min. s.born.X45/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
</table>
</div>

<span id="page-214"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur min. de sortie du signal analogique sélectionné à la borne X45/1, comme % de la valeur max. du signal. P. ex. si 0 mA (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 6-72 Mise échelle max. s.born.X45/1.

#### 6-72 Mise échelle max. s.born.X45/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X45/1. Régler la valeur à la valeur maximale pour le signal du courant de sortie. La sortie peut être mise à l’échelle pour donner un courant inférieur à 20 mA à l’échelle totale ou égal à 20 mA pour une sortie inférieure à 100 % pour la valeur de signal maximale. Si 20 mA est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 20 mA. Si un courant compris entre 4 et 20 mA est requis comme sortie maximale (100 %), la valeur du pourcentage est calculée de la façon suivante (exemple dans lequel la sortie max. requise est 10 mA) :

#####=

![](../_img/p0214-07.png){width=682px}

**Illustration 58: Échelle maximale de sortie**

#### 6-73 Ctrl par bus borne X45/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la sortie analogique 3 (borne X45/1) si contrôlée par le bus.

#### 6-74 Tempo prédéfinie sortie borne X45/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-2</td></tr>
</table>
</div>

![](../_img/p0214-14.png){width=701px}

<span id="page-215"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau préréglé de la sortie analogique 3 (borne X45/1). S’il y a une temporisation du bus de terrain et si une fonction de temporisation est sélectionnée dans le paramètre 6-70 Sortie borne X45/1, la sortie est prédéfinie à ce niveau.

## 6.8.9 6-8* Sortie ANA 4 MCB 113

Paramètres de configuration de mise à l’échelle et limites de la sortie analogique 4, bornes X45/3 et X45/4. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur la sortie analogique est de 11 bits.

#### 6-80 Sortie borne X45/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de la borne X45/3 comme sortie de courant analogique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Absence de signal sur la sortie analogique.</td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[87]</td><td>Capteur de pression 1 (4–20 mA)</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[89]</td><td>Capteur de pression 2 (4–20 mA)</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[94]</td><td>Capteur de pression 3 (4–20 mA)</td><td></td></tr>
<tr><td>[100]</td><td>Fréquence de sortie</td><td>0 Hz = 0 mA ; 100 Hz = 20 mA.</td></tr>
<tr><td>[101]</td><td>Référence</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 0 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 0 mA ; 0 % = 10 mA ; +100 % = 20 mA.</td></tr>
<tr><td>[102]</td><td>Retour</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum,<br>(0-20 mA).</td></tr>
<tr><td>[103]</td><td>Courant moteur 0-IMAX</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant max. de l’onduleur (160 % du courant nominal) est égal à 20 mA. <strong>Exemple :</strong> courant nominal de l’onduleur (11 kW) = 24 A. 160 % = 38,4 A. Courant nominal du moteur = 22 A. Affichage 11,46 mA. Lorsque le courant nominal du moteur est égal à 20 mA, le réglage de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
</table>
</div>

![](../_img/p0215-09.png){width=720px}

<span id="page-216"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[104]</td><td>Couple 0-Tlim</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[105]</td><td>Couple 0-Tnom</td><td>Le couple dépend du réglage du couple moteur.</td></tr>
<tr><td>[106]</td><td>Puissance (0–Pnom)</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
<tr><td>[107]</td><td>Vitesse</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td>0 à 100 % (0 à 20 mA)</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
<tr><td>[121]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[122]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[130]</td><td>Frq.sortie max4-20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
<tr><td>[131]</td><td>Référence 4-20 mA</td><td>Paramètre 3-00 Reference Range [-Max-Max] 0 % = 4 mA ; 100 % = 20 mA<br>Paramètre 3-00 Reference Range [-Max-Max] -100 % = 4 mA ; 0 % = 12 mA ; +100 % = 20 mA.</td></tr>
<tr><td>[132]</td><td>Retour 4-20 mA</td><td>-200 % à +200 % du paramètre 20-14 Réf./retour maximum</td></tr>
<tr><td>[133]</td><td>Courant mot. 4-20 mA</td><td>La valeur provient du paramètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à 16 mA. Exemple : Courant normal de l’onduleur (11 kW) = 24 A. 160 % = 38,4 A. Courant normal du moteur = 22 A. Affichage 13,17 mA.<br>Si le courant nominal du moteur est égal à 20 mA, le réglage de la sortie au paramètre 6-52 Echelle max s.born.42 est le suivant :</td></tr>
<tr><td>[134]</td><td>Lim% couple 4-20mA</td><td>Le réglage du couple est associé au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>[135]</td><td>Nom% couple4-20mA</td><td>Le réglage du couple dépend de celui du couple moteur.</td></tr>
<tr><td>[136]</td><td>Puissance 4-20 mA</td><td>Provient du paramètre 1-20 Puissance moteur [kW].</td></tr>
<tr><td>[137]</td><td>Vit. 4-20 mA</td><td>Provient du paramètre 3-03 Réf. max. 20 mA = valeur du paramètre 3-03 Réf. max.</td></tr>
<tr><td>[139]</td><td>Ctrl bus</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
<tr><td>[140]</td><td>Ctrl bus 4-20 mA</td><td>Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du variateur.</td></tr>
</table>
</div>

<span id="page-217"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[141]</td><td>Tempo. ctrl bus</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[142]</td><td>Tempo. ctrl bus 4-20</td><td>Le paramètre 4-54 Avertis. référence basse définit le comportement de la sortie analogique en cas de temporisation du bus de terrain.</td></tr>
<tr><td>[143]</td><td>Ext. CL 1 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[144]</td><td>Ext. CL 2 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[145]</td><td>Ext. CL 3 4-20 mA</td><td>0 à 100 %</td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
<tr><td>[187]</td><td>Capteur de pression 4 (4-20 mA)</td><td></td></tr>
<tr><td>[210]</td><td>Sensorless signal</td><td></td></tr>
</table>
</div>

#### 6-81 Mise échelle min. s.born.X45/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Met à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X45/3. Mettre à l’échelle la valeur minimale sous forme de pourcentage de la valeur de signal maximale, p. ex. 0 mA (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, par conséquent la valeur 25 % est programmée. La valeur ne peut jamais être supérieure au réglage correspondant du paramètre 6-82 Mise échelle max. s.born.X45/3 si la valeur est inférieure à 100 %. Ce paramètre est actif lorsque le VLT® Extended Relay Card MCB 113 est installé sur le variateur.

#### 6-82 Mise échelle max. s.born.X45/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X45/3. Régler la valeur à la valeur maximale pour le signal du courant de sortie. La sortie peut être mise à l’échelle pour donner un courant inférieur à 20 mA à l’échelle totale ou égal à 20 mA pour une sortie inférieure à 100 % pour la valeur de signal maximale. Si 20 mA est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 20 mA. Si un courant compris entre 4 et 20 mA est requis comme sortie maximale (100 %), la valeur du pourcentage est calculée de la façon suivante (exemple dans lequel la sortie max. requise est 10 mA) :
=

<span id="page-218"></span>

#### 6-83 Ctrl par bus borne X45/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la sortie analogique 4 (borne X45/3) si contrôlée par le bus.

6-84 Tempo prédéfinie sortie borne X45/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau préréglé de la sortie 4 (X45/3). En cas de dépassement de perte de temporisation du bus de terrain et si une fonction de dépassement de temporisation est sélectionnée au paramètre 6-80 Sortie borne X45/3, la sortie est prédéfinie à ce niveau.
