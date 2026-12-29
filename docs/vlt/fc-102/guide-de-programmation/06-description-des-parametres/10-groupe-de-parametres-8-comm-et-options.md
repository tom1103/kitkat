# 6.10 Groupe de paramètres 8- Comm. et options

## 6.10.1 8-0* Réglages généraux

#### 8-01 Type contrôle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le réglage de ce paramètre annule les réglages effectués dans les paramètres 8 -50 Sélect.roue libre à 8-56 Sélect. réf. par défaut.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital. et mot ctrl.</td><td>Utiliser l’entrée digitale et le mot de contrôle.</td></tr>
<tr><td>[1]</td><td>Seulement digital</td><td>Utiliser uniquement les entrées digitales.</td></tr>
<tr><td>[2]</td><td>Mot Contr. seulement</td><td>Utiliser le mot de contrôle uniquement.</td></tr>
</table>
</div>

#### 8-02 Source contrôle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

Sélectionner la source du mot de contrôle : l’une des deux interfaces série ou des quatre options installées. Lors de la mise sous tension initiale, le variateur règle automatiquement ce paramètre sur [3] Option A s’il détecte une option de bus de terrain valide installée à l’emplacement A. Lorsque l’option est supprimée, le variateur détecte un changement de configuration, règle le paramètre 8-02 Source contrôle sur le réglage par défaut [1] FC RS485et s’arrête. Si une option est installée après la mise sous tension initiale, le réglage du paramètre 8-02 Source contrôle ne change pas, mais le variateur s’arrête et affiche : _Alarme 67, Modif. option_ . Lors de la mise à niveau d’une option de bus dans un variateur qui n’avait pas d’option bus installée au départ, basculer le contrôle sur le bus. Ceci est nécessaire pour des raisons de sécurité afin d’éviter un changement accidentel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>Port FC</td><td></td></tr>
<tr><td>[2]</td><td>Port USB</td><td></td></tr>
<tr><td>[3]</td><td>Option A</td><td></td></tr>
<tr><td>[4]</td><td>Option B</td><td></td></tr>
<tr><td>[5]</td><td>Option C0</td><td></td></tr>
<tr><td>[6]</td><td>Option C1</td><td></td></tr>
<tr><td>[30]</td><td>Can externe</td><td></td></tr>
</table>
</div>

<span id="page-225"></span>

#### 8-03 Ctrl.Action dépas.tps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,5 à 18000 s</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps maximal théorique séparant la réception de 2 télégrammes consécutifs. Si ce délai est dépassé, cela indique que la communication série s’est arrêtée. La fonction sélectionnée au paramètre 8-04 Contrôle Fonct.dépas.tps est ensuite exécutée. Un mot de contrôle valide déclenche le compteur de temporisation.

8-04 Contrôle Fonct.dépas.tps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de temporisation. Celle-ci s’active lorsque le mot de contrôle et la référence ne sont pas mis à jour dans le laps de temps spécifié au paramètre 8-03 Ctrl.Action dépas.tps.

**REMARQUE**

Pour modifier le process après une temporisation, procéder comme suit :

l Régler le paramètre 0-10 Process actuel sur [9] Multi process. l Sélectionner le lien correspondant au paramètre 0-12 Ce réglage lié à.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Reprend le contrôle via le bus de terrain (bus de terrain ou standard) en utilisant le mot de contrôle le plus récent.</td></tr>
<tr><td>[1]</td><td>Gel sortie</td><td>Gèle la fréquence de sortie jusqu’à la reprise de la communication.</td></tr>
<tr><td>[2]</td><td>Arrêt</td><td>S’arrête avec un redémarrage automatique lorsque la communication reprend.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Fait tourner le moteur à la fréquence de jogging jusqu’à ce que la communication reprenne.</td></tr>
<tr><td>[4]</td><td>Vitesse max.</td><td>Fait tourner le moteur à la fréquence maximum jusqu’à la reprise de la communication.</td></tr>
<tr><td>[5]</td><td>Arrêt et alarme</td><td>Arrête le moteur, puis réinitialise le variateur afin de redémarrer :<br>• par le bus de terrain ;<br>• par [Reset] ;<br>• via une entrée digitale.</td></tr>
<tr><td>[7]</td><td>Sélectionner process 1</td><td>Change le process après une temporisation du mot de contrôle. Si la communication reprend après une temporisation, le paramètre 8-05 Fonction fin dépass.tps reprend le process utilisé avant la temporisation ou maintient le process avalisé par la fonction de temporisation.</td></tr>
<tr><td>[8]</td><td>Sélectionner process 2</td><td>Voir [7] Sélectionner process 1.</td></tr>
</table>
</div>

