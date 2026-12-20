# 6.18 Groupe de paramètres 16- Lecture données

## 6.18.1 16-0* État général

### 16-00 Mot contrôle

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant|Faux|
|||l’exploitation :||

Afficher le mot de contrôle transmis au variateur via le port de communication série en code hexadécimal.

### 16-01 Réf. [unité]

|Valeur par défaut :|0 ReferenceFeedbackUnit|Type de paramètre :|Plage, -999999<br>ReferenceFeedbackUnit à<br>999999 ReferenceFeedbackUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur de référence actuelle appliquée sur une base impulsionnelle ou analogique dans l’unité résultant du choix de configuration au paramètre 1-00 Mode Config. (Hz, Nm ou tr/min).

### 16-02 Réf. %

|Valeur par défaut :|0 %|Type de paramètre :|Plage, -200 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Int16|Changement pendant|Faux|
|||l’exploitation :||

Afficher la référence totale. La référence totale est la somme des références digitales, analogiques, prédéfinies, bus, gel, rattrapage et ralentissement.

### 16-03 Mot état [binaire]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant|Faux|
|||l’exploitation :||

![](../_img/p0408-17.png){width=701px}

<span id="page-409"></span>

Afficher le mot d’état envoyé par le variateur via la communication série en code hexadécimal.

### 16-05 Valeur réelle princ. [%]

|Valeur par défaut :|0 %|Type de paramètre :|Plage, -100 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Faux|
|||l’exploitation :||

Afficher le mot à deux octets envoyé avec le mot d’état au maître bus communiquant la valeur réelle principale.

### 16-09 Lect.paramétr.

|Valeur par défaut :|0 CustomReadoutUnit|Type de paramètre :|Plage, -999999,99<br>CustomReadoutUnit à<br>999999,99|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur de l’affichage du paramètre 0-30 Unité lect. déf. par utilisateur au paramètre 0-32 Val.max. déf. par utilis.

## 6.18.2 16-1* État Moteur

16-10 Puissance moteur [kW]

|Valeur par défaut :|0 kW|Type de paramètre :|Plage, 0 à 10000 kW|
|---|---|---|---|
|Indice de|1|Type de données :|Int32|
|conversion :||||
|Changement|Faux|||
|pendant||||
|l’exploitation :||||

Affiche la puissance du moteur en kW. La valeur affichée est calculée sur la base de la tension et du courant réels du moteur. La valeur est filtrée. Un intervalle d’environ 1,3 s peut donc s’écouler entre une modification de valeur d’entrée et la modification de la valeur de l’affichage des données. La résolution de la valeur d’affichage sur le bus de terrain correspond à des pas de 10 W. L’unité de base est en W.

16-11 Puissance moteur[CV]

|Valeur par défaut :|0 CV|Type de paramètre :|Plage, 0 à 10000 CV|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Affiche la puissance du moteur en CV. La valeur affichée est calculée sur la base de la tension et du courant réels du moteur. La valeur est filtrée. Un intervalle d’environ 1,3 s peut donc s’écouler entre une modification de valeur d’entrée et la modification de la valeur de l’affichage des données.

<span id="page-410"></span>

### 16-12 Tension moteur

|Valeur par défaut :|0 V|Type de paramètre :|Plage, 0 à 6000 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Afficher la tension du moteur, une valeur calculée utilisée pour contrôler le moteur.

### 16-13 Fréquence moteur

|Valeur par défaut :|0 Hz|Type de paramètre :|Plage, 0 à 6500 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Afficher la fréquence du moteur sans atténuation des résonances.

### 16-14 Courant moteur

|Valeur par défaut :|0 A|Type de paramètre :|Plage, 0 à 10000 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Afficher le courant du moteur mesuré comme valeur moyenne IRMS. La valeur est filtrée. Un intervalle d’environ 1,3 s peut s’écouler entre le moment où une valeur d’entrée change et celui où les valeurs d’affichage des données changent.

### 16-15 Fréquence [%]

