# 6 Outils de configuration

## 6.1 Présentation

Les Outils de configuration comprennent des options permettant de charger ou de sauvegarder des paramètres dans un fichier de sauvegarde, de définir l’adresse réseau du démarreur progressif, de vérifier l’état des entrées et des sorties, de réinitialiser les modèles thermiques ou de tester le fonctionnement à l’aide de la fonction Simulation fct.

Pour accéder aux Outils de configuration, appuyer sur [Menu/Store] pour ouvrir le menu principal et sélectionner Outils de configuration.

## 6.2 Réglage de la date et de l’heure

#### Procédure

**1.** Appuyer sur [Menu/Store] pour ouvrir le menu. **2.** Sélectionner Outils de configuration. **3.** Naviguer jusqu’à l’écran Régler date&heure. **4.** Appuyer sur [Menu/Store] pour passer en mode Edition.

**5.** Appuyer sur [Menu/Store] et [Back] pour sélectionner la partie de la date ou de l’heure à modifier. **6.** Appuyer sur [▵] et [▿] pour modifier les valeurs. **7.** Appuyer sur [Menu/Store] après avoir saisi le dernier chiffre pour enregistrer le réglage.

Lorsque l’action est terminée, l’écran affiche brièvement un message de confirmation puis revient au menu précédent.

## 6.3 Source de commande

Démarrer et arrêter le démarreur progressif via les entrées digitales, le LCP 601 à distance, le réseau de communication, la carte métier ou le démarrage/l’arrêt automatique programmé. Configurer l’origine de la commande via Outils de configuration ou via le paramètre 1-1 Origine commande.

Si le LCP à distance est installé, la touche [CMD/Menu] permet d’accéder directement à la fonction « Origine commande » dans les Outils de config.

## 6.4 Mise en service

La mise en service permet le démarrage et l’arrêt du démarreur progressif via le LCP. Appuyer sur les touches [▵] et [▿] pour sélectionner une fonction, puis sur la touche [Menu/Store] pour envoyer la commande sélectionnée au démarreur progressif. Les fonctions disponibles sont les suivantes :

- Arrêt (en roue libre)/reset rapide

- Démarrage

- Arrêt

## 6.5 Simulation function

La fonction « Simulation fct » simule le démarrage, le fonctionnement et l’arrêt d’un moteur pour confirmer que le démarreur progressif et les équipements connexes ont été installés correctement.

## R E M A R Q U E

Déconnecter le démarreur progressif de la tension réseau lorsque le mode de simulation est utilisé.

La simulation n’est disponible que lorsque le démarreur progressif est réglé sur l’état Prêt. **Procédure**

<span id="page-51"></span>

![](_img/p0051-03.png){width=68px}

**2.** Faire défiler jusqu’à Simulation fct et appuyer sur [Menu/Store].

![](_img/p0051-05.png){width=217px}

**3.** Envoyer un ordre de démarrage à partir de la source de commande sélectionnée.

   - Le démarreur progressif simule ses vérifications de prédémarrage et ferme le relais de contacteur principal. Le voyant « Régime établi » clignote.

## R E M A R Q U E

Si la tension réseau est connectée, un message d’erreur s’affiche.

**4.** Appuyer sur [Menu/Store].

   - Le démarreur progressif simule le démarrage.

**5.** Appuyer sur [Menu/Store].

   - Le démarreur progressif simule le fonctionnement.

**6.** Envoyer une commande d’arrêt à partir de l’origine de commande sélectionnée.

   - Le démarreur progressif simule l’arrêt. Le voyant « Régime établi » clignote.

**7.** Appuyer sur [Menu/Store].

   - Le voyant « Prêt » clignote et le relais de contacteur principal s’ouvre.

**8.** Appuyer sur [Menu/Store].

   - Le démarreur progressif active puis désactive chaque sortie programmable.

**9.** Appuyer sur [Menu/Store].

   - Le démarreur progressif revient aux Outils de config.

## 6.6 Charg./enreg. param.

Le menu Charg./enreg. param. permet :

- de réinitialiser les paramètres du démarreur progressif aux valeurs par défaut ;

- de charger les réglages des paramètres à partir d’un fichier interne ;

- d’enregistrer les réglages actuels des paramètres dans un fichier interne.

Le fichier interne contient les valeurs par défaut jusqu’à ce qu’un fichier d’utilisateur soit enregistré.

**Procédure**

<span id="page-52"></span>

![](_img/p0052-03.png){width=68px}

**2.** Faire défiler jusqu’à Charg./enreg. param. et appuyer sur [Menu/Store].

![](_img/p0052-05.png){width=218px}

**3.** Faire défiler jusqu’à la fonction souhaitée et appuyer sur [Menu/Store].

