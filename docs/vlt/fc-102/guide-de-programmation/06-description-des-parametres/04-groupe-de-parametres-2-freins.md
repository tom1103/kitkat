# 6.4 Groupe de paramètres 2- Freins

## 6.4.1 2-0* Frein-CC

Groupe de paramètres de configuration des fonctions Frein CC et Maintien CC.

#### 2-00 I maintien CC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>50 %</td><td>Type de paramètre :</td><td>Plage, 0 à 160 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

La valeur maximale dépend du courant nominal du moteur. Éviter un courant de 100 % pendant trop longtemps. Cela risquerait d’endommager le moteur. Dans le noyau de contrôle VVC+, de faibles valeurs (< 20 %) de maintien CC peuvent entraîner des courants erronés avec des moteurs de plus grande taille (> 90 kW) et doivent être évitées. Dans les cas où de faibles courants de maintien CC sont requis avec des moteurs plus grands, sélectionner le noyau de contrôle de flux pour garantir les bons courants.

Pour le courant de maintien, saisir une valeur en % du courant nominal du moteur IM,N réglé dans le paramètre 1-24 Courant moteur. Un courant de maintien CC de 100 % correspond à IM,N. Ce paramètre permet de garder le moteur à l’arrêt (couple de maintien) ou de le préchauffer. Ce paramètre est actif si Maintien CC est sélectionné au paramètre 1-72 Fonction au démar. [0] ou au paramètre 1-80 Fonction à l’arrêt [1].

#### 2-01 Courant frein CC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>50 %</td><td>Type de paramètre :</td><td>Plage, 0 à 1000 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

La valeur maximale dépend du courant nominal du moteur. Éviter un courant de 100 % pendant trop longtemps. Cela risquerait d’endommager le moteur.

Pour le courant, saisir une valeur en % du courant nominal du moteur IM,N. Voir le paramètre 1-24 Courant moteur. Un courant de freinage CC de 100 % correspond à IM,N. Lors d’une commande d’arrêt, le courant de freinage CC est appliqué lorsque la vitesse est inférieure à la limite définie au paramètre 2-03 Vitesse frein CC [tr/min], quand la fonction de freinage CC (contact NF) est active ou via le port de communication série. Le courant de freinage est actif pendant la période définie au paramètre 2-02 Temps frein CC.

#### 2-02 Temps frein CC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 s</td><td>Type de paramètre :</td><td>Plage, 0 à 60 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
</table>
</div>

![](../_img/p0119-18.png){width=720px}

<span id="page-120"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la durée du courant de freinage CC défini au paramètre 2-01 Courant frein CC, une fois activé.

#### 2-03 Vitesse frein CC [tr/min]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0 tr/min</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la vitesse d’application du frein CC pour activer le courant de freinage CC défini au paramètre 2-01 Courant frein CC dans le cadre d’une commande d’arrêt.

