# 4.7 Groupe de paramètres 5- Digital In/Out

## 4.7.1 5-0* Digital I/O mode

Paramètres de configuration du mode E/S (NPN ou PNP) et du choix entre entrée ou sortie.

#### 5-00 Digital Input Mode

|**Valeur par défaut :**|[0] PNP|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|False|
|||**l’exploitation :**||

Régler sur le mode NPN ou PNP pour les entrées digitales 18, 19 et 27.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|PNP|Action sur les impulsions directionnelles positives (0). Les|
|||systèmes PNP sont ramenés à la terre (GND).|
|[1]|NPN|Action sur les impulsions directionnelles négatives (1). Les|
|||systèmes NPN sont réglés sur +24 V en interne dans le variateur.|

#### 5-03 Digital Input 29 Mode

|**Valeur par défaut :**|[0] PNP|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Faux|
|||**l’exploitation :**||

Régler sur le mode NPN ou PNP pour l’entrée digitale 29.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|PNP|Régler sur le mode PNP pour les entrées digitales 29.|
|[1]|NPN|Régler sur le mode NPN pour les entrées digitales 29.|

## 4.7.2 5-1* Digital Inputs

Paramètres de configuration des fonctions d’entrée aux bornes d’entrée. Les entrées digitales permettent de sélectionner diverses fonctions du variateur.

**Tableau 11: Référence prédéfinie sélectionnée (** paramètre 3-10 Preset Reference **)**

|**Référence prédéfinie**|**Référence prédéfinie bit 2**|**Référence prédéfinie bit 1**|**Référence prédéfinie bit 0**|
|---|---|---|---|
|**sélectionnée :**||||
|Référence prédéfinie 0|0|0|0|
|Référence prédéfinie 1|0|0|1|

<span id="page-81"></span>

**Tableau 11: Référence prédéfinie sélectionnée (** paramètre 3-10 Preset Reference **) - (suite)**

|**Référence prédéfinie**<br>**sélectionnée :**|**Référence prédéfinie bit 2**|**Référence prédéfinie bit 1**|**Référence prédéfinie bit 0**|
|---|---|---|---|
|Référence prédéfinie 2|0|1|0|
|Référence prédéfinie 3|0|1|1|
|Référence prédéfinie 4|1|0|0|
|Référence prédéfinie 5|1|0|1|
|Référence prédéfinie 6|1|1|0|
|Référence prédéfinie 7|1|1|1|

**Tableau 12: Référence prédéfinie de mode incendie multiple sélectionnée (** paramètre 24-08 Mul FM Preset Reference **)**

|**Référence prédéfinie de**<br>**mode incendie multiple**<br>**sélectionnée :**|**Référence de mode incendie**<br>**bit 2**|**Référence de mode incendie**<br>**bit 1**|**Référence de mode incendie**<br>**bit 0**|
|---|---|---|---|
|Réf. prédéf. mode incendie 0|0|0|0|
|Réf. prédéf. mode incendie 1|0|0|1|
|Réf. prédéf. mode incendie 2|0|1|0|
|Réf. prédéf. mode incendie 3|0|1|1|
|Réf. prédéf. mode incendie 4|1|0|0|
|Réf. prédéf. mode incendie 5|1|0|1|
|Réf. prédéf. mode incendie 6|1|1|0|
|Réf. prédéf. mode incendie 7|1|1|1|

#### 5-10 Terminal 18 Digital Input

|**Valeur par défaut :**|[8] Start|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 18.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|No operation|Pas de réaction aux signaux transmis à la borne.|
|[1]|Reset|Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées<br>peuvent être réinitialisées.|
|[2]|Coast inverse|Laisser le moteur en fonctionnement libre. Logique 0=>arrêt en<br>roue libre.|
|[3]|Coast and reset inverse|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre et réinitialise. Logique 0=>arrêt en roue<br>libre et reset.|

<span id="page-82"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[4]|Quick stop inverse|Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini auparamètre 3-81 Quick Stop<br>Ramp Time. Après la rampe de décélération, l’arbre se trouve en<br>fonctionnement libre.|
|[5]|DC-brake inverse|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps, voir leparamètre 2-01 DC Brake Current. La<br>fonction est uniquement active lorsque leparamètre 2-02 DC<br>Braking Timeest différent de 0. Cette sélection est impossible<br>lorsque leparamètre 1-10 Motor Constructionest réglé sur[1] PM<br>non-salient SPM.|
|[6]|Stop inverse|Génère la fonction d’arrêt lorsque la borne sélectionnée passe du<br>niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction<br>du temps de rampe sélectionné.|
|[7]|External Interlock|Présente la même fonction que Coast stop, inverse, mais External<br>interlock génère le message d’alarme_external fault_sur l’affichage<br>lorsque la borne programmée pour Coast inverse est la logique 0.<br>En cas de programmation pour verrouillage externe, le message<br>d’alarme est aussi actif via les sorties digitales et les sorties relais.<br>Si le problème à l’origine du verrouillage externe est corrigé,<br>l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un<br>bus de terrain ou de la touche [_Reset_].|
|[8]*|Start|Sélectionner le démarrage pour une commande de démarrage/<br>d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale<br>18 par défaut).|
|[9]|Latched start|Si une impulsion est appliquée pendant au moins 2 ms, le moteur<br>démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.|
|[10]|Reversing|Changer le sens de rotation de l’arbre moteur. Le signal d’inversion<br>change seulement le sens de rotation. Il n’active pas la fonction<br>au démarrage. Sélectionner[2] Both directionsauparamètre 4-10<br>Motor Speed Direction. 0 = normal, 1 = reversing.|
|[11]|Start reversing|À utiliser pour un démarrage/arrêt et pour l’inversion au même<br>moment. Aucun signal sur[8] Startn’est autorisé en même temps.<br>0 = stop, 1 = start reversing.|
|[14]|Jog|Utilisé pour activer la fréquence de jogging. Voir leparamètre 3-11<br>Jog Speed [Hz]. (Entrée digitale 29 par défaut).|
|[16]|Preset ref bit 0|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[17]|Preset ref bit 1|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[18]|Preset ref bit 2|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|

