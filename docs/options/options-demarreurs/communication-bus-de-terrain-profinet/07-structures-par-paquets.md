# 7 Structures par paquets

## 7.1 Garantir une commande sûre et réussie

Les données écrites dans le module PROFINET restent dans son registre jusqu'à ce qu'elles soient écrasées ou que le module soit réinitialisé. Le module PROFINET ne transfère pas d'ordres doubles consécutifs au démarreur progressif.

- Si le démarreur progressif est lancé par communication par bus de terrain mais arrêté par le LCP ou une entrée distante, un ordre de démarrage identique ne peut pas être utilisé pour redémarrer le démarreur progressif.

- Si le démarreur progressif est contrôlé par l'intermédiaire du LCP ou des entrées distantes (et par les communications de bus de terrain), un ordre de commande doit être immédiatement suivi d'une demande de statut pour confirmer que l'ordre a été traité.

**AVIS!**

**Fonctions disponibles uniquement dans le VLT**<sup>®</sup> **Soft Starter MCD 500 :**

- **Gestion des paramètres.**

- **Double commande de moteur.**

- **Entrées digitales.**

- **Jogging.**

- **Mesure du courant en ampères.**

- **Informations sur la puissance.**

- **Avertissements.**

![](_img/p0016-17.png){width=313px}

**Tableau 7.1 Structure de données E/S de commande**

## 7.3 Ordres d'état (lecture seule)

Les informations concernant l'état du démarreur progressif sont toujours disponibles lorsque le dispositif est raccordé à un démarreur progressif.

**AVIS!**

**Pour les modèles MCD5-0053B et plus petits (ID de modèle de démarreur progressif 1–4), le courant indiqué par l'intermédiaire des registres de communication est 10 fois plus élevé que la valeur réelle.**

**AVIS!**

**Les démarreurs progressifs à boucle ouverte VLT**<sup>®</sup> **Compact Starter MCD 201 ne prennent pas en charge les informations de courant et de température du moteur.**

## 7.2 Ordres de commande (écriture seule)

Utiliser les structures suivantes pour envoyer un ordre de commande au démarreur progressif :

### 7.3.1 Octets 0–1 : État du contrôle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>0–5</td><td>Courant du moteur (%FLC).</td></tr>
<tr><td>6</td><td>Source de l'ordre<br>0 = Hand On.<br>1 = Auto On.</td></tr>
<tr><td>7</td><td>1 = Rampe (démarrage ou arrêt en cours).</td></tr>
<tr><td>8</td><td>1 = Prêt.</td></tr>
<tr><td>9</td><td>1 = Démarrage, fonctionnement ou arrêt en cours.</td></tr>
<tr><td>10</td><td>1 = Arrêté.</td></tr>
<tr><td>11</td><td>1 = Avertissement.</td></tr>
<tr><td>12–15</td><td>Réservé.</td></tr>
</table>
</div>

**Tableau 7.2 Description des octets 0–1**

<span id="page-17"></span>

### 7.3.2 Octets 2–3 : État du démarreur

### 7.3.6 Octets 10–59 : Informations supplémentaires

