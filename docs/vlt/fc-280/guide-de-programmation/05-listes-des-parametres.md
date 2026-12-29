# 5 Listes des paramètres

## 5.1 Introduction

### 5.1.1 Réglages par défaut

### Changements pendant le fonctionnement

TRUE (vrai) signifie que le paramètre peut être modifié alors que le variateur de fréquence fonctionne et FALSE (faux) signifie que ce dernier doit être arrêté avant de procéder à une modification.

## 4 process

Tous les process : Le paramètre peut être réglé séparément dans chacun des 4 process. Un même paramètre peut donc avoir 4 valeurs de données différentes. 1 process : la valeur des données est la même dans tous les process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de données</strong></th><th><strong>Description</strong></th><th><strong>Type</strong></th></tr>
<tr><td>2</td><td>Nombre entier 8 bits</td><td>Int8</td></tr>
<tr><td>3</td><td>Nombre entier 16 bits</td><td>Int16</td></tr>
<tr><td>4</td><td>Nombre entier 32 bits</td><td>Int32</td></tr>
<tr><td>5</td><td>Non signé 8 bits</td><td>Uint8</td></tr>
<tr><td>6</td><td>Non signé 16 bits</td><td>Uint16</td></tr>
<tr><td>7</td><td>Non signé 32 bits</td><td>Uint32</td></tr>
<tr><td>9</td><td>Chaîne visible</td><td>VisStr</td></tr>
<tr><td>33</td><td>Valeur normalisée 2 octets</td><td>N2</td></tr>
<tr><td>35</td><td>Séquence de bits de 16 variables booléennes</td><td>V2</td></tr>
<tr><td>54</td><td>Diﬀérence de temps sans date</td><td>TimD</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice de conversion</strong></th><th><strong>Facteur de conversion</strong></th></tr>
<tr><td>100</td><td>1</td></tr>
<tr><td>75</td><td>3600000</td></tr>
<tr><td>74</td><td>3600</td></tr>
<tr><td>70</td><td>60</td></tr>
<tr><td>67</td><td>1/60</td></tr>
<tr><td>6</td><td>1000000</td></tr>
<tr><td>5</td><td>100000</td></tr>
<tr><td>4</td><td>10000</td></tr>
<tr><td>3</td><td>1000</td></tr>
<tr><td>2</td><td>100</td></tr>
<tr><td>1</td><td>10</td></tr>
<tr><td>0</td><td>1</td></tr>
<tr><td>-1</td><td>0,1</td></tr>
<tr><td>-2</td><td>0,01</td></tr>
<tr><td>-3</td><td>0,001</td></tr>
<tr><td>-4</td><td>0,0001</td></tr>
<tr><td>-5</td><td>0,00001</td></tr>
<tr><td>-6</td><td>0,000001</td></tr>
<tr><td>-7</td><td>0,0000001</td></tr>
</table>
</div>

**Tableau 5.2 Tableau de conversion**

**Tableau 5.1 Type de données**

### 5.1.2 Conversion

Les caractéristiques de chaque paramètre sont données en réglage d'usine. Les valeurs de paramètre ne sont transmises que sous la forme de nombres entiers. Les facteurs de conversion sont donc utilisés pour transmettre des nombres décimaux.

Le Paramétre 4-12 Vitesse moteur limite basse [Hz] a un facteur de conversion de 0,1. Pour régler la fréquence minimale sur 10 Hz, transmettre la valeur 100. Un facteur de conversion de 0,1 signifie que la valeur transmise est multipliée par 0,1. La valeur 100 est donc lue sous la forme 10,0.

Exemples :

0 s⇒indice de conversion 0

0,00 s⇒indice de conversion -2

0 ms⇒indice de conversion -3 0,00 ms⇒indice de conversion -5

<span id="page-113"></span>

### 5.1.3 Paramètres actifs/inactifs dans les différents modes de contrôle d'entraînement

+ indique que le paramètre est actif sous ce mode.

- indique que le paramètre est inactif sous ce mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramétre 1-10 Motor Construction</strong></th><th colspan="2"><strong>Moteur CA</strong></th></tr>
<tr><td><strong>Paramétre 1-01 Motor Control Principle</strong></td><td><strong>Mode U/f</strong></td><td><strong>VVC<sup>+</sup></strong></td></tr>
<tr><td colspan="3">Paramétre 1-00 Mode Conﬁg.</td></tr>
<tr><td>[0] Boucle ouverte vitesse</td><td>+</td><td>+</td></tr>
<tr><td>[1] Boucle fermée vit.</td><td>-</td><td>+</td></tr>
<tr><td>[2] Couple</td><td>-</td><td>+</td></tr>
<tr><td>[3] Boucle fermée</td><td>+</td><td>+</td></tr>
<tr><td>[4] Boucl.ouverte couple</td><td>-</td><td>+</td></tr>
<tr><td>[7] Boucl.ouv. vit. PID ét.</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-03 Caract.couple</td><td>-</td><td>+<sup>1, 2, 3)</sup></td></tr>
<tr><td>Paramétre 1-06 Sens horaire</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-20 Puissance moteur [kW]<br>(paramétre 0-03 Regional Settings = [0] International)</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-22 Tension moteur</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-23 Fréq. moteur</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-24 Courant moteur</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-25 Vit.nom.moteur</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-29 Adaptation auto. au moteur (AMA)</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-30 Résistance stator (Rs)</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-33 Réactance fuite stator (X1)</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-35 Réactance principale (Xh)</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-39 Pôles moteur</td><td>+</td><td>+</td></tr>
</table>
</div>

**Tableau 5.3 Paramètres actifs/inactifs**

- 1) Couple constant

2) Couple variable

3) AEO

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramétre 1-10 Construction moteur</strong></th><th colspan="2"><strong>Moteur CA</strong></th></tr>
<tr><td><strong>Paramétre 1-01 Principe Contrôle Moteur</strong></td><td><strong>Mode U/f</strong></td><td><strong>VVC<sup>+</sup></strong></td></tr>
<tr><td>Paramétre 1-50 Magnétisation moteur à vitesse nulle</td><td>-</td><td>+</td></tr>
<tr><td>Paramétre 1-52 Magnétis. normale vitesse min [Hz]</td><td>-</td><td>+</td></tr>
<tr><td>Paramétre 1-55 Caract. V/f - U</td><td>+</td><td>-</td></tr>
<tr><td>Paramétre 1-56 Caract. V/f - f</td><td>+</td><td>-</td></tr>
<tr><td>Paramétre 1-60 Comp.charge à vit.basse</td><td>-</td><td>+</td></tr>
<tr><td>Paramétre 1-61 Compens. de charge à vitesse élevée</td><td>-</td><td>+</td></tr>
<tr><td>Paramétre 1-62 Comp. gliss.</td><td>-</td><td>+<sup>4)</sup></td></tr>
<tr><td>Paramétre 1-63 Cste tps comp.gliss.</td><td>+<sup>5)</sup></td><td>+</td></tr>
<tr><td>Paramétre 1-64 Amort. résonance</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-65 Tps amort.resonance</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-71 Retard démar.</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-72 Fonction au démar.</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-73 Démarr. volée</td><td>-</td><td>+</td></tr>
<tr><td>Paramétre 1-75 Vit.de dém.[Hz]</td><td>-</td><td>+</td></tr>
<tr><td>Paramétre 1-76 Courant Démar.</td><td>-</td><td>+</td></tr>
</table>
</div>

**Tableau 5.4 Paramètres actifs/inactifs**

- 4) Inutilisé lorsque paramétre 1-03 Caract.couple = VT.

- 5) Partie de l'atténuation des résonances.

<span id="page-114"></span>

### Listes des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramétre 1-10 Construction moteur</strong></th><th colspan="2"><strong>Moteur CA</strong></th></tr>
<tr><td><strong>Paramétre 1-01 Principe Contrôle Moteur</strong></td><td><strong>Mode U/f</strong></td><td><strong>VVC<sup>+</sup></strong></td></tr>
<tr><td>Paramétre 1-80 Fonction à l'arrêt</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-82 Vit. min. pour fonct. à l'arrêt [Hz]</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-90 Protect. thermique mot.</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 1-93 Source Thermistance</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-00 I maintien CC</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-01 Courant frein CC</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-02 Temps frein CC</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-04 Vitesse frein CC [Hz]</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-10 Fonction Frein et Surtension</td><td>+<sup>6)</sup></td><td>+</td></tr>
<tr><td>Paramétre 2-11 Frein Res (ohm)</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-12 P. kW Frein Res.</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-16 Courant max. frein CA</td><td>-</td><td>+</td></tr>
<tr><td>Paramétre 2-17 Contrôle Surtension</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-19 Gain surtension</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-20 Activation courant frein.</td><td>+</td><td>+</td></tr>
<tr><td>Paramétre 2-22 Activation vit. Frein[Hz]</td><td>+</td><td>+</td></tr>
</table>
</div>