![](../_img/p0225-11.png){width=720px}

<span id="page-226"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[9]</td><td>Sélectionner process 3</td><td>Voir [7] Sélectionner process 1.</td></tr>
<tr><td>[10]</td><td>Sélectionner process 4</td><td>Voir [7] Sélectionner process 1.</td></tr>
<tr><td>[20]</td><td>Déclench. dépass.N2</td><td></td></tr>
<tr><td>[27]</td><td>Forced stop and trip</td><td></td></tr>
<tr><td>[30]</td><td>Warning only</td><td></td></tr>
</table>
</div>

#### 8-05 Fonction fin dépass.tps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Reprise proc.</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’action après réception d’un mot de contrôle valide suite à une temporisation. Ce paramètre est uniquement actif lorsque le paramètre 8-04 Contrôle Fonct.dépas.tps est réglé sur :

- _[7] Setup 1_

- _[8] Setup 2_

- _[9] Setup 3_

- _[10] Setup 4_

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Maintien proc.</td><td>Conserve le process sélectionné au paramètre 8-04 Contrôle Fonct.dépas.tps et affiche un avertissement jusqu’à ce que le paramètre 8-06 Reset dépas. temps bascule. Le variateur reprend ensuite son process initial.</td></tr>
<tr><td>[1]*</td><td>Reprise proc.</td><td>Revient au process actif avant la temporisation.</td></tr>
</table>
</div>

#### 8-06 Reset dépas. temps

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Pas de reset</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est uniquement actif lorsque [0] Maintien proc. a été sélectionné au paramètre 8-05 Fonction fin dépass.tps.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Pas de reset</td><td>Conserve le process spécifié au paramètre 8-04 Contrôle Fonct.dépas.tps après une temporisation du mot de contrôle.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Restaure le process initial du variateur suite à une temporisation du mot de contrôle. Le variateur effectue le reset et revient immédiatement sur le réglage [0] Pas de reset.</td></tr>
</table>
</div>

<span id="page-227"></span>

#### 8-07 Activation diagnostic

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactiver</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est sans objet pour DeviceNet.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactiver</td><td></td></tr>
<tr><td>[1]</td><td>Décl./Alarm.</td><td></td></tr>
<tr><td>[2]</td><td>Déclen.avert.&amp;alarm</td><td></td></tr>
</table>
</div>

#### 8-08 Filtrage affichage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [1]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser cette fonction si les affichages de valeur du signal de retour vitesse sur le bus de terrain sont fluctuants. Sélectionner [1] Données mot. filt. LP si la fonction est nécessaire. Un cycle de puissance est requis pour que les modifications soient prises en compte.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Données mot. filt. std|Affichages normaux du bus de terrain.|
|[1]|Données mot. filt. LP|Affichages filtrés du bus de terrain des paramètres suivants :<br>l<br>Paramètre 16-10 Puissance moteur [kW]<br>l<br>Paramètre 16-11 Puissance moteur[CV]<br>l<br>Paramètre 16-12 Tension moteur<br>l<br>Paramètre 16-14 Courant moteur<br>l<br>Paramètre 16-16 Couple [Nm]<br>l<br>Paramètre 16-17 Vitesse moteur [tr/min]<br>l<br>Paramètre 16-22 Couple [%]<br>l<br>Paramètre 16-25 Torque [Nm] High|

#### 8-09 Jeu caractères commun.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le jeu de caractères de communication à prendre en charge.

<span id="page-228"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>ISO 8859-1</td><td></td></tr>
<tr><td>[1]</td><td>ANSI X3.4</td><td></td></tr>
<tr><td>[2]</td><td>UTF-8</td><td></td></tr>
</table>
</div>

## 6.10.2 8-1* Régl. contrôle

#### 8-10 Profil de ctrl

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Profil FC</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’interprétation des mots de contrôle et d’état correspondant au bus de terrain installé. Seules les sélections valables pour le bus de terrain installé à l’emplacement A sont visibles sur l’affichage LCP. Pour en savoir plus sur la sélection de [0] Profil FC et [1] Profil PROFIdrive, se reporter au manuel de configuration du produit. Pour en savoir plus sur la sélection de [1] Profil PROFIdrive, se reporter au guide d’installation du bus de terrain installé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Profil FC</td><td></td></tr>
<tr><td>[1]</td><td>Profil PROFIdrive</td><td></td></tr>
<tr><td>[5]</td><td>ODVA</td><td>Disponible uniquement avec VLT® DeviceNet MCA 104 et VLT® EtherNet/IP MCA 121.</td></tr>
<tr><td>[7]</td><td>CANopen DSP 402</td><td></td></tr>
<tr><td>[22]</td><td>PROFIdrive v4_2 profile</td><td></td></tr>
</table>
</div>

