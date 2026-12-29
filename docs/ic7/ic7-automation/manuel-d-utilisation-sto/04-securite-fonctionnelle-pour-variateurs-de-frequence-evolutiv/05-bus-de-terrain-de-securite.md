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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Signal</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>iPar_OK</td><td>Inutilisé.</td></tr>
<tr><td>1</td><td>Device_Fault</td><td>Défaut dans l’appareil F</td></tr>
<tr><td>2</td><td>CE_CRC</td><td>Défaut de communication : CRC</td></tr>
<tr><td>3</td><td>WD_timeout</td><td>Défaut de communication : temporisation de surveillance</td></tr>
<tr><td>4</td><td>FV_activated</td><td>Valeurs de sécurité intégrée (FV) activées.</td></tr>
<tr><td>5</td><td>Toggle_d</td><td>Bit de basculement (appareil F)</td></tr>
<tr><td>6</td><td>Cons_nr_R</td><td>Le numéro consécutif a été réinitialisé.</td></tr>
<tr><td>7</td><td>–</td><td>Réservé</td></tr>
</table>
</div>

**Tableau 24: Description de l’octet de contrôle PROFIsafe**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Signal</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>iPar_EN</td><td>Inutilisé.</td></tr>
<tr><td>1</td><td>OA_Req</td><td>Acquittement par l’opérateur</td></tr>
<tr><td>2</td><td>R_cons_nr</td><td>Réinitialiser le numéro consécutif</td></tr>
<tr><td>3</td><td>–</td><td>Réservé</td></tr>
<tr><td>4</td><td>Activate_FV</td><td>Valeurs de sécurité intégrée (FV) à activer.</td></tr>
<tr><td>5</td><td>Toggle_h</td><td>Bit de basculement (hôte F)</td></tr>
<tr><td>6</td><td>–</td><td>Réservé</td></tr>
<tr><td>7</td><td>–</td><td>Réservé</td></tr>
</table>
</div>

## 4.5.4 Paramétrage pour PROFIsafe

Lors de l’utilisation de PROFIsafe, le protocole nécessite l’envoi de paramètres de sécurité spécifiques (paramètres F) de l’hôte F vers l’appareil F. Ces valeurs de paramètres doivent être définies sur le variateur via MyDrive® Insight et sur l’hôte F via son outil de configuration. Au démarrage, les valeurs de l’hôte F sont transmises au variateur, et le variateur les compare aux valeurs du variateur. Les valeurs configurées pour l’hôte F et l’appareil F doivent être identiques pour que la communication de sécurité démarre.

La couche de sécurité commence chaque fois que le canal de communication (PROFINET) communique de manière cyclique. Un échec de l’initialisation du protocole PROFIsafe n’affecte pas la communication cyclique PROFINET. La communication cyclique PROFINET peut être utilisée pour lire les informations de diagnostic en cas d’échec du paramétrage PROFIsafe.

**Tableau 25: Paramètres dans le PLC de sécurité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Valeur</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Adresse source F</td><td>Adresse PROFIsafe du PLC.</td></tr>
<tr><td>Adresse de destination F</td><td>La valeur doit être identique à l’adresse de destination F sur le va-riateur de fréquence.</td></tr>
</table>
</div>

<span id="page-38"></span>

Sécurité fonctionnelle pour iC7-Automation > Manuel d’utilisation > Sécurité fonctionnelle pour variateurs de fréquence, évolutive (+BEF2)

**Tableau 25: Paramètres dans le PLC de sécurité -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Valeur</strong></th><th><strong>Description</strong></th></tr>
<tr><td>F_WD_Time</td><td>La valeur doit être identique à F_WD_Time sur le variateur de fré-quence.</td></tr>
<tr><td>Télégramme de sécurité et données F-E/S du télégramme de sécu-rité</td><td>La valeur doit être identique au télégramme de sécurité dans le variateur. Les données F-E/S doivent être mappées comme décrit dans les tableaux dans 4.5.8 Mot de contrôle PROFIsafe et 4.5.9 Mot d’état PROFIsafe.</td></tr>
</table>
</div>

