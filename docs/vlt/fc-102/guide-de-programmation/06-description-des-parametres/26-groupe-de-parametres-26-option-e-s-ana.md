# 6.26 Groupe de paramètres 26- Option E/S ana.

## 6.26.1 Présentation des paramètres liés à la fonction d’E/S analogique

Le VLT® Analog I/O Option MCB 109 étend les fonctionnalités des variateurs VLT® en ajoutant des entrées et sorties analogiques programmables supplémentaires. Cela peut être particulièrement utile dans les installations de système de gestion des bâtiments où le variateur peut être utilisé comme un système d’E/S décentralisé, ce qui rend inutile le recours à une station éloignée et entraîne une réduction des coûts.

![](../_img/p0575-05.png){width=682px}

**Illustration 112: VLT® Analog I/O Option MCB 109 dans une centrale de traitement de l’air**

![](../_img/p0575-07.png){width=682px}

**Illustration 113: Vue d’ensemble des bornes, VLT® Analog I/O Option MCB 109**

L’Illustration 112 montre un groupe de traitement d’air (AHU) typique. Comme on peut le voir dans l’illustration, l’ajout d’une option d’E/ S analogique permet de commander toutes les fonctions via le variateur, comme les registres d’entrée, de retour et d’évacuation ou les bobines de chauffage/refroidissement, les mesures de température et de pression étant relevées par le variateur.

**REMARQUE**

Le courant maximum pour les sorties analogiques 0 à 10 V est de 1 mA.

<span id="page-576"></span>

**REMARQUE**

Lorsque la surveillance zéro signal est utilisée, il est important de désactiver la fonction perte de signal de référence de toutes les entrées analogiques qui ne sont pas utilisées par le variateur dans le cadre d’un système d’E/S décentralisé du système de gestion des bâtiments.

**Tableau 54: Paramètres pertinents**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th></tr>
<tr><td colspan="2">Entrées analogiques</td><td colspan="2">Entrées analogiques</td><td colspan="2">Relais</td></tr>
<tr><td>X42/1</td><td>Paramètre 26-00 Mode borne X42/1, groupe de para-mètres 26-1* Entrée ANA X42/1</td><td>53</td><td>Groupe de para-mètres 6-1* Entrée ANA 53</td><td>Relais 1 borne 1, 2, 3</td><td>Groupe de para-mètres 5-4* Relais</td></tr>
<tr><td>X42/3</td><td>Paramètre 26-01 Mode borne X42/3, groupe de para-mètres 26-2* Entrée ANA X42/3</td><td>54</td><td>Groupe de para-mètres 6-2* Entrée ANA 54</td><td>Relais 2 borne 4, 5, 6</td><td>Groupe de para-mètres 5-4* Relais</td></tr>
<tr><td>X42/5</td><td>Paramètre 26-02 Mode borne X42/5, groupe de para-mètres 26-3* Entrée ANA X42/5</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td colspan="2">Sorties analogiques</td><td colspan="2">Sorties analogiques</td><td></td><td></td></tr>
<tr><td>X42/7</td><td>Groupe de para-mètres 26-4* Sortie ANA X42/7</td><td>42</td><td>Groupe de para-mètres 6-5* Sortie ANA 42</td><td>–</td><td>–</td></tr>
<tr><td>X42/9</td><td>Groupe de para-mètres 26-5* Sortie ANA X42/9</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>X42/11</td><td>Groupe de para-mètres 26-6* Sortie ANA X42/11</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

Il est aussi possible de lire les entrées analogiques, d’écrire sur les sorties analogiques et de contrôler les relais à l’aide de la communication via le bus de terrain. Dans ce cas, les paramètres suivants sont pertinents :

**Tableau 55: Paramètres pertinents lors de l’utilisation du bus de terrain**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th></tr>
<tr><td colspan="2">Entrées analogiques (lecture)</td><td colspan="2">Entrées analogiques (lecture)</td><td colspan="2">Relais</td></tr>
<tr><td>X42/1</td><td>Paramètre 18-30 Entrée ANA X42/1</td><td>53</td><td>Paramètre 16-62 Entrée ANA 53</td><td>Relais bornes 1, 2, 3</td><td>Paramètre 16-71 Sortie relais [bin]</td></tr>
<tr><td>X42/3</td><td>Paramètre 18-31 Entrée ANA X42/3</td><td>54</td><td>Paramètre 16-64 Entrée ANA 54</td><td>Relais bornes 4, 5, 6</td><td>Paramètre 16-71 Sortie relais [bin]</td></tr>
<tr><td>X42/5</td><td>Paramètre 18-32 Entrée ANA X42/5</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-577"></span>

