# 6 Safe Torque Off (STO)

La fonction Safe Torque Off (STO) est un composant du système de contrôle de la sécurité, qui empêche l'unité de générer l'énergie requise pour faire tourner le moteur. La sécurité est ainsi assurée dans les situations d'urgence.

La fonction STO est conçue et approuvée comme acceptable pour les exigences suivantes :

- CEI/EN 61508 : 2010 SIL2

- CEI/EN 61800-5-2 : 2007 SIL2

- CEI/EN 62061 : 2012 SILCL de SIL2

- EN ISO 13849-1 : 2008 catégorie 3 PL « d »

Pour obtenir le niveau requis de sécurité fonctionnelle, sélectionner et appliquer correctement les composants du système de contrôle de la sécurité. Avant d'utiliser la fonction STO, procéder à une analyse approfondie des risques de l'installation afin de déterminer si la fonction STO et les niveaux de sécurité sont appropriés et suffisants.

La fonction STO sur le variateur de fréquence est commandée via les bornes de commande 37 et 38. Lorsque la fonction STO est activée, l'alimentation des côtés haut et bas des circuits de commande de gâchette des IGBT est coupée. L'Illustration 6.1 représente l'architecture de la fonction STO. Le Tableau 6.1 indique les statuts de la fonction STO selon l'état de tension des bornes 37 et 38.

![](_img/p0045-12.png){width=308px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne 37</strong></th><th><strong>Borne 38</strong></th><th><strong>Couple</strong></th><th><strong>Avertissement ou alarme</strong></th></tr>
<tr><td>Sous tension<sup>1)</sup></td><td>Sous tension</td><td>Oui<sup>2)</sup></td><td>Pas d'avertis-sements ou d'alarmes</td></tr>
<tr><td>Hors tension<sup>3)</sup></td><td>Hors tension</td><td>Non</td><td>Avertissement/alarme 68 : Safe Torque Oﬀ</td></tr>
<tr><td>Hors tension</td><td>Sous tension</td><td>Non</td><td>Alarme 188 : STO Function Fault.</td></tr>
<tr><td>Sous tension</td><td>Hors tension</td><td>Non</td><td>Alarme 188 : STO Function Fault.</td></tr>
</table>
</div>

**Tableau 6.1 Statut de la fonction STO**

- 1) La plage de tension est 24 V ± 5 V, la borne 55 étant la borne de référence.

- 2) Un couple est présent uniquement lorsque le variateur de fréquence fonctionne.

- 3) Circuit ouvert ou tension dans la plage de 0 V ± 1,5 V, la borne 55 étant la borne de référence.

##### Filtrage des impulsions d'essai

Pour les dispositifs de sécurité qui génèrent des impulsions d'essai sur les lignes de commande de la fonction STO : si ces signaux restent à un faible niveau (≤ 1,8 V) pendant moins de 5 ms, ils sont ignorés, comme l'indique l'Illustration 6.2.

![](_img/p0045-20.png){width=302px}

**Illustration 6.2 Filtrage des impulsions d'essai**

**Illustration 6.1 Architecture de la fonction STO**

##### Tolérance d'une entrée asynchrone

Les signaux d'entrée aux 2 bornes ne sont pas toujours synchrones. Si l'écart entre les 2 signaux dépasse 12 ms, l'alarme de défaut STO (alarme 188, STO Function Fault) se produit.

<span id="page-46"></span>

##### Signaux valides

Pour activer la fonction STO, les 2 signaux doivent être à un faible niveau pendant au moins 80 ms. Pour arrêter la fonction STO, les 2 signaux doivent être à un haut niveau pendant au moins 20 ms. Se reporter au chapitre 9.6 Entrée/sortie de commande et données de commande pour les niveaux de tension et le courant d'entrée des bornes STO.

## 6.1 Précautions de sécurité pour la STO

##### Personnel qualifié

Seul du personnel qualifié est autorisé à installer ou utiliser cet équipement.

Par définition, le personnel qualifié est un personnel formé, autorisé à installer, mettre en service et maintenir l’équipement, les systèmes et les circuits conformément aux lois et aux réglementations en vigueur. En outre, il doit être familiarisé avec les instructions et les mesures de sécurité décrites dans ce manuel.

