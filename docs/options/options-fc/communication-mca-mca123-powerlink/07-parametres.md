# 7 Paramètres

- 7.1 Groupe de paramètres 8-** Communication et option

|8-|01  Type contrôle||
|---|---|---|
|Op|tion:|Fonction:|
|||Le réglage de ce paramètre annule les<br>réglages des8-50 Sélect.roue libreà<br>8-56 Sélect. réf. par défaut.|
|[0]|Digital. et mot<br>ctrl.|Contrôle utilisant à la fois entrée digitale<br>et mot de contrôle.|
|[1]|Seulement digital|Contrôle utilisant des entrées digitales<br>uniquement.|
|[2]|Mot Contr.<br>seulement|Contrôle utilisant uniquement le mot de<br>contrôle.|

#### 8-02  Source mot de contrôle

Sélectionner la source du mot de contrôle : l'une des deux interfaces série ou des quatre options installées. Lors de la mise sous tension initiale, le variateur de fréquence règle automatiquement ce paramètre sur [3] Option A s'il détecte une option bus valide dans l'emplacement A. Si l'option est retirée, le variateur détecte une modification de la configuration, il définit le par. 8-02 Source mot de contrôle au réglage par défaut RS-485, puis s'arrête. Si une option est installée après la mise sous tension initiale, le réglage du par. 8-02 Source mot de contrôle ne change pas, mais le variateur de fréquence se déclenche et affiche : alarme 67 Modif. option. Lors de la mise à niveau d'une option de bus dans un variateur de fréquence qui n'avait pas d'option bus installée au départ, prendre une décision ACTIVE pour basculer le contrôle sur le bus. Ceci est nécessaire pour des raisons de sécurité afin d'éviter un changement accidentel.

|Option:||Fonction:|
|---|---|---|
|[0]|Aucun||
|[1]|FC RS485||
|[2]|FC USB||
|[3]|Option A||
|[4]|Option B||
|[5]|Option C0||
|[6]|Option C1||
|[30]|Can externe||

**AVIS!**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

![](_img/p0040-11.png){width=321px}

|8-0<br>Séle<br>mot<br>spé<br>Opt|4  Mot de ctrl.F<br>ctionner la fonct<br>de contrôle n'es<br>cifié au par.8-03<br>ion:|onct.dépas.tps<br>ion de temporisation. Celle-ci s'active si le<br>t pas mis à jour dans le laps de temps<br>Mot de ctrl.Action dépas.tps.<br>Fonction:|
|---|---|---|
|[0]|Inactif|Reprend le contrôle via le bus série (bus de<br>terrain ou standard) en utilisant le mot de<br>contrôle le plus récent.|
|[1]|Gel sortie|Gèle la fréquence de sortie jusqu'à la<br>reprise de la communication.|
|[2]|Arrêt|S'arrête avec un redémarrage automatique<br>lorsque la communication reprend.|
|[3]|Jogging|Fait tourner le moteur à la fréquence de<br>jogging jusqu'à ce que la communication<br>reprenne.|
|[4]|Vitesse max.|Fait tourner le moteur à la fréquence<br>maximum jusqu'à la reprise de la communi-<br>cation.|
|[5]|Arrêt et alarme|Arrête le moteur puis réinitialise le variateur<br>de fréquence afin de redémarrer : via le<br>bus de terrain, via [Reset] ou via une entrée<br>digitale.|
|[7]|Sélect.proc.1|Change le process lors du rétablissement<br>de la communication après une tempori-<br>sation du mot de contrôle. Si la<br>communication reprend après une tempori-<br>sation, le par.8-05 Fonction fin dépass.tps.<br>définit s'il faut reprendre le process utilisé<br>avant la temporisation ou maintenir le<br>process avalisé par la fonction de tempori-<br>sation.|
|[8]|Sélect.proc.2|Voir[7] Sélect.proc.1|
|[9]|Sélect.proc.3|Voir[7] Sélect.proc.1|
|[10] <br>[26]|Sélect.proc.4<br> Trip|Voir[7] Sélect.proc.1|

<span id="page-41"></span>

**AVIS!**

