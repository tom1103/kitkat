# 7.8 Personnalisation (indice de menu 8)

## 7.8.1 Lect.Paramétr. (indice de menu 8.1)

#### P 8.1.1 Lect.paramétr.

Afficher les affichages définis par l’utilisateur aux paramètres P 8.1.2 Unité lect. déf. par utilis., P 8.1.3 Val. min. lecture déf. par utilis. et P 8.1.4 Val. max. lecture déf. par utilis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-9999,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1609</td><td><strong>Unité :</strong></td><td>CustomReadoutUnit</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 8.1.1 Unité lect. déf. par utilis.

Définir l’unité d’affichage définie par l’utilisateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [%]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-198"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>30</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections disponibles pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td></tr>
<tr><td>1</td><td>%</td></tr>
<tr><td>5</td><td>PPM</td></tr>
<tr><td>10</td><td>1/min</td></tr>
<tr><td>11</td><td>tr/min</td></tr>
<tr><td>12</td><td>Imp/s</td></tr>
<tr><td>20</td><td>l/s</td></tr>
<tr><td>21</td><td>l/min</td></tr>
<tr><td>22</td><td>l/h</td></tr>
<tr><td>23</td><td>m³/s</td></tr>
<tr><td>24</td><td>m³/min</td></tr>
<tr><td>25</td><td>m³/h</td></tr>
<tr><td>30</td><td>kg/s</td></tr>
<tr><td>31</td><td>kg/min</td></tr>
<tr><td>32</td><td>kg/h</td></tr>
<tr><td>33</td><td>t/min</td></tr>
<tr><td>34</td><td>t/h</td></tr>
<tr><td>40</td><td>m/s</td></tr>
<tr><td>41</td><td>m/min</td></tr>
<tr><td>45</td><td>m</td></tr>
<tr><td>60</td><td>°C</td></tr>
<tr><td>70</td><td>mbar</td></tr>
<tr><td>71</td><td>bar</td></tr>
<tr><td>72</td><td>Pa</td></tr>
<tr><td>73</td><td>kPa</td></tr>
<tr><td>74</td><td>m WG</td></tr>
<tr><td>80</td><td>kW</td></tr>
<tr><td>120</td><td>GPM</td></tr>
<tr><td>121</td><td>gal/s</td></tr>
<tr><td>122</td><td>gal/min</td></tr>
<tr><td>123</td><td>gal/h</td></tr>
<tr><td>124</td><td>CFM</td></tr>
</table>
</div>

![](../_img/p0198-04.png){width=701px}

<span id="page-199"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>127</td><td>pi³/h</td></tr>
<tr><td>140</td><td>pi/s</td></tr>
<tr><td>141</td><td>pi/min</td></tr>
<tr><td>160</td><td>°F</td></tr>
<tr><td>170</td><td>psi</td></tr>
<tr><td>171</td><td>lb/po2</td></tr>
<tr><td>172</td><td>po WG</td></tr>
<tr><td>173</td><td>pi WG</td></tr>
<tr><td>180</td><td>ch</td></tr>
</table>
</div>

#### P 8.1.3 Val. min. lecture déf. par utilis.

Définir la valeur d’affichage personnalisée correspondant à la vitesse zéro.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00–999999,99)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>31</td><td><strong>Unité :</strong></td><td>CustomReadoutUnit</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 8.1.4 Val. max. déf. par utilis.

Définir la valeur d’affichage personnalisée correspondant à la vitesse limite haute du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00–999999,99)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>32</td><td><strong>Unité :</strong></td><td>CustomReadoutUnit</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.8.2 Contrôleur logique avancé (indice de menu 8.4)

### 7.8.2.1 Vue d’ensemble du contrôleur logique avancé

Le contrôleur logique avancé, également appelé SLC, est un contrôleur logique qui peut être utilisé avec les opérations logiques du variateur.

Le contrôleur logique avancé gère les séquences via une gestion des événements/actions. Les événements et actions sont chacun numérotés et liés par paires (états), ce qui signifie que, lorsqu’un événement est évalué comme étant TRUE, l’action liée dans chaque état est exécutée. Après cela, l’événement suivant est évalué et l’action qui lui est liée est exécutée et ainsi de suite. Un seul événement est évalué à la fois. Quel que soit l’état dans lequel la séquence s’arrête la dernière fois, la séquence commence toujours à l’état 0. Si un événement est évalué comme étant FALSE, le SLC n’entreprend aucune action pendant l’intervalle de balayage et aucun autre événement n’est évalué. Il est possible de programmer jusqu’à 20 états dans le contrôleur. Lorsque le dernier événement/la dernière action est exécuté(e), la séquence recommence à partir de l’événement/action 0. Voir <u>Illustration 82.</u>

- Régler le P 8.4.2.1 Activer contrôleur sur [1] Activé pour activer le contrôleur de séquence du SLC.

- Régler le P 8.4.2.2 Démarrer contrôleur pour démarrer la fonction de contrôleur de séquence.

- Régler le P 8.4.2.3 Arrêter contrôleur ou désactiver le SLC au P 8.4.2.1 Activer contrôleur pour arrêter la séquence.

- Pour réinitialiser tous les paramètres du SLC, sélectionner [1] Reset SLC au P 8.4.2.4 Reset contrôleur et démarrer la programmation à partir de zéro.

<span id="page-200"></span>

Le contrôleur est commun à tous les process. Si des process sont modifiés pendant l’exécution de la séquence, la séquence se poursuit à partir du dernier état.

![](../_img/p0200-02.png){width=682px}

**Illustration 82: Exemple avec des événements/actions**

**REMARQUE**

Le SLC est actif uniquement en mode distant, et non pas en mode local.

### 7.8.2.2 État (indice de menu 8.4.1)

