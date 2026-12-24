# 6.8 Groupe de paramètres 6- E/S ana.

## 6.8.1 6-0* Mode E/S ana.

Les entrées analogiques peuvent être attribuées à la tension (0 à 10 V) ou à l’entrée de courant (0/4 à 20 mA).

**REMARQUE**

Les thermistances peuvent être raccordées à une entrée analogique ou digitale.

#### 6-00 Temporisation/60

|Valeur par défaut :|10 s|Type de paramètre :|Plage, 1 à 99 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Saisir la temporisation zéro signal en s. La temporisation zéro signal est active pour les entrées analogiques, c’est-à-dire la borne 53 ou 54, utilisées en référence ou en retour. Si la valeur du signal de référence associée à l’entrée de courant sélectionnée passe en dessous de 50 % de la valeur définie aux :

- Paramètre 6-10 Ech.min.U/born.53

- Paramètre 6-12 Ech.min.I/born.53

- Paramètre 6-20 Ech.min.U/born.54

- Paramètre 6-22 Ech.min.I/born.54

pendant une durée supérieure à celle définie au paramètre 6-00 Temporisation/60, la fonction sélectionnée au paramètre 6-01 Fonction/ Tempo60 est activée.

#### 6-01 Fonction/Tempo60

|Valeur par défaut :<br>[0] Inactif|Type de paramètre :<br>Option|
|---|---|

<span id="page-195"></span>

|Process :|Tous les process|Indice de conversion :|–|
|---|---|---|---|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction de temporisation. Si le signal d’entrée sur les bornes 53 ou 54 est inférieur à 50 % de la valeur des :

- Paramètre 6-10 Ech.min.U/born.53

- Paramètre 6-12 Ech.min.I/born.53

- Paramètre 6-20 Ech.min.U/born.54

- Paramètre 6-22 Ech.min.I/born.54

pendant une durée définie au paramètre 6-00 Temporisation/60, la fonction définie au paramètre 6-01 Fonction/Tempo60 est activée. Si plusieurs temporisations se produisent simultanément, le variateur établit l’ordre suivant entre les fonctions de temporisation :

- Paramètre 6-01 Fonction/Tempo60

- Paramètre 8-04 Contrôle Fonct.dépas.tps

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Gel sortie|Gel à la valeur actuelle.|
|[2]|Arrêt|Passage à l’arrêt.|
|[3]|Jogging|Passage à la vitesse de jogging.|
|[4]|Vitesse max.|Passage à la vitesse maximale.|
|[5]|Arrêt et alarme|Passage à l’arrêt suivi d’une alarme.|
|[30]|Warning only||

#### 6-02 Fonction/tempo60 mode incendie

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction de temporisation quand le mode incendie est actif. La fonction définie dans ce paramètre est activée si le signal d’entrée sur les entrées analogiques est inférieur à 50 % de la valeur basse pendant une durée définie au paramètre 6-00 Temporisation/60.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Gel sortie|Gel à la valeur actuelle.|
|[2]|Arrêt|Passage à l’arrêt.|
|[3]|Jogging|Passage à la vitesse de jogging.|
|[4]|Vitesse max.|Passage à la vitesse maximale.|

## 6.8.2 6-1* Entrée ANA 1

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 1 (borne 53).

<span id="page-196"></span>

![](../_img/p0196-01.png){width=682px}

*Illustration 53: Entrée ANA 1*

#### 6-10 Ech.min.U/born.53

|Valeur par défaut :|0,07 V|Type de paramètre :|Plage, 0 à par. 6-11 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de tension basse. Cette valeur de mise à l’échelle doit correspondre à la valeur de référence minimale définie au paramètre 6-14 Val.ret./Réf.bas.born.53 .

#### 6-11 Ech.max.U/born.53

|Valeur par défaut :|10 V|Type de paramètre :|Plage, par. 6-10 V à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique doit correspondre à la valeur de retour de référence haute définie au paramètre 6-15 Val.ret./Réf.haut.born.53.

#### 6-12 Ech.min.I/born.53

|Valeur par défaut :|4 mA|Type de paramètre :|Plage, 0-par. 6-13 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-5|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de courant faible. Ce signal de référence doit correspondre à la valeur de référence minimale définie au paramètre 3-02 Référence minimale. Régler la valeur au-dessus de 2 mA pour activer la fonction de temporisation zéro signal au paramètre 6-01 Fonction/tempo60.

#### 6-13 Ech.max.I/born.53

|Valeur par défaut :|20 mA|Type de paramètre :|Plage, par. 6-12 mA à 20 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-5|

<span id="page-197"></span>

|Type de données :<br>Int16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Saisir la valeur de courant haut correspondant à la valeur de référence/signal de retour haut définie au paramètre 6-15 Val.ret./ Réf.haut.born.53 .

