# 6.34 Groupe de paramètres 45- Condition Based Monitoring

## 6.34.1 45-0* Cockpit: Monitor

Utiliser ce groupe de paramètres pour activer la surveillance conditionnelle, définir les unités, le calcul de la référence et les sources d’entrée, et afficher l’état de la référence et la progression.

#### 45-00 Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-665"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Définir le type de niveau de notification et activer la surveillance du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>La notification est désactivée.</td></tr>
<tr><td>[1]</td><td>Avertissement</td><td>Des notifications d’avertissement sont déclenchées.</td></tr>
<tr><td>[2]</td><td>Alarm &amp; warning</td><td>Les notifications d’alarme et d’avertissement sont déclenchées.</td></tr>
</table>
</div>

**Tableau 56: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-00.0</td><td>Sélectionner l’option requise pour activer la surveillance de l’enroulement du stator.</td></tr>
<tr><td>45-00.1</td><td>Sélectionner l’option requise pour activer l’enveloppe de charge</td></tr>
<tr><td>45-00.2</td><td>Sélectionner l’option requise pour activer la vibration du capteur 1.</td></tr>
<tr><td>45-00.3</td><td>Sélectionner l’option requise pour activer la vibration du capteur 2.</td></tr>
</table>
</div>

#### 45-01 Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Régler le paramètre pour afficher l’état de surveillance actuel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>L’état est désactivé.</td></tr>
<tr><td>[1]</td><td>Actif</td><td>Affiche l’état de surveillance actuel.</td></tr>
<tr><td>[2]</td><td>Waiting for baseline</td><td>Un calcul de la référence est en cours.</td></tr>
<tr><td>[3]</td><td>On - while baseline</td><td></td></tr>
</table>
</div>

#### 45-02 Start Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [6]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique la date et l’heure de démarrage de la fonction de surveillance.

#### 45-03 Stop Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [6]</td></tr>
</table>
</div>

<span id="page-666"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique la date et l’heure d’arrêt de la fonction de surveillance.

#### 45-09 Readout Setting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Actual</td><td>Type de paramètre :</td><td>Option, tableau [6]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir le réglage d’affichage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Actual</td><td></td></tr>
<tr><td>[1]</td><td>Actual rel. To S1 High</td><td></td></tr>
<tr><td>[2]</td><td>Actual rel. To S2 High</td><td></td></tr>
<tr><td>[3]</td><td>Actual rel. To Alarm High</td><td></td></tr>
<tr><td>[4]</td><td>Actual rel. To S1 Low (Only For Load)</td><td></td></tr>
<tr><td>[5]</td><td>Actual rel. To S2 Low (Only For Load)</td><td></td></tr>
<tr><td>[6]</td><td>Actual rel. To Alarm Low (Only For Load)</td><td></td></tr>
</table>
</div>

**Tableau 57: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-00.0</td><td>Sélectionner l’option requise pour activer la surveillance de l’enroulement du stator.</td></tr>
<tr><td>45-00.1</td><td>Sélectionner l’option requise pour activer l’enveloppe de charge</td></tr>
<tr><td>45-00.2</td><td>Sélectionner l’option requise pour activer la vibration du capteur 1.</td></tr>
<tr><td>45-00.3</td><td>Sélectionner l’option requise pour activer la vibration du capteur 2.</td></tr>
</table>
</div>

## 6.34.2 45-1* Cockpit: Actl Status

Utiliser les paramètres de ce groupe pour comparer les valeurs surveillées réelles à tous les seuils à la vitesse de sortie du moteur actuelle.

#### 45-10 Alarm High Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 655,35 %, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite de seuil maximale. Le variateur déclenche une notification lorsque la limite de seuil est dépassée.

<span id="page-667"></span>

**Tableau 58: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-10.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-10.1</td><td>Enroulement du stator actif</td></tr>
<tr><td>45-10.2</td><td>Charge d’enroulement du stator</td></tr>
<tr><td>45-10.3</td><td>Enveloppe de charge</td></tr>
<tr><td>45-10.4</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-10.5</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-11 Warning S2 High Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 655,35 %, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite de seuil maximum pour un avertissement de niveau 2 pour l’indice. Le variateur déclenche une notification d’avertissement lorsque la limite de seuil est dépassée.