**Tableau 5.5 Paramètres actifs/inactifs**

6) Pas de freinage CA

<span id="page-115"></span>

## 5.2 Listes des paramètres

### 5.2.1 0- Fonction./Affichage

|**Numé**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**|**Indice de**|**Type**|
|---|---|---|---|---|---|---|
|**ro de**<br>**para**||||**en cours de**<br>**fonction-**|**conversion**||
|**mètre**||||**nement**|||
|**0-0* Basic Settings**|||||||
|0-01|Langue|[0] English|1 set-up|TRUE|-|Uint8|
|0-02|Unité vit. mot.|[1] Hz|2 set-ups|FALSE|-|Uint8|
|0-03|Réglages régionaux|[0] International|1 set-up|FALSE|-|Uint8|
|0-04|État exploi. à mise ss tension|[1] Arr.forcé, réf.mémor|All set-ups|TRUE|-|Uint8|
|0-06|Type réseau|ExpressionLimit|1 set-up|FALSE|-|Uint8|
|0-07|Freinage CC auto IT|[1] Actif|1 set-up|FALSE|-|Uint8|
|**0-1* Gestion process**|||||||
|0-10|Process actuel|[1] Proc.1|1 set-up|TRUE|-|Uint8|
|0-11|Programmer process|[9] Process actuel|1 set-up|TRUE|-|Uint8|
|0-12|Ce réglage lié à|[20] Lié|All set-ups|FALSE|-|Uint8|
|0-14|Lecture: prog. process/canal|0 N/A|All set-ups|TRUE|0|Int32|
|0-16|Application Selection|[0] None|1 set-up|FALSE|-|Uint8|
|**0-2* Ecran LCP**|||||||
|0-20|Affich. ligne 1.1 petit|1602|All set-ups|TRUE|-|Uint16|
|0-21|Affich. ligne 1.2 petit|1614|All set-ups|TRUE|-|Uint16|
|0-22|Affich. ligne 1.3 petit|1610|All set-ups|TRUE|-|Uint16|
|0-23|Affich. ligne 2 grand|1613|All set-ups|TRUE|-|Uint16|
|0-24|Affich. ligne 3 grand|1502|All set-ups|TRUE|-|Uint16|
|**0-3* Lecture LCP**|||||||
|0-30|Unité lect. déf. par utilisateur|[1] %|1 set-up|TRUE|-|Uint8|
|0-31|Val.min.lecture déf.par utilis.|0 CustomReadoutUnit|1 set-up|TRUE|-2|Int32|
|0-32|Val.max. déf. par utilis.|100 CustomReadoutUnit|1 set-up|TRUE|-2|Int32|
|0-37|Affich. texte 1|[]|1 set-up|TRUE|0|VisStr[21]|
|0-38|Affich. texte 2|[]|1 set-up|TRUE|0|VisStr[26]|
|0-39|Affich. texte 3|[]|1 set-up|TRUE|0|VisStr[26]|
|**0-4* Clavier LCP**|||||||
|0-40|Touche [Hand on] sur LCP|[1] Activé|All set-ups|TRUE|-|Uint8|
|0-42|Touche [Auto on] sur LCP|[1] Activé|All set-ups|TRUE|-|Uint8|
|0-44|Touche [Off/Reset] sur LCP|[1] Activé|All set-ups|TRUE|-|Uint8|
|**0-5* Copie/Sauvegarde**|||||||
|0-50|Copie LCP|[0] Pas de copie|1 set-up|FALSE|-|Uint8|
|0-51|Copie process|[0] Pas de copie|1 set-up|FALSE|-|Uint8|
|**0-6* Mot de passe**|||||||
|0-60|Mt de passe menu princ.|0 N/A|1 set-up|TRUE|0|Uint16|

<span id="page-116"></span>

### 5.2.2 1- Charge et moteur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>1-0* Réglages généraux</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-00</td><td>Mode Conﬁg.</td><td>[0] Boucle ouverte vitesse</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-01</td><td>Principe Contrôle Moteur</td><td>[1] VVCplus</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-03</td><td>Caract.couple</td><td>[0] Compresseur CT</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-06</td><td>Sens horaire</td><td>[0] Normal</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-08</td><td>Motor Control Bandwidth</td><td>ExpressionLimit</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>1-1* Sélection Moteur</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-10</td><td>Construction moteur</td><td>[0] Asynchron</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-14</td><td>Amort. facteur gain</td><td>120 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>1-15</td><td>Const. temps de ﬁltre faible vitesse</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>1-16</td><td>Const. temps de ﬁltre vitesse élevée</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>1-17</td><td>Const. temps de ﬁltre tension</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>1-2* Motor Data</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-20</td><td>Puissance moteur [kW]</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-22</td><td>Tension moteur</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td>1-23</td><td>Fréq. moteur</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td>1-24</td><td>Courant moteur</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>1-25</td><td>Vit.nom.moteur</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>67</td><td>Uint16</td></tr>
<tr><td>1-26</td><td>Couple nominal cont. moteur</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Uint32</td></tr>
<tr><td>1-29</td><td>Adaptation auto. au moteur (AMA)</td><td>[0] Inactif</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>1-3* Données mot. av. I</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-30</td><td>Résistance stator (Rs)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-3</td><td>Uint32</td></tr>
<tr><td>1-31</td><td>Résistance rotor (Rr)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-3</td><td>Uint32</td></tr>
<tr><td>1-33</td><td>Réactance fuite stator (X1)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-3</td><td>Uint32</td></tr>
<tr><td>1-35</td><td>Réactance principale (Xh)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>1-37</td><td>Inductance axe d (Ld)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-6</td><td>Int32</td></tr>
<tr><td>1-38</td><td>Inductance axe q(Lq)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-6</td><td>Int32</td></tr>
<tr><td>1-39</td><td>Pôles moteur</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>1-4* Données mot. av. II</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-40</td><td>FCEM à 1000 tr/min.</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td>1-42</td><td>Longueur câble moteur</td><td>50 m</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
<tr><td>1-43</td><td>Longueur câble moteur (pieds)</td><td>164 ft</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td>1-44</td><td>d-axis Inductance Sat. (LdSat)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-6</td><td>Int32</td></tr>
<tr><td>1-45</td><td>q-axis Inductance Sat. (LqSat)</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-6</td><td>Int32</td></tr>
<tr><td>1-46</td><td>Gain détection position</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>1-48</td><td>Current at Min Inductance for d-axis</td><td>100 %</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Int16</td></tr>
<tr><td>1-49</td><td>Courant à inductance min.</td><td>100 %</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>1-5* Load Indep. Setting</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-50</td><td>Magnétisation moteur à vitesse nulle</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>1-52</td><td>Magnétis. normale vitesse min [Hz]</td><td>1 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>1-55</td><td>Caract. V/f - U</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>1-56</td><td>Caract. V/f - f</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>1-6* Load Depen. Setting</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-60</td><td>Comp.charge à vit.basse</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>1-61</td><td>Compens. de charge à vitesse élevée</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>1-62</td><td>Comp. gliss.</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>1-63</td><td>Cste tps comp.gliss.</td><td>0.1 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>1-64</td><td>Amort. résonance</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
</table>
</div>

<span id="page-117"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>1-65</td><td>Tps amort.resonance</td><td>0.005 s</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td>1-66</td><td>Courant min. à faible vitesse</td><td>50 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>1-7* Start Adjustments</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-70</td><td>Mode de démarrage PM</td><td>[0] Détection position rotor</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-71</td><td>Retard démar.</td><td>0 s</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint8</td></tr>
<tr><td>1-72</td><td>Fonction au démar.</td><td>[2] Roue libre temporisé</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-73</td><td>Démarr. volée</td><td>[0] Désactivé</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-75</td><td>Vit.de dém.[Hz]</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>1-76</td><td>Courant Démar.</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>1-78</td><td>Vit. max. démar. compress. [Hz]</td><td>0 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>1-79</td><td>Tps max. démar. comp. avant arrêt</td><td>5 s</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>1-8* Stop Adjustments</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-80</td><td>Fonction à l'arrêt</td><td>[0] Roue libre</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-82</td><td>Vit. min. pour fonct. à l'arrêt [Hz]</td><td>0 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>1-83</td><td>Fonction de stop précis</td><td>[0] Stop précis rampe</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-84</td><td>Valeur compteur stop précis</td><td>100000 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>1-85</td><td>Tempo. arrêt compensé en vitesse</td><td>10 ms</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint8</td></tr>
<tr><td>1-88</td><td>AC Brake Gain</td><td>1.4 N/A</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>1-9* T° moteur</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1-90</td><td>Protect. thermique mot.</td><td>[0] Absence protection</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>1-93</td><td>Source Thermistance</td><td>[0] Aucun</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

