# 7 Configuration des paramètres

## 7.1 À propos des paramètres de sécurité

Cette section décrit les paramètres de l’option de sécurité.

Utiliser le VLT® Motion Control Tool MCT 10 pour configurer les fonctions de sécurité prises en charge par le VLT® Safety OptionMCB 152.

Les paramètres de sécurité présentent les propriétés suivantes :

- L’option de sécurité enregistre 2 copies séparées des paramètres de sécurité.

- Pendant le démarrage, une somme de contrôle de redondance cyclique (CRC) de tous les paramètres de sécurité est calculée et vérifiée. L’option de sécurité enregistre les paramètres dans la mémoire non volatile. Pour afficher la valeur CRC sur le LCP, ajouter la valeur du paramètre 42-35 Valeur S-CRC à la petite ligne d’affichage du LCP.

Les paramètres de sécurité peuvent être réinitialisés à l’état vierge initial à l’aide du MCT 10.

## 7.2 Listes des paramètres

Tous les paramètres de sécurité, sauf le paramètre 42-90 Redém. option de sécurité, peuvent être uniquement lus depuis le LCP (mais ne peuvent pas être modifiés). Utiliser le module Safe du VLT® Motion Control Tool MCT 10 pour modifier les valeurs des paramètres.

Se reporter au guide de programmation du VLT® AutomationDrive FC 301/FC 302 pour des informations générales sur l’utilisation de l’indice de conversion et des types de données.

### 7.2.1 Groupe de paramètres 42-2* Safe Input

**Tableau 9: 42-2* Safe Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramè-tre</strong></th><th><strong>Options/Plage val-ide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>In-dice de con-ver-sion</strong></th><th><strong>Type de don-nées</strong></th></tr>
<tr><td>42-20 Fonction de sécur-ité</td><td>[0] STO[5] Disable[8] SO Mon</td><td>[5] Dis-able</td><td>Sélectionner la fonction de sécurité que l’option de sécurité active lors-que l’entrée de sécurité est active. [0] STO – L’option de sécurité active le STO. [5] Disable – L’option de sécurité ignore l’entrée de sécurité ac-tuelle. [8] SO Mon – L’option de sécurité surveille toute activité sur l’en-trée de sécurité actuelle, mais n’active pas les fonctions de sécurité. L’op-tion de sécurité transmet les informations vers le PLC et le PLC gère la logique de sécurité. Ce paramètre est un tableau de 2 éléments. L’élé-ment 0 contient les réglages de l’entrée digitale 1 et l’élément 1 contient les réglages de l’entrée digitale 2.</td><td>–</td><td>u_int8</td></tr>
<tr><td>42-21 Type</td><td>[0] NCNC[1] Antiva-lent[2] NC</td><td>[0] NCNC</td><td>Sélectionner le type d’entrée de sécurité.<br>• [0] NCNC : une entrée digitale est active lorsque la tension est de 0 V aux deux voies de l’entrée.<br>• [1] Antivalent : une entrée digitale est active uniquement lorsque la tension est de 0 V dans la voie A et de 24 V dans la voie B.<br>• [2] NC : la fonctionnalité est similaire à NFNF.<br>Pour plus d’informations, voir 3.9.1 Types de capteur autorisés sur les en-trées digitales.</td><td>–</td><td>u_int8</td></tr>
<tr><td>42-22 Du-rée de l’écart</td><td>0–5000 ms</td><td>10 ms</td><td>Saisir le temps maximum en ms autorisé pour les différences entre les voies d’entrée. Ce paramètre permet d’éviter les erreurs causées par des écarts temporaires.</td><td>-3</td><td>u_int16</td></tr>
<tr><td>42-23 Temps de signal stable</td><td>0–5000 ms</td><td>10 ms</td><td>Saisir le temps de signal stable en ms. Le temps de signal stable est la période pendant laquelle le VLT® Safety OptionMCB 152 supprime les modifications temporaires de signal au niveau de ses entrées de sécur-</td><td>-3</td><td>u_int16</td></tr>
</table>
</div>