**Tableau 59: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-11.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-11.1</td><td>Enroulement du stator actif</td></tr>
<tr><td>45-11.2</td><td>Charge d’enroulement du stator</td></tr>
<tr><td>45-11.3</td><td>Enveloppe de charge</td></tr>
<tr><td>45-11.4</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-11.5</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

45-12 Warning S1 High Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 655,35 %, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite de seuil maximum pour un avertissement de niveau 1 dans l’indice de paramètre. Le variateur déclenche une notification d’avertissement lorsque la limite de seuil est dépassée. La saisie d’une valeur dans le paramètre indique une limite de seuil spécifiée par l’utilisateur.

**Tableau 60: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-12.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-12.1</td><td>Enroulement du stator actif</td></tr>
<tr><td>45-12.2</td><td>Charge d’enroulement du stator</td></tr>
</table>
</div>

<span id="page-668"></span>

**Tableau 60: Indice de paramètre -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>45-12.3</td><td>Enveloppe de charge</td></tr>
<tr><td>45-12.4</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-12.5</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-13 Actual Monitor Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 655,35 %, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique la valeur actuelle du signal sélectionné.

**Tableau 61: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-13.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-13.1</td><td>Enroulement du stator actif</td></tr>
<tr><td>45-13.2</td><td>Charge d’enroulement du stator</td></tr>
<tr><td>45-13.3</td><td>Enveloppe de charge</td></tr>
<tr><td>45-13.4</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-13.5</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-14 Warning S1 Low Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 655,35 %, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite de seuil minimum pour la notification d’avertissement de niveau 1 dans l’indice de paramètre. Le variateur déclenche une notification lorsque la valeur surveillée réelle chute en dessous de la limite de seuil minimum.

**Tableau 62: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-14.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-14.1</td><td>Enroulement du stator actif</td></tr>
<tr><td>45-14.2</td><td>Charge d’enroulement du stator</td></tr>
<tr><td>45-14.3</td><td>Enveloppe de charge</td></tr>
<tr><td>45-14.4</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-14.5</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-15 Warning S2 Low Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 655,35 %, tableau [8]</td></tr>
</table>
</div>

<span id="page-669"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite de seuil minimum pour la notification d’avertissement de niveau 2 dans l’indice de paramètre. Le variateur déclenche une notification d’avertissement de niveau 2 lorsque la valeur surveillée réelle chute en dessous de la limite de seuil spécifiée dans le paramètre.

**Tableau 63: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-15.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-15.1</td><td>Enroulement du stator actif</td></tr>
<tr><td>45-15.2</td><td>Charge d’enroulement du stator</td></tr>
<tr><td>45-15.3</td><td>Enveloppe de charge</td></tr>
<tr><td>45-15.4</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-15.5</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-16 Alarm Low Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 655,35 %, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la limite de seuil minimum dans l’indice de paramètre. Le variateur déclenche une notification d’alarme lorsque la valeur réelle chute en dessous de la limite de seuil minimum.

**Tableau 64: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-16.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-16.1</td><td>Enroulement du stator actif</td></tr>
<tr><td>45-16.2</td><td>Charge d’enroulement du stator</td></tr>
<tr><td>45-16.3</td><td>Enveloppe de charge</td></tr>
<tr><td>45-16.4</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-16.5</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

## 6.34.3 45-2* Baseline Settings

Utiliser les paramètres de ce groupe pour configurer le mode de capture des données de référence.

#### 45-20 Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0669-14.png){width=720px}

<span id="page-670"></span>

Utiliser le paramètre pour sélectionner le type de calcul de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Le type de calcul de référence n’est pas défini.</td></tr>
<tr><td>[1]</td><td>Baseline Run</td><td>Sélectionner l’option lorsque l’application peut fonctionner de<br>la vitesse minimale à la vitesse maximale en un seul balayage. Lorsque cette option est activée, la fonction de surveillance conditionnelle définit les points de vitesse. Une fois le calcul de la référence terminé, le moteur effectue une rampe de décélération jusqu’à 0. L’option peut uniquement fonctionner lorsque le mode Hand on est réglé via le panneau de commande.</td></tr>
<tr><td>[2]</td><td>Online Baseline</td><td>Sélectionner l’option dans les applications où l’exécution de référence ne peut pas être utilisée. Dans ce type de calcul de la référence, le variateur est contrôlé par la référence de l’application et les points de vitesse sont enregistrés pendant la durée spécifiée au paramètre 45-24 Duration. L’option peut uniquement fonctionner lorsque le mode Auto on est réglé via le panneau de commande.</td></tr>
</table>
</div>