**AVIS!**

**Après l’installation de la fonction STO, procéder à un essai de mise en service comme indiqué au chapitre 6.3.3 Essai de mise en service de la fonction STO. Un essai de mise en service réussi est obligatoire après la première installation et après chaque modification de l’installation de sécurité.**

## AVERTISSEMENTRISQUE DE CHOC ÉLECTRIQUE

**La fonction STO n'isole PAS la tension secteur vers le variateur de fréquence ou les circuits auxiliaires et, par conséquent, n'assure pas de sécurité électrique. Le nonrespect de cette isolation et du temps d'attente spécifié peut entraîner le décès ou des blessures graves.**

- **N'intervenir sur les parties électriques du variateur de fréquence ou du moteur qu'après avoir isolé l'alimentation secteur et après avoir attendu le temps spécifié dans le chapitre 2.3.1 Temps de décharge.**

**AVIS!**

**Lors de la conception de l'application de la machine, tenir compte du temps et de la distance nécessaires à l'arrêt de la roue libre (STO). Pour plus d’informations sur les catégories d’arrêt, consulter la norme EN 60204-1.**

## 6.2 Installation de la fonction Safe Torque Off

Pour le raccordement du moteur, la connexion secteur CA et le câblage de commande, respecter les instructions d'installation sûre indiquées dans le chapitre 4 Installation électrique.

Activer la fonction STO en procédant comme suit :

1. Retirer le cavalier entre les bornes de commande 12 (24 V), 37 et 38. La coupure ou la rupture du cavalier n’est pas suffisante pour éviter les courtscircuits. Voir le cavalier sur l'Illustration 6.3.

![](_img/p0046-20.png){width=182px}

![](_img/p0046-21.png){width=269px}

**Illustration 6.3 Cavalier entre les bornes 12 (24 V), 37 et 38**

2. Brancher un dispositif de sécurité à double canal (par exemple un PLC de sécurité, un rideau de lumière, un relais de sécurité ou un bouton d'arrêt d'urgence) sur les bornes 37 et 38 pour former une application de sécurité. Le dispositif doit respecter le niveau de sécurité requis d'après l'évaluation des risques. L'Illustration 6.4 représente le schéma de câblage des applications STO où le variateur de fréquence et le dispositif de sécurité sont montés dans la même armoire. L'Illustration 6.5 représente le schéma de câblage des applications STO où une alimentation externe est utilisée.

**AVIS!**

**Le signal STO doit être alimenté par PELV.**

<span id="page-47"></span>

![](_img/p0047-03.png){width=295px}

![](_img/p0047-04.png){width=313px}

**Illustration 6.4 Câblage de la fonction STO dans une armoire, le variateur de fréquence fournit la tension d'alimentation**

![](_img/p0047-06.png){width=313px}

**Illustration 6.5 Câblage de la fonction STO, alimentation externe**

- 6.3 Mise en service de la fonction STO

### 6.3.1 Activation de la fonction Safe Torque Off

Pour activer la fonction STO, supprimer la tension au niveau des bornes 37 et 38 du variateur de fréquence.

Lorsque la fonction STO est activée, le variateur de fréquence génère l'alarme ou l'avertissement 68, Safe Torque Off, arrête l'unité et fait tourner le moteur en roue libre jusqu'à l'arrêt. Utiliser la fonction STO pour arrêter le variateur de fréquence dans les situations d’arrêt d’urgence. En mode d’exploitation normal lorsque la STO n’est pas nécessaire, utiliser plutôt la fonction d’arrêt habituelle.

**AVIS!**

**Si la fonction STO est activée pendant que le variateur de fréquence émet l'avertissement ou l'alarme 8, DC Undervoltage, le variateur de fréquence saute l'alarme 68, Safe Torque Off, mais le fonctionnement de la STO n'est pas affecté.**

- 6.3.2 Désactivation de la fonction Safe Torque Off