<span id="page-47"></span>

![](_img/p0047-01.png){width=68px}

### Guide d'installation

### Configuration des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramè-tre</strong></th><th><strong>Options/Plage val-ide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>In-dice de con-ver-sion</strong></th><th><strong>Type de don-nées</strong></th></tr>
<tr><td></td><td></td><td></td><td>ité. Cette fonctionnalité empêche le MCB 152 de réagir aux impulsions d’essai courtes provenant de modules externes ou de capteurs.</td><td></td><td></td></tr>
<tr><td>42-24 Com-porte-ment de redémar-rage</td><td>[0] Man-ual[1] Auto-matic</td><td>[0] Manual</td><td>Sélectionner si l’option de sécurité redémarre automatiquement ou at-tend un reset manuel après l’activation de la fonction de sécurité via une entrée digitale. [0] Manual – Lorsque la fonction de sécurité est activée via une entrée de sécurité, l’option de sécurité nécessite un reset à partir d’une source de reset avant de pouvoir être réactivée. [1] Automatic – Lorsque la fonction de sécurité est activée, l’option de sécurité peut être réactivée lorsque l’état à l’origine du déclenchement de la fonction de sécurité cesse.</td><td>–</td><td>u_int8</td></tr>
</table>
</div>

### 7.2.2 Groupe de paramètres 42-3* General

**Tableau 10: 42-3* General**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage val-ide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>In-dice de con-ver-sion</strong></th><th><strong>Type de don-nées</strong></th></tr>
<tr><td>42-30 Réac-tion à une panne ex-terne</td><td>[0] STO</td><td>[0] STO</td><td>Sélectionner une fonction de sécurité exécutée en cas d’erreur ex-terne.</td><td>–</td><td>u_int8</td></tr>
<tr><td>42-31 Source de reset</td><td>[0] Drive Reset[1] Drive Safe Reset[2] Safe Option DI2_A</td><td>[0] Drive Reset</td><td>Sélectionner la source de déclenchement du reset de l’option de sé-curité.<br>[0] Drive Reset – Les sources de reset sont :<br>• la touche [Reset] du LCP ;<br>• l’entrée digitale du variateur ;<br>• le signal de reset via un bus de terrain.<br>En cas d’alarme active sur le variateur, le premier signal de reset réiniti-alise le variateur, et le deuxième signal réinitialise l’option de sécurité. [1] Drive Safe Reset – Les sources de reset sont :<br>• l’entrée digitale du variateur. Sélectionner l’option [100] Safe Op-tion Reset sur l’une des entrées digitales pour que ce type de source fonctionne.<br>• le signal de reset via un bus de terrain. Pour que le reset du bus de terrain fonctionne, régler le paramètre 8-14 Mot contrôle configura-ble sur [3] Safe Option Reset.<br>Le signal de reset réinitialise uniquement l’option de sécurité. [2] Safe Option DI2_A – La source de reset est l’entrée digitale DI2_A sur l’op-tion de sécurité. Le signal de reset réinitialise uniquement l’option de sécurité.</td><td>–</td><td>u_int8</td></tr>
<tr><td>42-33 Nom de l’ensem-ble de para-mètres</td><td>Chaîne visi-ble, lon-gueur : 8</td><td>SafeSet 1</td><td>Saisir le nom de l’ensemble de paramètres (8 caractères). Utiliser ce paramètre pour identifier les configurations de sécurité.</td><td>–</td><td>Chaîne visible</td></tr>
</table>
</div>

<span id="page-48"></span>

![](_img/p0048-03.png){width=68px}

### 7.2.3 Groupe de paramètres 42-6* Safe Fieldbus

