# 4.8 Mise en service

## 4.8.1 Sécurité pour la mise en service

Lors de (re)mises en service, respecter les points suivants :

- Sécuriser le site conformément aux réglementations, par exemple barrières ou panneaux d’avertissement. Seul le personnel qualifié est autorisé à mettre le système en service.

- Consulter la documentation du système de commande de la machine pour obtenir des informations et des spécifications détaillées.

- S’assurer qu’aucune blessure ou qu’aucun dommage matériel ne peut se produire pendant la (re)mise en service, même en cas de déplacement imprévu de l’installation ou de la machine.

- Avant de commencer la mise en service, lire toutes les consignes et précautions de sécurité dans la documentation spécifique au variateur.

- Observer les lois et réglementations applicables lors de l’utilisation d’un système sans sécurité ou avec une sécurité limitée.

- Noter que le rapport de mise en service est axé sur la sécurité fonctionnelle de l’iC7 et qu’il n’est pas nécessairement suffisant pour tester et documenter toutes les fonctions de sécurité du système ou de la machine.

## 4.8.2 Essai de mise en service

L’essai de mise en service des systèmes munis de fonctions de sécurité se concentre sur la validation de la fonctionnalité des fonctions de sécurité configurées dans le système de variateur. L’objectif de l’essai est de vérifier la bonne configuration des fonctions de sécurité définies, ainsi que d’examiner la réponse de fonctions de surveillance spécifiques aux entrées explicites de valeurs en dehors des limites de tolérance. Les essais doivent couvrir toutes les fonctions de sécurité spécifiques au variateur fonctionnant lors de la configuration finale.

Un essai de mise en service est nécessaire :

- après la configuration de chaque machine ;

- après toute modification apportée à la configuration de sécurité du variateur ;

- après toute modification apportée à la machine (conformément aux normes et réglementations applicables) ;

- après le remplacement de l’ensemble du variateur ou de tout matériel ou logiciel lié à la sécurité. Pendant et après la mise en service :

- Documenter chaque étape de l’essai.

- Noter la somme de contrôle de la configuration de sécurité du variateur dans les dossiers.

- Ne pas libérer le système tant qu’il n’a pas passé avec succès toutes les étapes de l’essai.

- Redémarrer le variateur et vérifier que le moteur tourne normalement.

**REMARQUE**

#### ESSAI DE MISE EN SERVICE

Après avoir installé les fonctions de sécurité, effectuer un essai de mise en service.

Un essai de mise en service réussi est nécessaire après l’installation initiale et après chaque modification de l’installation ou de l’application associée à la sécurité fonctionnelle.

Si l’essai de mise en service échoue, il n’est pas possible de garantir un fonctionnement sûr.

<span id="page-48"></span>

## 4.8.3 Liste de contrôle de mise en service

L’intégrateur du système/le fabricant de la machine doit réaliser un essai de mise en service des fonctions de sécurité iC7 afin de vérifier et de documenter l’exactitude de la configuration de sécurité. L’intégrateur du système/le fabricant de la machine démontre ainsi avoir testé l’efficacité et l’exhaustivité des fonctions de sécurité utilisées. Les essais de mise en service doivent être effectués d’après l’analyse des risques. Toutes les normes et réglementations applicables doivent être respectées.

Avant l’essai de mise en service :

- Vérifier que la machine est correctement câblée.

- Tous les équipements de sécurité, tels que les dispositifs de protection de surveillance de porte, les barrières immatérielles ou les interrupteurs d’arrêt d’urgence, sont connectés et prêts à fonctionner.

- Tous les paramètres du moteur et de commande sont correctement réglés sur le variateur.

**Tableau 33: Liste de contrôle de mise en service pour les variateurs de fréquence avec +BEF2**

