# 4.2 Groupe de paramètres 0- Operation/Display

## 4.2.1 Présentation du groupe de paramètres 0- Operation/Display

Paramètres liés aux fonctions de base du variateur, à la fonction des touches du LCP et à la configuration de l’affichage du LCP.

## 4.2.2 0-0* Basic Settings

Groupe de paramètres de définition des réglages de base du variateur.

#### 0-01 Language

|**Valeur par défaut :**|[0] English|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la langue à utiliser pour l’affichage.

**REMARQUE**

Il est recommandé de sélectionner [0] English pour les régions sauf la Chine.

**REMARQUE**

Seul le LCP 32 prend en charge [10] Chinese.

|**Option**|**Nom**|
|---|---|
|[0]*|English|
|[1]|Deutsch|
|[2]|Francais|
|[3]|Dansk|
|[4]|Espanol|
|[5]|Italiano|
|[10]|Chinese|

<span id="page-37"></span>

|**Option**<br>**Nom**|
|---|
|[28]<br>Portuguese|
|[41]<br>Turkish|
|[255]<br>Numeric prg.|

![](../_img/p0037-02.png){width=364px}

#### 0-03 Regional Settings

|**Valeur par défaut :**|[0] International|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Faux|
|||**l’exploitation :**||

Afin de répondre aux besoins de plusieurs réglages par défaut dans différentes régions du monde, le paramètre 0-03 Regional Settings est mis en œuvre dans le variateur. Le choix fait influence le réglage par défaut de la fréquence nominale du moteur.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|International|Régler la valeur par défaut d<br>sur 50 Hz.|uparamètre 1-23 Motor Frequency|
|[1]|North America|Régler la valeur par défaut d<br>sur 60 Hz.|uparamètre 1-23 Motor Frequency|
|**0-04 Operating State at Power-up**||||
|**Valeur par défaut :**|[0] Resume|**Type de paramètre :**|Option|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner le mode d’exploitation après la reconnexion du variateur à la tension réseau après une mise hors tension en mode Hand (local).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Resume|Reprend le fonctionnement du variateur avec la même référence<br>locale et la même condition de démarrage/arrêt (appliquées par<br>les touches [_Hand On_]/[_Off_] du LCP ou un démarrage local via une<br>entrée digitale) qu’avant la mise hors tension.|
|[1]|Forced stop, ref=old|Utilise la référence sauvegardée [1] pour arrêter le variateur, tout<br>en mémorisant la référence de vitesse locale avant la mise hors<br>tension. Une fois la tension réseau reconnectée et après réception<br>d’une commande de démarrage (en appuyant sur la touche<br>[_Hand On_] ou à l’aide d’une commande de démarrage locale via<br>une entrée digitale), le variateur redémarre et fonctionne à la<br>référence de vitesse conservée en mémoire.|
|**0-06 GridType**|||
|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**<br>Option|
|**Process :**|1 process|**Indice de conversion :**<br>–|

<span id="page-38"></span>

**Type de données :** Uint8

**Changement pendant l’exploitation :**

Faux

Sélectionner le type de réseau de la tension d’alimentation/fréquence.

**REMARQUE**

Tous les choix ne sont pas disponibles dans toutes les tailles.

Le réseau IT est une alimentation réseau ne comprenant aucun raccordement à la terre.

Delta est une alimentation réseau où le secondaire du transformateur est raccordé en triangle et où une phase est raccordée à la terre.

**REMARQUE**

Les options avec _réseau IT_ et _Delta_ ne sont pas disponibles pour les variantes du variateur en conformité avec CEI/UL61800-5-1.

|**Option**|**Nom**|
|---|---|
|[0]|200-240V/50Hz/IT-grid|
|[1]*|200-240V/50Hz/Delta|
|[2]|200-240V/50Hz|
|[10]|380-440V/50Hz/IT-grid|
|[11]|380-440V/50Hz/Delta|
|[12]|380-440V/50Hz|
|[20]|440-480V/50Hz/IT-grid|
|[21]|440-480V/50Hz/Delta|
|[22]|440-480V/50Hz|
|[30]|525-600V/50Hz/IT-grid|
|[31]|525-600V/50Hz/Delta|
|[32]|525-600V/50Hz|
|[100]|200-240V/60Hz/IT-grid|
|[101]|200-240V/60Hz/Delta|
|[102]|200-240V/60Hz|
|[110]|380-440V/60Hz/IT-grid|
|[111]|380-440V/60Hz/Delta|
|[112]|380-440V/60Hz|
|[120]|440-480V/60Hz/IT-grid|
|[121]|440-480V/60Hz/Delta|
|[122]|440-480V/60Hz|
|[130]|525-600V/60Hz/IT-grid|
|[131]|525-600V/60Hz/Delta|
|[132]|525-600V/60Hz|

