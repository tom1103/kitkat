# 6.6 Groupe de paramètres 4- Limites/avertis.

## 6.6.1 4-1* Limites moteur

Définir les limites de couple, courant et vitesse du moteur ainsi que la réaction du variateur lorsque les limites sont dépassées. Une limite peut générer un message sur l’affichage. Un avertissement génère toujours un message sur l’affichage ou le bus de terrain. Une fonction de surveillance peut entraîner un avertissement ou une alarme qui provoque l’arrêt du variateur et l’apparition d’un message d’alarme.

#### 4-10 Sens de rotation du moteur

|Valeur par défaut :|[2] Les deux sens|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|

<span id="page-139"></span>

Type de données :

Uint8 Changement pendant Faux l’exploitation :

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Sélectionner les sens de vitesse du moteur souhaités. Utiliser ce paramètre pour éviter une inversion non souhaitée. Lorsque le paramètre 1-00 Mode Config. est réglé sur [3] Process, le paramètre 4-10 Sens de rotation du moteur est réglé sur [0] Sens horaire par défaut. Le réglage du paramètre 4-10 Sens de rotation du moteur ne limite pas les options du paramètre 4-13 Vit.mot., limite supér. [tr/ min].

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Sens horaire|La référence est réglée sur la rotation en sens horaire. L’entrée|
|||d’inversion (borne 19 par défaut) doit être ouverte.|
|[2]*|Les deux sens|Permet au moteur de tourner dans les deux sens.|

#### 4-11 Vit. mot., limite infér. [tr/min]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à réglage dans par.<br>4-13 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite minimale pour la vitesse du moteur. Cette limite peut être réglée pour correspondre à la vitesse minimale du moteur recommandée par le fabricant. La limite inférieure de la vitesse du moteur ne doit pas dépasser la vitesse définie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min].

#### 4-12 Vitesse moteur limite basse [Hz]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à réglage dans par.<br>4-14 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite minimale pour la vitesse du moteur. La vitesse moteur limite basse peut être réglée pour correspondre à la fréquence de sortie minimale de l’arbre moteur. La limite basse de vitesse du moteur ne doit pas dépasser le réglage du paramètre 4-14 Vitesse moteur limite haute [Hz].

#### 4-13 Vit. mot., limite supér. [tr/min]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, réglage dans par. 4-11 à<br>60000 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-140"></span>

Saisir la limite maximale pour la vitesse du moteur. Cette limite peut être réglée pour correspondre à la vitesse nominale du moteur maximale recommandée par le fabricant. La limite haute de la vitesse du moteur doit dépasser le réglage défini dans le paramètre 4-11 Vit. mot., limite infér. [tr/min].

4-14 Vitesse moteur limite haute [Hz]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, réglage dans par. 4-12 à<br>réglage dans par. 4-19|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite maximale pour la vitesse du moteur en Hz. Le paramètre 4-14 Vitesse moteur limite haute [Hz] peut être réglé pour correspondre à la vitesse maximale du moteur recommandée par le fabricant. La limite haute de vitesse du moteur doit dépasser la valeur du paramètre 4-12 Vitesse moteur limite basse [Hz]. La fréquence de sortie ne doit pas dépasser 10 % de la fréquence de commutation (paramètre 14-01 Fréq. commut.).

#### 4-16 Mode moteur limite couple

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 1000,0 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Lors de la modification du paramètre 4-16 Mode moteur limite couple lorsque le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte, le paramètre 1-66 Courant min. à faible vitesse est à nouveau automatiquement ajusté.

**REMARQUE**

Lorsque le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte, le paramètre 1-66 Courant min. à faible vitesse est automatiquement réajusté.

**REMARQUE**

La limite de couple réagit au couple réel non filtré, y compris aux à-coups de couple. Il ne s’agit pas du couple indiqué par le LCP ou le bus de terrain, qui lui est un couple filtré.

Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

#### 4-17 Mode générateur limite couple

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 1000,0 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Cette fonction limite le couple sur l’arbre afin de protéger l’installation mécanique.

<span id="page-141"></span>

#### 4-18 Limite courant

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1,0 à 1000,0 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Si [20] ATEX ETR est sélectionné au paramètre 1-90 Protect. thermique mot., régler le paramètre 4-18 Limite courant à 150 %.

Il s’agit d’une véritable fonction de limite de courant qui continue de s’exécuter dans la plage hypersynchrone. Cependant, en raison de l’affaiblissement de champ, le couple moteur baisse en conséquence à la limite du courant, lorsque la tension cesse d’augmenter audessus de la vitesse synchronisée du moteur.

