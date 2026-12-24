# 4.5 Bus de terrain de sécurité

## 4.5.1 PROFIsafe

PROFIsafe est un protocole de sécurité supplémentaire en plus d’un système de transmission standard (PROFINET/PROFIBUS). PROFIsafe utilise plusieurs technologies pour garantir la validité et l’état de la communication par bus de terrain, ce qui permet de l’utiliser de manière fiable avec des dispositifs de sécurité.

Ces mesures sont, entre autres :

- Numérotation séquentielle.

- Contrôle du temps de surveillance avec acquittement.

- Nom de code par relation de communication.

<span id="page-36"></span>

- Contrôle de redondance cyclique pour l’intégrité des données.

La communication via les systèmes de transmission non sécurisés est appelée le « canal noir ».

![](../_img/p0036-03.png){width=682px}

**Illustration 13: Communication PROFIsafe**

## 4.5.2 Système PROFIsafe

Le variateur peut communiquer avec le PLC de sécurité via PROFINET. Les données échangées incluent des données liées à la sécurité et des données de traitement non sécurisées. Pour les données liées à la sécurité, cela passe par la trame PROFIsafe et correspond au format PROFIdrive.

Le variateur prend en charge PROFIsafe V2.4 et V2.6. La version V2.6 est compatible avec la version V2.4. Pour une flexibilité et une commodité maximales, le fichier GSD contient deux modules. Sélectionner l’un des modules suivants en fonction des exigences pour configurer la communication entre le PLC et le variateur :

- Télégramme standard 30 (PROFIsafe 2.4) : Somme de contrôle CRC 3 octets

- Télégramme standard 30 (PROFIsafe 2.6.1) : Somme de contrôle CRC 4 octets

## 4.5.3 Trame PROFIsafe

La trame PROFIsafe, qui est échangée entre le PLC de sécurité (hôte F) et le suiveur de sécurité (appareil F), comprend :

- Des données d’E/S de sécurité (F-E/S) utilisées pour contrôler le processus de sécurité du variateur.

- Un octet d’état/de contrôle utilisé pour la communication PROFIsafe.

- Une signature CRC, qui assure la validité de la trame.

![](../_img/p0036-15.png){width=682px}

**Illustration 14: Structure de la trame PROFIsafe (S=trame standard)**

Pour indiquer, surveiller et définir l’état de sécurité de l’appareil F, voir les descriptions des octets d’état et de contrôle aux Tableau 23 et <u>Tableau 24.</u>

Pour plus de détails, se reporter à _PROFIsafe – Profil de technologie de sécurité dans les spécifications techniques de PROFIBUS DP et PROFINET IO_ .

<span id="page-37"></span>

**Tableau 23: Description de l’octet d’état PROFIsafe**

|**Bit**|**Signal**|**Description**|
|---|---|---|
|0|iPar_OK|Inutilisé.|
|1|Device_Fault|Défaut dans l’appareil F|
|2|CE_CRC|Défaut de communication : CRC|
|3|WD_timeout|Défaut de communication : temporisation<br>de surveillance|
|4|FV_activated|Valeurs de sécurité intégrée (FV) activées.|
|5|Toggle_d|Bit de basculement (appareil F)|
|6|Cons_nr_R|Le numéro consécutif a été réinitialisé.|
|7|–|Réservé|

**Tableau 24: Description de l’octet de contrôle PROFIsafe**

|**Bit**|**Signal**|**Description**|
|---|---|---|
|0|iPar_EN|Inutilisé.|
|1|OA_Req|Acquittement par l’opérateur|
|2|R_cons_nr|Réinitialiser le numéro consécutif|
|3|–|Réservé|
|4|Activate_FV|Valeurs de sécurité intégrée (FV) à activer.|
|5|Toggle_h|Bit de basculement (hôte F)|
|6|–|Réservé|
|7|–|Réservé|

## 4.5.4 Paramétrage pour PROFIsafe