#### 6-14 Val.ret./Réf.bas.born.53

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur de basse tension/courant faible définie au paramètre 6-10 Ech.min.U/born.53 et au paramètre 6-12 Ech.min.I/born.53.

#### 6-15 Val.ret./Réf.haut.born.53

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur de retour de référence maximale définie au paramètre 6-11 Ech.max.U/born.53 et au paramètre 6-13 Ech.max.I/born.53.

#### 6-16 Const.tps.fil.born.53

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Cette constante est une constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre qui permet de supprimer le bruit électrique sur la borne 53. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

#### 6-17 Zéro signal borne 53

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-198"></span>

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (si elles sont utilisées pour alimenter un système de gestion des bâtiments avec des données et ne font pas partie de fonctions de commande liées au variateur).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

## 6.8.3 6-2* Entrée ANA 2

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 2 (borne 54).

#### 6-20 Ech.min.U/born.54

|Valeur par défaut :|0,07 V|Type de paramètre :|Plage, 0 à par. 6-21 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension basse. La valeur de mise à l’échelle de l’entrée analogique doit correspondre à la valeur de la référence minimale définie au paramètre 3-02 Référence minimale.

#### 6-21 Ech.max.U/born.54

|Valeur par défaut :|10 V|Type de paramètre :|Plage, par. 6-20 V à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de tension élevée. Cette valeur de mise à l’échelle de l’entrée analogique doit correspondre à la valeur de retour de référence haute définie au paramètre 6-25 Val.ret./Réf.haut.born.54.

#### 6-22 Ech.min.I/born.54

|Valeur par défaut :|4 mA|Type de paramètre :|Plage, 0 à par. 6-23 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-5|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de courant faible. Ce signal de référence doit correspondre à la valeur de référence minimale définie au paramètre 3-02 Référence minimale. Saisir la valeur au-dessus de 2 mA pour activer la fonction de temporisation zéro signal au paramètre 6-01 Fonction/ tempo60.

#### 6-23 Ech.max.I/born.54

|Valeur par défaut :|20 mA|Type de paramètre :|Plage, par. 6-22 mA à 20 mA|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-5|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-199"></span>

Saisir la valeur de courant haut correspondant à la valeur de retour de référence haute définie au paramètre 6-25 Val.ret./ Réf.haut.born.54.

#### 6-24 Val.ret./Réf.bas.born.54

|Valeur par défaut :|0|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur du signal de retour de la référence minimale définie au paramètre 3-02 Référence minimale.

#### 6-25 Val.ret./Réf.haut.born.54

|Valeur par défaut :|100|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de mise à l’échelle de l’entrée analogique qui correspond à la valeur du signal de retour de la référence maximale définie au paramètre 3-03 Réf. max.

#### 6-26 Const.tps.fil.born.54

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Cette constante est une constante de tps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne 54. Une valeur élevée améliore l’atténuation mais accroît aussi le retard via le filtre.

#### 6-27 Zéro signal borne 54

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (si elles sont utilisées pour alimenter un système de gestion des bâtiments avec des données et ne font pas partie de fonctions de commande liées au variateur).

<span id="page-200"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

## 6.8.4 6-3* Analog Input 3 General Purpose I/O MCB 101

Utiliser les paramètres de ce groupe de paramètres pour configurer la mise à l’échelle et les limites de l’entrée analogique 3 (X30/11) dans le VLT® General Purpose I/O MCB 101.

#### 6-30 Ech.min.U/born. X30/11

|Valeur par défaut :|0,07 V|Type de paramètre :|Plage, 0 à par. 6-31 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Règle la valeur de mise à l’échelle de l’entrée analogique pour qu’elle corresponde à la valeur de retour de référence basse (définie au paramètre 6-34 Val.ret./Réf.bas.born.X30/11).

#### 6-31 Ech.max.U/born. X30/11

|Valeur par défaut :|10 V|Type de paramètre :|Plage, par. 6-30 V à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Règle la valeur de mise à l’échelle de l’entrée analogique pour qu’elle corresponde à la valeur de retour de référence haute (définie au paramètre 6-35 Val.ret./Réf.haut.born.X30/11).

#### 6-34 Val. ret./Réf.bas.born.X30/11

|Valeur par défaut :|0|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Règle la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de basse tension (définie au paramètre 6-30 Ech.min.U/born. X30/11).

#### 6-35 Val. ret./Réf.haut.born.X30/11