**Tableau 55: Paramètres pertinents lors de l’utilisation du bus de terrain -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th><th><strong>Borne</strong></th><th><strong>Paramètres</strong></th></tr>
<tr><td colspan="2">Sorties analogiques (écriture)</td><td colspan="2">Sorties analogiques (écriture)</td><td></td><td></td></tr>
<tr><td>X42/7</td><td>Paramètre 18-33 Sortie ANA X42/7 [V]</td><td>42</td><td>Paramètre 6-53 Ctrl bus sortie born. 42</td><td rowspan="3" colspan="2"><strong>REMARQUE</strong><br>Activer les sorties relais via le mot<br>de contrôle bit 11 (relais 1) et bit 12 (relais 2).</td></tr>
<tr><td>X42/9</td><td>Paramètre 18-34 Sortie ANA X42/9 [V]</td><td>–</td><td>–</td></tr>
<tr><td>X42/11</td><td>Paramètre 18-35 Sortie ANA X42/11 [V]</td><td>–</td><td>–</td></tr>
</table>
</div>

#### Réglage de l’horloge temps réel intégrée

L’option d’E/S analogique comporte une horloge temps réel avec batterie de secours. Celle-ci peut être utilisée en tant qu’alimentation de secours de la fonction horloge incluse de série dans le variateur. Voir le _groupe de paramètres 0-7* Régl. horloge_ .

L’option d’E/S analogique peut être utilisée pour la commande de dispositifs tels que des actionneurs ou vannes, en utilisant le dispositif en boucle fermée étendue, ce qui élimine la commande provenant du système de gestion des bâtiments. Voir le _groupe de paramètres 21** Boucl.fermée ét_ . Il existe trois contrôleurs de PID en boucle fermée étendue.

## 6.26.2 26-0* Mode E/S ana.

Ce groupe de paramètres contient des paramètres permettant de configurer les E/S analogiques. L’option comporte 3 entrées analogiques qui peuvent être librement attribuées à la tension (0–10 V), Pt 1000 ou à l’entrée de capteur de température Ni 1000.

#### 26-00 Mode borne X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Tension</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La borne X42/1 peut être programmée en tant qu’entrée analogique acceptant une tension ou une entrée provenant des capteurs de température Pt 1000 (1 000 Ω à 0 °C (32 °F)) ou Ni 1000 (1 000 Ω à 0 °C (32 °F)). Sélectionner le mode.[2] Pt 1000 [°C] et [4] Ni 1000 [°C] en cas de fonctionnement en Celsius ou [3] Pt 1000 [°F] et [5] Ni 1000 [°F] en cas de fonctionnement en Fahrenheit.

**REMARQUE**

Si l’entrée n’est pas utilisée, la régler sur Tension.

En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

- Paramètre 20-12 Unité référence/retour.

- Paramètre 21-10 Unité réf/retour ext. 1.

- Paramètre 21-30 Unité réf/retour ext. 2.

- Paramètre 21-50 Unité réf/retour ext. 3.

- **Option Nom Description** [1]* Tension [2] Pt 1000 [°C] [3] Pt 1000 [°F]

<span id="page-578"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Ni 1000 [°C]</td><td></td></tr>
<tr><td>[5]</td><td>Ni 1000 [°F]</td><td></td></tr>
</table>
</div>

#### 26-01 Mode borne X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Tension</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La borne X42/3 peut être programmée comme une entrée analogique acceptant une tension ou une entrée provenant des capteurs de température Pt 1000 (1 000 Ω à 0 °C (32 °F)) ou Ni 1000 (1 000 Ω à 0 °C (32 °F)). Sélectionner le mode.[2] Pt 1000 [°C] et [4] Ni 1000 [°C] en cas de fonctionnement en Celsius ou [3] Pt 1000 [°F] et [5] Ni 1000 [°F] en cas de fonctionnement en Fahrenheit.

**REMARQUE**

Si l’entrée n’est pas utilisée, la régler sur Tension.

En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

- Paramètre 20-12 Unité référence/retour.

- Paramètre 21-10 Unité réf/retour ext. 1.

- Paramètre 21-30 Unité réf/retour ext. 2.

- Paramètre 21-50 Unité réf/retour ext. 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Tension</td><td></td></tr>
<tr><td>[2]</td><td>Pt 1000 [°C]</td><td></td></tr>
<tr><td>[3]</td><td>Pt 1000 [°F]</td><td></td></tr>
<tr><td>[4]</td><td>Ni 1000 [°C]</td><td></td></tr>
<tr><td>[5]</td><td>Ni 1000 [°F]</td><td></td></tr>
</table>
</div>