#### 8-13 Mot état configurable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Profil par défaut</td><td>Type de paramètre :</td><td>Option, tableau [16]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’interprétation des mots de contrôle et d’état correspondant au bus de terrain installé. Seules les sélections valables pour le bus de terrain installé à l’emplacement A sont visibles sur l’affichage LCP. Pour en savoir plus sur la sélection de [1] Profil PROFIdrive, se reporter au guide d’installation du bus de terrain installé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Pas de fonction</td><td>L’entrée est toujours basse.</td></tr>
<tr><td>[1]*</td><td>Profil par défaut</td><td>Dépend du profil défini au paramètre 8-10 Profil de ctrl.</td></tr>
<tr><td>[2]</td><td>Alarme 68 seule</td><td>L’entrée devient haute chaque fois que l’alarme 68, Arrêt sécurité est active et devient basse chaque fois que l’alarme 68, Arrêt sécurité n’est pas active.</td></tr>
<tr><td>[3]</td><td>Déclen. sf alarme 68</td><td>Défini en cas d’arrêt, à moins que l’alarme 68, Safe Torque Off, ne soit programmée pour exécuter l’arrêt.</td></tr>
</table>
</div>

![](../_img/p0228-11.png){width=701px}

<span id="page-229"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[9]</td><td>Vir. master on ref.</td><td></td></tr>
<tr><td>[10]</td><td>État IN18</td><td>Le bit indique l’état de la borne 18. 0 indique que la borne est basse. 1 indique que la borne est élevée.</td></tr>
<tr><td>[11]</td><td>État IN19</td><td>Le bit indique l’état de la borne 19. 0 indique que la borne est basse. 1 indique que la borne est élevée.</td></tr>
<tr><td>[12]</td><td>État IN27</td><td>Le bit indique l’état de la borne 27. 0 indique que la borne est basse. 1 indique que la borne est élevée.</td></tr>
<tr><td>[13]</td><td>État IN29</td><td>Le bit indique l’état de la borne 29. 0 indique que la borne est basse. 1 indique que la borne est élevée.</td></tr>
<tr><td>[14]</td><td>État IN32</td><td>Le bit indique l’état de la borne 32. 0 indique que la borne est basse. 1 indique que la borne est élevée.</td></tr>
<tr><td>[15]</td><td>État IN33</td><td>Le bit indique l’état de la borne 33. 0 indique que la borne est basse. 1 indique que la borne est élevée.</td></tr>
<tr><td>[16]</td><td>État IN37</td><td>L’entrée augmente dès que la borne 37 est à 0 V et diminue dès que la borne 37 est à 24 V.</td></tr>
<tr><td>[17]</td><td>X30/2 DI status</td><td></td></tr>
<tr><td>[18]</td><td>X30/3 DI status</td><td></td></tr>
<tr><td>[19]</td><td>X30/4 DI status</td><td></td></tr>
<tr><td>[21]</td><td>Avertis.thermiq.</td><td>L’avertissement thermique s’active lorsque la limite de température est dépassée dans le moteur, le variateur, la résistance de freinage ou la thermistance.</td></tr>
<tr><td>[30]</td><td>Défaut frein. (IGBT)</td><td>La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT de freinage. Cette fonction sert à protéger le variateur en cas de défaut des modules de freinage. Utiliser la sortie/le relais pour couper la tension réseau sur le variateur.</td></tr>
<tr><td>[40]</td><td>Hors plage réf.</td><td></td></tr>
<tr><td>[49]</td><td>Derate active</td><td></td></tr>
<tr><td>[54]</td><td>Fonctionne</td><td></td></tr>
<tr><td>[59]</td><td>Sur référence</td><td></td></tr>
<tr><td>[60]</td><td>Comparateur 0</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 0 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[61]</td><td>Comparateur 1</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 1 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[62]</td><td>Comparateur 2</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 2 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[63]</td><td>Comparateur 3</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 3 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
</table>
</div>

<span id="page-230"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[64]</td><td>Comparateur 4</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 4 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[65]</td><td>Comparateur 5</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si Comparateur 5 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[66]</td><td>Comparator 6</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 6 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 7 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 8 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td>Voir le groupe de paramètres 13-1* Comparateurs. Si le comparateur 9 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[70]</td><td>Règle logique 0</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 0 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[71]</td><td>Règle logique 1</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 1 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[72]</td><td>Règle logique 2</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 2 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[73]</td><td>Règle logique 3</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 3 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[74]</td><td>Règle logique 4</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 4 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[75]</td><td>Règle logique 5</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 5 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[76]</td><td>Logic Rule 6</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 6 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[77]</td><td>Logic Rule 7</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 7 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[78]</td><td>Logic Rule 8</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 8 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
</table>
</div>

