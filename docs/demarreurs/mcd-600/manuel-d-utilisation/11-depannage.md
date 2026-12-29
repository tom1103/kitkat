# 11 Dépannage

## 11.1 Réponses de protection

Lorsqu’une condition de protection est détectée, le démarreur progressif l’enregistre dans le journal des événements et peut aussi s’arrêter ou émettre un avertissement. La réponse du démarreur progressif dépend des réglages du groupe de paramètres 6-** Action protection.

Certaines réponses de protection ne peuvent pas être réglées par l’utilisateur. Ces déclenchements sont généralement causés par des événements externes (comme une perte de phase) ou par un défaut du démarreur progressif. Ces déclenchements n’ont pas de paramètres associés et ne peuvent pas être réglés sur Avert. ou Journal.

Si le démarreur progressif disjoncte, identifier et éliminer la condition qui a provoqué le déclenchement, puis réinitialiser le démarreur progressif avant de redémarrer. Pour réinitialiser le démarreur progressif, appuyer sur [Back] sur le LCP ou activer l’entrée distante Reset.

Si le démarreur progressif a émis un avertissement, il se réinitialise tout seul une fois la cause de l’avertissement supprimée.

## 11.2 Messages de déclenchement

### 11.2.1 2PH. THYRIS. DEFECT.

### Cause

Ce message s’affiche si le démarreur progressif s’est déclenché sur Lx-Tx en ct-ct lors des vérifications de prédémarrage et que l’option « Contrôle 2 ph. » est activée. Cela indique que le démarreur progressif fonctionne désormais en mode « Contrôle 2 ph. » (contrôle biphasé uniquement).

### Dépannage

- Rechercher un thyristor court-circuité ou un court-circuit dans le contacteur de bipasse.

- Vérifier également le paramètre 6-19 Fonct. 2 thyristors.

### 11.2.2 Pile/horloge

### Cause

Une erreur de vérification s’est produite sur l’horloge temps réel ou la tension de la batterie de secours est trop faible. Si la batterie est faible et que l’alimentation est coupée, les réglages de la date et de l’heure sont perdus.

### Dépannage

- Reprogrammer la date et l’heure.

- La batterie n’est pas amovible. Pour remplacer la batterie, la carte de circuits imprimés de commande principale doit être remplacée.

- Vérifier également le paramètre 6-20 Pile/horloge.

### 11.2.3 Surcharge bipasse

### Cause

Ce déclenchement n’est pas ajustable. La protection contre la surcharge du bipasse protège le démarreur progressif des importantes surcharges d’exploitation pendant son fonctionnement. Le démarreur progressif s’arrête s’il détecte un surcourant à 600 % de la valeur nominale du contacteur. Paramètres associés : Aucun.

### Dépannage

Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.4 Courant à l’arrêt

### Cause

Le démarreur progressif a détecté un courant alors qu’aucun courant n’est attendu (états prêt, pas prêt ou mise en sécurité). Dépannage

- Si le moteur est raccordé en triangle intérieur (connexion à 6 fils) et qu’aucun contacteur principal n’est installé, un thyristor court-circuité peut transmettre du courant au moteur.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.5 Déséq. courant

### Cause

Les problèmes concernant le moteur, l’environnement ou l’installation peuvent entraîner un déséquilibre du courant, par exemple :

<span id="page-123"></span>

![](_img/p0123-03.png){width=68px}

- Un déséquilibre sur la tension secteur d’entrée.

- Un problème avec les enroulements du moteur.

- Une légère charge sur le moteur.

- Une perte de phase aux bornes secteur L1, L2 ou L3 en mode régime établi.

- Un thyristor comportant un circuit ouvert défectueux. Un thyristor défectueux peut être diagnostiqué de façon précise uniquement en le remplaçant et en vérifiant le fonctionnement du démarreur progressif.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 5-1 Déséq. courant.

   - Paramètre 5-2 Tps déséq.courant.

   - Paramètre 6-3 Déséq. courant.

### 11.2.6 Err lecture courant Lx (où X est 1, 2 ou 3)

### Cause

Erreur interne (défaut de la carte de circuits imprimés). La sortie de circuit du transformateur de courant n’est pas assez proche de zéro lorsque les thyristors sont éteints.

### Dépannage

- Contacter le fournisseur Danfoss local pour obtenir des conseils.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.7 Capteur de profondeur

### Cause

La carte à puce a détecté une panne du capteur de profondeur.

### Dépannage

- Vérifier les paramètres suivants :

      - Paramètre 30-12 Type capt profon.

   - Paramètre 36-3 Capt. profondeur.

### 11.2.8 Échec EEPROM

### Cause