<span id="page-83"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[19]|Freeze reference|Geler la référence réelle. La référence gelée représente<br>maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit<br>toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et leparamètre 3-52 Ramp 2 Ramp Down Time) dans la plage<br>paramètre 3-02 Minimum Reference-paramètre 3-03 Maximum<br>Reference.|
|[20]|Freeze output|Gèle la référence réelle. La référence gelée représente maintenant<br>le point activé/la condition afin que l’accélération et la<br>décélération puissent être utilisées. En cas d’utilisation de<br>l’accélération/décélération, le changement de vitesse suit toujours<br>la rampe 2.|
|[21]|Speed up|Pour contrôler de manière numérique l’accélération et la<br>décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output.<br>Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est<br>activée pendant plus de 400 ms, la référence résultante accélère<br>conformément à la rampe 1 duparamètre 3-41 Ramp 1 Ramp Up<br>Time.|
|[22]|Speed down|Identique à[21] Speed up, mais la référence diminue.|
|[23]|Set-up select bit 0|Sélectionne l’un des deux process. Régler leparamètre 0-10 Active<br>Set-upsur[9] Multi Set-up.|
|[34]|Ramp bit 0|Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne<br>rampe 1, alors que le niveau logique 1 sélectionne rampe 2.|
|[37]|Fire Mode|L’application d’un signal active le variateur en mode incendie et<br>toutes les autres commandes sont ignorées. Voir legroupe de<br>paramètres 24-0* Fire Mode.|

