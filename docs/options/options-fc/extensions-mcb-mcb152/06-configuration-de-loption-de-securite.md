# 6 Configuration de l’option de sécurité

## 6.1 Configuration PROFIsafe

### 6.1.1 Configuration du télégramme

Au paramètre 42-60 Sélection Télégramme, sélectionner le type de bus de terrain de sécurité et la norme de télégramme que l’option de sécurité utilise pour communiquer avec l’API de sécurité. Le VLT® Safety OptionMCB 152 prend en charge le télégramme de norme PROFIsafe 30. Si le paramètre est réglé sur [0] None, le bus de terrain de sécurité est désactivé. Dans un programme PLC, traiter les fonctions de sécurité avec des bits et non des octets.

L’octet 0 est PROFIdrive spécifique à PROFIsafe et l’octet 1 est spécifique au fournisseur.

Mot de contrôle PROFIsafe (CTW)

**Tableau 5: Mot de contrôle PROFIsafe (CTW)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bit<sup>(1)</sup></strong></th><th><strong>Nom</strong></th></tr>
<tr><td>0</td><td>0</td><td>STO</td></tr>
<tr><td>0</td><td>1–6</td><td>Non pris en charge</td></tr>
<tr><td>0</td><td>7</td><td>INTERNAL_EVENT_ACK</td></tr>
<tr><td>1</td><td>0–7</td><td>Non pris en charge</td></tr>
</table>
</div>

> **1** Les bits non pris en charge sont réglés sur 0.

Bit 0, STO Bit 00 = 0, Safe Torque Off (inactive). Bit 00 = 1, Pas de Safe Torque Off.

Bit 7, INTERNAL_EVENT_ACK