#### 4-19 Frq.sort.lim.hte

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 590 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

La fréquence de sortie maximale ne doit pas dépasser 10 % de la fréquence de commutation de l’onduleur (paramètre 14-01 Fréq. commut.).

Applique une limite ultime sur la fréquence de sortie afin d’améliorer la sécurité de l’application lorsqu’une vitesse excessive doit être évitée. Cette limite est définitive dans toutes les configurations (indépendamment du réglage du paramètre 1-00 Mode Config.

## 6.6.2 4-4* Speed Monitor

#### 4-46 Motor Protection Current Limit

|Valeur par défaut :|0 A|Type de paramètre :|Plage, 0 à 10000,00 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Régler le courant du moteur de pointe auquel le variateur désactive le PWM pour protéger le moteur.

#### 4-47 Motor Protection Reaction Time

|Valeur par défaut :|10 us|Type de paramètre :|Plage, 0,1 à 100 us|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-7|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

![](../_img/p0141-19.png){width=720px}

<span id="page-142"></span>

Durée maximale pendant laquelle le courant de pointe du moteur peut dépasser la limite de courant de protection du moteur avant que le variateur ne désactive le PWM pour protéger le moteur.

#### 4-49 Motor Check Time Interval

|Valeur par défaut :|[0] As fast as possible|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner l’intervalle de temps pendant lequel les connexions entre le moteur et le variateur sont vérifiées lorsque le moteur est arrêté. Le contrôle du moteur est effectué à un intervalle spécifié, sauf si le moteur est démarré entre-temps.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|As fast as possible|La constante de temps du moteur (x10) est utilisée comme|
|||intervalle de temps pour vérifier le moteur.|
|[5]|Every 1 hour||
|[10]|Every 2 hours||
|[15]|Every 12 hours||
|[20]|Every 24 hours||

## 6.6.3 4-5* Rég.Avertis.

Utiliser ces paramètres pour ajuster les limites d’avertissement pour le courant, la vitesse, la référence et le signal de retour. Les avertissements sont affichés sur le LCP et peuvent être programmés comme sorties ou lus via un bus de terrain dans le mot d’état élargi.

![](../_img/p0142-08.png){width=682px}

*Illustration 48: Avertissements réglables*

#### 4-50 Avertis. courant bas

|Valeur par défaut :|0 A|Type de paramètre :|Plage, 0 à réglage au par. 4-51|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur IBAS. Lorsque le courant du moteur tombe en dessous de cette limite, _Courant bas_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

<span id="page-143"></span>

#### 4-51 Avertis. courant haut

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, réglage dans par. 4-50 à<br>réglage dans par. 16-37|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur IHAUT. Lorsque le courant du moteur dépasse cette limite, _Courant haut_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29.

#### 4-52 Avertis. vitesse basse

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à réglage au par.<br>4-53 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur nBAS. Lorsque la vitesse du moteur dépasse cette limite, _Vit. basse_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-53 Avertis. vitesse haute

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, réglage au par. 4-52 à<br>60000 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur nHAUT. Lorsque la vitesse du moteur dépasse cette valeur, _Vit. haute_ apparaît. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-54 Avertis. référence basse

|Valeur par défaut :|-999999,999|Type de paramètre :|Plage, -999999,999-réglage<br>dans par. 4-55|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite inférieure de référence. Lorsque la référence réelle chute au-dessous de cette limite, l’affichage indique Réfbasse. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-55 Avertis. référence haute

|Valeur par défaut :|999999,999|Type de paramètre :|Plage, réglage dans par. 4-54 à|
|---|---|---|---|
||||999999.999|
|Process :|Tous les process|Indice de conversion :|-3|

<span id="page-144"></span>

|Type de données :<br>Int32|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Saisir la limite de référence supérieure. Lorsque la référence réelle dépasse cette limite, l’affichage indique Réfhaute. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-56 Avertis.retour bas

|Valeur par défaut :|-999999,99ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999<br>WarningFeedbackHigh à<br>réglage dans par. 4-57|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite inférieure du signal de retour. Lorsque le signal de retour descend en dessous de cette limite, l’affichage indique Retourbas. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-57 Avertis.retour haut

|Valeur par défaut :|999999,99 ProcessCtrlUnit|Type de paramètre :|Plage, par. 4-56 à 999999.999<br>ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir la limite supérieure du signal de retour. Lorsque le signal de retour dépasse cette limite, l’affichage indique Retourhaut. Il est possible de programmer les sorties pour obtenir un signal d’état à la borne 27 ou 29, ainsi qu’à la sortie relais 01 ou 02.

#### 4-58 Surv. phase mot.

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

La fonction détecte l’absence de phase moteur lorsque le moteur tourne. Affiche les alarmes 30, 31, 32 en cas d’absence de phase moteur. Activer cette fonction pour protéger l’application et le moteur contre les dysfonctionnements en cas d’absence de phase moteur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé|Le variateur n’émet pas d’alarme d’absence de phase moteur.|
|[1]|Alarme 100 ms|Le variateur effectue une analyse pendant 100 ms pour détecter<br>l’absence de phase moteur. En cas de détection d’absence<br>de phase moteur, le variateur s’arrête. Cette sélection est|
|||recommandée lorsque le moteur fonctionne à une vitesse|
|||supérieure ou égale à 10 Hz.|

<span id="page-145"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|Alarme 1000 ms|Le variateur effectue une analyse pendant 1 000 ms pour détecter<br>l’absence de phase moteur. En cas de détection d’absence<br>de phase moteur, le variateur s’arrête. Cette sélection est<br>recommandée lorsque le moteur fonctionne à une vitesse lente<br>supérieure ou égale à 1 Hz.|
|[5]|Motor check|**REMARQUE**|
|||Le moteur reprend automatiquement son fonctionnement<br>lorsque le moteur est reconnecté.|
|||Cette option permet de déconnecter le moteur à l’aide d’un<br>interrupteur secteur sans émettre d’alarme. Le variateur passe<br>en roue libre et reprend automatiquement le fonctionnement<br>lorsque le moteur est rebranché.|

Le tableau suivant détaille la détection de la fonction d’absence de phase moteur pour différents principes de contrôle du moteur :

**Tableau 18: Absence de phase moteur pour différents principes de contrôle du moteur**

|**Option**|**Fonction Absence**<br>**de phase moteur**|**U/f**|**VVC+**|**Flux boucle ouverte**|**Flux boucle fermée**|
|---|---|---|---|---|---|
|[0]|Désactivé|Pas de fonction||||
|[1]|Alarme 100 ms|Détecte 1 phase<br>manquante|Détecte 1 phase<br>manquante|Détecte 1-3 phases|Détecte 1-3 phases|
|[2]|Alarme 1000 ms|Détecte 1 phase<br>manquante|Détecte 1 phase<br>manquante|Détecte 1 phase<br>manquante|N/A|
|[3]|Trip 100 ms 3-phase<br>limit|N/A<sup>(1)</sup>|||Détecte 1-3 phases|
|[5]|Motor check (service<br>switch)|Roue libre si le mote<br>reconnecté.|ur est déconnecté ou|démarrage automatique lorsque le moteur est||

_1) Lorsque le paramètre 4-59 Motor Check at Start est réglé sur_ [1] Actif _, la détection triphasée est activée pour le contrôle moteur U/f et VVC+._