|Valeur par défaut :|0 %|Type de paramètre :|Plage, -100 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|N2|Changement pendant|Faux|
|||l’exploitation :||

Mot de 2 octets indiquant la fréq. réelle du moteur (sans atténuation des résonances) sous forme de % (échelle 0000-4000 Hex) du paramètre 4-19 Frq.sort.lim.hte. Régler l’indice 1 du paramètre 9-16 Config. lecture PCD pour l’envoyer avec le mot d’état au lieu de la MAV.

### 16-16 Couple [Nm]

|Valeur par défaut :|0 Nm|Type de paramètre :|Plage, -30000 à 30000 Nm|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

<span id="page-411"></span>

Afficher la valeur du couple, avec signe, appliqué à l’arbre moteur. La correspondance entre le couple exprimé en pourcentage du couple nominal et une valeur de courant moteur de 160 % n’est pas parfaite. Certains moteurs fournissent un couple supérieur à 160 %. Par conséquent, les valeurs min. et max. dépendent du courant maximal du moteur ainsi que du moteur utilisé. La valeur est filtrée. Un intervalle d’environ 30 ms peut s’écouler entre les modifications de la valeur d’entrée et de la valeur d’affichage des données. En principe de contrôle de flux, cette valeur est compensée dans le paramètre 1-68 Inertie min. pour améliorer la précision.

### 16-17 Vitesse moteur [tr/min]

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, -30000 à 30000 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Afficher la vitesse réelle du moteur en tr/min. En contrôle de process en boucle fermée ou ouverte, le régime du moteur est estimé. Il est mesuré dans les modes vitesse en boucle fermée.

### 16-18 Thermique moteur

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

Afficher la charge thermique calculée sur le moteur. La limite de désactivation est de 100 %. Le calcul s’appuie sur la fonction ETR définie au paramètre 1-90 Protect. thermique mot.

### 16-19 Température du capteur KTY

|Valeur par défaut :|0 °C|Type de paramètre :|Plage, 0 à 0 °C|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|100|
|Type de données :|Int16|Changement pendant|Faux|
|||l’exploitation :||

Renvoie la température réelle sur un capteur KTY intégré au moteur. Voir le _groupe de paramètres 1-9* T° moteur_ .

### 16-20 Angle moteur

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Afficher le décalage de l’angle du codeur/résolveur actuel par rapport à la position d’indice. La plage de valeurs 0 à 65535 correspond à 0 à 2 x pi (radians).

### 16-22 Couple [%]

|Valeur par défaut :|0 %|Type de paramètre :|Plage, -200 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-412"></span>

|Type de données :<br>Int16|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

La valeur affichée correspond au couple en % du couple nominal, avec signe, appliqué à l’arbre moteur.

### 16-23 Motor Shaft Power [kW]

|Valeur par défaut :|0 kW|Type de paramètre :|Plage, 0 à 10000 kW|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|1|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Affichage de la puissance mécanique appliquée à l’arbre moteur. L’unité de base est en W.

### 16-24 Calibrated Stator Resistance

|Valeur par défaut :|0.0000 Ohm|Type de paramètre :|Plage, 0,0000 à 100,0000 Ohm|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Affiche la résistance stator étalonnée.

### 16-26 Puissance filtrée[kW]

|Valeur par défaut :|0 kW|Type de paramètre :|Plage, 0 à 10000 kW|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :<br>ffiche la résistance s|Int32<br>tator étalonnée.|Changement pendant<br>l’exploitation :|Faux|
|6-27 Puissance filt<br>Valeur par défaut :|rée[CV]<br>0 CV|Type de paramètre :|Plage, 0 à 10000 CV|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Affiche la résistance stator étalonnée.

16-27 Puissance filtrée[CV]

Affiche la résistance stator étalonnée.

## 6.18.3 16-3* Etat variateur

### 16-30 Tension DC Bus

|Valeur par défaut :|0 V|Type de paramètre :|Plage, 0 à 10000 V|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

<span id="page-413"></span>

