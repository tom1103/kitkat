# 7 Paramètres

- 7.1 Groupe de paramètres 8-** Communication et option

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="3">8-01 Type contrôle</td></tr>
<tr><td colspan="2">Option:</td><td>Fonction:</td></tr>
<tr><td></td><td></td><td>Le réglage de ce paramètre annule les réglages des 8-50 Sélect.roue libre à<br>8-56 Sélect. réf. par défaut.</td></tr>
<tr><td>[0]</td><td>Digital. et mot ctrl.</td><td>Contrôle utilisant à la fois entrée digitale et mot de contrôle.</td></tr>
<tr><td>[1]</td><td>Seulement digital</td><td>Contrôle utilisant des entrées digitales uniquement.</td></tr>
<tr><td>[2]</td><td>Mot Contr. seulement</td><td>Contrôle utilisant uniquement le mot de contrôle.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="3">8-04 Mot de ctrl.Fonct.dépas.tps</td></tr>
<tr><td colspan="3">Sélectionner la fonction de temporisation. Celle-ci s'active si le mot de contrôle n'est pas mis à jour dans le laps de temps spécifié au par. 8-03 Mot de ctrl.Action dépas.tps. Option: Fonction:</td></tr>
<tr><td>[0]</td><td>Inactif</td><td>Reprend le contrôle via le bus série (bus de terrain ou standard) en utilisant le mot de contrôle le plus récent.</td></tr>
<tr><td>[1]</td><td>Gel sortie</td><td>Gèle la fréquence de sortie jusqu'à la reprise de la communication.</td></tr>
<tr><td>[2]</td><td>Arrêt</td><td>S'arrête avec un redémarrage automatique lorsque la communication reprend.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Fait tourner le moteur à la fréquence de jogging jusqu'à ce que la communication reprenne.</td></tr>
<tr><td>[4]</td><td>Vitesse max.</td><td>Fait tourner le moteur à la fréquence maximum jusqu'à la reprise de la communi-cation.</td></tr>
<tr><td>[5]</td><td>Arrêt et alarme</td><td>Arrête le moteur puis réinitialise le variateur de fréquence afin de redémarrer : via le bus de terrain, via [Reset] ou via une entrée digitale.</td></tr>
<tr><td>[7]</td><td>Sélect.proc.1</td><td>Change le process lors du rétablissement de la communication après une tempori-sation du mot de contrôle. Si la communication reprend après une tempori-sation, le par. 8-05 Fonction fin dépass.tps. définit s'il faut reprendre le process utilisé avant la temporisation ou maintenir le process avalisé par la fonction de tempori-sation.</td></tr>
<tr><td>[8]</td><td>Sélect.proc.2</td><td>Voir [7] Sélect.proc.1</td></tr>
<tr><td>[9]</td><td>Sélect.proc.3</td><td>Voir [7] Sélect.proc.1</td></tr>
<tr><td>[10]</td><td>Sélect.proc.4</td><td>Voir [7] Sélect.proc.1</td></tr>
<tr><td>[26]</td><td>Trip</td><td></td></tr>
</table>
</div>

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