### 5.2.3 2- Freins

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁ-cation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>2-0* Frein-CC</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2-00</td><td>I maintien/préchauﬀ.CC</td><td></td><td>50 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>2-01</td><td>Courant frein CC</td><td></td><td>50 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>2-02</td><td>Temps frein CC</td><td></td><td>10 s</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>2-04</td><td>Vitesse frein CC [Hz]</td><td></td><td>0 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>2-06</td><td>Courant de parking</td><td></td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>2-07</td><td>Temps de parking</td><td></td><td>3 s</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>2-1* Brake Energy Funct.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2-10</td><td>Fonction Frein et Surtension</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>2-11</td><td>Frein Res (ohm)</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>2-12</td><td>P. kW Frein Res.</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>2-14</td><td>Réduc tens frein</td><td></td><td>0 V</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>uint16</td></tr>
<tr><td>2-16</td><td>Courant max. frein CA</td><td></td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>2-17</td><td>Contrôle Surtension</td><td></td><td>[0] Désactivé</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>2-19</td><td>Gain surtension</td><td></td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>2-2* Mechanical Brake</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2-20</td><td>Activation courant frein.</td><td></td><td>0 A</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>2-22</td><td>Activation vit. Frein[Hz]</td><td></td><td>0 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>2-23</td><td>Activation retard frein</td><td></td><td>0 s</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint8</td></tr>
</table>
</div>

<span id="page-118"></span>

### 5.2.4 3- Référence / rampes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>3-0* Limites de réf.</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-00</td><td>Plage de réf.</td><td>[0] Min - Max</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-01</td><td>Réf/Unité retour</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-02</td><td>Référence minimale</td><td>0 ReferenceFeed-backUnit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>3-03</td><td>Réf. max.</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>3-04</td><td>Fonction référence</td><td>[0] Somme</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>3-1* Consignes</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-10</td><td>Réf.prédéﬁnie</td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Int16</td></tr>
<tr><td>3-11</td><td>Fréq.Jog. [Hz]</td><td>5 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>3-12</td><td>Rattrap/ralentiss</td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Int16</td></tr>
<tr><td>3-14</td><td>Réf.prédéf.relative</td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Int16</td></tr>
<tr><td>3-15</td><td>Source référence 1</td><td>[1] Entrée ANA 53</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-16</td><td>Source référence 2</td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-17</td><td>Source référence 3</td><td>[11] Référence bus locale</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-18</td><td>Echelle réf.relative</td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>3-4* Rampe 1</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-40</td><td>Type rampe 1</td><td>[0] Linéaire</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-41</td><td>Temps d'accél. rampe 1</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>3-42</td><td>Temps décél. rampe 1</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>3-5* Rampe 2</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-50</td><td>Type rampe 2</td><td>[0] Linéaire</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-51</td><td>Temps d'accél. rampe 2</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>3-52</td><td>Temps décél. rampe 2</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>3-6* Ramp 3</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-60</td><td>Type rampe 3</td><td>[0] Linéaire</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-61</td><td>Temps d'accél. rampe 3</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>3-62</td><td>Temps décél. rampe 3</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>3-7* Ramp 4</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-70</td><td>Type rampe 4</td><td>[0] Linéaire</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-71</td><td>Temps d'accél. rampe 4</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>3-72</td><td>Temps décél. rampe 4</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>3-8* Autres rampes</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-80</td><td>Tps rampe Jog.</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>3-81</td><td>Temps rampe arrêt rapide</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>3-9* Digital Pot.Meter</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3-90</td><td>Dimension de pas</td><td>0.10 %</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>3-92</td><td>Restauration de puissance</td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>3-93</td><td>Limite maximale</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>3-94</td><td>Limite minimale</td><td>-100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>3-95</td><td>Retard de rampe</td><td>1000 ms</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>uint32</td></tr>
<tr><td>3-96</td><td>Maximum Limit Switch Reference</td><td>25 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
</table>
</div>

<span id="page-119"></span>

### 5.2.5 4- Limites/avertis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>4-1* Limites moteur</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4-10</td><td>Direction vit. moteur</td><td>[0] Sens horaire</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>4-11</td><td>Vit. mot., limite infér. [tr/min]</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>67</td><td>Uint16</td></tr>
<tr><td>4-12</td><td>Vitesse moteur limite basse [Hz]</td><td>0 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>4-13</td><td>Vit.mot., limite supér. [tr/min]</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>67</td><td>Uint16</td></tr>
<tr><td>4-14</td><td>Vitesse moteur limite haute [Hz]</td><td>65 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>4-16</td><td>Mode moteur limite couple</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>4-17</td><td>Mode générateur limite couple</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>4-18</td><td>Limite courant</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>4-19</td><td>Frq.sort.lim.hte</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>4-2* Limit Factors</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4-20</td><td>Source facteur limite de couple</td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>4-21</td><td>Source facteur vitesse limite</td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>4-22</td><td>Break Away Boost</td><td>[0] Oﬀ</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>4-3* Surv. retour mot.</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4-30</td><td>Fonction perte signal de retour moteur</td><td>[2] Alarme</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>4-31</td><td>Erreur vitesse signal de retour moteur</td><td>20 Hz</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>4-32</td><td>Fonction tempo. signal de retour moteur</td><td>0.05 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>4-4* Adj. Warnings 2</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4-40</td><td>Warning Freq. Low</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>uint16</td></tr>
<tr><td>4-41</td><td>Warning Freq. High</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>uint16</td></tr>
<tr><td>4-42</td><td>Adjustable Temperature Warning</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>4-5* Rég.Avertis.</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4-50</td><td>Avertis. courant bas</td><td>0 A</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>4-51</td><td>Avertis. courant haut</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>4-54</td><td>Avertis. référence basse</td><td>-4999 N/A</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>4-55</td><td>Avertis. référence haute</td><td>4999 N/A</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>4-56</td><td>Avertis.retour bas</td><td>-4999 ProcessCtrlUnit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>4-57</td><td>Avertis.retour haut</td><td>4999 ProcessCtrlUnit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>4-58</td><td>Surv. phase mot.</td><td>[1] Alarme 100 ms</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>4-6* Bipasse vit.</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4-61</td><td>Bipasse vitesse de [Hz]</td><td>0 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>4-63</td><td>Bipasse vitesse à [Hz]</td><td>0 Hz</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
</table>
</div>

### 5.2.6 5- E/S Digitale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>5-0* Mode E/S digitales</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-00</td><td>Mode E/S digital</td><td></td><td>[0] PNP</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-01</td><td>Mode born.27</td><td></td><td>[0] Entrée</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>5-1* Entrées digitales</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-10</td><td>E.digit.born.18</td><td></td><td>[8] Démarrage</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-11</td><td>E.digit.born.19</td><td></td><td>[10] Inversion</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-12</td><td>E.digit.born.27</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-13</td><td>E.digit.born.29</td><td></td><td>[14] Jogging</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

<span id="page-120"></span>