#### 26-02 Mode borne X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Tension</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La borne X42/5 peut être programmée comme une entrée analogique acceptant une tension ou une entrée provenant des capteurs de température Pt 1000 (1 000 Ω à 0 °C (32 °F)) ou Ni 1000 (1 000 Ω à 0 °C (32 °F)). Sélectionner le mode.[2] Pt 1000 [°C] et [4] Ni 1000 [°C] en cas de fonctionnement en Celsius ou [3] Pt 1000 [°F] et [5] Ni 1000 [°F] en cas de fonctionnement en Fahrenheit.

**REMARQUE**

Si l’entrée n’est pas utilisée, la régler sur Tension.

<span id="page-579"></span>

En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

- Paramètre 20-12 Unité référence/retour.

- Paramètre 21-10 Unité réf/retour ext. 1.

- Paramètre 21-30 Unité réf/retour ext. 2.

- Paramètre 21-50 Unité réf/retour ext. 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Tension</td><td></td></tr>
<tr><td>[2]</td><td>Pt 1000 [°C]</td><td></td></tr>
<tr><td>[3]</td><td>Pt 1000 [°F]</td><td></td></tr>
<tr><td>[4]</td><td>Ni 1000 [°C]</td><td></td></tr>
<tr><td>[5]</td><td>Ni 1000 [°F]</td><td></td></tr>
</table>
</div>

## 6.26.3 26-1* Entrée ANA X42/1

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique, borne X42/1.

#### 26-10 Ech.min.U/born. X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,07 V</td><td>Type de paramètre :</td><td>Plage, 0 à par. 26-11</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-14 Val. ret/ réf.bas.born. X42/1.

#### 26-11 Ech.max.U/born. X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, par. 26-10 à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-15 Val. ret/ réf.haut.born. X42/1.

#### 26-14 Val. ret/ réf.bas.born. X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 26-10 Éch.min.U/born. X42/1.

<span id="page-580"></span>

26-15 Val. ret/ réf.haut.born. X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie dans le paramètre 26-11 Éch.max.U/born. X42/1.

26-16 Tps filtre borne X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Il s’agit d’une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit sur la borne X42/1. Une valeur élevée de constante de temps améliore l’atténuation mais accroît le retard via le filtre.

#### 26-17 Zéro sign. born X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet d’activer la surveillance zéro signal, p. ex. lorsque l’entrée analogique est la commande du variateur, au lieu d’être utilisée comme système d’E/S décentralisé, tel qu’un système de gestion des bâtiments. En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

## 6.26.4 26-2* Entrée ANA X42/3

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique, borne X42/3.

#### 26-20 Éch.min.U/born. X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,07 V</td><td>Type de paramètre :</td><td>Plage, 0 à par. 26-21</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
</table>
</div>

<span id="page-581"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-24 Val. ret/ réf.bas.born. X42/3.

#### 26-21 Éch.max.U/born. X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, par. 26-20 à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-25 Val. ret/ réf.haut.born. X42/3.

#### 26-24 Val. ret/ réf.bas.born. X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 26-20 Éch.min.U/born. X42/3.

#### 26-25 Val. ret/ réf.haut.born. X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie au paramètre 26-21 Éch.max.U/born. X42/3.

#### 26-26 Tps filtre borne X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

<span id="page-582"></span>

Il s’agit d’une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit sur la borne X42/3. Une valeur élevée de constante de temps améliore l’atténuation mais accroît le retard via le filtre.

#### 26-27 Zéro sign. born X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet d’activer la surveillance zéro signal, p. ex. lorsque l’entrée analogique est la commande du variateur, au lieu d’être utilisée comme système d’E/S décentralisé, tel qu’un système de gestion des bâtiments. En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

## 6.26.5 26-3* Entrée ANA X42/5

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique, borne X42/5.

26-30 Éch.min.U/born. X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,007 V</td><td>Type de paramètre :</td><td>Plage, 0 à par. 26-31</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-34 Val. ret/ réf.bas.born. X42/5.

#### 26-31 Éch.max.U/born. X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, par. 26-30 à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-35 Val. ret/ réf.haut.born. X42/5.

#### 26-34 Val. ret/ réf.bas.born. X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0582-16.png){width=701px}

<span id="page-583"></span>

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 26-30 Éch.min.U/born. X42/5.

26-35 Val. ret/ réf.haut.born. X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100</td><td>Type de paramètre :</td><td>Plage, -999999,999 à 999999,999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie au paramètre 26-31 Éch.max.U/born. X42/5.