Lors de l’utilisation de PROFIsafe, le protocole nécessite l’envoi de paramètres de sécurité spécifiques (paramètres F) de l’hôte F vers l’appareil F. Ces valeurs de paramètres doivent être définies sur le variateur via MyDrive® Insight et sur l’hôte F via son outil de configuration. Au démarrage, les valeurs de l’hôte F sont transmises au variateur, et le variateur les compare aux valeurs du variateur. Les valeurs configurées pour l’hôte F et l’appareil F doivent être identiques pour que la communication de sécurité démarre.

La couche de sécurité commence chaque fois que le canal de communication (PROFINET) communique de manière cyclique. Un échec de l’initialisation du protocole PROFIsafe n’affecte pas la communication cyclique PROFINET. La communication cyclique PROFINET peut être utilisée pour lire les informations de diagnostic en cas d’échec du paramétrage PROFIsafe.

**Tableau 25: Paramètres dans le PLC de sécurité**

|**Valeur**|**Description**|
|---|---|
|Adresse source F|Adresse PROFIsafe du PLC.|
|Adresse de destination F|La valeur doit être identique à l’adresse de destination F sur le va-|
||riateur de fréquence.|

<span id="page-38"></span>

Sécurité fonctionnelle pour iC7-Automation > Manuel d’utilisation > Sécurité fonctionnelle pour variateurs de fréquence, évolutive (+BEF2)

**Tableau 25: Paramètres dans le PLC de sécurité -** (suite)

|**Valeur**|**Description**|
|---|---|
|F_WD_Time|La valeur doit être identique à F_WD_Time sur le variateur de fré-|
||quence.|
|Télégramme de sécurité et données F-E/S du télégramme de sécu-|La valeur doit être identique au télégramme de sécurité dans le|
|rité|variateur. Les données F-E/S doivent être mappées comme décrit|
||dans les tableaux dans4.5.8<br>Mot de contrôle PROFIsafe<br> et4.5.9|
||Mot d’état PROFIsafe<br>.|

Les paramètres liés à PROFIsafe suivants ne peuvent pas être modifiés dans le variateur. Ils doivent avoir la même valeur dans la communication du PLC de sécurité vers la puce de passerelle dans le variateur via PROFIsafe. Les valeurs du tableau suivant sont définies dans le fichier de description GSD du bus de terrain, qui est fourni par Danfoss pour la puce de passerelle dans le variateur, et ne doivent pas être modifiées.

IMPORTANT : Le variateur présente le type 1 de F-Address-Check, ce qui signifie que seul F_DestAdd est vérifié par le variateur.

IMPORTANT : Effectuer un essai de mise en service pour s’assurer de l’exactitude du paramètre i du variateur.

**Tableau 26: Paramètres F non modifiables**

|**Paramètre**|**Valeur**|**Unité**|**Description**|
|---|---|---|---|
|F check iPar|0 = NoCheck (pas de vérifica-<br>tion)|–|Contrôle iPar spécifique au fa-<br>bricant.|
|F CRC length|0 = 3 octets ou 4 octets CRC<sup>(1)</sup>|–|Longueur de signature CRC2.|
|F block ID|1 = F iPar CRC dans le bloc de<br>paramètres F|–|Identification du type de bloc<br>de paramètres.|
|F Par version|1 = V2 Mode|–|Numéro de version des<br>paramètres F.|
|F SIL|8 = SIL 3|–|Niveau SIL utilisé par<br>l’appareil F.|

_1) Selon la version de PROFIsafe : V2.4, CRC 3 octets ; V2.6, CRC 4 octets._

## 4.5.5 Temps de surveillance PROFIsafe

Utiliser le temps de surveillance du paramètre F (F_WD_Time) pour déterminer un temps de surveillance pour la communication entre l’hôte F et l’appareil F.

Le temps de surveillance minimum se divise en 4 parties :

- DAT = temps d’acquittement du dispositif. L’appareil F reçoit une trame, la traite et prépare une nouvelle trame à envoyer.

- Bus = temps de transfert de la trame du variateur de fréquence à l’hôte F.

- HAT = temps d’acquittement de l’hôte. L’hôte F reçoit une trame, la traite et prépare une nouvelle trame.

- Bus = temps de transfert de la trame de l’hôte F au variateur de fréquence.