### Listes des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>5-14</td><td>E.digit.born.32</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-15</td><td>E.digit.born.33</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-19</td><td>Arrêt de sécurité borne 37</td><td></td><td>[1] Arrêt sécurité alarme</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>5-3* Sorties digitales</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-30</td><td>S.digit.born.27</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-34</td><td>On Delay, Digital Output</td><td></td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>uint16</td></tr>
<tr><td>5-35</td><td>Oﬀ Delay, Digital Output</td><td></td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>uint16</td></tr>
<tr><td colspan="2"><strong>5-4* Relais</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-40</td><td>Fonction relais</td><td></td><td>[1] Comm.prete</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-41</td><td>Relais, retard ON</td><td></td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>5-42</td><td>Relais, retard OFF</td><td></td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>5-5* Entrée impulsions</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-50</td><td>F.bas born.29</td><td></td><td>4 Hz</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>5-51</td><td>F.haute born.29</td><td></td><td>32000 Hz</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>5-52</td><td>Val.ret./Réf.bas.born.29</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>5-53</td><td>Val.ret./Réf.haut.born.29</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>5-55</td><td>F.bas born.33</td><td></td><td>4 Hz</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>5-56</td><td>F.haute born.33</td><td></td><td>32000 Hz</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>5-57</td><td>Val.ret./Réf.bas.born.33</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>5-58</td><td>Val.ret./Réf.haut.born.33</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td colspan="2"><strong>5-6* Sortie impulsions</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-60</td><td>Fréq.puls./S.born.27</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>5-62</td><td>Fréq. max. sortie impulsions 27</td><td></td><td>5000 Hz</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td colspan="2"><strong>5-7* Entrée cod. 24V</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-70</td><td>Pts/tr cod.born.32 33</td><td></td><td>1024 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td>5-71</td><td>Sens cod.born.32 33</td><td></td><td>[0] Sens horaire</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>5-9* Contrôle par bus</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5-90</td><td>Ctrl bus sortie dig.&amp;relais</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>5-93</td><td>Ctrl par bus sortie impulsions 27</td><td></td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>5-94</td><td>Tempo. prédéﬁnie sortie impulsions 27</td><td></td><td>0 %</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
</table>
</div>

### 5.2.7 6- E/S ana.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>6-0* Mode E/S ana.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>6-00</td><td>Temporisation/60</td><td></td><td>10 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>6-01</td><td>Fonction/Tempo60</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>6-1* Entrée ANA 53</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>6-10</td><td>Ech.min.U/born.53</td><td></td><td>0.07 V</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>6-11</td><td>Ech.max.U/born.53</td><td></td><td>10 V</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>6-14</td><td>Val.ret./Réf.bas.born.53</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>6-15</td><td>Val.ret./Réf.haut.born.53</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>6-16</td><td>Const.tps.ﬁl.born.53</td><td></td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>6-18</td><td>Terminal 53 Digital Input</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>6-19</td><td>Terminal 53 mode</td><td></td><td>[1] Tension</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>6-2* Entrée ANA 54</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>6-20</td><td>Ech.min.U/born.54</td><td></td><td>0.07 V</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
</table>
</div>

<span id="page-121"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>6-21</td><td>Ech.max.U/born.54</td><td></td><td>10 V</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>6-22</td><td>Ech.min.I/born.54</td><td></td><td>4 mA</td><td>All set-ups</td><td>TRUE</td><td>-5</td><td>Uint16</td></tr>
<tr><td>6-23</td><td>Ech.max.I/born.54</td><td></td><td>20 mA</td><td>All set-ups</td><td>TRUE</td><td>-5</td><td>Uint16</td></tr>
<tr><td>6-24</td><td>Val.ret./Réf.bas.born.54</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>6-25</td><td>Val.ret./Réf.haut.born.54</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>6-26</td><td>Const.tps.ﬁl.born.54</td><td></td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>6-29</td><td>Mode born.54</td><td></td><td>[1] Tension</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>6-9* Sortie analog./dig. 42</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>6-90</td><td>Terminal 42 Mode</td><td></td><td>[0] 0-20 mA</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>6-91</td><td>Sortie ANA borne 42</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>6-92</td><td>Terminal 42 Digital Output</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>6-93</td><td>Echelle min s.born.42</td><td></td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>6-94</td><td>Echelle max s.born.42</td><td></td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>6-96</td><td>Ctrl bus sortie born. 42</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>6-98</td><td>Type variateur</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
</table>
</div>

### 5.2.8 7- Contrôleurs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>7-0* Speed PID Ctrl.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7-00</td><td>PID vit.source ret.</td><td></td><td>[20] None</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-02</td><td>PID vit.gain P</td><td></td><td>0.015 N/A</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td>7-03</td><td>PID vit.tps intég.</td><td></td><td>8 ms</td><td>All set-ups</td><td>TRUE</td><td>-4</td><td>Uint32</td></tr>
<tr><td>7-04</td><td>PID vit.tps diﬀ.</td><td></td><td>30 ms</td><td>All set-ups</td><td>TRUE</td><td>-4</td><td>Uint16</td></tr>
<tr><td>7-05</td><td>PID vit.limit gain D</td><td></td><td>5 N/A</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>7-06</td><td>PID vit.tps ﬁltre</td><td></td><td>10 ms</td><td>All set-ups</td><td>TRUE</td><td>-4</td><td>Uint16</td></tr>
<tr><td>7-07</td><td>Speed PID Feedback Gear Ratio</td><td></td><td>1 N/A</td><td>All set-ups</td><td>FALSE</td><td>-4</td><td>Uint32</td></tr>
<tr><td>7-08</td><td>Speed PID Feed Forward Factor</td><td></td><td>0 %</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>7-1* Torque PID Ctrl.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7-12</td><td>PI couple/Gain P</td><td></td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>7-13</td><td>Tps intégr. PI couple</td><td></td><td>0.020 s</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>7-2* PIDproc/ctrl retour</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7-20</td><td>PID proc./1 retour</td><td></td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-22</td><td>PID proc./2 retours</td><td></td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>7-3* PID proc./Régul.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7-30</td><td>PID proc./Norm.Inv.</td><td></td><td>[0] Normal</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-31</td><td>Anti-satur. PID</td><td></td><td>[1] Actif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-32</td><td>PID proc./Fréq.dém.</td><td></td><td>0 RPM</td><td>All set-ups</td><td>TRUE</td><td>67</td><td>Uint16</td></tr>
<tr><td>7-33</td><td>PID proc./Gain P</td><td></td><td>0.01 N/A</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>7-34</td><td>PID proc./Tps intégral.</td><td></td><td>9999 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>7-35</td><td>PID proc./Tps diﬀ.</td><td></td><td>0 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>7-36</td><td>PID proc./ Limit.gain D.</td><td></td><td>5 N/A</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>7-38</td><td>Facteur d'anticipation PID process</td><td></td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>7-39</td><td>Largeur de bande sur réf.</td><td></td><td>5 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>7-4* Process PID av. I</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7-40</td><td>Process PID I-part Reset</td><td></td><td>[0] Non</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-41</td><td>Process PID Output Neg. Clamp</td><td></td><td>-100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
</table>
</div>

<span id="page-122"></span>

### Listes des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>7-42</td><td>Process PID Output Pos. Clamp</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>7-43</td><td>Process PID Gain Scale at Min. Ref.</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>7-44</td><td>Process PID Gain Scale at Max. Ref.</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>7-45</td><td>Process PID Feed Fwd Resource</td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-46</td><td>Process PID Feed Fwd Normal/ Inv. Ctrl.</td><td>[0] Normal</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-48</td><td>PCD Feed Forward</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>7-49</td><td>Process PID Output Normal/ Inv. Ctrl.</td><td>[0] Normal</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>7-5* Process PID av. II</strong></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7-50</td><td>PID proc./PID étendu</td><td>[1] Activé</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-51</td><td>Process PID Feed Fwd Gain</td><td>1 N/A</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>7-52</td><td>Controls dynamics of the feed-forward signal when ramping up.</td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>7-53</td><td>Process PID Feed Fwd Ramp down</td><td>0.01 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>7-56</td><td>Process PID Ref. Filter Time</td><td>0.001 s</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td>7-57</td><td>Process PID Fb. Filter Time</td><td>0.001 s</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>7-6* Conv. sign. retour</strong></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7-60</td><td>Conversion retour 1</td><td>[0] Linéaire</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>7-62</td><td>Conversion retour 2</td><td>[0] Linéaire</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

### 5.2.9 8- Comm. et options

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>8-0* General Settings</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-01</td><td>Type contrôle</td><td>[0] Digital. et mot ctrl.</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-02</td><td>Source mot de contrôle</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-03</td><td>Ctrl.Action dépas.tps</td><td>1 s</td><td>1 set-up</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>8-04</td><td>Mot de ctrl.Fonct.dépas.tps</td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-07</td><td>Activation diagnostic</td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>8-1* Ctrl. Word Settings</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-10</td><td>Proﬁl de ctrl</td><td>[0] Proﬁl FC</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-14</td><td>Mot contrôle conﬁgurable</td><td>[1] Proﬁl par défaut</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-19</td><td>Product Code</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>8-3* FC Port Settings</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-30</td><td>Protocole</td><td>[0] FC</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-31</td><td>Adresse</td><td>1 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>8-32</td><td>Vit. transmission</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-33</td><td>Parité/bits arrêt</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-35</td><td>Retard réponse min.</td><td>0.01 s</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td>8-36</td><td>Retard réponse max</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td>8-37</td><td>Retard inter-char max</td><td>0.025 s</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>8-4* FC MC protocol set</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-42</td><td>Conﬁg. écriture PCD</td><td>ExpressionLimit</td><td>2 set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-43</td><td>Conﬁg. lecture PCD</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>uint8</td></tr>
<tr><td colspan="3"><strong>8-5* Digital/Bus</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-50</td><td>Sélect.roue libre</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-51</td><td>Sélect. arrêt rapide</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-52</td><td>Sélect.frein CC</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

