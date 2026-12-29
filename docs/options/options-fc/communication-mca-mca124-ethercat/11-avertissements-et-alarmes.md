# 11 Avertissements et alarmes

## 11.1 Messages d'état

### 11.1.1 Avertissements/messages d'alarme

Les LED du LCP indique un avertissement ou une alarme. Un code s'affiche également à l'écran.

moteur se met en roue libre et l'alarme et l'avertissement clignotent. Une fois que le problème a été résolu, seule l'alarme continue de clignoter jusqu'à la réinitialisation du variateur de fréquence.

Un avertissement reste actif jusqu'à ce que sa cause soit éliminée. Dans certaines circonstances, le moteur peut continuer de fonctionner. Les messages d'avertissement ne sont pas toujours critiques.

Une alarme cause l'arrêt du variateur de fréquence. Pour reprendre l'exploitation, les alarmes doivent être remises à zéro une fois leur cause éliminée.

Trois méthodes de réinitialisation des alarmes :

- en appuyant sur [Reset],

- via une entrée digitale avec la fonction Reset,

- via la communication série/le bus de terrain optionnel.

**REMARQUE!**

Après un reset manuel à l'aide de la touche [Reset], il faut appuyer sur la touche [Auto On] pour redémarrer le moteur.

S'il est impossible de remettre une alarme à zéro, il se peut que la cause n'ait pas été éliminée ou que l'alarme soit verrouillée (voir également le Tableau 11.1).

Les alarmes à arrêt verrouillé offrent une protection supplémentaire : l'alimentation secteur doit être déconnectée avant de pouvoir remettre l'alarme à zéro. Une fois remis sous tension, le variateur de fréquence n'est plus verrouillé et peut être réinitialisé comme indiqué une fois la cause éliminée.

Les alarmes qui ne sont pas à arrêt verrouillé peuvent également être remises à zéro à l'aide de la fonction de reset automatique dans le par. 14-20 Mode reset (avertissement : une activation automatique est possible !)

Si un avertissement ou une alarme sont indiqués à côté d'un code dans le Tableau 11.1, cela signifie qu'un avertissement se produit avant une alarme ou qu'il est possible de spécifier si un avertissement ou une alarme doit apparaître pour une panne donnée.

Ceci est possible, par exemple, au par. 1-90 Protect. thermique mot.. Après une alarme ou un déclenchement, le

<span id="page-53"></span>

### 11.1.2 Liste des alarmes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>N°</td><td>Description</td><td>Avertis-sement</td><td>Alarme/déclen-chement</td><td>Alarme/alarme verrouillée</td><td>Référence<br>de paramètre</td></tr>
<tr><td>1</td><td>10 V bas</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>2</td><td>Déf zéro signal</td><td>(X)</td><td>(X)</td><td></td><td>6-01 Fonction/Tempo60</td></tr>
<tr><td>3</td><td>Pas de moteur</td><td>(X)</td><td></td><td></td><td>1-80 Fonction à l'arrêt</td></tr>
<tr><td>4</td><td>Perte phase secteur</td><td>(X)</td><td>(X)</td><td>(X)</td><td>14-12 Fonct.sur désiqui.réseau</td></tr>
<tr><td>5</td><td>Tension DC bus élevée</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>6</td><td>Tension CC bus basse</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>7</td><td>Surtension CC</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>8</td><td>Sous-tension CC</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>9</td><td>Surcharge onduleur</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>10</td><td>Surchauffe mot.</td><td>(X)</td><td>(X)</td><td></td><td>1-90 Protect. thermique mot.</td></tr>
<tr><td>11</td><td>Surchauffe therm. mot.</td><td>(X)</td><td>(X)</td><td></td><td>1-90 Protect. thermique mot.</td></tr>
<tr><td>12</td><td>Limite de couple</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>13</td><td>Surcourant</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>14</td><td>Défaut terre</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>15</td><td>Incompatibilité matérielle</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>16</td><td>Court-circuit</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>17</td><td>Dépassement réseau std</td><td>(X)</td><td>(X)</td><td></td><td>8-04 Mot de ctrl.Fonct.dépas.tps</td></tr>
<tr><td>22</td><td>Frein levage act</td><td></td><td></td><td></td><td></td></tr>
<tr><td>23</td><td>Panne de ventilateur interne</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>24</td><td>Panne de ventilateur externe</td><td>X</td><td></td><td></td><td>14-53 Surveillance ventilateur</td></tr>
<tr><td>25</td><td>Court-circuit résistance de freinage</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>26</td><td>Limite puissance résistance freinage</td><td>(X)</td><td>(X)</td><td></td><td>2-13 Frein Res Therm</td></tr>
<tr><td>27</td><td>Court-circuit hacheur de freinage</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>28</td><td>Ctrl freinage</td><td>(X)</td><td>(X)</td><td></td><td>2-15 Contrôle freinage</td></tr>
<tr><td>29</td><td>Temp. radiateur</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>30</td><td>Phase U moteur absente</td><td>(X)</td><td>(X)</td><td>(X)</td><td>4-58 Surv. phase mot.</td></tr>
<tr><td>31</td><td>Phase V moteur absente</td><td>(X)</td><td>(X)</td><td>(X)</td><td>4-58 Surv. phase mot.</td></tr>
<tr><td>32</td><td>Phase W moteur absente</td><td>(X)</td><td>(X)</td><td>(X)</td><td>4-58 Surv. phase mot.</td></tr>
<tr><td>33</td><td>Erreur charge</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>34</td><td>Défaut com.bus</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>36</td><td>Défaut secteur</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>38</td><td>Erreur interne</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>39</td><td>Capteur radiatr</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>40</td><td>Surcharge borne sortie digitale 27</td><td>(X)</td><td></td><td></td><td>5-00 Mode E/S digital, 5-01 Mode born.27</td></tr>
<tr><td>41</td><td>Surcharge borne sortie digitale 29</td><td>(X)</td><td></td><td></td><td>5-00 Mode E/S digital, 5-02 Mode born.29</td></tr>
<tr><td>42</td><td>Surcharge sortie digitale sur X30/6</td><td>(X)</td><td></td><td></td><td>5-32 S.digit.born. X30/6</td></tr>
<tr><td>42</td><td>Surcharge sortie digitale sur X30/7</td><td>(X)</td><td></td><td></td><td>5-33 S.digit.born. X30/7</td></tr>
<tr><td>46</td><td>Alim. carte puis.</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>47</td><td>Alim. 24 V bas</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>48</td><td>Alim. 1,8 V bas</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>49</td><td>Limite Vit.</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>50</td><td>AMA échouée</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>51</td><td>AMA U et Inom</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>52</td><td>AMA Inom bas</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>53</td><td>AMA moteur trop gros</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>54</td><td>AMA moteur trop petit</td><td></td><td>X</td><td></td><td></td></tr>
</table>
</div>