**4.** Sur l’invite de confirmation, sélectionner Oui pour confirmer ou Non pour annuler. **5.** Appuyer sur [Menu/Store] pour continuer.

Lorsque l’action est terminée, l’écran affiche brièvement un message de confirmation puis revient au menu précédent.

## 6.7 Enreg & charg USB

Le menu Enreg & charg USB permet :

- d’enregistrer les réglages des paramètres et toutes les entrées du journal des événements dans un fichier externe (format CSV) ;

- d’enregistrer les réglages des paramètres dans un fichier externe (format propriétaire) ;

- de charger les réglages des paramètres depuis un fichier externe préalablement enregistré ;

- de charger des messages personnalisés à afficher sur le LCP lorsqu’une entrée programmable est active.

## R E M A R Q U E

Le VLT® Soft Starter MCD 600 prend en charge les systèmes de fichiers FAT32. Les fonctions USB du MCD 600 ne sont pas compatibles avec les systèmes de fichiers NTFS.

### 6.7.1 Procédure d’enregistrement et de chargement

#### Procédure

**1.** Connecter le variateur externe au port USB. **2.** Appuyer sur [Menu/Store] et sélectionner Outils de config. **3.** Faire défiler jusqu’à Enreg & charg USB et appuyer sur [Menu/Store].

![](_img/p0052-20.png){width=218px}

**4.** Faire défiler jusqu’à la fonction souhaitée et appuyer sur [Menu/Store].

**5.** Sur l’invite de confirmation, sélectionner Oui pour confirmer ou Non pour annuler.

**6.** Appuyer sur [Menu/Store] pour continuer.

Lorsque l’action est terminée, l’écran affiche brièvement un message de confirmation puis revient au menu précédent.

### 6.7.2 Emplacements et formats des fichiers

### Enregistrer les paramètres et les journaux

Le démarreur progressif crée un répertoire au niveau supérieur du lecteur USB, dont le nom correspond au numéro de série du démarreur progressif. Le journal des événements et les réglages des paramètres sont enregistrés en tant que fichiers CSV individuels. Les informations relatives au logiciel et au système du démarreur progressif sont également enregistrées dans un fichier texte. Enregistrer les paramètres maîtres

Le démarreur progressif crée un fichier appelé Master_Parameters.par au niveau supérieur de la clé USB.

<span id="page-53"></span>

![](_img/p0053-01.png){width=68px}

### Manuel d’utilisation

### Outils de configuration

### Charger les paramètres maîtres

