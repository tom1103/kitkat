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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>[21]</td><td>Avertis. thermiq.</td><td>L'avertissement thermique s'allume lorsque la limite de température est dépassée dans le moteur, le variateur de fréquence, la résistance de freinage ou la thermistance.</td></tr>
<tr><td>[30]</td><td>Défaut frein. (IGBT)</td><td>La sortie est de niveau logique 1 en cas de court-circuit de l'IGBT frein. Cette fonction sert à protéger le variateur de fréquence en cas de panne des modules de freinage. Utiliser la sortie/le relais pour couper la tension secteur du variateur de fréquence.</td></tr>
<tr><td>[40]</td><td>Hors plage réf.</td><td></td></tr>
<tr><td>[60]</td><td>Comparateur 0</td><td>Voir groupe de paramètres 13-1*. Si Comparateur 0 est évalué comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[61]</td><td>Comparateur 1</td><td>Voir groupe de paramètres 13-1*. Si Comparateur 1 est évalué comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[62]</td><td>Comparateur 2</td><td>Voir groupe de paramètres 13-1*. Si Comparateur 2 est évalué comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[63]</td><td>Comparateur 3</td><td>Voir groupe de paramètres 13-1*. Si Comparateur 3 est évalué comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[64]</td><td>Comparateur 4</td><td>Voir groupe de paramètres 13-1*. Si Comparateur 4 est évalué comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[65]</td><td>Comparateur 5</td><td>Voir groupe de paramètres 13-1*. Si Comparateur 5 est évalué comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[70]</td><td>Règle logique 0</td><td>Voir groupe de paramètres 13-4*. Si Règle logique 0 est évaluée comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[71]</td><td>Règle logique 1</td><td>Voir groupe de paramètres 13-4*. Si Règle logique 1 est évaluée comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[72]</td><td>Règle logique 2</td><td>Voir groupe de paramètres 13-4*. Si Règle logique 2 est évaluée comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[73]</td><td>Règle logique 3</td><td>Voir groupe de paramètres 13-4*. Si Règle logique 3 est évaluée comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>[0] *</td><td>Profil FC</td><td></td></tr>
<tr><td>[7]</td><td>CANopen DSP 402</td><td></td></tr>
</table>
</div>