<span id="page-84"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[52]|Run permissive|La borne d’entrée, pour laquelle l’autorisation de marche est<br>programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche<br>présente une fonction logique ET en rapport avec la borne<br>programmée pour[8] Start,[14] Jog, ou[20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur<br>puisse démarrer. Si l’autorisation de marche est programmée sur<br>plusieurs bornes, elle ne doit être de niveau logique 1 que sur<br>l’une des bornes pour pouvoir exécuter la fonction. L’autorisation<br>de marche n’affecte pas le signal de sortie digitale de demande<br>de marche ([8] Start,[14] Jog, ou[20] Freeze Output) programmé<br>augroupe de paramètres 5-3* Digital Outputs, ou augroupe de<br>paramètres 5-4* Relays.|
|||**REMARQUE**|
|||Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique_Run_<br>_Requested_,_Jog Requested_, ou_Freeze Requested_.|
|[53]|Hand start|L’application d’un signal place le variateur en mode Hand on<br>comme si la touche [_Hand On_] était enfoncée, et une commande<br>d’arrêt normale est annulée. En cas de déconnexion du signal, le<br>moteur s’arrête. Pour que les autres commandes de démarrage<br>soient valides, attribuer une autre entrée digitale à_Auto Start_et<br>appliquer un signal. Les touches [_Hand On_] et [_Auto On_] n’ont<br>aucune incidence. La touche [_Off_] annule_Hand Start_et_Auto Start_.<br>Appuyer sur [_Hand On_] ou [_Auto On_] pour réactiver_Hand Start_et<br>_Auto Start_. En l’absence de signal sur_Hand Start_ou_Auto Start_, le<br>moteur s’arrête même si une commande de démarrage normale<br>a été appliquée. Si un signal est appliqué à la fois à_Hand Start_et<br>_Auto Start_, la fonction activée est_Auto Start_.|
|[54]|Auto start|L’application d’un signal place le variateur en mode Auto comme<br>si la touche [_Auto On_] était enfoncée. Voir également[53] Hand<br>Start.|
|[60]|Counter A (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[61]|Counter A (down)|Entrée servant à la décrémentation du compteur SLC.|
|[62]|Reset Counter A|Entrée servant à la réinitialisation du compteur A.|
|[63]|Counter B (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[64]|Counter B (down)|Entrée servant à la décrémentation du compteur SLC.|
|[65]|Reset Counter B|Entrée servant à la réinitialisation du compteur B.|
|[101]|Sleep|L’application d’un signal place le variateur en mode veille.|
|[190]|Fire Mode Ref Bit 0|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[191]|Fire mode ref bit 1|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|

![](../_img/p0084-02.png){width=705px}

<span id="page-85"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[192]|Fire Mode Ref Bit 2|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[197]|Ref.source 1/2 selection|Sélectionner leparamètre 3-15 Reference 1 Sourceou le<br>paramètre 3-16 Reference 2 Sourceen tant que référence externe.|

#### 5-11 Terminal 19 Digital Input

|**Valeur par défaut :**|[0] No operation|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 19.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|No operation|Pas de réaction aux signaux transmis à la borne.|
|[1]|Reset|Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées<br>peuvent être réinitialisées.|
|[2]|Coast inverse|Laisser le moteur en fonctionnement libre. Logique 0=>arrêt en<br>roue libre.|
|[3]|Coast and reset inverse|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre et réinitialise le variateur. Logique<br>0=>arrêt en roue libre et reset.|
|[4]|Quick stop inverse|Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini auparamètre 3-81 Quick Stop<br>Ramp Time. Après la rampe de décélération, l’arbre se trouve en<br>fonctionnement libre.|
|[5]|DC-brake inverse|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps, voir leparamètre 2-01 DC Brake Current. La<br>fonction est uniquement active lorsque leparamètre 2-02 DC<br>Braking Timeest différent de 0. Cette sélection est impossible<br>lorsque leparamètre 1-10 Motor Constructionest réglé sur[1] PM<br>non-salient SPM.|
|[6]|Stop inverse|Génère la fonction d’arrêt lorsque la borne sélectionnée passe du<br>niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction<br>du temps de rampe sélectionné.|
|[7]|External Interlock|Présente la même fonction que Coast stop, inverse, mais External<br>interlock génère le message d’alarme_external fault_sur l’affichage<br>lorsque la borne programmée pour Coast inverse est la logique 0.<br>En cas de programmation pour verrouillage externe, le message<br>d’alarme est aussi actif via les sorties digitales et les sorties relais.<br>Si le problème à l’origine du verrouillage externe est corrigé,<br>l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un<br>bus de terrain ou de la touche [_Reset_].|

<span id="page-86"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[8]*|Start|Sélectionner le démarrage pour une commande de démarrage/<br>d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale<br>18 par défaut).|
|[9]|Latched start|Si une impulsion est appliquée pendant au moins 2 ms, le moteur<br>démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.|
|[10]|Reversing|Changer le sens de rotation de l’arbre moteur. Le signal d’inversion<br>change seulement le sens de rotation. Il n’active pas la fonction<br>au démarrage. Sélectionner[2] Both directionsauparamètre 4-10<br>Motor Speed Direction. 0 = normal, 1 = reversing.|
|[11]|Start reversing|À utiliser pour un démarrage/arrêt et pour l’inversion au même<br>moment. Aucun signal sur[8] Startn’est autorisé en même temps.<br>0 = stop, 1 = start reversing.|
|[14]|Jog|Utilisé pour activer la fréquence de jogging. Voir leparamètre 3-11<br>Jog Speed [Hz]. (Entrée digitale 29 par défaut).|
|[16]|Preset ref bit 0|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[17]|Preset ref bit 1|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[18]|Preset ref bit 2|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[19]|Freeze reference|Geler la référence réelle. La référence gelée représente<br>maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit<br>toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et leparamètre 3-52 Ramp 2 Ramp Down Time) dans la plage<br>paramètre 3-02 Minimum Reference-paramètre 3-03 Maximum<br>Reference.|
|[20]|Freeze output|Gèle la référence réelle. La référence gelée représente maintenant<br>le point activé/la condition afin que l’accélération et la<br>décélération puissent être utilisées. En cas d’utilisation de<br>l’accélération/décélération, le changement de vitesse suit toujours<br>la rampe 2.|
|[21]|Speed up|Pour contrôler de manière numérique l’accélération et la<br>décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output.<br>Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est<br>activée pendant plus de 400 ms, la référence résultante accélère<br>conformément à la rampe 1 duparamètre 3-41 Ramp 1 Ramp Up<br>Time.|
|[22]|Speed down|Identique à[21] Speed up, mais la référence diminue.|
|[23]|Set-up select bit 0|Sélectionne l’un des deux process. Régler leparamètre 0-10 Active<br>Set-upsur[9] Multi Set-up.|
|[34]|Ramp bit 0|Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne<br>rampe 1, alors que le niveau logique 1 sélectionne rampe 2.|

<span id="page-87"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[37]|Fire Mode|L’application d’un signal active le variateur en mode incendie et<br>toutes les autres commandes sont ignorées. Voir legroupe de<br>paramètres 24-0* Fire Mode.|
|[52]|Run permissive|La borne d’entrée, pour laquelle l’autorisation de marche est<br>programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche<br>présente une fonction logique ET en rapport avec la borne<br>programmée pour[8] Start,[14] Jog, ou[20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur<br>puisse démarrer. Si l’autorisation de marche est programmée sur<br>plusieurs bornes, elle ne doit être de niveau logique 1 que sur<br>l’une des bornes pour pouvoir exécuter la fonction. L’autorisation<br>de marche n’affecte pas le signal de sortie digitale de demande<br>de marche ([8] Start,[14] Jog, ou[20] Freeze Output) programmé<br>augroupe de paramètres 5-3* Digital Outputs, ou augroupe de<br>paramètres 5-4* Relays.|
|||**REMARQUE**|
|||Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique_Run_<br>_Requested_,_Jog Requested_, ou_Freeze Requested_.|
|[53]|Hand start|L’application d’un signal place le variateur en mode Hand on<br>comme si la touche [_Hand On_] était enfoncée, et une commande<br>d’arrêt normale est annulée. En cas de déconnexion du signal, le<br>moteur s’arrête. Pour que les autres commandes de démarrage<br>soient valides, attribuer une autre entrée digitale à_Auto Start_et<br>appliquer un signal. Les touches [_Hand On_] et [_Auto On_] n’ont<br>aucune incidence. La touche [_Off_] annule_Hand Start_et_Auto Start_.<br>Appuyer sur [_Hand On_] ou [_Auto On_] pour réactiver_Hand Start_et<br>_Auto Start_. En l’absence de signal sur_Hand Start_ou_Auto Start_, le<br>moteur s’arrête même si une commande de démarrage normale<br>a été appliquée. Si un signal est appliqué à la fois à_Hand Start_et<br>_Auto Start_, la fonction activée est_Auto Start_.|
|[54]|Auto start|L’application d’un signal place le variateur en mode Auto comme<br>si la touche [_Auto On_] était enfoncée. Voir également[53] Hand<br>Start.|
|[60]|Counter A (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[61]|Counter A (down)|Entrée servant à la décrémentation du compteur SLC.|
|[62]|Reset Counter A|Entrée servant à la réinitialisation du compteur A.|
|[63]|Counter B (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[64]|Counter B (down)|Entrée servant à la décrémentation du compteur SLC.|
|[65]|Reset Counter B|Entrée servant à la réinitialisation du compteur B.|
|[101]|Sleep|L’application d’un signal place le variateur en mode veille.|
|[190]|Fire Mode Ref Bit 0|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|

![](../_img/p0087-02.png){width=705px}

<span id="page-88"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[191]|Fire mode ref bit 1|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[192]|Fire Mode Ref Bit 2|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[197]|Ref.source 1/2 selection|Sélectionner leparamètre 3-15 Reference 1 Sourceou le<br>paramètre 3-16 Reference 2 Sourceen tant que référence externe.|

#### 5-12 Terminal 27 Digital Input

|**Valeur par défaut :**|[2] Coast inverse|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 27.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|No operation|Pas de réaction aux signaux transmis à la borne.|
|[1]|Reset|Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées<br>peuvent être réinitialisées.|
|[2]|Coast inverse|Laisser le moteur en fonctionnement libre. Logique 0=>arrêt en<br>roue libre.|
|[3]|Coast and reset inverse|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre et réinitialise le variateur. Logique<br>0=>arrêt en roue libre et reset.|
|[4]|Quick stop inverse|Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini auparamètre 3-81 Quick Stop<br>Ramp Time. Après la rampe de décélération, l’arbre se trouve en<br>fonctionnement libre.|
|[5]|DC-brake inverse|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps, voir leparamètre 2-01 DC Brake Current. La<br>fonction est uniquement active lorsque leparamètre 2-02 DC<br>Braking Timeest différent de 0. Cette sélection est impossible<br>lorsque leparamètre 1-10 Motor Constructionest réglé sur[1] PM<br>non-salient SPM.|
|[6]|Stop inverse|Génère la fonction d’arrêt lorsque la borne sélectionnée passe du<br>niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction<br>du temps de rampe sélectionné.|
|[7]|External Interlock|Présente la même fonction que Coast stop, inverse, mais External<br>interlock génère le message d’alarme_external fault_sur l’affichage<br>lorsque la borne programmée pour Coast inverse est la logique 0.<br>En cas de programmation pour verrouillage externe, le message<br>d’alarme est aussi actif via les sorties digitales et les sorties relais.<br>Si le problème à l’origine du verrouillage externe est corrigé,<br>l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un<br>bus de terrain ou de la touche [_Reset_].|

<span id="page-89"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[8]*|Start|Sélectionner le démarrage pour une commande de démarrage/<br>d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale<br>18 par défaut).|
|[9]|Latched start|Si une impulsion est appliquée pendant au moins 2 ms, le moteur<br>démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.|
|[10]|Reversing|Changer le sens de rotation de l’arbre moteur. Le signal d’inversion<br>change seulement le sens de rotation. Il n’active pas la fonction<br>au démarrage. Sélectionner[2] Both directionsauparamètre 4-10<br>Motor Speed Direction. 0 = normal, 1 = reversing.|
|[11]|Start reversing|À utiliser pour un démarrage/arrêt et pour l’inversion au même<br>moment. Aucun signal sur[8] Startn’est autorisé en même temps.<br>0 = stop, 1 = start reversing.|
|[14]|Jog|Utilisé pour activer la fréquence de jogging. Voir leparamètre 3-11<br>Jog Speed [Hz]. (Entrée digitale 29 par défaut).|
|[16]|Preset ref bit 0|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[17]|Preset ref bit 1|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[18]|Preset ref bit 2|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[19]|Freeze reference|Geler la référence réelle. La référence gelée représente<br>maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit<br>toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et leparamètre 3-52 Ramp 2 Ramp Down Time) dans la plage<br>paramètre 3-02 Minimum Reference-paramètre 3-03 Maximum<br>Reference.|
|[20]|Freeze output|Gèle la référence réelle. La référence gelée représente maintenant<br>le point activé/la condition afin que l’accélération et la<br>décélération puissent être utilisées. En cas d’utilisation de<br>l’accélération/décélération, le changement de vitesse suit toujours<br>la rampe 2.|
|[21]|Speed up|Pour contrôler de manière numérique l’accélération et la<br>décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output.<br>Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est<br>activée pendant plus de 400 ms, la référence résultante accélère<br>conformément à la rampe 1 duparamètre 3-41 Ramp 1 Ramp Up<br>Time.|
|[22]|Speed down|Identique à[21] Speed up, mais la référence diminue.|
|[23]|Set-up select bit 0|Sélectionne l’un des deux process. Régler leparamètre 0-10 Active<br>Set-upsur multi setup.|
|[34]|Ramp bit 0|Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne<br>rampe 1, alors que le niveau logique 1 sélectionne rampe 2.|

<span id="page-90"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[37]|Fire Mode|L’application d’un signal active le variateur en mode incendie et<br>toutes les autres commandes sont ignorées. Voir legroupe de<br>paramètres 24-0* Fire Mode.|
|[52]|Run permissive|La borne d’entrée, pour laquelle l’autorisation de marche est<br>programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche<br>présente une fonction logique ET en rapport avec la borne<br>programmée pour[8] Start,[14] Jog, ou[20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur<br>puisse démarrer. Si l’autorisation de marche est programmée sur<br>plusieurs bornes, elle ne doit être de niveau logique 1 que sur<br>l’une des bornes pour pouvoir exécuter la fonction. L’autorisation<br>de marche n’affecte pas le signal de sortie digitale de demande<br>de marche ([8] Start,[14] Jog, ou[20] Freeze Output) programmé<br>augroupe de paramètres 5-3* Digital Outputs, ou augroupe de<br>paramètres 5-4* Relays.|
|||**REMARQUE**|
|||Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique_Run_<br>_Requested_,_Jog Requested_, ou_Freeze Requested_.|
|[53]|Hand start|L’application d’un signal place le variateur en mode Hand on<br>comme si la touche [_Hand On_] était enfoncée, et une commande<br>d’arrêt normale est annulée. En cas de déconnexion du signal, le<br>moteur s’arrête. Pour que les autres commandes de démarrage<br>soient valides, attribuer une autre entrée digitale à_Auto Start_et<br>appliquer un signal. Les touches [_Hand On_] et [_Auto On_] n’ont<br>aucune incidence. La touche [_Off_] annule_Hand Start_et_Auto Start_.<br>Appuyer sur [_Hand On_] ou [_Auto On_] pour réactiver_Hand Start_et<br>_Auto Start_. En l’absence de signal sur_Hand Start_ou_Auto Start_, le<br>moteur s’arrête même si une commande de démarrage normale<br>a été appliquée. Si un signal est appliqué à la fois à_Hand Start_et<br>_Auto Start_, la fonction activée est_Auto Start_.|
|[54]|Auto start|L’application d’un signal place le variateur en mode Auto comme<br>si la touche [_Auto On_] était enfoncée. Voir également[53] Hand<br>Start.|
|[60]|Counter A (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[61]|Counter A (down)|Entrée servant à la décrémentation du compteur SLC.|
|[62]|Reset Counter A|Entrée servant à la réinitialisation du compteur A.|
|[63]|Counter B (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[64]|Counter B (down)|Entrée servant à la décrémentation du compteur SLC.|
|[65]|Reset Counter B|Entrée servant à la réinitialisation du compteur B.|
|[101]|Sleep|L’application d’un signal place le variateur en mode veille.|
|[190]|Fire Mode Ref Bit 0|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|

![](../_img/p0090-02.png){width=705px}

<span id="page-91"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[191]|Fire mode ref bit 1|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[192]|Fire Mode Ref Bit 2|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[197]|Ref.source 1/2 selection|Sélectionner leparamètre 3-15 Reference 1 Sourceou le<br>paramètre 3-16 Reference 2 Sourceen tant que référence externe.|

#### 5-13 Terminal 29 Digital Input

|**Valeur par défaut :**|[14] Jog|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 29.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|No operation|Pas de réaction aux signaux transmis à la borne.|
|[1]|Reset|Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées<br>peuvent être réinitialisées.|
|[2]|Coast inverse|Laisser le moteur en fonctionnement libre. Logique 0=>arrêt en<br>roue libre.|
|[3]|Coast and reset inverse|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre et réinitialise le variateur. Logique<br>0=>arrêt en roue libre et reset.|
|[4]|Quick stop inverse|Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini auparamètre 3-81 Quick Stop<br>Ramp Time. Après la rampe de décélération, l’arbre se trouve en<br>fonctionnement libre.|
|[5]|DC-brake inverse|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps, voir leparamètre 2-01 DC Brake Current. La<br>fonction est uniquement active lorsque leparamètre 2-02 DC<br>Braking Timeest différent de 0. Cette sélection est impossible<br>lorsque leparamètre 1-10 Motor Constructionest réglé sur[1] PM<br>non-salient SPM.|
|[6]|Stop inverse|Génère la fonction d’arrêt lorsque la borne sélectionnée passe du<br>niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction<br>du temps de rampe sélectionné.|
|[7]|External Interlock|Présente la même fonction que Coast stop, inverse, mais External<br>interlock génère le message d’alarme_external fault_sur l’affichage<br>lorsque la borne programmée pour Coast inverse est la logique 0.<br>En cas de programmation pour verrouillage externe, le message<br>d’alarme est aussi actif via les sorties digitales et les sorties relais.<br>Si le problème à l’origine du verrouillage externe est corrigé,<br>l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un<br>bus de terrain ou de la touche [_Reset_].|

<span id="page-92"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[8]*|Start|Sélectionner le démarrage pour une commande de démarrage/<br>d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale<br>18 par défaut).|
|[9]|Latched start|Si une impulsion est appliquée pendant au moins 2 ms, le moteur<br>démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.|
|[10]|Reversing|Changer le sens de rotation de l’arbre moteur. Le signal d’inversion<br>change seulement le sens de rotation. Il n’active pas la fonction<br>au démarrage. Sélectionner[2] Both directionsauparamètre 4-10<br>Motor Speed Direction. 0 = normal, 1 = reversing.|
|[11]|Start reversing|À utiliser pour un démarrage/arrêt et pour l’inversion au même<br>moment. Aucun signal sur[8] Startn’est autorisé en même temps.<br>0 = stop, 1 = start reversing.|
|[14]|Jog|Utilisé pour activer la fréquence de jogging. Voir leparamètre 3-11<br>Jog Speed [Hz]. (Entrée digitale 29 par défaut).|
|[16]|Preset ref bit 0|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[17]|Preset ref bit 1|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[18]|Preset ref bit 2|Permet de choisir l’une des huit références prédéfinies,<br>conformément auTableau<br>11<br>.|
|[19]|Freeze reference|Geler la référence réelle. La référence gelée représente<br>maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit<br>toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et leparamètre 3-52 Ramp 2 Ramp Down Time) dans la plage<br>paramètre 3-02 Minimum Reference-paramètre 3-03 Maximum<br>Reference.|
|[20]|Freeze output|Gèle la référence réelle. La référence gelée représente maintenant<br>le point activé/la condition afin que l’accélération et la<br>décélération puissent être utilisées. En cas d’utilisation de<br>l’accélération/décélération, le changement de vitesse suit toujours<br>la rampe 2.|
|[21]|Speed up|Pour contrôler de manière numérique l’accélération et la<br>décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output.<br>Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est<br>activée pendant plus de 400 ms, la référence résultante accélère<br>conformément à la rampe 1 duparamètre 3-41 Ramp 1 Ramp Up<br>Time.|
|[22]|Speed down|Identique à[21] Speed up, mais la référence diminue.|
|[23]|Set-up select bit 0|Sélectionne l’un des deux process. Régler leparamètre 0-10 Active<br>Set-upsur multi setup.|

<span id="page-93"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[32]|Pulse input|Sélectionner Entrée impulsions si l’on utilise une séquence<br>d’impulsions comme référence ou signal de retour. La mise à<br>l’échelle est effectuée via legroupe de paramètres 5-5* Pulse<br>Input. Disponible uniquement pour la borne 29.|
|[34]|Ramp bit 0|Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne<br>rampe 1, alors que le niveau logique 1 sélectionne rampe 2.|
|[37]|Fire Mode|L’application d’un signal active le variateur en mode incendie et<br>toutes les autres commandes sont ignorées. Voir legroupe de<br>paramètres 24-0* Fire Mode.|
|[52]|Run permissive|La borne d’entrée, pour laquelle l’autorisation de marche est<br>programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche<br>présente une fonction logique ET en rapport avec la borne<br>programmée pour[8] Start,[14] Jog, ou[20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur<br>puisse démarrer. Si l’autorisation de marche est programmée sur<br>plusieurs bornes, elle ne doit être de niveau logique 1 que sur<br>l’une des bornes pour pouvoir exécuter la fonction. L’autorisation<br>de marche n’affecte pas le signal de sortie digitale de demande<br>de marche ([8] Start,[14] Jog, ou[20] Freeze Output) programmé<br>augroupe de paramètres 5-3* Digital Outputs, ou augroupe de<br>paramètres 5-4* Relays.|
|||**REMARQUE**|
|||Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique_Run_<br>_Requested_,_Jog Requested_, ou_Freeze Requested_.|
|[53]|Hand start|L’application d’un signal place le variateur en mode Hand on<br>comme si la touche [_Hand On_] était enfoncée, et une commande<br>d’arrêt normale est annulée. En cas de déconnexion du signal, le<br>moteur s’arrête. Pour que les autres commandes de démarrage<br>soient valides, attribuer une autre entrée digitale à_Auto Start_et<br>appliquer un signal. Les touches [_Hand On_] et [_Auto On_] n’ont<br>aucune incidence. La touche [_Off_] annule_Hand Start_et_Auto Start_.<br>Appuyer sur [_Hand On_] ou [_Auto On_] pour réactiver_Hand Start_et<br>_Auto Start_. En l’absence de signal sur_Hand Start_ou_Auto Start_, le<br>moteur s’arrête même si une commande de démarrage normale<br>a été appliquée. Si un signal est appliqué à la fois à_Hand Start_et<br>_Auto Start_, la fonction activée est_Auto Start_.|
|[54]|Auto start|L’application d’un signal place le variateur en mode Auto comme<br>si la touche [_Auto On_] était enfoncée. Voir également[53] Hand<br>Start.|
|[60]|Counter A (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[61]|Counter A (down)|Entrée servant à la décrémentation du compteur SLC.|
|[62]|Reset Counter A|Entrée servant à la réinitialisation du compteur A.|

<span id="page-94"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[63]|Counter B (up)|Entrée servant à l’incrémentation du compteur SLC.|
|[64]|Counter B (down)|Entrée servant à la décrémentation du compteur SLC.|
|[65]|Reset Counter B|Entrée servant à la réinitialisation du compteur B.|
|[101]|Sleep|L’application d’un signal place le variateur en mode veille.|
|[190]|Fire Mode Ref Bit 0|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[191]|Fire mode ref bit 1|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[192]|Fire Mode Ref Bit 2|Permet de choisir l’une des huit références de mode incendie,<br>conformément auTableau<br>12<br>.|
|[197]|Ref.source 1/2 selection|Sélectionner leparamètre 3-15 Reference 1 Sourceou le<br>paramètre 3-16 Reference 2 Sourceen tant que référence externe.|

## 4.7.3 5-4* Relays

Paramètres de configuration des fonctions de temporisation et de sortie des relais.

#### 5-40 Function Relay

|**Valeur par défaut :**|[0] No operation|**Type de paramètre :**|Option, tableau [2]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner des options pour définir la fonction des relais.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|No operation|Inactif.|
|[1]|Control Ready|La carte de commande reçoit la tension d’alimentation.|
|[2]|Drive ready|Le variateur est prêt à fonctionner et applique un signal<br>d’alimentation à la carte de commande.|
|[3]|Drive ready/remote control|Le variateur est prêt à fonctionner en mode Auto on.|
|[4]|Standby/no warning|Le variateur est prêt à fonctionner. Aucune commande de<br>démarrage ou d’arrêt n’a été donnée. Aucun avertissement n’a été<br>émis.|
|[5]|Drive running|Le moteur fonctionne.|
|[6]|Running/no warning|Le moteur tourne et aucun avertissement n’a été émis.|
|[7]|Run in range/no warning|Le moteur fonctionne dans les plages de courant programmées,<br>voir leparamètre 4-50 Warning Current Lowet leparamètre 4-51<br>Warning Current High. Aucun avertissement n’a été émis.|
|[8]|Run on ref/no warning|Le moteur fonctionne à la vitesse de référence et sans<br>avertissement.|
|[9]|Alarm|Une alarme active la sortie.|
|[10]|Alarm or warning|La sortie est activée par une alarme ou un avertissement.|

<span id="page-95"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[12]|Out of current range|Le courant du moteur n’est pas dans la plage définie auparamètre<br>4-50 Warning Current Lowet auparamètre 4-51 Warning Current<br>High.|
|[13]|Below current, low|Le courant du moteur est inférieur à la limite définie auparamètre<br>4-50 Warning Current Low.|
|[14]|Above current, high|Le courant du moteur est supérieur à la limite définie au<br>paramètre 4-51 Warning Current High.|
|[16]|Below speed, low|La fréquence de sortie du variateur est inférieure à la valeur<br>définie auparamètre 4-40 Warning Freq. basse.|
|[17]|Above speed, high|La fréquence de sortie du variateur est supérieure à la limite<br>définie auparamètre 4-41 Warning Freq. haute.|
|[19]|Below feedback, low|Le signal de retour est inférieur à la limite définie auparamètre<br>4-56 Warning Feedback Low.|
|[20]|Above feedback, high|Le signal de retour est supérieur à la limite définie auparamètre<br>4-57 Warning Feedback High.|
|[21]|Thermal warning|L’avertissement thermique s’active lorsque la limite de<br>température est dépassée dans le moteur, le variateur ou la<br>thermistance.|
|[22]|Ready, no thermal warning|Le variateur est prêt à fonctionner et il n’y a pas d’avertissement<br>thermique.|
|[23]|Remote, ready, no thermal warning|Le variateur est prêt à fonctionner en mode Auto et il n’y a pas<br>d’avertissement thermique.|
|[24]|Ready, Voltage OK|Le variateur est prêt à fonctionner et la tension réseau se situe<br>dans la plage spécifiée.|
|[25]|Reverse|Le moteur fonctionne/est prêt à fonctionner dans le sens horaire<br>lorsque le niveau logique est 0 et dans le sens antihoraire<br>lorsque le niveau logique est 1. La sortie change lorsqu’un signal<br>d’inversion est appliqué.|
|[26]|Bus OK|Active un échange de données au niveau du port de<br>communication série (absence de temporisation).|
|[35]|External Interlock|Voir entrée digitale.|
|[36]|Control word bit 11|Le bit 11 du mot de contrôle commande le relais.|
|[37]|Control word bit 12|Le bit 12 du mot de contrôle commande le relais.|
|[41]|Below reference, low|La référence est inférieure à la limite définie auparamètre 4-54<br>Warning Reference Low.|
|[42]|Above ref, high|La référence est supérieure à la limite définie auparamètre 4-55<br>Warning Reference High.|
|[45]|Bus Control|La sortie est configurée auparamètre 5-90 Digital & Relay Bus<br>Control.|
|[60]|Comparator 0|Voir legroupe de paramètres 13-1* Comparators. Si Comparator<br>0 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|

<span id="page-96"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[61]|Comparator 1|Voir legroupe de paramètres 13-1* Comparators. Si Comparator<br>1 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[62]|Comparator 2|Voir legroupe de paramètres 13-1* Comparators. Si Comparator<br>2 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[63]|Comparator 3|Voir legroupe de paramètres 13-1* Comparators. Si Comparator<br>3 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[64]|Comparator 4|Voir legroupe de paramètres 13-1* Comparators. Si Comparator<br>4 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[65]|Comparator 5|Voir legroupe de paramètres 13-1* Comparators. Si Comparator<br>5 est évalué comme étant vrai, la sortie augmente. Sinon, elle est<br>basse.|
|[70]|Logic rule 0|Voir legroupe de paramètres 13-4* Logic Rules. Si la règle logique<br>0 est évaluée comme étant vraie, la sortie augmente. Sinon, elle<br>est basse.|
|[71]|Logic rule 1|Voir legroupe de paramètres 13-4* Logic Rules. Si la règle logique<br>1 est évaluée comme étant vraie, la sortie augmente. Sinon, elle<br>est basse.|
|[72]|Logic rule 2|Voir legroupe de paramètres 13-4* Logic Rules. Si la règle logique<br>2 est évaluée comme étant vraie, la sortie augmente. Sinon, elle<br>est basse.|
|[73]|Logic rule 3|Voir legroupe de paramètres 13-4* Logic Rules. Si la règle logique<br>3 est évaluée comme étant vraie, la sortie augmente. Sinon, elle<br>est basse.|
|[74]|Logic rule 4|Voir legroupe de paramètres 13-4* Logic Rules. Si la règle logique<br>4 est évaluée comme étant vraie, la sortie augmente. Sinon, elle<br>est basse.|
|[75]|Logic rule 5|Voir legroupe de paramètres 13-4* Logic Rules. Si la règle logique<br>5 est évaluée comme étant vraie, la sortie augmente. Sinon, elle<br>est basse.|
|[80]|SL digital output A|Voir leparamètre 13-52 SL Controller Action. L’entrée augmente<br>dès lors que l’action logique avancée[38] Déf. sort. dig. A highest<br>exécutée. L’entrée diminue dès lors que l’action logique avancée<br>[32] Action Set dig. out. A lowest exécutée.|
|[81]|SL digital output B|Voir leparamètre 13-52 SL Controller Action. L’entrée augmente<br>dès lors que l’action logique avancée[39] Set dig. out. B highest<br>exécutée. L’entrée diminue dès lors que l’action logique avancée<br>[33] Action Set dig. out. B lowest exécutée.|
|[82]|SL digital output C|Voir leparamètre 13-52 SL Controller Action. L’entrée augmente<br>dès lors que l’action logique avancée[40] Set dig. out. C highest<br>exécutée. L’entrée diminue dès lors que l’action logique avancée<br>[34] Action Set dig. out. C lowest exécutée.|

<span id="page-97"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[83]|SL digital output D|Voir leparamètre 13-52 SL Controller Action. L’entrée augmente<br>dès lors que l’action logique avancée[41] Set dig. out. D highest<br>exécutée. L’entrée diminue dès lors que l’action logique avancée<br>[35] Action Set dig. out. D lowest exécutée.|
|[97]|Check Valve Monitor|Une condition de surveillance du clapet anti-retour a été détectée.<br>Activer la fonction auparamètre 22-04 Check Valve Monitor.|
|[160]|No alarm|La sortie est haute en l’absence d’alarmes.|
|[161]|Running reverse|La sortie est haute dès lors que le variateur fonctionne dans<br>le sens antihoraire (produit logique des bits d’état running et<br>reverse).|
|[165]|Local ref. active|La sortie est haute dès lors que la référence locale est activée par<br>la touche [_Hand On_] du LCP ou par une commande Hand On de<br>l’entrée digitale.|
|[166]|Remote ref. active|La sortie est haute dès lors que la référence distante est activée<br>par la touche [_Auto On_] du LCP ou par une commande Auto On de<br>l’entrée digitale.|
|[167]|Start command activ|La sortie est haute dès lors qu’il existe une commande de<br>démarrage active (à savoir via le raccordement du bus de l’entrée<br>digitale, [_Hand On_] ou [_Auto On_]) et qu’aucune commande d’arrêt<br>n’est active.|
|[168]|Drive in hand mode|La sortie est haute dès lors que le variateur est en mode Hand on<br>(comme indiqué par le voyant LED au-dessus de [_Hand On_]).|
|[169]|Drive in Auto mode|La sortie est haute dès lors que le variateur est en mode Auto on<br>(comme indiqué par le voyant LED au-dessus de [_Auto On_]).|
|[188]|AHF Capacitor Connect|Connecter ou déconnecter le condensateur AHF.|
|[190]|No-Flow|Une condition d’absence de débit a été détectée. Voir legroupe de<br>paramètres 22-2* No-Flow Detection.|
|[191]|Dry Pump|Une condition de pompe à sec a été détectée. Activer la fonction<br>dans leparamètre 22-26 Dry Pump Function.|
|[192]|End Of Curve|Une condition de fin de courbe a été détectée. Activer cette<br>fonction auparamètre 22-50 End of Curve Function.|
|[193]|Sleep Mode|Le variateur/système est passé en mode veille. Voir legroupe de<br>paramètres 22-4* Sleep Mode.|
|[194]|Broken Belt Function|Une condition de courroie cassée a été détectée. Activer la<br>fonction dans leparamètre 22-60 Broken Belt Function.|
|[196]|Fire Mode|Le variateur fonctionne en mode incendie. Voir legroupe de<br>paramètres 24-0* Fire Mode.|
|[198]|Drive Bypass|À utiliser comme signal pour activer un bipasse électromécanique<br>externe qui commute le moteur directement sur le secteur. Voir le<br>groupe de paramètres 24-1* Drive Bypass.|
|**5-41 On Delay, Relay**|||
|**Valeur par défaut :**|0.01 s|**Type de paramètre :**<br>Plage (0.00–600.00 s), tableau<br>[2]|

<span id="page-98"></span>

|**Process :**|Tous les process|**Indice de conversion :**|-2|
|---|---|---|---|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la temporisation de la durée d’enclenchement du relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Function Relay pour plus de détails.

![](../_img/p0098-03.png){width=684px}

**Illustration 12: On Delay, Relay**

Si la condition d’événement sélectionné est modifiée avant l’expiration du retard ON, la sortie relais n’est pas affectée.

#### 5-42 Off Delay, Relay

|**Valeur par défaut :**|0.01 s|**Type de paramètre :**|Plage (0.00–600.00 s), tableau<br>[2]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le délai de désactivation des relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Function Relay pour plus de détails. Si la condition d’événement sélectionné est modifiée avant l’expiration d’une temporisation, la sortie relais n’est pas affectée.

![](../_img/p0098-09.png){width=684px}

**Illustration 13: Off Delay, Relay**

Si la condition d’événement sélectionné est modifiée avant l’expiration du retard OFF, la sortie relais n’est pas affectée.

<span id="page-99"></span>

## 4.7.4 5-5* Pulse Input

Paramètres d’entrées impulsions servant à définir une fenêtre adaptée à la zone de référence des impulsions (configuration mise à l’échelle et filtre pour entrées impulsions). Les bornes d’entrée 29 agissent comme des entrées de référence de fréquence. Régler la borne 29 (paramètre 5-13 Terminal 29 Digital Input) sur [32] Pulse input. Si la borne 29 est utilisée comme entrée, régler le paramètre 5-02 Terminal 29 Mode sur [0] Input.

![](../_img/p0099-03.png){width=684px}

**Illustration 14: Pulse Input**

#### 5-50 Term. 29 Low Frequency

|**Valeur par défaut :**|20 Hz|**Type de paramètre :**|Plage (20–31999 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la limite de fréquence basse correspondant à la vitesse basse de l’arbre moteur (c.-à-d. la valeur de référence basse) au paramètre 5-52 Term. 29 Low Ref./Feedb. Value.

#### 5-51 Term. 29 High Frequency

|**Valeur par défaut :**|32000 Hz|**Type de paramètre :**|Plage (21–32000 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la limite de fréquence haute correspondant à la vitesse élevée de l’arbre moteur (c.-à-d. la valeur de référence haute) au paramètre 5-53 Term. 29 High Ref./Feedb. Value.

#### 5-52 Term. 29 Low Ref./Feedb. Value

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-4999.000–4999.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, p. ex.) correspondant à la fréq. d’impulsion définie au paramètre 5-50 Term. 29 Low Frequency.

<span id="page-100"></span>

#### 5-53 Term. 29 High Ref./Feedb. Value

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999.000–4999.000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, p. ex.) correspondant à la fréq. d’impulsion définie au paramètre 5-51 Term. 29 High Frequency.

#### 5-54 Term. 29 Pulse Filter Time Constant

|**Valeur par défaut :**|100 ms|**Type de paramètre :**|Plage (1–1000 ms)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|False|
|||**l’exploitation :**||

Saisir la constante du temps du filtre d’impulsions. Filtre d’impulsions atténue oscillations du signal de retour (avantage en cas de bruit). Une valeur élevée assure une meilleure atténuation mais accroît le retard via le filtre.

## 4.7.5 5-8* I/O Options

#### 5-80 AHF Cap Reconnect Delay

|**Valeur par défaut :**|25 s|**Type de paramètre :**|Plage (1–120 s)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Temporisation entre deux raccordements de condensateurs AHF consécutifs. La temporisation démarre à la déconnexion du condensateur AHF (qui se reconnectera à l’expiration de la temporisation) et lorsque la puissance du variateur est comprise entre 20 % et 30 % de la puissance nominale.

## 4.7.6 5-9* Bus Controlled

Ce groupe de paramètres sélectionne les sorties relais et digitales à l’aide du réglage du bus de terrain.

#### 5-90 Digital & Relay Bus Control

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre contient l’état des sorties digitales et des relais contrôlé par bus. Une logique 1 indique que la sortie est haute ou active. Une logique 0 indique que la sortie est basse ou inactive.

**Tableau 13: Fonctions de bit**

|**Bits**|**Fonctions**|
|---|---|
|Bit 0–3|Réservé|
|Bit 4|Borne sortie relais 1|

<span id="page-101"></span>

**Tableau 13: Fonctions de bit - (suite)**

|**Bits**|**Fonctions**|
|---|---|
|Bit 6–23|Réservé|
|Bit 24|Sortie digitale borne 42|
|Bit 26–31|Réservé|