#### 45-21 Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Non démarré</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique l’état actuel du calcul de la référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0]*</td><td>Non démarré</td><td></td><td></td></tr>
<tr><td>[1]</td><td>Baseline run running</td><td></td><td></td></tr>
<tr><td>[2]</td><td>Online baseline running</td><td></td><td></td></tr>
<tr><td>[3]</td><td>Baseline completed</td><td></td><td></td></tr>
<tr><td>[4]</td><td>Baseline failed</td><td></td><td></td></tr>
<tr><td>[5]</td><td>Online inadequate data</td><td></td><td></td></tr>
<tr><td>45-22 Progress</td><td></td><td></td><td></td></tr>
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche la progression du calcul de la référence. 0 % indique que le calcul de la référence n’a pas démarré et 100 % indique qu’il est terminé.

<span id="page-671"></span>

#### 45-23 Baseline Result Info

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la sélection requise pour la référence pendant le cycle de référence et la référence en ligne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>Baseline run OFF</td><td></td></tr>
<tr><td>[2]</td><td>Reverse direction</td><td></td></tr>
<tr><td>[3]</td><td>Speed limit exceeded</td><td></td></tr>
<tr><td>[4]</td><td>Speed diff low</td><td></td></tr>
<tr><td>[5]</td><td>Step ramp timeout</td><td></td></tr>
<tr><td>[6]</td><td>Stator supply imbalance</td><td></td></tr>
<tr><td>[7]</td><td>Online baseline OFF</td><td></td></tr>
<tr><td>[8]</td><td>Online baseline count limit</td><td></td></tr>
<tr><td>[9]</td><td>Not allowed - motor running</td><td></td></tr>
</table>
</div>

#### 45-24 Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner une durée appropriée pour le calcul de la référence. Si aucune valeur n’est sélectionnée, le système utilise par défaut 2 minutes pour le cycle de référence et 1 heure pour le cycle de référence en ligne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>1 min</td><td></td></tr>
<tr><td>[1]</td><td>2 mins</td><td></td></tr>
<tr><td>[3]</td><td>4 mins</td><td></td></tr>
<tr><td>[6]</td><td>10 mins</td><td></td></tr>
<tr><td>[9]</td><td>30 mins</td><td></td></tr>
<tr><td>[13]</td><td>1 heure</td><td></td></tr>
<tr><td>[16]</td><td>2 hours</td><td></td></tr>
<tr><td>[19]</td><td>4 hours</td><td></td></tr>
<tr><td>[23]</td><td>8 hours</td><td></td></tr>
<tr><td>[27]</td><td>1 day</td><td></td></tr>
<tr><td>[30]</td><td>2 days</td><td></td></tr>
</table>
</div>

![](../_img/p0671-09.png){width=720px}

<span id="page-672"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[33]</td><td>5 days</td><td></td></tr>
<tr><td>[36]</td><td>1 week</td><td></td></tr>
<tr><td>[40]</td><td>2 weeks</td><td></td></tr>
<tr><td>[43]</td><td>1 month</td><td></td></tr>
<tr><td>[46]</td><td>2 months</td><td></td></tr>
<tr><td>[49]</td><td>4 months</td><td></td></tr>
<tr><td>[52]</td><td>6 months</td><td></td></tr>
</table>
</div>

#### 45-25 Online Speed Band

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5 %</td><td>Type de paramètre :</td><td>Plage, 0 à 5 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir un intervalle permettant de capturer les données de référence pour différents points de vitesse lorsque la vitesse du variateur se situe dans la plage de pourcentage spécifiée. Le réglage du paramètre augmente les chances de capturer tous les points de vitesse en mode de référence en ligne.

