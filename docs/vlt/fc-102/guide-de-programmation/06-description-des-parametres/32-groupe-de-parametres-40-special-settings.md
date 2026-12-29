# 6.32 Groupe de paramètres 40- Special Settings

## 6.32.1 40-1* Aux. Functions Control

40-10 Kin. Back-up UdcRef

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 300 à 1080 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la tension du bus CC pour le mode sauvegarde cinétique. Pour régler une tension du bus CC plus élevée en cas de défaut déséquilibré, régler le paramètre 14-10 Panne secteur sur [4] Sauvegarde cinétique et laisser le paramètre 40-14 Mains Loss Duration comme défini. Si un maintien de l’alimentation n’est pas nécessaire, régler le paramètre 14-10 Panne secteur sur [1] Décélération ctrlée, [2] Ctrl. ramp-down, trip ou [5] Sauv. cinétiq&alarm.

40-11 Kin. Back-up Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 1000 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La valeur du temps d’intégration du contrôleur de sauvegarde cinétique permet d’optimiser la réponse de tension du bus CC. En cas de capacité externe sur le bus CC, augmenter la valeur. Pour obtenir une réponse de contrôle rapide, diminuer la valeur. Cependant, si la valeur est trop basse, le process devient instable.

#### 40-12 Kin.Back-up Lead Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,150 s</td><td>Type de paramètre :</td><td>Plage, 0,001 à 1000 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
</table>
</div>

![](../_img/p0649-17.png){width=720px}

<span id="page-650"></span>

Type de données : Uint16 Changement pendant Vrai l’exploitation :

**REMARQUE**

Ce paramètre est disponible uniquement en mode contrôle VVC+.

Ce paramètre spécifie le temps de filtrage du contrôleur de sauvegarde cinétique. Augmenter cette valeur pour assurer une commande stable de la tension du bus CC pour les applications à forte inertie.

#### 40-13 Kin. Back-up Min Run Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,005 à 2 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Temps de fonctionnement minimal de la sauvegarde cinétique. Le contrôle de la sauvegarde cinétique doit fonctionner pendant ce temps, même si la tension réseau peut se rétablir pendant ce temps. L’objectif de cette fonction est d’éviter que le variateur n’entre et ne sorte fréquemment du mode de sauvegarde cinétique en cas de fluctuations de la tension réseau.

#### 40-14 Mains Loss Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>60,00 s</td><td>Type de paramètre :</td><td>Plage, 0,05 à 60,00 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>UInt16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur maximale de la durée de perte réseau. Lorsque le paramètre 14-10 Panne secteur = [4] Sauvegarde cinétique, la tension du bus CC augmente jusqu’à la valeur définie au paramètre 40-10 Kin. Back-up UdcRef. Le variateur revient ensuite au fonctionnement normal. Le variateur autorise deux défauts de réseau successifs. Un troisième défaut de réseau déclenche un arrêt. Régler ce paramètre sur 60 s pour désactiver la fonction.

#### 40-15 Kin.Back-up Start Off

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0.0 V</td><td>Type de paramètre :</td><td>Plage, -200,0 à 200,0 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le décalage de tension à ajouter à la référence de la sauvegarde cinétique pour augmenter le gain lorsque la sauvegarde cinétique est activée. Cette fonction est utilisée dans les applications à faible inertie.

## 6.32.2 40-2* PM Motor Specific

#### 40-26 Individual Currents

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-651"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner si les courants des axes individuels doivent être utilisés ou non pour les calculs d’induction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td></td></tr>
<tr><td>[1]</td><td>Actif</td><td></td></tr>
</table>
</div>

## 6.32.3 40-4* Extend. Alarm Log

Les paramètres de ce groupe sont de type tableau, permettant d’afficher 10 journaux d’alarmes max.. [0] correspond aux dernières données enregistrées et [9] aux plus anciennes. Ce groupe de paramètres fournit des détails sur la référence, la fréquence, le courant du moteur, la tension, la tension du bus CC, l’état et les valeurs du mot de contrôle au moment d’une alarme.