<span id="page-39"></span>

Sécurité fonctionnelle pour variateurs de fréquence, évolutive (+BEF2) < Sécurité fonctionnelle pour iC7-Automation < Manuel d’utilisation

||94.10<br>F WD Time (minimum)|
|---|---|
||30bu8|
|DAT<br>Bus|e<br>Bus<br>HAT|

**Illustration 15: Temps de surveillance PROFIsafe**

Parfois, il est difficile de déterminer le temps de transfert de bus utilisé pour calculer le temps de surveillance. Pour plus d’informations sur les temps de cycle, voir les manuels d’utilisation du bus de terrain spécifique. Le paramètre F_WD_Time peut être calculé à l’aide de la formule suivante :

**Tableau 27: Parties du temps du surveillance**

|**Symbole**|**Nom**|**Description**|
|---|---|---|
|DAT|Temps d’acquittement du dispositif|60 ms pour l’ensemble du système de variateur de|
|||fréquence.|
|HAT|Temps d’acquittement de l’hôte|Spécifique à l’application.|
|BT|Temps de cycle du bus|Le temps de cycle du bus.|

Le paramètre F F_WD_Time doit avoir une valeur légèrement supérieure à la somme de DAT, HAT et le double du temps de transfert de bus. Il est recommandé de ne pas dépasser la valeur calculée de plus de 30 %. Si le temps de surveillance réglé est plus court, cela n’affecte pas la sécurité d’un système, mais peut provoquer un défaut et entraîner l’arrêt du variateur de fréquence.

Par exemple, si HAT est de 4 ms et que le temps de cycle PROFINET est de 4 ms, F_WD_Time doit être réglé sur :

REMARQUE : En cas d’interférences électromagnétiques extrêmes, les systèmes de communication utilisent des mécanismes de réessai pour augmenter la robustesse du système. Avant de régler le paramètre F_WD_Time, il est recommandé de déterminer le nombre de tentatives pour chaque connexion et d’ajuster le temps de surveillance minimum si nécessaire.

## 4.5.6 Temps de réponse de la fonction de sécurité (SFRT) PROFIsafe

PROFIsafe spécifie un temps de réponse de la fonction de sécurité (SFRT) pendant lequel le système de sécurité doit réagir à un défaut du système. Le SFRT comprend toutes les temporisations individuelles, y compris les temps de transfert de bus. Tous ces éléments ont des temporisations minimales et maximales, et la temporisation réelle se situe probablement entre ces valeurs. Pour des raisons de sécurité, chaque cycle de communication comporte son propre temps de surveillance WDTimei après lequel l’état de sécurité est activé si un défaut se produit dans ce cycle de communication.

Le temps de réponse de la fonction de sécurité est calculé selon la formule suivante :

**Tableau 28: Composants du calcul du temps de réponse de la fonction de sécurité**

|**Abréviation**|**Définition**|
|---|---|
|SFRT|Temps de réponse de la fonction de sécurité|
|WCDTi|Pire temporisation possible de l’entité i|
|WDTimei|Temps de surveillance de l’entité i. Voir 4.5.5<br>Temps de surveillance PROFIsafe<br>.|

Ajouter les pires temporisations possibles aux composants du système de sécurité pour obtenir la pire temporisation possible totale, comme indiqué dans le Tableau 29.

<span id="page-40"></span>

Sécurité fonctionnelle pour iC7-Automation > Manuel d’utilisation > Sécurité fonctionnelle pour variateurs de fréquence, évolutive (+BEF2)

**Tableau 29: Paramètres de temps**

|**Dispositif**|**Pire temporisation possible**|**Temps de surveillance**|
|---|---|---|
|L’ensemble du système de variateur de fré-|120 ms|250 ms minimum recommandé|
|quence|||

## 4.5.7 PROFIdrive sur PROFIsafe

Le variateur prend en charge le télégramme standard PROFIsafe 30. Les sections suivantes décrivent le télégramme standard PROFIdrive sur PROFIsafe 30 bits. Dans un programme de PLC, adresser les fonctions de sécurité avec des bits et non des octets.