Une erreur s’est produite lors du chargement de données de l’EEPROM vers la RAM lorsque le LCP a été mis sous tension.

### Dépannage

- Si le problème persiste, contacter le fournisseur local.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.9 Tps démar. maxi

### Cause

Un défaut de temps de démarrage excessif peut survenir dans les conditions suivantes :

- Le paramètre 1-2 I nom. moteur ne convient pas au moteur.

- Le paramètre 2-4 Limite de courant a été réglé trop bas.

- Le paramètre 2-2 Tps rampe démar. est réglé sur une durée plus longue que le paramètre 5-15 Tps démar. maxi.

- Le paramètre 2-2 Tps rampe démar. est trop court pour une charge à forte inertie lorsque l’on utilise la régulation adaptative.

### Dépannage

- Paramètre 1-2 I nom. moteur.

- Paramètre 2-2 Tps rampe démar..

- Paramètre 2-4 Limite de courant.

- Paramètre 3-4 Tps rampe démar-2.

- Paramètre 3-6 Limite de courant-2.

<span id="page-124"></span>

![](_img/p0124-03.png){width=68px}

### 11.2.10 Déf. allum. Px (où X est la phase 1, 2 ou 3)

### Cause

Le thyristor ne s’est pas déclenché comme prévu.

### Dépannage

- Examiner les thyristors défectueux et les défauts de câblage interne.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.11 I nom. trop élevé

Le démarreur progressif peut être utilisé sur un moteur avec un courant de pleine charge (FLC) plus élevé s’il est raccordé en triangle intérieur ou si un démarreur progressif sans bipasse est installé avec un contacteur de bipasse externe.

### Cause

Si le démarreur progressif est raccordé au moteur dans une configuration en triangle intérieur, vérifier qu’il détecte correctement le raccordement.

Si le démarreur progressif est un modèle sans bipasse et qu’il a été précédemment utilisé avec un contacteur de bipasse externe et que le paramètre 20-7 Bipasse externe a été réglé sur Inactif, le FLC peut être supérieur à la valeur nominale maximale sans bipasse.

### Dépannage

- Régler le paramètre 20-6 Raccordement mot sur le raccordement utilisé pour le moteur (en ligne ou en triangle intérieur). Si la panne persiste, contacter le fournisseur local pour obtenir des conseils.

- S’assurer que la valeur nominale sans bipasse du démarreur progressif convient au moteur, puis régler le paramètre 1-2 I nom. moteur pour qu’il corresponde au courant de pleine charge du moteur.

- Vérifier également les paramètres suivants :

   - Paramètre 1-2 I nom. moteur.

   - Paramètre 20-6 Raccordement mot.

   - Paramètre 20-7 Bipasse externe.

### 11.2.12 Capteur de débit

### Cause

La carte à puce a détecté une panne du capteur de débit.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 30-5 Type capt débit.

   - Paramètre 36-2 Capteur débit.

### 11.2.13 Contacteur de débit

### Cause

Le capteur de débit à contacteur (bornes C23-C24 de la carte à puce) est désactivé.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 30-5 Type capt débit.

   - Paramètre 36-8 Contacteur débit.

### 11.2.14 Fréquence

### Cause

Ce déclenchement n’est pas ajustable. La fréquence du secteur se trouve hors de la plage spécifiée. Vérifier qu’aucun autre équipement à proximité n’affecte l’alimentation secteur, notamment des variateurs et des alimentations du mode de commutation (SMPS). Si le démarreur progressif est raccordé à une alimentation par groupe électrogène, ce dernier peut être trop petit ou présenter un problème de régulation de la vitesse.

### Dépannage

- Vérifier le paramètre 6-15 Fréquence.

<span id="page-125"></span>

![](_img/p0125-03.png){width=68px}

### 11.2.15 Défaut de terre

### Dépannage

- Tester l’isolation des câbles de sortie et du moteur.

- Identifier et résoudre la cause de tout défaut de terre.

- Vérifier également les paramètres suivants :

   - Paramètre 40-1.

   - Paramètre 40-2.

   - Paramètre 40-3.

   - Paramètre 40-4.

   - Paramètre 40-5.

### 11.2.16 Surtempérature du radiateur

### Dépannage

- Vérifier que les contacteurs de bipasse fonctionnent.

- Vérifier que les ventilateurs de refroidissement fonctionnent (si installés).

- Si le démarreur est installé dans un boîtier, vérifier que la ventilation est adaptée.

- Monter le VLT® Soft Starter MCD 600 à la verticale.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

- Vérifier que les contacteurs de bipasse internes fonctionnent. Utiliser la simulation de fonctionnement pour faire fonctionner le démarreur progressif et mesurer la résistance à chaque phase contrôlée. La résistance doit être supérieure à 0,2 MΩ lorsque le contacteur de bipasse est ouvert et inférieure à 0,2 Ω lorsque le contacteur de bipasse est fermé.

