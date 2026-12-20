# 6.7.2 5-1* Entrées digitales

Les entrées digitales permettent de sélectionner diverses fonctions du variateur. Se reporter au Tableau 20 pour connaître les fonctions pouvant être attribuées aux entrées digitales.

Les fonctions du groupe 1 ont une priorité supérieure aux fonctions du groupe 2.

**Tableau 20: Groupes de fonctions**

|**Groupe**|**Fonctions**|
|---|---|
|1|Reset, arrêt en roue libre, reset et arrêt en roue libre, arrêt rapide,<br>freinage CC, arrêt et touche [Off].|
|2|Démarrage, démarrage par impulsion, inversion, démarrage avec|
||inversion, jogging et gel sortie.|

**Tableau 21: Fonctions et bornes des entrées digitales**

|**Fonction d’entrée digitale**|**Sélectionner**|**Borne**|
|---|---|---|
|Inactif|[0]|Toutes, bornes 32, 33|
|Reset|[1]|Tous|
|Lâchage|[2]|Toutes, borne 27|
|Roue libre NF|[3]|Tous|
|Frein NF-CC|[5]|Tous|
|Arrêt NF|[6]|Tous|
|Verrouillage ext.|[7]|Tous|
|Démarrage|[8]|Toutes, borne 18|
|Impulsion démarrage|[9]|Tous|
|Inversion|[10]|Tous|
|Démarrage avec inv.|[11]|Tous|
|Jogging|[14]|Toutes, borne 29|
|Réf. prédéfinie active|[15]|Tous|

<span id="page-150"></span>

**Tableau 21: Fonctions et bornes des entrées digitales -** (suite)

|**Fonction d’entrée digitale**|**Sélectionner**|**Borne**|
|---|---|---|
|Réf prédéfinie bit 0|[16]|Tous|
|Réf prédéfinie bit 1|[17]|Tous|
|Réf prédéfinie bit 2|[18]|Tous|
|Gel référence|[19]|Tous|
|Gel sortie|[20]|Tous|
|Plus Vite|[21]|Tous|
|Moins Vite|[22]|Tous|
|Sélect.proc.bit 0|[23]|Tous|
|Sélect.proc.bit 1|[24]|Tous|
|Pulse input|[32]|Borne 29, 33|
|Bit rampe 0|[34]|Tous|
|Defaut secteur|[36]|Tous|
|Mode incendie|[37]|Tous|
|Fct autorisé|[52]|Tous|
|Démar. mode local|[53]|Tous|
|Démar.auto|[54]|Tous|
|Augmenter pot. dig.|[55]|Tous|
|Diminuer pot. dig.|[56]|Tous|
|Effacer pot. dig.|[57]|Tous|
|Compteur A (augm.)|[60]|Borne 29, 33|
|Compteur A (dimin.)|[61]|Borne 29, 33|
|Reset compteur A|[62]|Tous|
|Compteur B (augm.)|[63]|Borne 29, 33|
|Compteur B (dimin.)|[64]|Borne 29, 33|
|Reset compteur B|[65]|Tous|
|Mode veille|[66]|Tous|
|Act° tempo désact.|[68]|Tous|
|Actions tjs désact.|[69]|Tous|
|Actions tjs activées|[70]|Tous|
|Spécifique au MCO|[75]||
|RAZ mot maintenance|[78]|Tous|
|Carte PTC 1|[80]|Tous|
|Perte secteur|[96]||
|Perte secteur contact NF|[97]||
|Démar.pomp.princ.|[120]|Tous|
|Altern.pompe princ.|[121]|Tous|

<span id="page-151"></span>

**Tableau 21: Fonctions et bornes des entrées digitales -** (suite)

|**Fonction d’entrée digitale**|**Sélectionner**|**Borne**|
|---|---|---|
|Verrouill. pomp1|[130]|Tous|
|Verrouill. pomp2|[131]|Tous|
|Verrouill. pomp3|[132]|Tous|
|Verrouill. pomp.1 inv.|[139]||
|Verrouill. pomp.2 inv.|[140]||
|Verrouill. pomp.3 inv.|[141]||
|Fire mode ref bit 0|[190]|Tous|
|Fire mode ref bit 1|[191]|Tous|
|Fire mode ref bit 2|[192]|Tous|
|Firemode setup bit 0|[193]|Tous|
|Firemode setup bit 1|[194]|Tous|
|Test fire mode|[195]|Tous|
|Reset fire mode|[196]|Tous|

Toutes = bornes 18, 19, 27, 29, 32, 33, X30/2, X30/3, X30/4.