Afficher une valeur mesurée. La valeur est filtrée avec une constante de temps de 30 ms.

### 16-32 Puis.Frein. /s

|Valeur par défaut :|0 kW|Type de paramètre :|Plage, 0 à 10000 kW|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Afficher la puissance de freinage transmise à une résistance de freinage externe, comme une valeur instantanée.

### 16-33 Puis.Frein. /2 min

|Valeur par défaut :|0 kW|Type de paramètre :|Plage, 0 à 10000 kW|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Afficher la puissance de freinage transmise à une résistance de freinage externe. La puissance moyenne est calculée sur une base moyenne en fonction de la période sélectionnée au paramètre 2-13 Frein Res Therm.

### 16-34 Temp. radiateur

|Valeur par défaut :|0 °C|Type de paramètre :|Plage, 0 à 255 °C|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|100|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

Afficher la température du radiateur du variateur. La valeur limite de désactivation est de 90 ±5 °C (194 ±9 °F), le rétablissement de l’unité étant à 60 ±5 °C (140 ±9 °F).

### 16-35 Thermique onduleur

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Indice de conversion :|Faux|

Afficher le pourcentage de charge sur l’onduleur.

### 16-36 Inom VLT

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,01 à 10000 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Afficher le courant nominal de l’onduleur, qui doit correspondre aux données de la plaque signalétique sur le moteur connecté. Les données sont utilisées pour calculer le couple, la protection thermique du moteur, etc.

<span id="page-414"></span>

### 16-37 I max VLT

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,01 à 10000 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Afficher le courant maximal de l’onduleur, qui doit correspondre aux données de la plaque signalétique sur le moteur connecté. Les données sont utilisées pour calculer le couple, la protection thermique du moteur, etc.

### 16-38 Etat ctrl log avancé

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 100, tableau [4]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

Afficher l’état de l’événement exécuté par le contrôleur logique avancé.

### 16-39 Temp. carte ctrl.

|Valeur par défaut :|0 °C|Type de paramètre :|Plage, 0 à 100 °C|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|100|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

Afficher la température sur la carte de commande exprimée en °C.

### 16-40 Tampon enregistrement saturé

|Valeur par défaut :|[0] Non|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Afficher si le tampon d’enregistrement est plein (voir le _groupe de paramètres 15-1* Réglages journal_ ). Le tampon n’est jamais plein lorsque le paramètre 15-13 Mode Enregistrement est réglé sur [0] Toujours enregistrer.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Non||
|[1]|Oui||

### 16-42 Service Log Counter

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 24|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-415"></span>

Montre le nombre de journaux d’entretien enregistrés dans la mémoire de journal d’entretien. Si le fichier ServiceLog est plein, effacer les données enregistrées en sélectionnant l’option [5] Clear service logs dans le paramètre 14-22 Mod. exploitation. Les données enregistrées seront supprimées lors de la prochaine mise sous tension.

### 16-43 État actions tempo

|Valeur par défaut :|[0] Actions tempo auto|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’affichage d’actions temporisées.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Actions tempo auto||
|[1]|Act° tempo désact.||
|[2]|Actions tjs activées||
|[3]|Actions tjs désact.||

### 16-44 Erreur de vitesse [tr/min]

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, -30000 à 30000 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Indique la différence entre la référence de vitesse et la vitesse réelle.

### 16-45 Motor Phase U Current

|Valeur par défaut :|0 A|Type de paramètre :|Plage, 0 à 10000 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation.||

Affiche le courant de phase moteur URMS. Facilite la surveillance du déséquilibre des courants du moteur ou des enroulements du moteur, ou la détection des câbles du moteur faibles.

### 16-46 Motor Phase V Current

|Valeur par défaut :|0 A|Type de paramètre :|Plage, 0 à 10000 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Affiche le courant de phase moteur VRMS. Facilite la surveillance du déséquilibre des courants du moteur ou des enroulements du moteur, ou la détection des câbles du moteur faibles.

<span id="page-416"></span>

### 16-47 Motor Phase W Current