<span id="page-35"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="3">8-14 Mot contrôle configurable</td></tr>
<tr><td colspan="2">Option:</td><td>Fonction:</td></tr>
<tr><td>[2]</td><td>CTW OK actif état bas</td><td></td></tr>
<tr><td>[3]</td><td>Safe Option Reset</td><td></td></tr>
<tr><td>[4]</td><td>PID error inverse</td><td>Si l'option est activée, elle inverse l'erreur résultante du régulateur PID de process. Disponible uniquement si Mode Config. est réglé sur Bobin. enroul. surface, Boucl.ouv. vit. PID ét. ou Boucl.ferm.vit.PID ét.</td></tr>
<tr><td>[5]</td><td>PID reset I part</td><td>Si l'option est activée, elle réinitialise le facteur I du régulateur PID de process. Équivalent à 7-40 PID proc./Reset facteur I. Disponible uniquement si Mode Config. est réglé sur Bobin. enroul. surface, Boucl.ouv. vit. PID ét. ou Boucl.ferm.vit.PID ét.</td></tr>
<tr><td>[6]</td><td>PID enable</td><td>Si l'option est activée, elle active le régulateur PID de process étendu. Équivalent à 7-50 PID proc./PID étendu. Disponible uniquement si Mode Config. est réglé sur Boucl.ouv. vit. PID ét. ou Boucl.ferm.vit.PID ét.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>[74]</td><td>Règle logique 4</td><td>Voir groupe de paramètres 13-4*. Si Règle logique 4 est évaluée comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[75]</td><td>Règle logique 5</td><td>Voir groupe de paramètres 13-4*. Si Règle logique 5 est évaluée comme étant TRUE (VRAI), la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[80]</td><td>Sortie digitale A</td><td>Voir le par. 13-52 Action contr. logique avancé. La sortie augmente dès lors que l'action de logique avancée [38] Déf. sort. dig. A haut est exécutée. La sortie diminue dès lors que l'action de logique avancée [32] Déf. sort. dig. A bas est exécutée.</td></tr>
<tr><td>[81]</td><td>Sortie digitale B</td><td>Voir le par. 13-52 Action contr. logique avancé. L'entrée augmente dès lors que l'action de logique avancée [39] Déf. sort. dig. B haut est exécutée. L'entrée diminue dès lors que l'action de logique avancée [33] Déf. sort. dig. B bas est exécutée.</td></tr>
<tr><td>[82]</td><td>Sortie digitale C</td><td>Voir le par. 13-52 Action contr. logique avancé. L'entrée augmente dès lors que l'action de logique avancée [40] Déf. sort. dig. C haut est exécutée. L'entrée diminue dès lors que l'action de logique avancée [34] Déf. sort. dig. C bas est exécutée.</td></tr>
<tr><td>[83]</td><td>Sortie digitale D</td><td>Voir le par. 13-52 Action contr. logique avancé. L'entrée augmente dès lors que l'action de logique avancée [41] Déf. sort. dig. D haut est exécutée. L'entrée diminue dès lors que l'action de logique avancée [35] Déf. sort. dig. D bas est exécutée.</td></tr>
<tr><td>[84]</td><td>Sortie digitale E</td><td>Voir le par. 13-52 Action contr. logique avancé. L'entrée augmente dès lors que l'action de logique avancée [42] Déf. sort. dig. E haut est exécutée. L'entrée diminue dès lors que l'action de logique avancée [36] Déf. sort. dig. E bas est exécutée.</td></tr>
<tr><td>[85]</td><td>Sortie digitale F</td><td>Voir le par. 13-52 Action contr. logique avancé. L'entrée augmente dès lors que l'action de logique avancée [43] Déf. sort. dig. F haut est exécutée. L'entrée diminue dès lors que l'action de logique avancée [37] Déf. sort. dig. F bas est exécutée.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="3">8-50 Sélect.roue libre</td></tr>
<tr><td colspan="2">Option:</td><td>Fonction:</td></tr>
<tr><td></td><td></td><td>Sélectionner la commande de la fonction roue libre via les bornes (entrées digitales) et/ou via le bus de terrain.</td></tr>
<tr><td>[0]</td><td>Entrée dig.</td><td>Active l'ordre de démarrage via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Active la commande de démarrage via le port de communication série ou l'option bus.</td></tr>
<tr><td>[2]</td><td>Digital et bus</td><td>Active la commande de démarrage via le bus de terrain/port de communication série ET en supplément via l'une des entrées digitales.</td></tr>
<tr><td>[3] *</td><td>Digital ou bus</td><td>Active la commande de démarrage via le bus de terrain/port de communication série OU via l'une des entrées digitales.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="3">8-51 Sélect. arrêt rapide</td></tr>
<tr><td colspan="3">Sélectionner la commande de la fonction d'arrêt rapide via les bornes (entrées digitales) et/ou le bus de terrain. Option: Fonction:</td></tr>
<tr><td>[0]</td><td>Entrée dig.</td><td></td></tr>
<tr><td>[1]</td><td>Bus</td><td></td></tr>
<tr><td>[2]</td><td>Digital et bus</td><td></td></tr>
<tr><td>[3] *</td><td>Digital ou bus</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="3">8-14 Mot contrôle configurable</td></tr>
<tr><td colspan="2">Option:</td><td>Fonction:</td></tr>
<tr><td></td><td></td><td>Sélection du mot de contrôle bit 10 s'il est actif à l'état bas ou haut.</td></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1] *</td><td>Profil par défaut</td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre</td><td>Valeur par défaut</td><td>Plage</td><td>Indice de conversion</td><td>Type de données</td></tr>
<tr><td>8-01 Type contrôle</td><td>[0] Digital. et mot ctrl.</td><td>[0-2]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-02 Source mot de contrôle</td><td>[0] FC RS485</td><td>[0-4]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-03 Mot de ctrl.Action dépas.tps</td><td>1</td><td>0.1-18000</td><td>-1</td><td>Uint32</td></tr>
<tr><td>8-04 Mot de ctrl.Fonct.dépas.tps</td><td>[0] Inactif</td><td>[0-10]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-05 Fonction fin dépass.tps.</td><td>[0] Maintien proc.</td><td>[0-1]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-06 Reset dépas. temps</td><td>[0] Pas de reset</td><td>[0-1]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-07 Activation diagnostic</td><td>[0] Inactif</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-10 Profil mot contrôle</td><td>[0] Profil FC</td><td>[0-x]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-13 Mot état configurable</td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-50 Sélect.roue libre</td><td>[3] Digital ou bus</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-51 Sélect. arrêt rapide</td><td>[3] Digital ou bus</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-52 Sélect.frein CC</td><td>[3] Digital ou bus</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-53 Sélect.dém.</td><td>[3] Digital ou bus</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-54 Sélect.Invers.</td><td>[3] Digital ou bus</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-55 Sélect.proc.</td><td>[3] Digital ou bus</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-56 Sélect. réf. par défaut</td><td>[3] Digital ou bus</td><td>[0-3]</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-90 Vitesse Bus Jog 1</td><td>100 tr/min</td><td>0-4-13 Vit. mot., limite supér. [tr/min]</td><td>67</td><td>Uint16</td></tr>
<tr><td>8-91 Vitesse Bus Jog 2</td><td>200 tr/min</td><td>0-4-13 Vit. mot., limite supér. [tr/min]</td><td>67</td><td>Uint16</td></tr>
<tr><td>12-00 Attribution adresse IP</td><td>0.0.0.0</td><td>-</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-01 Adresse IP</td><td>0.0.0.0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-02 Masque sous-réseau</td><td>0.0.0.0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-03 Passerelle par défaut</td><td>0.0.0.0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-04 Serveur DHCP</td><td>0.0.0.0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-05 Bail expire</td><td>0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-06 Serveurs nom</td><td>0.0.0.0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-07 Nom de domaine</td><td></td><td>-</td><td>-</td><td>Chaîne</td></tr>
<tr><td>12-08 Nom d'hôte</td><td></td><td>-</td><td>-</td><td>Chaîne</td></tr>
<tr><td>12-09 Adresse physique</td><td>00:1B:08:00:00:00</td><td>-</td><td>-</td><td>Chaîne visible 17</td></tr>
<tr><td>12-10 État lien</td><td>[0] Pas de lien</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-11 Durée lien</td><td>00:00:00:00</td><td>-</td><td>-</td><td>Diff. de temps avec date</td></tr>
<tr><td>12-12 Négociation auto</td><td>[1] Actif</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-13 Vitesse lien</td><td>[0] Aucun</td><td>[0-2]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-14 Lien duplex</td><td>[1] Duplex intégral</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-20 Instance de ctrl</td><td>Dépend de l'application</td><td>0-255</td><td></td><td></td></tr>
<tr><td>12-21 Proc./Ecrit.config.données</td><td>Dépend de l'application</td><td></td><td></td><td></td></tr>
<tr><td>12-22 Proc./Lect.config.données</td><td>16</td><td>1-32</td><td></td><td></td></tr>
<tr><td>12-23 Process Data Config Write Size</td><td>16</td><td>1-32</td><td></td><td></td></tr>
<tr><td>12-24 Process Data Config Read Size</td><td>0</td><td>0-4294967295</td><td></td><td></td></tr>
<tr><td>12-27 Master Address</td><td>[0] Inactif</td><td></td><td></td><td></td></tr>
<tr><td>12-28 Stock.val.données</td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-29 Toujours stocker</td><td>[0] Inactif</td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-41"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre</td><td>Valeur par défaut</td><td>Plage</td><td>Indice de conversion</td><td>Type de données</td></tr>
<tr><td>12-50 Configured Station Alias</td><td>0</td><td>-</td><td>-</td><td>Non signé 16 bits</td></tr>
<tr><td>12-51 Configured Station Address</td><td>0</td><td>-</td><td>-</td><td>Non signé 16 bits</td></tr>
<tr><td>12-59 EtherCAT Status</td><td>0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-80 Serveur FTP</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-81 Serveur HTTP</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-82 Service SMTP</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-89 Port canal fiche transparent</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-90 Diagnostic câble</td><td>[0] Inactif</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-91 MDI-X</td><td>[0] Activé</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-93 Longueur erreur câble</td><td>0</td><td>0-200</td><td>0</td><td>Non signé 16 bits</td></tr>
<tr><td>12-98 Compteurs interface</td><td>0</td><td>0-65535</td><td>-</td><td>Non signé 16 bits</td></tr>
<tr><td>12-99 Compteurs médias</td><td>0</td><td>0-65535</td><td>-</td><td>Non signé 16 bits</td></tr>
<tr><td>16-84 Impulsion démarrage</td><td>0</td><td>0-FFFF</td><td>0</td><td>V2</td></tr>
<tr><td>16-90 Mot d'alarme</td><td>0</td><td>0-FFFF</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-92 Mot avertis.</td><td>0</td><td>0-FFFF</td><td>0</td><td>Uint32</td></tr>
</table>
</div>

Se reporter au Manuel d'utilisation concerné pour obtenir une liste complète des paramètres.

<span id="page-42"></span>