<span id="page-54"></span>

#### Avertissements et alarmes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>N°</td><td>Description</td><td>Avertis-sement</td><td>Alarme/déclen-chement</td><td>Alarme/alarme verrouillée</td><td>Référence<br>de paramètre</td></tr>
<tr><td>55</td><td>AMA hors gamme</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>56</td><td>AMA interrompue par l'utilisateur</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>57</td><td>Dépas. tps AMA</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>58</td><td>AMA défaut interne</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>59</td><td>Limite de courant</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>61</td><td>Erreur de traînée</td><td>(X)</td><td>(X)</td><td></td><td>4-30 Fonction perte signal de retour moteur</td></tr>
<tr><td>62</td><td>Limite fréquence de sortie</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>63</td><td>Frein mécanique bas</td><td></td><td>(X)</td><td></td><td>2-20 Activation courant frein.</td></tr>
<tr><td>64</td><td>Limite tension</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>65</td><td>Température excessive de la carte de commande</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>66</td><td>Température radiateur basse</td><td>X</td><td></td><td></td><td></td></tr>
<tr><td>67</td><td>Les options de configuration ont changé</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>68</td><td>Arrêt de sécurité</td><td>(X)</td><td>(X)<sup>1)</sup></td><td></td><td>5-19 Arrêt de sécurité borne 37</td></tr>
<tr><td>69</td><td>T° carte puis.</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>70</td><td>Configuration FC illégale</td><td></td><td></td><td>X</td><td></td></tr>
<tr><td>71</td><td>Ar.sécu PTC1</td><td>X</td><td>X<sup>1)</sup></td><td></td><td>5-19 Arrêt de sécurité borne 37</td></tr>
<tr><td>72</td><td>Panne dangereuse</td><td></td><td></td><td>X<sup>1)</sup></td><td>5-19 Arrêt de sécurité borne 37</td></tr>
<tr><td>73</td><td>Arrt sécu autoR</td><td></td><td></td><td></td><td></td></tr>
<tr><td>77</td><td>ModePuiss. rédt</td><td>X</td><td></td><td></td><td>14-59 Nombre effectif d'onduleurs</td></tr>
<tr><td>79</td><td>ConfigPSprohib</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>80</td><td>Variateur initialisé à val. défaut</td><td></td><td>X</td><td></td><td></td></tr>
<tr><td>81</td><td>CSIV corrompu</td><td></td><td></td><td></td><td></td></tr>
<tr><td>82</td><td>Err. par. CSIV</td><td></td><td></td><td></td><td></td></tr>
<tr><td>85</td><td>Erreur Profibus/Profisafe</td><td></td><td></td><td></td><td></td></tr>
<tr><td>90</td><td>Perte codeur</td><td>(X)</td><td>(X)</td><td></td><td>17-61 Surveillance signal codeur</td></tr>
<tr><td>91</td><td>Réglages incorrects entrée analogique 54</td><td></td><td></td><td>X</td><td>S202</td></tr>
<tr><td>100-199</td><td>Voir le Manuel d'utilisation du MCO 305 MG33KYXX</td><td></td><td></td><td></td><td></td></tr>
<tr><td>243</td><td>Frein IGBT</td><td>X</td><td>X</td><td></td><td></td></tr>
<tr><td>244</td><td>Temp. radiateur</td><td>X</td><td>X</td><td>X</td><td></td></tr>
<tr><td>245</td><td>Capteur radiatr</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>246</td><td>Alim. carte puis.</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>247</td><td>T° carte puis.</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>248</td><td>ConfigPSprohib</td><td></td><td>X</td><td>X</td><td></td></tr>
<tr><td>250</td><td>Nouvelle pièce</td><td></td><td></td><td>X</td><td>14-23 Réglage code de type</td></tr>
<tr><td>251</td><td>Nouv. code type</td><td></td><td>X</td><td>X</td><td></td></tr>
</table>
</div>