![](../_img/p0230-02.png){width=701px}

<span id="page-231"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[79]</td><td>Logic Rule 9</td><td>Voir le groupe de paramètres 13-4* Règles de Logique. Si la règle logique 8 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[80]</td><td>Sortie digitale A</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie augmente dès que l’action logique avancée [38] Déf. sort. dig.<br>A haut est exécutée. La sortie diminue dès que l’action logique avancée [32] Déf. sort. dig. A bas est exécutée.</td></tr>
<tr><td>[81]</td><td>Sortie digitale B</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie augmente dès que l’action logique avancée [39] Déf. sort. dig.<br>B haut est exécutée. La sortie diminue dès que l’action logique avancée [33] Déf. sort. dig. B bas est exécutée.</td></tr>
<tr><td>[82]</td><td>Sortie digitale C</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie augmente dès que l’action logique avancée [40] Déf. sort. dig.<br>C haut est exécutée. La sortie diminue dès que l’action logique avancée [34] Déf. sort. dig. C bas est exécutée.</td></tr>
<tr><td>[83]</td><td>Sortie digitale D</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie augmente dès que l’action logique avancée [41] Déf. sort. dig.<br>D haut est exécutée. La sortie diminue dès que l’action logique avancée [35] Déf. sort. dig. D bas est exécutée.</td></tr>
<tr><td>[84]</td><td>Sortie digitale E</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie augmente dès que l’action logique avancée [42] Déf. sort. dig.<br>E haut est exécutée. La sortie diminue dès que l’action logique avancée [36] Déf. sort. dig. E bas est exécutée.</td></tr>
<tr><td>[85]</td><td>Sortie digitale F</td><td>Voir le paramètre 13-52 Action contr. logique avancé. La sortie augmente dès que l’action logique avancée [43] Déf. sort. dig.<br>F haut est exécutée. La sortie diminue dès que l’action logique avancée [37] Déf. sort. dig. F bas est exécutée.</td></tr>
<tr><td>[86]</td><td>ATEX ETR cur. alarm</td><td></td></tr>
<tr><td>[87]</td><td>ATEX ETR freq. alarm</td><td></td></tr>
<tr><td>[88]</td><td>ATEX ETR cur. warning</td><td></td></tr>
<tr><td>[89]</td><td>ATEX ETR freq. warning</td><td></td></tr>
<tr><td>[181]</td><td>Maintenance prév.</td><td></td></tr>
<tr><td>[190]</td><td>Abs. de débit</td><td></td></tr>
<tr><td>[191]</td><td>Pompe à sec</td><td></td></tr>
<tr><td>[192]</td><td>Fin de courbe</td><td></td></tr>
<tr><td>[193]</td><td>Mode veille</td><td></td></tr>
<tr><td>[194]</td><td>Courroie cassée</td><td></td></tr>
<tr><td>[196]</td><td>Mode incendie</td><td></td></tr>
<tr><td>[197]</td><td>M incend. a été actif</td><td></td></tr>
<tr><td>[198]</td><td>Limites du mode incendie</td><td></td></tr>
<tr><td>[200]</td><td>User defined alerts</td><td></td></tr>
</table>
</div>

<span id="page-232"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[234]</td><td>Fire M. OPR unexpected</td><td></td></tr>
<tr><td>[254]</td><td>Test du mode incendie</td><td></td></tr>
</table>
</div>

