# 4.2 Groupe de paramètres 0- Operation/Display

## 4.2.1 Présentation du groupe de paramètres 0- Operation/Display

Paramètres liés aux fonctions de base du variateur, à la fonction des touches du LCP et à la configuration de l’affichage du LCP.

## 4.2.2 0-0* Basic Settings

Groupe de paramètres de définition des réglages de base du variateur.

#### 0-01 Language

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] English</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la langue à utiliser pour l’affichage.

**REMARQUE**

Il est recommandé de sélectionner [0] English pour les régions sauf la Chine.

**REMARQUE**

Seul le LCP 32 prend en charge [10] Chinese.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>English</td></tr>
<tr><td>[1]</td><td>Deutsch</td></tr>
<tr><td>[2]</td><td>Francais</td></tr>
<tr><td>[3]</td><td>Dansk</td></tr>
<tr><td>[4]</td><td>Espanol</td></tr>
<tr><td>[5]</td><td>Italiano</td></tr>
<tr><td>[10]</td><td>Chinese</td></tr>
</table>
</div>

<span id="page-37"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[28]</td><td>Portuguese</td></tr>
<tr><td>[41]</td><td>Turkish</td></tr>
<tr><td>[255]</td><td>Numeric prg.</td></tr>
</table>
</div>

![](../_img/p0037-02.png){width=364px}

#### 0-03 Regional Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] International</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Afin de répondre aux besoins de plusieurs réglages par défaut dans différentes régions du monde, le paramètre 0-03 Regional Settings est mis en œuvre dans le variateur. Le choix fait influence le réglage par défaut de la fréquence nominale du moteur.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|International|Régler la valeur par défaut d<br>sur 50 Hz.|uparamètre 1-23 Motor Frequency|
|[1]|North America|Régler la valeur par défaut d<br>sur 60 Hz.|uparamètre 1-23 Motor Frequency|
|**0-04 Operating State at Power-up**||||
|**Valeur par défaut :**|[0] Resume|**Type de paramètre :**|Option|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner le mode d’exploitation après la reconnexion du variateur à la tension réseau après une mise hors tension en mode Hand (local).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Resume</td><td>Reprend le fonctionnement du variateur avec la même référence locale et la même condition de démarrage/arrêt (appliquées par les touches [Hand On]/[Off] du LCP ou un démarrage local via une entrée digitale) qu’avant la mise hors tension.</td></tr>
<tr><td>[1]</td><td>Forced stop, ref=old</td><td>Utilise la référence sauvegardée [1] pour arrêter le variateur, tout en mémorisant la référence de vitesse locale avant la mise hors tension. Une fois la tension réseau reconnectée et après réception d’une commande de démarrage (en appuyant sur la touche [Hand On] ou à l’aide d’une commande de démarrage locale via une entrée digitale), le variateur redémarre et fonctionne à la référence de vitesse conservée en mémoire.</td></tr>
<tr><td><strong>0-06 GridType</strong></td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong> Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong> –</td></tr>
</table>
</div>

<span id="page-38"></span>

**Type de données :** Uint8

**Changement pendant l’exploitation :**

Faux

Sélectionner le type de réseau de la tension d’alimentation/fréquence.

**REMARQUE**

Tous les choix ne sont pas disponibles dans toutes les tailles.

Le réseau IT est une alimentation réseau ne comprenant aucun raccordement à la terre.

Delta est une alimentation réseau où le secondaire du transformateur est raccordé en triangle et où une phase est raccordée à la terre.

**REMARQUE**

Les options avec _réseau IT_ et _Delta_ ne sont pas disponibles pour les variantes du variateur en conformité avec CEI/UL61800-5-1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>200-240V/50Hz/IT-grid</td></tr>
<tr><td>[1]*</td><td>200-240V/50Hz/Delta</td></tr>
<tr><td>[2]</td><td>200-240V/50Hz</td></tr>
<tr><td>[10]</td><td>380-440V/50Hz/IT-grid</td></tr>
<tr><td>[11]</td><td>380-440V/50Hz/Delta</td></tr>
<tr><td>[12]</td><td>380-440V/50Hz</td></tr>
<tr><td>[20]</td><td>440-480V/50Hz/IT-grid</td></tr>
<tr><td>[21]</td><td>440-480V/50Hz/Delta</td></tr>
<tr><td>[22]</td><td>440-480V/50Hz</td></tr>
<tr><td>[30]</td><td>525-600V/50Hz/IT-grid</td></tr>
<tr><td>[31]</td><td>525-600V/50Hz/Delta</td></tr>
<tr><td>[32]</td><td>525-600V/50Hz</td></tr>
<tr><td>[100]</td><td>200-240V/60Hz/IT-grid</td></tr>
<tr><td>[101]</td><td>200-240V/60Hz/Delta</td></tr>
<tr><td>[102]</td><td>200-240V/60Hz</td></tr>
<tr><td>[110]</td><td>380-440V/60Hz/IT-grid</td></tr>
<tr><td>[111]</td><td>380-440V/60Hz/Delta</td></tr>
<tr><td>[112]</td><td>380-440V/60Hz</td></tr>
<tr><td>[120]</td><td>440-480V/60Hz/IT-grid</td></tr>
<tr><td>[121]</td><td>440-480V/60Hz/Delta</td></tr>
<tr><td>[122]</td><td>440-480V/60Hz</td></tr>
<tr><td>[130]</td><td>525-600V/60Hz/IT-grid</td></tr>
<tr><td>[131]</td><td>525-600V/60Hz/Delta</td></tr>
<tr><td>[132]</td><td>525-600V/60Hz</td></tr>
</table>
</div>