Pour changer de process après une temporisation, la configuration suivante est nécessaire : Régler le par. 0-10 Process actuel sur [9] Multi process et sélectionner la liaison correspondante au par. 0-12 Ce réglage lié à.

![](_img/p0041-05.png){width=321px}

#### 8-06  Reset dépas. temps

Ce paramètre n'est actif que si [0] Maintien proc. a été sélectionné au par. 8-05 Fonction fin dépass.tps..

![](_img/p0041-08.png){width=321px}

#### 8-07  Activation diagnostic

Ce paramètre active et contrôle la fonction de diagnostic/ d'urgence du variateur de fréquence. En Profibus, il permet l'expansion des données de diagnostic sur 24 octets. En EtherCAT, il active la transmission de l'objet d'urgence. En POWERLINK, il permet la signalisation des erreurs. L'objet signalisation des erreurs/urgence est composé de 8 octets de données, où l'octet 3 indique une alarme ou un avertissement actif. Bit 0 = "1" : le mot d'alarme1 indique une alarme active. Bit 1 = "1" : le mot d'alarme2 indique une alarme active. Bit 2, réservé, Bit 3 = "1" : le mot d'avertissement1 indique un avertissement actif. Bit 4 = "1" : le mot d'avertissement 2 indique un avertissement actif. Bits 5-7, réservés.

![](_img/p0041-11.png){width=321px}

**AVIS!**

La suite est uniquement valide pour le Profibus et l'EtherCAT.

- [0] Inactif : ne pas envoyer de données d'urgence/de diagnostic étendu même si elles s'affichent sur le variateur de fréquence.

- [1] Décl./Alarm. : envoyer les données de diagnostic étendu/d'urgence lorsqu'une ou plusieurs alarmes apparaissent aux par. d'alarme 16-90 Mot d'alarme ou 9-53 Mot d'avertissement profibus..

- [2] Déclen.avert.&alarm : envoyer les données de diagnostic étendu/d'urgence lorsqu'un ou plusieurs avertissements ou alarmes apparaissent aux par. d'alarme 16-90 Mot d'alarme ou 9-53 Mot d'avertissement profibus. ou au par. d'avertissement 16-92 Mot avertis..

L'activation du diagnostic peut entraîner une augmentation du trafic du bus. Tous les types de bus de terrain ne prennent pas en charge les fonctions de diagnostic.

#### 8-08  Filtrage affichage

La fonction sert si les affichages de valeur du signal de retour de la vitesse sur le bus de terrain sont fluctuants. Sélectionner filtré si la fonction est nécessaire. Un cycle de mise hors/sous tension est requis pour que les modifications soient prises en compte.

|Option:||Fonction:|
|---|---|---|
|[0]|Données mot. filt.<br>std|Sélectionner[0]pour les<br>affichages normaux du bus.|
|[1]|Données mot. filt.<br>LP|Sélectionner[1]pour les<br>affichages filtrés du bus des<br>paramètres suivants :<br>16-10 Puissance moteur [kW]<br>16-11 Puissance moteur[CV]<br>16-12 Tension moteur<br>16-14 Courant moteur<br>16-16 Couple [Nm]<br>16-17 Vitesse moteur [tr/min]<br>16-22 Couple [%]<br>16-25 Couple [Nm] élevé|

#### 8-10  Profil mot contrôle

Sélectionner l'interprétation des mots de contrôle et d'état correspondant au bus de terrain installé. Seules les sélections valables pour le bus de terrain installé à l'emplacement A sont visibles sur l'affichage LCP. Si le paramètre est modifié alors que le variateur de fréquence fonctionne, le variateur de fréquence passe en état d'erreur et le contrôle du variateur de fréquence est perdu. Ce paramètre ne doit pas être modifié lorsque le moteur est en marche car cela peut causer un état inconnu du profil.

![](_img/p0041-23.png){width=321px}

<span id="page-42"></span>