X30/ sont les bornes sur le VLT® General Purpose I/O MCB 101.

Les fonctions réservées à une seule entrée digitale sont indiquées dans le paramètre correspondant.

Toutes les entrées digitales peuvent être programmées sur les fonctions suivantes :

**Tableau 22: Entrées digitales, descriptions des fonctions – 1**

|**Option**||**Fonctions**|
|---|---|---|
|[0]|Inactif|Pas de réaction aux signaux transmis à la borne.|
|[1]|Reset|Réinitialise le variateur après un arrêt ou une alarme. Certaines<br>alarmes ne peuvent pas être réinitialisées.|
|[2]|Lâchage|(Entrée digitale par défaut 27) : arrêt en roue libre, entrée inver-<br>sée (NF). Le variateur laisse le moteur en fonctionnement libre. Lo-<br>gique 0⇒arrêt en roue libre.|
|[3]|Roue libre NF|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre et réinitialise le variateur. Logique 0⇒ar-<br>rêt en roue libre et reset.|
|[5]|Frein NF-CC|Entrée inversée pour freinage CC (NF). Arrête le moteur par injec-<br>tion de courant CC durant un certain temps. Voirparamètre 2-01<br>Courant frein CCauparamètre 2-03 Vitesse frein CC [tr/min]. La<br>fonction est uniquement active lorsque leparamètre 2-02 Temps<br>frein CCest différent de 0. Logique 0⇒freinage CC.|

<span id="page-152"></span>

|**Option**||**Fonctions**|
|---|---|---|
|[6]|Arrêt NF|Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la<br>borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est réa-<br>lisé en fonction du temps de rampe sélectionné :<br>l<br>Paramètre 3-42 Temps décél. rampe 1<br>l<br>Paramètre 4-52 Ramp 2 Ramp Down Time|
|||**REMARQUE**|
|||Lorsque le variateur atteint la limite de couple et qu’il a reçu<br>une commande d’arrêt, il risque de ne pas s’arrêter de lui-<br>même. Pour garantir qu’il s’arrête, configurer une sortie<br>digitale sur[27] Limite couple & arrêt. Raccorder cette sortie<br>digitale à une entrée digitale configurée comme roue libre.|
|[7]|Verrouillage ext.|Présente la même fonction que Lâchage et Arrêt NF, mais génère<br>le message d’alarme_Panne externe_sur l’affichage lorsque la borne<br>programmée pour Lâchage est de logique 0. Le message d’alarme<br>est aussi actif via les sorties digitales et les sorties relais, si elles<br>sont programmées pour un verrouillage externe. Une fois le ver-<br>rouillage externe supprimé, l’alarme peut être réinitialisée à l’aide<br>d’une entrée digitale ou de la touche [Reset]. Il est possible de pro-<br>grammer un retard dans leparamètre 22-00 Retard verrouillage<br>ext. Après avoir appliqué un signal à l’entrée, la réaction décrite ci-<br>dessus est retardée conformément à la temporisation définie au<br>paramètre 22-00 Retard verrouillage ext.|
|[8]|Démarrage|(Entrée digitale par défaut 18) : Sélectionner Démarrage pour une<br>commande de démarrage/d’arrêt. Logique 1 = démarrage, lo-<br>gique 0 = arrêt.|
|[9]|Impulsion démarrage|Si une impulsion est appliquée pendant au moins 2 ms, le moteur<br>démarre. Il s’arrête si Arrêt NF est activé ou si un ordre de reset (via<br>DI, bus ou LCP) est donné.|
|[10]|Inversion|(Entrée digitale par défaut 19) : Changer le sens de rotation de<br>l’arbre moteur. Sélectionner logique 1 pour inverser. Le signal<br>d’inversion change seulement le sens de rotation. Il n’active pas<br>la fonction au démarrage. Sélectionner les deux sens dans le<br>paramètre 4-10 Sens de rotation du moteur.|
|[11]|Démarrage avec inv.|Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil.<br>Aucun signal de démarrage n’est autorisé en même temps.|
|[14]|Jogging|(Entrée digitale par défaut 29) : activer la vitesse de jogging. Voir le<br>paramètre 3-11 Fréq.Jog. [Hz].|
|[15]|Réf. prédéfinie active|Passe de référence externe à référence prédéfinie et inversement.<br>Il est supposé que l’option[1] Externe/prédéfiniea été sélection-<br>née auparamètre 3-04 Fonction référence. Logique 0 = référence<br>externe active ; logique 1 = l’une des huit références prédéfinies<br>est activée.|

<span id="page-153"></span>