<span id="page-123"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>8-53</td><td>Sélect.dém.</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-54</td><td>Sélect.Invers.</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-55</td><td>Sélect.proc.</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-56</td><td>Sélect. réf. par défaut</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-57</td><td>Sélect OFF2 Proﬁdrive</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>8-58</td><td>Proﬁdrive OFF3 Select</td><td>[3] Digital ou bus</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>8-7* Protocol SW Version</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-79</td><td>Protocol Firmware version</td><td>ExpressionLimit</td><td>1 set-up</td><td>FALSE</td><td>-2</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>8-8* Diagnostics port FC</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-80</td><td>Compt.message bus</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>8-81</td><td>Compt.erreur bus</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>8-82</td><td>Compt.message esclave</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>8-83</td><td>Compt.erreur esclave</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>8-84</td><td>Mess. esclaves envoyés</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>8-85</td><td>Erreurs tempo esclave</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>8-88</td><td>Reset diagnostics port FC</td><td>[0] Pas de reset</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>8-9* Retour bus</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8-90</td><td>Vitesse Bus Jog 1</td><td>100 RPM</td><td>All set-ups</td><td>TRUE</td><td>67</td><td>Uint16</td></tr>
<tr><td>8-91</td><td>Vitesse Bus Jog 2</td><td>200 RPM</td><td>All set-ups</td><td>TRUE</td><td>67</td><td>Uint16</td></tr>
</table>
</div>

### 5.2.10 9- PROFIdrive

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>9-00</td><td>Pt de cons.</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-07</td><td>Valeur réelle</td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-15</td><td>Conﬁg. écriture PCD</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint16</td></tr>
<tr><td>9-16</td><td>Conﬁg. lecture PCD</td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint16</td></tr>
<tr><td>9-18</td><td>Adresse station</td><td>126 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>9-19</td><td>Drive Unit System Number</td><td>1037 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-22</td><td>Sélection Télégramme</td><td>[100] Aucun</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>9-23</td><td>Signaux pour PAR</td><td>0</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint16</td></tr>
<tr><td>9-27</td><td>Edition param.</td><td>[1] Activé</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint16</td></tr>
<tr><td>9-28</td><td>CTRL process</td><td>[1] Maître cycl.activé</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>9-44</td><td>Compt. message déf.</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-45</td><td>Code déf.</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-47</td><td>N° déf.</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-52</td><td>Compt. situation déf.</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-53</td><td>Mot d'avertissement proﬁbus.</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>V2</td></tr>
<tr><td>9-63</td><td>Vit. Trans. réelle</td><td>[255] Pas vit. trans. trouv.</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>9-64</td><td>Identiﬁc. dispositif</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>9-65</td><td>N° proﬁl</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>OctStr[2]</td></tr>
<tr><td>9-67</td><td>Mot de contrôle 1</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>V2</td></tr>
<tr><td>9-68</td><td>Mot d'Etat 1</td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>V2</td></tr>
<tr><td>9-70</td><td>Edit Set-up</td><td>[9] Process actuel</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>9-71</td><td>Sauv.Données Proﬁbus</td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>9-72</td><td>Reset Var.Proﬁbus</td><td>[0] Aucune action</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

<span id="page-124"></span>

### Listes des paramètres

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|9-75|Identification DO|0 N/A|All set-ups|TRUE|0|Uint16|
|9-80|Paramètres définis (1)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-81|Paramètres définis (2)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-82|Paramètres définis (3)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-83|Paramètres définis (4)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-84|Paramètres définis (5)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-85|Defined Parameters (6)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-90|Paramètres modifiés (1)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-91|Paramètres modifiés (2)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-92|Paramètres modifiés (3)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-93|Paramètres modifiés (4)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-94|Paramètres modifiés (5)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-99|Compteur révision Profibus|0 N/A|All set-ups|TRUE|0|Uint16|

### 5.2.11 10- Bus réseau CAN

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>10-0* Common Settings</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>10-01</td><td>Sélection de la vitesse de transmission</td><td></td><td>[20] 125 Kbps</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>10-02</td><td>Node ID</td><td></td><td>127 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>10-05</td><td>Cptr lecture erreurs transmis.</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>10-06</td><td>Cptr lecture erreurs reçues</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>10-3* Parameter Access</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>10-31</td><td>Store Data Values</td><td></td><td>[0] Oﬀ</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>uint8</td></tr>
<tr><td>10-33</td><td>Toujours stocker</td><td></td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

### 5.2.12 12- Ethernet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>12-0* Réglages IP</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-00</td><td>Attribution adresse IP</td><td></td><td>[10] DCP</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-01</td><td>Adresse IP</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>OctStr[4]</td></tr>
<tr><td>12-02</td><td>Masque sous-réseau</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>OctStr[4]</td></tr>
<tr><td>12-03</td><td>Passerelle par défaut</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>OctStr[4]</td></tr>
<tr><td>12-04</td><td>Serveur DHCP</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>OctStr[4]</td></tr>
<tr><td>12-05</td><td>Bail expire</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>TimD</td></tr>
<tr><td>12-06</td><td>Serveurs nom</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>OctStr[4]</td></tr>
<tr><td>12-07</td><td>Nom de domaine</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>VisStr[48]</td></tr>
<tr><td>12-08</td><td>Nom d'hôte</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>VisStr[48]</td></tr>
<tr><td>12-09</td><td>Adresse physique</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>VisStr[17]</td></tr>
<tr><td colspan="2"><strong>12-1* Paramètres lien Ethernet</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-10</td><td>État lien</td><td></td><td>[0] Pas de lien</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-11</td><td>Durée lien</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>TimD</td></tr>
<tr><td>12-12</td><td>Négociation auto</td><td></td><td>[1] Actif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

<span id="page-125"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>12-13</td><td>Vitesse lien</td><td></td><td>[0] Aucun</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-14</td><td>Lien duplex</td><td></td><td>[1] Duplex intégral</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-18</td><td>Supervisor MAC</td><td></td><td>0 N/A</td><td>2 set-ups</td><td>TRUE</td><td>0</td><td>OctStr[6]</td></tr>
<tr><td>12-19</td><td>Supervisor IP Addr.</td><td></td><td>0 N/A</td><td>2 set-ups</td><td>TRUE</td><td>0</td><td>OctStr[4]</td></tr>
<tr><td colspan="2"><strong>12-2* Process Data</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-20</td><td>Instance de ctrl</td><td></td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>12-21</td><td>Proc./Ecrit.conﬁg.données</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint16</td></tr>
<tr><td>12-22</td><td>Proc./Lect.conﬁg.données</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint16</td></tr>
<tr><td>12-28</td><td>Stock.val.données</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-29</td><td>Toujours stocker</td><td></td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>12-3* EtherNet/IP</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-30</td><td>Avertis.par.</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>12-31</td><td>Réf.NET</td><td></td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-32</td><td>Ctrl.NET</td><td></td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-33</td><td>Révision CIP</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>12-34</td><td>Code produit CIP</td><td></td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>12-35</td><td>Paramètre EDS</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>12-37</td><td>Retard inhibition COS</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>12-38</td><td>Filtre COS</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>12-8* +services Ethernet</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-80</td><td>Serveur FTP</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-81</td><td>Serveur HTTP</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-82</td><td>Service SMTP</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-83</td><td>SNMP Agent</td><td></td><td>[1] Activé</td><td>2 set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-84</td><td>Address Conﬂict Detection</td><td></td><td>[1] Activé</td><td>2 set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-89</td><td>Port canal ﬁche transparente</td><td></td><td>4000 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>12-9* Ethernet avancé</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>12-90</td><td>Diagnostic câble</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-91</td><td>Croisement auto</td><td></td><td>[1] Activé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-92</td><td>Surveillance IGMP</td><td></td><td>[1] Activé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-93</td><td>Longueur erreur câble</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>12-94</td><td>Protection tempête de diﬀusion</td><td></td><td>-1 %</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int8</td></tr>
<tr><td>12-95</td><td>Filtre tempête de diﬀusion</td><td></td><td>[0] Diﬀusion uniqut</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-96</td><td>Conﬁg. port</td><td></td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>12-98</td><td>Compteurs interface</td><td></td><td>4000 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>12-99</td><td>Compteurs médias</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
</table>
</div>

