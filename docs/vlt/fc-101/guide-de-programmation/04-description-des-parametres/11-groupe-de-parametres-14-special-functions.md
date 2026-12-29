# 4.11 Groupe de paramètres 14- Special Functions

## 4.11.1 14-0* Inverter Switching

Paramètres de configuration de la fréquence et du type de commutation.

#### 14-01 Switching Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fréquence de commutation de l’onduleur. Il est possible de minimiser le bruit acoustique du moteur en réglant la fréquence de commutation.

**REMARQUE**

La valeur de la fréquence de sortie du variateur ne peut jamais être supérieure à 1/10<sup>e</sup> de la fréquence de commutation. Régler la fréquence de commutation au paramètre 14-01 Switching Frequency jusqu’à ce que le moteur tourne à son niveau sonore min.

**REMARQUE**

Les fréquences de commutation élevées augmentent la génération de chaleur dans le variateur et peuvent réduire sa durée de vie.

**REMARQUE**

Tous les choix ne sont pas disponibles dans toutes les tailles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Ran3</td><td>Modulation d’impulsions en durée réellement aléatoire 3 kHz (bruit blanc).</td></tr>
<tr><td>[1]</td><td>Ran5</td><td>Modulation d’impulsions en durée réellement aléatoire 5 kHz (bruit blanc).</td></tr>
</table>
</div>

<span id="page-143"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>2.0 kHz</td><td>Sélectionner 2.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[3]</td><td>3.0 kHz</td><td>Sélectionner 3.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[4]</td><td>4.0 kHz</td><td>Sélectionner 4.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[5]</td><td>5.0 kHz</td><td>Sélectionner 5.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[6]</td><td>6.0 kHz</td><td>Sélectionner 6.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[7]</td><td>8.0 kHz</td><td>Sélectionner 8.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[8]</td><td>10.0 kHz</td><td>Sélectionner 10.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[9]</td><td>12.0 kHz</td><td>Sélectionner 12.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
<tr><td>[10]</td><td>16.0 kHz</td><td>Sélectionner 16.0 kHz comme fréquence de commutation de l’onduleur.</td></tr>
</table>
</div>

#### 14-03 Overmodulation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Sélectionner [0] Off afin d’empêcher toute ondulation du couple sur l’arbre moteur.</td></tr>
<tr><td>[1]</td><td>On</td><td>Sélectionner [1] On pour obtenir une tension du bus CC et un couple supplémentaires sur l’arbre moteur.</td></tr>
<tr><td>[3]</td><td>Limit Output Voltage</td><td>La sélection de [3] Limit Output Voltage signifie que la tension<br>du moteur peut être configurée comme la tension du moteur de sortie du variateur.</td></tr>
</table>
</div>

#### 14-07 Dead Time Compensation Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-100)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Niveau de compensation de temps mort appliquée en pourcentage. Un haut niveau (>90 %) optimise la réponse dynamique du moteur. Un niveau compris entre 50 et 90 % convient à la minimisation de l’ondulation du couple moteur et à la dynamique du moteur. Un niveau 0 désactive la compensation du temps mort.

<span id="page-144"></span>

#### 14-08 Damping Gain Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler le coefficient d’amortissement pour la compensation de la tension du bus CC. Voir le paramètre 14-51 DC-Link Voltage Compensation.

#### 14-09 Dead Time Bias Current Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Pour ajouter au signal de détection du courant pour la compensation du temps mort de certains moteurs, définir un signal de polarité (en pourcentage).

## 4.11.2 14-1* Mains Failure

Paramètres de configuration de surveillance et de gestion des défauts réseau.

#### 14-10 Mains Failure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No function</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Configurer l’action du variateur lorsque la tension réseau est inférieure à la limite de tension réseau configurée au paramètre 14-11 Mains Fault Voltage Level.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No function</td></tr>
<tr><td>[1]</td><td>Ctrl. ramp-down</td></tr>
<tr><td>[2]</td><td>Ctrl. ramp-down, trip</td></tr>
<tr><td>[3]</td><td>Coasting</td></tr>
<tr><td>[4]</td><td>Kinetic back-up</td></tr>
<tr><td>[5]</td><td>Kinetic back-up, trip</td></tr>
<tr><td>[6]</td><td>Alarm</td></tr>
<tr><td>[7]</td><td>Kin. back-up, trip w recovery</td></tr>
</table>
</div>