|**Option**||**Fonctions**|
|---|---|---|
|[16]|Réf prédéfinie bit 0|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies, conformément au Tableau|
|||23<br>.|
|[17]|Réf prédéfinie bit 1|Identique à[16] Réf prédéfinie bit 0.|
|[18]|Réf prédéfinie bit 2|Identique à[16] Réf prédéfinie bit 0.|

**Tableau 23: Bit de référence prédéfinie**

|**Bit de réf. prédéfinie**|**2**|**1**|**0**|
|---|---|---|---|
|Réf.prédéfinie 0|0|0|0|
|Réf. prédéfinie 1|0|0|1|
|Réf. prédéfinie 2|0|1|0|
|Réf. prédéfinie 3|0|1|1|
|Réf. prédéfinie 4|1|0|0|
|Réf. prédéfinie 5|1|0|1|
|Réf. prédéfinie 6|1|1|0|
|Réf. prédéfinie 7|1|1|1|

<span id="page-154"></span>

**Tableau 24: Entrées digitales, descriptions des fonctions – 2**

|**Option**||**Fonctions**|
|---|---|---|
|[19]|Gel référence|Geler la référence réelle qui sert de base et de condition préalable<br>à l’utilisation des options[21] Plus Viteet[22] Moins Vite. En cas<br>d’utilisation de l’accélération/décélération, le changement de<br>vitesse suit toujours la rampe 2 (paramètre 3-51 Temps d’accél.<br>rampe 2etparamètre 3-52 Temps décél. rampe 2) dans la plage 0 à<br>paramètre 3-02 Réf. max.|
|[20]|Gel sortie|Gèle la fréquence réelle du moteur (Hz), qui sert de base et de<br>condition préalable à l’utilisation des options[21] Plus Viteet[22]<br>Moins Vite. En cas d’utilisation de l’accélération/décélération, le<br>changement de vitesse suit toujours la rampe 2 (paramètre 3-51<br>Temps d’accél. rampe 2etparamètre 3-52 Temps décél. rampe 2)<br>dans la plage 0 àparamètre 1-23 Fréq. moteur.|
|||**REMARQUE**|
|||Lorsque gel sortie est actif, il n’est pas possible d’arrêter<br>le variateur via un signal[8] Démarragefaible. Arrêter le<br>variateur via une borne programmée pour[2] Lâchageou<br>[3] Roue libre NF.|
|[21]|Plus Vite|Sélectionner[21] Plus Viteet[22] Moins Vitepour contrôler la vi-<br>tesse d’accélération/de décélération de manière numérique (mo-<br>topotentiomètre). Pour activer cette fonction, sélectionner[19] Gel<br>référenceou[20] Gel sortie. Lorsque l’accélération/décélération<br>est activée pendant moins de 400 ms, la référence résultante aug-<br>mente/diminue de 0,1 %. Lorsque l’accélération/décélération est<br>activée pendant plus de 400 ms, la référence résultante suit le ré-<br>glage de rampe d’accélération/décélération 3-x1/3-x2.|

**Tableau 25: Arrêt/rattrapage**

||**Arrêt**|**Rattrapage**|
|---|---|---|
|Vitesse stable|0|0|
|Réduire de (en %)|1|0|
|Augmenter de (en %)|0|1|
|Réduire de (en %)|1|1|

**Tableau 26: Entrées digitales, descriptions des fonctions – 3**

|**Option**||**Fonction**|
|---|---|---|
|[22]|Moins Vite|Identique à[21] Plus Vite.|
|[23]|Sélect.proc.bit 0|Sélectionner[23] Sélect.proc.bit 0ou[24] Sélect.proc.bit 1pour|
|||choisir l’un des quatre process. Régler leparamètre 0-10 Process|
|||actuelsur[9] Multi process.|
|[24]|Sélect.proc.bit 1|(Entrée digitale par défaut 32) : identique à[23] Sélect.proc.bit 0.|

<span id="page-155"></span>

|**Option**||**Fonction**|
|---|---|---|
|[30]|Entrée compteur|La fonction de stop précis auparamètre 1-83 Precise Stop<br>Functionsert d’arrêt compteur ou d’arrêt compteur compensé par<br>la vitesse avec ou sans reset. Régler la valeur du compteur dans le<br>paramètre 1-84 Precise Stop Counter Value.|
|[32]|Pulse input|Sélectionner cette option lors de l’utilisation d’une séquence<br>d’impulsions comme référence ou signal de retour. La mise à<br>l’échelle est effectuée via le_groupe de paramètres 5-5* Entrée im-_<br>_pulsions_.|
|[34]|Bit rampe 0|Permet de choisir l’une des quatre rampes disponibles, conformé-<br>ment auTableau<br>27<br>.|
|[36]|Defaut secteur|Active la fonction sélectionnée auparamètre 14-10 Panne secteur.<br>Panne secteur est actif en cas de niveau logique 0.|

