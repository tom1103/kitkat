# 6.27 Groupe de paramètres 30- Caract.spéciales

## 6.27.1 30-2* Ajust. démarr. avancé

30-20 Couple dém. élevé

|Valeur par défaut :|0 s|Type de paramètre :|Plage, 0 à 60 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Définir la durée d’application du courant de couple de démarrage élevé accru défini au paramètre 30-21 High Starting Torque Current.

30-21 High Starting Torque Current [%]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 200,0 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-590"></span>

Régler le courant de démarrage élevé qui doit être appliqué pendant la durée spécifiée au paramètre 30-20 Couple dém. élevé. L’augmentation du courant améliorera le couple de démarrage et les performances de démarrage dans les applications exigeantes. Le courant de couple de démarrage élevé est valable pour VVC+ et flux en boucle ouverte de vitesse. Le paramètre peut être utilisé avec les moteurs suivants :

- SPM

- IPM

- SynRM

- PMaSynRM

#### 30-22 Protec. rotor verr.

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Disponible pour les moteurs PM uniquement, en modes flux sans capteur et VVC+ boucle ouverte.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Actif|Protège le moteur du rotor bloqué. L’algorithme de contrôle<br>détecte une condition de rotor bloqué éventuelle dans le moteur<br>et arrête le variateur pour protéger le moteur.|

#### 30-23 Tps détect° rotor bloqué [s]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,05 à 1 s|
|---|---|---|---|
|Process :|Tous les process|Taille de conversion|-2|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Période de détection de la condition de rotor bloqué. Plus la valeur du paramètre est faible, plus la détection est rapide.

#### 30-24 Locked Rotor Detection Speed Error [%]

|Valeur par défaut :|25 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Détecte l’état de rotor bloqué pour SPMSM à grande vitesse.

## 6.27.2 30-5* Unit Configuration

Ce groupe de paramètres contient des paramètres permettant de configurer le fonctionnement des unités internes qui communiquent avec le variateur. Les réglages ont des effets sur le comportement des composants matériels à l’intérieur du variateur.

#### 30-50 Heat Sink Fan Mode

|Valeur par défaut :<br>–|Type de paramètre :<br>Option|
|---|---|

<span id="page-591"></span>

|Process :|2 process|Indice de conversion :|–|
|---|---|---|---|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la façon dont le ventilateur du radiateur réagit aux conditions de fonctionnement. Utiliser le paramètre 14-52 Contrôle ventil pour contrôler la vitesse minimale du ventilateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Simple profile|Le profil simple est une commande passive du ventilateur<br>reposant sur l’état actuel de la température du variateur. Cette<br>option représente le fonctionnement classique des ventilateurs.|
|[1]|Reduced acoustics||
|[2]|Standard||
|[3]|Cooler operation||

## 6.27.3 30-8* Compatibilité (I)

#### 30-85 Motor Frequency

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 5,0 à 1000,0 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

**REMARQUE**

La modification de ce paramètre affecte les réglages des autres paramètres.

Sélectionner la fréquence du moteur indiquée dans les données de la plaque signalétique du moteur.

## 6.27.4 30-9* Wifi LCP

Ce groupe de paramètres contient les paramètres de configuration du LCP sans fil.

#### 30-90 SSID

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 32|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[32]|Changement pendant<br>l’exploitation :|Vrai|

Saisir le nom du réseau sans fil (SSID). La valeur par défaut est : Danfoss_<numéro de série du variateur>. Le numéro de série se trouve au paramètre 15-51 N° série variateur.

#### 30-91 Channel

|Valeur par défaut :|5|Type de paramètre :|Plage, 1 à 11|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-592"></span>

Saisir le numéro du canal sans fil. Le numéro de canal par défaut est 5. Changer le numéro de canal en cas d’interférences d’autres réseaux sans fil. Canaux recommandés : Territoire des États-Unis : 1, 6, 11. Europe : 1, 7, 13.

#### 30-92 Password

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 8 à 48|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[48]|Changement pendant<br>l’exploitation :|Vrai|

Saisir le mot de passe du réseau sans fil. Longueur du mot de passe : 8-48 caractères.

#### Paramètre 30-93 Security Type

|Valeur par défaut :|[2] WPA_WPA2|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le type de sécurité du réseau sans fil.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[2]*|WPA_WPA2|||
|30-94 IP Address||||
|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 4294967295|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant<br>l’exploitation :|Vrai|

Saisir l’adresse IP à laquelle se connecter.

#### 30-95 Submask

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant<br>l’exploitation :|Vrai|

Saisir le masque sous-réseau.

#### 30-96 Port

|Valeur par défaut :|5001|Type de paramètre :|Plage, 1024 à 65535|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le port TCP auquel se connecter.

<span id="page-593"></span>

#### 30-97 Wifi Timeout Action

|Valeur par défaut :|[0] Do nothing|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’action à réaliser si une référence locale (mode Hand on) ou une référence distante (mode Auto on) est réglée via la connexion sans fil et si cette connexion est perdue.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Do nothing|Le variateur ne réalise aucune action supplémentaire.|
|[1]|Stop motor|Le variateur arrête le moteur (si le moteur a été démarré via une<br>connexion sans fil).|

#### 30-98 Remote SSID

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 32|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[32]|Changement pendant<br>l’exploitation :|Vrai|

La longueur minimale du SSID est de 1 caractère. La longueur maximale est de 32 caractères.

#### 30-99 Wifi Network Mode

|Valeur par défaut :|[0] Point d’accès|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Point d’accès|||
|[1]|Client|||