#### 8-14 Mot contrôle configurable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Profil par défaut</td><td>Type de paramètre :</td><td>Option, tableau [16]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Il s’agit d’un paramètre de tableau pourvu de 16 éléments, 1 élément pour chaque bit dans la plage 0 à 15. Chacun des bits peut être réglé sur l’une des options suivantes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Aucun</td><td>Le variateur ignore les informations fournies par ce bit.</td></tr>
<tr><td>[1]*</td><td>Profil par défaut</td><td>Selon le profil défini au paramètre 8-10 Profil de ctrl.</td></tr>
<tr><td>[2]</td><td>CTW valide, actif à l’état bas</td><td>S’il est réglé sur 1, le variateur ignore les autres bits du mot de contrôle.</td></tr>
<tr><td>[7]</td><td>Verrouillage ext.</td><td></td></tr>
<tr><td>[10]</td><td>Bit 10 = 0 &gt; CTW timeout</td><td></td></tr>
<tr><td>[15]</td><td>Relais 1</td><td>Contrôler le relais 1.</td></tr>
<tr><td>[16]</td><td>Relais 2</td><td>Contrôler le relais 1.</td></tr>
<tr><td>[22]</td><td>Digital out 27</td><td></td></tr>
<tr><td>[23]</td><td>Digital out 29</td><td></td></tr>
<tr><td>[24]</td><td>Digital out X30/6</td><td></td></tr>
<tr><td>[25]</td><td>Digital out X30/7</td><td></td></tr>
<tr><td>[33]</td><td>Bit 10 = 0 &gt; CTW TO always</td><td></td></tr>
<tr><td>[66]</td><td>Mode veille</td><td></td></tr>
<tr><td>[78]</td><td>Reset preventive maintenance word</td><td></td></tr>
<tr><td>[189]</td><td>Mode incendie</td><td></td></tr>
<tr><td>[190]</td><td>Fire mode ref bit 0</td><td>Permet de choisir l’une des huit références prédéfinies.</td></tr>
<tr><td>[191]</td><td>Fire mode ref bit 1</td><td>Permet de choisir l’une des huit références prédéfinies.</td></tr>
<tr><td>[192]</td><td>Fire mode ref bit 2</td><td>Permet de choisir l’une des huit références prédéfinies.</td></tr>
<tr><td>[193]</td><td>Fire mode setup bit 0</td><td></td></tr>
<tr><td>[194]</td><td>Fire mode setup bit 1</td><td></td></tr>
<tr><td>[195]</td><td>Test fire mode</td><td>Le mode incendie est activé dans un mode de test spécial où le variateur s’arrête à toutes les alarmes.</td></tr>
<tr><td>[235]</td><td>Setup bit 0</td><td></td></tr>
<tr><td>[236]</td><td>Setup bit 1</td><td></td></tr>
</table>
</div>

<span id="page-233"></span>

#### 8-19 Product Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [2]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner 0 pour afficher le code produit du bus de terrain réel en fonction de l’option de bus de terrain installée. Sélectionner 1 pour afficher l’identifiant réel du fabricant.

## 6.10.3 8-2* Counters

8-20 Invalid Memory Write Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 N/A</td><td>Type de paramètre :</td><td>Plage, (0 à 65535)</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le compteur d’erreurs est incrémenté chaque fois que les options de bus de terrain Ethernet écrivent dans une mémoire non valide.

## 6.10.4 8-3* Réglage Port FC

#### 8-30 Protocole

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le protocole à utiliser. Le changement de protocole est uniquement effectif après une mise hors tension du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>FC</td><td>Communication conforme au protocole FC, tel que décrit dans le Manuel de configuration du VLT® HVAC Drive FC 102, Installation et configuration du RS485.</td></tr>
<tr><td>[1]</td><td>FC MC</td><td>Identique à [0] FC, mais à utiliser lors du téléchargement du logiciel sur le variateur ou d’un fichier DLL (contenant des informations relatives aux paramètres disponibles dans le variateur, ainsi que leurs interdépendances) sur le logiciel de programmation MCT 10.</td></tr>
<tr><td>[2]</td><td>Modbus RTU</td><td>Communication conforme au protocole Modbus RTU, tel que décrit dans le Manuel de configuration du VLT® HVAC Drive FC 102, Installation et configuration du RS485.</td></tr>
<tr><td>[3]</td><td>Metasys N2</td><td>Protocole de communication. Le protocole logiciel N2 est de nature générale afin de s’adapter aux propriétés uniques de chaque dispositif. Voir le manuel d’utilisation du VLT® HVAC Drive Metasys.</td></tr>
</table>
</div>

![](../_img/p0233-13.png){width=720px}

<span id="page-234"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>FLN</td><td>Communication conforme au protocole Apogee FLN P1.</td></tr>
<tr><td>[5]</td><td>BACnet</td><td>Communication selon un protocole ouvert de communication de données (Building Automation and Control Network), American National Standard (ANSI/ASHRAE 135-1995).</td></tr>
<tr><td>[9]</td><td>Option FC</td><td>À utiliser lorsqu’une passerelle est connectée au port RS485 intégré, p. ex. la passerelle BACnet. Les changements suivants se produisent :<br>• L’adresse du port FC est réglée sur 1 et le paramètre 8-31 Adresse est désormais utilisé pour définir l’adresse de<br>la passerelle sur le réseau, p. ex. BACnet. Voir le Manuel d’utilisation du VLT® HVAC Drive BACnet.<br>• La vitesse de transmission du port FC est réglée à une valeur fixe (115 200 bauds) et le paramètre 8-32 Vit. transmission est désormais utilisé pour régler la vitesse de transmission du port du réseau (p. ex. BACnet) sur la passerelle.</td></tr>
<tr><td>[20]</td><td>LEN</td><td></td></tr>
</table>
</div>