<span id="page-39"></span>

#### 0-07 Auto DC Braking

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] On</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Fonction de protection contre les surtensions en roue libre dans l’environnement de réseau IT. Ce paramètre est actif uniquement lorsque [1] On est sélectionné dans ce paramètre et que les options de réseau IT sont sélectionnées au paramètre 0-06 GridType.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Cette fonction n’est pas active.</td></tr>
<tr><td>[1]*</td><td>On</td><td>Cette fonction est active.</td></tr>
</table>
</div>

## 4.2.3 0-1* Set-up Operations

Un ensemble complet de tous les paramètres qui commandent le variateur est appelé un process. Un ensemble fixe de réglages d’usine peut être copié dans un ou plusieurs process.

Le fait d’avoir plusieurs process dans le variateur présente des avantages tels que :

- Faire fonctionner le moteur sur un process (process actif) tout en mettant à jour les paramètres d’un autre process (process modifié).

- Raccorder les deux moteurs (un à la fois) au variateur. Les données des deux moteurs peuvent être saisies dans les deux process.

- Modifier rapidement les réglages du variateur et/ou du moteur alors que le moteur est en marche. Par exemple, temps de rampe ou références prédéfinies via le bus ou les entrées digitales.

Le process actif peut être réglé sur Multi process lorsque le process actif est sélectionné via une entrée sur une borne d’entrée digitale et/ ou via le mot de contrôle du bus.

Pour copier un process vers un autre, utiliser le paramètre 0-51 Set-up Copy. Pour éviter tout conflit de réglages du même paramètre dans des process différents, lier les process à l’aide du paramètre 0-12 Link Setups. Arrêter le variateur avant de passer d’un process à l’autre lorsque les paramètres portant la marque _not changeable during operation_ ont des valeurs différentes.

#### 0-10 Active Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Set-up 1</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le process pour contrôler les fonctions du variateur. Utiliser [9] Multi Setup pour la sélection à distance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Set-up 1</td><td>Le process 1 est actif.</td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td>Le process 2 est actif.</td></tr>
<tr><td>[9]</td><td>Multi Setup</td><td>Utilisé pour les sélections à distance des process via des entrées digitales et le port de communication série. Ce process utilise les réglages du paramètre 0-12 Link Setups.</td></tr>
</table>
</div>

#### 0-11 Programming Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[9] Active Set-up</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-40"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le process à modifier. Indique que le process est programmé par le LCP lorsque le LCP y accède. Indique que le process est programmé par RS485 lorsque RS485 y accède, et ainsi de suite pour d’autres canaux tels que le bus de terrain ou USB.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>Set-up 1</td><td>Modifier le process 1.</td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td>Modifier le process 2.</td></tr>
<tr><td>[9]*</td><td>Active Set-up</td><td>Modifier les paramètres du process sélectionné via les E/S digitales.</td></tr>
</table>
</div>

#### 0-12 Link Setups

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[20] Linked</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Si les process ne sont pas liés, il est impossible de passer de l’un à l’autre lorsque le moteur est en marche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Not linked</td><td>Lorsqu’un process différent est sélectionné pour le fonctionnement, le changement de process ne se produit que lorsque le moteur est en roue libre.</td></tr>
<tr><td>[20]*</td><td>Linked</td><td>Copie les paramètres not changeable during operation d’un process à l’autre. Il est possible de passer de l’un à l’autre lorsque le moteur est en marche.</td></tr>
</table>
</div>

## 4.2.4 0-3* LCP Custom Readout