- Mesurer la tension aux bornes 1/L1-2/T1, 3/L2-4/T2, 5/L3-6/T3 lorsque le démarreur progressif fonctionne. Si le contacteur de bipasse est fermé, la tension doit être inférieure ou égale à 0,5 V CA. Si le contacteur de bipasse n’est pas fermé, la tension doit être d’environ 2 V CA.

- Vérifier que les ventilateurs de refroidissement fonctionnent (modèles MCD6-0042B à MCD6-0579B).

### 11.2.17 Haut débit

### Cause

Le capteur de débit raccordé à la carte à puce a activé la protection contre le débit élevé. Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 30-5 Type capt débit.

   - Paramètre 30-7 Débit à 4 mA.

   - Paramètre 30-8 Débit à 20 mA.

   - Paramètre 31-1 Niv sécur h débit.

   - Paramètre 31-3 Tempo démar débit.

   - Paramètre 31-4 Tempo rép débit.

   - Paramètre 36-6 Haut débit.

### 11.2.18 Pression haute

### Cause

Le capteur de pression raccordé à la carte avancée a activé la protection contre la haute pression.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 30-1 Type capt press.

   - Paramètre 30-3 Pression à 4 mA.

   - Paramètre 30-4 Pression à 20 mA.

   - Paramètre 32-1 Niv sécur h press.

<span id="page-126"></span>

![](_img/p0126-03.png){width=68px}

- Paramètre 32-2 Tempo dém h press.

   - Paramètre 32-3 Tempo rép h press.

- Paramètre 36-4 Pression haute.

### 11.2.19 Sécurité entrée A/Sécurité entrée B

### Cause

L’entrée programmable est réglée sur une fonction de déclenchement et elle est activée.

### Dépannage

- Résoudre l’état de déclenchement.

- Vérifier les paramètres suivants :

   - Paramètre 7-1 Fonction entrée A.

   - Paramètre 7-2 Securité entrée A.

   - Paramètre 7-3 Tempo secu. ent A.

   - Paramètre 7-4 Tempo init. ent A.

   - Paramètre 7-5 Fonction entrée B.

   - Paramètre 7-6 Securité entrée B.

      - Paramètre 7-7 Tempo secu. ent B.

   - Paramètre 7-8 Tempo init. ent B.

### 11.2.20 Surcourant inst

### Cause

Ce déclenchement n’est pas ajustable. Le courant des 3 phases a dépassé 7,2 fois la valeur du paramètre 1-2 I nom. moteur. Il est possible qu’un rotor bloqué ou qu’un défaut électrique dans le moteur ou dans le câblage soit à l’origine du problème.

### Dépannage

- Rechercher d’éventuelles charges bloquées.

- Rechercher d’éventuels défauts au niveau du moteur et des câbles.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.21 Erreur interne X (où X correspond à un nombre)

### Cause

Le démarreur progressif disjoncte suite à une erreur interne.

### Dépannage

- Contacter Danfoss en lui indiquant le code de défaut (X).

### 11.2.22 Erreur interne 88

### Cause

Le micrologiciel du démarreur progressif ne correspond pas au matériel.

### 11.2.23 LCP déconnecté

### Cause

Le paramètre 1-1 Origine commande est réglé sur LCP à distance, mais le démarreur progressif ne détecte aucun LCP à distance. Dépannage

- Si un LCP à distance est installé, vérifier que le câble est bien branché au démarreur progressif.

- Si aucun LCP à distance n’est installé, modifier le réglage du paramètre 1-1 Origine commande.

### 11.2.24 Perte phase L1/L2/L3

### Cause

Ce déclenchement n’est pas ajustable. Pendant les vérifications de prédémarrage, le démarreur progressif a détecté une perte de phase comme indiqué. En état de fonctionnement, le démarreur progressif a détecté que le courant sur la phase concernée était

<span id="page-127"></span>

![](_img/p0127-02.png){width=68px}

### Manuel d’utilisation

descendu sous la barre des 10 % du courant de pleine charge programmé du moteur pendant plus de 1 seconde. Cette chute de courant indique que la phase entrante ou le raccordement au moteur a été perdu(e).

### Dépannage

- Pour le démarreur progressif et le moteur, vérifier :

   - Les raccordements de l’alimentation.

   - Les raccordements d’entrée.

   - Les raccordements de sortie.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

La perte de phase peut aussi être due à un thyristor défectueux, notamment un thyristor présentant un circuit ouvert défectueux. Un thyristor défectueux peut être diagnostiqué de façon précise uniquement en le remplaçant et en vérifiant le fonctionnement du démarreur progressif.