|[20]|LEN|||
|---|---|---|---|
|8-31 Adresse||||
|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 255|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Saisir l’adresse du port variateur (standard). Plage, valide : Dépend du protocole sélectionné.

#### 8-32 Vit. Trans. port FC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>2400 bauds</td><td>Sélection de la vitesse de transmission du port FC (standard).</td></tr>
<tr><td>[1]</td><td>4800 bauds</td><td></td></tr>
<tr><td>[2]</td><td>9600 bauds</td><td></td></tr>
<tr><td>[3]</td><td>19200 bauds</td><td></td></tr>
<tr><td>[4]</td><td>38400 bauds</td><td></td></tr>
<tr><td>[5]</td><td>57600 bauds</td><td></td></tr>
<tr><td>[6]</td><td>76800 bauds</td><td></td></tr>
<tr><td>[7]</td><td>115200 bauds</td><td></td></tr>
</table>
</div>

<span id="page-235"></span>

#### 8-33 Parité/bits arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Parité paire, 1 bit d’arrêt</td><td></td></tr>
<tr><td>[1]</td><td>Parité impaire, 1 bit d’arrêt</td><td></td></tr>
<tr><td>[2]</td><td>Pas de parité, 1 bit d’arrêt</td><td></td></tr>
<tr><td>[3]</td><td>Pas de parité, 2 bits d’arrêt</td><td></td></tr>
</table>
</div>

#### 8-35 Retard réponse min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 5 à 10000 ms</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Spécifier un retard minimum entre la réception d’une demande et la transmission d’une réponse. Cela permet de surmonter les délais d’exécution du modem.

#### 8-36 Retard réponse max

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 11 à 10001 ms</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Spécifier le retard maximal autorisé entre la transmission d’une demande et la réception de la réponse. Si la réponse du variateur intervient au-delà du temps défini, elle est rejetée.

#### 8-37 Retard inter-char max

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,00 à 35,00 ms</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-5</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Spécifier le temps maximum autorisé entre chaque réception de deux octets. Ce paramètre active la temporisation si la transmission est interrompue. Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [1] FC MC protocol.

#### 8-39 Protocol/Profile Firmware Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 10, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-236"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>VisStr [10]</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Ce paramètre indique la révision du micrologiciel comme suit :

- Indice [0] = FC

- Indice [1] = Modbus

- Indice [2] = Metasys N2

- Indice [3] = FLN

- Indice [4] = BACnet

- Indice [5] = Future native protocol

- Indice [6] = PROFIdrive profile

- Indice [7] = DS402 profile

## 6.10.5 8-4* Déf. protocol FCMC

#### 8-40 Sélection Télégramme

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Télégr. standard 1</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Télégr. standard 1</td><td>Permet l’utilisation de télégrammes librement configurables ou de télégrammes standard pour le port FC.</td></tr>
<tr><td>[100]</td><td>Aucun</td><td></td></tr>
<tr><td>[101]</td><td>PPO 1</td><td></td></tr>
<tr><td>[102]</td><td>PPO 2</td><td></td></tr>
<tr><td>[103]</td><td>PPO 3</td><td></td></tr>
<tr><td>[104]</td><td>PPO 4</td><td></td></tr>
<tr><td>[105]</td><td>PPO 5</td><td></td></tr>
<tr><td>[106]</td><td>PPO 6</td><td></td></tr>
<tr><td>[107]</td><td>PPO 7</td><td></td></tr>
<tr><td>[108]</td><td>PPO 8</td><td></td></tr>
<tr><td>[109]</td><td>PPO 9</td><td></td></tr>
<tr><td>[200]</td><td>Télégr. perso 1</td><td>Permet l’utilisation de télégrammes librement configurables ou de télégrammes standard pour le port FC.</td></tr>
</table>
</div>

#### 8-42 Config. écriture PCD

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [64]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

<span id="page-237"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner les paramètres à attribuer aux télégrammes du PCD. Le nombre de PCD disponibles dépend du type de télégramme. Les valeurs contenues dans les PCD sont ensuite écrites dans les paramètres sélectionnés sous forme de valeurs de données.

#### 8-43 Config. lecture PCD

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 9999, tableau [64]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner les paramètres à attribuer aux PCD des télégrammes. Le nombre de PCD disponibles dépend du type de télégramme. Les PCD contiennent les valeurs de données réelles des paramètres sélectionnés.

