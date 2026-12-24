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

|**Borne**|**Paramètres**|**Borne**|**Paramètres**|**Borne**|**Paramètres**|
|---|---|---|---|---|---|
|Entrées analogiques||Entrées analogiques||Relais||
|X42/1|Paramètre 26-00<br>Mode borne X42/1,<br>_groupe de para-_<br>_mètres 26-1* Entrée_<br>_ANA X42/1_|53|_Groupe de para-_<br>_mètres 6-1* Entrée_<br>_ANA 53_|Relais 1 borne 1, 2, 3|_Groupe de para-_<br>_mètres 5-4* Relais_|
|X42/3|Paramètre 26-01<br>Mode borne X42/3,<br>_groupe de para-_<br>_mètres 26-2* Entrée_<br>_ANA X42/3_|54|_Groupe de para-_<br>_mètres 6-2* Entrée_<br>_ANA 54_|Relais 2 borne 4, 5, 6|_Groupe de para-_<br>_mètres 5-4* Relais_|
|X42/5|Paramètre 26-02<br>Mode borne X42/5,<br>_groupe de para-_<br>_mètres 26-3* Entrée_<br>_ANA X42/5_|–|–|–|–|
|Sorties analogiques||Sorties analogiques||||
|X42/7|_Groupe de para-_<br>_mètres 26-4* Sortie_<br>_ANA X42/7_|42|_Groupe de para-_<br>_mètres 6-5* Sortie_<br>_ANA 42_|–|–|
|X42/9|_Groupe de para-_<br>_mètres 26-5* Sortie_<br>_ANA X42/9_|–|–|–|–|
|X42/11|_Groupe de para-_<br>_mètres 26-6* Sortie_<br>_ANA X42/11_|–|–|–|–|

Il est aussi possible de lire les entrées analogiques, d’écrire sur les sorties analogiques et de contrôler les relais à l’aide de la communication via le bus de terrain. Dans ce cas, les paramètres suivants sont pertinents :

**Tableau 55: Paramètres pertinents lors de l’utilisation du bus de terrain**

|**Borne**|**Paramètres**|**Borne**|**Paramètres**|**Borne**|**Paramètres**|
|---|---|---|---|---|---|
|Entrées analogiques (lecture)||Entrées analogiques (|lecture)|Relais||
|X42/1|Paramètre 18-30|53|Paramètre 16-62|Relais bornes 1, 2, 3|Paramètre 16-71|
||Entrée ANA X42/1||Entrée ANA 53||Sortie relais [bin]|
|X42/3|Paramètre 18-31|54|Paramètre 16-64|Relais bornes 4, 5, 6|Paramètre 16-71|
||Entrée ANA X42/3||Entrée ANA 54||Sortie relais [bin]|
|X42/5|Paramètre 18-32|–|–|–|–|
||Entrée ANA X42/5|||||

<span id="page-577"></span>

**Tableau 55: Paramètres pertinents lors de l’utilisation du bus de terrain -** (suite)

|**Borne**|**Paramètres**|**Borne**|**Paramètres**|**Borne**<br>**Paramètres**|
|---|---|---|---|---|
|Sorties analogiques (écriture)||Sorties analogiques (écriture)|||
|X42/7|Paramètre 18-33<br>Sortie ANA X42/7 [V]|42|Paramètre 6-53 Ctrl<br>bus sortie born. 42|**REMARQUE**|
|X42/9<br>X42/11|Paramètre 18-34<br>Sortie ANA X42/9 [V]<br>Paramètre 18-35<br>Sortie ANA X42/11<br>[V]|–<br>–|–<br>–|Activer les sorties relais via le mot<br>de contrôle bit 11 (relais 1) et bit 12<br>(relais 2).|

#### Réglage de l’horloge temps réel intégrée

L’option d’E/S analogique comporte une horloge temps réel avec batterie de secours. Celle-ci peut être utilisée en tant qu’alimentation de secours de la fonction horloge incluse de série dans le variateur. Voir le _groupe de paramètres 0-7* Régl. horloge_ .

L’option d’E/S analogique peut être utilisée pour la commande de dispositifs tels que des actionneurs ou vannes, en utilisant le dispositif en boucle fermée étendue, ce qui élimine la commande provenant du système de gestion des bâtiments. Voir le _groupe de paramètres 21** Boucl.fermée ét_ . Il existe trois contrôleurs de PID en boucle fermée étendue.

