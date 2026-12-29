# 4 Structures de données

## 4.1 Modes d'exploitation

Le fichier GSD contient 3 modes d'exploitation, prenant en charge les structures d'E/S de données suivantes :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Structure de données</strong></th><th><strong>Mode de base</strong></th><th><strong>Mode élargi</strong></th><th><strong>Mode de chargement/téléchargement de paramètres</strong></th></tr>
<tr><td>Structure de données d'E/S de commande du démarreur progressif</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>Structure de données d'E/S de surveillance du démarreur progressif</td><td>✗</td><td>✓</td><td>✓</td></tr>
<tr><td>Structure de données d'E/S de programmation du démarreur progressif</td><td>✗</td><td>✗</td><td>✓</td></tr>
</table>
</div>

Le mode de base permet le démarrage et l'arrêt du démarreur progressif, ainsi que la lecture d'informations limitées concernant l'état d'exploitation.

Le mode élargi définit davantage d'octets, ce qui permet de lire les variables d'exploitation du démarreur progressif, comme les valeurs actuelles de courant et de température du moteur.

Le mode de chargement/téléchargement de paramètres permet de lire et d'écrire des valeurs de paramètre de démarreur progressif.

## 4.2 Structure de données d'E/S de commande du démarreur progressif

**Tableau 2: Structure du mot de contrôle maître/esclave**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="4">0</td><td>0–1</td><td>Réservé</td></tr>
<tr><td>2–3</td><td>0=Utiliser l'entrée distante du démarreur progressif pour sélectionner le réglage de moteur<br>1=Utiliser un réglage de moteur primaire au démarrage<br>2=Utiliser un réglage de moteur secondaire au démarrage<br>4=Réservé</td></tr>
<tr><td>4</td><td>0=L'action d'arrêt est un arrêt progressif (comme sélectionné sur le démarreur progressif)<br>1=L'action d'arrêt est un arrêt rapide (arrêt en roue libre)</td></tr>
<tr><td>5–7</td><td>Réservé</td></tr>
<tr><td rowspan="4">1</td><td>0</td><td>0=Arrêt<br>1=Démarrage</td></tr>
<tr><td>1–2</td><td>Réservé</td></tr>
<tr><td>3</td><td>1=Reset</td></tr>
<tr><td>4–7</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-9"></span>

![](_img/p0009-02.png){width=68px}

**REMARQUE**

Le bit 4 de l'octet 0 doit être réglé sur 0 pour que le démarreur progressif puisse démarrer.

**Tableau 3: Structure du mot d'état maître/esclave**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="3">0</td><td>0–5</td><td>Motor current (%FLC) (Courant du moteur (% FLC) <sup>(1)</sup></td></tr>
<tr><td>6</td><td>Source de l'ordre<br>0=LCP à distance, entrée digitale, horloge<br>1=Réseau</td></tr>
<tr><td>7</td><td>1=Rampe (démarrage ou arrêt en cours)</td></tr>
<tr><td rowspan="5">1</td><td>0</td><td>1=Prêt</td></tr>
<tr><td>1</td><td>1=Démarrage, fonctionnement ou arrêt en cours</td></tr>
<tr><td>2</td><td>1=Arrêté</td></tr>
<tr><td>3</td><td>1=Avertissement</td></tr>
<tr><td>4–7</td><td>Réservé</td></tr>
</table>
</div>