### 5.2.13 13- Logique avancée

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>13-0* Réglages SLC</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>13-00</td><td>Mode contr. log avancé</td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-01</td><td>Événement de démarrage</td><td>[39] Ordre de démarrage</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-02</td><td>Événement d'arrêt</td><td>[40] Variateur arrêté</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-03</td><td>Reset SLC</td><td>[0] Pas de reset SLC</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>13-1* Comparateurs</strong></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-126"></span>

#### Listes des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>13-10</td><td>Opérande comparateur</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-11</td><td>Opérateur comparateur</td><td></td><td>[1] ≈ (égal)</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-12</td><td>Valeur comparateur</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td colspan="2"><strong>13-2* Temporisations</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>13-20</td><td>Tempo.contrôleur de logique avancé</td><td></td><td>0 s</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td colspan="2"><strong>13-4* Règles de Logique</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>13-40</td><td>Règle de Logique Booléenne 1</td><td></td><td>[0] Faux</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-41</td><td>Opérateur de Règle Logique 1</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-42</td><td>Règle de Logique Booléenne 2</td><td></td><td>[0] Faux</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-43</td><td>Opérateur de Règle Logique 2</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-44</td><td>Règle de Logique Booléenne 3</td><td></td><td>[0] Faux</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>13-5* États</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>13-51</td><td>Événement contr. log avancé</td><td></td><td>[0] Faux</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>13-52</td><td>Action contr. logique avancé</td><td></td><td>[0] Désactivé</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

### 5.2.14 14- Fonct.particulières

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁ-cation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>14-0* Commut.onduleur</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-01</td><td>Fréq. commut.</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-03</td><td>Surmodulation</td><td>[1] Actif</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-07</td><td>Dead Time Compensation Level</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
<tr><td>14-08</td><td>Amort. facteur gain</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>14-09</td><td>Dead Time Bias Current Level</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>14-1* Secteur On/oﬀ</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-10</td><td>Panne secteur</td><td>[0] Pas de fonction</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-11</td><td>Tension secteur si panne secteur</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>14-12</td><td>Fonct.sur désiqui.réseau</td><td>[0] Alarme</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-15</td><td>Kin. Back-up Trip Recovery Level</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>14-2* Reset Functions</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-20</td><td>Mode reset</td><td>[0] Reset manuel</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-21</td><td>Temps reset auto.</td><td>10 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>14-22</td><td>Mod. exploitation</td><td>[0] Fonction. normal</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-24</td><td>Délais Al./Limit.C</td><td>60 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>14-25</td><td>Délais Al./C.limit ?</td><td>60 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>14-27</td><td>Action en U limit.</td><td>[1] Avertissement</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-28</td><td>Réglages production</td><td>[0] Aucune action</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-29</td><td>Code service</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td colspan="3"><strong>14-3* Ctrl I lim. courant</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-30</td><td>Ctrl.I limite, Gain P</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>14-31</td><td>Ctrl.I limite, tps Intég.</td><td>0.020 s</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td>14-32</td><td>Ctrl.I limite, tps ﬁltre</td><td>5 ms</td><td>All set-ups</td><td>TRUE</td><td>-4</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>14-4* Energy Optimising</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-40</td><td>Niveau VT</td><td>66 %</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
<tr><td>14-41</td><td>Magnétisation AEO minimale</td><td>66 %</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
<tr><td>14-44</td><td>d-axis current optimization for IPM</td><td>100 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
</table>
</div>

<span id="page-127"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁ-cation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>14-5* Environnement</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-50</td><td>Filtre RFI</td><td>[2] Grid Type</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-51</td><td>Compensation bus CC</td><td>[1] Actif</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-52</td><td>Contrôle ventil</td><td>[8] Variable-speed mode</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-55</td><td>Filtre de sortie</td><td>[0] Pas de ﬁltre</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>14-6* Déclasst auto</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-61</td><td>Fonct. en surcharge onduleur</td><td>[0] Arrêt</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-63</td><td>Fréq. commutat° min.</td><td>[2] 2,0 kHz</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-64</td><td>Dead Time Compensation Zero Current Level</td><td>[0] Désactivé</td><td>All set-ups</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td>14-65</td><td>Speed Derate Dead Time Compensation</td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="3"><strong>14-8* Options</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-89</td><td>Option Detection</td><td>[0] Protect Option Conﬁg.</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>14-9* Fault Settings</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>14-90</td><td>Niveau panne</td><td>[3] Alarme verr.</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
</table>
</div>

### 5.2.15 15- Info.variateur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>15-0* Données exploit.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>15-00</td><td>Heures mises ss tension</td><td></td><td>0 h</td><td>1 set-up</td><td>TRUE</td><td>74</td><td>Uint32</td></tr>
<tr><td>15-01</td><td>Heures fonction.</td><td></td><td>0 h</td><td>1 set-up</td><td>TRUE</td><td>74</td><td>Uint32</td></tr>
<tr><td>15-02</td><td>Compteur kWh</td><td></td><td>0 kWh</td><td>1 set-up</td><td>TRUE</td><td>75</td><td>Uint32</td></tr>
<tr><td>15-03</td><td>Mise sous tension</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>15-04</td><td>Surtemp.</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>15-05</td><td>Surtension</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>15-06</td><td>Reset comp. kWh</td><td></td><td>[0] Pas de reset</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>15-07</td><td>Reset compt. heures de fonction.</td><td></td><td>[0] Pas de reset</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>15-3* Journal alarme</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>15-30</td><td>Journal alarme : code</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>15-31</td><td>Journal alarme : valeur</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td colspan="2"><strong>15-4* Drive Identiﬁcation</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>15-40</td><td>Type. FC</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[7]</td></tr>
<tr><td>15-41</td><td>Partie puiss.</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[20]</td></tr>
<tr><td>15-42</td><td>Tension</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[20]</td></tr>
<tr><td>15-43</td><td>Version logiciel</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[20]</td></tr>
<tr><td>15-44</td><td>Compo.code cde</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[41]</td></tr>
<tr><td>15-45</td><td>Code composé var</td><td></td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>VisStr[40]</td></tr>
<tr><td>15-46</td><td>Code variateur</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[9]</td></tr>
<tr><td>15-48</td><td>Version LCP</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[21]</td></tr>
<tr><td>15-49</td><td>N°logic.carte ctrl.</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[21]</td></tr>
<tr><td>15-50</td><td>N°logic.carte puis</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[21]</td></tr>
<tr><td>15-51</td><td>N° série variateur</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[13]</td></tr>
<tr><td>15-52</td><td>Informations OEM</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[40]</td></tr>
<tr><td>15-53</td><td>N° série carte puissance</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[21]</td></tr>
</table>
</div>

<span id="page-128"></span>

#### Listes des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>15-57</td><td>Version ﬁchier</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>Uint8</td></tr>
<tr><td>15-59</td><td>Nom du ﬁchier</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[16]</td></tr>
<tr><td colspan="2"><strong>15-6* Identif.Option</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>15-60</td><td>Option montée</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>VisStr[30]</td></tr>
<tr><td>15-61</td><td>Version logicielle option</td><td></td><td>ExpressionLimit</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>VisStr[20]</td></tr>
<tr><td>15-70</td><td>Option A</td><td></td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>VisStr[30]</td></tr>
<tr><td>15-71</td><td>Vers.logic.option A</td><td></td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>VisStr[20]</td></tr>
<tr><td colspan="2"><strong>15-9* Parameter Info</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>15-92</td><td>Paramètres déﬁnis</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>15-97</td><td>Type application</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>15-98</td><td>Type.VAR.</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>VisStr[56]</td></tr>
<tr><td>15-99</td><td>Métadonnées param.?</td><td></td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>Uint16</td></tr>
</table>
</div>