#### 14-11 Mains Fault Voltage Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (100–800 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-145"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir la tension CA à laquelle la fonction sélectionnée au paramètre 14-10 Mains Fault Voltage Level doit être activée.

#### 14-12 Response to Mains Imbalance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Trip</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Un fonctionnement dans des conditions de déséquilibre important réduit la durée de vie du moteur. Les conditions sont considérées comme sévères si le moteur fonctionne continuellement à hauteur de la charge nominale. Si un déséquilibre réseau important est détecté, sélectionner l’une des fonctions disponibles.

**REMARQUE**

La sélection de l’option [2] Disabled peut réduire la durée de vie du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Trip</td><td>Arrête le variateur.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Émet un avertissement.</td></tr>
<tr><td>[2]</td><td>Disabled</td><td>Aucune action.</td></tr>
<tr><td>[3]</td><td>Derate</td><td>Le variateur déclasserait.</td></tr>
</table>
</div>

#### 14-15 Kin. Back-up Trip Recovery Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–60000.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le niveau de récupération après sauvegarde cinétique avec arrêt pour l’application. Ce niveau de récupération correspond à la vitesse minimale du moteur à laquelle le variateur doit accélérer.

## 4.11.3 14-2* Reset Functions

Paramètres de configuration de la gestion du reset automatique, de l’arrêt spécial et du test automatique ou de l’initialisation de la carte de commande.

#### 14-20 Reset Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Manual reset</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Déterminer si le variateur attend un reset manuel ou s’il se réinitialise automatiquement après un arrêt. En mode de reset manuel, appuyer sur [ _Reset_ ] ou utiliser les entrées digitales pour réinitialiser le variateur.

<span id="page-146"></span>

**REMARQUE**

En mode de reset automatique, le moteur peut démarrer sans avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Manual reset</td><td>Sélectionner cette option pour réinitialiser le variateur via [Reset] ou via les entrées digitales.</td></tr>
<tr><td>[1]</td><td>Automatic reset x 1</td><td>Sélectionner cette option pour effectuer un reset automatique après un arrêt.</td></tr>
<tr><td>[2]</td><td>Automatic reset x 2</td><td>Sélectionner cette option pour effectuer entre deux resets automatiques après un arrêt.</td></tr>
<tr><td>[3]</td><td>Automatic reset x 3</td><td>Sélectionner cette option pour effectuer entre trois resets automatiques après un arrêt.</td></tr>
<tr><td>[4]</td><td>Automatic reset x 4</td><td>Sélectionner cette option pour effectuer entre quatre resets automatiques après un arrêt.</td></tr>
<tr><td>[5]</td><td>Automatic reset x 5</td><td>Sélectionner cette option pour effectuer entre cinq resets automatiques après un arrêt.</td></tr>
<tr><td>[6]</td><td>Automatic reset x 6</td><td>Sélectionner cette option pour effectuer entre six resets automatiques après un arrêt.</td></tr>
<tr><td>[7]</td><td>Automatic reset x 7</td><td>Sélectionner cette option pour effectuer entre sept resets automatiques après un arrêt.</td></tr>
<tr><td>[8]</td><td>Automatic reset x 8</td><td>Sélectionner cette option pour effectuer entre huit resets automatiques après un arrêt.</td></tr>
<tr><td>[9]</td><td>Automatic reset x 9</td><td>Sélectionner cette option pour effectuer entre neuf resets automatiques après un arrêt.</td></tr>
<tr><td>[10]</td><td>Automatic reset x 10</td><td>Sélectionner cette option pour effectuer entre 10 resets automatiques après un arrêt.</td></tr>
<tr><td>[11]</td><td>Automatic reset x 15</td><td>Sélectionner cette option pour effectuer entre 15 resets automatiques après un arrêt.</td></tr>
<tr><td>[12]</td><td>Automatic reset x 20</td><td>Sélectionner cette option pour effectuer entre 20 resets automatiques après un arrêt.</td></tr>
<tr><td>[13]</td><td>Infinite auto reset</td><td>Sélectionner cette option pour un reset continu après un arrêt.</td></tr>
</table>
</div>