## 6.26.2 26-0* Mode E/S ana.

Ce groupe de paramètres contient des paramètres permettant de configurer les E/S analogiques. L’option comporte 3 entrées analogiques qui peuvent être librement attribuées à la tension (0–10 V), Pt 1000 ou à l’entrée de capteur de température Ni 1000.

#### 26-00 Mode borne X42/1

|Valeur par défaut :|[1] Tension|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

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

|**Option**|**Nom**|**Description**|
|---|---|---|
|[4]|Ni 1000 [°C]||
|[5]|Ni 1000 [°F]||

#### 26-01 Mode borne X42/3

|Valeur par défaut :|[1] Tension|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

La borne X42/3 peut être programmée comme une entrée analogique acceptant une tension ou une entrée provenant des capteurs de température Pt 1000 (1 000 Ω à 0 °C (32 °F)) ou Ni 1000 (1 000 Ω à 0 °C (32 °F)). Sélectionner le mode.[2] Pt 1000 [°C] et [4] Ni 1000 [°C] en cas de fonctionnement en Celsius ou [3] Pt 1000 [°F] et [5] Ni 1000 [°F] en cas de fonctionnement en Fahrenheit.

**REMARQUE**

Si l’entrée n’est pas utilisée, la régler sur Tension.

En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

- Paramètre 20-12 Unité référence/retour.

- Paramètre 21-10 Unité réf/retour ext. 1.

- Paramètre 21-30 Unité réf/retour ext. 2.

- Paramètre 21-50 Unité réf/retour ext. 3.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]*|Tension||
|[2]|Pt 1000 [°C]||
|[3]|Pt 1000 [°F]||
|[4]|Ni 1000 [°C]||
|[5]|Ni 1000 [°F]||

#### 26-02 Mode borne X42/5

|Valeur par défaut :|[1] Tension|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

La borne X42/5 peut être programmée comme une entrée analogique acceptant une tension ou une entrée provenant des capteurs de température Pt 1000 (1 000 Ω à 0 °C (32 °F)) ou Ni 1000 (1 000 Ω à 0 °C (32 °F)). Sélectionner le mode.[2] Pt 1000 [°C] et [4] Ni 1000 [°C] en cas de fonctionnement en Celsius ou [3] Pt 1000 [°F] et [5] Ni 1000 [°F] en cas de fonctionnement en Fahrenheit.

**REMARQUE**

Si l’entrée n’est pas utilisée, la régler sur Tension.

<span id="page-579"></span>

En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

- Paramètre 20-12 Unité référence/retour.

- Paramètre 21-10 Unité réf/retour ext. 1.

- Paramètre 21-30 Unité réf/retour ext. 2.

- Paramètre 21-50 Unité réf/retour ext. 3.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]*|Tension||
|[2]|Pt 1000 [°C]||
|[3]|Pt 1000 [°F]||
|[4]|Ni 1000 [°C]||
|[5]|Ni 1000 [°F]||

## 6.26.3 26-1* Entrée ANA X42/1

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique, borne X42/1.

#### 26-10 Ech.min.U/born. X42/1

|Valeur par défaut :|0,07 V|Type de paramètre :|Plage, 0 à par. 26-11|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-14 Val. ret/ réf.bas.born. X42/1.

#### 26-11 Ech.max.U/born. X42/1

|Valeur par défaut :|10 V|Type de paramètre :|Plage, par. 26-10 à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-15 Val. ret/ réf.haut.born. X42/1.

#### 26-14 Val. ret/ réf.bas.born. X42/1

|Valeur par défaut :|0|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 26-10 Éch.min.U/born. X42/1.

<span id="page-580"></span>

26-15 Val. ret/ réf.haut.born. X42/1

|Valeur par défaut :|100|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie dans le paramètre 26-11 Éch.max.U/born. X42/1.

26-16 Tps filtre borne X42/1

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Il s’agit d’une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit sur la borne X42/1. Une valeur élevée de constante de temps améliore l’atténuation mais accroît le retard via le filtre.

#### 26-17 Zéro sign. born X42/1

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre permet d’activer la surveillance zéro signal, p. ex. lorsque l’entrée analogique est la commande du variateur, au lieu d’être utilisée comme système d’E/S décentralisé, tel qu’un système de gestion des bâtiments. En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

