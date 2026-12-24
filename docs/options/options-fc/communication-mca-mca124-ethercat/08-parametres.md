# 8 Paramètres

## 8.1 Groupe de paramètres 0- Fonction./Affichage

![](_img/p0032-05.png){width=658px}

Pour changer de process après une temporisation, la configuration suivante est nécessaire : Régler le par. 0-10 Process actuel sur [9] Multi process et0-10 Process actuel sur [9] Multi process et sur [9] Multi process etMulti process etet sélectionner la liaison correspondante au par. 0-12 Ce0-12 Ce réglage lié à.

<span id="page-33"></span>

![](_img/p0033-03.png){width=321px}

#### 8-07  Activation diagnostic

Ce paramètre active et contrôle la fonction de diagnostic/ d'urgence du variateur de fréquence. En Profibus, il permet l'expansion des données de diagnostic sur 24 octets. En EtherCAT, il active la transmission de l'objet d'urgence. L'objet d'urgence est composé de 8 octets de données, où l'octet 3 indique une alarme ou un avertissement actif. Bit 0 = "1" : le mot d'alarme 1 indique une alarme active. Bit 1 = "1" : le mot d'alarme 2 indique une alarme active. Bit 2, réservé, Bit 3 = "1" : le mot d'avertissement 1 indique un avertissement actif. Bit 4 = "1" : le mot d'avertissement 2 indique un avertissement actif. Bits 5-7, réservés.

![](_img/p0033-06.png){width=321px}

#### 8-07  Activation diagnostic

![](_img/p0033-08.png){width=321px}

#### 8-08  Filtrage affichage

La fonction sert si les affichages de valeur du signal de retour de la vitesse sur le bus de terrain sont fluctuants. Sélectionner filtré si la fonction est nécessaire. Un cycle de mise hors/sous tension est requis pour que les modifications soient prises en compte.

![](_img/p0033-11.png){width=321px}

<span id="page-34"></span>

|8-08|Filtrage affichage||
|---|---|---|
|La fo<br>la vi<br>si la<br>est r<br>Opt|nction sert si les a<br>tesse sur le bus de<br>fonction est néces<br>equis pour que les<br>ion:|ffichages de valeur du signal de retour de<br>terrain sont fluctuants. Sélectionner filtré<br>saire. Un cycle de mise hors/sous tension<br>modifications soient prises en compte.<br>Fonction:|
|||16-22 Couple [%]<br>16-25 Couple [Nm] élevé|
|8-10|Profil mot contrôle||
|Séle<br>corre<br>vala<br>visib<br>le va<br>pass<br>est p|ctionner l'interprét<br>spondant au bus<br>bles pour le bus d<br>les sur l'affichage<br>riateur de fréquen<br>e en état d'erreur<br>erdu.|ation des mots de contrôle et d'état<br>de terrain installé. Seules les sélections<br>e terrain installé à l'emplacement A sont<br>LCP. Si le paramètre est modifié alors que<br>ce fonctionne, le variateur de fréquence<br>et le contrôle du variateur de fréquence|
|Option:||Fonction:|
|[0]*|Profil|FC|
|[7]|CANopen DSP 402||
|8-13|Mot état configurable||
|Option:||Fonction:|
|||Ce paramètre permet la configuration des<br>bits 12 à 15 du mot d'état.|
|[0]|Pas de fonction||
|[1]*|Profil par défaut|La fonction correspond au profil par<br>défaut sélectionné au par.8-10 Profil de<br>ctrl.|
|[2]|Alarme 68 seule|Uniquement défini en cas d'alarme 68.|
|[3]|Déclen. sf<br>alarme 68|Défini en cas de déclenchement, sauf si<br>celui-ci est exécutépar l'alarme 68.|
|[10]|État IN18|Le bit indique l'état de la borne 18.<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|
|[11]|État IN19|Le bit indique l'état de la borne 19.<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|
|[12]|État IN27|Le bit indique l'état de la borne 27.<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|
|[13]|État IN29|Le bit indique l'état de la borne 29.<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|
|[14]|État IN32|Le bit indique l'état de la borne 32.<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|
|[15]|État IN33|Le bit indique l'état de la borne 33.<br>"0" indique que la borne est basse<br>"1" indiqueque la borne est élevée|
|[16]|État T37 DI|Le bit indique l'état de la borne 37.<br>"0" indique que T37 est bas (arrêt de<br>sécurité)<br>"1" indiqueque T37 est élevé (normal)|