#### P 8.4.1.1 État contrôleur

Indiquer l’état réel du contrôleur logique avancé (SLC).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1638</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 8.4.1.2 Compteur A

Afficher la valeur actuelle du compteur A. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir P 8.4.3.1 Opérande comparateur. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres P 9.4 Entrées/sorties digitales) ou via une action SLC (P 8.4.6.2 Action).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768–32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1672</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 8.4.1.3 Compteur B

Afficher la valeur actuelle du compteur B. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir P 8.4.3.1 Opérande comparateur. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres P 9.4 Entrées/sorties digitales) ou via une action SLC (P 8.4.6.2 Action).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768–32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1673</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

<span id="page-201"></span>

### 7.8.2.3 Réglages du SLC (indice de menu 8.4.2)

Utiliser les réglages du SLC pour activer, désactiver et réinitialiser le contrôle logique avancé.

#### P 8.4.2.1 Activer contrôleur

Activer ou désactiver le contrôle logique avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1300</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Permettre le démarrage du contrôle logique avancé en présence d’un ordre de démarrage, p. ex. via une entrée digitale.</td></tr>
<tr><td>1</td><td>Actif</td><td>Désactiver le contrôle logique avancé.</td></tr>
</table>
</div>

#### P 8.4.2.2 Démarrer contrôleur

Sélectionner la condition (TRUE ou FALSE) qui active le contrôleur logique avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>39</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1301</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>FALSE</td><td>Saisit FALSE dans la règle logique.</td></tr>
<tr><td>1</td><td>TRUE</td><td>Saisit TRUE dans la règle logique.</td></tr>
<tr><td>2</td><td>Fonctionnement</td><td>Voir P 9.4.3.1 Fonction relais [5] pour une description.</td></tr>
<tr><td>3</td><td>Dans gamme</td><td>Voir P 9.4.3.1 Fonction relais [7] pour une description.</td></tr>
<tr><td>4</td><td>À la référence</td><td>Voir P 9.4.3.1 Fonction relais [8] pour une description.</td></tr>
<tr><td>7</td><td>Hors gamme courant</td><td>Voir P 9.4.3.1 Fonction relais [12] pour une description.</td></tr>
<tr><td>8</td><td>I inf. basse</td><td>Voir P 9.4.3.1 Fonction relais [13] pour une description.</td></tr>
<tr><td>9</td><td>I sup. haute</td><td>Voir P 9.4.3.1 Fonction relais [14] pour une description.</td></tr>
<tr><td>16</td><td>Avertis.thermiq.</td><td>Voir P 9.4.3.1 Fonction relais [21] pour une description.</td></tr>
<tr><td>17</td><td>Tens.sect.horsplage</td><td>La tension réseau n’est pas dans la plage de tension spécifiée.</td></tr>
<tr><td>18</td><td>Inversion</td><td>Voir P 9.4.3.1 Fonction relais [25] pour une description.</td></tr>
<tr><td>19</td><td>Avertissement</td><td>Un avertissement est actif.</td></tr>
<tr><td>20</td><td>Défaut (Déclenchement)</td><td>Un défaut de déclenchement est actif.</td></tr>
<tr><td>21</td><td>Défaut (alarme verrouillée)</td><td>Un défaut alarme verrouillée est actif.</td></tr>
</table>
</div>

![](../_img/p0201-13.png){width=720px}

<span id="page-202"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>22</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>23</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>24</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>25</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>26</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>27</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>28</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>29</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>33</td><td>Entrée DIG T13</td><td>Utiliser la valeur de DI1 dans la règle logique.</td></tr>
<tr><td>34</td><td>Entrée DIG T14</td><td>Utiliser la valeur de DI2 dans la règle logique.</td></tr>
<tr><td>35</td><td>Entrée DIG T15</td><td>Utiliser la valeur de DIO dans la règle logique.</td></tr>
<tr><td>36</td><td>Entrée DIG T17</td><td>Utiliser la valeur de DI3 dans la règle logique.</td></tr>
<tr><td>39</td><td>Start command</td><td>Cet événement est TRUE si le variateur de fréquence est démarré par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>40</td><td>Variateur arrêté</td><td>Cet événement est TRUE si le variateur de fréquence est arrêté ou mis en roue libre par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>42</td><td>Arrêt reset auto</td><td>Un auto-reset est effectué.</td></tr>
<tr><td>50</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>51</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>60</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>61</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>83</td><td>Charge perdue</td><td>La perte de charge est effectuée.</td></tr>
</table>
</div>

#### P 8.4.2.3 Arrêter contrôleur

Sélectionner la condition (TRUE ou FALSE) qui désactive le contrôleur logique avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>40</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1302</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>FALSE</td><td>Saisit FALSE dans la règle logique.</td></tr>
<tr><td>1</td><td>TRUE</td><td>Saisit TRUE dans la règle logique.</td></tr>
<tr><td>2</td><td>Fonctionnement</td><td>Voir P 9.4.3.1 Fonction relais [5] pour une description.</td></tr>
<tr><td>3</td><td>Dans gamme</td><td>Voir P 9.4.3.1 Fonction relais [7] pour une description.</td></tr>
</table>
</div>

![](../_img/p0202-07.png){width=701px}