#### 8-45 Commande transaction BTM

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut.</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Write to active setup</td><td></td></tr>
<tr><td>[2]</td><td>Lancer transaction</td><td>Valider tous les paramètres envoyés en mode BTM.</td></tr>
<tr><td>[3]</td><td>Effacer erreur</td><td>Lorsque le paramètre 8-46 État transaction BTM affiche une erreur (3 à 8), le paramètre doit être effacé en définissant cette valeur.</td></tr>
<tr><td>[4]</td><td>Write to setup 1</td><td></td></tr>
<tr><td>[5]</td><td>Write to setup 2</td><td></td></tr>
<tr><td>[6]</td><td>Write to setup 3</td><td></td></tr>
<tr><td>[7]</td><td>Write to setup 4</td><td></td></tr>
<tr><td>[8]</td><td>Cancel BTM transaction</td><td>Annuler toute activité BTM. Les paramètres ne sont pas validés.</td></tr>
</table>
</div>

#### 8-46 État transaction BTM

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-238"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Transaction lancée</td><td></td></tr>
<tr><td>[2]</td><td>Transaction en cours</td><td></td></tr>
<tr><td>[3]</td><td>Transact. trop longue</td><td></td></tr>
<tr><td>[4]</td><td>Err: param. inconnu</td><td></td></tr>
<tr><td>[5]</td><td>Err: Param. hors gamme</td><td></td></tr>
<tr><td>[6]</td><td>Transaction failed</td><td></td></tr>
</table>
</div>

#### 8-47 Temps maxi BTM

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>60 s</td><td>Type de paramètre :</td><td>Plage, 1 à 360 s</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Sélectionner la temporisation BTM après qu’une transaction BTM a commencé. La temporisation se situe entre chaque écriture acyclique des paramètres.

#### 8-48 BTM Maximum Errors

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>21</td><td>Type de paramètre :</td><td>Plage, 0 à 21</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le nombre maximal autorisé d’erreurs de mode de transfert en masse (BTM) avant d’annuler l’opération. S’il est réglé au maximum, il n’y a aucune annulation.

#### 8-49 BTM Error Log

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,000 à 9999,255, tableau [22]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Liste des paramètres qui ont échoué pendant le mode de transfert en masse. La valeur après la séparation décimale correspond au code de défaut (255 signifie aucune erreur).

## 6.10.6 8-5* Digital/Bus

Paramètres de configuration de la fusion du mot de contrôle.

**REMARQUE**

Ces paramètres sont uniquement actifs lorsque le paramètre 8-01 Type contrôle est réglé sur [0] Digital. et mot ctrl.

<span id="page-239"></span>

#### 8-50 Sélect.roue libre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[3] Digital ou bus</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner un déclencheur pour la fonction de roue libre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Entrée dig.</td><td>Une entrée digitale déclenche la fonction de roue libre.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la fonction de roue libre.</td></tr>
<tr><td>[2]</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la fonction de roue libre.</td></tr>
<tr><td>[3]*</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la fonction de roue libre.</td></tr>
</table>
</div>

#### 8-52 Sélect.freinage CC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la commande du frein CC à l’aide des bornes (entrées digitales) et/ou du bus de terrain.

|||**REMARQUE**|
|---|---|---|
|Si leparamè|tre 1-10 Construction moteurest réglé sur[1] PM, SPM non saillant, seule l’option[0] Entrée dig.est disponible.||
|**Option**|**Nom**|**Description**|
|[0]|Entrée dig.|Activer une commande de démarrage via une entrée digitale.|
|[1]|Bus|Activer une commande de démarrage via un port de<br>communication série ou une option bus de terrain.|
|[2]|Digital et bus|Activer une commande de démarrage via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|[3]|Digital ou bus|Activer une commande de démarrage via le bus de terrain/port de<br>communication série ou via l’une des entrées digitales.|

#### 8-53 Sélect.dém.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[3] Digital ou bus</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner ce qui déclenche la fonction au démarrage.

<span id="page-240"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Entrée dig.</td><td>Une entrée digitale déclenche la fonction au démarrage.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la fonction au démarrage.</td></tr>
<tr><td>[2]</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la fonction au démarrage.</td></tr>
<tr><td>[3]*</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenchent la fonction au démarrage.</td></tr>
<tr><td>8-54 Sélect.Invers.</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

##### Sélectionner le déclencheur pour la fonction d’inversion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Entrée dig.</td><td>Une entrée digitale déclenche la fonction d’inversion.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la fonction d’inversion.</td></tr>
<tr><td>[2]</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la fonction d’inversion.</td></tr>
<tr><td>[3]</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la fonction d’inversion.</td></tr>
<tr><td>8-55 Sélect.proc.</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[3] Digital ou bus</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner ce qui déclenche la sélection de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Entrée dig.</td><td>Une entrée digitale déclenche la sélection de process.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la sélection de process.</td></tr>
<tr><td>[2]</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la sélection de process.</td></tr>
<tr><td>[3]*</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la sélection de process.</td></tr>
</table>
</div>