### 11.2.25 L1-T1/L2-T2/L3-T3 en ct-ct

### Cause

Au cours des vérifications de prédémarrage, le démarreur progressif a détecté un thyristor court-circuité ou un court-circuit dans le contacteur de bipasse comme indiqué.

### Dépannage

- Envisager l’utilisation du contrôle biphasé pour permettre le fonctionnement jusqu’à ce que le démarreur progressif puisse être réparé.

- Voir également le paramètre 6-19 Fonct. 2 thyristors.

### 11.2.26 Tension de commande faible

### Cause

Le démarreur progressif a détecté une chute de tension de commande interne. Cette protection n’est pas active sur l’état Prêt.

Dépannage

- Vérifier l’alimentation de commande externe (bornes A7, A8, A9) et réinitialiser le démarreur progressif.

- Si l’alimentation de commande externe est stable :

   - vérifier si l’alimentation 24 V de la carte de circuits imprimés de commande principale est défectueuse ; ou

   - vérifier si la carte de circuits imprimés de commande de bipasse est défectueuse. Contacter le fournisseur local pour obtenir des conseils.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.27 Bas débit

### Cause

Le capteur de débit raccordé à la carte métier a activé la protection contre le débit bas.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 30-5 Type capt débit.

   - Paramètre 30-7 Débit à 4 mA.

   - Paramètre 30-8 Débit à 20 mA.

   - Paramètre 31-2 Niv sécur b débit.

   - Paramètre 31-3 Tempo démar débit.

   - Paramètre 31-4 Tempo réaction débit.

   - Paramètre 36-7 Bas débit.

### 11.2.28 Pression faible

### Cause

Le capteur de pression raccordé à la carte à puce a activé la protection contre la pression faible. Dépannage

- Vérifier les paramètres suivants :

<span id="page-128"></span>

![](_img/p0128-03.png){width=68px}

- Paramètre 30-1 Type capt press.

- Paramètre 30-3 Pression à 4 mA.

- Paramètre 30-4 Pression à 20 mA.

- Paramètre 32-4 Niv sécur b press.

- Paramètre 32-5 Tempo dém b press.

- Paramètre 32-6 Tempo rép b press.

- Paramètre 36-5 Pression faible.

### 11.2.29 Eau basse

### Cause

Le capteur de profondeur raccordé à la carte à puce a activé la protection contre la profondeur. Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 30-12 Type capt profon.

   - Paramètre 30-14 Profondeur à 4 mA.

   - Paramètre 30-15 Profond. à 20 mA.

   - Paramètre 34-1 Niv sécur profond.

   - Paramètre 34-2 Niv reset profond.

   - Paramètre 34-3 Relais dém profond.

   - Paramètre 36-9 Profondeur puits.

### 11.2.30 Raccord. mot. T1/T2/T3

### Cause

Ce déclenchement n’est pas ajustable. Le moteur n’est pas correctement raccordé au démarreur progressif. Dépannage

- Examiner chaque raccordement du moteur au démarreur progressif pour vérifier la continuité des circuits d’alimentation.

- Vérifier les raccordements au niveau du bornier moteur.

- Si le démarreur progressif est raccordé à une alimentation réseau mise à la terre en triangle, ajuster le paramètre 20-6 Raccordement mot pour qu’il corresponde à la configuration de raccordement du moteur.

### 11.2.31 Surcharge moteur

### Cause

Le moteur a atteint sa capacité thermique maximale. Les situations suivantes peuvent provoquer des surcharges :

- Les réglages de protection du démarreur progressif ne sont pas adaptés à la capacité thermique du moteur.

- Nombre de démarrages excessifs par heure ou durée du démarrage.

- Courant excessif.

- Dommage sur les enroulements du moteur.

### Dépannage

- Résoudre la cause de la surcharge et laisser le moteur refroidir.

- Vérifier les paramètres suivants :

   - Paramètre 1-2 I nom. moteur.

   - Paramètre 1-4 Tps rotor bloqué.

   - Paramètre 1-5 I rotor bloqué.

   - Paramètre 1-6 Fact. service mot.

   - Paramètre 5-15 Tps démar. maxi.

   - Paramètre 6-10 Tps démar. maxi.

<span id="page-129"></span>

![](_img/p0129-02.png){width=68px}

### Dépannage

## R E M A R Q U E

Les paramètres 1-4 à 1-6 déterminent le courant de déclenchement de la protection du moteur contre la surcharge. Le réglage par défaut des paramètres 1-4 à 1-6 fournit au moteur une protection thermique de classe 10, avec un courant de déclenchement de 105 % de FLA, ou équivalent.

### 11.2.32 Thermistance du moteur