|**Bits**|**Détails**|||||
|---|---|---|---|---|---|
|0–3|La valeur décimale des bits 0–3 indique l'état du<br>démarreur progressif :<br>0 = Erreur de communication entre le dispositif et le<br>démarreur progressif.<br>1 = Prêt.<br>2 = Démarrage en cours.<br>3 = Fonctionnement en cours.<br>4 = Arrêt en cours.<br>5 = Pas prêt (temporisation de redémarrage, vériﬁcation de<br>température de redémarrage).<br>6 = Arrêté.<br>7 = Menu ouvert (démarrage impossible).<br>8 = Jogging vers l'avant.<br>9 = Jogging inverse.|**Octet Description**<br>10–11 Version<br>12–13 Détails du<br>14–15 Réservé<br>16–17 Réservé<br>18–19 État du|dispositif<br>démarreur<br>progressif|**Bits**<br>0–5<br>6–8<br>9–15<br>0–4|**Détails**<br>Réservé .<br>Version de liste des paramètres<br>de produit.<br>Code type de produit<br>4 = MCD 200<br>7 = MCD 500<br>0 = Réservé .<br>1 = Prêt.<br>2 = Démarrage en cours.|
|4|0 = Séquence de phase négative.<br>1 = Séquence de phase positive.||||3 = Fonctionnement en cours.<br>4 = Arrêt en cours.|
|5|1 = Courant supérieur à FLC.||||5 = Pas prêt (temporisation de|
|6|0 = Non initialisé.<br>1 = Initialisé.||||redémarrage, vériﬁcation de<br>température de redémarrage).|
|7|1 = Erreur de communication entre le dispositif et le<br>démarreur progressif.||||6 = Arrêté.<br>7 = Mode de programmation.|
|8–15 Réservé .|||||8 = Jogging vers l'avant.<br>9 = Jogging inverse.|
|**Tableau 7.3 Description des octets 2–3**||||5<br>6|1 = Avertissement.<br>0 = Non initialisé.|

### 7.3.3 Octets 4–5 : Code d'arrêt

|||||7|1 = Initialisé.<br>0 = Hand On.|
|---|---|---|---|---|---|
|**Bits**|**Détails**||||1 = Auto On.|
|0–15|Voir le chapitre 7.5 Code d'arrêt .|||8<br>9|Réservé .<br>0 = Séquence de phase|
|**Tableau 7.4 Description des octets 4–5**|||||négative.<br>1 = Séquence de phase|
|7.3.4 Octets 6–7 : Courant moteur||||10–15 Voir le chapitre 7.5 Code d'arrêt .|positive.|
|**Bits**|**Détails**|20–21 Courant||0–13|Courant moyen sur les 3|
|0–15|Courant eﬃcace moyen sur les 3 phases.|||14–15 Réservé .|phases.|
|**Tableau 7.5 Courant moteur**||22–23 Courant||0–9|Courant (% de FLC).|
|7.3.5 Octets 8–9 : T° moteur||24–25 Température du|moteur|10–15 Réservé .<br>0–7|Mode thermique de moteur 1<br>(%).|
|**Bits**|**Détails**|||8–15|Mode thermique de moteur 2|
|0–15|Modèle thermique de moteur 1 (%).||||(%).|
|**Tableau 7.6 Description des octets 8–9**||26–27 Puissance 1)<br>28–29 Facteur de<br>30–31 Réservé<br>32–33 Courant|puissance %|0–11<br>12–13 Échelle de puissance.<br>14–15 Réservé .<br>0–7<br>8–15<br>0–13<br>14–15 Réservé .|Puissance.<br>100 % = Facteur de puissance<br>de 1.<br>Réservé .<br>Courant de phase 1 (eﬃcace).|

![](_img/p0017-07.png){width=232px}

![](_img/p0017-08.png){width=191px}

<span id="page-18"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="2">34–35</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 2 (eﬃcace).</td></tr>
<tr><td>14–15</td><td>Réservé.</td></tr>
<tr><td rowspan="2">36–37</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 3 (eﬃcace).</td></tr>
<tr><td>14–15</td><td>Réservé.</td></tr>
<tr><td>38–39</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>40–41</td><td>Réservé</td><td></td><td></td></tr>
<tr><td>42–43</td><td>Réservé</td><td></td><td></td></tr>
<tr><td rowspan="2">44–45</td><td rowspan="2">Numéro de version de liste des paramètres</td><td>0–7</td><td>Version mineure de liste des paramètres.</td></tr>
<tr><td>8–15</td><td>Version majeure de liste des paramètres.</td></tr>
<tr><td>46–47</td><td>État d'entrée digitale</td><td>0–15</td><td>Pour toutes les entrées, 0 = ouverte, 1 = fermée (court-circuit).<br>0 = Démarrage.<br>1 = Arrêt.<br>2 = Reset.<br>3 = Entrée A.<br>4–15 = Réservé.</td></tr>
<tr><td>48–49</td><td>Code d'arrêt</td><td>0–15</td><td>Voir le chapitre 7.5 Code d'arrêt.</td></tr>
<tr><td>50–59</td><td>Réservé</td><td></td><td></td></tr>
</table>
</div>