2-04 Vitesse frein CC [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Le paramètre 2-04 Vitesse frein CC [Hz] n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

Régler la vitesse d’application du frein CC pour activer le courant de freinage CC défini au paramètre 2-01 Courant frein CC dans le cadre d’une commande d’arrêt.

#### 2-06 Courant de parking

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>50 %</td><td>Type de paramètre :</td><td>Plage, 0 à 1000 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir le courant comme un pourcentage du courant nominal du moteur, paramètre 1-24 Courant moteur. Utilisé lorsqu’il est activé au paramètre 1-70 Mode de démarrage.

#### 2-07 Temps de parking

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>3 s</td><td>Type de paramètre :</td><td>Plage, 0,1 à 60 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la durée du courant de parking défini au paramètre 2-06 Courant de parking, une fois activé.

<span id="page-121"></span>

## 6.4.2 2-1* Fonct.Puis.Frein.

Groupe de paramètres de sélection des réglages de freinage dynamique. Uniquement valable pour les variateurs équipés d’un hâcheur de freinage.

#### 2-10 Fonction Frein et Surtension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Inactif</td><td>Pas de résistance de freinage installée.</td></tr>
<tr><td>[1]</td><td>Freinage par résistance</td><td>Une résistance de freinage est intégrée dans le système pour<br>la dissipation de l’énergie de freinage excédentaire, comme<br>la chaleur. Le raccordement d’une résistance de freinage<br>permet une tension du bus CC plus élevée lors du freinage (fonctionnement générateur). La fonction de freinage de la résistance est uniquement active dans les variateurs équipés d’un module de freinage dynamique.</td></tr>
<tr><td>[2]</td><td>Frein CA</td><td>Améliore le freinage sans utiliser de résistance de freinage.<br>Ce paramètre contrôle une surmagnétisation du moteur en fonctionnant avec une charge génératorique. Cette fonction peut améliorer la fonction OVC. L’augmentation des pertes électriques dans le moteur permet aux fonctions OVC d’augmenter le couple de freinage sans dépasser la limite de surtension.<br><strong>REMARQUE</strong><br>Le frein CA n’est pas aussi efficace que le freinage<br>dynamique par résistance. Le frein CA est destiné au mode VVC+ en boucles ouverte et fermée.</td></tr>
</table>
</div>

#### 2-11 Frein Res (ohm)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 5,00 à 65535,00 Ohm</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la valeur de la résistance de freinage en Ω. Cette valeur est utilisée pour surveiller la puissance dégagée par la résistance de freinage au paramètre 2-13 Frein Res Therm. Ce paramètre est uniquement actif dans les variateurs équipés d’un module de freinage dynamique. Utiliser ce paramètre pour des valeurs sans décimale. Pour une sélection avec 2 décimales, utiliser le paramètre 30-81 Brake Resistor (ohm).

#### 2-12 P. kW Frein Res.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0,001 à 2000,000 kW</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
</table>
</div>

![](../_img/p0121-10.png){width=720px}

<span id="page-122"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le paramètre 2-12 P. kW Frein Res. correspond à la puissance moyenne attendue dissipée dans la résistance de freinage sur une période de 120 s. Ce paramètre sert de limite de surveillance pour le paramètre 16-33 Puis.Frein. /2 min et spécifie, par conséquent, quand un avertissement/alarme doit être émis. La formule suivante peut être utilisée pour calculer la valeur du paramètre 2-12 P. kW Frein Res. Pfr,moy est la puissance moyenne dissipée dans la résistance de freinage. Rfr est la valeur de la résistance de freinage. tfr est le temps de freinage actif sur une période de 120 s, Tfr. Ufr est la tension CC à laquelle la résistance de freinage est active. Cela dépend de l’unité comme suit :

- Unités T2 : 390 V

- Unités T4 : 778 V

- Unités T5 : 810 V

- Unités T6 : 943 V/1099 V pour protections D-F

- Unités T7 : 1099 V

**REMARQUE**

Si Rfr est inconnue ou si Tfr est différent de 120 s, l’approche pratique consiste à exécuter l’application de freinage, à lire le paramètre 16-33 Puis.Frein. /2 min, puis à saisir cette valeur + 20 % au paramètre 2-12 P. kW Frein Res.

#### 2-13 Frein Res Therm

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre est uniquement actif dans les variateurs équipés d’un frein. Ce paramètre permet d’activer un système surveillant la puissance transmise à la résistance de freinage. La puissance est calculée selon la résistance (paramètre 2-11 Frein Res (ohm)), la tension du bus CC et le temps de fonctionnement de la résistance. Si la surveillance de puissance est réglée sur [0] Inactif ou [1] Avertissement, la fonction de freinage continue d’être active, même si la limite de surveillance est dépassée. Ceci implique aussi un risque de surcharge thermique de la résistance. Il est également possible de générer un avertissement via les sorties relais/digitales. La précision de mesure de la surveillance de puissance dépend de la précision de la résistance (supérieure à ± 20 %).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Aucune surveillance de puissance du freinage n’est nécessaire.</td></tr>
<tr><td>[1]</td><td>Avertissement 120 s</td><td>Active l’affichage d’un avertissement lorsque la puissance transmise pendant le temps de fonctionnement dépasse 100 % de la limite de surveillance (paramètre 2-12 P. kW Frein Res.). L’avertissement disparaît lorsque la puissance transmise tombe en dessous de 80 % de la limite de surveillance.</td></tr>
<tr><td>[2]</td><td>Alarme 120 s</td><td>Arrête le variateur et affiche une alarme lorsque la puissance calculée dépasse 100 % de la limite de surveillance.</td></tr>
<tr><td>[3]</td><td>Avertis.et alarme 120 s</td><td>Active les deux éléments précédents, y compris avertissement et alarme.</td></tr>
</table>
</div>

<span id="page-123"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[4]|Warning 30s|Active l’affichage d’un avertissement lorsque la puissance<br>transmise pendant le temps de fonctionnement dépasse 100 %<br>de la limite de surveillance (paramètre 2-12 P. kW Frein Res.).<br>L’avertissement disparaît lorsque la puissance transmise tombe en<br>dessous de 80 % de la limite de surveillance.|
|[5]|Trip 30s|Arrête le variateur et affiche une alarme lorsque la puissance<br>calculée dépasse 100 % de la limite de surveillance.|
|[6]|Warning & trip 30s|Active les deux éléments précédents, y compris avertissement et<br>alarme.|
|[7]|Warning 60s|Active l’affichage d’un avertissement lorsque la puissance<br>transmise pendant le temps de fonctionnement dépasse 100 %<br>de la limite de surveillance (paramètre 2-12 P. kW Frein Res.).<br>L’avertissement disparaît lorsque la puissance transmise tombe en<br>dessous de 80 % de la limite de surveillance.|
|[8]|Trip 60s|Arrête le variateur et affiche une alarme lorsque la puissance<br>calculée dépasse 100 % de la limite de surveillance.|
|[9]|Warning & trip 60s|Active les deux éléments précédents, y compris avertissement et<br>alarme.|
|[10]|Warning 300s|Active l’affichage d’un avertissement lorsque la puissance<br>transmise pendant le temps de fonctionnement dépasse 100 %<br>de la limite de surveillance (paramètre 2-12 P. kW Frein Res.).<br>L’avertissement disparaît lorsque la puissance transmise tombe en<br>dessous de 80 % de la limite de surveillance.|
|[11]|Trip 300s|Arrête le variateur et affiche une alarme lorsque la puissance<br>calculée dépasse 100 % de la limite de surveillance.|
|[12]|Warning & trip 300s|Active les deux éléments précédents, y compris avertissement et<br>alarme.|
|[13]|Warning 600s|Active l’affichage d’un avertissement lorsque la puissance<br>transmise pendant le temps de fonctionnement dépasse 100 %<br>de la limite de surveillance (paramètre 2-12 P. kW Frein Res.).<br>L’avertissement disparaît lorsque la puissance transmise tombe en<br>dessous de 80 % de la limite de surveillance.|
|[14]|Trip 600s|Arrête le variateur et affiche une alarme lorsque la puissance<br>calculée dépasse 100 % de la limite de surveillance.|
|[15]|Warning & trip 600s|Active les deux éléments précédents, y compris avertissement et<br>alarme.|
|2-15 Contrôle freinage|||
|Valeur par défaut :|[0] Inactif|Type de paramètre :<br>Option|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|

<span id="page-124"></span>

Le paramètre 2-15 Contrôle freinage est actif uniquement sur les variateurs équipés d’un module de freinage dynamique. Sélectionner le type de fonction de test et de surveillance pour vérifier le raccordement à la résistance de freinage ou si une résistance de freinage est présente et pour afficher ensuite un avertissement ou une alarme en cas de panne.

**REMARQUE**

La fonction de déconnexion de la résistance de freinage est contrôlée lors de la mise sous tension. Cependant, le contrôle de l’IGBT du frein est effectué lorsqu’il n’y a pas de freinage. La fonction de freinage est interrompue par un avertissement ou un arrêt.

La séquence de test est la suivante :

- 1 : L’amplitude d’ondulation du bus CC est mesurée pendant 300 ms sans freinage.

- 2 : L’amplitude d’ondulation du bus CC est mesurée pendant 300 ms, frein activé.

   - ¢ Si l’amplitude d’ondulation du bus CC pendant le freinage est inférieure à celle avant le freinage + 1 % : _Le contrôle de freinage a échoué, avec renvoi d’un avertissement ou d’une alarme_ .

   - ¢ Si l’amplitude d’ondulation du bus CC pendant le freinage est supérieure à celle avant le freinage + 1 % : _Le contrôle de freinage est correct_ .

**REMARQUE**

Pour éliminer un avertissement résultant de [0] Inactif ou [1] Avertissement, effectuer un cycle de puissance sur l’alimentation réseau. Il faut d’abord résoudre la panne. Pour [0] Inactif ou [1] Avertissement, le variateur continue de fonctionner même lorsqu’une panne a été détectée.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Surveille la résistance de freinage et le court-circuit de l’IGBT<br>du frein en cours d’exploitation. En cas de court-circuit,<br>l’_avertissement 25, Résis. freinage_est émis.|
|[1]|Avertissement|Surveille si la résistance de freinage ou l’IGBT du frein est court-<br>circuitée et réalise un test de déconnexion de la résistance de<br>freinage lors de la mise sous tension.|
|[2]|Arrêt|Surveille un court-circuit ou une déconnexion de la résistance de<br>freinage, ou un court-circuit de l’IGBT du frein. Si une panne se<br>produit, le variateur s’arrête avec une alarme (alarme verrouillée).|
|[3]|Arrêt et alarme|Surveille un court-circuit ou une déconnexion de la résistance<br>de freinage, ou un court-circuit de l’IGBT du frein. ,Si une panne<br>se produit, le variateur décélère jusqu’à être en roue libre puis<br>s’arrête. Une alarme verrouillée s’affiche (p. ex. avertissements 25,<br>27 ou 28).|
|[4]|Frein CA|Surveille un court-circuit ou une déconnexion de la résistance<br>de freinage, ou un court-circuit de l’IGBT du frein. Si une panne<br>se produit, le variateur effectue une rampe de décélération<br>contrôlée.|
|2-16 Courant|max. frein CA||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 0 à 1000,0 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0124-13.png){width=701px}

<span id="page-125"></span>

Saisir le courant maximal autorisé lors de l’utilisation du frein CA pour éviter une surchauffe des enroulements du moteur.

**REMARQUE**

Le paramètre 2-16 Courant max. frein CA n’a aucun effet lorsque le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

#### 2-17 Contrôle Surtension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[2] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Le contrôle de surtension (OVC) réduit le risque d’arrêt du variateur suite à une surtension sur le bus CC, provoquée par la puissance génératrice de la charge.

**REMARQUE** Ne pas activer le contrôle de surtension dans les applications de levage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Aucun OVC requis.</td></tr>
<tr><td>[2]*</td><td>Activé</td><td>Active le contrôle de surtension.</td></tr>
</table>
</div>

#### 2-19 Gain surtension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 %</td><td>Type de paramètre :</td><td>Plage, 10 à 200 %</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour ajuster le gain de surtension du paramètre 2-17 Contrôle Surtension dans la zone de basse vitesse.