### Cause

L’entrée de la thermistance du moteur a été activée et :

- la résistance à l’entrée de la thermistance a dépassé 3,6 kΩ pendant plus d’une seconde ;

- l’enroulement du moteur a été en surchauffe ; identifier la cause de la surchauffe et laisser le moteur refroidir avant de redémarrer ;

- l’entrée de la thermistance du moteur a été ouverte.

## R E M A R Q U E

Si des thermistances ont déjà été raccordées au démarreur progressif mais ne sont plus nécessaires, utiliser la fonction de reset de la thermistance pour désactiver la thermistance.

### Dépannage

- Vérifier le paramètre suivant :

   - Paramètre 6-17 Surchauf. moteur.

- Utiliser la fonction de reset de la thermistance pour désactiver le circuit de thermistance.

- Rechercher un court-circuit au niveau des bornes TER-05, TER-06.

### 11.2.33 Communication réseau

### Cause

Le maître du réseau a envoyé un ordre de déclenchement au démarreur progressif ou il peut s’agir d’un problème de communication sur le réseau.

### Dépannage

- Examiner le réseau pour chercher les causes de l’inactivité de la communication.

- Vérifier le paramètre suivant :

   - Paramètre 6-13 Comm. réseau.

### 11.2.34 Pas prêt

### Cause

- L’entrée de reset est peut-être active. Si l’entrée de reset est active, le démarreur progressif ne fonctionne pas.

- Le démarreur progressif attend peut-être que la temporisation de redémarrage expire. La durée de la temporisation de redémarrage est contrôlée au paramètre 5-16 Tempo redémarrage.

- Vérifier le paramètre suivant :

   - Paramètre 5-16 Tempo. redémarrage.

### 11.2.35 Surintensité

### Cause

La surintensité a dépassé le niveau défini au paramètre 5-5 Surintensité pendant une durée plus longue que celle définie au paramètre 5-6 Tempo. surintens. Les causes peuvent inclure un état de surcharge momentané.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 5-5 Surintensité.

   - Paramètre 5-6 Tempo. surintens..

   - Paramètre 6-5 Surintensité.

<span id="page-130"></span>

![](_img/p0130-03.png){width=68px}

### 11.2.36 Puissance excess.

### Cause

Le moteur a subi une forte hausse de puissance. Les causes peuvent inclure un état de surcharge momentané qui a dépassé la temporisation ajustable.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 5-13 Puissance excess..

   - Paramètre 5-14 Tps puiss. excess..

   - Paramètre 6-9 Puissance excess..

### 11.2.37 Surtension

### Cause

Une surtension s’est produite sur le réseau. Les causes peuvent inclure des problèmes avec un régulateur de sortie de transformateur ou une décharge importante du transformateur.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 5-9 Surtension.

   - Paramètre 5-10 Tempo. surtension.

   - Paramètre 6-7 Surtension.

### 11.2.38 Par hors plage

### Cause

Ce déclenchement n’est pas ajustable.

- Une valeur de paramètre se trouve en dehors de la plage valide. Le LCP indique le premier paramètre non valide.

- Une erreur s’est produite lors du chargement de données de l’EEPROM vers la RAM lorsque le LCP a été mis sous tension.

- Le réglage ou la valeur des paramètres dans le LCP ne correspond pas aux paramètres dans le démarreur progressif.

- Charger réglages a été sélectionné, mais aucun fichier sauvegardé n’est disponible.

### Dépannage

- Réinitialiser la panne. Le démarreur progressif charge les réglages par défaut.

- Si le problème persiste, contacter le fournisseur local.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.39 Ordre des phases

### Cause

La séquence de phases sur les bornes secteur du démarreur progressif (L1, L2, L3) n’est pas valide.

### Dépannage

- Vérifier la séquence de phase sur L1, L2 et L3 et s’assurer que le réglage du paramètre 5-18 Ordre des phases est adapté à l’installation.

- Vérifier les paramètres suivants :

   - Paramètre 5-18 Ordre des phases.

   - Paramètre 6-16 Ordre des phases.

<span id="page-131"></span>

![](_img/p0131-03.png){width=68px}

### 11.2.40 Perte réseau

### Cause

Ce déclenchement n’est pas ajustable. Le démarreur progressif ne reçoit pas d’alimentation réseau sur 1 ou plusieurs phases.

Dépannage

- Vérifier que le contacteur principal se ferme lorsqu’une commande de démarrage est donnée et qu’il reste fermé jusqu’à la fin d’un arrêt progressif.

- Vérifier les fusibles. En cas de test du démarreur progressif sur un petit moteur, le prélèvement de courant doit correspondre à au moins 10 % du réglage programmé du FLC sur chaque phase.