26-36 Tps filtre borne X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Il s’agit d’une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit sur la borne X42/5. Une valeur élevée de constante de temps améliore l’atténuation mais accroît le retard via le filtre.

#### 26-37 Zéro sign. born X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet d’activer la surveillance zéro signal, p. ex. lorsque l’entrée analogique est la commande du variateur, au lieu d’être utilisée comme système d’E/S décentralisé, tel qu’un système de gestion des bâtiments. En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>

## 6.26.6 26-4* Sortie ANA X42/7

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et de la fonction de sortie de la sortie analogique, borne X42/7.

#### 26-40 Sortie borne X42/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
</table>
</div>

<span id="page-584"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la fonction de la borne X42/7 comme sortie de courant analogique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[100]</td><td>Fréqu. sortie 0-100</td><td>0 à 100 Hz, (0 à 10 V)</td></tr>
<tr><td>[101]</td><td>Référence min-max</td><td>Référence minimale à référence maximale, (0 à 10 V).</td></tr>
<tr><td>[102]</td><td>Retour +200%</td><td>-200 % à +200 % du paramètre 3-03 Réf. max. (0 à 10 V)</td></tr>
<tr><td>[103]</td><td>Courant moteur 0-Imax</td><td>0 à courant maximum de l’onduleur (paramètre 16-37 ImaxVLT), (0 à 10 V).</td></tr>
<tr><td>[104]</td><td>Couple rel./limit</td><td>0 à limite de couple (paramètre 4-16 Mode moteur limite couple), (0 à 10 V).</td></tr>
<tr><td>[105]</td><td>Couple rel./Evaluer</td><td>0 à couple moteur nominal, (0 à 10 V).</td></tr>
<tr><td>[106]</td><td>Puissance</td><td>0 à puissance nominale du moteur, (0 à 10 V).</td></tr>
<tr><td>[107]</td><td>Vitesse</td><td>0 à limite vitesse haute (paramètre 4-13 Vit.mot., limite supér. [tr/min] et paramètre 4-14 Vitesse moteur limite haute [Hz]), (0-10 V).</td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[121]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[139]</td><td>Ctrl bus</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[141]</td><td>Tempo. ctrl bus</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
</table>
</div>