#### 4-59 Motor Check at Start

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Le réglage de ce paramètre pendant le fonctionnement du moteur n’aura aucun effet jusqu’au prochain démarrage du moteur.

Cette fonction détecte l’absence de phase moteur avant chaque démarrage. Affiche l’ _alarme 30_ , l’ _alarme 31_ , l’ _alarme 32_ en cas d’absence de phases moteur. Dans ces cas-là, le variateur s’arrête et une alarme est émise. La fonction a été mise au point pour éviter le désengagement d’un frein mécanique en cas d’absence de phases moteur, dans les applications de levage par exemple.

<span id="page-146"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|**ATTENTION**|
|||RISQUE D’ENDOMMAGEMENT DU MOTEUR|
|||L’utilisation de cette option peut causer des dommages au<br>moteur.|
|||Le variateur n’émet pas d’alarme d’absence de phase moteur.|
|[1]|Actif|Avant chaque démarrage, le variateur vérifie si les trois phases<br>moteur sont présentes. Le contrôle s’effectue sans mouvement de<br>l’arbre. La fonction permet également une détection triphasée en<br>mode U/f et VVC+. Voir la description dans leparamètre 4-58 Surv.<br>phase mot.|

Le tableau suivant détaille le contrôle du moteur au démarrage pour différents principes de contrôle du moteur :