|Valeur par défaut :|0 A|Type de paramètre :|Plage, 0 à 10000 A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Affiche le courant de phase moteur WRMS. Facilite la surveillance du déséquilibre des courants du moteur ou des enroulements du moteur, ou la détection des câbles du moteur faibles.

### 16-48 Speed Ref. After Ramp [RPM]

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, -30000 à 30000 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre spécifie la référence donnée au variateur après la rampe de vitesse.

### 16-49 Source défaut courant

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 8|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Cette valeur indique la source des défauts de courant dont court-circuits, surcourants et déséquilibre de tension d’alim. (de gche à dte) :

- 1-4 Onduleur

- 5-8 Redresseur

- 0 Aucun défaut enregistré

## 6.18.4 16-5* Réf.& retour

### 16-50 Réf.externe

|Valeur par défaut :|0|Type de paramètre :|Plage, -200 à 200|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Int16|Changement pendant|Faux|
|||l’exploitation :||

Afficher la référence totale, c.-à-d. la somme des références digitales, analogiques, prédéfinies, bus de terrain, gel, rattrapage et ralentissement.

### 16-52 Signal de retour [Unité]

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|-999999,999|
|---|---|---|---|
||||ProcessCtrlUnit-999999,999|
||||ProcessCtrlUnit|
|Process :|Tous les process|Indice de conversion :|-3|

![](../_img/p0416-19.png){width=701px}

<span id="page-417"></span>

|Type de données :<br>Int32|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Afficher la valeur de retour résultant après traitement du retour 1-3 au paramètre 3-00 Reference Range, au paramètre 16-54 Retour 1 [Unité], au paramètre 16-55 Retour 2 [Unité]et au paramètre 16-56 Retour 3 [Unité] dans le gestionnaire de signal de retour. Voir le _groupe de paramètres 20-0* Retour_ . La valeur est limitée par les réglages du paramètre 3-02 Référence minimale et du paramètre 3-03 Réf. max. Les unités sont sélectionnées au paramètre 20-12 Unité référence/retour.

### 16-53 Référence pot. dig.

|Valeur par défaut :|0|Type de paramètre :|Plage, -200 à 200|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant|Faux|
|||l’exploitation :||

Afficher la contribution du potentiomètre digital à la référence réelle.

### 16-54 Retour 1 [Unité]

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999<br>ProcessCtrlUnit à 999999,999<br>ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur du retour 1, voir le _groupe de paramètres 20-0* Retour_ . La valeur est limitée par les réglages du paramètre 20-13 Réf./ retour minimum et du paramètre 20-14 Réf./retour maximum. Les unités sont définies au paramètre 20-12 Unité référence/retour.

### 16-55 Retour 2 [Unité]

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999<br>ProcessCtrlUnit à 999999,999<br>ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur du retour 2, voir le _groupe de paramètres 20-0* Retour_ . La valeur est limitée par les réglages du paramètre 20-13 Réf./ retour minimum et du paramètre 20-14 Réf./retour maximum. Les unités sont définies au paramètre 20-12 Unité référence/retour.

### 16-56 Retour 3 [Unité]

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999<br>ProcessCtrlUnit à 999999,999<br>ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

<span id="page-418"></span>

Afficher la valeur du retour 3, voir le _groupe de paramètres 20-0* Retour_ . La valeur est limitée par les réglages du paramètre 20-13 Réf./ retour minimum et du paramètre 20-14 Réf./retour maximum. Les unités sont définies au paramètre 20-12 Unité référence/retour.

### 16-58 Sortie PID [%]

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre rétablit la valeur de sortie du contrôleur de PID en boucle fermée du variateur en %.

### 16-59 Adjusted Setpoint

|Valeur par défaut :|0 ProcessCtrlUnit|Type de paramètre :|Plage, -999999,999<br>ProcessCtrlUnit à 999999,999<br>ProcessCtrlUnit|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre affiche la consigne de fonctionnement réelle une fois modifiée par la compensation du débit.