|8-1|3  Mot état configurable||
|---|---|---|
|Option:||Fonction:|
|[21]|Avertis.<br>thermiq.|L'avertissement thermique s'allume<br>lorsque la limite de température est<br>dépassée dans le moteur, le variateur de<br>fréquence, la résistance de freinage ou la<br>thermistance.|
|[30]|Défaut frein.<br>(IGBT)|La sortie est de niveau logique 1 en cas<br>de court-circuit de l'IGBT frein. Cette<br>fonction sert à protéger le variateur de<br>fréquence en cas de panne des modules<br>de freinage. Utiliser la sortie/le relais pour<br>couper la tension secteur du variateur de<br>fréquence.|
|[40]|Horsplage réf.||
|[60]|Comparateur 0|Voir groupe de paramètres 13-1*. Si<br>Comparateur 0 est évalué comme étant<br>TRUE (VRAI), la sortie augmente. Sinon,<br>elle est basse.|
|[61]|Comparateur 1|Voir groupe de paramètres 13-1*. Si<br>Comparateur 1 est évalué comme étant<br>TRUE (VRAI), la sortie augmente. Sinon,<br>elle est basse.|
|[62]|Comparateur 2|Voir groupe de paramètres 13-1*. Si<br>Comparateur 2 est évalué comme étant<br>TRUE (VRAI), la sortie augmente. Sinon,<br>elle est basse.|
|[63]|Comparateur 3|Voir groupe de paramètres 13-1*. Si<br>Comparateur 3 est évalué comme étant<br>TRUE (VRAI), la sortie augmente. Sinon,<br>elle est basse.|
|[64]|Comparateur 4|Voir groupe de paramètres 13-1*. Si<br>Comparateur 4 est évalué comme étant<br>TRUE (VRAI), la sortie augmente. Sinon,<br>elle est basse.|
|[65]|Comparateur 5|Voir groupe de paramètres 13-1*. Si<br>Comparateur 5 est évalué comme étant<br>TRUE (VRAI), la sortie augmente. Sinon,<br>elle est basse.|
|[70]|Règle logique 0|Voir groupe de paramètres 13-4*. Si Règle<br>logique 0 est évaluée comme étant TRUE<br>(VRAI), la sortie augmente. Sinon, elle est<br>basse.|
|[71]|Règle logique 1|Voir groupe de paramètres 13-4*. Si Règle<br>logique 1 est évaluée comme étant TRUE<br>(VRAI), la sortie augmente. Sinon, elle est<br>basse.|
|[72]|Règle logique 2|Voir groupe de paramètres 13-4*. Si Règle<br>logique 2 est évaluée comme étant TRUE<br>(VRAI), la sortie augmente. Sinon, elle est<br>basse.|
|[73]|Règle logique 3|Voir groupe de paramètres 13-4*. Si Règle<br>logique 3 est évaluée comme étant TRUE<br>(VRAI), la sortie augmente. Sinon, elle est<br>basse.|

<span id="page-35"></span>