**Tableau 27: Bit rampe prédéfini**

|**Bit rampe prédéfini**|**1**|**0**|
|---|---|---|
|Rampe 1|0|0|
|Rampe 2|0|1|
|Rampe 3|1|0|
|Rampe 4|1|1|

<span id="page-156"></span>

**Tableau 28: Entrées digitales, descriptions des fonctions – 4**

|**Option**||**Fonction**|
|---|---|---|
|[37]|Mode incendie|L’application d’un signal active le variateur en mode incendie et<br>les bits de référence prédéfinie 0-2 définissent le mode de fonc-<br>tionnement du mode incendie, sans tenir compte des autres com-<br>mandes. Voir le_groupe de paramètres 24-0* Mode incendie_et le<br>_groupe de paramètres 24-2* Mode incendie 2_.|
|[52]|Fct autorisé|La borne d’entrée pour laquelle Fct autorisé a été programmé doit<br>être de logique 1 pour qu’une commande de démarrage puisse<br>être acceptée. Fct autorisé présente une fonction logique ET en<br>rapport avec la borne programmée pour[8] Démarrage,[14] Jog-<br>gingou[20] Gel sortie. Les deux conditions doivent être remplies<br>pour que le moteur puisse démarrer. Si l’autorisation de marche<br>est programmée sur plusieurs bornes,[52] Fct autoriséne doit<br>être de logique 1 que sur l’une des bornes pour pouvoir exécuter<br>la fonction. Le signal de sortie digitale de demande de marche ([8]<br>Démarrage,[14] Joggingou[20] Gel sortie) programmé au_groupe_<br>_de paramètres 5-3* Sorties digitales_ou au_groupe de paramètres 5-4*_<br>_Relais_n’est pas affecté par l’autorisation de marche.|
|||**REMARQUE**|
|||Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’un ordre de fonctionnement, jogging ou gel est<br>activé, la ligne d’état de l’affichage indique_Demande de fct_<br>ou_Demande de gel_.|
|[53]|Démar. mode local|L’émission d’un signal place le variateur en mode Hand on comme<br>si la touche [Hand On] avait été activée sur le LCP, et une com-<br>mande d’arrêt normale est annulée. En cas de déconnexion du<br>signal, le moteur s’arrête. Pour que les autres ordres de démar-<br>rage soient valides, une autre entrée digitale doit être attribuée<br>à[54] Démar.autoet un signal doit lui être appliqué. Les touches<br>[Hand On] et [Auto On] du LCP n’ont pas d’incidence. La touche<br>[Off] du LCP annule[53] Démar. mode localet[54] Démar.auto.<br>Appuyer sur [Hand On] ou [Auto On] pour activer de nouveau<br>[53] Démar. mode localet[54] Démar.auto. En l’absence de si-<br>gnal sur[53] Démar. mode localou[54] Démar.auto, le moteur<br>s’arrête même si une commande de démarrage normale a été ap-<br>pliquée. Si un signal est appliqué à la fois à[53] Démar. mode lo-<br>calet[54] Démar.auto, la fonction activée est Démar.auto. En cas<br>d’activation de la touche [Off] sur le LCP, le moteur s’arrête même<br>si le signal est sur[53] Démar. mode localet[54] Démar.auto.|
|[54]|Démar.auto|Cette sélection place le variateur en mode Auto comme si la<br>touche [Auto On] avait été activée. La fonction est similaire à[53]<br>Démar. mode local.|
|[55]|Augmenter pot. dig.|Augmenter le signal transmis à la fonction Potentiomètre digital<br>décrite dans le_groupe de paramètres 3-9* Potentiomètre dig_.|
|[56]|Diminuer pot. dig.|Diminuer le signal transmis à la fonction Potentiomètre digital dé-<br>crite dans le_groupe de paramètres 3-9* Potentiomètre dig_.|

<span id="page-157"></span>