#### 45-26 Min. Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 35700 [tr/min]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir la vitesse minimale du variateur pour démarrer les fonctions de surveillance conditionnelle. Veiller à définir une valeur supérieure à la vitesse limite minimale du moteur. La limite minimale de la vitesse du moteur correspond au réglage du paramètre 4-11 Vit. mot., limite infér. [tr/min]]. Pour plus d’informations, se reporter au guide de programmation du variateur.

#### 45-27 Max. Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 100 à 35700 [tr/min]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir la vitesse maximale du variateur pour les fonctions de surveillance conditionnelle. Le réglage de la vitesse minimale et maximale définit la plage de vitesse pour que les fonctions de surveillance conditionnelle soient performantes. Veiller à définir une valeur qui ne dépasse pas la limite maximale de vitesse du moteur. La limite maximale de la vitesse du moteur correspond au réglage du paramètre 4-13 Vit.mot., limite supér. [tr/min]. Pour plus d’informations, se reporter au guide de programmation du variateur.

#### 45-28 Speed Points

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, par. 45-26 à par. 45-27, tableau [20]</td></tr>
</table>
</div>

<span id="page-673"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Affiche les points de vitesse de référence calculés dans la plage définie au paramètre 45-26 Min. Speed et paramètre 45-27 Max. speed.

## 6.34.4 45-3* Threshold Config.

#### 45-30 Baseline Statistics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[3] Mean ± 3 standard deviation</td><td>Type de paramètre :</td><td>Option, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le type de données statistiques de référence pour visualiser les limites de seuil calculé pour chaque indice de paramètre. Le seuil calculé est utilisé à des fins de surveillance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>Mean</td><td>La moyenne des données de référence est affichée.</td></tr>
<tr><td>[2]</td><td>Maximum/minimum</td><td>Le maximum et le minimum des données de référence sont affichés.</td></tr>
<tr><td>[3]*</td><td>Mean +/- 3 standard deviation</td><td>L’écart moyen à +/-3 écarts types des données de référence est affiché.</td></tr>
</table>
</div>

**Tableau 65: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-30.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-30.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-30.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-30.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-31 Warning Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Offset</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner un mode pour définir la limite de seuil pour les avertissements.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Absolute</td><td>La valeur absolue est considérée comme une limite de seuil.</td></tr>
<tr><td>[1]*</td><td>Offset</td><td>Calcule le seuil en tant que somme des données de référence calculées et des valeurs de décalage.</td></tr>
<tr><td>[2]</td><td>Factor</td><td>Calcule le seuil en tant que données de référence x facteur.</td></tr>
</table>
</div>

![](../_img/p0673-14.png){width=720px}

<span id="page-674"></span>

Les valeurs peuvent être spécifiées au paramètre 45-34 Warning S2 High, au paramètre 45-35 Warning S1 High, au paramètre 45-36 Warning S1 Low, et au paramètre 45-37 Warning S2 Low. Par exemple, si [0] Absolute est sélectionné, une valeur d’avertissement S2 basse de 200 et une valeur d’avertissement S1 haute de 300, la limite de seuil pour le niveau d’avertissement 2 est comprise entre 200 et 300.

**Tableau 66: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-31.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-31.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-31.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-31.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-32 Alarm Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner un mode pour définir les limites de seuil pour les alarmes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Absolute</td><td>La valeur absolue est considérée comme un seuil.</td></tr>
<tr><td>[1]</td><td>Offset</td><td>Calcule le seuil en tant que somme des données de référence calculées et des valeurs de décalage.</td></tr>
<tr><td>[2]</td><td>Factor</td><td>Calcule le seuil en tant que données de référence * facteur.</td></tr>
</table>
</div>

Les valeurs peuvent être spécifiées au paramètre 45-33 Alarm High et au paramètre 45-38 Alarm Low. Par exemple, si [0] Absolute est sélectionné, avec une valeur d’alarme basse de 200 et une valeur d’alarme haute de 300, la limite de seuil pour les alarmes est comprise entre 200 et 300.

**Tableau 67: Indice de paramètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-32.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-32.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-32.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-32.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-33 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de seuil pour la notification d’alarme haute. En fonction du type de mode d’alarme sélectionné par l’utilisateur, un seuil d’alarme élevé est calculé.