**Tableau 19: Contrôle du moteur au démarrage pour différents principes de contrôle du moteur**

|**Option**|**Motor Check At**|**U/f**|**VVC+**|**Flux boucle ouverte**|**Flux boucle fermée**|
|---|---|---|---|---|---|
||**Start**|||||
|[0]|Inactif|Pas de fonction.|N/A|||
|[1]|Actif|||||

## 6.6.4 4-6* Bipasse vit.

Sur certains systèmes, il faut éviter certaines fréquences ou vitesses de sortie afin de limiter les problèmes de résonance. Un max. de 4 plages de fréquence ou vitesse peut être évité.

#### 4-60 Bipasse vitesse de [tr/mn]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à réglage dans par.<br>4-13 tr/min, tableau [4]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Saisir les limites inférieures des fréquences à éviter.

#### 4-61 Bipasse vitesse de [Hz]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à réglage dans par.<br>4-14 Hz, tableau [4]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Sur certains systèmes, il faut éviter certaines fréquences ou vitesses de sortie afin de limiter les problèmes de résonance. Saisir les limites inférieures des fréquences à éviter.

<span id="page-147"></span>

#### 4-62 Bipasse vitesse à [tr:mn]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à réglage dans par.<br>4-13 tr/min, tableau [4]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Certains systèmes imposent de ne pas utiliser certaines fréquences de sortie afin d’éviter des problèmes de résonance dans le système. Saisir les limites supérieures des fréquences à éviter.

#### 4-63 Bipasse vitesse à [Hz]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à réglage dans par.<br>4-14 Hz, tableau [4]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Sur certains systèmes, il faut éviter certaines fréquences ou vitesses de sortie afin de limiter les problèmes de résonance. Saisir les limites supérieures des fréquences à éviter.

#### 4-64 Régl. bipasse semi-auto

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Inactif|Pas de fonction.||
|[1]|Activé|Démarre le process de bipas<br>programmation des fréquen<br>dans le système.|se semi-automatique qui facilite la<br>ces à ignorer suite à des résonances|

## 6.6.5 Réglage de vitesse de bipasse semi-automatique

Utiliser le réglage de la vitesse de bipasse semi-automatique pour faciliter la programmation des fréquences à ignorer suite à des résonances dans le système.

##### Procédure

1. Arrêter le moteur.

2. Sélectionner [1] Activé dans le paramètre 4-64 Régl. bipasse semi-auto.

3. Appuyer sur [Hand On] sur le LCP pour démarrer la recherche des bandes de fréquence à l’origine des résonances. Le moteur accélère conformément à la rampe définie.

4. Lors du passage d’une bande de résonance à une autre, appuyer sur [OK] sur le LCP au moment de quitter la bande. La fréquence réelle est enregistrée en tant que 1er élément au paramètre 4-62 Bipasse vitesse à [tr:mn] ou au paramètre 4-63 Bipasse vitesse à [Hz] (tableau). Répéter cette étape pour chaque bande de résonance identifiée à l’accélération (réglage possible pour quatre bandes maximum).

<span id="page-148"></span>

-  Une fois la vitesse maximale atteinte, le moteur amorce automatiquement la rampe de décélération.

5. Répéter la procédure précédente lorsque la vitesse quitte les bandes de résonance au cours de la décélération. Les fréquences réelles enregistrées lorsque la touche [OK] est actionnée sont enregistrées au paramètre 4-60 Bipasse vitesse de[tr/mn] ou au paramètre 4-61 Bipasse vitesse de [Hz].

6. Lorsque le moteur a décéléré jusqu’à l’arrêt, appuyer sur [OK].

   -  Le paramètre 4-64 Régl. bipasse semi-auto revient automatiquement sur Inactif. Le variateur reste en mode Hand on jusqu’à l’activation de la touche [Off] ou [Auto On] sur le LCP. Si les fréquences d’une bande de résonance donnée ne sont pas enregistrées dans le bon ordre, tous les enregistrements sont effacés et le message suivant apparaît : _Chevauchement des zones de vitesse collectées ou détermination incomplète. Appuyer sur [Cancel] pour annuler_ . Un enregistrement dans le mauvais ordre survient lorsque les valeurs de fréquence enregistrées au paramètre 4-62 Bipasse vitesse à [tr:mn] sont supérieures aux valeurs figurant au paramètre 4-60 Bipasse vitesse de[tr/mn], ou si le nombre d’enregistrements n’est pas le même dans Bipasse de et dans Bipasse à.