|8-13|Mot état configurable||8-13|Mot état configurable||
|---|---|---|---|---|---|
|Option:||Fonction:|Option:||Fonction:|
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
<tr><td>8-90 Vitesse Bus Jog 1</td><td>100 tr/min</td><td>0-4-13 Vit.mot., limite supér. [tr/min]</td><td>67</td><td>Uint16</td></tr>
<tr><td>8-91 Vitesse Bus Jog 2</td><td>200 tr/min</td><td>0-4-13 Vit.mot., limite supér. [tr/min]</td><td>67</td><td>Uint16</td></tr>
<tr><td>12-00 Attribution adresse IP</td><td>[20] *Depuis ID nœud</td><td>-</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-01 Adresse IP</td><td>192.168.100.xxx</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-02 Masque sous-réseau</td><td>255.255.255.0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-03 Passerelle par défaut</td><td>0.0.0.0</td><td>-</td><td>-</td><td>Non signé 32 bits</td></tr>
<tr><td>12-08 Nom d'hôte</td><td></td><td>-</td><td>-</td><td>Chaîne</td></tr>
<tr><td>12-09 Adresse physique</td><td>00:1B:08:00:00:00</td><td>-</td><td>-</td><td>Chaîne visible 17</td></tr>
<tr><td>12-10 État lien</td><td>[0] Pas de lien</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-11 Durée lien</td><td>00:00:00:00</td><td>-</td><td>-</td><td>Diff. de temps avec date</td></tr>
<tr><td>12-12 Négociation auto</td><td>[1] Actif</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-13 Vitesse lien</td><td>[2] 100 Mbps</td><td>[0-2]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-14 Lien duplex</td><td>[0] Semi-duplex</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-20 Instance de ctrl</td><td>Dépend de l'application</td><td>0-255</td><td></td><td></td></tr>
<tr><td>12-21 Proc./Ecrit.config.données</td><td>Dépend de l'application</td><td></td><td></td><td></td></tr>
<tr><td>12-22 Proc./Lect.config.données</td><td>16</td><td></td><td>1-32</td><td></td></tr>
<tr><td>12-23 Process Data Config Write Size</td><td>16</td><td></td><td>1-32</td><td></td></tr>
<tr><td>12-24 Process Data Config Read Size</td><td>0</td><td>0-4294967295</td><td></td><td></td></tr>
<tr><td>12-28 Stock.val.données</td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-29 Toujours stocker</td><td>[0] Inactif</td><td></td><td></td><td></td></tr>
<tr><td>12-60 Node ID</td><td>[1]</td><td>[0-240]</td><td></td><td>Non signé 8 bits</td></tr>
<tr><td>12-62 SDO Timeout</td><td>30000</td><td>[0-65535]</td><td></td><td>Non signé 16 bits</td></tr>
<tr><td>12-63 Basic Ethernet Timeout</td><td>[5000000]</td><td>[0-4294967296]</td><td></td><td>Non signé 32 bits</td></tr>
<tr><td>12-66 Threshold</td><td>[15]</td><td>[0-4294967296]</td><td></td><td>Non signé 32 bits</td></tr>
<tr><td>12-67 Threshold Counters</td><td>[0]</td><td>[0-4294967296]</td><td></td><td>Non signé 32 bits</td></tr>
<tr><td>12-68 Cumulative Counters</td><td>[0]</td><td>[0-4294967296]</td><td></td><td>Non signé 32 bits</td></tr>
<tr><td>12-80 Serveur FTP</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-81 Serveur HTTP</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-82 Service SMTP</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-89 Port canal fiche transparent</td><td>[0] Inactif</td><td>[0–1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-90 Diagnostic câble</td><td>[0] Inactif</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
</table>
</div>

<span id="page-49"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre</td><td>Valeur par défaut</td><td>Plage</td><td>Indice de conversion</td><td>Type de données</td></tr>
<tr><td>12-91 Auto Cross Over</td><td>[0] Activé (démarrage possible)</td><td>[0-1]</td><td>-</td><td>Non signé 8 bits</td></tr>
<tr><td>12-93 Longueur erreur câble</td><td>0</td><td>0-200</td><td>0</td><td>Non signé 16 bits</td></tr>
<tr><td>12-98 Compteurs interface</td><td>0</td><td>0-65535</td><td>-</td><td>Non signé 16 bits</td></tr>
<tr><td>12-99 Compteurs médias</td><td>0</td><td>0-65535</td><td>-</td><td>Non signé 16 bits</td></tr>
<tr><td>16-84 Impulsion démarrage</td><td>0</td><td>0-FFFF</td><td>0</td><td>V2</td></tr>
<tr><td>16-90 Mot d'alarme</td><td>0</td><td>0-FFFF</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-92 Mot avertis.</td><td>0</td><td>0-FFFF</td><td>0</td><td>Uint32</td></tr>
</table>
</div>

Tableau 7.1 Paramètres spécifiques

Se reporter au Manuel d'utilisation concerné pour obtenir une liste complète des paramètres.

<span id="page-50"></span>