Les paramètres liés à PROFIsafe suivants ne peuvent pas être modifiés dans le variateur. Ils doivent avoir la même valeur dans la communication du PLC de sécurité vers la puce de passerelle dans le variateur via PROFIsafe. Les valeurs du tableau suivant sont définies dans le fichier de description GSD du bus de terrain, qui est fourni par Danfoss pour la puce de passerelle dans le variateur, et ne doivent pas être modifiées.

IMPORTANT : Le variateur présente le type 1 de F-Address-Check, ce qui signifie que seul F_DestAdd est vérifié par le variateur.

IMPORTANT : Effectuer un essai de mise en service pour s’assurer de l’exactitude du paramètre i du variateur.

**Tableau 26: Paramètres F non modifiables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Valeur</strong></th><th><strong>Unité</strong></th><th><strong>Description</strong></th></tr>
<tr><td>F check iPar</td><td>0 = NoCheck (pas de vérifica-tion)</td><td>–</td><td>Contrôle iPar spécifique au fa-bricant.</td></tr>
<tr><td>F CRC length</td><td>0 = 3 octets ou 4 octets CRC<sup>(1)</sup></td><td>–</td><td>Longueur de signature CRC2.</td></tr>
<tr><td>F block ID</td><td>1 = F iPar CRC dans le bloc de paramètres F</td><td>–</td><td>Identification du type de bloc de paramètres.</td></tr>
<tr><td>F Par version</td><td>1 = V2 Mode</td><td>–</td><td>Numéro de version des paramètres F.</td></tr>
<tr><td>F SIL</td><td>8 = SIL 3</td><td>–</td><td>Niveau SIL utilisé par<br>l’appareil F.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symbole</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>DAT</td><td>Temps d’acquittement du dispositif</td><td>60 ms pour l’ensemble du système de variateur de fréquence.</td></tr>
<tr><td>HAT</td><td>Temps d’acquittement de l’hôte</td><td>Spécifique à l’application.</td></tr>
<tr><td>BT</td><td>Temps de cycle du bus</td><td>Le temps de cycle du bus.</td></tr>
</table>
</div>

Le paramètre F F_WD_Time doit avoir une valeur légèrement supérieure à la somme de DAT, HAT et le double du temps de transfert de bus. Il est recommandé de ne pas dépasser la valeur calculée de plus de 30 %. Si le temps de surveillance réglé est plus court, cela n’affecte pas la sécurité d’un système, mais peut provoquer un défaut et entraîner l’arrêt du variateur de fréquence.

Par exemple, si HAT est de 4 ms et que le temps de cycle PROFINET est de 4 ms, F_WD_Time doit être réglé sur :

REMARQUE : En cas d’interférences électromagnétiques extrêmes, les systèmes de communication utilisent des mécanismes de réessai pour augmenter la robustesse du système. Avant de régler le paramètre F_WD_Time, il est recommandé de déterminer le nombre de tentatives pour chaque connexion et d’ajuster le temps de surveillance minimum si nécessaire.

## 4.5.6 Temps de réponse de la fonction de sécurité (SFRT) PROFIsafe

PROFIsafe spécifie un temps de réponse de la fonction de sécurité (SFRT) pendant lequel le système de sécurité doit réagir à un défaut du système. Le SFRT comprend toutes les temporisations individuelles, y compris les temps de transfert de bus. Tous ces éléments ont des temporisations minimales et maximales, et la temporisation réelle se situe probablement entre ces valeurs. Pour des raisons de sécurité, chaque cycle de communication comporte son propre temps de surveillance WDTimei après lequel l’état de sécurité est activé si un défaut se produit dans ce cycle de communication.

Le temps de réponse de la fonction de sécurité est calculé selon la formule suivante :