<span id="page-203"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>4</td><td>À la référence</td><td>Voir P 9.4.3.1 Fonction relais [8] pour une description.</td></tr>
<tr><td>7</td><td>Hors gamme courant</td><td>Voir P 9.4.3.1 Fonction relais [12] pour une description.</td></tr>
<tr><td>8</td><td>I inf. basse</td><td>Voir P 9.4.3.1 Fonction relais [13] pour une description.</td></tr>
<tr><td>9</td><td>I sup. haute</td><td>Voir P 9.4.3.1 Fonction relais [14] pour une description.</td></tr>
<tr><td>16</td><td>Avertis.thermiq.</td><td>Voir P 9.4.3.1 Fonction relais [21] pour une description.</td></tr>
<tr><td>17</td><td>Tens.sect.horsplage</td><td>La tension réseau n’est pas dans la plage de tension spécifiée.</td></tr>
<tr><td>18</td><td>Inversion</td><td>Voir P 9.4.3.1 Fonction relais [25] pour une description.</td></tr>
<tr><td>19</td><td>Avertissement</td><td>Un avertissement est actif.</td></tr>
<tr><td>20</td><td>Défaut (Déclenchement)</td><td>Un défaut de déclenchement est actif.</td></tr>
<tr><td>21</td><td>Défaut (alarme verrouillée)</td><td>Un défaut alarme verrouillée est actif.</td></tr>
<tr><td>22</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>23</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>24</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>25</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>26</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>27</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>28</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>29</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>30</td><td>Temporisation 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>31</td><td>Temporisation 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>32</td><td>Temporisation 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>33</td><td>Entrée DIG T13</td><td>Utiliser la valeur de DI1 dans la règle logique.</td></tr>
<tr><td>34</td><td>Entrée DIG T14</td><td>Utiliser la valeur de DI2 dans la règle logique.</td></tr>
<tr><td>35</td><td>Entrée DIG T15</td><td>Utiliser la valeur de DIO dans la règle logique.</td></tr>
<tr><td>36</td><td>Entrée DIG T17</td><td>Utiliser la valeur de DI3 dans la règle logique.</td></tr>
<tr><td>39</td><td>Start command</td><td>Cet événement est TRUE si le variateur de fréquence est démarré par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>40</td><td>Variateur arrêté</td><td>Cet événement est TRUE si le variateur de fréquence est arrêté ou mis en roue libre par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>42</td><td>Arrêt reset auto</td><td>Un auto-reset est effectué.</td></tr>
<tr><td>50</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>51</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>60</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>61</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>70</td><td>Temporisation 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>71</td><td>Temporisation 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
</table>
</div>

![](../_img/p0203-02.png){width=720px}

<span id="page-204"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>72</td><td>Temporisation 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>73</td><td>Temporisation 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>74</td><td>Temporisation 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>83</td><td>Charge perdue</td><td>La perte de charge est effectuée.</td></tr>
</table>
</div>

#### P 8.4.2.4 Reset contrôleur

Sélectionner pour réinitialiser les paramètres aux réglages par défaut.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1303</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de reset SLC</td><td>Pas de reset SLC.</td></tr>
<tr><td>1</td><td>Reset SLC</td><td>Réinitialiser tous les paramètres du SLC aux réglages par défaut.</td></tr>
</table>
</div>

### 7.8.2.4 Comparateurs (indice de menu 8.4.3)

Les comparateurs sont utilisés pour comparer des variables continues (c.-à-d. fréquence de sortie, courant de sortie, entrée analogique, etc.) à des valeurs prédéfinies fixes.

|P 8.4.3.1<br>Opérande comparateur|P 8.4.3.2<br>Opérateur comparateur|30bv191.10|
|---|---|---|
||=|e|
|P 8.4.3.3|TRUE plus long que.||
|Valeur comparateur|. . .<br>. . .||

**Illustration 83: Paramètres de comparateur**

De plus, les valeurs digitales sont comparées à des valeurs de temps fixes. Voir l’explication au P 8.4.3.1 Opérande comparateur. Les comparateurs sont évalués une fois par intervalle de balayage. Utiliser le résultat (TRUE ou FALSE) directement. Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 5. Choisir l’indice 0 pour programmer le comparateur 0, l’indice 1 pour programmer le comparateur 1, etc.

#### P 8.4.3.1 Opérande comparateur

Sélectionner la variable qui doit être surveillée par le comparateur. C’est un paramètre sous forme de tableau contenant les comparateurs 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1310</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-205"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Le comparateur est désactivé.</td></tr>
<tr><td>1</td><td>Référence</td><td>Référence distante résultante (non locale) en pourcentage.</td></tr>
<tr><td>2</td><td>Retour</td><td>Retour en Hz.</td></tr>
<tr><td>3</td><td>Vit. moteur</td><td>Vitesse du moteur en Hz.</td></tr>
<tr><td>4</td><td>Courant du moteur</td><td>Courant du moteur en A.</td></tr>
<tr><td>6</td><td>Puissance moteur</td><td>Puissance moteur en [kW] ou [ch].</td></tr>
<tr><td>7</td><td>Tension du moteur</td><td>Tension du moteur en [V].</td></tr>
<tr><td>8</td><td>Tension du bus CC</td><td>Tension bus-CC en [V].</td></tr>
<tr><td>12</td><td>Entrée ANA AI33</td><td>Exprimé sous la forme d’une valeur réelle.</td></tr>
<tr><td>13</td><td>Entrée ANA AI34</td><td>Exprimé sous la forme d’une valeur réelle.</td></tr>
<tr><td>19</td><td>Entrée impuls FI18</td><td>Exprimé sous la forme d’une valeur réelle.</td></tr>
<tr><td>20</td><td>N° défaut</td><td>Indique le numéro du défaut.</td></tr>
<tr><td>30</td><td>Compteur A</td><td>Nombre de comptages.</td></tr>
<tr><td>31</td><td>Compteur B</td><td>Nombre de comptages.</td></tr>
</table>
</div>

#### P 8.4.3.2 Opérateur comparateur