Tableau 11.1 Liste des codes d'alarme/avertissement

(X) Dépendant du paramètre

1) Ne peut pas être réinitialisé automatiquement via le par. 14-20 Mode reset.

Un déclenchement est l'action qui se produit lorsqu'une alarme apparaît. Il met le moteur en roue libre et peut être réinitialisé en appuyant sur [Reset] ou en faisant un reset via une [1] entrée digitale (groupe de paramètres 5-1*). L'événement à l'origine d'une alarme ne peut pas endommager le variateur de fréquence ni provoquer de conditions dangereuses. Un déclenchement verrouillé est une action qui se produit en cas d'alarme ; il peut

endommager le variateur de fréquence ou les éléments raccordés. Une situation d'alarme verrouillée ne peut être réinitialisée que par un cycle de mise hors tension puis sous tension.

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Avertissement</td><td>jaune</td></tr>
<tr><td>Alarme</td><td>rouge clignotant</td></tr>
<tr><td>Alarme verrouillée</td><td>jaune et rouge</td></tr>
</table>
</div>

Tableau 11.2 Indication LED

<span id="page-56"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit</td><td>Hex</td><td>Déc</td><td>Mot d'alarme</td><td>Mot d'alarme 2</td><td>Mot d'avertissement</td><td>Mot d'avertis-sement 2</td><td>Mot d'état<br>élargi</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Contrôle freinage</td><td>Arrêt pour intervention, lecture/écriture</td><td>Contrôle freinage</td><td></td><td>Marche rampe</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>T° carte puis.</td><td>Arrêt pour intervention, (réservé)</td><td>T° carte puis.</td><td></td><td>AMA active</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Défaut terre</td><td>Arrêt pour intervention, code type/pièce de rechange</td><td>Défaut terre</td><td></td><td>Démarrage SH/SAH</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>T° carte cmde</td><td>Arrêt pour intervention, (réservé)</td><td>T° carte cmde</td><td></td><td>Ralentis.</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Dép. tps.mot ctrl</td><td>Arrêt pour intervention, (réservé)</td><td>Dép. tps.mot ctrl</td><td></td><td>Rattrapage</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Surcourant</td><td></td><td>Surcourant</td><td></td><td>Sign.retour ht</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Limite couple</td><td></td><td>Limite couple</td><td></td><td>Sign.retour bs</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Surt.therm.mot.</td><td></td><td>Surt.therm.mot.</td><td></td><td>Courant sortie haut</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Surch.ETR mot.</td><td></td><td>Surch.ETR mot.</td><td></td><td>Courant sortie bas</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Surch.onduleur</td><td></td><td>Surch.onduleur</td><td></td><td>Fréq. sortie haute</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Soustension CC</td><td></td><td>Soustension CC</td><td></td><td>Fréq. sortie basse</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Surtension CC</td><td></td><td>Surtension CC</td><td></td><td>Test frein OK</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Court-circuit</td><td></td><td>Tens.CCbus bas</td><td></td><td>Freinage max.</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Erreur charge</td><td></td><td>Tens.DC Bus Hte</td><td></td><td>Freinage</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Perte phase secteur</td><td></td><td>Perte phase secteur</td><td></td><td>Hors plage de vitesse</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>AMA pas OK</td><td></td><td>Pas de moteur</td><td></td><td>OVC active</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Déf.zéro signal</td><td></td><td>Déf.zéro signal</td><td></td><td>Frein CA</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Erreur interne</td><td>Erreur KTY</td><td>10 V bas</td><td>Avert. KTY</td><td>Serrure à horloge avec mot de passe</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Frein surcharge</td><td>Erreur ventilateurs</td><td>Frein surcharge</td><td>Avert. ventilateur s</td><td>Protection par mdp</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Phase U abs.</td><td>Erreur ECB</td><td>Résistance de freinage</td><td>Avert. ECB</td><td></td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Phase V abs.</td><td></td><td>Frein IGBT</td><td></td><td></td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Phase W abs.</td><td></td><td>Limite Vit.</td><td></td><td></td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Défaut com.bus</td><td></td><td>Défaut com.bus</td><td></td><td>Inutilisé</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Alim. 24 V bas</td><td></td><td>Alim. 24 V bas</td><td></td><td>Inutilisé</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Panne secteur</td><td></td><td>Panne secteur</td><td></td><td>Inutilisé</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Alim. 1,8 V bas</td><td></td><td>Limite de courant</td><td></td><td>Inutilisé</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Résistance de freinage</td><td></td><td>Temp. basse</td><td></td><td>Inutilisé</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Frein IGBT</td><td></td><td>Limite tension</td><td></td><td>Inutilisé</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Modif. option</td><td></td><td>Perte codeur</td><td></td><td>Inutilisé</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Init. variateur</td><td></td><td>Lim.fréq. sortie</td><td></td><td>Inutilisé</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Arrêt de sécurité (A68)</td><td>Arrêt de sécurité PTC 1 (A71)</td><td>Arrêt de sécurité (W68)</td><td>Arrêt de sécurité PTC 1 (W71)</td><td>Inutilisé</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Frein méca. bas</td><td>Panne dangereuse (A72)</td><td>Mot d'état élargi</td><td></td><td>Inutilisé</td></tr>
</table>
</div>