<span id="page-675"></span>

**Tableau 68: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-33.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-33.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-33.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-33.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-34 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement haut S2. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S2 haut est calculé.

**Tableau 69: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-34.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-34.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-34.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-34.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-35 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement haut S1. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S1 haut est calculé.

**Tableau 70: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-35.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-35.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-35.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-35.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

#### 45-36 Warning S1 Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
</table>
</div>

![](../_img/p0675-15.png){width=720px}

<span id="page-676"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement bas S1. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S1 bas est calculé.

**Tableau 71: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-36.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-36.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-36.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-36.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

### 45-37 Warning S2 Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement bas S2. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S2 bas est calculé.

**Tableau 72: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-37.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-37.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-37.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-37.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

### 45-38 Alarm Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de seuil pour le calcul d’une notification d’alarme basse. En fonction du type de mode d’alarme sélectionné, un seuil d’alarme bas est calculé.

**Tableau 73: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-38.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-38.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-38.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-38.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

<span id="page-677"></span>

### 45-39 Online Baseline Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>2</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir les minutes pendant lesquelles les valeurs surveillées sont capturées pour un point de vitesse pendant la génération de la référence. Les points de vitesse sont capturés pour différents types de surveillance conditionnelle pendant les minutes spécifiées dans ce paramètre.

**Tableau 74: Options**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-39.0</td><td>Enroulement du stator</td></tr>
<tr><td>45-39.1</td><td>Enveloppe de charge</td></tr>
<tr><td>45-39.2</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-39.3</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

### 45-40 Extend Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>1,00f</td><td>Type de paramètre :</td><td>Plage, 0,05 à 5,00f, tableau [6]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Dans ce paramètre, tenir compte du facteur étendu requis pour définir la génération de seuil étendue via le paramètre 45-45 Threshold Generation.

## 6.34.5 45-4* Threshold Generation

Les paramètres de ce groupe de paramètres prennent en charge la génération des seuils du CBM.

### 45-45 Threshold Generation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Sans objet.</td></tr>
<tr><td>[1]</td><td>Generate now</td><td>Sur la base des sélections, le seuil pour toutes les fonctions est généré à partir des données de référence réelles.</td></tr>
<tr><td>[2]</td><td>Auto generate</td><td>Sans objet.</td></tr>
<tr><td>[3]</td><td>Generate now - previous</td><td>Sur la base des sélections, le seuil pour toutes les fonctions est généré à partir des données de référence précédentes.</td></tr>
</table>
</div>

<span id="page-678"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Gen. now - stator</td><td>Sur la base des sélections, le seuil du stator est généré à partir des données de référence réelles.</td></tr>
<tr><td>[5]</td><td>Gen. now - load</td><td>Sur la base des sélections, le seuil de charge est généré à partir des données de référence réelles.</td></tr>
<tr><td>[6]</td><td>Gen. now - sensor 1</td><td>Sur la base des sélections, le seuil du capteur 1 est généré à partir des données de référence réelles.</td></tr>
<tr><td>[7]</td><td>Gen. now - sensor 2</td><td>Sur la base des sélections, le seuil du capteur 2 est généré à partir des données de référence réelles.</td></tr>
<tr><td>[8]</td><td>Gen. now - sensor 3</td><td>Sur la base des sélections, le seuil du capteur 3 est généré à partir des données de référence réelles.</td></tr>
<tr><td>[9]</td><td>Gen. now - sensor 4</td><td>Sur la base des sélections, le seuil du capteur 4 est généré à partir des données de référence réelles.</td></tr>
<tr><td>[10]</td><td>Extended auto gen.</td><td></td></tr>
</table>
</div>

### 45-46 Threshold Limits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Limits OK</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Effacer l’avertissement de limite de seuil lorsque le seuil est à un niveau acceptable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Limits OK</td><td></td></tr>
<tr><td>[1]</td><td>Limits Exceeded</td><td></td></tr>
</table>
</div>

## 6.34.6 45-5* Sensor Config.

Sélectionner l’entrée analogique pour la configuration du capteur et de l’unité.