Suivre les instructions du Tableau 6.2 pour désactiver la fonction STO et reprendre le fonctionnement normal selon le mode de redémarrage de la fonction STO.

**AVERTISSEMENT**

#### RISQUE DE BLESSURES OU DE DÉCÈS

3. Procéder au câblage en respectant les instructions fournies dans le chapitre 4 Installation électrique et :

   - 3a éliminer les risques de court-circuit

   - 3b s'assurer que les câbles STO sont blindés s'ils font plus de 20 m (65,6 pi) de long ou sont en dehors de l'armoire

**Si l'alimentation 24 V CC est réappliquée à la borne 37 ou 38, l'état SIL2 STO est terminé, ce qui peut déclencher le démarrage du moteur. Un démarrage inattendu du moteur peut causer des blessures, voire la mort.**

   - **Veiller à ce que toutes les mesures de sécurité soient prises avant de réappliquer l'alimentation 24 V CC aux bornes 37 et 38.**

- 3c connecter le dispositif de sécurité directement aux bornes 37 et 38.

<span id="page-48"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Mode de redémarr age</strong></th><th><strong>Étapes à suivre pour désactiver la STO et reprendre le fonction-nement normal</strong></th><th><strong>Conﬁguration du mode de redémarrage</strong></th></tr>
<tr><td>Redémarr age manuel</td><td>1. Appliquer à nouveau la tension 24 V CC aux bornes 37 et 38.<br>2. Créer un signal de reset (via le bus de terrain, une E/S digitale ou la touche [Reset]/[Oﬀ Reset] du LCP).</td><td>Réglage par défaut. Paramétre 5-19 Arrêt de sécurité borne 37 = [1] Arrêt sécurité alarme</td></tr>
<tr><td>Redémarr age automatiq ue</td><td>Appliquer à nouveau la tension 24 V CC aux bornes 37 et 38.</td><td>Paramétre 5-19 Arrêt de sécurité borne 37= [3] Arrêt sécu avertiss.</td></tr>
</table>
</div>

**Tableau 6.2 Désactivation de la fonction STO**

### 6.3.3 Essai de mise en service de la fonction STO

Après l'installation et avant le premier fonctionnement, procéder à un essai de mise en service de l'installation en faisant usage de la fonction STO.

Procéder à nouveau à l’essai après chaque modification de l’installation ou de l’application impliquant la STO.

**AVIS!**

**Un essai de mise en service réussi de la fonction STO est nécessaire après l’installation initiale et après chaque modification ultérieure de l’installation.**

Pour réaliser un essai de mise en service :

- Suivre les instructions du chapitre 6.3.4 Test des applications STO en mode de redémarrage manuel si la fonction STO est réglée sur le mode de redémarrage manuel.

- Suivre les instructions du chapitre 6.3.5 Test des applications STO en mode de redémarrage automatique si la fonction STO est réglée sur le mode de redémarrage automatique.

### 6.3.4 Test des applications STO en mode de redémarrage manuel

Pour les applications où le paramétre 5-19 Arrêt de sécurité borne 37 est réglé sur la valeur par défaut [1] Arrêt sécurité alarme, réaliser le test de mise en service suivant :

1. Régler le paramétre 5-40 Fonction relais sur [190] STO Function active.

2. Couper l'alimentation 24 V CC des bornes 37 et 38 à l'aide du dispositif de sécurité tandis que le moteur est entraîné par le variateur de fréquence (c.-à-d. que l'alimentation secteur n'est pas interrompue).

3. Vérifier que :

   - 3a le moteur tourne en roue libre. Cela peut prendre beaucoup de temps avant que le moteur s'arrête

   - 3b si le LCP est monté, l'alarme 68, Safe Torque Off, s'affiche sur le LCP. Si le LCP n'est pas monté, l'alarme 68, Safe Torque Off, est enregistrée dans le paramétre 15-30 Journal alarme : code.

4. Appliquer à nouveau la tension 24 V CC aux bornes 37 et 38.