<span id="page-39"></span>

#### 0-07 Auto DC Braking

|**Valeur par défaut :**|[1] On|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Faux|
|||**l’exploitation :**||

Fonction de protection contre les surtensions en roue libre dans l’environnement de réseau IT. Ce paramètre est actif uniquement lorsque [1] On est sélectionné dans ce paramètre et que les options de réseau IT sont sélectionnées au paramètre 0-06 GridType.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Off|Cette fonction n’est pas active.|
|[1]*|On|Cette fonction est active.|

## 4.2.3 0-1* Set-up Operations

Un ensemble complet de tous les paramètres qui commandent le variateur est appelé un process. Un ensemble fixe de réglages d’usine peut être copié dans un ou plusieurs process.

Le fait d’avoir plusieurs process dans le variateur présente des avantages tels que :

- Faire fonctionner le moteur sur un process (process actif) tout en mettant à jour les paramètres d’un autre process (process modifié).

- Raccorder les deux moteurs (un à la fois) au variateur. Les données des deux moteurs peuvent être saisies dans les deux process.

- Modifier rapidement les réglages du variateur et/ou du moteur alors que le moteur est en marche. Par exemple, temps de rampe ou références prédéfinies via le bus ou les entrées digitales.

Le process actif peut être réglé sur Multi process lorsque le process actif est sélectionné via une entrée sur une borne d’entrée digitale et/ ou via le mot de contrôle du bus.

Pour copier un process vers un autre, utiliser le paramètre 0-51 Set-up Copy. Pour éviter tout conflit de réglages du même paramètre dans des process différents, lier les process à l’aide du paramètre 0-12 Link Setups. Arrêter le variateur avant de passer d’un process à l’autre lorsque les paramètres portant la marque _not changeable during operation_ ont des valeurs différentes.

#### 0-10 Active Set-up

|**Valeur par défaut :**|[1] Set-up 1|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner le process pour contrôler les fonctions du variateur. Utiliser [9] Multi Setup pour la sélection à distance.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]*|Set-up 1|Le process 1 est actif.|
|[2]|Set-up 2|Le process 2 est actif.|
|[9]|Multi Setup|Utilisé pour les sélections à distance des process via des entrées<br>digitales et le port de communication série. Ce process utilise les|
|||réglages duparamètre 0-12 Link Setups.|

#### 0-11 Programming Set-up

|**Valeur par défaut :**<br>[9] Active Set-up|**Type de paramètre :**<br>Option|
|---|---|

<span id="page-40"></span>

|**Process :**|1 process|**Indice de conversion :**|–|
|---|---|---|---|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner le process à modifier. Indique que le process est programmé par le LCP lorsque le LCP y accède. Indique que le process est programmé par RS485 lorsque RS485 y accède, et ainsi de suite pour d’autres canaux tels que le bus de terrain ou USB.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]|Set-up 1|Modifier le process 1.|
|[2]|Set-up 2|Modifier le process 2.|
|[9]*|Active Set-up|Modifier les paramètres du process sélectionné via les E/S|
|||digitales.|

#### 0-12 Link Setups

|**Valeur par défaut :**|[20] Linked|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Faux|
|||**l’exploitation :**||

Si les process ne sont pas liés, il est impossible de passer de l’un à l’autre lorsque le moteur est en marche.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Not linked|Lorsqu’un process différent est sélectionné pour le<br>fonctionnement, le changement de process ne se produit que<br>lorsque le moteur est en roue libre.|
|[20]*|Linked|Copie les paramètres_not changeable during operation_d’un|
|||process à l’autre. Il est possible de passer de l’un à l’autre lorsque<br>le moteur est en marche.|