<span id="page-241"></span>

#### 8-56 Sélect. réf. par défaut

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[3] Digital ou bus</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le déclencheur de la sélection de référence prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Entrée dig.</td><td>Une entrée digitale déclenche la sélection de référence prédéfinie.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Un port de communication série ou le bus de terrain déclenche la sélection de référence prédéfinie.</td></tr>
<tr><td>[2]</td><td>Digital et bus</td><td>Le bus de terrain/port de communication série et une entrée digitale déclenchent la sélection de référence prédéfinie.</td></tr>
<tr><td>[3]*</td><td>Digital ou bus</td><td>Le bus de terrain/port de communication série ou une entrée digitale déclenche la sélection de référence prédéfinie.</td></tr>
</table>
</div>

## 6.10.7 8-7* BACnet

#### 8-70 Instance dispositif BACnet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1</td><td>Type de paramètre :</td><td>Plage, 0 à 4194302</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Saisir un numéro d’ID unique pour le dispositif BACnet.

#### 8-72 Maîtres max MS/TP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>127</td><td>Type de paramètre :</td><td>Plage, 1 à 127</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Définir l’adresse du maître qui détient l’adresse la plus haute sur ce réseau. Faire baisser cette valeur pour optimiser l’invitation à émettre pour le jeton.

#### 8-73 Cadres info max MS/TP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1</td><td>Type de paramètre :</td><td>Plage, 1 à 65534</td></tr>
</table>
</div>

<span id="page-242"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Définir le nombre de trames d’info./de données que le dispositif est autorisé à envoyer lorsqu’il détient le jeton.

#### 8-74 "Startup I am"

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Vers mise ss tens°</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Choisir si le dispositif doit envoyer le message de service « I-Am » uniquement à la mise sous tension ou en continu avec un intervalle d’environ 1 minute.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>*[0]</td><td>Vers mise ss tens°</td><td></td></tr>
<tr><td>[1]</td><td>En continu</td><td></td></tr>
</table>
</div>

#### 8-75 Initialis. mot de passe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 1 à 20</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr [20]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Saisir le mot de passe nécessaire à l’exécution de la réinitialisation du variateur depuis BACnet.

#### 8-76 VFD Fault Code Mapping New

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut.</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<span id="page-243"></span>

**REMARQUE**

Ce paramètre est uniquement actif lorsque le paramètre 8-30 Protocole est réglé sur [5] BACnet ou [9] Option FC.

Si cette option est activée, une nouvelle méthode de cartographie des codes de défaut p-VFD selon la norme ASHRAE BACnet est utilisée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>*[0]</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

## 6.10.8 8-8* Diagnostics port FC

Ces paramètres permettent de surveiller la communication par bus via le port RD 485 du variateur, bornes 68-69.

#### 8-80 Compt.message bus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes valides détectés sur le bus.

#### 8-81 Compt.erreur bus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [6]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes avec erreurs (p. ex. erreur CRC) détectés sur le bus.

#### 8-82 Compt.message esclave

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes valides envoyés à l’esclave par le variateur.

#### 8-83 Compt.erreur esclave

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes d’erreur, qui ne sont pas exécutés par le variateur.

<span id="page-244"></span>

#### Paramètre 8-84 Mess. esclaves envoyés

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nb de messages envoyés par ce variateur.

#### 8-85 Erreurs tempo esclave

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nb de messages supprimés suite à temporisation.

#### 8-89 Compt. diagnostics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 2147483648 à 2147483647, tableau [10]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de messages détectés sur le bus.

## 6.10.9 8-9* Bus jog.

8-90 Vitesse Bus Jog 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à par. 4-13 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la vitesse de jogging. Vitesse de jogging fixe activée via le port série ou l’option bus de terrain.

#### 8-91 Vitesse Bus Jog 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>200 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à par. 4-13 [tr/min]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la vitesse de jogging. Vitesse de jogging fixe activée via le port série ou l’option bus de terrain.

#### 8-95 Retour bus 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -200 à 200</td></tr>
</table>
</div>

<span id="page-245"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de régler une valeur de retour du bus via le port de communication série ou les options. La valeur de retour fait partie de l’utilisation du retour. Le retour du bus peut être sélectionné comme source du retour.

#### 8-96 Retour bus 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, -200 à 200</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>N2</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de régler une valeur de retour du bus via le port de communication série ou les options. La valeur de retour fait partie de l’utilisation du retour. Le retour du bus peut être sélectionné comme source du retour.