Par. de config. des val. de lecture personnalisée et de réglages perso. des textes affichés. Il est possible de personnaliser les éléments d’affichage à des fins diverses.

#### Custom readout

La valeur calculée à afficher repose sur les réglages du paramètre 0-30 Custom Readout Unit, du paramètre 0-31 Custom Readout Min Value (linéaire uniquement), du paramètre 0-32 Custom Readout Max Value, du paramètre 4-14 Motor Speed High Limit [Hz], et de la vitesse réelle.

<span id="page-41"></span>

![](../_img/p0041-01.png){width=684px}

**Illustration 6: Custom Readout**

La relation dépend du type d’unité sélectionné au paramètre 0-30 Custom Readout Unit :

**Tableau 9: Relation de vitesse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’unité</strong></th><th><strong>Relation de vitesse</strong></th></tr>
<tr><td>Sans dimension</td><td rowspan="7">Linear</td></tr>
<tr><td>Vitesse</td></tr>
<tr><td>Débit, volume</td></tr>
<tr><td>Débit, masse</td></tr>
<tr><td>Vitesse</td></tr>
<tr><td>Longueur</td></tr>
<tr><td>Température</td></tr>
<tr><td>Pression</td><td>Quadratique</td></tr>
<tr><td>Puissance</td><td>Cubique</td></tr>
</table>
</div>

#### 0-30 Custom Readout Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] %</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0041-08.png){width=366px}

Régler l’unité à utiliser pour Custom Readout Value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>None</td></tr>
<tr><td>[1]*</td><td>%</td></tr>
<tr><td>[5]</td><td>PPM</td></tr>
<tr><td>[10]</td><td>l/Min</td></tr>
<tr><td>[11]</td><td>RPM</td></tr>
<tr><td>[12]</td><td>Pulse/s</td></tr>
</table>
</div>

<span id="page-42"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[20]</td><td>l/s</td></tr>
<tr><td>[21]</td><td>l/min</td></tr>
<tr><td>[22]</td><td>l/h</td></tr>
<tr><td>[23]</td><td>m3/s</td></tr>
<tr><td>[24]</td><td>m3/min</td></tr>
<tr><td>[25]</td><td>m3/h</td></tr>
<tr><td>[30]</td><td>kg/s</td></tr>
<tr><td>[31]</td><td>kg/min</td></tr>
<tr><td>[32]</td><td>kg/h</td></tr>
<tr><td>[33]</td><td>t/min</td></tr>
<tr><td>[34]</td><td>t/h</td></tr>
<tr><td>[40]</td><td>m/s</td></tr>
<tr><td>[41]</td><td>m/min</td></tr>
<tr><td>[45]</td><td>m</td></tr>
<tr><td>[60]</td><td>Degree Celsius</td></tr>
<tr><td>[70]</td><td>mbar</td></tr>
<tr><td>[71]</td><td>bar</td></tr>
<tr><td>[72]</td><td>Pa</td></tr>
<tr><td>[73]</td><td>kPa</td></tr>
<tr><td>[74]</td><td>m Wg</td></tr>
<tr><td>[80]</td><td>kW</td></tr>
<tr><td>[120]</td><td>GPM</td></tr>
<tr><td>[121]</td><td>gal/s</td></tr>
<tr><td>[122]</td><td>gal/min</td></tr>
<tr><td>[123]</td><td>gal/h</td></tr>
<tr><td>[124]</td><td>CFM</td></tr>
<tr><td>[127]</td><td>ft3/h</td></tr>
<tr><td>[140]</td><td>ft/s</td></tr>
<tr><td>[141]</td><td>ft/min</td></tr>
<tr><td>[160]</td><td>Degree Fahr</td></tr>
<tr><td>[170]</td><td>psi</td></tr>
<tr><td>[171]</td><td>lb/in2</td></tr>
<tr><td>[172]</td><td>in WG</td></tr>
<tr><td>[173]</td><td>ft WG</td></tr>
<tr><td>[180]</td><td>hp</td></tr>
</table>
</div>

<span id="page-43"></span>

#### 0-31 Custom Readout Min Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 CustomReadoutUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–999999.99 CustomReadoutUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la valeur minimale de l’affichage défini par l’utilisateur (à vitesse nulle). Il est possible de sélectionner une valeur différente de 0 uniquement lors de la sélection d’une unité linéaire au paramètre 0-30 Custom Readout Unit. Pour les unités quadratique et cubique, la valeur minimale est 0.

#### 0-32 Custom Readout Max Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–999999.99 CustomReadoutUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit la valeur maximale à afficher lorsque la vitesse du moteur a atteint la valeur réglée pour le paramètre 4-14 Motor Speed High Limit [Hz].