|8-13|Mot état configurable||8-14|Mot contrôle configurable||
|---|---|---|---|---|---|
|Option:||Fonction:|Option:||Fonction:|
|[74]|Règle logique 4|Voir groupe de paramètres 13-4*. Si Règle<br>logique 4 est évaluée comme étant TRUE<br>(VRAI), la sortie augmente. Sinon, elle est|[2]|CTW OK<br>actif état<br>bas||
|||basse.|[3]|Safe Option||
|[75]|Règle logique 5|Voir groupe de paramètres 13-4*. Si Règle||Reset||
|||logique 5 est évaluée comme étant TRUE<br>(VRAI), la sortie augmente. Sinon, elle est|[4]|PID error<br>inverse|Si l'option est activée, elle inverse l'erreur<br>résultante du régulateur PID de process.|
|||basse.|||Disponible uniquement si Mode Config. est|
|[80]|Sortie digitale A|Voir le par.13-52 Action contr. logique<br>avancé. La sortie augmente dès lors que<br>|||réglé sur Bobin. enroul. surface, Boucl.ouv.<br>vit. PID ét. ou Boucl.ferm.vit.PID ét.|
|||l'action de logique avancée[38] Déf. sort.<br>dig. A hautest exécutée. La sortie diminue<br>dès lors ue l'action de loiue avancée|[5]|PID reset I<br>part|Si l'option est activée, elle réinitialise le<br>facteur I du régulateur PID de process.<br>|
|||q   gq|||Équivalent à7-40 PID proc./Reset facteur I.|
|||[32] Déf. sort. dig. A basest exécutée.|||<br>Disponible uniquement si Mode Config. est|
|[81]|Sortie digitale B|Voir le par.13-52 Action contr. logique<br>avancé. L'entrée augmente dès lors que<br>l'action de loiue avancée[39] Déf sort|||<br>réglé sur Bobin. enroul. surface, Boucl.ouv.<br>vit. PID ét. ou Boucl.ferm.vit.PID ét.|
|||gq. .<br>dig. B hautest exécutée. L'entrée diminue<br>dès lors que l'action de logique avancée<br>[33] Déf. sort. dig. B basest exécutée.|[6]|PID enable|Si l'option est activée, elle active le<br>régulateur PID de process étendu. Équivalent<br>à7-50 PID proc./PID étendu. Disponible|
|[82]|Sortie digitale C|Voir le par.13-52 Action contr. logique|||uniquement si Mode Config. est réglé sur|
|||<br>avancé. L'entrée augmente dès lors que|||Boucl.ouv. vit. PID ét. ou Boucl.ferm.vit.PID ét.|
|||l'action de logique avancée[40] Déf. sort.||||
|||dig. C hautest exécutée. L'entrée diminue|8-50|Sélect.roue libre||
|||dès lors que l'action de logique avancée|Option:||Fonction:|
|||[34] Déf. sort. dig. C basest exécutée.|||Sélectionner la commande de la fonction roue|
|[83]|Sortie digitale D|Voir le par.13-52 Action contr. logique<br>avancé. L'entrée augmente dès lors que|||libre via les bornes (entrées digitales) et/ou via<br>le bus de terrain.|
|||l'action de logique avancée[41] Déf. sort.<br>dig. D hautest exécutée. L'entrée diminue<br>dès lors que l'action de logique avancée|[0]|Entrée dig.|Active l'ordre de démarrage via une entrée<br>digitale.|
|||<br>[35] Déf. sort. dig. D basest exécutée.|[1]|Bus|Active la commande de démarrage via le port|
|[84]|Sortie digitale E|Voir le par.13-52 Action contr. logique|||de communication série ou l'option bus.|
|||avancé. L'entrée augmente dès lors que<br>l'action de logique avancée[42] Déf. sort.<br>dig. E hautest exécutée. L'entrée diminue<br>|[2]|Digital et<br>bus|Active la commande de démarrage via le bus<br>de terrain/port de communication série ET en<br>supplément via l'une des entrées digitales.|
|||dès lors que l'action de logique avancée<br>|[3]*|Digital ou|Active la commande de démarrage via le bus|
|||[36] Déf. sort. dig. E basest exécutée.||<br>|<br>|
|[85]|Sortie digitale F|Voir le par.13-52 Action contr. logique||bus|de terrain/port de communication série OU via<br>'|
|||'|||lune des entrées digitales.|
|||avancé. Lentrée augmente dès lors que||||
|||l'action de logique avancée[43] Déf. sort.|8-51|Sélect. arrêt rapide||
|||dig. F hautest exécutée. L'entrée diminue<br>dès lors que l'action de logique avancée|<br>Sélec|<br>tionner la co|<br>mmande de la fonction d'arrêt rapide via les|
|||<br>|bornes (entrées digitales) et/ou le bus de terrain.|||
|||[37] Déf. sort. dig. F basest exécutée.|<br>Oti|<br>on:|<br>Fonction:|
|8-14|Mot contrôle|configurable|p<br>[0]||Entrée di|
|Option:<br>Fonction:|||[1]||g.<br>Bus|
||Sé<br>|lection du mot de contrôle bit 10 s'il est<br>|[2]||Digital et bus|
||actif à l'état bas ou haut.||[3]*||Digital ou bus|
|[0]|Aucun|||||
|[1]*|Profil par<br>défaut|||||

<span id="page-36"></span>

![](_img/p0036-03.png){width=658px}

<span id="page-37"></span>

![](_img/p0037-03.png){width=658px}

![](_img/p0037-04.png){width=321px}

<span id="page-38"></span>

#### Paramètres

#### Manuel d'utilisation du MCA 124 EtherCAT

![](_img/p0038-03.png){width=321px}

### 8.3.3 12-2* Données de process

![](_img/p0038-05.png){width=321px}

**REMARQUE!**

Pour configurer un par. lire/écrire à 2 mots (32 bits), utiliser deux tableaux consécutifs aux par. 12-21 Proc./ Ecrit.config.données et 12-22 Proc./Lect.config.données.