## 4.2.4 0-3* LCP Custom Readout

Par. de config. des val. de lecture personnalisée et de réglages perso. des textes affichés. Il est possible de personnaliser les éléments d’affichage à des fins diverses.

#### Custom readout

La valeur calculée à afficher repose sur les réglages du paramètre 0-30 Custom Readout Unit, du paramètre 0-31 Custom Readout Min Value (linéaire uniquement), du paramètre 0-32 Custom Readout Max Value, du paramètre 4-14 Motor Speed High Limit [Hz], et de la vitesse réelle.

<span id="page-41"></span>

![](../_img/p0041-01.png){width=684px}

**Illustration 6: Custom Readout**

La relation dépend du type d’unité sélectionné au paramètre 0-30 Custom Readout Unit :

**Tableau 9: Relation de vitesse**

|**Type d’unité**|**Relation de vitesse**|
|---|---|
|Sans dimension|Linear|
|Vitesse||
|Débit, volume||
|Débit, masse||
|Vitesse||
|Longueur||
|Température||
|Pression|Quadratique|
|Puissance|Cubique|

#### 0-30 Custom Readout Unit

|**Valeur par défaut :**|[1] %|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

![](../_img/p0041-08.png){width=366px}

Régler l’unité à utiliser pour Custom Readout Value.

|**Option**|**Nom**|
|---|---|
|[0]|None|
|[1]*|%|
|[5]|PPM|
|[10]|l/Min|
|[11]|RPM|
|[12]|Pulse/s|

<span id="page-42"></span>

|**Option**<br>**Nom**|
|---|
|[20]<br>l/s|
|[21]<br>l/min|
|[22]<br>l/h|
|[23]<br>m3/s|
|[24]<br>m3/min|
|[25]<br>m3/h|
|[30]<br>kg/s|
|[31]<br>kg/min|
|[32]<br>kg/h|
|[33]<br>t/min|
|[34]<br>t/h|
|[40]<br>m/s|
|[41]<br>m/min|
|[45]<br>m|
|[60]<br>Degree Celsius|
|[70]<br>mbar|
|[71]<br>bar|
|[72]<br>Pa|
|[73]<br>kPa|
|[74]<br>m Wg|
|[80]<br>kW|
|[120]<br>GPM|
|[121]<br>gal/s|
|[122]<br>gal/min|
|[123]<br>gal/h|
|[124]<br>CFM|
|[127]<br>ft3/h|
|[140]<br>ft/s|
|[141]<br>ft/min|
|[160]<br>Degree Fahr|
|[170]<br>psi|
|[171]<br>lb/in2|
|[172]<br>in WG|
|[173]<br>ft WG|
|[180]<br>hp|

<span id="page-43"></span>

#### 0-31 Custom Readout Min Value

|**Valeur par défaut :**|0 CustomReadoutUnit|**Type de paramètre :**|Plage (0.00–999999.99<br>CustomReadoutUnit)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Ce paramètre définit la valeur minimale de l’affichage défini par l’utilisateur (à vitesse nulle). Il est possible de sélectionner une valeur différente de 0 uniquement lors de la sélection d’une unité linéaire au paramètre 0-30 Custom Readout Unit. Pour les unités quadratique et cubique, la valeur minimale est 0.

#### 0-32 Custom Readout Max Value

|**Valeur par défaut :**|100.00|**Type de paramètre :**|Plage (0.0–999999.99<br>CustomReadoutUnit)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Ce paramètre définit la valeur maximale à afficher lorsque la vitesse du moteur a atteint la valeur réglée pour le paramètre 4-14 Motor Speed High Limit [Hz].

#### 0-37 Display Text 1

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–21)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Utiliser ce paramètre pour écrire une chaîne de texte individuelle pouvant être lue via la communication série. L’identifiant du dispositif peut être inclus. Uniquement utilisé en cas de fonctionnement avec BACnet.

#### 0-38 Display Text 2

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–26)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Utiliser ce paramètre pour écrire une chaîne de texte individuelle pouvant être lue via la communication série. Uniquement utilisé en cas de fonctionnement avec BACnet.