|**Option**||**Fonction**|
|---|---|---|
|[57]|Effacer pot. dig.|Efface la référence du potentiomètre digital décrite dans le_groupe_<br>_de paramètres 3-9* Potentiomètre dig_|
|[60]|Compteur A (augm.)|(bornes 29 et 33 uniquement). Entrée servant à l’incrémentation<br>du compteur SLC.|
|[61]|Compteur A (dimin.)|(bornes 29 et 33 uniquement). Entrée servant à la décrémentation<br>du compteur SLC.|
|[62]|Reset compteur A|Entrée servant à la réinitialisation du compteur A.|
|[63]|Compteur B (augm.)|(bornes 29 et 33 uniquement). Entrée servant à l’incrémentation<br>du compteur SLC.|
|[64]|Compteur B (dimin.)|(bornes 29 et 33 uniquement). Entrée servant à la décrémentation<br>du compteur SLC.|
|[65]|Reset compteur B|Entrée servant à la réinitialisation du compteur B.|
|[66]|Mode veille|Force le variateur à passer en mode veille (voir le_groupe de para-_<br>_mètres 22-4* Mode veille_).|
|[68]|Act° tempo désact.|Les actions temporisées sont désactivées (voir le_groupe de para-_<br>_mètres 23-0* Actions tempo_).|
|[69]|Actions tjs désact.|Les actions temporisées sont réglées sur Actions tjs désact. (voir le<br>_groupe de paramètres 23-0* Actions tempo_).|
|[70]|Actions tjs activées|Les actions temporisées sont réglées sur Actions tjs activées (voir<br>le_groupe de paramètres 23-0* Actions tempo_).|
|[75]|Spécifique au MCO||
|[78]|RAZ mot maintenance|Remet à 0 toutes les données duparamètre 16-96 Mot<br>maintenance.|
|[80]|Carte PTC 1|Toutes les entrées digitales peuvent être réglées sur[80] Carte<br>PTC 1. Cependant, une seule entrée digitale doit être réglée sur ce<br>choix.|
|[96]|Perte secteur||
|[97]|Perte secteur contact NF||
|[120]|Démar.pomp.princ.||
|[121]|Altern.pompe princ.||
|[130]|Verrouill. pomp1||
|[131]|Verrouill. pomp2||
|[132]|Verrouill. pomp3||
|[139]|Verrouill. pomp.1 inv.||
|[140]|Verrouill. pomp.2 inv.||
|[141]|Verrouill. pomp.3 inv.||
|[190]|Fire mode ref bit 0|Permet de choisir l’une des huit références prédéfinies, conformé-<br>ment auTableau<br>23<br>.|
|[191]|Fire mode ref bit 1|Permet de choisir l’une des huit références prédéfinies, conformé-<br>ment auTableau<br>23<br>.|

<span id="page-158"></span>

|**Option**||**Fonction**|
|---|---|---|
|[192]|Fire mode ref bit 2|Permet de choisir l’une des huit références prédéfinies, conformé-<br>ment auTableau<br>23<br>.|
|[193]|Firemode setup bit 0|Basculer entre les process du mode incendie 1-4 dans le_groupe de_<br>_paramètres 24-0* Mode incendie_et le_groupe de paramètres 24-2*_<br>_Fire Mode 2_sans modifier le process de démarrage pour le reste<br>des paramètres.|
|[194]|Firemode setup bit 1|Basculer entre les process du mode incendie 1-4 dans le_groupe de_<br>_paramètres 24-0* Mode incendie_et le_groupe de paramètres 24-2*_<br>_Fire Mode 2_sans modifier le process de démarrage pour le reste<br>des paramètres.|
|[195]|Test fire mode|Activation du mode incendie via leparamètre 24-09<br>Trait.alarm.mode incendie, option[2] Arrêt ttes alrm/testavec ar-<br>rêt sur toutes les alarmes et en mode de fonctionnement normal.<br>La temporisation de test est définie auparamètre 24-42 Timeout<br>for Fire Mode Test, et le compte à rebours démarre lorsque le<br>signal de test est actif.|
|[196]|Reset fire mode|En fonctionnement en mode incendie avec des signaux<br>d’impulsion (paramètre 24-43 Fire Mode Signal Operation, option<br>[2] Impulse, set-reset), le signal de reset s’arrête lors du fonction-<br>nement en mode incendie.|

## 5-10 E.digit.born.18

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction dans la plage d’entrées digitales disponibles. Toutes les fonctions sont décrites dans le Tableau 22, le Tableau 24, le Tableau 26 et le Tableau 28.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif||
|[1]|Reset||
|[2]|Lâchage||
|[3]|Roue libre NF||
|[5]|Frein NF-CC||
|[6]|Arrêt NF||
|[7]|Verrouillage ext.||
|[8]|Démarrage||
|[9]|Impulsion démarrage||
|[10]|Inversion||

![](../../_img/p0158-07.png){width=701px}

<span id="page-159"></span>