|8-13|Mot état confi|gurable|8-13|Mot état confi|gurable|
|---|---|---|---|---|---|
|Opt|ion:|Fonction:|Opti|on:|Fonction:|
|||Ce paramètre permet la configuration<br>des bits 12 à 15 du mot d'état.|||évalué comme étant TRUE (VRAI), la<br>sortie augmente.Sinon, elle est basse.|
|[0]|Pas de fonction||[63]|Comparateur 3|Voir groupe de paramètres13-1*|
|[1]*|Profil par défaut|La fonction correspond au profil par<br>défaut sélectionné au par.8-10 Profil de<br>ctrl.|||Comparateurs.Si Comparateur 3 est<br>évalué comme étant TRUE (VRAI), la<br>sortie augmente. Sinon, elle est basse.|
|[2]|Alarme 68 seule|Uniquement défini en cas d'alarme 68.|[64]|Comparateur 4|Voir groupe de paramètres13-1*|
|[3]|Déclen. sf<br>alarme 68|Défini en cas de déclenchement, sauf si<br>celui-ci est exécutépar l'alarme 68.|||Comparateurs.Si Comparateur 4 est<br>évalué comme étant TRUE (VRAI), la|
|[10]|État IN18|Le bit indique l'état de la borne 18.|||sortie augmente. Sinon, elle est basse.|
|||"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|[65]|Comparateur 5|Voir groupe de paramètres13-1*<br>Comparateurs.Si Comparateur 5 est|
|[11]|État IN19|Le bit indique l'état de la borne 19.<br>"0" indique que la borne est basse|||évalué comme étant TRUE (VRAI), la<br>sortie augmente. Sinon, elle est basse.|
|||"1" indiqueque la borne est élevée|[70]|Règle logique 0|Voir le groupe de paramètres13-4* Règles|
|[12]|État IN27|Le bit indique l'état de la borne 27.<br>"0" indique que la borne est basse|||de Logique.Si Règle logique 0 est évaluée<br>comme étant TRUE (VRAI), la sortie|
|||"1" indiqueque la borne est élevée|||augmente. Sinon, elle est basse.|
|[13]|État IN29|Le bit indique l'état de la borne 29.<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|[71]|Règle logique 1|Voir le groupe de paramètres13-4* Règles<br>de Logique.Si Règle logique 1 est évaluée<br>comme étant TRUE (VRAI), la sortie|
|[14]|État IN32|Le bit indique l'état de la borne 32.|||augmente. Sinon, elle est basse.|
|||<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|[72]|Règle logique 2|Voir le groupe de paramètres13-4* Règles<br>de Logique.Si Règle logique 2 est évaluée|
|[15]|État IN33|Le bit indique l'état de la borne 33.<br>"0" indique que la borne est basse|||comme étant TRUE (VRAI), la sortie<br>augmente. Sinon, elle est basse.|
|||"1" indiqueque la borne est élevée|[73]|Règle logique 3|Voir le groupe de paramètres13-4* Règles<br>|
|[16]|État T37 DI|Le bit indique l'état de la borne 37.<br>"0" indique que T37 est bas (arrêt de<br>sécurité)|||de Logique.Si Règle logique 3 est évaluée<br>comme étant TRUE (VRAI), la sortie<br>augmente. Sinon, elle est basse.|
|||"1" indiqueque T37 est élevé (normal)|[74]|Règle logique 4|Voir le groupe de paramètres13-4* Règles<br>|
|[21]|Avertis. thermiq.|L'avertissement thermique s'allume<br>lorsque la limite de température est<br>dépassée dans le moteur, le variateur de|||de Logique.Si Règle logique 4 est évaluée<br>comme étant TRUE (VRAI), la sortie<br>augmente. Sinon, elle est basse.|
|||<br>fréquence, la résistance de freinage ou la<br>thermistance.|[75]|Règle logique 5|Voir le groupe de paramètres13-4* Règles<br>de Logique.Si Règle logique 5 est évaluée|
|[30]|Défaut frein.|La sortie est de niveau logique 1 en cas|||comme étant TRUE (VRAI), la sortie|
||(IGBT)|de court-circuit de l'IGBT frein. Cette|||augmente. Sinon, elle est basse.|
|||fonction sert à protéger le variateur de|[80]|Sortie digitale A|Voir le par.13-52 Action contr. logique<br>|
|||fréquence en cas de panne des modules|||avancé. La sortie augmente dès lors que|
|||<br>de freinage. Utiliser la sortie/le relais pour<br>couper la tension secteur du variateur de|||l'action de logique avancée[38] Déf. sort.<br>dig. A hautest exécutée. La sortie|
|||fréquence.|||diminue dès lors que l'action de logique|
|[40]|Horsplage réf.||||avancée[32] Déf. sort. dig. A basest|
|[60]|Comparateur 0|Voir groupe de paramètres13-1*|||exécutée.|
|||<br>Comparateurs.Si Comparateur 0 est<br>évalué comme étant TRUE (VRAI), la|[81]|Sortie digitale B|Voir le par.13-52 Action contr. logique<br>avancé. L'entrée augmente dès lors que<br>'|
|||sortie augmente. Sinon, elle est basse.|||laction de logique avancée[39] Déf. sort.|
|[61]|Comparateur1|<br>Voir groupe de paramètres13-1*<br>Comparateurs.Si Comparateur 1 est<br>évalué comme étant TRUE (VRAI), la|||dig. B hautest exécutée. L'entrée diminue<br>dès lors que l'action de logique avancée<br>[33] Déf. sort. dig. B basest exécutée.|
|||sortie augmente.Sinon, elle est basse.|[82]|Sortie digitale C|Voir le par.13-52 Action contr. logique<br>|
|[62]|Comparateur 2|Voir groupe de paramètres13-1*|||avancé. L'entrée augmente dès lors que|
|||<br>Comparateurs.Si Comparateur 2 est|||l'action de logique avancée[40] Déf. sort.|