Sélectionner l’opérateur à utiliser dans la comparaison. C’est un paramètre sous forme de tableau contenant les opérateurs des comparateurs 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1311</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inférieur à (&lt;)</td><td>Le résultat de l’évaluation est TRUE si la variable sélectionnée au P 8.4.3.1 Opérande comparateur est inférieure à la valeur fixe du P 8.4.3.3 Valeur comparateur. Le résultat de l’évaluation est FALSE si la variable sélectionnée au P 8.4.3.1 Opérande comparateur est supérieure à la valeur fixe du P 8.4.3.3 Valeur comparateur.</td></tr>
<tr><td>1</td><td>Environ égal (~)</td><td>Le résultat de l’évaluation est TRUE si la variable sélectionnée au P 8.4.3.1 Opérande comparateur est environ égale à la valeur fixe du P 8.4.3.3 Valeur comparateur.</td></tr>
<tr><td>2</td><td>Supérieur à (&gt;)</td><td>Logique inversée de la sélection 0.</td></tr>
</table>
</div>

#### P 8.4.3.3 Valeur comparateur

Saisir le « niveau de déclenchement » de la variable surveillée par ce comparateur. C’est un paramètre de tableau qui contient les valeurs des comparateurs 0 à 5.

<span id="page-206"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-9999000-9999000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1312</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 7.8.2.5 Temporisations (indice de menu 8.4.4)

Utiliser les résultats de temporisation pour définir un événement (P 8.4.6.1 Événement) ou comme entrée booléenne dans une règle logique (P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.3 Règle logique booléenne 2 ou P 8.4.5.5 Règle logique booléenne 3).

Lorsque la valeur de temporisation est expirée, la temporisation passe de l’état FALSE à l’état TRUE.

#### P 8.4.4.1 Temporisation

Saisir la valeur de durée de la tempo. programmée (sortie FALSE). Une temporisation est FALSE uniquement si elle est déclenchée par une action (voir P 8.4.6.2 Action [29-31] et P 8.4.6.2 Action [70-74] Tempo début X) et jusqu’à l’expiration de la temporisation. C’est un paramètre sous forme de tableau contenant les temporisations 0 à 7.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–360000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1320</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### 7.8.2.6 Règles logiques (indice de menu 8.4.5)

Associer jusqu’à trois entrées booléennes (entrées TRUE/FALSE) à partir des temporisateurs, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU, PAS. Sélectionner les entrées booléennes pour le calcul aux P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.3 Règle logique booléenne 2 et P 8.4.5.5 Règle logique booléenne 3. Définir les opérateurs utilisés pour associer de manière logique les entrées sélectionnées aux P 8.4.5.2 Opérateur de règle logique 1 et P 8.4.5.4 Opérateur de règle logique 2.

![](../_img/p0206-10.png){width=328px}

![](../_img/p0206-11.png){width=106px}

**Illustration 84: Paramètres des règles logiques**

#### Priorité de calcul

Les résultats des P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.2 Opérateur de règle logique 1 et P 8.4.5.3 Règle logique booléenne 2 sont calculés en premier. Le résultat (TRUE/FALSE) de ce calcul est combiné avec les réglages des P 8.4.5.4 Opérateur de règle logique 2 et P 8.4.5.5 Règle logique booléenne 3, ce qui donne le résultat final (TRUE/FALSE) de la règle logique.

#### P 8.4.5.1 Règle logique booléenne 1

Sélectionner la première entrée booléenne (TRUE ou FALSE) pour la règle logique sélectionnée. C’est un paramètre sous forme de tableau contenant les règles logiques 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1340</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0206-18.png){width=701px}

<span id="page-207"></span>

##### Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>FALSE</td><td>Saisit FALSE dans la règle logique.</td></tr>
<tr><td>1</td><td>TRUE</td><td>Saisit TRUE dans la règle logique.</td></tr>
<tr><td>2</td><td>Fonctionnement</td><td>Voir P 9.4.3.1 Fonction relais [5] pour une description.</td></tr>
<tr><td>3</td><td>Dans gamme</td><td>Voir P 9.4.3.1 Fonction relais [7] pour une description.</td></tr>
<tr><td>4</td><td>À la référence</td><td>Voir P 9.4.3.1 Fonction relais [8] pour une description.</td></tr>
<tr><td>7</td><td>Hors gamme courant</td><td>Voir P 9.4.3.1 Fonction relais [12] pour une description.</td></tr>
<tr><td>8</td><td>I inf. basse</td><td>Voir P 9.4.3.1 Fonction relais [13] pour une description.</td></tr>
<tr><td>9</td><td>I sup. haute</td><td>Voir P 9.4.3.1 Fonction relais [14] pour une description.</td></tr>
<tr><td>16</td><td>Avertis.thermiq.</td><td>Voir P 9.4.3.1 Fonction relais [21] pour une description.</td></tr>
<tr><td>17</td><td>Tens.sect.horsplage</td><td>La tension réseau n’est pas dans la plage de tension spécifiée.</td></tr>
<tr><td>18</td><td>Inversion</td><td>Voir P 9.4.3.1 Fonction relais [25] pour une description.</td></tr>
<tr><td>19</td><td>Avertissement</td><td>Un avertissement est actif.</td></tr>
<tr><td>20</td><td>Défaut (Déclenchement)</td><td>Un défaut de déclenchement est actif.</td></tr>
<tr><td>21</td><td>Défaut (alarme verrouillée)</td><td>Un défaut alarme verrouillée est actif.</td></tr>
<tr><td>22</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>23</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>24</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>25</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>26</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>27</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>28</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>29</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>30</td><td>Temporisation 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>31</td><td>Temporisation 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>32</td><td>Temporisation 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>33</td><td>Entrée DIG T13</td><td>Utiliser la valeur de DI1 dans une règle logique.</td></tr>
<tr><td>34</td><td>Entrée DIG T14</td><td>Utiliser la valeur de DI2 dans une règle logique.</td></tr>
<tr><td>35</td><td>Entrée DIG T15</td><td>Utiliser la valeur de DIO dans une règle logique.</td></tr>
<tr><td>36</td><td>Entrée DIG T17</td><td>Utiliser la valeur de DI3 dans une règle logique.</td></tr>
<tr><td>39</td><td>Start command</td><td>Cet événement est TRUE si le variateur de fréquence est démarré par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>40</td><td>Variateur arrêté</td><td>Cet événement est TRUE si le variateur de fréquence est arrêté ou mis en roue libre par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>42</td><td>Arrêt reset auto</td><td>Un auto-reset est effectué.</td></tr>
<tr><td>50</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
</table>
</div>