**Tableau 11: 42-6-* Safe Fieldbus**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage val-ide</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th><th><strong>Indice de con-ver-sion</strong></th><th><strong>Type de données</strong></th></tr>
<tr><td>42-60 Sélec-tion Télé-gramme</td><td>[0] None[1] PROFIsafe Std. Tel. 30</td><td>[0] None</td><td>Sélectionner le type de bus de terrain de sécurité et le standard du télégramme pour le VLT® Safety OptionMCB 152.<br>[0] None – La communication du bus de terrain de sécurité est dé-sactivée.<br>[1] PROFIsafe Std. Tel. 30 - La communication PROFIsafe est activée. Le standard du télégramme est PROFIsafe Std. Tel. 30. Pour plus d’in-formations, voir 6.1.1 Configuration du télégramme.<br>Si la communication du bus de terrain est activée et si le signal de reset passe par le bus de terrain, ce paramètre définit également si seule l’option de sécurité est réinitialisée ou si le variateur est aussi réinitialisé.</td><td>–</td><td>u_int8</td></tr>
<tr><td>42-61 Adresse de destina-tion</td><td>1–65535</td><td>1</td><td>Saisir l’adresse de destination du bus de terrain de sécurité dans le réseau de sécurité. Cette adresse doit être unique sur le réseau où PROFIsafe intervient. L’adresse doit correspondre à l’adresse spéci-fiée dans le logiciel PLC.</td><td>–</td><td>u_int16</td></tr>
</table>
</div>

### 7.2.4 Groupe de paramètres 42-8* Status

**Tableau 12: 42-8* Status**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage valide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>In-dice de con-ver-sion</strong></th><th><strong>Type de données</strong></th></tr>
<tr><td>42-80 État op-tion de sécurité</td><td>0 - 0xFFFFFFFF</td><td>0</td><td>Affiche le mot d’état du VLT® Safety OptionMCB 152 sous la forme d’une valeur hexadécimale. Pour plus d’informations, voir 6.2 État sur le bus de terrain.</td><td>0</td><td>u_int32</td></tr>
<tr><td>42-81 État op-tion de sécurité 2</td><td>0 - 0x7FFFFFFF</td><td>0</td><td>Affiche le mot d’état 2 du VLT® Safety OptionMCB 152 sous la forme d’une valeur hexadécimale. Pour plus d’informa-tions, voir 6.2 État sur le bus de terrain.</td><td>0</td><td>u_int32</td></tr>
<tr><td>42-82 Mot de contrôle de sé-curité</td><td>0 - 0xFFFFFFFF</td><td>0</td><td>Affiche le mot de contrôle de sécurité sous la forme d’une valeur hexadécimale.</td><td>–</td><td>u_int32</td></tr>
<tr><td>42-83 Mot d’état de sécur-ité</td><td>0 - 0xFFFFFFFF</td><td>0</td><td>Affiche le mot d’état de sécurité sous la forme d’une valeur hexadécimale.</td><td>–</td><td>u_int32</td></tr>
<tr><td>42-85 Fonc. de sécurité active</td><td>[0] STO[10] None</td><td>[10] None</td><td>Indique la fonction de sécurité actuellement active. Utiliser les paramètres du paramètre 0-20 Affich. ligne 1.1 petit au paramètre 0-22 Affich. ligne 1.3 petit pour afficher la fonction sur le LCP.</td><td>–</td><td>u_int8</td></tr>
<tr><td>42-86 Info op-tion de sécurité</td><td>Messages de l’option de sé-curité, longueur de chaîne 25</td><td>0</td><td>Donne des informations sur l’option de sécurité. Le LCP peut afficher ce paramètre sur la grande ligne d’affichage. Peut être sélectionné au paramètre 0-23 Affich. ligne 2 grand et au paramètre 0-24 Affich. ligne 3 grand.</td><td>0</td><td>Chaîne visible</td></tr>
</table>
</div>

<span id="page-49"></span>

![](_img/p0049-01.png){width=68px}

### Guide d'installation