|**Type de contrôle**|**Tâche**|**Approuvé**|
|---|---|---|
|Installation mécanique|Vérifier que les unités ont été installées conformément à la documentation<br>fournie à la livraison.|☐|
||Vérifier que les conditions de fonctionnement se situent dans la plage auto-<br>risée.|☐|
||Vérifier que les matériaux d’emballage et les outils ont été retirés de la zone<br>d’installation.|☐|
|Installation électrique|Vérifier que les fusibles d’alimentation (puissance d’entrée) appropriés sont<br>installés.|☐|
||Le câblage d’E/S est correctement verrouillé, marqué, serré et protégé.|☐|
|Mise en service de la sécurité fonc-<br>tionnelle|Vérifier que le système est en état de fonctionnement lorsque la fonction de<br>sécurité est requise.|☐|
||S’assurer que la méthode d’acquittement a été configurée de manière ap-<br>propriée pour l’application (par exemple, acquittement manuel ou automa-<br>tique).|☐|
||Activer la fonction de sécurité en la demandant.|☐|
||Vérifier que le système fonctionne comme souhaité.|☐|

## 4.8.4 Essai de mise en service de la fonction de sécurité STO

**Tableau 34: Essai de mise en service de la fonction STO**

|**Procédu**|**re d’essai**|**Approuvé**|
|---|---|---|
|1|Mettre le variateur de fréquence sous tension.|☐|
|2|S’assurer que les autres paramètres de la fonction STO sont correctement configurés.|☐|
|3|Vérifier qu’il n’y a pas de défaut de sécurité.|☐|
|4|Veiller à ce que le moteur fonctionne et s’arrête librement.|☐|
|5|Couper l’alimentation 24 V CC des bornes d’entrée de sécurité à l’aide du dispositif de sécurité, pendant que<br>le moteur est entraîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau n’est pas interrom-<br>pue).|☐|
||Ou alors, activer la fonction STO via le bus de terrain de sécurité.||
|6|S’assurer que la fonction STO du variateur est activée immédiatement après la demande de fonction STO.|☐|

<span id="page-49"></span>

**Tableau 34: Essai de mise en service de la fonction STO -** (suite)

|**Procédur**|**e d’essai**|**Approuvé**|
|---|---|---|
|7|Si un retour STO est utilisé, vérifier l’état du retour STO pour vérifier que la fonction STO est activée. Voir Il-<br>lustration<br>12<br>.|☐|
|8|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|9|Si un panneau de commande est installé, vérifier siFonction STO activées’affiche sur le panneau de com-<br>mande.|☐|
||Si le panneau de commande n’est pas installé, vérifier siFonction STO activéeest répertorié dans le journal<br>des événements.||
|10|Appliquer de nouveau 24 V CC aux entrées STO ou désactiver la demande de fonction STO via le bus de ter-<br>rain de sécurité.|☐|
|11|**Si le variateur de fréquence est configuré pour un redémarrage direct**: En désactivant la demande de<br>fonction STO, s’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.<br>**Si l’acquittement automatique n’est pas utilisé**: Définir un acquittement (par exemple, avec un bouton<br>d’acquittement).<br>L’acquittement est configuré dans les paramètres de sécurité.|☐|
|12|Vérifier qu’il n’y a pas d’erreurs indésirables dans le variateur.|☐|
|13|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|

## 4.8.5 Essai de mise en service de la fonction de sécurité Arrêt de sécurité 1 temporisé (SS1-t)

**Tableau 35: Essai de mise en service pour les applications STO utilisant l’arrêt de sécurité 1 temporisé (SS1-t)**