![](../_img/p0207-03.png){width=720px}

<span id="page-208"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>51</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>60</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>61</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>70</td><td>Temporisation 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>71</td><td>Temporisation 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
<tr><td>72</td><td>Temporisation 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>73</td><td>Temporisation 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>74</td><td>Temporisation 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>83</td><td>Charge perdue</td><td>La perte de charge est effectuée.</td></tr>
</table>
</div>

#### P 8.4.5.2 Opérateur de règle logique 1

Sélectionner le premier opérateur logique à utiliser sur les entrées booléennes à partir des P 8.4.5.1 Règle logique booléenne 1 et P 8.4.5.3 Règle logique booléenne 2. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1341</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Ignore les P 8.4.5.3 Règle logique booléenne 2, P 8.4.5.4 Opérateur de règle logique 2 et P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>1</td><td>ET</td><td>Évalue l’expression P 8.4.5.1 Règle logique booléenne 1 ET P 8.4.5.3 Règle logique booléenne 2.</td></tr>
<tr><td>2</td><td>OU</td><td>Évalue l’expression P 8.4.5.1 Règle logique booléenne 1 OU P 8.4.5.3 Règle logique booléenne 2.</td></tr>
<tr><td>3</td><td>ET NON</td><td>Évalue l’expression P 8.4.5.1 Règle logique booléenne 1 ET NON P 8.4.5.3 Règle logique booléenne 2.</td></tr>
<tr><td>4</td><td>OU NON</td><td>Évalue l’expression P 8.4.5.1 Règle logique booléenne 1 OU NON P 8.4.5.3 Règle logique booléenne 2.</td></tr>
<tr><td>5</td><td>NON ET</td><td>Évalue l’expression NON P 8.4.5.1 Règle logique booléenne 1 ET P 8.4.5.3 Règle logique booléenne 2.</td></tr>
<tr><td>6</td><td>NON OU</td><td>Évalue l’expression NON P 8.4.5.1 Règle logique booléenne 1 OU P 8.4.5.3 Règle logique booléenne 2.</td></tr>
<tr><td>7</td><td>NON ET NON</td><td>Évalue l’expression NON P 8.4.5.1 Règle logique booléenne 1 ET NON P 8.4.5.3 Règle logique booléenne 2.</td></tr>
<tr><td>8</td><td>NON OU NON</td><td>Évalue l’expression NON P 8.4.5.1 Règle logique booléenne 1 OU NON P 8.4.5.3 Règle logique booléenne 2.</td></tr>
</table>
</div>

<span id="page-209"></span>

#### P 8.4.5.3 Règle logique booléenne 2

Sélectionner la deuxième entrée booléenne (TRUE ou FALSE) pour la règle logique sélectionnée. C’est un paramètre sous forme de tableau contenant les règles logiques 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1342</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>FALSE</td><td>Saisit FALSE dans la règle logique.</td></tr>
<tr><td>1</td><td>TRUE</td><td>Saisit TRUE dans la règle logique.</td></tr>
<tr><td>2</td><td>Fonctionnement</td><td>Voir P 9.4.3.1 Fonction relais [5] pour une description.</td></tr>
<tr><td>3</td><td>Dans gamme</td><td>Voir P 9.4.3.1 Fonction relais [7] pour une description.</td></tr>
<tr><td>4</td><td>À la référence</td><td>Voir P 9.4.3.1 Fonction relais [8] pour une description.</td></tr>
<tr><td>7</td><td>Hors gamme courant</td><td>Voir P 9.4.3.1 Fonction relais [12] pour une description.</td></tr>
<tr><td>8</td><td>I inf. basse</td><td>Voir P 9.4.3.1 Fonction relais [13] pour une description.</td></tr>
<tr><td>9</td><td>I sup. haute</td><td>Voir P 9.4.3.1 Fonction relais [14] pour une description.</td></tr>
<tr><td>16</td><td>Avertis.thermiq.</td><td>Voir P 9.4.3.1 Fonction relais [21] pour une description.</td></tr>
<tr><td>17</td><td>Tens.sect.horsplage</td><td>La tension réseau n’est pas dans la plage de tension spécifiée.</td></tr>
<tr><td>18</td><td>Inversion</td><td>Voir P 9.4.3.1 Fonction relais [25] pour une description.</td></tr>
<tr><td>19</td><td>Avertissement</td><td>Un avertissement est actif.</td></tr>
<tr><td>20</td><td>Défaut (Déclenchement)</td><td>Un défaut de déclenchement est actif.</td></tr>
<tr><td>21</td><td>Défaut (alarme verrouillée)</td><td>Un défaut alarme verrouillée est actif.</td></tr>
<tr><td>22</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>23</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>24</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>25</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>26</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>27</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>28</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>29</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>30</td><td>Temporisation 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>31</td><td>Temporisation 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>32</td><td>Temporisation 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>33</td><td>Entrée DIG T13</td><td>Utiliser la valeur de DI1 dans une règle logique.</td></tr>
<tr><td>34</td><td>Entrée DIG T14</td><td>Utiliser la valeur de DI2 dans une règle logique.</td></tr>
<tr><td>35</td><td>Entrée DIG T15</td><td>Utiliser la valeur de DIO dans une règle logique.</td></tr>
<tr><td>36</td><td>Entrée DIG T17</td><td>Utiliser la valeur de DI3 dans une règle logique.</td></tr>
</table>
</div>