### 5.2.16 16- Lecture données

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>16-0* État général</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>16-00</td><td>Mot contrôle</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>16-01</td><td>Réf. [unité]</td><td></td><td>0 ReferenceFeedbackUnit</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>16-02</td><td>Réf. %</td><td></td><td>0 %</td><td>1 set-up</td><td>TRUE</td><td>-1</td><td>Int16</td></tr>
<tr><td>16-03</td><td>Mot état [binaire]</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>16-05</td><td>Valeur réelle princ. [%]</td><td></td><td>0 %</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Int16</td></tr>
<tr><td>16-09</td><td>Lect.paramétr.</td><td></td><td>0 CustomReadoutUnit</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Int32</td></tr>
<tr><td colspan="2"><strong>16-1* Motor Status</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>16-10</td><td>Puissance moteur [kW]</td><td></td><td>0 kW</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Uint32</td></tr>
<tr><td>16-11</td><td>Puissance moteur[CV]</td><td></td><td>0 hp</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Uint32</td></tr>
<tr><td>16-12</td><td>Tension moteur</td><td></td><td>0 V</td><td>1 set-up</td><td>TRUE</td><td>-1</td><td>Uint32</td></tr>
<tr><td>16-13</td><td>Fréquence moteur</td><td></td><td>0 Hz</td><td>1 set-up</td><td>TRUE</td><td>-1</td><td>Uint32</td></tr>
<tr><td>16-14</td><td>Courant moteur</td><td></td><td>0 A</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>16-15</td><td>Fréquence [%]</td><td></td><td>0 %</td><td>1 set-up</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>16-16</td><td>Couple [Nm]</td><td></td><td>0 Nm</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Int32</td></tr>
<tr><td>16-17</td><td>Vitesse moteur [tr/min]</td><td></td><td>0 RPM</td><td>All set-ups</td><td>FALSE</td><td>67</td><td>Int32</td></tr>
<tr><td>16-18</td><td>Thermique moteur</td><td></td><td>0 %</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>16-20</td><td>Angle moteur</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>16-22</td><td>Couple [%]</td><td></td><td>0 %</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Int16</td></tr>
<tr><td colspan="2"><strong>16-3* Drive Status</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>16-30</td><td>Tension DC Bus</td><td></td><td>0 V</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-33</td><td>Puis.Frein. /2 min</td><td></td><td>0 kW</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-34</td><td>Temp. radiateur</td><td></td><td>0 °C</td><td>1 set-up</td><td>TRUE</td><td>100</td><td>Int8</td></tr>
<tr><td>16-35</td><td>Thermique onduleur</td><td></td><td>0 %</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>16-36</td><td>InomVLT</td><td></td><td>0 A</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>16-37</td><td>ImaxVLT</td><td></td><td>0 A</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>16-38</td><td>Etat ctrl log avancé</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>16-39</td><td>Temp. carte ctrl.</td><td></td><td>0 °C</td><td>All set-ups</td><td>FALSE</td><td>100</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>16-5* Ref. &amp; Feedb.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>16-50</td><td>Réf.externe</td><td></td><td>0 %</td><td>1 set-up</td><td>TRUE</td><td>-1</td><td>Int16</td></tr>
<tr><td>16-52</td><td>Signal de retour [Unité]</td><td></td><td>0 ProcessCtrlUnit</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
</table>
</div>

<span id="page-129"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td>16-53</td><td>Référence pot. dig.</td><td></td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>-2</td><td>Int16</td></tr>
<tr><td>16-57</td><td>Feedback [RPM]</td><td></td><td>0 RPM</td><td>All set-ups</td><td>FALSE</td><td>67</td><td>Int32</td></tr>
<tr><td colspan="2"><strong>16-6* Inputs &amp; Outputs</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>16-60</td><td>Entrée dig.</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>16-61</td><td>Régl.commut.born.53</td><td></td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>16-62</td><td>Entrée ANA 53</td><td></td><td>1 N/A</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>16-63</td><td>Régl.commut.born.54</td><td></td><td>ExpressionLimit</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>16-64</td><td>Entrée ANA 54</td><td></td><td>1 N/A</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>16-65</td><td>Sortie ANA 42 [ma]</td><td></td><td>0 mA</td><td>1 set-up</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>16-66</td><td>Sortie digitale [bin]</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>VisStr[5]</td></tr>
<tr><td>16-67</td><td>Fréqu. entrée #29 [Hz]</td><td></td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Int32</td></tr>
<tr><td>16-68</td><td>Fréqu. entrée #33 [Hz]</td><td></td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Int32</td></tr>
<tr><td>16-69</td><td>Sortie impulsions 27 [Hz]</td><td></td><td>0 N/A</td><td>All set-ups</td><td>FALSE</td><td>0</td><td>Int32</td></tr>
<tr><td>16-71</td><td>Sortie relais [bin]</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>16-72</td><td>Compteur A</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>16-73</td><td>Compteur B</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>16-74</td><td>Compteur stop précis</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td colspan="2"><strong>16-8* Fieldbus &amp; FC Port</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>16-80</td><td>Mot ctrl.1 bus</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>16-82</td><td>Réf.1 port bus</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td>16-84</td><td>Impulsion démarrage</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>16-85</td><td>Mot ctrl.1 port FC</td><td></td><td>1084 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>uint16</td></tr>
<tr><td>16-86</td><td>Réf.1 port FC</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int16</td></tr>
<tr><td colspan="2"><strong>16-9* Aﬃch. diagnostics</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>16-90</td><td>Mot d'alarme</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-91</td><td>Mot d'alarme 2</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-92</td><td>Mot avertis.</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-93</td><td>Mot d'avertissement 2</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-94</td><td>Mot état élargi</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-95</td><td>Mot état élargi 2</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td>16-97</td><td>Alarm Word 3</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
</table>
</div>

### 5.2.17 18- Lecture données 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>18-9* PID Readouts</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>18-90</td><td>PID proc./Erreur</td><td></td><td>0 %</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Int16</td></tr>
<tr><td>18-91</td><td>PID proc./Sortie</td><td></td><td>0 %</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Int16</td></tr>
<tr><td>18-92</td><td>PID proc./Sortie lim. verr.</td><td></td><td>0 %</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Int16</td></tr>
<tr><td>18-93</td><td>PID proc./Sortie à l'éch. gain</td><td></td><td>0 %</td><td>All set-ups</td><td>FALSE</td><td>-1</td><td>Int16</td></tr>
</table>
</div>

<span id="page-130"></span>

### 5.2.18 21- Boucl.fermée ét.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>21-0* Ext. CL Autotuning</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>21-09</td><td>Régl. auto PID</td><td></td><td>[0] Désactivé</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>21-1* Ext. CL 1 Ref./Fb.</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>21-11</td><td>Référence min. ext. 1</td><td></td><td>0 ExtPID1Unit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>21-12</td><td>Référence max. ext. 1</td><td></td><td>100 ExtPID1Unit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>21-13</td><td>Source référence ext. 1</td><td></td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>21-14</td><td>Source retour ext. 1</td><td></td><td>[0] Pas de fonction</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>21-15</td><td>Consigne ext. 1</td><td></td><td>0 ExtPID1Unit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>21-17</td><td>Réf. ext. 1 [unité]</td><td></td><td>0 ExtPID1Unit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>21-18</td><td>Retour ext. 1 [unité]</td><td></td><td>0 ExtPID1Unit</td><td>All set-ups</td><td>TRUE</td><td>-3</td><td>Int32</td></tr>
<tr><td>21-19</td><td>Sortie ext. 1 [%]</td><td></td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int32</td></tr>
<tr><td colspan="2"><strong>21-2* Ext. CL 1 PID</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>21-20</td><td>Contrôle normal/inverse ext 1</td><td></td><td>[0] Normal</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>21-21</td><td>Gain proportionnel ext 1</td><td></td><td>0.01 N/A</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>21-22</td><td>Tps intégral ext. 1</td><td></td><td>10000 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint32</td></tr>
<tr><td>21-23</td><td>Temps de dérivée ext. 1</td><td></td><td>0 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>21-24</td><td>Limit.gain.D ext. 1</td><td></td><td>5 N/A</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
</table>
</div>