L’octet 0 est PROFIdrive spécifique à PROFIsafe et l’octet 1 est spécifique au fournisseur.

## 4.5.8 Mot de contrôle PROFIsafe

**Tableau 30: Mot de contrôle PROFIsafe**

|**Octet**|**Bit**|**Nom**|**Informations complémentaires**|
|---|---|---|---|
|Octet 0|0|STO|–|
||1|SS1_INSTANCE_1|–|
||2-6|Non pris en charge|Les bits non pris en charge sont<br>réglés sur 0.|
||7|INTERNAL_EVENT_ACK|–|
|Octet 1|0|ACK_SAFETY|–|
||1-7|Non pris en charge|Les bits non pris en charge sont<br>réglés sur 0.|

- Octet 0 Bit 0, STO

   - ¢ Bit 0.0=0, Safe Torque Off (aucune activation).

   - ¢ Bit 0.0=1, absence de Safe Torque Off.

- Octet 0 Bit 1, SS1_INSTANCE_1

   - ¢ Bit 0.1=0, arrêt de sécurité 1 (aucune activation).

   - ¢ Bit 0.1=1, absence d’arrêt de sécurité 1.

- Octet 0 Bit 7, INTERNAL_EVENT_ACK

   - ¢ Lorsque cette valeur de bit passe de 1 à 0 (front 1→0), un acquittement est donné au tampon des défauts de sécurité. Les défauts dans le tampon des défauts de sécurité sont basculés vers la dernière situation de défaut acquittée. Les défauts toujours présents ou ne pouvant pas être acquittés réapparaissent dans la situation de défaut réel. Pour plus d’informations, consulter la description du profil PROFIdrive sur <u>[www.profibus.com.](https://www.profibus.com)</u>

- Octet 1 Bit 0, ACK_SAFETY

   - ¢ Acquitter la fonction de sécurité (1 → 0) pour STO

<span id="page-41"></span>

## 4.5.9 Mot d’état PROFIsafe

**Tableau 31: Mot d’état PROFIsafe**

|**Octet**|**Bit**|**Nom**|**Informations complémentaires**|
|---|---|---|---|
|Octet 0|0|POWER_REMOVED|Si la fonction STO est déclenchée par l’entrée digitale de<br>sécurité ou par l’expiration de la temporisation SS1, ce<br>bit indique également « actif ».|
||1|SS1_INSTANCE_1|Si SS1 est déclenché par l’entrée digitale de sécurité, ce<br>bit indique également « actif ».|
||2-6|Non pris en charge|Les bits non pris en charge sont réglés sur 0.|
||7|INTERNAL_EVENT|–|
|Octet 1|0|SAFETY_EVENT|–|
||1-2|Non pris en charge|Les bits non pris en charge sont réglés sur 0.|
||3|SAFE_INPUT|État des bornes X31/X32 pour l’entrée de sécurité|
||4-7|Non pris en charge|Les bits non pris en charge sont réglés sur 0.|

- Octet 0 Bit 0, STO

   - ¢ Bit 0.0=0, Safe Torque Off inactive.

   - ¢ Bit 0.0=1, Safe Torque Off active (activation unique).

- Octet 0 Bit 1, SS1_INSTANCE_1

   - ¢ Bit 0.1=0, instance 1 arrêt de sécurité 1 inactive.

   - ¢ Bit 0.1=1, instance 1 arrêt de sécurité 1 (activation unique).

- Octet 0 Bit 7, INTERNAL_EVENT

   - ¢ Bit 0.7=0, aucun défaut de sécurité.

   - ¢ Bit 0.7=1, présence d’un défaut de sécurité.

- Octet 1 Bit 0 SAFETY_EVENT

   - ¢ 1 : Une fonction de sécurité non acquittée est active (STO). Le nœud de sécurité du variateur attend un acquittement via ACK_SAFETY ou une entrée de sécurité locale.

   - ¢ 0: Acquittement non nécessaire.

- Octet 1 Bit 3 SAFE_INPUT

   - ¢ 1 : Entrée de sécurité locale à l’état demandé.

   - ¢ 0: Entrée de sécurité locale pas à l’état demandé.