**Tableau 7.7 Description des octets 10–59**

1) L'échelle de puissance fonctionne comme suit :

0 = Multiplier la puissance par 10 pour obtenir W.

1 = Multiplier la puissance par 100 pour obtenir W.

2 = Puissance (kW).

**ATTENTION**

### COMPORTEMENT IMPRÉVISIBLE

**Changer les valeurs du groupe de paramètres 20-** Factory Parameters (paramètres d'usine) peut entraîner un comportement imprévisible du démarreur progressif.**

- **Ne pas changer les valeurs par défaut des paramètres du groupe de paramètres 20-** Factory Parameters (paramètres d'usine).**

### 7.4.1 Sortie

Utiliser les octets de sortie 2–5 pour lire ou écrire un paramètre dans le démarreur progressif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>2</td><td>0–7</td><td>Numéro de paramètre à lire/écrire.</td></tr>
<tr><td rowspan="4">3</td><td>0</td><td>Réservé.</td></tr>
<tr><td>1</td><td>1 = Lire le paramètre.</td></tr>
<tr><td>2</td><td>1 = Écrire le paramètre.</td></tr>
<tr><td>3–7</td><td>Réservé.</td></tr>
<tr><td>4</td><td>0–7</td><td>Valeur de paramètre d'octet basse pour écrire dans le démarreur progressif/mettre à zéro les valeurs de données à lire.</td></tr>
<tr><td>5</td><td>0–7</td><td>Valeur de paramètre d'octet élevée pour écrire dans le démarreur progressif/mettre à zéro les valeurs de données à lire.</td></tr>
</table>
</div>

3 = Multiplier la puissance par 10 pour obtenir kW.

**Tableau 7.8 Structure des octets de sortie maître à esclave**

## 7.4 Gestion des paramètres (lecture/ écriture)

Le module PROFINET peut lire et écrire des valeurs de paramètres dans le démarreur progressif. Le module gère 1 paramètre à la fois.

Le dispositif référence les paramètres en fonction de leur position dans la liste des paramètres du démarreur progressif.

- Le paramètre numéro 1 correspond au paramètre 1-1 Motor Full Load Current (courant de pleine charge du moteur).

- Le VLT<sup>®</sup> Soft Starter MCD 500 comporte 112 paramètres. Le paramètre 112 correspond au paramètre 20-6 Pedestal Detect (détection de socle).

### 7.4.2 Entrée

Les données de gestion des paramètres provenant du démarreur progressif sont indiquées dans les octets d'entrée 60–53.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>60</td><td>0–7</td><td>Écho de numéro de paramètre.</td></tr>
<tr><td rowspan="3">61</td><td>0</td><td>1 = Numéro de paramètre non valide.</td></tr>
<tr><td>1</td><td>1 = Valeur de paramètre non valide.</td></tr>
<tr><td>2–7</td><td>Réservé.</td></tr>
<tr><td>62</td><td>0–7</td><td>Valeur de paramètre d'octet basse lue dans le démarreur progressif.</td></tr>
<tr><td>63</td><td>0–7</td><td>Valeur de paramètre d'octet élevée lue dans le démarreur progressif.</td></tr>
</table>
</div>

**Tableau 7.9 Structure des octets d'entrée maître à esclave**

<span id="page-19"></span>

## 7.5 Code d'arrêt

Les codes d'arrêt sont rapportés dans les registres 30241 et 30254 (mode standard) et le registre 40604 (mode antérieur).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code d'arrêt</strong></th><th><strong>Description</strong></th><th><strong>MCD 201</strong></th><th><strong>MCD 202</strong></th><th><strong>MCD 500</strong></th></tr>
<tr><td>0</td><td>Pas d'arrêt</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>1</td><td>Temps de démarrage excessif</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>2</td><td>Surcharge moteur</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>3</td><td>Thermistance moteur</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>4</td><td>Déséquilibre du courant</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>5</td><td>Fréquence moteur</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>6</td><td>Séquence de phase</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>7</td><td>Surcourant instantané</td><td></td><td></td><td>✓</td></tr>
<tr><td>8</td><td>Perte de puissance</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>9</td><td>Sous-courant</td><td></td><td></td><td>✓</td></tr>
<tr><td>10</td><td>Surtempérature du dissipateur de chaleur</td><td></td><td></td><td>✓</td></tr>
<tr><td>11</td><td>Raccordement du moteur</td><td></td><td></td><td>✓</td></tr>
<tr><td>12</td><td>Déclenchement de l'entrée A</td><td></td><td></td><td>✓</td></tr>
<tr><td>13</td><td>FLC trop élevé</td><td></td><td></td><td>✓</td></tr>
<tr><td>14</td><td>Option non acceptée (fonction non disponible en triangle intérieur)</td><td></td><td></td><td>✓</td></tr>
<tr><td>15</td><td>Communication de démarreur progressif (entre le dispositif et le démarreur progressif)</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>16</td><td>Communication de réseau (entre le dispositif et le démarreur progressif)</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>17</td><td>Erreur interne x (où x est le code de défaut indiqué dans le Tableau 7.11)</td><td></td><td></td><td>✓</td></tr>
<tr><td>23</td><td>Paramètre hors gamme</td><td></td><td></td><td>✓</td></tr>
<tr><td>25</td><td>Échec de bipasse (contacteur de bipasse)</td><td></td><td></td><td>✓</td></tr>
<tr><td>26</td><td>Perte de phase L1</td><td></td><td></td><td>✓</td></tr>
<tr><td>27</td><td>Perte de phase L2</td><td></td><td></td><td>✓</td></tr>
<tr><td>28</td><td>Perte de phase L3</td><td></td><td></td><td>✓</td></tr>
<tr><td>29</td><td>L1-T1 en court-circuit</td><td></td><td></td><td>✓</td></tr>
<tr><td>30</td><td>L2-T2 en court-circuit</td><td></td><td></td><td>✓</td></tr>
<tr><td>31</td><td>L3-T3 en court-circuit</td><td></td><td></td><td>✓</td></tr>
<tr><td>33<sup>1)</sup></td><td>Temps - surcourant (surcharge bipasse)</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>35</td><td>Batterie/horloge</td><td></td><td></td><td>✓</td></tr>
<tr><td>36</td><td>Circuit de thermistance</td><td></td><td></td><td>✓</td></tr>
</table>
</div>

### 7.5.1 Erreur interne X

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Erreur interne</strong></th><th><strong>Message aﬃché sur le LCP</strong></th></tr>
<tr><td>70–72</td><td>Erreur lecture courant Lx</td></tr>
<tr><td>73</td><td>ATTENTION ! Couper l'alimentation secteur</td></tr>
<tr><td>74–76</td><td>Raccordement du moteur Tx</td></tr>
<tr><td>77–79</td><td>Échec d'allumage Px</td></tr>
<tr><td>80–82</td><td>Échec VZC Px</td></tr>
<tr><td>83</td><td>Tension de commande faible</td></tr>
<tr><td>84–98</td><td>Erreur interne x<br>Contacter le fournisseur local en lui indiquant le code de défaut (X).</td></tr>
</table>
</div>

**Tableau 7.11 Code d'erreur interne associé au code d'arrêt 17**

**Tableau 7.10 Codes d'arrêt**

1) Pour le MCD 500, la protection temps - surcourant n'est disponible que sur les modèles à bipasse interne.

<span id="page-20"></span>