#### 0-37 Display Text 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–21)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour écrire une chaîne de texte individuelle pouvant être lue via la communication série. L’identifiant du dispositif peut être inclus. Uniquement utilisé en cas de fonctionnement avec BACnet.

#### 0-38 Display Text 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–26)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour écrire une chaîne de texte individuelle pouvant être lue via la communication série. Uniquement utilisé en cas de fonctionnement avec BACnet.

#### 0-39 Display Text 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–26)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour écrire une chaîne de texte individuelle pouvant être lue via la communication série. Uniquement utilisé en cas de fonctionnement avec BACnet.

<span id="page-44"></span>

## 4.2.5 0-4* LCP Keypad

Activer, désactiver et protéger par mot de passe les touches individuelles sur le LCP.

#### 0-40 [Hand on] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Enabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Sélectionner [0] Disabled afin d’éviter tout démarrage imprévu du variateur en mode Hand on.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>[Hand On] est activé.</td></tr>
</table>
</div>

#### 0-42 [Auto on] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Enabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Pour éviter tout démarrage imprévu du variateur, sélectionner [0] Disabled.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>[Auto On] est activé.</td></tr>
</table>
</div>

#### 0-44 [Off/Reset] Key on LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Enabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Désactiver la touche [Off/Reset].</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>Activer les fonctions Off et Reset.</td></tr>
<tr><td>[7]</td><td>Enable Reset Only</td><td>Activer le mode de reset et désactiver la fonction d’arrêt pour éviter tout arrêt imprévu du variateur.</td></tr>
</table>
</div>

## 4.2.6 0-5* Copy/Save

Copier les réglages des paramètres entre les process et vers/depuis le LCP.

#### 0-50 LCP Copy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No copy</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-45"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No copy</td><td>Aucune action.</td></tr>
<tr><td>[1]</td><td>All to LCP</td><td>Copier tous les paramètres de tous les process de la mémoire du variateur vers celle du LCP. À des fins de maintenance, copier tous les paramètres vers le LCP après la mise en service.</td></tr>
<tr><td>[2]</td><td>All from LCP</td><td>Copier tous les paramètres de tous les process de la mémoire du LCP vers celle du variateur.</td></tr>
<tr><td>[3]</td><td>Size indep. from LCP</td><td>Copier uniquement les paramètres qui sont indépendants de la taille du moteur. La dernière sélection peut servir à programmer plusieurs variateurs avec la même fonction sans altérer les données du moteur qui sont déjà définies.</td></tr>
<tr><td>[10]</td><td>Delete LCP copy data</td><td>Effacer les paramètres copiés dans le LCP. Cette fonction nécessite une version de LCP supérieure ou égale à V11.00.</td></tr>
</table>
</div>

#### 0-51 Set-up Copy

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No copy</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No copy</td><td>Aucune action.</td></tr>
<tr><td>[1]</td><td>Copy from setup 1</td><td>Copier du process 1 vers le process 2.</td></tr>
<tr><td>[2]</td><td>Copy from setup 2</td><td>Copier du process 2 vers le process 1.</td></tr>
<tr><td>[9]</td><td>Copy from factory setup</td><td>Copier le réglage d’usine dans le process de programmation (sélectionné au paramètre 0-11 Programming Set-up).</td></tr>
</table>
</div>

## 4.2.7 0-6* Password

Ce groupe de paramètres définit le mot de passe d’accès aux menus.

#### 0-60 Main Menu Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–999)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Définir le mot de passe pour accéder au Main Menu via la touche [ _Main Menu_ ]. Le réglage de la valeur sur 0 désactive la fonction du mot de passe. Ce paramètre se masque une fois un mot de passe défini.

#### 0-61 Access to Main Menu w/o Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Full access</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-46"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Full access</td><td>Désactiver le mot de passe défini au paramètre 0-60 Main Menu Password.</td></tr>
<tr><td>[1]</td><td>LCP: Read only</td><td>Empêcher toute modification non autorisée des paramètres du Main Menu.</td></tr>
<tr><td>[2]</td><td>LCP: No access</td><td>Éviter les consultations et modifications non autorisées des paramètres du Main Menu.</td></tr>
<tr><td>[3]</td><td>Bus: Read only</td><td>Fournir un accès en lecture seule aux paramètres via un bus de terrain.</td></tr>
<tr><td>[5]</td><td>All: Read only</td><td>Éviter les modifications non autorisées des paramètres du Main Menu et fournir un accès en lecture seule aux paramètres via un bus de terrain.</td></tr>
</table>
</div>