#### 0-39 Display Text 3

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–26)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Utiliser ce paramètre pour écrire une chaîne de texte individuelle pouvant être lue via la communication série. Uniquement utilisé en cas de fonctionnement avec BACnet.

<span id="page-44"></span>

## 4.2.5 0-4* LCP Keypad

Activer, désactiver et protéger par mot de passe les touches individuelles sur le LCP.

#### 0-40 [Hand on] Key on LCP

|**Valeur par défaut :**|[1] Enabled|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|Disabled|Sélectionner [0] Disabled afin d’éviter tout démarrage imprévu du<br>variateur en mode Hand on.||
|[1]*|Enabled|[ Hand On ] est activé.||

#### 0-42 [Auto on] Key on LCP

|**Valeur par défaut :**|[1] Enabled|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|Disabled|Pour éviter tout démarrage imprévu du variateur, sélectionner [0]<br>Disabled .||
|[1]*|Enabled|[ Auto On ] est activé.||

#### 0-44 [Off/Reset] Key on LCP

|**Valeur par défaut :**|[1] Enabled|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|Disabled|Désactiver la touche [ Off/Reset ].||
|[1]*|Enabled|Activer les fonctions Off et Reset.||
|[7]|Enable Reset Only|Activer le mode de reset et désactiver la fonction d’arrêt pour<br>éviter tout arrêt imprévu du variateur.||

## 4.2.6 0-5* Copy/Save

Copier les réglages des paramètres entre les process et vers/depuis le LCP.

#### 0-50 LCP Copy

|**Valeur par défaut :**|[0] No copy|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|

<span id="page-45"></span>

|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Faux|
|---|---|---|---|
|**Option**|**Nom**|**Description**||
|[0]*|No copy|Aucune action.||
|[1]|All to LCP|Copier tous les paramètres de tous les process de la mémoire du<br>variateur vers celle du LCP. À des fins de maintenance, copier tous<br>les paramètres vers le LCP après la mise en service.||
|[2]|All from LCP|Copier tous les paramètres de tous les process de la mémoire du<br>LCP vers celle du variateur.||
|[3]|Size indep. from LCP|Copier uniquement les paramètres qui sont indépendants de la<br>taille du moteur. La dernière sélection peut servir à programmer<br>plusieurs variateurs avec la même fonction sans altérer les<br>données du moteur qui sont déjà définies.||
|[10]|Delete LCP copy data|Effacer les paramètres copiés dans le LCP. Cette fonction nécessite<br>une version de LCP supérieure ou égale à V11.00.||

#### 0-51 Set-up Copy

|**Valeur par défaut :**|[0] No copy|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Faux|
|**Option**|**Nom**|**Description**||
|[0]*|No copy|Aucune action.||
|[1]|Copy from setup 1|Copier du process 1 vers le process 2.||
|[2]|Copy from setup 2|Copier du process 2 vers le process 1.||
|[9]|Copy from factory setup|Copier le réglage d’usine dans le process de programmation<br>(sélectionné au paramètre 0-11 Programming Set-up ).||

## 4.2.7 0-6* Password

Ce groupe de paramètres définit le mot de passe d’accès aux menus.

#### 0-60 Main Menu Password

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–999)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Définir le mot de passe pour accéder au Main Menu via la touche [ _Main Menu_ ]. Le réglage de la valeur sur 0 désactive la fonction du mot de passe. Ce paramètre se masque une fois un mot de passe défini.

#### 0-61 Access to Main Menu w/o Password

|**Valeur par défaut :**|[0] Full access|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|

<span id="page-46"></span>

|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>Vrai|
|---|---|---|
|**Option**|**Nom**|**Description**|
|[0]*|Full access|Désactiver le mot de passe défini auparamètre 0-60 Main Menu<br>Password.|
|[1]|LCP: Read only|Empêcher toute modification non autorisée des paramètres du<br>Main Menu.|
|[2]|LCP: No access|Éviter les consultations et modifications non autorisées des<br>paramètres du Main Menu.|
|[3]|Bus: Read only|Fournir un accès en lecture seule aux paramètres via un bus de<br>terrain.|
|[5]|All: Read only|Éviter les modifications non autorisées des paramètres du Main<br>Menu et fournir un accès en lecture seule aux paramètres via un<br>bus de terrain.|