## 6.18.5 16-6* Entrées et sorties

### 16-60 Entrée dig.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Afficher les états des signaux des entrées digitales actives. Exemple : l’entrée 18 correspond au bit n° 5, 0 = aucun signal, 1 = signal connecté. Le bit 6 fonctionne de façon inverse, actif = 0, inactif = 1 (entrée Safe Torque Off).

**Tableau 47: Entrées digitales actives**

|**Bit**|**Entrée**|
|---|---|
|0|Borne d’entrée digitale 33.|
|1|Borne d’entrée digitale 32.|
|2|Borne d’entrée digitale 29.|
|3|Borne d’entrée digitale 27.|
|4|Borne d’entrée digitale 19.|
|5|Borne d’entrée digitale 18.|
|6|Borne d’entrée digitale 37.|
|7|Entrée digitale VLT® General Purpose I/O MCB 101 borne X30/4.|
|8|Entrée digitale VLT® General Purpose I/O MCB 101 borne X30/3.|

<span id="page-419"></span>

**Tableau 47: Entrées digitales actives -** (suite)

|**Bit**|**Entrée**|
|---|---|
|9|Entrée digitale VLT® General Purpose I/O MCB 101 borne X30/2.|
|Bit 10–63|Réservés à des bornes ultérieures|
|0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0 0<br>0<br>0|e30ba894.11|

![](../_img/p0419-03.png){width=285px}

**Illustration 77: Réglages des relais**

### 16-61 Régl.commut.born.53

|Valeur par défaut :|[0] VLT|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

#### Afficher le réglage de la borne d’entrée 53.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|VLT||
|[1]|Tension||

### 16-62 Entrée ANA 53

|Valeur par défaut :|0|Type de paramètre :|Plage, -20 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|

<span id="page-420"></span>

|Type de données :<br>Int32|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Afficher la valeur réelle sur l’entrée 53.

### 16-63 Régl.commut.born.54

|Valeur par défaut :|[0] VLT|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

Afficher le réglage de la borne 54.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|VLT||
|[1]|Tension||

### 16-64 Entrée ANA 54

|Valeur par défaut :|0|Type de paramètre :|Plage, -20 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Modifications au cours du|Faux|
|||fonctionnement :||

Afficher la valeur réelle sur l’entrée 54.

### 16-65 Sortie ANA 42 [ma]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur réelle en mA sur la sortie 42. La valeur indiquée dépend du choix fait au paramètre 6-50 S.born.42.

### 16-66 Sortie digitale [bin]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 15|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Faux|
|||l’exploitation :||

Afficher la valeur binaire de toutes les sorties digitales.

### 16-67 Freq. Input #29 [Hz]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 130000|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

![](../_img/p0420-18.png){width=701px}

<span id="page-421"></span>

|Type de données :<br>Int32|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Afficher la fréquence réelle sur la borne 29.

### 16-68 Fréqu. Input #33 [Hz]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 130000|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Afficher la valeur réelle de la fréquence appliquée sur la borne 33 comme entrée impulsionnelle.

### 16-69 Sortie impulsions 27 [Hz]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 40000|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Afficher la valeur réelle des impulsions appliquées à la borne 27 en mode sortie digitale.

### 16-70 Sortie impulsions 29 [Hz]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 40000|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Afficher la valeur réelle des impulsions appliquées à la borne 29 en mode sortie digitale.

### 16-71 Sortie relais [bin]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 511|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Afficher les réglages de tous les relais.

Choix d’affichage (P16-71) : Sortie relais (bin) : 00000 bin Relais 09 carte option B Relais 08 carte option B Relais 07 carte option B Relais 02 carte de puissance Relais 01 carte de puissance

**Illustration 78: Réglages des relais**

<span id="page-422"></span>

### 16-72 Compteur A

|Valeur par défaut :|0|Type de paramètre :|Plage, -2147483648 à<br>2147483647|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Afficher la valeur actuelle du compteur A. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir le paramètre 13-10 Opérande comparateur. Réinitialiser ou modifier la valeur via les entrées digitales ( _groupe de paramètres 5-1* Entrées digitales_ ) ou via une action SLC (paramètre 13-52 Action contr. logique avancé).

