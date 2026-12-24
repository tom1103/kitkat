# 4 Mise en service

## 4.1 Consignes de sécurité

**ATTENTION**

### DANGER ÉLECTRIQUE

**L’utilisateur ou l’installateur électrique a pour responsabilité de veiller à une mise à la terre correcte et à la conformité aux réglementations de sécurité locales et nationales en vigueur.**

Voir le chapitre 2 Sécurité et le manuel d’utilisation/les guides du variateur de fréquence concerné. Il faut également toujours respecter les consignes fournies par le fabricant du moteur.

## 4.2 Activation de la fonction STO

La fonction STO est activée par suppression de la tension au niveau de la borne 37 du variateur de fréquence. En raccordant le variateur de fréquence à des dispositifs de sécurité externes fournissant un retard de sécurité, une installation d’arrêt de sécurité 1 peut être obtenue. Les dispositifs de sécurité externes doivent être conformes à la Cat./PL ou SIL lorsqu’ils sont connectés à la borne 37. La fonction STO peut être utilisée pour les moteurs synchrones, asynchrones et les moteurs à magnétisation permanente.

Lorsque la fonction STO (borne 37) est activée, le variateur de fréquence émet une alarme, arrête l’unité et fait tourner le moteur en roue libre jusqu’à l’arrêt. Un redémarrage manuel est nécessaire. Utiliser la fonction STO pour arrêter le variateur de fréquence dans les situations d’arrêt d’urgence. En mode d’exploitation normal lorsque la STO n’est pas nécessaire, utiliser plutôt la fonction d’arrêt habituelle. Veiller à respecter les exigences de la norme ISO 12100, paragraphe 6.3.3.2.5, avant d’utiliser la fonction de redémarrage automatique.

## 4.3 Réglages des paramètres de STO en association avec la VLT<sup>®</sup> PTC Thermistor Card MCB 112

Lorsque la MCB 112 est connectée, d’autres sélections sont disponibles pour paramétre 5-19 Terminal 37 Safe Stop ([4] Alarme PTC 1 à [9] PTC 1 & relais W/A).

- Les sélections [1]* Arrêt sécurité alarme et [3] Arrêt sécu avertiss. sont toujours disponibles, mais ne doivent pas être utilisées, car elles sont dédiées aux installations sans MCB 112 ou autre dispositif de sécurité externe. Si les options [1]* Arrêt sécurité alarme et [3] Arrêt sécu avertiss. sont sélectionnées et que la MCB

112 est déclenchée, le variateur de fréquence réagit par une alarme 72, Panne danger et place le moteur en roue libre de manière sûre sans redémarrage automatique.

- Les choix [4] Alarme PTC 1 et [5] Avertis. PTC 1 ne doivent pas être sélectionnés lorsqu’un dispositif de sécurité externe est utilisé. Utiliser uniquement ces sélections lorsque la MCB 112 utilise la fonction STO.

Si l’option [4] Alarme PTC 1 ou [5] Avertis. PTC 1 est sélectionnée et si le dispositif de sécurité externe déclenche la fonction STO, le variateur de fréquence réagit par une alarme 72, Panne danger et place le moteur en roue libre de manière sûre sans redémarrage automatique.

- Sélectionner [6] PTC 1 & relais A à [9] PTC 1 & relais W/A pour la combinaison d’un dispositif de sécurité externe et d’une MCB 112.

**ATTENTION**

### REDÉMARRAGE AUTOMATIQUE

**Les sélections permettent un redémarrage automatique lorsque le dispositif de sécurité externe est désactivé.**

**Avant de sélectionner [7] PTC 1 & relais W ou [8] PTC 1 & relais A/W, vérifier que :**

- **la prévention contre tout redémarrage indésirable est appliquée par les autres parties de l’installation de la fonction STO ou**

- **la présence en zone dangereuse peut être physiquement exclue lorsque la fonction STO n’est pas active. Il convient notamment de respecter le paragraphe 6.3.3.2.5 de la norme ISO 12100 : 2010.**

**Voir le Manuel d’utilisation de la VLT**<sup>®</sup> **PTC Thermistor Card MCB 112 pour plus d’informations.**

## 4.4 Comportement de redémarrage automatique/manuel

L’état par défaut de la fonction STO empêche tout redémarrage imprévu (comportement de prévention de redémarrage). Pour arrêter la STO et reprendre le fonctionnement normal :

1. Appliquer à nouveau l’alimentation 24 V CC à la borne 37.

2. Envoyer un signal de Reset (via le bus, l’E/S digitale ou la touche [Reset]).

Régler la fonction STO sur redémarrage automatique en réglant la valeur du paramétre 5-19 Terminal 37 Safe Stop

## 4 4

<span id="page-12"></span>

de la valeur par défaut [1]* Arrêt sécurité alarme à la valeur [3] Arrêt sécu avertiss.