#### 40-40 Alarm Log: Ext. Référence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, -200 à 200 %, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur de référence actuelle appliquée sur une base impulsionnelle ou analogique lorsque l’événement enregistré s’est produit.

40-41 Alarm Log: Fréquence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Hz</td><td>Type de paramètre :</td><td>Plage, -3276,8 à 3276,7 [Hz], tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la fréquence réelle du moteur à laquelle l’événement enregistré s’est produit.

#### 40-42 Alarm Log: VLT

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 A</td><td>Type de paramètre :</td><td>Plage, 0 à 10000 A, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le courant du moteur mesuré lorsque l’événement enregistré s’est produit.

#### 40-43 Alarm Log: Tension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 6000 V, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

![](../_img/p0651-17.png){width=720px}

<span id="page-652"></span>

Afficher la tension du moteur lorsque l’événement enregistré s’est produit.

#### 40-44 Alarm Log: DC Link Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 10000 V, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la tension du bus CC lorsque l’événement enregistré s’est produit.

#### 40-45 Alarm Log: Control Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>V2</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le mot de contrôle envoyé par le variateur lorsque l’événement enregistré s’est produit.

#### 40-46 Alarm Log: élargi

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>V2</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le mot d’état envoyé par le variateur lorsque l’événement enregistré s’est produit. 40-47 Alarm Log: Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Nm</td><td>Type de paramètre :</td><td>Plage, -30000 à 30000 [Nm], tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le couple moteur réel lorsque l’événement enregistré s’est produit.

#### 40-48 Alarm Log: CBM Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 300 %, tableau [10]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur réelle du CBM pour cette alarme.

40-49 Alarm Log: CBM Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 300 %, tableau [10]</td></tr>
</table>
</div>

<span id="page-653"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le seuil du CBM pour cette alarme.

## 6.32.4 40-5* Advanced Control Settings

#### 40-50 Flux Sensorless Model Shift

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour activer ou désactiver la commutation entre le modèle de flux 1 et le modèle de flux 2 à faible vitesse. Voir également le paramètre 1-66 Courant min. à faible vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>La commutation entre les modèles de flux 1 et 2 est désactivée.</td></tr>
<tr><td>[1]</td><td>Actif</td><td>La commutation entre les modèles de flux 1 et 2 est activée.</td></tr>
</table>
</div>

#### 40-51 Flux Sensorless Corr. gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,1 à 200,0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler le gain de correction de flux utilisé à basse vitesse.

#### 40-52 Speed PID Anti Windup Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre de flux est actif dans le variateur lorsque les paramètres suivants sont réglés sur l’une des valeurs répertoriées ici :

- Paramètre 1-00 Mode Config.

   - ¢ [0] Boucle ouverte ou

   - ¢ [1] Boucle fermée ou

   - ¢ [4] Torque open loop

- Paramètre 1-01 Principe Contrôle Moteur

   - ¢ [2] Flux ss retour ou

   - ¢ [3] Flux w/motor feedback

<span id="page-654"></span>

- Paramètre 1-10 Construction moteur

   - ¢ [0] Asynchrone ou

   - ¢ [1] PM, SPM non saillant ou

   - ¢ [2] PM, IPM saillant

#### 40-53 Current PID Anti Windup Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 500 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre de flux est actif dans le variateur lorsque les paramètres suivants sont réglés sur l’une des valeurs répertoriées ici :

- Paramètre 1-00 Mode Config.

- ¢ [0] Boucle ouverte ou

   - ¢ [1] Boucle fermée ou

   - ¢ [4] Torque open loop

- Paramètre 1-01 Principe Contrôle Moteur

   - ¢ [2] Flux ss retour ou

   - ¢ [3] Flux w/motor feedback

- Paramètre 1-10 Construction moteur

   - ¢ [0] Asynchrone ou

   - ¢ [1] PM, SPM non saillant ou

   - ¢ [2] PM, IPM saillant