<span id="page-43"></span>

![](_img/p0043-03.png){width=658px}

<span id="page-44"></span>

![](_img/p0044-03.png){width=658px}

<span id="page-45"></span>

![](_img/p0045-03.png){width=321px}

### 7.2.2 12-1* Paramètres lien Ethernet

![](_img/p0045-05.png){width=321px}

![](_img/p0045-06.png){width=321px}

![](_img/p0045-07.png){width=321px}

![](_img/p0045-08.png){width=40px}

![](_img/p0045-09.png){width=271px}

![](_img/p0045-10.png){width=220px}

![](_img/p0045-11.png){width=321px}

![](_img/p0045-12.png){width=321px}

<span id="page-46"></span>

![](_img/p0046-03.png){width=658px}

<span id="page-47"></span>

### 7.2.5 12-8* +services Ethernet

![](_img/p0047-04.png){width=321px}

### 7.2.6 12-9* Services Ethernet avancés

![](_img/p0047-06.png){width=321px}

![](_img/p0047-07.png){width=321px}

#### 12-96  Port Config

Active/désactive la fonction de duplication du port. Pour le dépannage avec un outil d'analyse du réseau.

![](_img/p0047-10.png){width=321px}

**AVIS!**

La fonction Diagnostic câble n'est émise que sur les ports sans lien (voir par. 12-10 État lien, État lien).

![](_img/p0047-13.png){width=321px}

<span id="page-48"></span>

## 7.3 Liste des paramètres spécifiques à POWERLINK