Tableau 11.3 Description du mot d'alarme, du mot d'avertissement et du mot d'état élargi

<span id="page-57"></span>

Les mots d'alarme, d'avertissement et d'état élargi peuvent être lus à des fins de diagnostic par l'intermédiaire du bus série ou du bus de terrain optionnel. Voir aussi 16-94 Mot état élargi.

<span id="page-58"></span>

### Indice

### A

|Abréviations.............................................................................................. 6|
|---|
|Absence De Communication Avec Le Variateur De Fréquence<br>...... 46|
|Avertissements...................................................................................... 52|

### C

|Câblage.................................................................................................... 39|
|---|
|Communication Par PDO................................................................... 15|
|Configuration............................................................................. 34, 38, 6|
|Connaissances Préliminaires............................................................... 5|

### D

|DeviceNet.................................................................................................. 5|
|---|
|Documentation....................................................................................... 5|
|Données|
|De Contrôle De Process................................................................. 15|
|De Process.......................................................................................... 15|
|D'état Du Process............................................................................. 15|
|E|

|E/S................................................................................................................. 6|
|---|
|É|
|État Des Voyants................................................................................... 45|
|E|
|EtherCAT.................................................................................................... 5|
|Ethernet.............................................................................. 10, 12, 37, 39|
|F|
|Fonctionnement Du Contrôle De Process................................... 17|
|H|
|Hypothèses De Départ.......................................................................... 5|

|M|
|---|
|Matériel.................................................................................................. 3, 5|
|Messages D'alarme.............................................................................. 52|
|Mot|
|D'alarme.............................................................................................. 49|
|D'avertissement................................................................................ 49|
|De Contrôle Conforme Au Profil FC (CTW)............................. 22|

|P|
|---|
|Paramètres|
|Paramètres..................................................................................... 3, 12|
|Du VLT.................................................................................................. 12|
|Précautions CEM................................................................................... 10|
|Profibus....................................................................................................... 5|
|Profil De Contrôle................................................................................. 17|

### R

|Référence................................................................................................... 6|
|---|
|Réglages IP.............................................................................................. 12|
|Réseau...................................................................................... 5, 10, 37, 7|

### S

|Secours CC................................................................................................. 5|
|---|
|Sécurité....................................................................................................... 3<br>T|
|Topologie................................................................................................ 10|
|U<br>Utilisation Des Références................................................................. 16|
|V<br>Vue D'ensemble....................................................................................... 8|

### U

|I<br>Influence Des Bornes D'entrées Digitales Sur Le Mode De<br>Contrôle Du FC...... 1|
|---|
|Installation........................................................................................ 3, 5, 7|
|IP21/Type 1................................................................................................ 5|
|L|

Le Variateur De Fréquence Ne Répond Pas Aux Signaux De Contrôle ...... 46 LED ............................................................................................................... 6