## 6.26.4 26-2* Entrée ANA X42/3

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique, borne X42/3.

#### 26-20 Éch.min.U/born. X42/3

|Valeur par défaut :|0,07 V|Type de paramètre :|Plage, 0 à par. 26-21|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|

<span id="page-581"></span>

|Type de données :<br>Int16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-24 Val. ret/ réf.bas.born. X42/3.

#### 26-21 Éch.max.U/born. X42/3

|Valeur par défaut :|10 V|Type de paramètre :|Plage, par. 26-20 à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-25 Val. ret/ réf.haut.born. X42/3.

#### 26-24 Val. ret/ réf.bas.born. X42/3

|Valeur par défaut :|0|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 26-20 Éch.min.U/born. X42/3.

#### 26-25 Val. ret/ réf.haut.born. X42/3

|Valeur par défaut :|100|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie au paramètre 26-21 Éch.max.U/born. X42/3.

#### 26-26 Tps filtre borne X42/3

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

<span id="page-582"></span>

Il s’agit d’une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit sur la borne X42/3. Une valeur élevée de constante de temps améliore l’atténuation mais accroît le retard via le filtre.

#### 26-27 Zéro sign. born X42/3

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre permet d’activer la surveillance zéro signal, p. ex. lorsque l’entrée analogique est la commande du variateur, au lieu d’être utilisée comme système d’E/S décentralisé, tel qu’un système de gestion des bâtiments. En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

## 6.26.5 26-3* Entrée ANA X42/5

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique, borne X42/5.

26-30 Éch.min.U/born. X42/5

|Valeur par défaut :|0,007 V|Type de paramètre :|Plage, 0 à par. 26-31|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-34 Val. ret/ réf.bas.born. X42/5.

#### 26-31 Éch.max.U/born. X42/5

|Valeur par défaut :|10 V|Type de paramètre :|Plage, par. 26-30 à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique correspond à la valeur du signal de retour/de la référence minimale définie au paramètre 26-35 Val. ret/ réf.haut.born. X42/5.

#### 26-34 Val. ret/ réf.bas.born. X42/5

|Valeur par défaut :|0|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

![](../_img/p0582-16.png){width=701px}

<span id="page-583"></span>

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 26-30 Éch.min.U/born. X42/5.

26-35 Val. ret/ réf.haut.born. X42/5

|Valeur par défaut :|100|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie au paramètre 26-31 Éch.max.U/born. X42/5.

26-36 Tps filtre borne X42/5

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Il s’agit d’une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit sur la borne X42/5. Une valeur élevée de constante de temps améliore l’atténuation mais accroît le retard via le filtre.

#### 26-37 Zéro sign. born X42/5

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre permet d’activer la surveillance zéro signal, p. ex. lorsque l’entrée analogique est la commande du variateur, au lieu d’être utilisée comme système d’E/S décentralisé, tel qu’un système de gestion des bâtiments. En cas de réglage sur température et d’utilisation en tant que retour, régler l’unité sur Celsius ou Fahrenheit.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

## 6.26.6 26-4* Sortie ANA X42/7

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et de la fonction de sortie de la sortie analogique, borne X42/7.

#### 26-40 Sortie borne X42/7

|Valeur par défaut :<br>[0] Inactif|Type de paramètre :<br>Option|
|---|---|

<span id="page-584"></span>