**1** _Motor current (%FLC) (Courant du moteur (% FLC) montre le courant sous forme de pourcentage du courant de pleine charge réglé du moteur. Une valeur de 63 représente 200 % du courant de pleine charge. Pour convertir cette valeur en un pourcentage lisible, diviser par 0,315. Pour les modèles MCD6-0063B et plus petits, cette valeur est 10 fois plus grande que la valeur affichée sur le LCP._

## 4.3 Structure de données d'E/S de surveillance du démarreur progressif

**Tableau 4: Structure de la structure d'octets de sortie maître/esclave**

|**Octet 2**|
|---|
|Demande de variables d'exploitation (numéros de demande de données 1–16)|

**Tableau 5: Structure d'octets d'entrée maître/esclave en réponse à une demande de variables d'exploitation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bit</strong></th></tr>
<tr><td colspan="2"><strong>Octet 2</strong></td></tr>
<tr><td colspan="2">Numéro de demande de données d'écho</td></tr>
<tr><td colspan="2"><strong>Octet 3</strong></td></tr>
<tr><td>Bits 7–1 Réservés</td><td>Bit 0=1 : Numéro de demande de données non valide</td></tr>
<tr><td colspan="2"><strong>Octet 4</strong></td></tr>
<tr><td colspan="2">Valeur de données (octet de poids fort)</td></tr>
<tr><td colspan="2"><strong>Octet 5</strong></td></tr>
<tr><td colspan="2">Valeur de données (octet de poids faible)</td></tr>
</table>
</div>

<span id="page-10"></span>

![](_img/p0010-02.png){width=68px}

**REMARQUE**

Un numéro de demande de données non valide entraîne le réglage du bit de numéro de demande de données non valide sur 1.

**Tableau 6: Définition des valeurs de données**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de demande de données</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>0</td><td>Réservé</td><td></td><td></td></tr>
<tr><td rowspan="2">1</td><td rowspan="2">Informations de production</td><td>0–7</td><td>Réservé</td></tr>
<tr><td>8–15</td><td>Code type de produit :<br>15=MCD 600</td></tr>
<tr><td rowspan="6">2</td><td rowspan="6">État du démarreur</td><td>0–3</td><td>1=Prêt<br>2=Démarrage en cours<br>3=Fonctionne<br>4=Arrêt en cours (y compris freinage)<br>5=Pas prêt (temporisation de redémarrage, vérification de température de redémarrage, simulation de fonctionnement, entrée Reset ouverte). 6=Arrêté<br>7=Mode de programmation<br>8=Jogging vers l'avant<br>9=Jogging inverse</td></tr>
<tr><td>4</td><td>0=Séquence de phase négative<br>1=Séquence de phase positive (uniquement valide si le bit 6 = 1)</td></tr>
<tr><td>5</td><td>1=Courant dépasse FLC</td></tr>
<tr><td>6</td><td>0=Non initialisé<br>1=Initialisé</td></tr>
<tr><td>7</td><td>1=Erreur de communication entre le dispositif et le démarreur progressif</td></tr>
<tr><td>8–15</td><td>Voir les 4.5 Codes d'arrêt</td></tr>
<tr><td rowspan="2">3</td><td rowspan="2">Courant du moteur</td><td>0–7</td><td>Courant efficace moyen sur toutes les phases (octet de poids faible)</td></tr>
<tr><td>8–15</td><td>Courant efficace moyen sur les 3 phases (octet de poids fort)</td></tr>
<tr><td rowspan="2">4</td><td rowspan="2">Température du moteur</td><td>0–7</td><td>Modèle thermique du moteur (%)</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
</table>
</div>

<span id="page-11"></span>

![](_img/p0011-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de demande de données</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="2">5</td><td rowspan="2">Facteur de puissance %</td><td>0–7</td><td>100 % = facteur de puissance de 1</td></tr>
<tr><td>8–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">6</td><td rowspan="2">Puissance (kW)</td><td>0–11</td><td>Puissance</td></tr>
<tr><td>12–15</td><td>Échelle de puissance<br>0=Multiplier la puissance par 10 pour obtenir W<br>1=Multiplier la puissance par 100 pour obtenir W<br>2=Puissance (kW)<br>3=Multiplier la puissance par 10 pour obtenir kW</td></tr>
<tr><td rowspan="2">7</td><td rowspan="2">Puissance (kVA)</td><td>0–11</td><td>Puissance</td></tr>
<tr><td>12–15</td><td>Échelle de puissance<br>0=Multiplier la puissance par 10 pour obtenir VA<br>1=Multiplier la puissance par 100 pour obtenir VA<br>2=Puissance (kVA)<br>3=Multiplier la puissance par 10 pour obtenir kVA</td></tr>
<tr><td rowspan="2">8</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension efficace moyenne sur les 3 phases</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">9</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 1 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">10</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 2 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">11</td><td rowspan="2">Courant</td><td>0–13</td><td>Courant de phase 3 (efficace)</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">12</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 1</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">13</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 2</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">14</td><td rowspan="2">Tension</td><td>0–13</td><td>Tension de phase 3</td></tr>
<tr><td>14–15</td><td>Réservé</td></tr>
<tr><td rowspan="2">15</td><td rowspan="2">Version</td><td>0–7</td><td>Numéro de version logicielle mineure</td></tr>
<tr><td>8–15</td><td>Numéro de version logicielle majeure</td></tr>
</table>
</div>

<span id="page-12"></span>

![](_img/p0012-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de demande de données</strong></th><th><strong>Description</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="7">16</td><td rowspan="7">État d'entrée digitale</td><td></td><td>Pour toutes les entrées, 0=ouverte, 1=fermée (en court-circuit)</td></tr>
<tr><td>0</td><td>Marche/arrêt</td></tr>
<tr><td>1</td><td>Réservé</td></tr>
<tr><td>2</td><td>Reset</td></tr>
<tr><td>3</td><td>Entrée A</td></tr>
<tr><td>4</td><td>Entrée B</td></tr>
<tr><td>5–15</td><td>Réservé</td></tr>
</table>
</div>

## 4.4 Structure de données d'E/S de programmation du démarreur progressif

La structure de données d'E/S de programmation du démarreur progressif permet le chargement (lecture) et le téléchargement (écriture) de valeurs de paramètre du démarreur dans l'ensemble du réseau.

**REMARQUE**

Ne pas modifier les valeurs par défaut des paramètres avancés ( _groupe de paramètres 20-** Advanced Parameters (Paramètres avancés)_ ). Si ces valeurs sont modifiées, le démarreur progressif pourrait avoir un comportement imprévisible.

### 4.4.1 Sorties

**Tableau 7: Structure des octets de sortie maître/esclave**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>3</td><td>0–7</td><td>Numéro de paramètre à lire/écrire</td></tr>
<tr><td rowspan="4">4</td><td>0</td><td>Réservé</td></tr>
<tr><td>1</td><td>1=Lire le paramètre</td></tr>
<tr><td>2</td><td>1=Écrire le paramètre</td></tr>
<tr><td>3–7</td><td>Réservé</td></tr>
<tr><td>5</td><td>0–7</td><td>Valeur de paramètre d'octet de poids fort à écrire dans le démarreur progressif/0 valeur de données à lire</td></tr>
<tr><td>6</td><td>0–7</td><td>Valeur de paramètre d'octet de poids faible à écrire dans le démarreur progressif/0 valeur de données à lire</td></tr>
</table>
</div>

### 4.4.2 Entrées

**Tableau 8: Structure des octets d'entrée maître/esclave**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>6</td><td>0–7</td><td>Numéro de paramètre d'écho</td></tr>
</table>
</div>

<span id="page-13"></span>

![](_img/p0013-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bits</strong></th><th><strong>Détails</strong></th></tr>
<tr><td rowspan="3">7</td><td>0</td><td>1=Numéro de paramètre non valide</td></tr>
<tr><td>1</td><td>1=Valeur de paramètre non valide</td></tr>
<tr><td>2–7</td><td>Réservé</td></tr>
<tr><td>8</td><td>0–7</td><td>Valeur de paramètre d'octet de poids fort lue dans le démarreur progressif</td></tr>
<tr><td>9</td><td>0–7</td><td>Valeur de paramètre d'octet de poids faible lue dans le démarreur progressif</td></tr>
</table>
</div>

<span id="page-14"></span>

![](_img/p0014-02.png){width=68px}

## 4.5 Codes d'arrêt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Pas d'arrêt</td></tr>
<tr><td>1</td><td>Temps de démarrage excessif</td></tr>
<tr><td>2</td><td>Surcharge moteur</td></tr>
<tr><td>3</td><td>Thermistance moteur</td></tr>
<tr><td>4</td><td>Déséquilibre du courant</td></tr>
<tr><td>5</td><td>Fréquence</td></tr>
<tr><td>6</td><td>Séquence de phase</td></tr>
<tr><td>7</td><td>Surcourant instantané</td></tr>
<tr><td>8</td><td>Perte de puissance</td></tr>
<tr><td>9</td><td>Sous-courant</td></tr>
<tr><td>10</td><td>Surtempérature du dissipateur de chaleur</td></tr>
<tr><td>11</td><td>Raccordement du moteur</td></tr>
<tr><td>12</td><td>Déclenchement de l'entrée A</td></tr>
<tr><td>13</td><td>FLC trop élevé</td></tr>
<tr><td>14</td><td>Option non prise en charge (fonction non disponible en triangle intérieur)</td></tr>
<tr><td>15</td><td>Panne de carte de communication</td></tr>
<tr><td>16</td><td>Arrêt de réseau forcé</td></tr>
<tr><td>17</td><td>Erreur interne</td></tr>
<tr><td>18</td><td>Surtension</td></tr>
<tr><td>19</td><td>Sous-tension</td></tr>
<tr><td>23</td><td>Paramètre hors gamme</td></tr>
<tr><td>24</td><td>Déclenchement de l'entrée B</td></tr>
<tr><td>26</td><td>Perte de phase L1</td></tr>
<tr><td>27</td><td>Perte de phase L2</td></tr>
<tr><td>28</td><td>Perte de phase L3</td></tr>
<tr><td>29</td><td>L1-T1 en court-circuit</td></tr>
<tr><td>30</td><td>L2-T2 en court-circuit</td></tr>
<tr><td>31</td><td>L3-T3 en court-circuit</td></tr>
<tr><td>33</td><td>Temps - surcourant (surcharge bipasse)</td></tr>
</table>
</div>

<span id="page-15"></span>

![](_img/p0015-02.png){width=68px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>34</td><td>Surtempérature thyristor</td></tr>
<tr><td>35</td><td>Batterie/horloge</td></tr>
<tr><td>36</td><td>Circuit de thermistance</td></tr>
<tr><td>47</td><td>Surpuissance</td></tr>
<tr><td>48</td><td>Sous-puissance</td></tr>
<tr><td>56</td><td>LCP débranché</td></tr>
<tr><td>57</td><td>Détection de vitesse nulle</td></tr>
<tr><td>58</td><td>ITSM thyristor</td></tr>
<tr><td>59</td><td>Surcourant instantané</td></tr>
<tr><td>60</td><td>Capacité nominale</td></tr>
<tr><td>70</td><td>Erreur lecture courant L1</td></tr>
<tr><td>71</td><td>Erreur lecture courant L2</td></tr>
<tr><td>72</td><td>Erreur lecture courant L3</td></tr>
<tr><td>73</td><td>Couper tension secteur (tension secteur branchée en simulation de fonctionnement)</td></tr>
<tr><td>74</td><td>Raccordement du moteur T1</td></tr>
<tr><td>75</td><td>Raccordement du moteur T2</td></tr>
<tr><td>76</td><td>Raccordement du moteur T3</td></tr>
<tr><td>77</td><td>Échec d'allumage P1</td></tr>
<tr><td>78</td><td>Échec d'allumage P2</td></tr>
<tr><td>79</td><td>Échec d'allumage P3</td></tr>
<tr><td>80</td><td>Échec VZC P1</td></tr>
<tr><td>81</td><td>Échec VZC P2</td></tr>
<tr><td>82</td><td>Échec VZC P3</td></tr>
<tr><td>83</td><td>Tension de commande faible</td></tr>
<tr><td>84–96</td><td>Erreur interne x. Contacter le fournisseur local en lui indiquant le code de défaut (x).</td></tr>
</table>
</div>

<span id="page-16"></span>

![](_img/p0016-02.png){width=68px}