![](../_img/p0209-04.png){width=720px}

<span id="page-210"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>39</td><td>Start command</td><td>Cet événement est TRUE si le variateur de fréquence est démarré par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>40</td><td>Variateur arrêté</td><td>Cet événement est TRUE si le variateur de fréquence est arrêté ou mis en roue libre par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>42</td><td>Arrêt reset auto</td><td>Un auto-reset est effectué.</td></tr>
<tr><td>50</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>51</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>60</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>61</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>70</td><td>Temporisation 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>71</td><td>Temporisation 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
<tr><td>72</td><td>Temporisation 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>73</td><td>Temporisation 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>74</td><td>Temporisation 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>83</td><td>Charge perdue</td><td>La perte de charge est effectuée.</td></tr>
</table>
</div>

#### P 8.4.5.4 Opérateur de règle logique 2

Sélectionner le deuxième opérateur logique à utiliser sur les entrées booléennes calculées dans les P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.2 Opérateur de règle logique 1 et P 8.4.5.3 Règle logique booléenne 2 et sur l’entrée booléenne à partir du P 8.4.5.5 Règle logique booléenne 3. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1343</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Ignore le P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>1</td><td>ET</td><td>Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1 P 8.4.5.3 Règle logique booléenne 2] ET P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>2</td><td>OU</td><td>Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1/P 8.4.5.3 Règle logique booléenne 2] OU P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>3</td><td>ET NON</td><td>Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1 P 8.4.5.3 Règle logique booléenne 2] ET NON P 8.4.5.5 Règle logique booléenne 3.</td></tr>
</table>
</div>

<span id="page-211"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>4</td><td>OU NON</td><td>Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1/P 8.4.5.3 Règle logique booléenne 2] OU NON P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>5</td><td>NON ET</td><td>Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1<br>P 8.4.5.3 Règle logique booléenne 2] ET P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>6</td><td>NON OU</td><td>Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1/P 8.4.5.3 Règle logique booléenne 2] OU P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>7</td><td>NON ET NON</td><td>Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1 P 8.4.5.3 Règle logique booléenne 2] ET NON P 8.4.5.5 Règle logique booléenne 3.</td></tr>
<tr><td>8</td><td>NON OU NON</td><td>Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1/P 8.4.5.3 Règle logique booléenne 2] OU NON P 8.4.5.5 Règle logique booléenne 3.</td></tr>
</table>
</div>

#### P 8.4.5.5 Règle logique booléenne 3

Sélectionner la troisième entrée booléenne (TRUE ou FALSE) pour la règle logique sélectionnée. C’est un paramètre sous forme de tableau contenant les règles logiques 0 à 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1344</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>FALSE</td><td>Saisit FALSE dans la règle logique.</td></tr>
<tr><td>1</td><td>TRUE</td><td>Saisit TRUE dans la règle logique.</td></tr>
<tr><td>2</td><td>Fonctionnement</td><td>Voir P 9.4.3.1 Fonction relais [5] pour une description.</td></tr>
<tr><td>3</td><td>Dans gamme</td><td>Voir P 9.4.3.1 Fonction relais [7] pour une description.</td></tr>
<tr><td>4</td><td>À la référence</td><td>Voir P 9.4.3.1 Fonction relais [8] pour une description.</td></tr>
<tr><td>7</td><td>Hors gamme courant</td><td>Voir P 9.4.3.1 Fonction relais [12] pour une description.</td></tr>
<tr><td>8</td><td>I inf. basse</td><td>Voir P 9.4.3.1 Fonction relais [13] pour une description.</td></tr>
<tr><td>9</td><td>I sup. haute</td><td>Voir P 9.4.3.1 Fonction relais [14] pour une description.</td></tr>
<tr><td>16</td><td>Avertis.thermiq.</td><td>Voir P 9.4.3.1 Fonction relais [21] pour une description.</td></tr>
<tr><td>17</td><td>Tens.sect.horsplage</td><td>La tension réseau n’est pas dans la plage de tension spécifiée.</td></tr>
<tr><td>18</td><td>Inversion</td><td>Voir P 9.4.3.1 Fonction relais [25] pour une description.</td></tr>
<tr><td>19</td><td>Avertissement</td><td>Un avertissement est actif.</td></tr>
<tr><td>20</td><td>Défaut (Déclenchement)</td><td>Un défaut de déclenchement est actif.</td></tr>
<tr><td>21</td><td>Défaut (alarme verrouillée)</td><td>Un défaut alarme verrouillée est actif.</td></tr>
</table>
</div>

![](../_img/p0211-05.png){width=720px}

<span id="page-212"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>22</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>23</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>24</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>25</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>26</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>27</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>28</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>29</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>30</td><td>Temporisation 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>31</td><td>Temporisation 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>32</td><td>Temporisation 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>33</td><td>Entrée DIG T13</td><td>Utiliser la valeur de DI1 dans une règle logique.</td></tr>
<tr><td>34</td><td>Entrée DIG T14</td><td>Utiliser la valeur de DI2 dans une règle logique.</td></tr>
<tr><td>35</td><td>Entrée DIG T15</td><td>Utiliser la valeur de DIO dans une règle logique.</td></tr>
<tr><td>36</td><td>Entrée DIG T17</td><td>Utiliser la valeur de DI3 dans une règle logique.</td></tr>
<tr><td>39</td><td>Start command</td><td>Cet événement est TRUE si le variateur de fréquence est démarré par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>40</td><td>Variateur arrêté</td><td>Cet événement est TRUE si le variateur de fréquence est arrêté ou mis en roue libre par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>42</td><td>Arrêt reset auto</td><td>Un auto-reset est effectué.</td></tr>
<tr><td>50</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>51</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>60</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>61</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>70</td><td>Temporisation 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>71</td><td>Temporisation 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
<tr><td>72</td><td>Temporisation 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>73</td><td>Temporisation 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>74</td><td>Temporisation 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>83</td><td>Charge perdue</td><td>La perte de charge est effectuée.</td></tr>
</table>
</div>