5. Vérifier que le moteur reste en état de roue libre et que le relais client (s'il est connecté) reste activé.

6. Envoyer un signal de reset (via le bus de terrain, une E/S digitale ou la touche [Reset]/[Off Reset] du LCP).

7. S'assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d'origine.

On considère que l'essai de mise en service a réussi lorsque toutes les étapes ci-dessus ont été respectées.

### 6.3.5 Test des applications STO en mode de redémarrage automatique

Pour les applications où le paramétre 5-19 Arrêt de sécurité borne 37 est réglé sur [3] Arrêt sécu avertiss., réaliser le test de mise en service suivant.

1. Couper l'alimentation 24 V CC des bornes 37 et 38 à l'aide du dispositif de sécurité tandis que le moteur est entraîné par le variateur de fréquence (c.-à-d. que l'alimentation secteur n'est pas interrompue).

<span id="page-49"></span>

2. Vérifier que :

   - 2a le moteur tourne en roue libre. Cela peut prendre beaucoup de temps avant que le moteur s'arrête

   - 2b si le LCP est monté, l'avertissement 68, Safe Torque Off, s'affiche sur le LCP. Si le LCP n'est pas monté, l'avertissement 68, Safe Torque Off, est enregistré dans le bit 30 du paramétre 16-92 Mot avertis.

3. Appliquer à nouveau la tension 24 V CC aux bornes 37 et 38.

4. S'assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d'origine.

On considère que l'essai de mise en service a réussi lorsque toutes les étapes ci-dessus ont été respectées.

**AVIS!**

**Voir l'avertissement sur le comportement au redémarrage au chapitre 6.1 Précautions de sécurité pour la STO.**

- 6.4 Maintenance et service de la fonction STO

   - Les mesures de sécurité sont de la responsabilité de l'utilisateur.

   - Les paramètres du variateur de fréquence peuvent être protégés par un mot de passe.

Le test fonctionnel se compose de deux parties :

7. Reconnecter l'alimentation 24 V CC aux bornes 37 et 38.

8. Vérifier que le moteur ne démarre pas automatiquement et redémarre uniquement grâce à un signal de reset (via le bus de terrain, une E/S digitale ou la touche [Reset]/[Off Reset] sur le LCP).

##### Test fonctionnel diagnostique

   1. Vérifier que l'avertissement 68, Safe Torque Off, et l'alarme 68, Safe Torque Off, n'apparaissent pas lorsque l'alimentation 24 V est raccordée aux bornes 37 et 38.

   2. Retirer l'alimentation 24 V de la borne 37 et vérifier que le LCP affiche l'alarme 188, STO Function Fault, si le LCP est monté. Si le LCP n'est pas monté, vérifier que l'alarme 188 STO Function Fault est enregistrée dans le

      - paramétre 15-30 Journal alarme : code.

   3. Réappliquer l'alimentation 24 V à la borne 37 et vérifier que la réinitialisation de l'alarme est réussie.

   4. Retirer l'alimentation 24 V de la borne 38 et vérifier que le LCP affiche l'alarme 188, STO Function Fault si le LCP est monté. Si le LCP n'est pas monté, vérifier que l'alarme 188 STO Function Fault est enregistrée dans le

      - paramétre 15-30 Journal alarme : code.

   5. Réappliquer l'alimentation 24 V à la borne 38 et vérifier que la réinitialisation de l'alarme est réussie.

- test fonctionnel de base

- test fonctionnel diagnostique.

Lorsque toutes les étapes sont réalisées avec succès, le test fonctionnel est réussi.

##### Test fonctionnel de base

Si la fonction STO n'a pas été utilisée depuis 1 an, réaliser un test fonctionnel de base afin de détecter toute panne ou tout dysfonctionnement de la fonction STO.

1. S'assurer que le paramétre 5-19 Arrêt de sécurité borne 37 est réglé sur *[1] Arrêt sécurité alarme.

2. Ôter la tension 24 V CC aux bornes 37 et 38.

3. Vérifier si le LCP affiche l'alarme 68, Safe Torque Off.

4. Vérifier que le variateur de fréquence arrête l’unité.

5. Vérifier que le moteur est en roue libre et se met complètement à l'arrêt.

6. Créer un signal de démarrage (via le bus de terrain, une E/S digitale ou le LCP) et vérifier que le moteur ne démarre pas.

<span id="page-50"></span>

## 6.5 Caractéristiques techniques de la fonction STO

L'analyse des modes de défaillance, de leurs effets et de l'aide au diagnostic est réalisée d'après les suppositions suivantes :

- Le VLT<sup>®</sup> Midi Drive FC 280 prend 10 % du budget de défaillance complète pour une boucle de sécurité SIL2.

- Les taux de défaillance reposent sur la base de données Siemens SN29500.

- Les taux de défaillance sont constants. Les mécanismes d'usure ne sont pas inclus.

- Pour chaque canal, les composants liés à la sécurité sont considérés de type A avec une tolérance aux défaillances du matériel égale à 0.

- Les niveaux de contrainte sont moyens pour un environnement industriel et la température de service des composants peut aller jusqu'à 85 °C (185 °F).

- Une erreur de sécurité (p. ex. sortie en état de sécurité) est réparée en moins de 8 heures.

- Une sortie de couple nulle correspond à l'état de sécurité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td rowspan="2">Normes de sécurité</td><td>Sécurité des machines</td><td>ISO 13849-1, CEI 62061</td></tr>
<tr><td>Sécurité fonctionnelle</td><td>CEI 61508</td></tr>
<tr><td>Fonction de sécurité</td><td>Safe Torque Oﬀ</td><td>CEI 61800-5-2</td></tr>
<tr><td rowspan="17">Performance de sécurité</td><td colspan="2"><strong>ISO 13849-1</strong></td></tr>
<tr><td>Catégorie</td><td>Cat. 3</td></tr>
<tr><td>Couverture du diagnostic (DC)</td><td>60 % (bas)</td></tr>
<tr><td>Durée moyenne de fonctionnement avant défaillance (MTTFD)</td><td>2 400 ans (haut)</td></tr>
<tr><td>Niveau de performance</td><td>PL d</td></tr>
<tr><td colspan="2"><strong>CEI 61508/CEI 61800-5-2/CEI 62061</strong></td></tr>
<tr><td>Niveau d’intégrité de sécurité</td><td>SIL2</td></tr>
<tr><td>Probabilité de défaillance dangereuse par heure (PFH) (mode à forte sollicitation)</td><td>7.54E-9 (1/h)</td></tr>
<tr><td>Probabilité de défaillance dangereuse à la sollicitation (PFDavg pour PTI = 20 ans) (mode à faible sollicitation)</td><td>6.05E-4</td></tr>
<tr><td rowspan="2">Pourcentage de défaillance en sécurité (SFF)</td><td>Pour les pièces à double canal : &gt; 84 %</td></tr>
<tr><td>Pour les pièces à canal simple : &gt; 99 %</td></tr>
<tr><td rowspan="2">Tolérance aux défaillances du matériel (HFT)</td><td>Pour les pièces à double canal : HFT = 1</td></tr>
<tr><td>Pour les pièces à canal simple : HFT = 0</td></tr>
<tr><td>Intervalle des essais de validité<sup>2)</sup> (PTI)</td><td>20 ans</td></tr>
<tr><td>Défaillance de cause commune (CCF)</td><td>β = 5 % ; βD = 5 %</td></tr>
<tr><td>Intervalle des essais diagnostiques (DTI)</td><td>160 ms</td></tr>
<tr><td>Capacité du système</td><td>SC 2</td></tr>
<tr><td>Temps de réaction<sup>1)</sup></td><td>Temps de réponse de l’entrée à la sortie</td><td>Boîtiers de tailles K1-K3 : 50 ms maximum<br>Boitiers de tailles K4 et K5 : 30 ms maximum</td></tr>
</table>
</div>

**Tableau 6.3 Caractéristiques techniques de la fonction STO**

1) Le temps de réaction est le temps qui s'écoule entre la condition de signal d'entrée qui déclenche la fonction STO et l'arrêt du couple sur le moteur.

2) Pour la procédure des tests de validité, se reporter au chapitre 6.4 Maintenance et service de la fonction STO.

<span id="page-51"></span>