### 45-50 Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner une source d’entrée analogique pour recevoir les signaux du capteur. La mise à l’échelle des entrées analogiques s’effectue comme défini au _groupe de paramètres 6-** E/S ana_ . Pour plus d’informations sur le _groupe de paramètres 6-** E/S ana._ , se reporter au guide de programmation du variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
</table>
</div>

![](../_img/p0678-12.png){width=701px}

<span id="page-679"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Entrée ANA X30/11</td><td></td></tr>
<tr><td>[4]</td><td>Entrée ANA X30/12</td><td></td></tr>
<tr><td>[5]</td><td>Entrée ANA X42/1</td><td></td></tr>
<tr><td>[6]</td><td>Entrée ANA X42/3</td><td></td></tr>
<tr><td>[7]</td><td>Entrée ANA X42/5</td><td></td></tr>
<tr><td>[8]</td><td>Entrée ANA X48/2</td><td></td></tr>
<tr><td>[9]</td><td>Entrée ANA X49/1</td><td></td></tr>
<tr><td>[10]</td><td>Entrée ANA X49/3</td><td></td></tr>
<tr><td>[11]</td><td>Entrée ANA X49/5</td><td></td></tr>
</table>
</div>

**Tableau 75: Option**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID du paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-50.0</td><td>Vibration du capteur 1</td></tr>
<tr><td>45-50.1</td><td>Vibration du capteur 2</td></tr>
</table>
</div>

### 45-51 Sensor 1 Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser le paramètre pour définir l’unité des signaux de surveillance du capteur. L’unité est indiquée sur le capteur de vibrations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>mm/s</td><td></td></tr>
<tr><td>[2]</td><td>inch/s</td><td></td></tr>
<tr><td>[3]</td><td>m/s2</td><td></td></tr>
<tr><td>[4]</td><td>g</td><td></td></tr>
<tr><td>[5]</td><td>bar</td><td></td></tr>
<tr><td>[6]</td><td>psi</td><td></td></tr>
<tr><td>[7]</td><td>Pa</td><td></td></tr>
<tr><td>[8]</td><td>kPa</td><td></td></tr>
<tr><td>[9]</td><td>MPa</td><td></td></tr>
<tr><td>[10]</td><td>kg/cm2</td><td></td></tr>
<tr><td>[11]</td><td>inHg</td><td></td></tr>
<tr><td>[12]</td><td>m3/h</td><td></td></tr>
<tr><td>[13]</td><td>US gpm</td><td></td></tr>
</table>
</div>

<span id="page-680"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[14]</td><td>l/h</td><td></td></tr>
<tr><td>[15]</td><td>cfm</td><td></td></tr>
</table>
</div>

### 45-52 Sensor Name

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 20, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[12]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir un nom pour le capteur.

## 6.34.7 45-6* Stator Res. Setting

### 45-60 Active Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>2 %</td><td>Type de paramètre :</td><td>0 à 100 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour activer le contrôle du déséquilibre de l’alimentation de la région de résonance. Saisir la valeur de décalage du seuil à partir des données de référence.

### 45-61 Load Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Absolute</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Absolute</td><td>La valeur absolue spécifiée au paramètre 45-33 Alarm High est considérée comme le seuil de notification.</td></tr>
<tr><td>[1]</td><td>Offset</td><td>Le seuil de notification est la somme des données de référence calculées et des valeurs de décalage spécifiées du paramètre 45-33 au paramètre 45-38.</td></tr>
<tr><td>[2]</td><td>Factor</td><td>Les limites de seuil sont calculées en tant que données de référence * valeur de facteur spécifiée du paramètre 45-33 au paramètre 45-38.</td></tr>
</table>
</div>

### 45-62 Load Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 200 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
</table>
</div>

<span id="page-681"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

### 45-63 Imbalance Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,50 %</td><td>Type de paramètre :</td><td>Plage, 0,05 à 10 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

### 45-64 Imbalance Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique la valeur réelle du déséquilibre de l’alimentation.

### 45-65 DC-link Ripple Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,35 %</td><td>Type de paramètre :</td><td>0,05-10 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Lorsque la fréquence de sortie du moteur correspond à la fréquence de l’ondulation de tension du bus CC, la valeur de décalage du seuil s’active.

45-66 DC-link Ripple Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur réelle de l’ondulation de tension du bus CC.