#### 40-55 Modulation Index

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 80 à 106 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre s’applique uniquement aux moteurs IPM et SPM en principe de contrôle VVC+.

Activer ce paramètre en réglant le paramètre 14-03 Surmodulation sur [2] User Defined. Utiliser ce paramètre pour définir l’indice de modulation maximal et ainsi compenser l’application, en particulier si elle fonctionne avec des moteurs de haute puissance sans filtres sinus. L’augmentation de l’indice de modulation maximum augmente la tension du moteur et améliore le rendement et la stabilité. Un réglage trop élevé de l’indice de modulation peut entraîner des ondulations du couple sur l’arbre moteur.

#### 40-56 Rotor Position Estimation Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 10 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-655"></span>

En cas de fonctionnement de l’IPM à vitesse élevée, charge élevée et tension réseau basse, il existe un risque accru de fausses alarmes. Pour réduire ce risque, diminuer la valeur, ce qui augmente ensuite la stabilité du contrôle.

## 6.32.5 40-6* IPv6 Settings

#### 40-60 IPv6 Address Assignment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[3] Désactiver</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la méthode d’attribution de l’adresse IP. Si [0] Manual est sélectionné, l’adresse IP peut être définie au paramètre 40-61 IPv6 Address. Pour arrêter la communication via IPv6, sélectionner [3] Disable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Manuel</td><td></td></tr>
<tr><td>[1]</td><td>Auto configuration</td><td></td></tr>
<tr><td>[2]</td><td>DHCPv6</td><td></td></tr>
<tr><td>[3]*</td><td>Désactiver</td><td></td></tr>
</table>
</div>

#### 40-61 IPv6 Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 3 à 39, tableau [4]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[39]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour configurer l’adresse IP de l’option au format IPv6.

#### 40-62 Prefix Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 128, tableau [4]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Si le paramètre 40-60 IPv6 Address est réglé sur [1] Auto Configuration ou [2] DHCPv6, ce paramètre est en lecture seule.

Utiliser ce paramètre pour configurer le sous-masque de l’option.

#### 40-63 Default Gateway

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 3 à 39</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[39]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0655-17.png){width=720px}

<span id="page-656"></span>

Utiliser ce paramètre pour définir la passerelle par défaut pour IPv6.

#### 40-64 DHCPv6 Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 3 à 39</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[39]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique l’adresse IP du serveur DHCPv6 détecté.

#### 40-65 Lease Expires IPv6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimD</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le temps restant pour l’adresse IP actuellement attribuée par le serveur DHCPv6 au format JJ:HH:MM:SS.

#### 40-66 Name Servers IPv6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 3 à 39, tableau [2]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[39]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique l’adresse IP trouvée sur le serveur DHCPv6.

## 6.32.6 40-8* IoT Settings

#### 40-80 IoT Profile

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactiver</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le profil pour publier les données sur le protocole IoT sélectionné.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactiver</td><td></td></tr>
<tr><td>[1]</td><td>Profile 1</td><td></td></tr>
<tr><td>[2]</td><td>Profile 2</td><td></td></tr>
<tr><td>[3]</td><td>Profile 3</td><td></td></tr>
</table>
</div>

#### 40-81 IoT Connection Info

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 64, tableau [8]</td></tr>
</table>
</div>

![](../_img/p0656-17.png){width=701px}

<span id="page-657"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[64]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche les informations d’état et de configuration du protocole IoT actuel.

## 6.32.7 40-9* Security

#### 40-90 UUID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 36 à 36</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[36]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

L’identificateur unique universel (UUID) identifie cet appareil sur le réseau.

#### 40-92 802.1X Port-Based Network Access Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Désactivé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir le protocole utilisé pour le contrôle d’accès aux ports réseau via 802.1X.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Désactiver</td><td></td></tr>
<tr><td>[1]</td><td>Enable EAP-TLS</td><td></td></tr>
</table>
</div>

#### 40-99 Protocol Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 0xFFFFFFFF, tableau [10]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le mot d’état du protocole pour le variateur en code hexadécimal.