- Si le mode relais de déclenchement est activé (paramètre 20-8 Mode dispositif de déclenchement), certains déclenchements peuvent entraîner l’ouverture du disjoncteur par le dispositif de déclenchement.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.41 Capteur pression

### Cause

La carte avancée a détecté un défaut au niveau du capteur de pression.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 30-1 Type capt press.

   - Paramètre 36-1 Capteur pression.

### 11.2.42 Capacité nominale

### Cause

Le démarreur progressif fonctionne au-delà de sa capacité de sécurité.

### Dépannage

- Laisser le démarreur progressif refroidir.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.43 Circuit RTD

### Cause

La carte à puce a détecté une panne du capteur RTD ou le RTD a activé la protection contre la température. Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 35-2 Niv sécur temp.

   - Paramètre 36-10 RTD/PT100 B.

### 11.2.44 I-TSM thyristor

### Cause

Le courant nominal de surtension du thyristor est dépassé.

Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.45 Surchauf. thyristors

### Cause

La température des thyristors, calculée par le modèle thermique, est trop élevée pour permettre la poursuite de leur exploitation. Dépannage

- Attendre que le démarreur progressif refroidisse.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

<span id="page-132"></span>

![](_img/p0132-03.png){width=68px}

### 11.2.46 Communication démarreur

### Cause

Il y a un problème au niveau de la connexion entre le démarreur progressif et le module de communication optionnel. Dépannage

- Retirer puis réinstaller la carte. Si le problème persiste, contacter le distributeur local.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.47 Nbr démarr./heure

### Cause

Le démarreur progressif a déjà tenté le nombre maximum de démarrages au cours des 60 dernières minutes.

### Dépannage

- Attendre avant de tenter un nouveau démarrage.

- Pour déterminer quand se termine la période d’attente, consulter le journal.

- Voir également le paramètre 5-17 Nbr démarr./heure.

### 11.2.48 Cct sonde therm. (circuit de thermistance)

### Cause

L’entrée thermistance a été activée et :

- la résistance au niveau de l’entrée est tombée sous 20 Ω (la résistance à froid de la plupart des thermistances est supérieure à cette valeur) ou

- un court-circuit s’est produit.

### Dépannage

- Vérifier et résoudre cette situation.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.49 Temps – Surcourant

### Cause

Le démarreur progressif est contourné en interne et a consommé un courant élevé pendant le fonctionnement. (Le déclenchement de la courbe de protection 10 A a été atteint ou le courant du moteur a grimpé à 600 % du réglage du FLC du moteur.) Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.50 Courant minimum

### Cause

Le moteur a subi une forte baisse de courant, due à une perte de charge. Cela peut être lié à des composants cassés (arbres, courroies ou accouplements) ou à une pompe fonctionnant à sec.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 5-3 Courant minimum.

   - Paramètre 5-4 Tps courant mini.

   - Paramètre 6-4 Courant minimum.

### 11.2.51 Sous-puissance

### Cause

Le moteur a subi une forte baisse de puissance, due à une perte de charge. Cela peut être lié à des composants cassés (arbres, courroies ou accouplements) ou à une pompe fonctionnant à sec.

### Dépannage

- Vérifier les paramètres suivants :

   - Paramètre 5-11 Sous-puissance.

      - Paramètre 5-12 Tempo. sous puiss..

   - Paramètre 6-8 Sous-puissance.

<span id="page-133"></span>

![](_img/p0133-03.png){width=68px}

### 11.2.52 Sous-tension

### Cause

La tension réseau a chuté sous le niveau sélectionné. Les causes peuvent inclure une alimentation sous-dimensionnée ou l’ajout d’une charge importante au système.

### Dépannage

Vérifier les paramètres suivants :

- Paramètre 5-7 Sous-tension.

- Paramètre 5-8 Tps sous-tension.

- Paramètre 6-6 Sous-tension.

### 11.2.53 Option non acceptée

### Cause

La fonction sélectionnée n’est pas disponible (p. ex. le jogging n’est pas pris en charge dans la configuration en triangle intérieur). Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.54 Déf. VZC Px (où X correspond à 1, 2 ou 3)

### Cause

Erreur interne (défaut de la carte de circuits imprimés).

### Dépannage

- Contacter le fournisseur Danfoss local pour obtenir des conseils.

- Il n’y a pas de paramètres associés à ce message de déclenchement.

### 11.2.55 Détect vit nulle

### Cause

L’entrée de détection de la vitesse nulle ne s’est pas fermée pendant la durée attendue d’un arrêt progressif.

### Dépannage

- Vérifier que le capteur de vitesse nulle fonctionne correctement.

- Vérifier que le paramètre 2-17 Limite cour frein. et le paramètre 5-15 Tps démar. maxi sont adaptés à l’application.