26-41 Échelle min. borne X42/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X42/7, comme % du niveau maximal du signal. Par exemple, si 0 V (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 26-42 Échelle max. borne X42/7.

<span id="page-585"></span>

#### 26-42 Échelle max. borne X42/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X42/7. Régler la valeur à la valeur maximale pour le signal du tension de sortie. La sortie peut être mise à l’échelle pour donner une tension inférieure à 10 V à l’échelle totale ou égale à 10 V pour une sortie inférieure à 100 % de la valeur de signal maximum. Si 10 V est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 10 V. Si une tension comprise entre 0 et 10 V est requise comme sortie maximale, le pourcentage est calculé de la façon suivante :

c’est-à-dire

26-43 Ctrl par bus sortie borne X42/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la borne X42/7 si elle est contrôlée par le bus.

26-44 Tempo prédéfinie sortie borne X42/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau préréglé de la borne X42/7. Si un bus de terrain et une fonction de temporisation sont sélectionnés au paramètre 26-50 Sortie borne X42/9, la sortie est prédéfinie à ce niveau.

## 6.26.7 26-5* Sortie ANA X42/9

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et de la fonction de sortie de la sortie analogique, borne X42/9.

26-50 Sortie borne X42/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Règle la fonction de la borne X42/9 comme sortie de courant analogique.

<span id="page-586"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[100]</td><td>Fréqu. sortie 0-100</td><td>0 à 100 Hz, (0 à 10 V)</td></tr>
<tr><td>[101]</td><td>Référence min-max</td><td>Référence minimale à référence maximale, (0 à 10 V).</td></tr>
<tr><td>[102]</td><td>Retour +200%</td><td>-200 % à +200 % du paramètre 3-03 Réf. max. (0 à 10 V)</td></tr>
<tr><td>[103]</td><td>Courant moteur 0-Imax</td><td>0 à courant maximum de l’onduleur (paramètre 16-37 ImaxVLT), (0 à 10 V).</td></tr>
<tr><td>[104]</td><td>Couple rel./limit</td><td>0 à limite de couple (paramètre 4-16 Mode moteur limite couple), (0 à 10 V).</td></tr>
<tr><td>[105]</td><td>Couple rel./Evaluer</td><td>0 à couple moteur nominal, (0 à 10 V).</td></tr>
<tr><td>[106]</td><td>Puissance</td><td>0 à puissance nominale du moteur, (0 à 10 V).</td></tr>
<tr><td>[107]</td><td>Vitesse</td><td>0 à limite vitesse haute (paramètre 4-13 Vit.mot., limite supér. [tr/min] et paramètre 4-14 Vitesse moteur limite haute [Hz]), (0 à 10 V).</td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[121]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[139]</td><td>Ctrl bus</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[141]</td><td>Tempo. ctrl bus</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
</table>
</div>

26-51 Échelle min. borne X42/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X42/9, comme % du niveau maximal du signal. Par exemple, si 0 V (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 26-52 Échelle max. borne X42/9.

#### 26-52 Échelle max. borne X42/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
</table>
</div>

<span id="page-587"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X42/9. Régler la valeur à la valeur maximale pour le signal du tension de sortie. La sortie peut être mise à l’échelle pour donner une tension inférieure à 10 V à l’échelle totale ou égale à 10 V pour une sortie inférieure à 100 % de la valeur de signal maximum. Si 10 V est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 10 V. Si une tension comprise entre 0 et 10 V est requise comme sortie maximale, le pourcentage est calculé de la façon suivante :

c’est-à-dire

26-53 Ctrl par bus sortie borne X42/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la borne X42/9 si elle est contrôlée par le bus.

#### 26-54 Tempo prédéfinie sortie borne X42/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau préréglé de la borne X42/9. Si un bus de terrain et une fonction de temporisation sont sélectionnés au paramètre 26-60 Sortie borne X42/11, la sortie est prédéfinie à ce niveau.

## 6.26.8 26-6* Sortie ANA X42/11

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des fonctions de sortie de la sortie analogique, borne X42/11.

#### 26-60 Sortie borne X42/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la fonction de la borne X42/11 comme sortie de courant analogique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
</table>
</div>

![](../_img/p0587-16.png){width=720px}

<span id="page-588"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[100]</td><td>Fréqu. sortie 0-100</td><td>0 à 100 Hz, (0 à 10 V)</td></tr>
<tr><td>[101]</td><td>Référence min-max</td><td>Référence minimale à référence maximale, (0 à 10 V).</td></tr>
<tr><td>[102]</td><td>Retour +200%</td><td>-200 % à +200 % du paramètre 3-03 Réf. max. (0 à 10 V)</td></tr>
<tr><td>[103]</td><td>Courant moteur 0-Imax</td><td>0 à courant maximum de l’onduleur (paramètre 16-37 ImaxVLT), (0 à 10 V).</td></tr>
<tr><td>[104]</td><td>Couple rel./limit</td><td>0 à limite de couple (paramètre 4-16 Mode moteur limite couple), (0 à 10 V).</td></tr>
<tr><td>[105]</td><td>Couple rel./Evaluer</td><td>0 à couple moteur nominal, (0 à 10 V).</td></tr>
<tr><td>[106]</td><td>Puissance</td><td>0 à puissance nominale du moteur, (0 à 10 V).</td></tr>
<tr><td>[107]</td><td>Vitesse</td><td>0 à limite vitesse haute (paramètre 4-13 Vit.mot., limite supér. [tr/min] et paramètre 4-14 Vitesse moteur limite haute [Hz]), (0 à 10 V).</td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[121]</td><td>Air pres. to flow</td><td></td></tr>
<tr><td>[139]</td><td>Ctrl bus</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[141]</td><td>Tempo. ctrl bus</td><td>0 à 100 %, (0 à 10 V).</td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
</table>
</div>

#### 26-61 Échelle min. borne X42/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X42/11, comme % du niveau maximal du signal. Par exemple, si 0 V (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 26-62 Échelle max. borne X42/11.

#### 26-62 Échelle max. borne X42/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-589"></span>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X42/11. Régler la valeur à la valeur maximale pour le signal du tension de sortie. La sortie peut être mise à l’échelle pour donner une tension inférieure à 10 V à l’échelle totale ou égale à 10 V pour une sortie inférieure à 100 % de la valeur de signal maximum. Si 10 V est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 10 V. Si une tension comprise entre 0 et 10 V est requise comme sortie maximale, le pourcentage est calculé de la façon suivante :

c’est-à-dire

26-63 Ctrl par bus sortie borne X42/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la borne X42/11 si elle est contrôlée par le bus.

26-64 Tempo prédéfinie sortie borne X42/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau préréglé de la borne X42/11. Si un bus de terrain et une fonction de temporisation sont sélectionnés, la sortie est prédéfinie à ce niveau.