![](_img/p0038-08.png){width=321px}

![](_img/p0038-09.png){width=321px}

### 8.3.4 12-5* EtherCAT

![](_img/p0038-11.png){width=321px}

<span id="page-39"></span>

![](_img/p0039-03.png){width=311px}

### 8.3.5 12-8* Autres services Ethernet

![](_img/p0039-06.png){width=321px}

### 8.3.6 12-9* Services Ethernet avancés

![](_img/p0039-08.png){width=321px}

**REMARQUE!**

La fonction Diagnostic câble n'est émise que sur les ports sans lien (voir par. 12-10 État lien, État lien).

![](_img/p0039-11.png){width=321px}

<span id="page-40"></span>

## 8.4 Liste des paramètres spécifiques à EtherCAT

|Paramètre|Valeur par défaut|Plage|Indice de<br>conversion|Type de<br>données|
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
|||0-4-13 Vit. mot., limite supér.|||
|8-90 Vitesse Bus Jog1|100 tr/min|<br>[tr/min]|67|Uint16|
|||0-4-13 Vit. mot., limite supér.|||
|8-91 Vitesse Bus Jog2|200 tr/min|[tr/min]|67|Uint16|
|12-00 Attribution adresse IP|0.0.0.0|-|-|Non signé 8 bits|
|12-01 Adresse IP|0.0.0.0|-|-|Non signé 32<br>bits|
|12-02 Masque sous-réseau|0.0.0.0|-|-|Non signé 32<br>bits|
|12-03 Passerellepar défaut|0.0.0.0|-|-|Non signé 32<br>bits|
|12-04 Serveur DHCP|0.0.0.0|-|-|Non signé 32<br>bits|
|12-05 Bail expire|0|-|-|Non signé 32<br>bits|
|||||Non signé 32|
|12-06 Serveurs nom|0.0.0.0|-|-|bits|
|12-07 Nom de domaine||-|-|Chaîne|
|12-08 Nom d'hôte||-|-|Chaîne|
|12-09 Adressephysique|00:1B:08:00:00:00|-|-|Chaîne visible 17|
|12-10 État lien|[0] Pas de lien|[0-1]|-|Non signé 8 bits|
|||||Diff. de temps|
|12-11 Durée lien|00:00:00:00|-|-|avec date|
|12-12 Négociation auto|[1] Actif|[0-1]|-|Non signé 8 bits|
|12-13 Vitesse lien|[0] Aucun|[0-2]|-|Non signé 8 bits|
|12-14 Lien duplex|[1] Duplex intégral|[0-1]|-|Non signé 8 bits|
|12-20 Instance de ctrl|Dépend de l'application|0-255|||
|12-21 Proc./Ecrit.config.données|Dépend de l'application||||
|12-22 Proc./Lect.config.données|16|1-32|||
|12-23 Process Data ConfigWrite Size|16|1-32|||
|12-24 Process Data ConfigRead Size|0|0-4294967295|||
|12-27 Master Address|[0] Inactif||||
|12-28 Stock.val.données|||||
|12-29 Toujours stocker|[0] Inactif||||

<span id="page-41"></span>

|Paramètre|Valeur par défaut|Plage|Indice de<br>conversion|Type de<br>données|
|---|---|---|---|---|
|12-50 Configured Station Alias|0|-|-|Non signé 16<br>bits|
|12-51 Configured Station Address|0|-|-|Non signé 16<br>bits|
|12-59 EtherCAT Status|0|-|-|Non signé 32<br>bits|
|12-80 Serveur FTP|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-81 Serveur HTTP|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-82 Service SMTP|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-89 Port canal fiche transparent|[0] Inactif|[0–1]|-|Non signé 8 bits|
|12-90 Diagnostic câble|[0] Inactif|[0-1]|-|Non signé 8 bits|
|12-91 MDI-X|[0] Activé|[0-1]|-|Non signé 8 bits|
|12-93 Longueur erreur câble|0|0-200|0|Non signé 16<br>bits|
|12-98 Compteurs interface|0|0-65535|-|Non signé 16<br>bits|
|12-99 Compteurs médias|0|0-65535|-|Non signé 16<br>bits|
|16-84 Impulsion démarrage|0|0-FFFF|0|V2|
|16-90 Mot d'alarme|0|0-FFFF|0|Uint32|
|16-92 Mot avertis.|0|0-FFFF|0|Uint32|

Se reporter au Manuel d'utilisation concerné pour obtenir une liste complète des paramètres.

<span id="page-42"></span>