- Vérifier les paramètres suivants :

   - Paramètre 2-17 Limite cour frein..

   - Paramètre 3-19 Limit cour frein2.

   - Paramètre 5-15 Tps démar. maxi.

## 11.3 Défauts généraux

Voir le Tableau 215 lorsque le démarreur progressif ne fonctionne pas comme prévu, mais qu’il ne s’arrête pas ou n’émet pas d’avertissement.

**Tableau 215: Défauts généraux**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symptôme</strong></th><th><strong>Cause probable/solution suggérée</strong></th></tr>
<tr><td>« Pas prêt » sur l’af-fichage</td><td>L’entrée de reset est peut-être active. Si l’entrée de reset est active, le démarreur progressif ne fonctionne pas.</td></tr>
<tr><td>Simul apparaît à l’écran</td><td>Le démarreur progressif exécute un logiciel de simulation. Ce logiciel est destiné à des fins de démon-stration uniquement et ne convient pas pour commander un moteur. Contacter le fournisseur local pour obtenir des conseils.</td></tr>
<tr><td>Le démarreur pro-gressif ne répond pas aux touches [Hand On] et [Reset].</td><td>Le démarreur progressif n’accepte les commandes du LCP que si le paramètre 1-1 Origine commande est réglé sur LCP à distance. Vérifier que le voyant « Local » du démarreur progressif est allumé.</td></tr>
</table>
</div>

<span id="page-134"></span>

![](_img/p0134-01.png){width=68px}

### Manuel d’utilisation

### Dépannage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symptôme</strong></th><th><strong>Cause probable/solution suggérée</strong></th></tr>
<tr><td>Le démarreur pro-gressif ne répond pas aux commandes ven-ant des entrées de commande.</td><td>• Le démarreur progressif n’accepte les commandes provenant des entrées que si le paramètre 1-1 Ori-gine commande est réglé sur Entrée logique. Vérifier le réglage du paramètre 1-1 Origine commande.<br>• Le câblage de commande est peut-être incorrect. Vérifier que les entrées de démarrage, d’arrêt et de réinitialisation à distance sont configurées correctement (voir 5.4.3 Démar./Arrêt pour plus de préci-sions).<br>• Le signal vers les entrées à distance peut être erroné. Tester l’émission des signaux en activant cha-que signal d’entrée un à un.</td></tr>
<tr><td>Le démarreur pro-gressif ne répond pas à une commande de démarrage venant du LCP ou des en-trées digitales.</td><td>• Le démarreur progressif attend peut-être que la temporisation de redémarrage expire. Le paramè-tre 5-16 Tempo redémarrage commande la durée de la temporisation de redémarrage.<br>• Le moteur peut être trop chaud pour permettre un démarrage. Le démarreur progressif n’autorise un démarrage que lorsqu’il calcule que le moteur dispose d’une capacité thermique suffisante pour pro-céder au démarrage avec succès. Attendre que le moteur refroidisse avant de tenter un autre démar-rage.<br>• L’entrée de reset est peut-être active. Si l’entrée de reset est active, le démarreur progressif ne fonc-tionne pas.<br>• Le démarreur progressif attend peut-être des signaux de commande via le réseau de communication (paramètre 1-1 Origine commande réglé sur Réseau).<br>• Le démarreur progressif attend peut-être un démarrage automatique programmé (paramètre 1-1 Ori-gine commande réglé sur Horloge).</td></tr>
<tr><td>Fonctionnement ir-régulier et bruyant du moteur</td><td>Si le démarreur progressif est raccordé au moteur dans une configuration en triangle intérieur, vérifier qu’il détecte correctement le raccordement. Contacter le fournisseur local pour obtenir des conseils.</td></tr>
<tr><td>Le LCP à distance af-fiche En attente de données</td><td>Le LCP ne reçoit pas de données de la carte de circuits imprimés de commande. Vérifier le raccordement du câble.</td></tr>
<tr><td>Le démarreur pro-gressif ne contrôle pas le moteur cor-rectement pendant le démarrage.</td><td>• La performance de démarrage peut être instable lorsque l’on utilise un réglage faible pour le courant de pleine charge du moteur (paramètre 1-2 I nom. moteur).<br>• Installer les condensateurs de correction du facteur de puissance (CFP) du côté alimentation du dé-marreur progressif. Débrancher les condensateurs pendant le démarrage et l’arrêt. Pour contrôler un contacteur de condensateur CFP dédié, raccorder le contacteur à un relais programmable réglé sur Régime établi.<br>• La présence de niveaux élevés d’harmoniques du côté de l’alimentation réseau peut affecter les per-formances du démarreur progressif. Si des variateurs sont installés à proximité, vérifier qu’ils sont correctement mis à la terre et filtrés.</td></tr>
<tr><td>Le moteur n’atteint pas la vitesse maxi-male.</td><td>• Si le courant de démarrage est trop faible, le moteur ne produit pas un couple suffisant pour accélér-er jusqu’à la vitesse maximale. Le démarreur progressif peut s’arrêter en cas de temps de démarrage excessif.<br><strong>R E M A R Q U E</strong><br>S’assurer que les paramètres de démarrage du moteur sont adaptés à l’application et que le profil de démarrage du moteur est correct. Si une entrée programmable est réglée sur Sélection moteur, vérifier que l’entrée correspondante est dans l’état prévu.<br>• Vérifier si la charge est bloquée. Inspecter la charge pour chercher une forte surcharge ou une situa-tion de rotor bloqué.</td></tr>
</table>
</div>