### Configuration des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage valide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>In-dice de con-ver-sion</strong></th><th><strong>Type de données</strong></th></tr>
<tr><td>42-87 Temps re-stant avant test manuel</td><td>0–8761 h</td><td>8761 h</td><td>Affiche le temps restant en heures avant la réalisation du test annuel.<br>• [0] indique un avertissement PUST.<br>• [1] indique un avertissement de suspension de vitesse (non utilisé pour MCB 152).<br>• [2] indique un test DI1 hors ligne nécessaire.<br>• [3] indique un test DI2 hors ligne nécessaire.</td><td>0</td><td>u_int16</td></tr>
<tr><td>42-88 Version fichier perso. prise en charge</td><td>0,00–99,99</td><td>2,00</td><td>Affiche la version maximum prise en charge du fichier de configuration (CfgFileVers) :<br>• [0] – La version maximum prise en charge par le sys-tème de sécurité (variateur avec l’option de sécurité).<br>• [1] – La version maximum prise en charge par l’option de sécurité.<br>• [2] – La version maximum prise en charge par la carte de commande.</td><td>-2</td><td>u-int16</td></tr>
<tr><td>42-89 Version fichier personn-alisation</td><td>0,00–99,99</td><td>2,00</td><td>Affiche la version du fichier de personnalisation actuelle-ment utilisée.</td><td>-2</td><td>u_int16</td></tr>
</table>
</div>

### 7.2.5 Groupe de paramètres 42-9* Special

**Tableau 13: 42-9* Special**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage valide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>Indice de conver-sion</strong></th><th><strong>Type de données</strong></th></tr>
<tr><td>42-90 Redém. option de sé-curité</td><td>[0] Non[1] Oui</td><td>[0] Non</td><td>Sélectionner [1] Oui pour redémarrer le VLT® Safety Op-tionMCB 152 sans mettre le variateur hors/sous tension. Lorsque le bus de terrain de sécurité est activé, l’option de communication est également redémarrée.</td><td>–</td><td>u_int8</td></tr>
</table>
</div>

### 7.2.6 Groupe de paramètres 600- PROFIsafe

## R E M A R Q U E

Le groupe de paramètres 600-** PROFIsafe est visible uniquement dans le VLT® Motion Control Tool MCT 10.

**Tableau 14: 600-** PROFIsafe**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage valide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type de données</strong></th></tr>
<tr><td>600-44 Fault Mes-sage Counter</td><td>0–65535</td><td>0</td><td>Indique le nombre de messages d’erreur af-fichés depuis le dernier reset.</td><td>–</td><td>u_int16</td></tr>
</table>
</div>

<span id="page-50"></span>

![](_img/p0050-01.png){width=68px}

### Guide d'installation

### Configuration des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage valide</strong></th><th><strong>Valeur par dé-faut</strong></th><th><strong>Description</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type de données</strong></th></tr>
<tr><td>600-52 Fault Situa-tion Counter</td><td>0–1000</td><td>0</td><td>Indique le nombre de situations d’erreur affi-chées depuis le dernier reset.</td><td>–</td><td>u_int16</td></tr>
</table>
</div>

### 7.2.7 Groupe de paramètres 0-6* Mot de passe

**Tableau 15: 0-6* Mot de passe**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Options/Plage valide</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>Description</strong></th><th><strong>Indice de conver-sion</strong></th><th><strong>Type de données</strong></th></tr>
<tr><td>0-68 Safety Parameters Password</td><td>0–9999</td><td>300</td><td>Saisir le mot de passe qui protège les paramètres de sécurité.</td><td>–</td><td>u_int16</td></tr>
<tr><td>0-69 Password Protection of Safety Parameters</td><td>[0] Désactivé[1] Activé</td><td>[0] Désactivé</td><td>Activer le mot de passe qui protège les paramètres de sécurité.</td><td>–</td><td>u_int8</td></tr>
</table>
</div>

<span id="page-51"></span>

![](_img/p0051-03.png){width=68px}