Lorsque ce bit modifie sa valeur de 1 à 0, l’option de sécurité acquitte le tampon des défauts de sécurité. Les défauts dans le tampon des défauts de sécurité sont basculés vers la dernière situation de défaut acquittée. Les défauts toujours présents ou ne pouvant pas être acquittés réapparaissent dans la situation de défaut réel. Pour plus d’informations, consulter la description du profil PROFIdrive su[r www.profibus.com.](http://www.profibus.com)

Mot d’état PROFIsafe (STW)

**Tableau 6: Mot d’état PROFIsafe (STW)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bit<sup>(1)</sup></strong></th><th><strong>Nom</strong></th></tr>
<tr><td>0</td><td>0</td><td>POWER_REMOVED</td></tr>
<tr><td>0</td><td>1–6</td><td>Non pris en charge</td></tr>
<tr><td>0</td><td>7</td><td>INTERNAL_EVENT</td></tr>
<tr><td>1</td><td>0</td><td>État de l’entrée digitale 1</td></tr>
<tr><td>1</td><td>1</td><td>État de l’entrée digitale 2</td></tr>
<tr><td>1</td><td>2–7</td><td>Non pris en charge</td></tr>
</table>
</div>

> **1** Les bits non pris en charge sont réglés sur 0.

Octet 0, Bit 0 : POWER_REMOVED Bit 00 = 0 : Safe Torque Off inactive. Bit 00 = 1 : Safe Torque Off active. Octet 0, Bit 7 : INTERNAL_EVENT Bit 07 = 0 : aucun défaut de sécurité. Bit 07 = 1 : présence d’un défaut de sécurité. Octet 1, Bit 0 : état de l’entrée digitale 1 Bit 00 = 0 : l’entrée digitale est active. Bit 00 = 1 : l’entrée digitale est inactive.

<span id="page-37"></span>

![](_img/p0037-03.png){width=68px}

Octet 1, Bit 1 : état de l’entrée digitale 2 Bit 01 = 0 : l’entrée digitale est active.

Bit 01 = 1 : l’entrée digitale est inactive.

Pour afficher les valeurs hexadécimales du mot d’état PROFIsafe et du mot de contrôle PROFIsafe sur le LCP, utiliser le paramètre 42-83 Mot d’état de sécurité et le paramètre 42-82 Mot de contrôle de sécurité. Les valeurs hexadécimales sont utilisées à des fins de débogage ou pour transférer les informations de contrôle sécurisées vers un environnement de contrôle non sécurisé.

Adresse du bus de terrain de sécurité

Définir l’adresse du bus de terrain de sécurité au paramètre 42-61 Adresse de destination. Pour PROFIsafe, les valeurs valides sont comprises entre 1 et 65535. Cette adresse doit être unique sur le réseau où PROFIsafe intervient. L’adresse doit correspondre à l’adresse spécifiée dans la configuration du PLC.

### 6.1.2 Configuration des fonctions de sécurité

Utiliser le module Safe du VLT® Motion Control Tool MCT 10 pour configurer les fonctions de sécurité et activer la communication PROFIsafe. Pour plus d’informations, voir 5.4 Mise en service en mode En ligne.

## R E M A R Q U E

Toujours réaliser l’essai de mise en service requis. Le rapport d’essai de mise en service est généré automatiquement via le module Safe dans MCT 10 après l’écriture des paramètres dans l’option de sécurité.

### 6.1.3 Protection par mot de passe

Utiliser un mot de passe pour protéger la configuration système. Un mot de passe doit être saisi uniquement lors de la modification des paramètres de l’option de sécurité (écriture sur l’option).

Le mot de passe par défaut est 12345678.

Il est conseillé de modifier le mot de passe par défaut de l’option de sécurité avant de télécharger les valeurs de paramètre d’une option de sécurité avec les réglages d’usine. Seules les personnes connaissant le mot de passe peuvent modifier les valeurs de paramètre de l’option de sécurité.

## R E M A R Q U E

Toute mauvaise utilisation du mot de passe peut entraîner des problèmes de sécurité graves.

## R E M A R Q U E

Aucun mot de passe n’est nécessaire pour accéder aux paramètres de mise en service de l’option de sécurité. Le mot de passe est requis lorsque les paramètres doivent être téléchargés sur l’option via Write to Drive.

Sensible à la casse, le mot de passe doit comporter 8 caractères. Les caractères alphanumériques et les symboles peuvent être utilisés.

L’option de sécurité vérifie le mot de passe saisi. Utiliser l’élément de menu Change Password pour modifier le mot de passe de l’option de sécurité. Modifier le mot de passe de l’option de sécurité s’il est indiqué qu’une manipulation a été réalisée.

#### 6.1.3.1 Réinitialisation du mot de passe

## R E M A R Q U E

La réinitialisation du mot de passe ramène tous les paramètres de l’option aux préréglages usine.

#### Procédure

**1.** Dans le menu Administration, sélectionner Reset.

**2.** Cocher Yes, I want to reset Safe Option configuration in the drive.

**3.** Saisir le mot de passe par défaut (12345678).

**4.** Cliquer sur Reset.

**5.** Dans l’invite qui s’affiche, cliquer sur Yes.

**6.** Modifier le mot de passe de l’option de sécurité.

<span id="page-38"></span>

![](_img/p0038-03.png){width=68px}

## 6.2 État sur le bus de terrain

L’état de l’option de sécurité peut être récupéré comme une partie du mot d’état. Son comportement change en fonction du profil de mot de contrôle sélectionné.

Au paramètre 8-13 Mot état configurable, sélectionner [91] Safe Opt. Reset. req et [90] Safe Function active pour arriver à ce qui suit :

- Indiquer qu’un reset de l’option de sécurité est nécessaire. Ces signaux sont aussi disponibles comme sorties digitales.

- Indiquer qu’une fonction de sécurité est active.

### 6.2.1 Reset de l’option de sécurité via le mot de contrôle

Pour réinitialiser l’option de sécurité à l’aide du mot de contrôle, sélectionner [3] Safe Option Reset au paramètre 8-14 Mot contrôle configurable. Cette option est uniquement disponible dans les bits 12-15 du paramètre 8-14 Mot contrôle configurable.

### 6.2.2 État de l’option de sécurité

Le paramètre 42-80 État option de sécurité indique l’état actuel (fonction de sécurité active, toute demande et numéro d’erreur) de l’option de sécurité. Il est accessible en lecture seule depuis toute interface et configurable comme données de traitement de lecture pour un bus de terrain spécifique.

## R E M A R Q U E

Le paramètre 42-80 État option de sécurité affiche uniquement la fonction de sécurité active.

**Tableau 7: Bits d’état de l’état de l’option de sécurité**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Normal_up</td></tr>
<tr><td>1</td><td>PUST</td></tr>
<tr><td>2</td><td>STO actif</td></tr>
<tr><td>3–6</td><td>Non applicable</td></tr>
<tr><td>7</td><td>Réservé aux fonctions de sécurité ultérieures</td></tr>
<tr><td>8</td><td>État de la sortie de sécurité</td></tr>
<tr><td>9</td><td>À usage interne uniquement. L’option de sécurité utilise ce bit pour réinitialiser tous les paramètres de sécurité aux valeurs par défaut.</td></tr>
<tr><td>10</td><td>Demande d’acquittement du bus de terrain de sécurité</td></tr>
<tr><td>11</td><td>Panne_int</td></tr>
<tr><td>12</td><td>Reset requis</td></tr>
<tr><td>13</td><td>État de sécurité intégrée en attente</td></tr>
<tr><td>14</td><td>Panne_ext</td></tr>
<tr><td>15</td><td>Fonction de sécurité en attente</td></tr>
<tr><td>16</td><td>Reset général</td></tr>
<tr><td>17</td><td>Personnalisation_confirmée</td></tr>
<tr><td>18</td><td>Personnalisation_annulée</td></tr>
<tr><td>19</td><td>Personnalisation_demandée</td></tr>
<tr><td>20</td><td>Non applicable</td></tr>
<tr><td>21</td><td>Avertissement PUST</td></tr>
</table>
</div>

<span id="page-39"></span>

![](_img/p0039-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>22</td><td>Avertissement_DI_1_hors_ligne</td></tr>
<tr><td>23</td><td>Avertissement_DI_2_hors_ligne</td></tr>
<tr><td>24</td><td>Code d’erreur</td></tr>
<tr><td>25</td><td>Code d’erreur</td></tr>
<tr><td>26</td><td>Code d’erreur</td></tr>
<tr><td>27</td><td>Code d’erreur</td></tr>
<tr><td>28</td><td>Code d’erreur</td></tr>
<tr><td>29</td><td>Code d’erreur</td></tr>
<tr><td>30</td><td>Code d’erreur</td></tr>
<tr><td>31</td><td>Code d’erreur</td></tr>
</table>
</div>

- Bit 00 : fonction de sécurité inactive/active • Bit 00 = 1 : fonction de sécurité, la réaction de sécurité intégrée est active ou en attente, ou l’avertissement est actif.

- Bit 00 = 1 : fonctionnement normal.

- Bit 01 : autotest de mise sous tension

- Bit 01 = 1 : l’option de sécurité est sur l’état PUST.

- Bit 02 : Safe Torque Off • Bit 02 = 0 : Safe Torque Off inactive.

- Bit 02 = 1 : Safe Torque Off active.

Bit 07

Réservé aux fonctions de sécurité ultérieures.

- Bit 08 • Bit 08 = 0 : sortie de sécurité à 24 V.

- Bit 08 = 1 : sortie de sécurité à 0 V.

- Bit 10 • Bit 10 = 0 : aucun acquittement demandé par l’opérateur.

- Bit 10 = 1 : acquittement demandé par l’opérateur de l’API de sécurité.

- Bit 11 : erreur interne

- Bit 11 = 0 : aucune erreur interne active.

- Bit 11 = 1 : erreur interne active.

- Bit 12 : reset

- Bit 12 = 0 : aucun reset de l’option de sécurité n’est nécessaire.

- Bit 12 = 1 : un reset de l’option de sécurité est nécessaire.

- Bit 13 : état de sécurité intégrée en attente

- Bit 13 = 0 : aucun état de sécurité intégrée en attente.

- Bit 13 = 1 : l’option de sécurité est dans cet état à chaque mise sous tension.

- Bit 14 : erreur externe

- Bit 14 = 0 : aucune erreur externe active.

- Bit 14 = 1 : erreur externe active.

<span id="page-40"></span>

![](_img/p0040-03.png){width=68px}

- Bit 15 : fonction de sécurité en attente

- Bit 15 = 0 : aucune fonction de sécurité en attente.

- Bit 15 = 1 : fonction de sécurité en attente.

- Bit 16 : reset général

- Bit 16 = 0 : aucun changement d’état.

- Bit 16 = 1 : reset général effectué.

- Bit 17 : personnalisation confirmée

- Bit 17 = 0 : aucun changement d’état.

- Bit 17 = 1 : personnalisation confirmée.

- Bit 18 : personnalisation annulée

- Bit 18 = 0 : aucun changement d’état.

- Bit 18 = 1 : personnalisation annulée.

- Bit 19 : personnalisation demandée

- Bit 19 = 0 : aucun changement d’état.

- Bit 19 = 1 : personnalisation demandée.

- Bit 20 : suspension de surveillance de la vitesse

- Bit 20 = 0 : aucun changement d’état.

- Bit 20 = 1 : suspension de surveillance de la vitesse – voir le code d’erreur.

- Bit 21 : avertissement d’autotest de mise sous tension

- Bit 21 = 0 : aucun changement d’état.

- Bit 21 = 1 : émission d’un avertissement d’autotest de mise sous tension.

- Bit 22 : avertissement de test hors ligne de l’entrée digitale 1

- Bit 22 = 0 : aucun changement d’état.

- Bit 22 = 1 : avertissement de test hors ligne de l’entrée digitale 1.

- Bit 23 : avertissement de test hors ligne de l’entrée digitale 2

- Bit 23 = 0 : aucun changement d’état.

- Bit 23 = 1 : avertissement de test hors ligne de l’entrée digitale 2.

Bits 24 à 31

Ces bits indiquent les raisons des erreurs internes ou externes. Pour plus d’informations, consulter les codes d’erreur.

Le paramètre 42-81 État option de sécurité 2 indique quelle entrée digitale de l’option de sécurité est activée, en attente ou à l’état vierge initial.

**Tableau 8: Bits d’état de l’état de l’option de sécurité 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>État</strong></th></tr>
<tr><td>0</td><td rowspan="3">État de sécurité de DI 1</td><td>00 - inactif</td></tr>
<tr><td rowspan="2">1</td><td>01 - actif</td></tr>
<tr><td>10 - en attente</td></tr>
<tr><td>2</td><td rowspan="3">État de sécurité de DI 1</td><td>00 - inactif</td></tr>
<tr><td rowspan="2">3</td><td>01 - actif</td></tr>
<tr><td>10 - en attente</td></tr>
<tr><td>4</td><td>État vierge initial</td><td>0 (inactif)/1 (actif)</td></tr>
<tr><td>5</td><td rowspan="2">Support de bus de terrain de sécurité</td><td rowspan="2">000 - Pas de bus de terrain de sécurité pris en charge<br>001 - PROFIsafe pris en charge</td></tr>
<tr><td>6</td></tr>
</table>
</div>

<span id="page-41"></span>

![](_img/p0041-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>État</strong></th></tr>
<tr><td>7</td><td></td><td></td></tr>
<tr><td>8</td><td>État de la fonction de sécurité sur le bus de terrain</td><td>0 - Désactivé<br>1 - Activé</td></tr>
<tr><td>9–31</td><td>Inutilisée</td><td>–</td></tr>
</table>
</div>

## 6.3 Mode de reset

Lorsque la fonction de sécurité est activée, réinitialiser l’option de sécurité. Selon la configuration, les sources suivantes peuvent réinitialiser l’option de sécurité :

- la touche [Reset] du LCP ou l’entrée digitale du variateur ;

- l’entrée digitale sur l’option de sécurité (DI2_A) ;

- le signal de reset via le bus de terrain de sécurité ;

- le mode de reset automatique.

Le paramètre 42-24 Comportement de redémarrage détermine si l’option de sécurité redémarre automatiquement ou si elle attend un reset manuel après activation de la fonction de sécurité :

- Comportement de reset manuel – Lorsque la fonction de sécurité est activée, l’option de sécurité nécessite un reset à partir d’une source de reset avant de pouvoir être réactivée.

- Comportement de reset automatique – Lorsque la fonction de sécurité est activée, l’option de sécurité peut être réactivée lorsque l’état à l’origine du déclenchement de la fonction de sécurité cesse. Ce comportement est valide uniquement pour l’entrée digitale dans laquelle ce comportement de reset est défini. Par exemple, en cas d’erreur externe, un reset manuel de la source de reset est nécessaire quel que soit le réglage du paramètre 42-24 Comportement de redémarrage.

Pour plus d’informations, lire la description du paramètre 42-31 Source de reset et de ses options au CHAPITRE 7.1 LISTE DES PARAMÈTRES.

### 6.3.1 Entrée de reset (DI2)

Si le reset manuel est sélectionné, relier la borne d’entrée de reset manuel DI2A à une tension 24 V CC en utilisant un interrupteur NO. Le reset manuel peut aussi être utilisé pour réinitialiser les erreurs externes détectées par l’option de sécurité.

## 6.4 Configuration de PROFIsafe avec Siemens Step 7

Cette section décrit comment configurer la communication PROFIsafe entre le VLT® Safety OptionMCB 152 et le dispositif Siemens dans l’environnement Siemens Step 7.

<span id="page-42"></span>

![](_img/p0042-03.png){width=68px}

### 6.4.1 Configuration du matériel

Configurer la communication PROFINET avec le F-PLC en utilisant le guide d’installation du VLT® PROFINET MCA 120.

#### Procédure

**1.** Dans le panneau qui se trouve à droite, sélectionner PROFINET IO⇒Additional Field Devices⇒Drives⇒VLT FC Series⇒Danfoss FC PN.

![](_img/p0042-08.png){width=620px}

**2.** Faire glisser le module Danfoss FC PN et le déposer sur la connexion PROFINET. STEP 7 peut exiger la saisie d’un mot de passe pour cette opération.

**3.** Dans la boîte de dialogue Password for Safety Program, saisir le mot de passe qui convient.

**4.** Pour modifier les propriétés du dispositif Danfoss, double-cliquer sur le dispositif.

**5.** Dans le champ Device name, saisir le même nom que celui présenté au paramètre 12-08 Nom d’hôte.

![](_img/p0042-13.png){width=620px}

**6.** Sélectionner le module et ajouter le protocole d’E/S suivant : PROFIsafe 30 -6/6 Bytes, Standard Telegram 30.

<span id="page-43"></span>

![](_img/p0043-01.png){width=68px}

### Guide d'installation

### Configuration de l’option de sécurité

![](_img/p0043-04.png){width=621px}

**7.** Pour modifier les réglages PROFIsafe, double-cliquer sur PROFIsafe Standard Telegram en bas de la boîte de dialogue HW Config.

![](_img/p0043-06.png){width=621px}

**8.** Sélectionner l’onglet PROFIsafe dans la boîte de dialogue Properties.

![](_img/p0043-08.png){width=621px}

**9.** Modifier les réglages nécessaires.

   - Les trois paramètres suivants peuvent être modifiés, mais normalement seul le paramètre F_Dest_Add doit l’être :

   - F_Source_Add – adresse PROFIsafe du maître PROFIsafe.

   - F_Dest_Add – adresse de destination de l’option de sécurité. Cette adresse doit être la même que dans le logiciel du VLT® Motion Control Tool MCT 10, paramètre 42-61 Adresse de destination.

   - F_WD_Time – temps de surveillance de la connexion PROFIsafe.

#### 6.4.1.1 Temps de surveillance

Le réglage du temps de surveillance dépend de la vitesse de la connexion du PROFINET et du nombre de dispositifs.

- Plage valide : 67–65 535 ms

- Valeur par défaut : 150 ms

<span id="page-44"></span>

![](_img/p0044-02.png){width=68px}

### Guide d'installation

Si l’option de sécurité ne reçoit pas de nouveau télégramme PROFIsafe valide dans ce délai, l’option de sécurité entre en état de sécurité. Le temps de surveillance est configuré sur une valeur suffisamment longue pour éviter les fausses alertes et assez courte pour détecter les erreurs de communication. La formule qui permet de calculer le temps de surveillance minimum est la suivante : F_WD_TIME = 2 x BT + HAT + DAT

- BT = Temps de cycle du bus

- HAT = Temps d’acquittement de l’hôte

- DAT = Temps d’acquittement du dispositif

Utiliser le temps de surveillance pour calculer le temps de réponse de la fonction de sécurité (SFRT) du système. Pour plus d’informations, consulter la description du profil PROFIsafe su[r www.profibus.com.](http://www.profibus.com)

## 6.5 Configuration PROFIsafe avec Siemens TIA Portal

Cette section décrit comment configurer la communication PROFIsafe entre le VLT® Safety OptionMCB 152 et le dispositif Siemens dans l’environnement Siemens TIA Portal.

### 6.5.1 Configuration du matériel

Configurer la communication PROFINET avec le F-PLC en utilisant le guide d’installation du VLT® PROFINET MCA 120.

#### Procédure

**1.** Dans Siemens TIA Portal, sélectionner Open the project view. **2.** Double-cliquer sur Devices and Networks.

   - La boîte de dialogue Hardware Configuration s’ouvre.

**3.** Sélectionner le dispositif Danfoss dans la vue de réseau, puis le faire glisser dans l’espace de travail.

![](_img/p0044-17.png){width=620px}

- La vue de projet affiche le F-PLC et le dispositif Danfoss.

![](_img/p0044-19.png){width=8px}

**4.** Dans la boîte de dialogue Password for Safety Program, saisir le mot de passe qui convient. **5.** Nommer le dispositif Danfoss. Le nom doit être le même que celui indiqué au paramètre 12-08 Nom d’hôte.

<span id="page-45"></span>

![](_img/p0045-03.png){width=68px}

![](_img/p0045-04.png){width=621px}

**6.** Sélectionner le protocole d’E/S suivant : PROFIsafe 30 -6/6 Bytes, Standard Telegram 30.

![](_img/p0045-06.png){width=621px}

**7.** Modifier les réglages PROFIsafe nécessaires dans l’onglet Properties.Properties..

### 6.5.2 Programmation des fonctions de sécurité avec Siemens Step 7 et TIA Portal

Consulter la documentation Siemens pour en savoir plus sur la sécurité distribuée. Consulter la documentation suivante pour en savoir plus sur l’utilisation des entrées et sorties de sécurité pour la passivation et la réintégration.

- Logiciel industriel SIMATIC Sécurité - Configuration et programmation. Manuel d’utilisation et de programmation.

- Contrôleurs à sécurité intégrée SIMATIC Sécurité intégrée. Arrêt d’urgence avec acquittement de catégorie 4 conformément à la norme EN 954-1.

- Contrôleurs à sécurité intégrée SIMATIC Sécurité intégrée. Passivation et réintégration de F-E/S en prenant l’ET 200S en exemple.

<span id="page-46"></span>

![](_img/p0046-03.png){width=68px}