|Valeur par défaut :|100|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Définit la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension (définie au paramètre 6-31 Ech.max.U/born. X30/11.

<span id="page-201"></span>

#### 6-36 Constante tps filtre borne X30/11

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X30/11. Une valeur élevée améliore l’atténuation mais accroît aussi le retard via le filtre.

#### 6-37 Zéro sign. born X30/11

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (lorsqu’une sortie analogique ne remplit aucune fonction de commande, mais alimente un appareil de stockage de données).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

## 6.8.5 6-4* Entrée ANA X30/12

Utiliser les paramètres de ce groupe pour configurer la mise à l’échelle et les limites de l’entrée analogique 4 (X30/12) dans le VLT® General Purpose I/O MCB 101.

#### 6-40 Ech.min.U/born. X30/12

|Valeur par défaut :|0,07 V|Type de paramètre :|Plage, 0 à par. 6-41 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Règle la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur du signal de retour de la référence basse définie au paramètre 6-44 Val. ret./Réf.bas.born.X30/12.

#### 6-41 Ech.max.U/born. X30/12

|Valeur par défaut :|10 V|Type de paramètre :|Plage, par. 6-40 V à 10 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-202"></span>

Règle la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur du signal de retour de la référence haute définie au paramètre 6-45 Val. ret./Réf.haut.born.X30/12 .

#### 6-44 Val. ret./Réf.bas.born.X30/12

|Valeur par défaut :|0|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Règle la valeur de mise à l’échelle de la sortie analogique de manière à ce qu’elle corresponde à la valeur de basse tension définie au paramètre 6-40 Ech.min.U/born. X30/12.

#### 6-45 Val. ret./Réf.haut.born.X30/12

|Valeur par défaut :|100|Type de paramètre :|Plage, -999999,999 à<br>999999,999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Définit la valeur de mise à l’échelle de l’entrée analogique de manière à ce qu’elle corresponde à la valeur de haute tension définie au paramètre 6-41 Ech.max.U/born. X30/12.

#### 6-46 Constante tps filtre borne X30/12

|Valeur par défaut :|0,005 s|Type de paramètre :|Plage, 0,005 à 10 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X30/12. Une valeur élevée améliore l’atténuation mais accroît aussi le retard via le filtre.

#### 6-47 Zéro sign. born X30/12

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (lorsqu’une sortie analogique ne remplit aucune fonction de commande, mais alimente un appareil de stockage de données).

<span id="page-203"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

## 6.8.6 6-5* Sortie ANA 1

Paramètres de configuration de la mise à l’échelle et des limites de la sortie analogique 1 (borne 43). Les sorties analogiques sont des sorties de courant de 0/4-20 mA. La borne commune (borne 39) correspond à la même borne et au même potentiel électrique que la connexion commune digitale et commune analogique. La résolution sur la sortie analogique est de 12 bits.

#### 6-50 S.born.42

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Les valeurs de réglage de la référence minimale se trouvent dans le paramètre 3-02 Référence minimale en boucle ouverte et dans le paramètre 20-13 Réf./retour minimum en boucle fermée. Les valeurs de référence maximale pour la boucle ouverte se trouvent dans le paramètre 3-03 Réf. max. et pour la boucle fermée, dans le paramètre 20-12 Maximum Reference/Feedb.

Sélectionner la fonction de la borne 42 comme sortie de courant analogique. En fonction de la sélection, la sortie est comprise entre 0 et 20 mA ou 4 et 20 mA. La valeur du courant peut être consultée sur le LCP au paramètre 16-65 Sortie ANA 42 [ma].

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif|Absence de signal sur la sortie analogique.|
|[52]|MCO||
|[53]|MCO 4–20mA||
|[86]|Capteur de pression 1||
|[87]|Capteur de pression 1 (4–20 mA)||
|[88]|Capteur de pression 2||
|[89]|Capteur de pression 2 (4–20 mA)||
|[93]|Capteur de pression 3||
|[94]|Capteur de pression 3 (4–20 mA)||
|[100]|Fréquence de sortie|0 Hz = 0 mA ; 100 Hz = 20 mA.|
|[101]|Référence|Paramètre 3-00 Reference Range [-Max-Max]0 % = 0 mA ; 100 % =<br>20 mA|
|||Paramètre 3-00 Reference Range [-Max-Max]-100 % = 0 mA ; 0 %<br>= 10 mA ; +100 % = 20 mA.|
|[102]|Retour|-200 % à +200 % duparamètre 20-14 Réf./retour maximum,<br>(0-20 mA).|

<span id="page-204"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[103]|Courant moteur 0-IMAX|La valeur provient duparamètre 16-37 ImaxVLT. Le courant max.<br>de l’onduleur (160 % du courant nominal) est égal à 20 mA.<br>**Exemple :**courant nominal de l’onduleur (11 kW) = 24 A. 160 % =<br>38,4 A. Courant nominal du moteur = 22 A. Affichage 11,46 mA.<br>Lorsque le courant nominal du moteur est égal à 20 mA, le<br>réglage de la sortie auparamètre 6-52 Echelle max s.born.42est le<br>suivant :|
|[104]|Couple 0-Tlim|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[105]|Couple 0-Tnom|Le couple dépend du réglage du couple moteur.|
|[106]|Puissance (0–Pnom)|Provient duparamètre 1-20 Puissance moteur [kW].|
|[107]|Vitesse|Provient duparamètre 3-03 Réf. max. 20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[113]|Boucle fermée ét. 1|0 à 100 % (0 à 20 mA)|
|[114]|Boucle fermée ét. 2|0 à 100 % (0 à 20 mA)|
|[115]|Boucle fermée ét. 3|0 à 100 % (0 à 20 mA)|
|[117]|Shaft power||
|[118]|Shaft power 4–20 mA||
|[121]|Air pres. to flow||
|[122]|Air pres. to flow||
|[130]|Frq.sortie max4-20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|
|[131]|Référence 4-20 mA|Paramètre 3-00 Reference Range [-Max-Max]0 % = 4 mA ; 100 % =<br>20 mA|
|||Paramètre 3-00 Reference Range [-Max-Max]-100 % = 4 mA ; 0 %<br>= 12 mA ; +100 % = 20 mA.|
|[132]|Retour 4-20 mA|-200 % à +200 % duparamètre 20-14 Réf./retour maximum|
|[133]|Courant mot. 4-20 mA|La valeur provient duparamètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à 16 mA.<br>Exemple : Courant normal de l’onduleur (11 kW) = 24 A. 160 % =<br>38,4 A. Courant normal du moteur = 22 A. Affichage 13,17 mA.|
|||Si le courant nominal du moteur est égal à 20 mA, le réglage de la<br>sortie auparamètre 6-52 Echelle max s.born.42est le suivant :|
|[134]|Lim% couple 4-20mA|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[135]|Nom% couple4-20mA|Le réglage du couple dépend de celui du couple moteur.|
|[136]|Puissance 4-20 mA|Provient duparamètre 1-20 Puissance moteur [kW].|

<span id="page-205"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[137]|Vit. 4-20 mA|Provient duparamètre 3-03 Réf. max.20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[139]|Ctrl bus|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|
|[140]|Ctrl bus 4-20 mA|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|
|[141]|Tempo. ctrl bus|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[142]|Tempo. ctrl bus 4-20|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[143]|BCL CL 1 4-20 mA|0 à 100 %|
|[144]|BCL CL 2 4-20 mA|0 à 100 %|
|[145]|BCL CL 3 4-20 mA|0 à 100 %|
|[184]|Mirror AI53 mA||
|[185]|Mirror AI54 mA||
|[186]|Capteur de pression 4||
|[187]|Capteur de pression 4 (4-20 mA)||
|[210]|Sensorless signal||

#### 6-51 Echelle min s.born.42

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mise à l’échelle de la valeur minimale de sortie (0 ou 4 mA) du signal analogique à la borne 42. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière de la variable sélectionnée dans le paramètre 6-50 S.born.42.

#### 6-52 Echelle max s.born.42

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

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

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau de la sortie 42 si contrôlée par le bus.

#### 6-54 Tempo préréglée sortie born. 42

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 100 %|
|---|---|

<span id="page-208"></span>

|Process :|1 process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau préréglé de la sortie 42. Si une fonction de temporisation est sélectionnée au paramètre 6-50 S.born.42, la sortie est prédéfinie à ce niveau en cas de temporisation du bus de terrain.

#### 6-55 Filtre sortie ANA

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les paramètres d’affichage suivants sélectionnés au paramètre 6-50 S.born.42 ont un filtre sélectionné lorsque le paramètre 6-55 Filtre sortie ANA est activé.

**Tableau 33: Paramètres d’affichage**

|**Sélection**|**0-20 mA**||**4-20 mA**|
|---|---|---|---|
|Courant moteur (Imax)|[103]||[133]|
|Couple rel./limit (0–Tlim)|[104]||[134]|
|Couple rel./Evaluer (0–Tnom)|[105]||[135]|
|Puissance (0–Pnom)|[106]||[136]|
|Vitesse (0–Vitessemax)|[107]||[137]|
|**Option**<br>**Nom**||**Description**||
|[0]*<br>Inactif||Filtre inactif||
|[1]<br>Actif||Filtre actif||

## 6.8.7 6-6* Sortie ANA 2 MCB 101

Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La borne commune (borne X30/8) correspond à la même borne et au même potentiel électrique que la communication commune analogique. La résolution sur la sortie analogique est de 12 bits.

#### 6-60 Sortie borne X30/8

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner la fonction de la borne X30/8 comme sortie de courant analogique.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Absence de signal sur la sortie analogique.|
|[52]|MCO||
|[53]|MCO 4–20mA||

![](../_img/p0208-14.png){width=701px}

<span id="page-209"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[86]|Capteur de pression 1||
|[87]|Capteur de pression 1 (4–20 mA)||
|[88]|Capteur de pression 2||
|[89]|Capteur de pression 2 (4–20 mA)||
|[93]|Capteur de pression 3||
|[94]|Capteur de pression 3 (4–20 mA)||
|[100]|Fréquence de sortie|0 Hz = 0 mA ; 100 Hz = 20 mA.|
|[101]|Référence|Paramètre 3-00 Reference Range [-Max-Max]0 % = 0 mA ; 100 % =<br>20 mA|
|||Paramètre 3-00 Reference Range [-Max-Max]-100 % = 0 mA ; 0 %<br>= 10 mA ; +100 % = 20 mA.|
|[102]|Retour|-200 % à +200 % duparamètre 20-14 Réf./retour maximum,<br>(0-20 mA).|
|[103]|Courant moteur 0-IMAX|La valeur provient duparamètre 16-37 ImaxVLT. Le courant max.<br>de l’onduleur (160 % du courant nominal) est égal à 20 mA.<br>**Exemple :**courant nominal de l’onduleur (11 kW) = 24 A. 160 % =<br>38,4 A. Courant nominal du moteur = 22 A. Affichage 11,46 mA.<br>Lorsque le courant nominal du moteur est égal à 20 mA, le<br>réglage de la sortie auparamètre 6-52 Echelle max s.born.42est le<br>suivant :|
|[104]|Couple 0-Tlim|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[105]|Couple 0-Tnom|Le couple dépend du réglage du couple moteur.|
|[106]|Puissance (0–Pnom)|Provient duparamètre 1-20 Puissance moteur [kW].|
|[107]|Vitesse|Provient duparamètre 3-03 Réf. max. 20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[113]|Boucle fermée ét. 1|0 à 100 % (0 à 20 mA)|
|[114]|Boucle fermée ét. 2|0 à 100 % (0 à 20 mA)|
|[115]|Boucle fermée ét. 3|0 à 100 % (0 à 20 mA)|
|[117]|Shaft power||
|[118]|Shaft power 4–20 mA||
|[121]|Air pres. to flow||
|[122]|Air pres. to flow||
|[130]|Frq.sortie max4-20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|
|[131]|Référence 4-20 mA|Paramètre 3-00 Reference Range [-Max-Max]0 % = 4 mA ; 100 % =<br>20 mA|
|||Paramètre 3-00 Reference Range [-Max-Max]-100 % = 4 mA ; 0 %<br>= 12 mA ; +100 % = 20 mA.|

![](../_img/p0209-02.png){width=720px}

<span id="page-210"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[132]|Retour 4-20 mA|-200 % à +200 % duparamètre 20-14 Réf./retour maximum|
|[133]|Courant mot. 4-20 mA|La valeur provient duparamètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à 16 mA.<br>Exemple : Courant normal de l’onduleur (11 kW) = 24 A. 160 % =<br>38,4 A. Courant normal du moteur = 22 A. Affichage 13,17 mA.|
|||Si le courant nominal du moteur est égal à 20 mA, le réglage de la<br>sortie auparamètre 6-52 Echelle max s.born.42est le suivant :|
|[134]|Lim% couple 4-20mA|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[135]|Nom% couple4-20mA|Le réglage du couple dépend de celui du couple moteur.|
|[136]|Puissance 4-20 mA|Provient duparamètre 1-20 Puissance moteur [kW].|
|[137]|Vit. 4-20 mA|Provient duparamètre 3-03 Réf. max.20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[139]|Ctrl bus|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|
|[140]|Ctrl bus 4-20 mA|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|
|[141]|Tempo. ctrl bus|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[142]|Tempo. ctrl bus 4-20|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[143]|Ext. CL 1 4-20 mA|0 à 100 %|
|[144]|Ext. CL 2 4-20 mA|0 à 100 %|
|[145]|Ext. CL 3 4-20 mA|0 à 100 %|
|[184]|Mirror AI53 mA||
|[185]|Mirror AI54 mA||
|[186]|Capteur de pression 4||
|[187]|Capteur de pression 4 (4-20 mA)||
|[210]|Sensorless signal||

6-61 Mise échelle min. borne X30/8

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

![](../_img/p0210-04.png){width=701px}

<span id="page-211"></span>

Mettre à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X30/8. Mettre à l’échelle la valeur min. comme % de la valeur max. du signal. Par exemple, saisir la valeur 25 % si la sortie doit être 0 mA à 25 % de la valeur maximale de sortie. La valeur ne peut jamais être supérieure au réglage correspondant du paramètre 6-62 Mise échelle max. borne X30/8 si la valeur est inférieure à 100 %. Ce paramètre est actif lorsque le VLT® General Purpose I/O MCB 101 est installé sur le variateur.

#### 6-62 Mise échelle max. borne X30/8

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X30/8. Mettre la valeur à l’échelle selon la valeur maximale souhaitée pour le signal du courant de sortie. La sortie peut être mise à l’échelle pour donner un courant inférieur à 20 mA à l’échelle totale ou égal à 20 mA pour une sortie inférieure à 100 % pour la valeur de signal maximale. Si 20 mA est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 20 mA. Si un courant compris entre 4 et 20 mA est requis comme sortie maximale (100 %), la valeur du pourcentage est calculée de la façon suivante : 20 mA/courant maximal souhaité x 100 %

#### 6-63 Ctrl par bus sortie borne X30/8

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau de la sortie X30/8 si contrôlée par le bus.

6-64 Tempo prédéfinie sortie borne X30/8

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau préréglé de la sortie X30/8. Si une fonction de temporisation est sélectionnée au paramètre 6-60 Sortie borne X30/8, la sortie est prédéfinie à ce niveau en cas de temporisation du bus de terrain.

## 6.8.8 6-7* Sortie ANA 3 MCB 113

Paramètres de configuration de la mise à l’échelle et des limites de la sortie analogique 3, bornes X45/1 et X45/2. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur les sorties analogiques est de 11 bits.

#### 6-70 Sortie borne X45/1

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

![](../_img/p0211-15.png){width=720px}

<span id="page-212"></span>

Sélectionner la fonction de la borne X45/1 comme sortie de courant analogique.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Absence de signal sur la sortie analogique.|
|[52]|MCO||
|[53]|MCO 4–20mA||
|[86]|Capteur de pression 1||
|[87]|Capteur de pression 1 (4–20 mA)||
|[88]|Capteur de pression 2||
|[89]|Capteur de pression 2 (4–20 mA)||
|[93]|Capteur de pression 3||
|[94]|Capteur de pression 3 (4–20 mA)||
|[100]|Fréquence de sortie|0 Hz = 0 mA ; 100 Hz = 20 mA.|
|[101]|Référence|Paramètre 3-00 Reference Range [-Max-Max]0 % = 0 mA ; 100 % =<br>20 mA|
|||Paramètre 3-00 Reference Range [-Max-Max]-100 % = 0 mA ; 0 %<br>= 10 mA ; +100 % = 20 mA.|
|[102]|Retour|-200 % à +200 % duparamètre 20-14 Réf./retour maximum,<br>(0-20 mA).|
|[103]|Courant moteur 0-IMAX|La valeur provient duparamètre 16-37 ImaxVLT. Le courant max.<br>de l’onduleur (160 % du courant nominal) est égal à 20 mA.<br>**Exemple :**courant nominal de l’onduleur (11 kW) = 24 A.<br>160 % = 38,4 A. Courant nominal du moteur = 22 A. Affichage<br>11,46 mA.|
|||Lorsque le courant nominal du moteur est égal à 20 mA, le<br>réglage de la sortie auparamètre 6-52 Echelle max s.born.42est le<br>suivant:|
|[104]|Couple 0-Tlim|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[105]|Couple 0-Tnom|Le couple dépend du réglage du couple moteur.|
|[106]|Puissance (0–Pnom)|Provient duparamètre 1-20 Puissance moteur [kW].|
|[107]|Vitesse|Provient duparamètre 3-03 Réf. max. 20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[113]|Boucle fermée ét. 1|0 à 100 % (0 à 20 mA)|
|[114]|Boucle fermée ét. 2|0 à 100 % (0 à 20 mA)|
|[115]|Boucle fermée ét. 3|0 à 100 % (0 à 20 mA)|
|[117]|Shaft power||
|[118]|Shaft power 4–20 mA||
|[121]|Air pres. to flow||
|[122]|Air pres. to flow||
|[130]|Frq.sortie max4-20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|

<span id="page-213"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[131]|Référence 4-20 mA|Paramètre 3-00 Reference Range [-Max-Max]0 % = 4 mA ; 100 % =<br>20 mA|
|||Paramètre 3-00 Reference Range [-Max-Max]-100 % = 4 mA ; 0 %<br>= 12 mA ; +100 % = 20 mA.|
|[132]|Retour 4-20 mA|-200 % à +200 % duparamètre 20-14 Réf./retour maximum|
|[133]|Courant mot. 4-20 mA|La valeur provient duparamètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à<br>16 mA. Exemple : Courant normal de l’onduleur (11 kW) = 24 A.<br>160 % = 38,4 A. Courant normal du moteur = 22 A. Affichage<br>13,17 mA.|
|||Si le courant nominal du moteur est égal à 20 mA, le réglage<br>de la sortie auparamètre 6-52 Echelle max s.born.42est le<br>suivant:|
|[134]|Lim% couple 4-20mA|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[135]|Nom% couple4-20mA|Le réglage du couple dépend de celui du couple moteur.|
|[136]|Puissance 4-20 mA|Provient duparamètre 1-20 Puissance moteur [kW].|
|[137]|Vit. 4-20 mA|Provient duparamètre 3-03 Réf. max.20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[139]|Ctrl bus|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|
|[140]|Ctrl bus 4-20 mA|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|
|[141]|Tempo. ctrl bus|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[142]|Tempo. ctrl bus 4-20|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[143]|Ext. CL 1 4-20 mA|0 à 100 %|
|[144]|Ext. CL 2 4-20 mA|0 à 100 %|
|[145]|Ext. CL 3 4-20 mA|0 à 100 %|
|[184]|Mirror AI53 mA||
|[185]|Mirror AI54 mA||
|[186]|Capteur de pression 4||
|[187]|Capteur de pression 4 (4-20 mA)||
|[210]|Sensorless signal||

6-71 Mise échelle min. s.born.X45/1

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 200 %|
|---|---|

<span id="page-214"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mettre à l’échelle la valeur min. de sortie du signal analogique sélectionné à la borne X45/1, comme % de la valeur max. du signal. P. ex. si 0 mA (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, programmer 25 %. Les valeurs de mise à l’échelle jusqu’à 100 % ne peuvent jamais dépasser le réglage correspondant du paramètre 6-72 Mise échelle max. s.born.X45/1.

#### 6-72 Mise échelle max. s.born.X45/1

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X45/1. Régler la valeur à la valeur maximale pour le signal du courant de sortie. La sortie peut être mise à l’échelle pour donner un courant inférieur à 20 mA à l’échelle totale ou égal à 20 mA pour une sortie inférieure à 100 % pour la valeur de signal maximale. Si 20 mA est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 20 mA. Si un courant compris entre 4 et 20 mA est requis comme sortie maximale (100 %), la valeur du pourcentage est calculée de la façon suivante (exemple dans lequel la sortie max. requise est 10 mA) :

#####=

![](../_img/p0214-07.png){width=682px}

**Illustration 58: Échelle maximale de sortie**

#### 6-73 Ctrl par bus borne X45/1

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau de la sortie analogique 3 (borne X45/1) si contrôlée par le bus.

#### 6-74 Tempo prédéfinie sortie borne X45/1

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|

![](../_img/p0214-14.png){width=701px}

<span id="page-215"></span>

|Type de données :<br>Uint16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Maintient le niveau préréglé de la sortie analogique 3 (borne X45/1). S’il y a une temporisation du bus de terrain et si une fonction de temporisation est sélectionnée dans le paramètre 6-70 Sortie borne X45/1, la sortie est prédéfinie à ce niveau.

## 6.8.9 6-8* Sortie ANA 4 MCB 113

Paramètres de configuration de mise à l’échelle et limites de la sortie analogique 4, bornes X45/3 et X45/4. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur la sortie analogique est de 11 bits.

#### 6-80 Sortie borne X45/3

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction de la borne X45/3 comme sortie de courant analogique.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Absence de signal sur la sortie analogique.|
|[52]|MCO||
|[53]|MCO 4–20mA||
|[86]|Capteur de pression 1||
|[87]|Capteur de pression 1 (4–20 mA)||
|[88]|Capteur de pression 2||
|[89]|Capteur de pression 2 (4–20 mA)||
|[93]|Capteur de pression 3||
|[94]|Capteur de pression 3 (4–20 mA)||
|[100]|Fréquence de sortie|0 Hz = 0 mA ; 100 Hz = 20 mA.|
|[101]|Référence|Paramètre 3-00 Reference Range [-Max-Max]0 % = 0 mA ; 100 % =<br>20 mA|
|||Paramètre 3-00 Reference Range [-Max-Max]-100 % = 0 mA ; 0 %<br>= 10 mA ; +100 % = 20 mA.|
|[102]|Retour|-200 % à +200 % duparamètre 20-14 Réf./retour maximum,<br>(0-20 mA).|
|[103]|Courant moteur 0-IMAX|La valeur provient duparamètre 16-37 ImaxVLT. Le courant max.<br>de l’onduleur (160 % du courant nominal) est égal à 20 mA.<br>**Exemple :**courant nominal de l’onduleur (11 kW) = 24 A. 160 % =<br>38,4 A. Courant nominal du moteur = 22 A. Affichage 11,46 mA.<br>Lorsque le courant nominal du moteur est égal à 20 mA, le<br>réglage de la sortie auparamètre 6-52 Echelle max s.born.42est le<br>suivant :|

![](../_img/p0215-09.png){width=720px}

<span id="page-216"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[104]|Couple 0-Tlim|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[105]|Couple 0-Tnom|Le couple dépend du réglage du couple moteur.|
|[106]|Puissance (0–Pnom)|Provient duparamètre 1-20 Puissance moteur [kW].|
|[107]|Vitesse|Provient duparamètre 3-03 Réf. max. 20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[113]|Boucle fermée ét. 1|0 à 100 % (0 à 20 mA)|
|[114]|Boucle fermée ét. 2|0 à 100 % (0 à 20 mA)|
|[115]|Boucle fermée ét. 3|0 à 100 % (0 à 20 mA)|
|[117]|Shaft power||
|[118]|Shaft power 4–20 mA||
|[121]|Air pres. to flow||
|[122]|Air pres. to flow||
|[130]|Frq.sortie max4-20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|
|[131]|Référence 4-20 mA|Paramètre 3-00 Reference Range [-Max-Max]0 % = 4 mA ; 100 % =<br>20 mA<br>Paramètre 3-00 Reference Range [-Max-Max]-100 % = 4 mA ; 0 %<br>= 12 mA ; +100 % = 20 mA.|
|[132]|Retour 4-20 mA|-200 % à +200 % duparamètre 20-14 Réf./retour maximum|
|[133]|Courant mot. 4-20 mA|La valeur provient duparamètre 16-37 ImaxVLT. Le courant<br>max. de l’onduleur (160 % du courant nominal) est égal à 16 mA.<br>Exemple : Courant normal de l’onduleur (11 kW) = 24 A. 160 % =<br>38,4 A. Courant normal du moteur = 22 A. Affichage 13,17 mA.<br>Si le courant nominal du moteur est égal à 20 mA, le réglage de la<br>sortie auparamètre 6-52 Echelle max s.born.42est le suivant :|
|[134]|Lim% couple 4-20mA|Le réglage du couple est associé auparamètre 4-16 Mode moteur<br>limite couple.|
|[135]|Nom% couple4-20mA|Le réglage du couple dépend de celui du couple moteur.|
|[136]|Puissance 4-20 mA|Provient duparamètre 1-20 Puissance moteur [kW].|
|[137]|Vit. 4-20 mA|Provient duparamètre 3-03 Réf. max.20 mA = valeur du<br>paramètre 3-03 Réf. max.|
|[139]|Ctrl bus|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|
|[140]|Ctrl bus 4-20 mA|Valeur de sortie définie à partir des données du bus de terrain.<br>La sortie s’exécute indépendamment des fonctions internes du<br>variateur.|

<span id="page-217"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[141]|Tempo. ctrl bus|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[142]|Tempo. ctrl bus 4-20|Leparamètre 4-54 Avertis. référence bassedéfinit le<br>comportement de la sortie analogique en cas de temporisation du<br>bus de terrain.|
|[143]|Ext. CL 1 4-20 mA|0 à 100 %|
|[144]|Ext. CL 2 4-20 mA|0 à 100 %|
|[145]|Ext. CL 3 4-20 mA|0 à 100 %|
|[184]|Mirror AI53 mA||
|[185]|Mirror AI54 mA||
|[186]|Capteur de pression 4||
|[187]|Capteur de pression 4 (4-20 mA)||
|[210]|Sensorless signal||

#### 6-81 Mise échelle min. s.born.X45/3

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Met à l’échelle la valeur minimale de sortie du signal analogique sélectionné à la borne X45/3. Mettre à l’échelle la valeur minimale sous forme de pourcentage de la valeur de signal maximale, p. ex. 0 mA (ou 0 Hz) est requis à 25 % de la valeur de sortie maximale, par conséquent la valeur 25 % est programmée. La valeur ne peut jamais être supérieure au réglage correspondant du paramètre 6-82 Mise échelle max. s.born.X45/3 si la valeur est inférieure à 100 %. Ce paramètre est actif lorsque le VLT® Extended Relay Card MCB 113 est installé sur le variateur.

#### 6-82 Mise échelle max. s.born.X45/3

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Mettre à l’échelle la valeur maximale de sortie du signal analogique sélectionné à la borne X45/3. Régler la valeur à la valeur maximale pour le signal du courant de sortie. La sortie peut être mise à l’échelle pour donner un courant inférieur à 20 mA à l’échelle totale ou égal à 20 mA pour une sortie inférieure à 100 % pour la valeur de signal maximale. Si 20 mA est le courant de sortie requis pour une valeur comprise entre 0 et 100 % de la sortie à l’échelle totale, programmer la valeur du pourcentage dans le paramètre, à savoir 50 % = 20 mA. Si un courant compris entre 4 et 20 mA est requis comme sortie maximale (100 %), la valeur du pourcentage est calculée de la façon suivante (exemple dans lequel la sortie max. requise est 10 mA) :
=

<span id="page-218"></span>

#### 6-83 Ctrl par bus borne X45/3

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau de la sortie analogique 4 (borne X45/3) si contrôlée par le bus.

6-84 Tempo prédéfinie sortie borne X45/3

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Maintient le niveau préréglé de la sortie 4 (X45/3). En cas de dépassement de perte de temporisation du bus de terrain et si une fonction de dépassement de temporisation est sélectionnée au paramètre 6-80 Sortie borne X45/3, la sortie est prédéfinie à ce niveau.