|**Option**|**Nom**<br>**Description**|
|---|---|
|[11]|Démarrage avec inv.|
|[14]|Jogging|
|[15]|Réf. prédéfinie active|
|[16]|Réf prédéfinie bit 0|
|[17]|Réf prédéfinie bit 1|
|[18]|Réf prédéfinie bit 2|
|[19]|Gel référence|
|[20]|Gel sortie|
|[21]|Plus Vite|
|[22]|Moins Vite|
|[23]|Sélect.proc.bit 0|
|[24]|Sélect.proc.bit 1|
|[34]|Bit rampe 0|
|[36]|Defaut secteur|
|[37]|Mode incendie|
|[52]|Fct autorisé|
|[53]|Démar. mode local|
|[54]|Démar.auto|
|[55]|Augmenter pot. dig.|
|[56]|Diminuer pot. dig.|
|[57]|Effacer pot. dig.|
|[62]|Reset compteur A|
|[65]|Reset compteur B|
|[66]|Mode veille|
|[68]|Act° tempo désact.|
|[69]|Actions tjs désact.|
|[70]|Actions tjs activées|
|[75]|Spécifique au MCO|
|[78]|RAZ mot maintenance|
|[80]|Carte PTC 1|
|[96]|Perte secteur|
|[97]|Perte secteur contact NF|
|[120]|Démar.pomp.princ.|
|[121]|Altern.pompe princ.|
|[130]|Verrouill. pomp1|
|[131]|Verrouill. pomp2|
|[132]|Verrouill. pomp3|

<span id="page-160"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[139]|Verrouill. pomp.1 inv.||
|[140]|Verrouill. pomp.2 inv.||
|[141]|Verrouill. pomp.3 inv.||
|[190]|Fire mode ref bit 0||
|[191]|Fire mode ref bit 1||
|[192]|Fire mode ref bit 2||
|[193]|Fire mode setup bit 0||
|[194]|Fire mode setup bit 1||
|[195]|Test fire mode||
|[196]|Reset fire mode||

## 5-11 E.digit.born.19

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Les options de ce paramètre sont les mêmes que celles répertoriées pour le paramètre 5-10 E.digit.born.18.

## 5-12 E.digit.born.27

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles répertoriées pour le paramètre 5-10 E.digit.born.18.

## 5-13 E.digit.born.29

|Valeur par défaut.|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction dans la gamme d’entrées digitales disponibles et parmi les options supplémentaires [60] Compteur A (augm.), _[61] Compteur A (dimin.)_ , [63] Compteur B (augm.) et [64] Compteur B (dimin.). Compteurs utilisés dans les fonctions de contrôle logique avancé. Toutes les fonctions sont décrites dans le Tableau 22, le Tableau 24, le Tableau 26 et le Tableau 28.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif||
|[1]|Reset||
|[2]|Lâchage||

![](../../_img/p0160-12.png){width=701px}

<span id="page-161"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]|Roue libre NF||
|[5]|Frein NF-CC||
|[6]|Arrêt NF||
|[7]|Verrouillage ext.||
|[8]|Démarrage||
|[9]|Impulsion démarrage||
|[10]|Inversion||
|[11]|Démarrage avec inv.||
|[14]|Jogging||
|[15]|Réf. prédéfinie active||
|[16]|Réf prédéfinie bit 0||
|[17]|Réf prédéfinie bit 1||
|[18]|Réf prédéfinie bit 2||
|[19]|Gel référence||
|[20]|Gel sortie||
|[21]|Plus Vite||
|[22]|Moins Vite||
|[23]|Sélect.proc.bit 0||
|[24]|Sélect.proc.bit 1||
|[30]|Entrée compteur||
|[32]|Pulse input||
|[34]|Bit rampe 0||
|[36]|Defaut secteur||
|[37]|Mode incendie||
|[52]|Fct autorisé||
|[53]|Démar. mode local||
|[54]|Démar.auto||
|[55]|Augmenter pot. dig.||
|[56]|Diminuer pot. dig.||
|[57]|Effacer pot. dig.||
|[60]|Compteur A (augm.)||
|[61]|Compteur A (dimin.)||
|[62]|Reset compteur A||
|[63]|Compteur B (augm.)||
|[64]|Compteur B (dimin.)||
|[65]|Reset compteur B||
|[66]|Mode veille||