#### 14-21 Automatic Restart Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–600 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Pour démarrer le mode de reset automatique, saisir l’intervalle de temps depuis l’arrêt. Ce paramètre est actif lorsque le paramètre 14-20 Reset Mode est réglé sur [1] - [13] Automatic reset.

|**REMARQUE**|
|---|

Il est impossible de régler une valeur de 0 s lorsque le paramètre 14-20 Reset Mode est réglé sur l’option [13] Infinite auto reset.

<span id="page-147"></span>

#### 14-22 Operation Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Normal operation</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Pour revenir aux valeurs par défaut pour tous les paramètres, sélectionner [2] Initialization.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal operation</td><td>Sélectionner cette option pour le fonctionnement normal du variateur avec le moteur dans l’application sélectionnée.</td></tr>
<tr><td>[2]</td><td>Initialization</td><td>Sélectionner cette option pour réinitialiser toutes les valeurs<br>des paramètres aux réglages par défaut, sauf les paramètres de communication bus, le groupe de paramètres 15-0* Operating Data, et le groupe de paramètres 15-3* Alarm Log. Le variateur se réinitialise à la prochaine mise sous tension. Le paramètre 14-22 Operation Mode revient également au réglage par défaut [0] Normal operation.</td></tr>
</table>
</div>

#### 14-23 Typecode Setting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–255), tableau [21]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Réservé à l’intervention.

#### 14-24 Trip Delay at Current Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>60 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–60 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le retard d’arrêt de la limite de courant en s. Un avertissement se déclenche lorsque le courant de sortie atteint la limite de courant (paramètre 4-18 Current Limit). Si l’avertissement de limite de courant est présent en permanence pour la période spécifiée dans ce paramètre, le variateur s’arrête. Pour que le variateur fonctionne en permanence dans la limite de courant sans s’arrêter, régler le paramètre sur 60 s. La surveillance thermique du variateur reste active.

#### 14-27 Action At Inverter Fault

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Warning</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner comment le variateur agit en cas de surtension, surcourant, court-circuit ou erreurs de mise à la terre.

<span id="page-148"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Trip</td><td>Désactiver les filtres de protection et arrêter au 1er défaut.</td></tr>
<tr><td>[1]*</td><td>Warning</td><td>Exécuter les filtres de protection normalement.</td></tr>
</table>
</div>

#### 14-28 Production Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No action</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

##### Réservé à l’intervention.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No action</td></tr>
<tr><td>[1]</td><td>Service reset</td></tr>
<tr><td>[3]</td><td>Software reset</td></tr>
</table>
</div>

#### 14-29 Service Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–0x7FFFFFFF)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

##### Réservé à l’intervention.

## 4.11.4 14-3* Current Limit Ctrl.

Paramètres de configuration du contrôleur de limite de courant, qui est activé lorsque le courant du moteur dépasse les limites de courant prédéfinies (voir le paramètre 4-18 Current Limit). Ces paramètres sont utilisés pour réduire le couple aussi vite que possible sans perdre le contrôle du moteur.

#### 14-30 Current Lim Ctrl, Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–500%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le gain proportionnel du contrôleur de limite de courant. Plus la valeur est élevée, plus le contrôleur réagit rapidement. Un réglage trop élevé entraîne une instabilité du contrôleur.

#### 14-31 Current Lim Ctrl, Integration Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.002–2.000 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-149"></span>

Contrôler le temps d’intégration du contrôleur de limite de courant. En lui donnant une valeur plus faible, cela le fait réagir plus vite. Une valeur trop faible entraîne une instabilité du contrôleur.

#### 14-32 Current Lim Ctrl, Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (1.0–100.0 ms)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler constante de tps pour filtre passe-bas du contrôleur de limite de courant. Une période plus courte permet au contrôleur de réagir plus vite aux variations de courant.

## 4.11.5 14-4* Energy Optimising