Le démarreur progressif charge le fichier Master_Parameters.par à partir du niveau supérieur du lecteur USB. Le fichier peut être créé ou modifié à l’aide du VLT® Motion Control Tool MCT 10. Télécharger l’outil MCT 10 su[r www.danfoss.com d](https://www.danfoss.com/en/service-and-support/downloads/dds/vlt-motion-control-tool-mct-10/)ans les sections Service et assistance/Téléchargements.

### Charger un message personnalisé

Le démarreur progressif charge les fichiers Custom_Message_A.txt et Custom_Message_B.txt à partir du niveau supérieur du lecteur USB.

![](_img/p0053-08.png){width=317px}

**Illustration 19: Répertoire USB**

## 6.8 Démar./arrêt auto

Le démarreur progressif peut être configuré pour démarrer et/ou arrêter automatiquement le moteur à un moment donné ou pour le faire fonctionner par cycles d’une durée spécifique.

La fonction Démar./arrêt auto dans Outils de config donne un accès rapide aux paramètres de démarrage/arrêt automatique.

#### Procédure

**1.** Appuyer sur [Menu/Store] et sélectionner Outils de config. **2.** Faire défiler jusqu’à Démar./arrêt auto et appuyer sur [Menu/Store].

![](_img/p0053-16.png){width=217px}

**3.** Faire défiler jusqu’à la fonction souhaitée et appuyer sur [Menu/Store].

**4.** Ajuster les réglages nécessaires : **a.** Appuyer sur [Menu/Store] et [Back] pour sélectionner l’information à modifier.

      - **b.** Appuyer sur [▵] et [▿] pour modifier la valeur.

   - Appuyer sur [Menu/Store] pour enregistrer les modifications. Le démarreur progressif confirme les changements.

   - Appuyer sur [Back] pour annuler les changements.

## 6.9 Adresse réseau

Afin d’utiliser le VLT® Soft Starter MCD 600 sur un réseau Ethernet, il convient de configurer des adresses séparées pour :

- l’adresse IP ;

- l’adresse de la passerelle ;

- le masque sous-réseau.

### 6.9.1 Définir une adresse réseau

#### Procédure

<span id="page-54"></span>

![](_img/p0054-03.png){width=68px}

**2.** Faire défiler jusqu’à Adresse réseau et appuyer sur [Menu/Store].

**3.** Faire défiler jusqu’à la fonction souhaitée et appuyer sur [Menu/Store].

![](_img/p0054-07.png){width=201px}

**4.** Le premier chiffre de l’adresse est mis en surbrillance.

**5.** Appuyer sur [Back] et sur [Menu/Store] pour sélectionner le chiffre à modifier.

**6.** Appuyer sur [▵] et [▿] pour modifier la valeur.

**7.** Appuyer sur [Menu/Store] après avoir saisi le dernier chiffre pour enregistrer le réglage.

Lorsque l’action est terminée, l’écran affiche brièvement un message de confirmation puis revient au menu précédent.

## R E M A R Q U E

L’adresse réseau peut également être définie à l’aide des paramètres 12-8 à 12-19.

## R E M A R Q U E

Pour configurer le démarreur progressif en vue d’une utilisation avec d’autres protocoles de communication, utiliser les paramètres 12-1 à 12-7.

## 6.10 État des E/S digitales

La ligne supérieure de l’écran indique les entrées de démarrage/arrêt, de reset et programmables. La ligne inférieure de l’écran indique la sortie de contacteur principal fixe, puis les sorties programmables A et B.

![](_img/p0054-19.png){width=202px}

**Illustration 20: Écran d’état des E/S digitales**

![](_img/p0054-21.png){width=342px}

**Illustration 21: Emplacement des E/S digitales**

<span id="page-55"></span>

![](_img/p0055-01.png){width=68px}

### Manuel d’utilisation

### Outils de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>RESET, COM+ : Entrée d’acquittement</td><td>5</td><td>13, 14 : Sortie de contacteur principal</td></tr>
<tr><td>2</td><td>START, COM+ : Entrée de démarrage/arrêt</td><td>6</td><td>21, 22, 23 : Sortie relais A</td></tr>
<tr><td>3</td><td>DI-A, COM+ : Entrée programmable A</td><td>7</td><td>33, 34 : Sortie relais B</td></tr>
<tr><td>4</td><td>DI-B, COM+ : Entrée programmable B</td><td></td><td></td></tr>
</table>
</div>

## 6.11 État E/S ana.

La ligne supérieure de l’écran indique l’état de l’entrée de la thermistance du moteur. La ligne inférieure de l’écran indique la valeur de la sortie analogique.

![](_img/p0055-07.png){width=218px}

**Illustration 22: Écran d’état des E/S analogiques**

#### Entrée de thermistance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>S</td><td>Courte</td></tr>
<tr><td>H</td><td>Chaude</td></tr>
<tr><td>C</td><td>Froide</td></tr>
<tr><td>O</td><td>Ouverte</td></tr>
</table>
</div>

## 6.12 Numéro de série et calibre

La ligne supérieure de l’écran indique le nom du produit. La ligne du milieu indique le numéro de série de l’unité.

La ligne inférieure de l’écran indique le numéro de modèle.

![](_img/p0055-14.png){width=217px}

**Illustration 23: Écran du numéro de série et du calibre**

## 6.13 Versions logicielles

L’écran de version logicielle indique la version de chaque composant logiciel du démarreur progressif :

- l’interface utilisateur ;

- la commande moteur ;

- le LCP à distance (si raccordé) ;

- la liste des paramètres ;

- le programme d’amorçage ;

- la carte d’extension (si installée).

<span id="page-56"></span>

![](_img/p0056-02.png){width=68px}

### Outils de configuration

## R E M A R Q U E

Si nécessaire, un logiciel mis à jour comprenant d’autres langues peut être chargé sur le démarreur progressif via le port USB. Contacter le fournisseur local pour de plus amples informations.

## 6.14 Reset de la thermistance

L’entrée de la thermistance est désactivée par défaut, mais s’active automatiquement lorsqu’une thermistance est détectée. Si des thermistances ont déjà été raccordées au démarreur progressif mais ne sont plus nécessaires, utiliser la fonction de reset de la thermistance pour désactiver la thermistance.

## 6.15 Reset modèles therm.

Le logiciel de modélisation thermique du démarreur progressif surveille en permanence la performance du moteur. Cela permet au démarreur progressif de calculer la température du moteur et sa capacité à démarrer correctement à tout moment. Le modèle thermique peut être réinitialisé si nécessaire.

## R E M A R Q U E

#### DURÉE DE VIE RÉDUITE DU MOTEUR

La réinitialisation du modèle thermique du moteur compromet la protection du modèle thermique et peut compromettre la durée de vie du moteur.

- Ne réinitialiser le modèle thermique qu’en cas d’urgence.

<span id="page-57"></span>

![](_img/p0057-03.png){width=68px}