<span id="page-162"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[68]|Act° tempo désact.||
|[69]|Actions tjs désact.||
|[70]|Actions tjs activées||
|[75]|Spécifique au MCO||
|[78]|RAZ mot maintenance||
|[80]|Carte PTC 1||
|[96]|Perte secteur||
|[97]|Perte secteur contact NF||
|[120]|Démar.pomp.princ.||
|[121]|Altern.pompe princ.||
|[130]|Verrouill. pomp1||
|[131]|Verrouill. pomp2||
|[132]|Verrouill. pomp3||
|[139]|Verrouill. pomp.1 inv.||
|[140]|Verrouill. pomp.2 inv.||
|[141]|Verrouill. pomp.3 inv.||
|[190]|Fire mode ref bit 0||
|[191]|Fire mode ref bit 1||
|[192]|Fire mode ref bit 2||
|[193]|Fire mode setup bit 0||
|[194]|Fire mode setup bit 1||
|[195]|Test fire mode||
|[196]|Reset fire mode||

## 5-14 E.digit.born.32

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles répertoriées pour le paramètre 5-10 E.digit.born.18.

## 5-15 E.digit.born.33

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles du paramètre 5-13 E.digit.born.29.

<span id="page-163"></span>

## 5-16 Borne X30/2

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Les options de ce paramètre sont les mêmes que celles répertoriées pour le paramètre 5-10 E.digit.born.18.

## 5-17 E.digit.born. X30/3

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles répertoriées pour le paramètre 5-10 E.digit.born.18.

## 5-18 E.digit.born. X30/4

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Les options de ce paramètre sont les mêmes que celles répertoriées pour le paramètre 5-10 E.digit.born.18.

## Paramètre 5-19 Arrêt de sécurité borne 37

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Les options [4] Alarme PTC 1 à [9] PTC 1 & relais W/A sont uniquement disponibles lorsque le VLT® PTC Thermistor Card MCB 112 est connecté.

**REMARQUE**

Sélectionner Auto reset/Avertissement permet le redémarrage automatique du variateur.

Utiliser ce paramètre pour configurer la fonctionnalité Safe Torque Off. Un message d’avertissement fait tourner le variateur en roue libre et permet le redémarrage automatique. Un message d’alarme fait tourner le variateur en roue libre et nécessite un redémarrage manuel (via un bus de terrain, une E/S digitale ou en appuyant sur [RESET] sur le LCP). Lorsque le VLT® PTC Thermistor Card MCB 112 est monté, configurer les options PTC pour bénéficier pleinement de la gestion des alarmes.

<span id="page-164"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]|Alarme arrêt sécur.|Met le variateur en roue libre lorsque la fonction Safe Torque Off<br>est activée. Reset manuel depuis le LCP, une entrée digitale ou le<br>bus de terrain.|
|[3]|Avert. arrêt sécurité|Met le variateur en roue libre lorsque la fonction Safe Torque Off<br>est activée (borne 37 inactive). Lorsque le circuit de Safe Torque<br>Off est rétabli, le variateur continue sans reset manuel.|
|[4]|Alarme PTC 1|Met le variateur en roue libre lorsque la fonction Safe Torque Off<br>est activée. Reset manuel depuis le LCP, une entrée digitale ou le<br>bus de terrain.|
|[5]|Avertissement PTC 1|Met le variateur en roue libre lorsque la fonction Safe Torque Off<br>est activée (borne 37 inactive). Lorsque le circuit de Safe Torque<br>Off est rétabli, le variateur continue sans reset manuel, à moins<br>qu’une entrée digitale réglée sur[80] Carte PTC 1ne soit toujours<br>activée.|
|[6]|PTC 1 & relais A|Cette option est utilisée lorsque le VLT® PTC Thermistor Card MCB<br>112 est relié à un bouton d’arrêt via un relais de sécurité à la borne<br>37. Met le variateur en roue libre lorsque la fonction Safe Torque<br>Off est activée. Reset manuel depuis le LCP, une entrée digitale ou<br>le bus de terrain.|
|[7]|PTC 1 & relais W|Cette option est utilisée lorsque le VLT® PTC Thermistor Card<br>MCB 112 est relié à un bouton d’arrêt via un relais de sécurité à la<br>borne 37. Met le variateur en roue libre lorsque la fonction Safe<br>Torque Off est activée (borne 37 inactive). Lorsque le circuit de<br>Safe Torque Off est rétabli, le variateur continue sans reset manuel,<br>à moins qu’une entrée digitale réglée sur[80] Carte PTC 1ne soit<br>toujours activée.|
|[8]|PTC 1 & relais A/W|Cette option permet l’utilisation d’une combinaison d’alarme et<br>d’avertissement.|
|[9]|PTC 1 & relais W/A|Cette option permet d’utiliser une combinaison d’avertissement<br>et d’alarme.|