<span id="page-135"></span>

![](_img/p0135-01.png){width=68px}

### Manuel d’utilisation

### Dépannage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symptôme</strong></th><th><strong>Cause probable/solution suggérée</strong></th></tr>
<tr><td>L’arrêt progressif est trop rapide.</td><td>• Les réglages d’arrêt progressif ne sont pas appropriés pour le moteur et la charge. Vérifier les réglag-es.<br>• Si le moteur est légèrement chargé, l’arrêt progressif a un effet limité.</td></tr>
<tr><td>Une fois le contrôle progressif sélec-tionné, le moteur a utilisé un démarrage ordinaire et/ou le second démarrage a été différent du pre-mier.</td><td>• Le premier démarrage par contrôle progressif utilise un courant constant afin que le démarreur pro-gressif puisse apprendre à partir des caractéristiques du moteur. Les démarrages suivants utilisent le contrôle progressif.</td></tr>
<tr><td>Le contrôle biphasé ne fonctionne pas lorsqu’il est sélec-tionné</td><td>• Lors de la première tentative de démarrage, après l’application de l’alimentation de commande, le démarreur progressif s’arrête en cas de Lx-Tx en court-circuit. La fonction « Contrôle 2 ph. » ne fonc-tionne pas si l’alimentation de commande est déconnectée puis reconnectée entre les démarrages.</td></tr>
<tr><td>Les réglages des par-amètres ne peuvent pas être enregistrés.</td><td>• Veiller à enregistrer la nouvelle valeur en appuyant sur [Menu/Store] après avoir ajusté le réglage des paramètres. En appuyant sur [Back], le changement n’est pas enregistré. Le démarreur progressif n’affiche aucune confirmation.<br>• Vérifier que le paramètre 10-7 Niveau d’accès est réglé sur Lecture et écriture. Si ce paramètre est réglé sur Lecture seule, les réglages peuvent être visualisés, mais non modifiés.</td></tr>
<tr><td>USB plein</td><td>• Il est possible que le lecteur USB ne dispose pas de suffisamment d’espace disponible pour la fonc-tion sélectionnée.<br>• Le système de fichiers sur le lecteur USB n’est peut-être pas compatible avec le démarreur progressif. Le VLT® Soft StarterMCD 600 prend en charge les systèmes de fichiers FAT32. Les fonctions USB du MCD 600 ne sont pas compatibles avec les systèmes de fichiers NTFS.</td></tr>
<tr><td>Pas d’USB</td><td>Une fonction USB a été sélectionnée dans le menu, mais le produit ne détecte aucun lecteur USB. Vérifier que le lecteur USB a été inséré dans le port.</td></tr>
<tr><td>Fichier manquant</td><td>• Une fonction USB a été sélectionnée dans le menu, mais le fichier requis est introuvable.<br>• Les fonctions d’enregistrement et de chargement des paramètres maîtres utilisent un fichier appelé Master_Parameters.par au niveau supérieur du lecteur USB. Pour que ces fonctions fonctionnent cor-rectement, ne pas déplacer et ne pas renommer ce fichier.</td></tr>
<tr><td>Fichier non valide</td><td>Une fonction USB a été sélectionnée dans le menu, mais le fichier n’est pas valide.</td></tr>
<tr><td>Fichier vide</td><td>Une fonction USB a été sélectionnée dans le menu et le fichier a été trouvé, mais il ne contient pas le contenu attendu.</td></tr>
<tr><td>Val. nom. invalide</td><td>La valeur du paramètre 20-4 Cour. nom. modèle est incorrecte. Le paramètre 20-4 Cour. nom. modèle n’est pas réglable par l’utilisateur. Contacter le fournisseur local pour obtenir des conseils.</td></tr>
</table>
</div>

<span id="page-136"></span>

![](_img/p0136-03.png){width=68px}