### 5.2.19 22- Fonctions application

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>22-0* Divers</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>22-02</td><td>Sleepmode CL Control Mode</td><td></td><td>[0] Normal</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>22-4* Mode veille</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>22-40</td><td>Tps de fct min.</td><td></td><td>10 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>22-41</td><td>Tps de veille min.</td><td></td><td>10 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>22-43</td><td>Vit. réveil [Hz]</td><td></td><td>10 N/A</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>22-44</td><td>Diﬀérence réf/ret. réveil</td><td></td><td>10 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>22-45</td><td>Consign.surpres.</td><td></td><td>0 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int8</td></tr>
<tr><td>22-46</td><td>Tps surpression max.</td><td></td><td>60 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>22-47</td><td>Vitesse veille [Hz]</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint16</td></tr>
<tr><td>22-48</td><td>Sleep Delay Time</td><td></td><td>0 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>22-49</td><td>Wake-Up Delay Time</td><td></td><td>0 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>22-6* Détect.courroi.cassée</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>22-60</td><td>Fonct.courroi.cassée</td><td></td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>22-61</td><td>Coupl.courroi.cassée</td><td></td><td>10 %</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint8</td></tr>
<tr><td>22-62</td><td>Retar.courroi.cassée</td><td></td><td>10 s</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
</table>
</div>

<span id="page-131"></span>

### 5.2.20 30- Caract.particulières

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>30-2* Adv. Start Adjust</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>30-20</td><td>High Starting Torque Time [s]</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint16</td></tr>
<tr><td>30-21</td><td>High Starting Torque Current [%]</td><td>ExpressionLimit</td><td>All set-ups</td><td>TRUE</td><td>-1</td><td>Uint32</td></tr>
<tr><td>30-22</td><td>Protec. rotor verr.</td><td>[0] Inactif</td><td>All set-ups</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>30-23</td><td>Tps détect° rotor bloqué [s]</td><td>0.10 s</td><td>All set-ups</td><td>TRUE</td><td>-2</td><td>Uint8</td></tr>
</table>
</div>

### 5.2.21 32- Réglages base MCO

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>32-1* User Unit</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>32-11</td><td>Dénominateur unité utilisateur</td><td></td><td>1 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>Uint32</td></tr>
<tr><td>32-12</td><td>Numérateur unité utilisateur</td><td></td><td>1 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>Uint32</td></tr>
<tr><td colspan="2"><strong>32-6* PID</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>32-67</td><td>Erreur de position maximale tolérée</td><td></td><td>2000000 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint32</td></tr>
<tr><td colspan="2"><strong>32-8* Velocity&amp;Acceleration</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>32-80</td><td>Vitesse maximum (codeur)</td><td></td><td>1500 RPM</td><td>1 set-up</td><td>FALSE</td><td>67</td><td>Uint16</td></tr>
<tr><td>32-81</td><td>Rampe la + courte</td><td></td><td>1000 ms</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Uint32</td></tr>
</table>
</div>

### 5.2.22 33- Régl. MCO avancés

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>33-0* Home Motion</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>33-00</td><td>Origine forcée</td><td></td><td>[0] Not forced</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>33-01</td><td>Décalage point zéro depuis pos. origine</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int32</td></tr>
<tr><td>33-02</td><td>Rampe pour mvt origine</td><td></td><td>10 ms</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>Uint16</td></tr>
<tr><td>33-03</td><td>Vitesse pour mvt origine</td><td></td><td>100 RPM</td><td>1 set-up</td><td>TRUE</td><td>67</td><td>Int16</td></tr>
<tr><td>33-04</td><td>Comportement pendant mvt origine</td><td></td><td>[1] Arrière sans index</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="2"><strong>33-4* Limit Handling</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>33-41</td><td>Lim. ﬁn course logic. positive active</td><td></td><td>-500000 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int32</td></tr>
<tr><td>33-42</td><td>Limite ﬁn de course logicielle positive</td><td></td><td>500000 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Int32</td></tr>
<tr><td>33-43</td><td>Lim. ﬁn course logic. négative active</td><td></td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>33-44</td><td>Lim. ﬁn course logic. positive active</td><td></td><td>[0] Inactif</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>Uint8</td></tr>
<tr><td>33-47</td><td>Taille fenêtre cible</td><td></td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
</table>
</div>

<span id="page-132"></span>

### 5.2.23 34- Lect. données MCO

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="2"><strong>34-0* Par. écriture PCD</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>34-01</td><td>Ecriture PCD 1 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-02</td><td>Ecriture PCD 2 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-03</td><td>Ecriture PCD 3 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-04</td><td>Ecriture PCD 4 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-05</td><td>Ecriture PCD 5 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-06</td><td>Ecriture PCD 6 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-07</td><td>Ecriture PCD 7 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-08</td><td>Ecriture PCD 8 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-09</td><td>Ecriture PCD 9 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-10</td><td>Ecriture PCD 10 sur MCO</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>34-2* Par. lecture PCD</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>34-21</td><td>Lecture MCO par PCD 1</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-22</td><td>Lecture MCO par PCD 2</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-23</td><td>Lecture MCO par PCD 3</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-24</td><td>Lecture MCO par PCD 4</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-25</td><td>Lecture MCO par PCD 5</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-26</td><td>Lecture MCO par PCD 6</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-27</td><td>Lecture MCO par PCD 7</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-28</td><td>Lecture MCO par PCD 8</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-29</td><td>Lecture MCO par PCD 9</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td>34-30</td><td>Lecture MCO par PCD 10</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Uint16</td></tr>
<tr><td colspan="2"><strong>34-5* Données de process</strong></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td>34-50</td><td>Position eﬀective</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int32</td></tr>
<tr><td>34-56</td><td>Erreur de traînée</td><td></td><td>0 N/A</td><td>All set-ups</td><td>TRUE</td><td>0</td><td>Int32</td></tr>
</table>
</div>

<span id="page-133"></span>

### 5.2.24 37- Application Settings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numé ro de para mètre</strong></th><th><strong>Description du paramètre</strong></th><th><strong>Valeur par défaut</strong></th><th><strong>4-setup</strong></th><th><strong>Modiﬁcation en cours de fonction-nement</strong></th><th><strong>Indice de conversion</strong></th><th><strong>Type</strong></th></tr>
<tr><td colspan="3"><strong>37-0* ApplicationMode</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>37-00</td><td>Application Mode</td><td>[0] Drive mode</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>Uint8</td></tr>
<tr><td colspan="3"><strong>37-1* Position Control</strong></td><td></td><td></td><td></td><td></td></tr>
<tr><td>37-01</td><td>Pos. Feedback Source</td><td>[0] 24V Encoder</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-02</td><td>Pos. Target</td><td>0 N/A</td><td>1 set-up</td><td>FALSE</td><td>0</td><td>Int32</td></tr>
<tr><td>37-03</td><td>Pos. Type</td><td>[0] Absolute</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-04</td><td>Pos. Velocity</td><td>100 RPM</td><td>1 set-up</td><td>FALSE</td><td>67</td><td>uint16</td></tr>
<tr><td>37-05</td><td>Pos. Ramp Up Time</td><td>5000 ms</td><td>1 set-up</td><td>FALSE</td><td>-3</td><td>uint32</td></tr>
<tr><td>37-06</td><td>Pos. Ramp Down Time</td><td>5000 ms</td><td>1 set-up</td><td>FALSE</td><td>-3</td><td>uint32</td></tr>
<tr><td>37-07</td><td>Pos. Auto Brake Ctrl</td><td>[1] Enable</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-08</td><td>Pos. Hold Delay</td><td>0 ms</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>uint32</td></tr>
<tr><td>37-09</td><td>Pos. Coast Delay</td><td>200 ms</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>uint16</td></tr>
<tr><td>37-10</td><td>Pos. Brake Delay</td><td>200 ms</td><td>1 set-up</td><td>TRUE</td><td>-3</td><td>uint16</td></tr>
<tr><td>37-11</td><td>Pos. Brake Wear Limit</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>uint32</td></tr>
<tr><td>37-12</td><td>Pos. PID Anti Windup</td><td>[1] Enable</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-13</td><td>Pos. PID Output Clamp</td><td>1000 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>uint16</td></tr>
<tr><td>37-14</td><td>Pos. Ctrl. Source</td><td>[0] DI</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-15</td><td>Pos. Direction Block</td><td>[0] No Blocking</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-17</td><td>Pos. Ctrl Fault Behaviour</td><td>[0] Ramp Down&amp;Brake</td><td>1 set-up</td><td>FALSE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-18</td><td>Pos. Ctrl Fault Reason</td><td>[0] No Fault</td><td>1 set-up</td><td>TRUE</td><td>-</td><td>uint8</td></tr>
<tr><td>37-19</td><td>Pos. New Index</td><td>0 N/A</td><td>1 set-up</td><td>TRUE</td><td>0</td><td>uint8</td></tr>
</table>
</div>

<span id="page-134"></span>