### 16-73 Compteur B

|Valeur par défaut :|0|Type de paramètre :|Plage, -2147483648 à<br>2147483647|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Afficher la valeur actuelle du compteur B. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir le paramètre 13-10 Opérande comparateur. Réinitialiser ou modifier la valeur via les entrées digitales ( _groupe de paramètres 5-1* Entrées digitales_ ) ou via une action SLC (paramètre 13-52 Action contr. logique avancé).

### 16-75 Entrée ANA X30/11

|Valeur par défaut :|0|Type de paramètre :|Plage, -20 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur réelle sur l’entrée X30/11 du VLT® General Purpose I/O MCB 101.

### 16-76 Entrée ANA X30/12

|Valeur par défaut :|0|Type de paramètre :|Plage, -20 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant|Faux|
|||l’exploitation :||

Afficher la valeur réelle sur l’entrée X30/12 du VLT® General Purpose I/O MCB 101.

### 16-77 Sortie ANA X30/8 [mA]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur réelle en mA sur l’entrée X30/8.

<span id="page-423"></span>

### 16-78 Sortie ANA X45/1 [mA]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Indique la valeur réelle de la sortie à la borne X45/1. La valeur indiquée dépend du choix fait au paramètre 6-70 Sortie borne X45/1.

### 16-79 Sortie ANA X45/3 [mA]

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Indique la valeur réelle de la sortie à la borne X45/3. La valeur indiquée dépend du choix fait au paramètre 6-80 Sortie borne X45/3.

## 6.18.6 16-8* Port FC et bus

### 16-80 Mot ctrl.1 bus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant|Faux|
|||l’exploitation :||

Afficher le mot de contrôle à deux octets reçus du maître bus. L’interprétation du mot de contrôle dépend de l’option de bus de terrain installée et du profil CTW choisi dans le paramètre 8-10 Profil de ctrl. Pour plus d’informations, se reporter au manuel du bus de terrain concerné.

### 16-82 Réf.1 port bus

|Valeur par défaut :|0|Type de paramètre :|Plage, -200 à 200|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|N2|Changement pendant|Faux|
|||l’exploitation :||

Afficher le mot de deux octets envoyé avec le mot de contrôle par le maître bus pour régler la valeur de référence. Pour plus d’informations, se reporter au manuel du bus de terrain concerné.

### 16-84 Impulsion démarrage

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant<br>l’exploitation :|Faux|

Indique le mot d’état élargi de l’option de communication du bus de terrain. Pour plus d’informations, se reporter au manuel du bus de terrain concerné.

<span id="page-424"></span>

16-85 Mot ctrl.1 port FC

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant|Faux|
|||l’exploitation :||

Afficher le mot de contrôle à deux octets reçus du bus de terrain Maitre. L’interprétation du mot de contrôle dépend de l’option bus de terrain installée et du profil de mot de contrôle choisi au paramètre 8-10 Profil de ctrl.

16-86 Réf.1 port FC

|Valeur par défaut :|0|Type de paramètre :|Plage, -200 à 200|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|N2|Changement pendant|Faux|
|||l’exploitation :||

Afficher le mot d’état à deux octets envoyé au bus de terrain Maitre. L’interprétation du mot d’état dépend de l’option bus de terrain installée et du profil de mot de contrôle choisi au paramètre 8-10 Profil de ctrl.

16-87 Bus Readout Alarm/Warning

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [3]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Numéros hexadécimaux d’alarme et d’avertissement affichés dans le journal des alarmes. L’octet de poids fort contient l’alarme et l’octet de poids faible l’avertissement. Le numéro d’alarme est le premier survenu après le dernier reset.

## 6.18.7 16-9* Affich. diagnostics

16-90 Mot d’alarme

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Indique le mot d’alarme transmis via le port de communication série au format hexadécimal.