### 7.8.2.7 État (indice de menu 8.4.6)

#### P 8.4.6.1 Événement

Sélectionner l’entrée booléenne (TRUE ou FALSE) pour définir l’événement de contrôleur logique avancé. C’est un paramètre sous forme de tableau contenant les événements de SLC 0 à 19.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-213"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1351</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>FALSE</td><td>Saisit FALSE dans la règle logique.</td></tr>
<tr><td>1</td><td>TRUE</td><td>Saisit TRUE dans la règle logique.</td></tr>
<tr><td>2</td><td>Fonctionnement</td><td>Voir P 9.4.3.1 Fonction relais [5] pour une description.</td></tr>
<tr><td>3</td><td>Dans gamme</td><td>Voir P 9.4.3.1 Fonction relais [7] pour une description.</td></tr>
<tr><td>4</td><td>À la référence</td><td>Voir P 9.4.3.1 Fonction relais [8] pour une description.</td></tr>
<tr><td>7</td><td>Hors gamme courant</td><td>Voir P 9.4.3.1 Fonction relais [12] pour une description.</td></tr>
<tr><td>8</td><td>I inf. basse</td><td>Voir P 9.4.3.1 Fonction relais [13] pour une description.</td></tr>
<tr><td>9</td><td>I sup. haute</td><td>Voir P 9.4.3.1 Fonction relais [14] pour une description.</td></tr>
<tr><td>16</td><td>Avertis.thermiq.</td><td>Voir P 9.4.3.1 Fonction relais [21] pour une description.</td></tr>
<tr><td>17</td><td>Tens.sect.horsplage</td><td>La tension réseau n’est pas dans la plage de tension spécifiée.</td></tr>
<tr><td>18</td><td>Inversion</td><td>Voir P 9.4.3.1 Fonction relais [25] pour une description.</td></tr>
<tr><td>19</td><td>Avertissement</td><td>Un avertissement est actif.</td></tr>
<tr><td>20</td><td>Défaut (Déclenchement)</td><td>Un défaut de déclenchement est actif.</td></tr>
<tr><td>21</td><td>Défaut (alarme verrouillée)</td><td>Un défaut alarme verrouillée est actif.</td></tr>
<tr><td>22</td><td>Comparateur 0</td><td>Utiliser le résultat du comparateur 0 dans la règle logique.</td></tr>
<tr><td>23</td><td>Comparator 1</td><td>Utiliser le résultat du comparateur 1 dans la règle logique.</td></tr>
<tr><td>24</td><td>Comparator 2</td><td>Utiliser le résultat du comparateur 2 dans la règle logique.</td></tr>
<tr><td>25</td><td>Comparator 3</td><td>Utiliser le résultat du comparateur 3 dans la règle logique.</td></tr>
<tr><td>26</td><td>Logic rule 0</td><td>Utiliser le résultat de la règle logique 0 dans la règle logique.</td></tr>
<tr><td>27</td><td>Logic rule 1</td><td>Utiliser le résultat de la règle logique 1 dans la règle logique.</td></tr>
<tr><td>28</td><td>Logic rule 2</td><td>Utiliser le résultat de la règle logique 2 dans la règle logique.</td></tr>
<tr><td>29</td><td>Logic rule 3</td><td>Utiliser le résultat de la règle logique 3 dans la règle logique.</td></tr>
<tr><td>30</td><td>Temporisation 0</td><td>Utiliser le résultat de la temporisation 0 dans la règle logique.</td></tr>
<tr><td>31</td><td>Temporisation 1</td><td>Utiliser le résultat de la temporisation 1 dans la règle logique.</td></tr>
<tr><td>32</td><td>Temporisation 2</td><td>Utiliser le résultat de la temporisation 2 dans la règle logique.</td></tr>
<tr><td>33</td><td>Entrée DIG T13</td><td>Utiliser la valeur de DI1 dans une règle logique.</td></tr>
<tr><td>34</td><td>Entrée DIG T14</td><td>Utiliser la valeur de DI2 dans une règle logique.</td></tr>
<tr><td>35</td><td>Entrée DIG T15</td><td>Utiliser la valeur de DIO dans une règle logique.</td></tr>
<tr><td>36</td><td>Entrée DIG T17</td><td>Utiliser la valeur de DI3 dans une règle logique.</td></tr>
<tr><td>39</td><td>Start command</td><td>Cet événement est TRUE si le variateur de fréquence est démarré par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
</table>
</div>