**Tableau 29: Vue d’ensemble des fonctions, alarmes et avertissements**

|**Fonction**|**Numéro**|**PTC**|**Relais**|
|---|---|---|---|
|Pas de fonction|[0]|–|–|
|Alarme Safe Torque Off|[1]*|–|Safe Torque Off [A68<sup>(1)</sup>]|
|Avertissement Safe Torque Off|[3]|–|Safe Torque Off [W68]|
|Alarme PTC 1|[4]|PTC 1 Safe Torque Off [A71]|–|
|Avertissement PTC 1|[5]|PTC 1 Safe Torque Off [W71]|–|
|PTC 1 et relais A|[6]|PTC 1 Safe Torque Off [A71]|Safe Torque Off [A68]|
|PTC 1 et relais W|[7]|PTC 1 Safe Torque Off [W71]|Safe Torque Off [W68]|
|PTC 1 et relais A/W|[8]|PTC 1 Safe Torque Off [A71]|Safe Torque Off [W68]|
|PTC 1 et relais W/A|[9]|PTC 1 Safe Torque Off [W71]|Safe Torque Off [A68]|

_1) W signifie avertissement et A signifie alarme._

<span id="page-165"></span>

Une panne dangereuse liée à la fonction STO génère l’ _alarme 72, Panne danger_ .

## 5-20 E.digit.born. X46/1

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Toutes les fonctions sont décrites dans le <u>Tableau 22, le Tableau 24, le Tableau 26</u> et le Tableau 28.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif||
|[1]|Reset||
|[2]|Lâchage||
|[3]|Roue libre NF||
|[5]|Frein NF-CC||
|[6]|Arrêt NF||
|[7]|Verrouillage ext.||
|[8]|Démarrage||
|[9]|Impulsion démarrage||
|[10]|Inversion||
|[11]|Démarrage avec inv.||
|[14]|Jogging||
|[15]|Réf. prédéfinie active||
|[16]|Réf prédéfinie bit 0||
|[17]|Réf prédéfinie bit 1||
|[18]|Réf prédéfinie bit 2||
|[19]|Gel référence||
|[20]|Gel sortie||
|[21]|Plus Vite||
|[22]|Moins Vite||
|[23]|Sélect.proc.bit 0||
|[24]|Sélect.proc.bit 1||
|[34]|Bit rampe 0||
|[36]|Defaut secteur||
|[37]|Mode incendie||
|[52]|Fct autorisé||
|[53]|Démar. mode local||
|[54]|Démar.auto||
|[55]|Augmenter pot. dig.||

![](../../_img/p0165-06.png){width=720px}

<span id="page-166"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[56]|Diminuer pot. dig.||
|[57]|Effacer pot. dig.||
|[62]|Reset compteur A||
|[65]|Reset compteur B||
|[66]|Mode veille||
|[68]|Act° tempo désact.||
|[69]|Actions tjs désact.||
|[70]|Actions tjs activées||
|[75]|Spécifique au MCO||
|[78]|RAZ mot maintenance||
|[80]|Carte PTC 1||
|[96]|Perte secteur||
|[97]|Perte secteur contact NF||
|[120]|Démar.pomp.princ.||
|[121]|Altern.pompe princ.||
|[130]|Verrouill. pomp1||
|[131]|Verrouill. pomp2||
|[132]|Verrouill. pomp3||
|[139]|Verrouill. pompe 1 inv.||
|[140]|Verrouill. pompe 2 inv.||
|[141]|Verrouill. pompe 3 inv.||
|[190]|Fire mode ref bit 0||
|[191]|Fire mode ref bit 1||
|[192]|Fire mode ref bit 2||
|[195]|Test fire mode||
|[196]|Reset fire mode||

## 5-21 E.digit.born. X46/3

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles du paramètre 5-20 E.digit.born. X46/1.

## 5-22 E.digit.born. X46/5

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|

![](../../_img/p0166-07.png){width=701px}

<span id="page-167"></span>

|Type de données :<br>Uint8|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles du paramètre 5-20 E.digit.born. X46/1.

## 5-23 E.digit.born. X46/7

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles du paramètre 5-20 E.digit.born. X46/1.

## 5-24 Terminal X46/9

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Les options de ce paramètre sont les mêmes que celles du paramètre 5-20 E.digit.born. X46/1.

## 5-25 E.digit.born. X46/11

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Les options de ce paramètre sont les mêmes que celles du paramètre 5-20 E.digit.born. X46/1.

## 5-26 E.digit.born. X46/13

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Les options de ce paramètre sont les mêmes que celles du paramètre 5-20 E.digit.born. X46/1.