16-91 Mot d’alarme 2

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Indique le mot d’alarme transmis via le port de communication série en code hexadécimal.

<span id="page-425"></span>

### 16-92 Mot avertis.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Affiche le mot d’avertissement transmis via la communication série en code hexadécimal.

### 16-93 Mot d’avertissement 2

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Afficher le mot d’avertissement transmis via la communication série en code hexadécimal.

### 16-94 Mot état élargi

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Renvoie le mot d’avertissement élargi transmis via la communication série au format hexadécimal.

### 16-95 Mot état élargi 2

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Renvoie le mot d’avertissement élargi transmis via la communication série au format hexadécimal.

### 16-96 Mot maintenance

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Affiche le mot de maintenance préventive. Les bits reflètent l’état des événements de maintenance préventive programmés dans le _groupe de paramètres 23-1* Maintenance_ . Treize bits affichent les combinaisons de tous les éléments possibles :

- Bit 0 : Paliers moteur

- Bit 1 : Paliers pompe

- Bit 2 : Paliers ventilateur

- Bit 3 : Vanne

<span id="page-426"></span>

- Bit 4 : Transmetteur de pression

- Bit 5 : Transmetteur débit

- Bit 6 : Transmetteur température

- Bit 7 : Joints pompe

- Bit 8 : Courroie ventilateur

- Bit 9 : Filtre

- Bit 10 : Ventilateur refroidiss. variat

- Bit 11 : Ctrl santé système

- Bit 12 : Garantie

- Bit 13 : Texte maintenance 0

- Bit 14 : Texte maintenance 1

- Bit 15 : Texte maintenance 2

- Bit 16 : Texte maintenance 3

- Bit 17 : Texte maintenance 4

Le tableau suivant détaille l’affichage du mot de maintenance.

**Tableau 48: Mot maintenance**

|**Position 4**⇒|**Vanne**|**Paliers ventilateur**|**Paliers pompe**|**Paliers moteur**|
|---|---|---|---|---|
|**Position 3**⇒|**Joints pompe**|**Transmetteur tempéra-**<br>**ture**|**Transmetteur débit**|**Transmetteur de pres-**<br>**sion**|
|**Position 2**⇒|**Ctrl santé système**|**Ventilateur refroidiss.**<br>**variat**|**Filtre**|**Courroie ventilateur**|
|**Position 1**⇒|**–**|**–**|**–**|**Garantie**|
|0hex|–|–|–|–|
|1hex|–|–|–|+|
|2hex|–|–|+|–|
|3hex|–|–|+|+|
|4hex|–|+|–|–|
|5hex|–|+|–|+|
|6hex|–|+|+|–|
|7hex|–|+|+|+|
|8hex|+|–|–|–|
|9hex|+|–|–|+|
|Ahex|+|–|+|–|
|Bhex|+|–|+|+|
|Chex|+|+|–|–|
|Dhex|+|+|–|+|
|Ehex|+|+|+|–|
|Fhex|+|+|+|+|

**Exemple :** Le mot de maintenance préventive affiche 040Ahex:

<span id="page-427"></span>

|Position|1<br>2<br>3<br>4|
|---|---|
|Valeur hex|0<br>4<br>0<br>A|

- Le premier chiffre 0 indique qu’aucun élément de la quatrième ligne ne nécessite de maintenance.

- Le deuxième chiffre 4 fait référence à la troisième ligne et indique que le ventilateur de refroidissement du variateur nécessite une intervention de maintenance.

- Le troisième chiffre 0 indique qu’aucun élément de la deuxième ligne ne nécessite de maintenance.

- La quatrième lettre A fait référence à la ligne supérieure et indique que la vanne ainsi que les paliers de pompe nécessitent une intervention de maintenance.

#### 16-97 Alarm Word 3

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Indique le mot d’alarme transmis via le port de communication série en code hexadécimal.

#### 16-98 Warning Word 3

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Affiche le mot d’avertissement transmis via la communication série en code hexadécimal.