|**Procédur**|**e d’essai**|**Approuvé**|
|---|---|---|
|1|Mettre le variateur de fréquence sous tension.|☐|
|2|S’assurer que les paramètres de la fonction SS1-t sont correctement configurés.|☐|
|3|Vérifier qu’il n’y a pas de défaut de sécurité.||
|4|Veiller à ce que le moteur fonctionne et s’arrête librement.|☐|
|5|Demander la fonction SS1-t en mettant hors tension les entrées qui lui sont affectées.<br>Ou alors, activer la fonction via le bus de terrain de sécurité.|☐|
|6|Vérifier que la rampe de décélération du moteur s’effectue dans le temps maximal configuré.<br>Le temps configuré est indiqué dans le rapport de mise en service.|☐|
|7|Si un panneau de commande est installé, vérifier siFonction STO activées’affiche sur le panneau de com-<br>mande.|☐|
||Si le panneau de commande n’est pas installé, vérifier siFonction STO activéeest répertorié dans le journal<br>des événements.||
|8|Si un retour STO est utilisé, vérifier l’état du retour STO pour vérifier que la fonction STO est activée. Voir Il-<br>lustration<br>12<br>.|☐|
|9|Mettre sous tension les entrées affectées à la fonction STO ou désactiver la demande de fonction STO via le<br>bus de terrain.|☐|

<span id="page-50"></span>

**Tableau 35: Essai de mise en service pour les applications STO utilisant l’arrêt de sécurité 1 temporisé (SS1-t) -** (suite)

|**Procédu**|**re d’essai**|**Approuvé**|
|---|---|---|
|10|**Si le variateur de fréquence est configuré pour un redémarrage direct**: En désactivant la demande de<br>fonction STO, s’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|
||**Si l’acquittement automatique n’est pas utilisé**: Définir un acquittement (par exemple, avec un bouton<br>d’acquittement).||
||L’acquittement est configuré dans les paramètres de sécurité.||
|11|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|

## 4.8.6 Valider et générer un rapport de mise en service

Pour les variateurs avec l’option de sécurité fonctionnelle +BEF2, un rapport de mise en service peut être généré à l’aide de MyDrive® Insight. Le rapport de mise en service présente les valeurs définies pour les paramètres liés à la sécurité sur le variateur.

1. Dans MyDrive® Insight, accéder à _Device (Appareil)_ > _Setup & Service (Configuration et entretien)_ > _Functional safety (Sécurité fonctionnelle)_ > _Validate report (Valider le rapport)_ .

2. Accéder à _Device (Appareil)_ > _Setup & Service (Configuration et entretien)_ > _Functional safety (Sécurité fonctionnelle)_ > _Commissioning Report (Rapport de mise en service)_ pour consulter le rapport de mise en service.

   -  Après la mise en service de toutes les fonctions de sécurité, cliquer sur l’icône de téléchargement en haut à droite pour télécharger le rapport au format PDF. Il est recommandé d’enregistrer une copie du rapport de mise en service dans un emplacement externe.

3. Conserver les rapports des tests de réception dans le registre de la machine.

Le rapport doit inclure :

   - ¢ Une description de l’application de sécurité.

   - ¢ Une description et des révisions des composants de sécurité utilisés dans l’application de sécurité.

   - ¢ Une liste de toutes les fonctions de sécurité utilisées dans l’application de sécurité.

   - ¢ Une liste de tous les paramètres liés à la sécurité et de leurs valeurs. Il est également recommandé de répertorier les paramètres et les valeurs non liés à la sécurité.

   - ¢ Une documentation des activités de démarrage, avec des références aux rapports de panne et à la résolution des pannes.

   - ¢ Les résultats des tests pour chaque fonction de sécurité, toutes les valeurs des paramètres de sécurité, y compris la valeur CRC de la configuration de sécurité, les dates des essais et la confirmation par le personnel d’essai.

4. Valider le rapport de mise en service.

   - a. Vérifier que les informations relatives au matériel et à la configuration sont correctes et que les versions logicielles des composants et sous-systèmes liés à la sécurité sont correctes.

   - b. Vérifier que les informations du module mis en service correspondent aux informations du plan de mise en service et du rapport de mise en service.

IMPORTANT : Après chaque modification ou maintenance du système, de nouveaux rapports de test de réception doivent être enregistrés dans le registre de la machine.

<span id="page-51"></span>