**Tableau 28: Composants du calcul du temps de réponse de la fonction de sécurité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abréviation</strong></th><th><strong>Définition</strong></th></tr>
<tr><td>SFRT</td><td>Temps de réponse de la fonction de sécurité</td></tr>
<tr><td>WCDTi</td><td>Pire temporisation possible de l’entité i</td></tr>
<tr><td>WDTimei</td><td>Temps de surveillance de l’entité i. Voir 4.5.5 Temps de surveillance PROFIsafe.</td></tr>
</table>
</div>

Ajouter les pires temporisations possibles aux composants du système de sécurité pour obtenir la pire temporisation possible totale, comme indiqué dans le Tableau 29.

<span id="page-40"></span>

Sécurité fonctionnelle pour iC7-Automation > Manuel d’utilisation > Sécurité fonctionnelle pour variateurs de fréquence, évolutive (+BEF2)

**Tableau 29: Paramètres de temps**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Dispositif</strong></th><th><strong>Pire temporisation possible</strong></th><th><strong>Temps de surveillance</strong></th></tr>
<tr><td>L’ensemble du système de variateur de fré-quence</td><td>120 ms</td><td>250 ms minimum recommandé</td></tr>
</table>
</div>

## 4.5.7 PROFIdrive sur PROFIsafe

Le variateur prend en charge le télégramme standard PROFIsafe 30. Les sections suivantes décrivent le télégramme standard PROFIdrive sur PROFIsafe 30 bits. Dans un programme de PLC, adresser les fonctions de sécurité avec des bits et non des octets.

L’octet 0 est PROFIdrive spécifique à PROFIsafe et l’octet 1 est spécifique au fournisseur.

## 4.5.8 Mot de contrôle PROFIsafe

**Tableau 30: Mot de contrôle PROFIsafe**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bit</strong></th><th><strong>Nom</strong></th><th><strong>Informations complémentaires</strong></th></tr>
<tr><td rowspan="4">Octet 0</td><td>0</td><td>STO</td><td>–</td></tr>
<tr><td>1</td><td>SS1_INSTANCE_1</td><td>–</td></tr>
<tr><td>2-6</td><td>Non pris en charge</td><td>Les bits non pris en charge sont réglés sur 0.</td></tr>
<tr><td>7</td><td>INTERNAL_EVENT_ACK</td><td>–</td></tr>
<tr><td rowspan="2">Octet 1</td><td>0</td><td>ACK_SAFETY</td><td>–</td></tr>
<tr><td>1-7</td><td>Non pris en charge</td><td>Les bits non pris en charge sont réglés sur 0.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bit</strong></th><th><strong>Nom</strong></th><th><strong>Informations complémentaires</strong></th></tr>
<tr><td rowspan="4">Octet 0</td><td>0</td><td>POWER_REMOVED</td><td>Si la fonction STO est déclenchée par l’entrée digitale de sécurité ou par l’expiration de la temporisation SS1, ce bit indique également « actif ».</td></tr>
<tr><td>1</td><td>SS1_INSTANCE_1</td><td>Si SS1 est déclenché par l’entrée digitale de sécurité, ce bit indique également « actif ».</td></tr>
<tr><td>2-6</td><td>Non pris en charge</td><td>Les bits non pris en charge sont réglés sur 0.</td></tr>
<tr><td>7</td><td>INTERNAL_EVENT</td><td>–</td></tr>
<tr><td rowspan="4">Octet 1</td><td>0</td><td>SAFETY_EVENT</td><td>–</td></tr>
<tr><td>1-2</td><td>Non pris en charge</td><td>Les bits non pris en charge sont réglés sur 0.</td></tr>
<tr><td>3</td><td>SAFE_INPUT</td><td>État des bornes X31/X32 pour l’entrée de sécurité</td></tr>
<tr><td>4-7</td><td>Non pris en charge</td><td>Les bits non pris en charge sont réglés sur 0.</td></tr>
</table>
</div>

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