Paramètres d’adaptation du niveau d’optimisation de l’énergie en mode Couple variable (VT) et Optimisation automatique de l’énergie (AEO). L’optimisation automatique de l’énergie est active uniquement si le paramètre 1-03 Torque Characteristics est réglé sur [3] Auto Energy Optim.

#### 14-40 VT Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>90%</td><td><strong>Type de paramètre :</strong></td><td>Plage (40–90%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir le niveau de magnétisation du moteur à faible vitesse. Les valeurs faibles réduisent les pertes d’énergie dans le moteur, mais également la capacité de charge.

#### 14-41 AEO Minimum Magnetization

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>40%</td><td><strong>Type de paramètre :</strong></td><td>Plage (10–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la magnétisation minimale autorisée pour l’AEO. Les valeurs faibles réduisent les pertes d’énergie dans le moteur, mais également la résistance aux changements soudains de charge.

## 4.11.6 14-5* Environment

Ces paramètres contribuent au fonctionnement du variateur dans des conditions environnementales spéciales.

#### 14-50 RFI Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] On</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Ce paramètre est uniquement valide pour les coffrets de taille H6–H10 et I6–I8 du variateur.

<span id="page-150"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Sélectionner [0] Off uniquement lorsque le variateur est alimenté par une source réseau isolée (réseau IT). Dans ce mode, les condensateurs internes du filtre RFI entre le châssis et le circuit du filtre RFI sont coupés pour réduire les courants à effet de masse.</td></tr>
<tr><td>[1]*</td><td>On</td><td>Sélectionner [1] On pour s’assurer que le variateur est conforme aux normes CEM.</td></tr>
</table>
</div>

#### 14-51 DC-Link Voltage Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] On</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Activer la compensation du bus CC pour réduire les ondulations dans la tension du bus CC (recommandé pour la plupart des applications).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>Off</td></tr>
<tr><td>[1]*</td><td>On</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>14-52 Fan Control</strong></th><th></th><th></th><th></th></tr>
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de sélectionner le mode d’exploitation de la commande du ventilateur. Le bruit acoustique du variateur est différent lors d’un fonctionnement à charge lourde (haute température du radiateur) et à charge légère ou en mode veille.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Auto</td><td>Le ventilateur fonctionne à pleine vitesse pendant une courte durée, puis règle automatiquement la vitesse en fonction de la charge et de la température ambiante. Le ventilateur fonctionne également à la vitesse minimum même si la référence est de 0 Hz en raison de la chaleur générée par l’IGBT. Le ventilateur s’arrête si la fonction de mode veille est activée. Il s’agit du réglage par défaut pour tous les variateurs, sauf les coffrets de taille H1.</td></tr>
<tr><td>[4]</td><td>Auto Low Temp Env.</td><td>Le variateur fonctionne dans des environnements à basse température sans déclencher l’avertissement de basse température. Le ventilateur ne démarre pas à pleine charge. Uniquement valable pour les coffrets de taille H6–H10 et I6–I8.</td></tr>
<tr><td>[5]</td><td>Constant-on mode</td><td>Pour tester le ventilateur sur site ou si le ventilateur doit fonctionner constamment à une vitesse de 100 %. Uniquement valable pour les coffrets de taille H1–H5 et I2–I4.</td></tr>
</table>
</div>

<span id="page-151"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Mode arrêt constant</td><td>Si le refroidissement par convection est suffisant ou si le variateur est monté sur un panneau de démonstration, d’exhibition, etc.<br>Le variateur s’arrête en cas de surtempérature du radiateur si sa charge est supérieure à la charge autorisée par le refroidissement par convection. Uniquement valable pour les coffrets de taille H1– H5 et I2–I4.</td></tr>
<tr><td>[7]</td><td>On-when-Inverter-is-on-else-off Mode</td><td>Le ventilateur fonctionne à vitesse maximum en mode Hand on ou si la référence est supérieure à 0 Hz. Le ventilateur s’arrête si<br>le mode veille est actif. Il s’agit du réglage par défaut pour les coffrets de taille H1 uniquement, mais il peut également être sélectionné pour les coffrets de taille H2–H5 et I2–I4.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>14-53 Fan Monitor</strong></th><th></th><th></th><th></th></tr>
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner comment le variateur doit réagir en cas de défaut du ventilateur. Ce paramètre est uniquement valide pour les coffrets de taille H6–H10 et I6–I8 du variateur.

![](../_img/p0151-04.png){width=366px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td></tr>
<tr><td>[1]</td><td>Warning</td></tr>
<tr><td>[2]</td><td>Trip</td></tr>
</table>
</div>

![](../_img/p0151-06.png){width=364px}

#### 14-55 Output Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No Filter</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Sélectionner le type de filtre de sortie connecté. Ce paramètre est uniquement valide pour les coffrets de taille H6–H10 et I6–I8 du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No Filter</td><td>Aucun filtre sélectionné.</td></tr>
<tr><td>[1]</td><td>Sine-wave filter</td><td>Compatibilité avec les versions antérieures uniquement.</td></tr>
<tr><td>[3]</td><td>Sine-wave filter with Feedback</td><td>Filtre sinus avec retour sélectionné.</td></tr>
<tr><td>[4]</td><td>dv/dt</td><td>Filtre dv/dt sélectionné.</td></tr>
</table>
</div>

## 4.11.7 14-6* Auto Derate

Groupe de paramètres pour configurer le déclassement automatique en fonction de la fréquence de sortie du variateur.

<span id="page-152"></span>

#### 14-61 Function at Inverter Overload

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Trip</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Si le variateur émet un avertissement de surcharge d’onduleur, choisir entre continuer et probablement arrêter le variateur ou déclasser le courant de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Trip</td></tr>
<tr><td>[1]</td><td>Derate</td></tr>
</table>
</div>

#### 14-63 Min Switch Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2] 2.0 kHz</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0152-07.png){width=366px}

Régler la fréq. de commutat° min. permise par l’applicat°.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[2]*</td><td>2.0 kHz</td></tr>
<tr><td>[3]</td><td>3.0 kHz</td></tr>
<tr><td>[4]</td><td>4.0 kHz</td></tr>
<tr><td>[5]</td><td>5.0 kHz</td></tr>
<tr><td>[6]</td><td>6.0 kHz</td></tr>
<tr><td>[7]</td><td>8.0 kHz</td></tr>
<tr><td>[8]</td><td>10.0 kHz</td></tr>
<tr><td>[9]</td><td>12.0 kHz</td></tr>
<tr><td>[10]</td><td>16.0 kHz</td></tr>
</table>
</div>

![](../_img/p0152-10.png){width=364px}

#### 14-64 Dead Time Compensation Zero Current Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Disabled</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Si un câble moteur long est utilisé, régler le paramètre sur [1] Enabled pour minimiser l’ondulation du couple moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td></tr>
<tr><td>[1]</td><td>Enabled</td></tr>
</table>
</div>

<span id="page-153"></span>

#### 14-65 Speed Derate Dead Time Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (20–1000 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Le niveau de compensation du temps mort est réduit linéairement du niveau maximal de la fréquence de sortie, défini au paramètre 14-07 Dead Time Compensation Level au niveau minimal de la fréquence de sortie, défini dans ce paramètre.

## 4.11.8 14-9* Fault Settings

Le groupe de paramètres pour les réglages personnalisés des pannes.

#### 14-90 Fault Level

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Trip lock</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [32]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Utiliser ce paramètre pour personnaliser les niveaux de panne. Seul l’indice 7, signe de pannes de surcourant, est pris en charge.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]*</td><td>Trip lock</td><td>L’alarme est réglée sur le niveau d’alarme verrouillée.</td></tr>
<tr><td>[4]</td><td>Trip w. delayed reset</td><td>L’alarme est configurée en alarme d’arrêt, pouvant être réinitialisée après une temporisation. Par exemple, si une alarme de surcourant est définie sur cette option, elle peut être réinitialisée 3 minutes après le signalement de l’alarme.</td></tr>
<tr><td>[5]</td><td>Fly start</td><td>Le variateur essaie de rattraper un moteur qui tourne à vide lors du démarrage. Si cette option est sélectionnée, le paramètre 1-73 Flying Start est réglé sur [1] Enabled.</td></tr>
</table>
</div>