Le redémarrage automatique signifie que la STO prend fin et que le fonctionnement normal reprend dès que la tension de 24 V CC est appliquée à la borne 37. Aucun signal de reset n’est requis.

## 4.5 Essai de mise en service de la fonction STO

Après l’installation et avant le premier fonctionnement, procéder à un essai de mise en service de l’installation en faisant usage de la fonction STO.

Procéder à nouveau à l’essai après chaque modification de l’installation ou de l’application impliquant la STO.

3. Appliquer à nouveau la tension 24 V CC à la borne 37.

4. Vérifier que le moteur reste en état de roue libre et que le frein mécanique (s’il est connecté) reste activé.

5. Envoyer un signal de Reset (via le bus, l’E/S digitale ou la touche [Reset]).

6. S’assurer que le moteur est à nouveau opérationnel.

On considère que l’essai de mise en service a réussi lorsque toutes les étapes indiquées ont été respectées.

### 4.5.2 Redémarrage automatique de la fonction STO

**AVIS!**

**Un essai de mise en service réussi de la fonction STO est nécessaire après l’installation initiale et après chaque modification ultérieure de l’installation.**

Pour réaliser un essai de mise en service :

- Suivre les instructions du chapitre 4.5.1 Prévention contre tout démarrage pour l’application STO pour les applications sans redémarrage automatique après un arrêt de sécurité, ou

- Suivre les instructions du chapitre 4.5.2 Redémarrage automatique de la fonction STO pour les applications avec redémarrage automatique après un arrêt de sécurité.

### 4.5.1 Prévention contre tout démarrage pour l’application STO

Toute application où le paramétre 5-19 Terminal 37 Safe Stop est réglé sur la valeur par défaut [1]* Arrêt sécurité alarme ou la combinaison de la fonction STO et de la VLT<sup>®</sup> PTC Thermistor MCB 112 où le paramétre 5-19 Terminal 37 Safe Stop est réglé sur [6] PTC 1 & relais A ou [9] PTC 1 & relais W/A :

1. Couper l’alimentation 24 V CC de la borne 37 à l’aide du dispositif de coupure tandis que le moteur est entraîné par le variateur de fréquence (c.-à-d. que l’alimentation secteur n’est pas interrompue).

2. Vérifier que :

Toute application où le paramétre 5-19 Terminal 37 Safe Stop est réglé sur [3] Arrêt sécu avertiss. ou la combinaison de Safe Torque Off et de la VLT<sup>®</sup> PTC Thermistor MCB 112 où le paramétre 5-19 Terminal 37 Safe Stop est réglé sur [7] PTC 1 & relais W ou [8] PTC 1 & relais A/W :

1. Couper l’alimentation 24 V CC de la borne 37 à l’aide de l’interrupteur tandis que le moteur est entraîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau n’est pas interrompue).

2. Vérifier que :

   - 2a le moteur tourne en roue libre.

   - 2b le frein mécanique reste activé (s’il est raccordé) ;

   - 2c l’avertissement 68, Arrêt sécurité est affiché si le panneau de commande local (LCP) est installé.

3. Appliquer à nouveau la tension 24 V CC à la borne 37.

4. S’assurer que le moteur est à nouveau opérationnel.

On considère que l’essai de mise en service a réussi lorsque toutes les étapes indiquées ont été respectées.

**AVIS!**

**Voir l’avertissement sur le comportement au redémarrage au chapitre 2.3 Précautions de sécurité.**

## 4.6 Sécurité relative à la configuration du système

- 2a le moteur tourne en roue libre ;

- 2b le frein mécanique reste activé (s’il est raccordé) ;

- 2c l'alarme 68, Arrêt sécurité est affichée si le panneau de commande local (LCP) est installé.

- Les mesures de sécurité sont de la responsabilité de l'utilisateur.

- Les paramètres du variateur de fréquence peuvent être protégés par un mot de passe.

<span id="page-13"></span>

## 4.7 Service et maintenance

Il est obligatoire pour PL d ou SIL 2 de réaliser un test fonctionnel tous les 12 mois afin de détecter toute panne ou tout dysfonctionnement de la fonction STO. Cela est recommandé pour un PL ou un SIL inférieur.

Pour réaliser le test fonctionnel, procéder aux étapes suivantes (ou utiliser une méthode similaire convenant à l’application) :

1. Ôter la tension 24 V CC à la borne 37.

2. Vérifier si le LCP affiche Alarme 68, Arrêt sécurité.

3. Vérifier que le variateur de fréquence arrête l’unité.

4. Vérifier que le moteur est en roue libre et se met complètement à l’arrêt.

5. Vérifier que le moteur ne peut pas être démarré.

6. Reconnecter l’alimentation 24 V CC à la borne 37.

7. Vérifier que le moteur ne démarre pas automatiquement et redémarre uniquement grâce à un signal de Reset (via le bus, l’E/S digitale ou la touche [Reset]).

<span id="page-14"></span>