|Paramètre|Valeur par défaut|Plage|Indice de<br>conversion|Type de données|
|---|---|---|---|---|
|8-01 Type contrôle|[0] Digital. et mot ctrl.|[0-2]|-|Uint8|
|8-02 Source mot de contrôle|[0] FC RS485|[0-4]|-|Uint8|
|8-03 Mot de ctrl.Action dépas.tps|1|0.1-18000|-1|Uint32|
|8-04 Mot de ctrl.Fonct.dépas.tps|[0] Inactif|[0-10]|-|Uint8|
|8-05 Fonction fin dépass.tps.|[0] Maintienproc.|[0-1]|-|Uint8|
|8-06 Reset dépas. temps|[0] Pas de reset|[0-1]|-|Uint8|
|8-07 Activation diagnostic|[0] Inactif|[0-3]|-|Uint8|
|8-10 Profil mot contrôle|[0] Profil FC|[0-x]|-|Uint8|
|8-13 Mot état configurable|||||
|8-50 Sélect.roue libre|[3] Digital ou bus|[0-3]|-|Uint8|
|8-51 Sélect. arrêt rapide|[3] Digital ou bus|[0-3]|-|Uint8|
|8-52 Sélect.frein CC|[3] Digital ou bus|[0-3]|-|Uint8|
|8-53 Sélect.dém.|[3] Digital ou bus|[0-3]|-|Uint8|
|8-54 Sélect.Invers.|[3] Digital ou bus|[0-3]|-|Uint8|
|8-55 Sélect.proc.|[3] Digital ou bus|[0-3]|-|Uint8|
|8-56 Sélect. réf.par défaut|[3] Digital ou bus|[0-3]|-|Uint8|
|||0-4-13 Vit.mot., limite|||
|8-90 Vitesse Bus Jog1|100 tr/min|supér. [tr/min]|67|Uint16|
|||0-4-13 Vit.mot., limite|||
|8-91 Vitesse Bus Jog2|200 tr/min|supér. [tr/min]|67|Uint16|
|12-00 Attribution adresse IP|[20] *Depuis ID nœud|-|-|Non signé 8 bits|
|12-01 Adresse IP|192.168.100.xxx|-|-|Non signé 32 bits|
|12-02 Masque sous-réseau|255.255.255.0|-|-|Non signé 32 bits|
|12-03 Passerellepar défaut|0.0.0.0|-|-|Non signé 32 bits|
|12-08 Nom d'hôte||-|-|Chaîne|
|12-09 Adressephysique|00:1B:08:00:00:00|-|-|Chaîne visible 17|
|12-10 État lien|[0] Pas de lien|[0-1]|-|Non signé 8 bits|
|||||Diff. de temps avec|
|12-11 Durée lien|00:00:00:00|-|-|date|
|12-12 Négociation auto|[1] Actif|[0-1]|-|Non signé 8 bits|
|12-13 Vitesse lien|[2] 100 Mbps|[0-2]|-|Non signé 8 bits|
|12-14 Lien duplex|[0] Semi-duplex|[0-1]|-|Non signé 8 bits|
|12-20 Instance de ctrl|Dépend de l'application|0-255|||
|12-21 Proc./Ecrit.config.données|Dépend de l'application||||
|12-22 Proc./Lect.config.données|16||1-32||
|12-23 Process Data ConfigWrite Size|16||1-32||
|12-24 Process Data ConfigRead Size|0|0-4294967295|||
|12-28 Stock.val.données|||||
|12-29 Toujours stocker|[0] Inactif||||
|12-60 Node ID|[1]|[0-240]||Non signé 8 bits|
|12-62 SDO Timeout|30000|[0-65535]||Non signé 16 bits|
|12-63 Basic Ethernet Timeout|[5000000]|[0-4294967296]||Non signé 32 bits|
|12-66 Threshold|[15]|[0-4294967296]||Non signé 32 bits|
|12-67 Threshold Counters|[0]|[0-4294967296]||Non signé 32 bits|
|12-68 Cumulative Counters|[0]|[0-4294967296]||Non signé 32 bits|
|12-80 Serveur FTP|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-81 Serveur HTTP|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-82 Service SMTP|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-89 Port canal fiche transparent|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-90 Diagnostic câble|[0] Inactif|[0-1]|-|Non signé 8 bits|

<span id="page-49"></span>

|Paramètre|Valeur par défaut|Plage|Indice de<br>conversion|Type de données|
|---|---|---|---|---|
|12-91 Auto Cross Over|[0] Activé (démarrage<br>possible)|[0-1]|-|Non signé 8 bits|
|12-93 Longueur erreur câble|0|0-200|0|Non signé 16 bits|
|12-98 Compteurs interface|0|0-65535|-|Non signé 16 bits|
|12-99 Compteurs médias|0|0-65535|-|Non signé 16 bits|
|16-84 Impulsion démarrage|0|0-FFFF|0|V2|
|16-90 Mot d'alarme|0|0-FFFF|0|Uint32|
|16-92 Mot avertis.|0|0-FFFF|0|Uint32|

Tableau 7.1 Paramètres spécifiques

Se reporter au Manuel d'utilisation concerné pour obtenir une liste complète des paramètres.

<span id="page-50"></span>