|Process :|Tous les process|Indice de conversion :|–|
|---|---|---|---|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Règle la fonction de la borne X42/7 comme sortie de courant analogique.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Inactif|||
|[52]|MCO|||
|[86]|Capteur de pression 1|||
|[88]|Capteur de pression 2|||
|[93]|Capteur de pression 3|||
|[100]|Fréqu. sortie 0-100|0 à 100 Hz, (0 à 10 V)||
|[101]|Référence min-max|Référence minimale à référence maximale, (0 à 10 V).||
|[102]|Retour +200%|-200 % à +200 % du paramètre 3-03 Réf. max. (0 à 10 V)||
|[103]|Courant moteur 0-Imax|0 à courant maximum de l’onduleur ( paramètre 16-37 ImaxVLT ), (0<br>à 10 V).||
|[104]|Couple rel./limit|0 à limite de couple ( paramètre 4-16 Mode moteur limite couple ),<br>(0 à 10 V).||
|[105]|Couple rel./Evaluer|0 à couple moteur nominal, (0 à 10 V).||
|[106]|Puissance|0 à puissance nominale du moteur, (0 à 10 V).||
|[107]|Vitesse|0 à limite vitesse haute ( paramètre 4-13 Vit.mot., limite supér. [tr/<br>min] et paramètre 4-14 Vitesse moteur limite haute [Hz] ), (0-10 V).||
|[113]|Boucle fermée ét. 1|0 à 100 %, (0 à 10 V).||
|[114]|Boucle fermée ét. 2|0 à 100 %, (0 à 10 V).||
|[115]|Boucle fermée ét. 3|0 à 100 %, (0 à 10 V).||
|[117]|Shaft power|||
|[121]|Air pres. to flow|||
|[139]|Ctrl bus|0 à 100 %, (0 à 10 V).||
|[141]|Tempo. ctrl bus|0 à 100 %, (0 à 10 V).||
|[186]|Capteur de pression 4|||