<span id="page-214"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>40</td><td>Variateur arrêté</td><td>Cet événement est TRUE si le variateur de fréquence est arrêté ou mis en roue libre par quelque moyen que ce soit (entrée digitale ou autre).</td></tr>
<tr><td>42</td><td>Arrêt reset auto</td><td>Un auto-reset est effectué.</td></tr>
<tr><td>50</td><td>Comparator 4</td><td>Utiliser le résultat du comparateur 4 dans la règle logique.</td></tr>
<tr><td>51</td><td>Comparator 5</td><td>Utiliser le résultat du comparateur 5 dans la règle logique.</td></tr>
<tr><td>60</td><td>Logic rule 4</td><td>Utiliser le résultat de la règle logique 4 dans la règle logique.</td></tr>
<tr><td>61</td><td>Logic rule 5</td><td>Utiliser le résultat de la règle logique 5 dans la règle logique.</td></tr>
<tr><td>70</td><td>Temporisation 3</td><td>Utiliser le résultat de la temporisation 3 dans la règle logique.</td></tr>
<tr><td>71</td><td>Temporisation 4</td><td>Utiliser le résultat de la temporisation 4 dans la règle logique.</td></tr>
<tr><td>72</td><td>Temporisation 5</td><td>Utiliser le résultat de la temporisation 5 dans la règle logique.</td></tr>
<tr><td>73</td><td>Temporisation 6</td><td>Utiliser le résultat de la temporisation 6 dans la règle logique.</td></tr>
<tr><td>74</td><td>Temporisation 7</td><td>Utiliser le résultat de la temporisation 7 dans la règle logique.</td></tr>
<tr><td>83</td><td>Charge perdue</td><td>La perte de charge est effectuée.</td></tr>
</table>
</div>

#### P 8.4.6.2 Action

Sélectionner l’action correspondant à l’événement SLC. Les actions sont exécutées lorsque l’événement correspondant (défini au P 8.4.6.1 Événement) est évalué comme étant TRUE. C’est un paramètre sous forme de tableau contenant les actions de SLC 0 à 19.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1352</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>La fonction est désactivée.</td></tr>
<tr><td>1</td><td>Aucune action</td><td>Aucune action n’est exécutée.</td></tr>
<tr><td>2</td><td>Sélect.proc.1</td><td>Remplace le process actif par le process 1.</td></tr>
<tr><td>3</td><td>Sélect.proc.2</td><td>Remplace le process actif par le process 2.</td></tr>
<tr><td>10</td><td>Réf. prédéf. 0</td><td>Sélectionne la référence prédéfinie 0.</td></tr>
<tr><td>11</td><td>Réf. prédéf. 1</td><td>Sélectionne la référence prédéfinie 1.</td></tr>
<tr><td>12</td><td>Réf. prédéf. 2</td><td>Sélectionne la référence prédéfinie 2.</td></tr>
<tr><td>13</td><td>Réf. prédéf. 3</td><td>Sélectionne la référence prédéfinie 3.</td></tr>
<tr><td>14</td><td>Réf. prédéf. 4</td><td>Sélectionne la référence prédéfinie 4.</td></tr>
<tr><td>15</td><td>Réf. prédéf. 5</td><td>Sélectionne la référence prédéfinie 5.</td></tr>
<tr><td>16</td><td>Réf. prédéf. 6</td><td>Sélectionne la référence prédéfinie 6.</td></tr>
<tr><td>17</td><td>Réf. prédéf. 7</td><td>Sélectionne la référence prédéfinie 7.</td></tr>
</table>
</div>

![](../_img/p0214-07.png){width=701px}

<span id="page-215"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>18</td><td>Sélect. Rampe 1</td><td>Sélectionne la rampe 1.</td></tr>
<tr><td>19</td><td>Sélect. Rampe 2</td><td>Sélectionne la rampe 2.</td></tr>
<tr><td>22</td><td>Run</td><td>Émet un ordre de démarrage à destination du variateur.</td></tr>
<tr><td>23</td><td>Fonction sens antihor</td><td>Émet un ordre de démarrage inversé à destination du variateur.</td></tr>
<tr><td>24</td><td>Arrêt</td><td>Émet un ordre d’arrêt à destination du variateur.</td></tr>
<tr><td>25</td><td>Arrêt rapide</td><td>Émet un ordre d’arrêt rapide à destination du variateur.</td></tr>
<tr><td>26</td><td>Freinage CC</td><td>Émet un ordre de freinage CC à destination du variateur.</td></tr>
<tr><td>27</td><td>Roue libre</td><td>Le variateur passe immédiatement en roue libre. Tous les ordres d’arrêt y compris celui de roue libre arrête le SLC.</td></tr>
<tr><td>28</td><td>Sortie gelée</td><td>Gèle la fréquence de sortie.</td></tr>
<tr><td>29</td><td>Tempo début 0</td><td>Démarre la temporisation 0.</td></tr>
<tr><td>30</td><td>Tempo début 1</td><td>Démarre la temporisation 1.</td></tr>
<tr><td>31</td><td>Tempo début 2</td><td>Démarre la temporisation 2.</td></tr>
<tr><td>32</td><td>Déf. sort. dig. A bas</td><td>Régler la sortie digitale A sur bas.</td></tr>
<tr><td>33</td><td>Déf. sort. dig. B bas</td><td>Régler la sortie digitale B sur bas.</td></tr>
<tr><td>38</td><td>Déf. sort. dig. A haut</td><td>Régler la sortie digitale A sur haut.</td></tr>
<tr><td>39</td><td>Déf. sort. dig. B haut</td><td>Régler la sortie digitale B sur haut.</td></tr>
<tr><td>60</td><td>Reset compteur A</td><td>Remet le compteur A à 0.</td></tr>
<tr><td>61</td><td>Reset compteur B</td><td>Remet le compteur B à 0.</td></tr>
<tr><td>70</td><td>Dém. Tempo.3</td><td>Démarre la temporisation 3.</td></tr>
<tr><td>71</td><td>Dém. Tempo.4</td><td>Démarre la temporisation 4.</td></tr>
<tr><td>72</td><td>Dém. Tempo.5</td><td>Démarre la temporisation 5.</td></tr>
<tr><td>73</td><td>Dém. Tempo.6</td><td>Démarre la temporisation 6.</td></tr>
<tr><td>74</td><td>Dém. Tempo.7</td><td>Démarre la temporisation 7.</td></tr>
<tr><td>100</td><td>Réinitialiser défaut</td><td>Réinitialiser le défaut.</td></tr>
</table>
</div>