26-41 Échelle min. borne X42/7

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X42/7, comme % du niveau maximal du signal. Par exemple, si 0 V (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 26-42 Échelle max. borne X42/7.

<span id="page-585"></span>

#### 26-42 Échelle max. borne X42/7

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X42/7. Régler la valeur à la valeur maximale pour le signal du tension de sortie. La sortie peut être mise à l’échelle pour donner une tension inférieure à 10 V à l’échelle totale ou égale à 10 V pour une sortie inférieure à 100 % de la valeur de signal maximum. Si 10 V est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 10 V. Si une tension comprise entre 0 et 10 V est requise comme sortie maximale, le pourcentage est calculé de la façon suivante :

c’est-à-dire

26-43 Ctrl par bus sortie borne X42/7

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau de la borne X42/7 si elle est contrôlée par le bus.

26-44 Tempo prédéfinie sortie borne X42/7

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau préréglé de la borne X42/7. Si un bus de terrain et une fonction de temporisation sont sélectionnés au paramètre 26-50 Sortie borne X42/9, la sortie est prédéfinie à ce niveau.

## 6.26.7 26-5* Sortie ANA X42/9

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et de la fonction de sortie de la sortie analogique, borne X42/9.

26-50 Sortie borne X42/9

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Règle la fonction de la borne X42/9 comme sortie de courant analogique.

<span id="page-586"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[52]|MCO||
|[86]|Capteur de pression 1||
|[88]|Capteur de pression 2||
|[93]|Capteur de pression 3||
|[100]|Fréqu. sortie 0-100|0 à 100 Hz, (0 à 10 V)|
|[101]|Référence min-max|Référence minimale à référence maximale, (0 à 10 V).|
|[102]|Retour +200%|-200 % à +200 % duparamètre 3-03 Réf. max.(0 à 10 V)|
|[103]|Courant moteur 0-Imax|0 à courant maximum de l’onduleur (paramètre 16-37 ImaxVLT), (0<br>à 10 V).|
|[104]|Couple rel./limit|0 à limite de couple (paramètre 4-16 Mode moteur limite couple),<br>(0 à 10 V).|
|[105]|Couple rel./Evaluer|0 à couple moteur nominal, (0 à 10 V).|
|[106]|Puissance|0 à puissance nominale du moteur, (0 à 10 V).|
|[107]|Vitesse|0 à limite vitesse haute (paramètre 4-13 Vit.mot., limite supér.<br>[tr/min]etparamètre 4-14 Vitesse moteur limite haute [Hz]), (0 à<br>10 V).|
|[113]|Boucle fermée ét. 1|0 à 100 %, (0 à 10 V).|
|[114]|Boucle fermée ét. 2|0 à 100 %, (0 à 10 V).|
|[115]|Boucle fermée ét. 3|0 à 100 %, (0 à 10 V).|
|[117]|Shaft power||
|[121]|Air pres. to flow||
|[139]|Ctrl bus|0 à 100 %, (0 à 10 V).|
|[141]|Tempo. ctrl bus|0 à 100 %, (0 à 10 V).|
|[186]|Capteur de pression 4||

26-51 Échelle min. borne X42/9

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X42/9, comme % du niveau maximal du signal. Par exemple, si 0 V (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 26-52 Échelle max. borne X42/9.

#### 26-52 Échelle max. borne X42/9

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|

<span id="page-587"></span>

|Type de données :<br>Int16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X42/9. Régler la valeur à la valeur maximale pour le signal du tension de sortie. La sortie peut être mise à l’échelle pour donner une tension inférieure à 10 V à l’échelle totale ou égale à 10 V pour une sortie inférieure à 100 % de la valeur de signal maximum. Si 10 V est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 10 V. Si une tension comprise entre 0 et 10 V est requise comme sortie maximale, le pourcentage est calculé de la façon suivante :

c’est-à-dire

26-53 Ctrl par bus sortie borne X42/9

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau de la borne X42/9 si elle est contrôlée par le bus.

#### 26-54 Tempo prédéfinie sortie borne X42/9

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau préréglé de la borne X42/9. Si un bus de terrain et une fonction de temporisation sont sélectionnés au paramètre 26-60 Sortie borne X42/11, la sortie est prédéfinie à ce niveau.

## 6.26.8 26-6* Sortie ANA X42/11

Ce groupe de paramètres contient des paramètres de configuration de la mise à l’échelle et des fonctions de sortie de la sortie analogique, borne X42/11.

#### 26-60 Sortie borne X42/11

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Régler la fonction de la borne X42/11 comme sortie de courant analogique.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[52]|MCO||
|[86]|Capteur de pression 1||
|[88]|Capteur de pression 2||

![](../_img/p0587-16.png){width=720px}

<span id="page-588"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[93]|Capteur de pression 3||
|[100]|Fréqu. sortie 0-100|0 à 100 Hz, (0 à 10 V)|
|[101]|Référence min-max|Référence minimale à référence maximale, (0 à 10 V).|
|[102]|Retour +200%|-200 % à +200 % duparamètre 3-03 Réf. max.(0 à 10 V)|
|[103]|Courant moteur 0-Imax|0 à courant maximum de l’onduleur (paramètre 16-37 ImaxVLT), (0<br>à 10 V).|
|[104]|Couple rel./limit|0 à limite de couple (paramètre 4-16 Mode moteur limite couple),<br>(0 à 10 V).|
|[105]|Couple rel./Evaluer|0 à couple moteur nominal, (0 à 10 V).|
|[106]|Puissance|0 à puissance nominale du moteur, (0 à 10 V).|
|[107]|Vitesse|0 à limite vitesse haute (paramètre 4-13 Vit.mot., limite supér.<br>[tr/min]etparamètre 4-14 Vitesse moteur limite haute [Hz]), (0 à<br>10 V).|
|[113]|Boucle fermée ét. 1|0 à 100 %, (0 à 10 V).|
|[114]|Boucle fermée ét. 2|0 à 100 %, (0 à 10 V).|
|[115]|Boucle fermée ét. 3|0 à 100 %, (0 à 10 V).|
|[117]|Shaft power||
|[121]|Air pres. to flow||
|[139]|Ctrl bus|0 à 100 %, (0 à 10 V).|
|[141]|Tempo. ctrl bus|0 à 100 %, (0 à 10 V).|
|[186]|Capteur de pression 4||

#### 26-61 Échelle min. borne X42/11

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X42/11, comme % du niveau maximal du signal. Par exemple, si 0 V (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 26-62 Échelle max. borne X42/11.

#### 26-62 Échelle max. borne X42/11

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-589"></span>

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X42/11. Régler la valeur à la valeur maximale pour le signal du tension de sortie. La sortie peut être mise à l’échelle pour donner une tension inférieure à 10 V à l’échelle totale ou égale à 10 V pour une sortie inférieure à 100 % de la valeur de signal maximum. Si 10 V est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 10 V. Si une tension comprise entre 0 et 10 V est requise comme sortie maximale, le pourcentage est calculé de la façon suivante :

c’est-à-dire

26-63 Ctrl par bus sortie borne X42/11

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau de la borne X42/11 si elle est contrôlée par le bus.

26-64 Tempo prédéfinie sortie borne X42/11

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau préréglé de la borne X42/11. Si un bus de terrain et une fonction de temporisation sont sélectionnés, la sortie est prédéfinie à ce niveau.
