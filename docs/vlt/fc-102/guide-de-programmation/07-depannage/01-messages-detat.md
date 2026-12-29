# 7.1 Messages d’état

## 7.1.1 Avertissements et alarmes

Un avertissement ou une alarme est signalé(e) par le voyant correspondant sur l’avant du variateur et par un code affiché à l’écran.

Un avertissement reste actif jusqu’à ce que sa cause soit éliminée. Dans certaines circonstances, le moteur peut continuer de fonctionner. Certains messages d’avertissement peuvent être critiques mais ce n’est pas toujours le cas.

En cas d’alarme, le variateur s’arrête. Réinitialiser l’alarme pour reprendre l’exploitation une fois la cause éliminée.

Il existe trois méthodes de réinitialisation :

- appuyer sur [Reset].

- via une entrée digitale avec le mode de reset.

- via la communication série/le bus de terrain optionnel.

**REMARQUE**

Après un reset manuel à l’aide de la touche [Reset], appuyer sur [Auto On] pour redémarrer le moteur.

S’il est impossible de réinitialiser une alarme, il se peut que la cause n’ait pas été éliminée ou que l’alarme soit verrouillée.

Les alarmes verrouillées offrent une protection supplémentaire : l’alimentation réseau doit être déconnectée avant de pouvoir réinitialiser l’alarme. Une fois remis sous tension, le variateur n’est plus verrouillé et peut être réinitialisé une fois la cause éliminée.

Les alarmes qui ne sont pas verrouillées peuvent également être réinitialisées à l’aide du mode de reset automatique dans le paramètre 14-20 Mode reset (avertissement : réveil automatique possible.).

Si un avertissement ou une alarme est indiqué(e) à côté d’un code dans la liste des codes d’alarme/avertissement, cela signifie soit qu’un avertissement se produit avant une alarme, soit que l’on peut décider si un avertissement ou une alarme doit s’afficher pour un défaut donné.

À titre d’exemple, c’est possible au paramètre 1-90 Protect. thermique mot. Après une alarme ou un arrêt, le moteur se met en roue libre et l’alarme et l’avertissement clignotent. Une fois que le problème a été résolu, l’alarme continue de clignoter jusqu’à la réinitialisation du variateur.

**REMARQUE**

Aucune détection d’absence de phase moteur (n° 30-32) ou détection de calage n’est active lorsque le paramètre 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant.

## 7.1.2 Liste des codes d’alarme/avertissement

**REMARQUE**

Si plusieurs sélections sont cochées par défaut, cela indique que l’avertissement passe au statut d’alarme après un délai donné.

- X = Par défaut

- (X) = Sélection possible

- – = Ne s’applique pas

<span id="page-713"></span>

**Tableau 80: Liste des codes d’alarme/avertissement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>1</td><td>10 V bas</td><td>X</td><td>–</td><td>–</td><td>Paramètre 14-90.0 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>2</td><td>Défaut zéro signal</td><td>X</td><td>(X)</td><td>–</td><td>Paramètre 6-01 Fonction/Tempo60, paramètre 6-02 Fonction/tempo60 mode incendie</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>3</td><td>Aucun mo-teur conn.</td><td>X</td><td>(X)</td><td>–</td><td>Paramètre 1-80 Fonction à l’arrêt</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>4</td><td>Perte phase s.</td><td>X</td><td>(X)</td><td>X</td><td>Paramètre 14-12 Fonct.sur désiqui.rése au</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>X</td></tr>
<tr><td>5</td><td>Tens.DC Bus Hte</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>6</td><td>Tens.CCbus bas</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>7</td><td>Surtension CC</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Arrêt+RAZ</td><td>Arrêt</td><td>Avertisse-ment/arrêt</td><td>–</td></tr>
<tr><td>8</td><td>Soustension CC</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Arrêt+RAZ</td><td>Arrêt</td><td>Avertisse-ment/arrêt</td><td>–</td></tr>
</table>
</div>

<span id="page-714"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td rowspan="2">9</td><td rowspan="2">Surch.ondule ur</td><td>–</td><td>X</td><td>–</td><td>Il est égale-ment pos-sible de régler le paramètre 14-61 Fonct. en surcharge onduleur sur [0] Dé-classer</td><td rowspan="2">Ignoré</td><td rowspan="2">Ignoré</td><td rowspan="2">Avertisse-ment/arrêt</td><td rowspan="2">X</td></tr>
<tr><td>X</td><td>–</td><td>–</td><td>Il est égale-ment pos-sible de régler le paramètre 14-90 Niveau panne sur [0] Inactif</td></tr>
<tr><td>10</td><td>Surch.ETR mot.</td><td>X</td><td>X</td><td>–</td><td>Paramètre 1-90 Protect. thermique mot.</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>11</td><td>Surt. therm. mot</td><td>X</td><td>X</td><td>–</td><td>Paramètre 1-90 Protect. thermique mot.</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>12</td><td>Limite couple</td><td>X</td><td>–</td><td>–</td><td>Paramètre 14-90.6 Niveau panne et paramètre 14-25 Délais Al./C.limit ?</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment/arrêt</td><td>–</td></tr>
<tr><td>13</td><td>Surcourant</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Arrêt+RAZ</td><td>Arrêt</td><td>Alarme verr.</td><td>–</td></tr>
</table>
</div>

<span id="page-715"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>14</td><td>Défaut de terre</td><td>–</td><td>X</td><td>–</td><td>Paramètre 14-90.4 Niveau panne</td><td>Arrêt+RAZ</td><td>Arrêt</td><td>Arrêt</td><td>–</td></tr>
<tr><td>15</td><td>HW incomp.</td><td>–</td><td>X</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>–</td></tr>
<tr><td>16</td><td>Court-circuit</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90.8 Niveau panne Alarme verr. par défaut</td><td>Arrêt+RAZ</td><td>Arrêt</td><td>Alarme verr.</td><td>–</td></tr>
<tr><td>17</td><td>Dép.tps.mot ctrl</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 8-04 Contrôle Fonct.dépa s.tps, [0] Inactif par défaut</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>18</td><td>Échec au dé-mar.</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>20</td><td>Err. entrée t°</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>21</td><td>Erreur par.</td><td>–</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>23</td><td>Ventil. int.</td><td>X</td><td>(X)</td><td>–</td><td>Paramètre 14-53 Surveillanc e ventilateur</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>24</td><td>Ventil. ext.</td><td>X</td><td>(X)</td><td>–</td><td>Paramètre 14-53 Surveillanc e ventilateur</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>25</td><td>Résis. frei-nage</td><td>X</td><td>(X)</td><td>(X)</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td></td><td>–</td></tr>
<tr><td>26</td><td>Frein sur-charge</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 2-13 Frein Res Therm, [0] Inactif par défaut</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
</table>
</div>

<span id="page-716"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>27</td><td>Frein IGBT</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment/arrêt</td><td>–</td></tr>
<tr><td>28</td><td>Test frein</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Paramètre 2-15 Contrôle freinage</td><td>Ignoré</td><td>Ignoré</td><td>(Avertissem ent/alarme verrouillée)</td><td>–</td></tr>
<tr><td>29</td><td>Power mo-dule temp</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90.9 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td rowspan="2">30</td><td rowspan="2">Phase U abs.</td><td>–</td><td>–</td><td>–</td><td>Il est égale-ment pos-sible de régler le paramètre 4-58 Surv. phase mot. sur [0] Désactivé.</td><td rowspan="2">Ignoré</td><td rowspan="2">Ignoré</td><td rowspan="2">Alarme verr.</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90.16 Niveau panne</td></tr>
<tr><td rowspan="2">31</td><td rowspan="2">Phase V abs.</td><td>–</td><td>–</td><td>–</td><td>Il est égale-ment pos-sible de régler le paramètre 4-58 Surv. phase mot. sur [0] Désactivé.</td><td rowspan="2">Ignoré</td><td rowspan="2">Ignoré</td><td rowspan="2">Alarme verr.</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90.16 Niveau panne</td></tr>
</table>
</div>

<span id="page-717"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td rowspan="2">32</td><td rowspan="2">Phase W abs.</td><td>–</td><td>–</td><td>–</td><td>Il est égale-ment pos-sible de régler le paramètre 4-58 Surv. phase mot. sur [0] Désactivé.</td><td rowspan="2">Ignoré</td><td rowspan="2">Ignoré</td><td rowspan="2">Alarme verr.</td><td rowspan="2">–</td></tr>
<tr><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90.16 Niveau panne</td></tr>
<tr><td>33</td><td>Erreur charge</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td>34</td><td>Défaut com.bus</td><td>X</td><td>–</td><td>–</td><td>Paramètre 14-90.27 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment/arrêt</td><td>–</td></tr>
<tr><td>35</td><td>Erreur option</td><td>â€“</td><td>X</td><td>–</td><td>â€“</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>36</td><td>Panne sec-teur</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 14-10 Panne secteur, [0] Inactif par défaut</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>38</td><td>Erreur in-terne</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>X</td></tr>
<tr><td>39</td><td>Capteur ra-diat</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td>40</td><td>Surcharge T27</td><td>(X)</td><td>–</td><td>–</td><td>Paramètre 5-00<br>Mode E/S digital et paramètre 5-01 Mode born.27</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment)</td><td>–</td></tr>
</table>
</div>

<span id="page-718"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>41</td><td>Surcharge T29</td><td>(X)</td><td>–</td><td>–</td><td>Paramètre 5-00 Mode E/S digital, paramètre 5-02 Mode born.29</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment)</td><td>–</td></tr>
<tr><td>42</td><td>Surcharge X30/6-7</td><td>(X)</td><td>–</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>43</td><td>Alim. externe (opt°)</td><td>X</td><td>–</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>45</td><td>Défaut terre 2</td><td>–</td><td>X<sup>(1)(1)</sup></td><td>–</td><td>Paramètre 14-90.5 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>46</td><td>Alim. carte puis.</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>–</td></tr>
<tr><td>47</td><td>Alim. 24 V basse</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>–</td></tr>
<tr><td>48</td><td>Alim 1,2 V bas</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>–</td></tr>
<tr><td>49</td><td>Limite Vit.</td><td>X</td><td>(X)</td><td>–</td><td>Paramètre 1-86 Arrêt vit. basse [tr/min]</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment/(ar-rêt)</td><td>–</td></tr>
<tr><td>50</td><td>Étalonnage AMA</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>51</td><td>AMA Vérif. U et Inom.</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>52</td><td>AMA Inom bas</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>53</td><td>AMA gros moteur</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>54</td><td>AMA-petit mot</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>55</td><td>AMA hors gam.</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
</table>
</div>

<span id="page-719"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>56</td><td>Interrup. AMA</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>57</td><td>AMA dépas.tps</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>58</td><td>AMA déf. Int.</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>59</td><td>Limite cou-rant</td><td>X</td><td>–</td><td>–</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>60</td><td>Verrouillage ext.</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>61</td><td>Err. traînée</td><td>(X)</td><td>(X)</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>62</td><td>Lim.fréq. sor-tie</td><td>X</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>63</td><td>Frein méca. bas</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>64</td><td>Limite ten-sion</td><td>X</td><td>–</td><td>–</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>65</td><td>Ctrl T° carte</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90.11 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td>66</td><td>Temp. basse</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>67</td><td>Modif. option</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>68</td><td>Arrêt sécurité</td><td>(X)</td><td>X<sup>(1)</sup></td><td>–</td><td>Paramètre 5-19 Arrêt de sécurité borne 37</td><td>Arrêt</td><td>Arrêt</td><td>Arrêt</td><td>–</td></tr>
<tr><td>69</td><td>T° carte puis.</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td>70</td><td>ConfigFCpro-hibé</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>–</td></tr>
</table>
</div>

![](../_img/p0719-03.png){width=720px}

<span id="page-720"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>71</td><td>Arrêt de sécu PTC 1</td><td>(X)</td><td>X<sup>(1)</sup></td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment/arrêt</td><td>–</td></tr>
<tr><td>72</td><td>Panne dan-ger</td><td>–</td><td>–</td><td>X<sup>(1)</sup></td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>–</td></tr>
<tr><td>73</td><td>Arrêt redém. auto</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 5-19 Arrêt de sécurité borne 37</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>76</td><td>Config alim.</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>77</td><td>M puiss. ré-duit</td><td>X</td><td>–</td><td>–</td><td>Paramètre 14-59 Nombre effectif d’onduleurs</td><td></td><td></td><td></td><td></td></tr>
<tr><td>79</td><td>ConfigPSpro-hib</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>–</td></tr>
<tr><td>80</td><td>Init. variateur</td><td>–</td><td>X</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Arrêt</td><td>–</td></tr>
<tr><td>81</td><td>CSIV cor-rompu</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>82</td><td>Err.par. CSIV</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>88</td><td>Option de-tection</td><td>–</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>90</td><td>Surv. codeur</td><td>X</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>91</td><td>Erreur déf.AI54</td><td>â€“</td><td>X</td><td>–</td><td></td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>–</td></tr>
<tr><td>92</td><td>Abs. de débit</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 22-23 Fonct. abs débit</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>93</td><td>Pompe à sec</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 22-26 Fonct. pompe à sec</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
</table>
</div>

<span id="page-721"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>94</td><td>Fin de courbe</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 22-50 Fonc-tion fin courbe</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>â€“</td></tr>
<tr><td>95</td><td>Courroie cas-sée</td><td>(X)</td><td>(X)</td><td>–</td><td>Paramètre 22-60 Fonct. courroi. cassée</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>96</td><td>Démar. re-tardé</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>97</td><td>Arrêt retardé</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>98</td><td>Déf. horloge</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>99</td><td>Rotor ver-rouill</td><td>–</td><td>(X)</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>–</td></tr>
<tr><td>103</td><td>Num. axe illé-gal</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>104</td><td>Ventil. in-terne</td><td>X</td><td>X</td><td>–</td><td>Paramètre 14-53 Surveillanc e ventilateur</td><td>Ignoré</td><td>Ignoré</td><td>(Avertisse-ment/Arrêt)</td><td>–</td></tr>
<tr><td>105</td><td>Err.non réinit.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>106</td><td>Orig. inexé-cutée</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>108</td><td>Erreur posi-tion</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>109</td><td>Index introu-vable</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>110</td><td>Cmd. incon-nue</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>111</td><td>Fin course SW</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-722"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>112</td><td>Param. in-connu</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>113</td><td>FC non activé</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>114</td><td>Trop de boucles</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>115</td><td>Échec enr. par.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>116</td><td>Mémoire pa-ram.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>117</td><td>Mémoire progr.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>118</td><td>Reset par CPU</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>119</td><td>Abandon uti-lis.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>122</td><td>Mot. rotat. unexp.</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>124</td><td>User alert</td><td>X</td><td>(X)</td><td>(X)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>125</td><td>Fin course HW</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>129</td><td>I2C comm. failure</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>144</td><td>Inrush supply</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>145</td><td>Ext. SCR di-sable</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>146</td><td>Mains vol-tage</td><td>X</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>147</td><td>Mains fre-quency</td><td>X</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>148</td><td>System temp</td><td>X</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>149</td><td>Trop d’interr.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>150</td><td>Pas de 24V ext.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>151</td><td>GOSUB &gt; li-mite</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0722-03.png){width=701px}

<span id="page-723"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>152</td><td>Trop de ’re-turn’</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>154</td><td>Surcharge s.dig.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>155</td><td>Échec liaison</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>161</td><td>Feedback not ready</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>162</td><td>Erreur mé-moire</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>163</td><td>ATEX ETR cur.lim.warni ng</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>164</td><td>ATEX ETR cur.lim.alarm</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>165</td><td>ATEX ETR freq.lim.warn ing</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>166</td><td>ATEX ETR freq.lim.alar m</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>170</td><td>Taille tab. (DIM)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>171</td><td>Tab. trop pe-tit</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>179</td><td>Dépas. Waitndx</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>184</td><td>ONTIME &gt; li-mite</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>187</td><td>Mémoire in-suff.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>190</td><td>Mémoire verr.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>191</td><td>Tab.cameillé gal</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>192</td><td>Erreur codeur</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>199</td><td>Err. int. MCO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0723-03.png){width=720px}

<span id="page-724"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>200</td><td>Mode incen-die</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>201</td><td>M incend. a été actif</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>202</td><td>Hors lim.incendi</td><td>X</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>203</td><td>Moteur man-qnt</td><td>X</td><td>–</td><td>–</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>204</td><td>Rotor ver-rouill</td><td>X</td><td>–</td><td>–</td><td></td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment</td><td>–</td></tr>
<tr><td>219</td><td>Pump inter-lock</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>220</td><td>Arrêt sur-charge</td><td>–</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>221</td><td>Verrouill by-pass</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>222</td><td>Échec ouvert. M2</td><td>–</td><td>–</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>223</td><td>Échec ferm. M2</td><td>–</td><td>–</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>224</td><td>Échec ouvert. M3</td><td>–</td><td>–</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>225</td><td>Surch.X59/3-6</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>226</td><td>Échec fermé M3</td><td>–</td><td>–</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>227</td><td>Err.comm.by pas</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>228</td><td>Tens° bas APU</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>229</td><td>Déconnex. mot.</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>230</td><td>Échec lecture</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>231</td><td>Fin lecture</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>232</td><td>Lecture en cours</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0724-03.png){width=701px}

<span id="page-725"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>239</td><td>SAS file inva-lid</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>240</td><td>Échec écri-ture</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>241</td><td>Fin écriture</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>242</td><td>Écriture en cours</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>243</td><td>Frein IGBT</td><td>(X)</td><td>(X)</td><td>(X)</td><td>Paramètre 2-13 Frein Res Therm, [0] Inactif par défaut</td><td>Ignoré</td><td>Ignoré</td><td>Avertisse-ment/arrêt</td><td>–</td></tr>
<tr><td>244</td><td>Temp. radia-teur</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td>245</td><td>Capteur ra-diatr</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td>246</td><td>Alim. carte puis.</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>–</td></tr>
<tr><td>247</td><td>T° carte puis.</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>X</td></tr>
<tr><td>248</td><td>ConfigPSpro-hib</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>–</td></tr>
<tr><td>249</td><td>T° basse redres</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>250</td><td>Nouvelle pièce</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme verr.</td><td>–</td></tr>
<tr><td>251</td><td>Nouv. code type</td><td>–</td><td>–</td><td>X</td><td>–</td><td>Ignoré</td><td>Ignoré</td><td>Alarme/Alarme verr.</td><td>–</td></tr>
<tr><td>252</td><td>Surcharge X49/7</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>253</td><td>Surcharge X49/9</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0725-03.png){width=720px}

<span id="page-726"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>254</td><td>Surcharge X49/11</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>280</td><td>Fire m service warning</td><td>X</td><td>–</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>281</td><td>FM OPR unexpected</td><td>X</td><td>–</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td></tr>
<tr><td>290</td><td>Connection to one mas-ter is lost</td><td>X</td><td>–</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>300</td><td>Déf. cont. sect.</td><td>–</td><td>–</td><td>X</td><td>Paramètre 14-90 Niveau panne</td><td>Ignorer</td><td>Ignorer</td><td>Alarme verr.</td><td></td></tr>
<tr><td>301</td><td>Déf.cont faib.ch</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>421</td><td>FPC temp</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>423</td><td>FPC updating</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>424</td><td>FPC update success</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>425</td><td>FPC update failure</td><td>–</td><td>–</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>426</td><td>FPC config</td><td>–</td><td>–</td><td>X</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>427</td><td>FPC supply</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>432</td><td>Inrush mode error</td><td>–</td><td>X</td><td>–</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>500<sup>(2), (3)</sup></td><td>Stator S2</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.0 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>501</td><td>Load high S2</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.1 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>502</td><td>Sensor 1 high S2</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.2 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>503</td><td>Sensor 2 high S2</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.3 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
</table>
</div>

![](../_img/p0726-03.png){width=701px}

<span id="page-727"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>504</td><td>Sensor 3 high S2</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.4 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>505</td><td>Sensor 4 high S2</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.5 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>506</td><td>Load low S2</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.1 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>510</td><td>Stator</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.0 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>511</td><td>Charge</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.1 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>512</td><td>Sensor 1 high S1</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.2 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>513</td><td>Sensor 2 high S1</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.3 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>514</td><td>Sensor 3 high S1</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.4 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>515</td><td>Sensor 4 high S1</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.5 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>516</td><td>Load low S1</td><td>(X)</td><td>(X)</td><td></td><td>Paramètre 45-00.1 Function</td><td>Ignoré</td><td>Ignoré</td><td>Ignoré</td><td></td></tr>
<tr><td>520</td><td>Stator thld at max/min</td><td>(X)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>521</td><td>Load thld at max/min</td><td>(X)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-728"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Description</strong></th><th><strong>Avertisse-ment</strong></th><th><strong>Alarme/arrêt</strong></th><th><strong>Alarme/ver-rouillée</strong></th><th><strong>Référence du para-mètre</strong></th><th colspan="3"><strong>Traitement des alarmes en mode incendie sélectionné dans le</strong> paramètre 24-09 Trait.alarm.mode incendie<strong>. Les alarmes critiques provoquent un arrêt</strong></th><th><strong>Alarmes affectant la garantie en mode incendie</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td><strong>[0] Arrêt +RAZ</strong></td><td><strong>[1] Arrêt</strong></td><td><strong>[2] Test</strong></td><td></td></tr>
<tr><td>522</td><td>Le calcul du seuil du cap-teur 1 dé-passe la va-leur maxi-male</td><td>(X)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>523</td><td>Le calcul du seuil du cap-teur 2 dé-passe la va-leur maxi-male</td><td>(X)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>524</td><td>Le calcul du seuil du cap-teur 3 dé-passe la va-leur maxi-male</td><td>(X)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>525</td><td>Le calcul du seuil du cap-teur 4 dé-passe la va-leur maxi-male</td><td>(X)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>600</td><td>Thread ti-ming</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

_1) Ne peut pas être réinitialisé automatiquement via le_ paramètre 14-20 Mode reset _._

_2) Tous les avertissements et alarmes 500 à 525 nécessitent une licence CBM._

_3) Tous les avertissements et alarmes CBM peuvent être réglés sur avertissement et alarme/arrêt, l’avertissement étant défini par défaut si la licence CBM est installée et la surveillance activée._

Un arrêt (trip) est l’action qui suit une alarme. L’arrêt met le moteur en roue libre et est réinitialisé en appuyant sur [ _Reset_ ] ou via une entrée digitale ( _groupe de paramètres 5-1* Entrées digitales_ ). L’événement à l’origine d’une alarme ne peut pas endommager le variateur ni provoquer de conditions dangereuses.

Une alarme verrouillée est une action qui se produit en cas d’alarme pouvant endommager le variateur ou les éléments raccordés. Une situation d’alarme verrouillée ne peut être réinitialisée que par un cycle de puissance.

<span id="page-729"></span>

## 7.1.3 Voyant

**Tableau 81: Voyant**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Avertissement</td><td>Jaune</td></tr>
<tr><td>Alarme</td><td>Rouge clignotant</td></tr>
<tr><td>Alarme verrouillée</td><td>Jaune et rouge</td></tr>
</table>
</div>

## 7.1.4 Mot d’alarme, mot d’avertissement et mot d’état élargi

**Tableau 82: Description du mot d’alarme**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Déc</strong></th><th><strong>Mot d’alarme</strong></th><th><strong>Mot d’alarme 2</strong></th><th><strong>Mot d’alarme 3</strong></th></tr>
<tr><td>Paramètre 16-90 Mot d’alarme</td><td>Paramètre 16-91 Mot d’alarme 2</td><td>Paramètre 16-97 Mot d’alarme 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Test frein (A28)</td><td>Arrêt pour interven-tion, lecture/écriture</td><td>Err. entrée t°</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Temp. carte puiss. (A69)</td><td>Arrêt pour interven-tion, (réservé)</td><td>Défaut Memory Mo-dule</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Défaut terre (A14)</td><td>Arrêt pour inter-vention, code type/pièce de rechange</td><td>Erreur ventilateur in-terne</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ctrl T° carte (A65)</td><td>Arrêt pour interven-tion, (réservé)</td><td>Défaut sync.</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Dép.tps.mot ctrl (A17)</td><td>Arrêt pour interven-tion, (réservé)</td><td>Défaut OPM</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Surcourant (A13)</td><td>Réservé</td><td>–</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Limite couple (A12)</td><td>Réservé</td><td>Convertisseur Profi-bus non valide</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Surt.therm.mot. (A11)</td><td>Réservé</td><td>–</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Surch.ETR mot. (A10)</td><td>Réservé</td><td>–</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Surch.onduleur (A9)</td><td>Refoulement haut</td><td>–</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Soustension CC (A8)</td><td>Échec au démar.</td><td>–</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Surtension CC (A7)</td><td>Limite Vit.</td><td>–</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Court-circuit (A16)</td><td>Verrouillage ext.</td><td>–</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Erreur charge (A33)</td><td>Combi. d’options illégale</td><td>–</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Perte phase s. (A4)</td><td>Aucune option de sécurité</td><td>–</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>AMA pas OK</td><td>Réservé</td><td>–</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Déf.zéro signal (A2)</td><td>Réservé</td><td>–</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Erreur interne (A38)</td><td>Erreur KTY</td><td>–</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Frein surcharge (A26)</td><td>Erreur ventilateurs</td><td>–</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Phase U abs. (A30)</td><td>Erreur ECB</td><td>–</td></tr>
</table>
</div>

<span id="page-730"></span>

**Tableau 82: Description du mot d’alarme -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Bit</strong></th><th rowspan="2"><strong>Hex</strong></th><th rowspan="2"><strong>Déc</strong></th><th><strong>Mot d’alarme</strong></th><th><strong>Mot d’alarme 2</strong></th><th><strong>Mot d’alarme 3</strong></th></tr>
<tr><td>Paramètre 16-90 Mot d’alarme</td><td>Paramètre 16-91 Mot d’alarme 2</td><td>Paramètre 16-97 Mot d’alarme 3</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Phase V abs. (A31)</td><td>Hoist mechanical brake (A22)</td><td>–</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Phase W abs. (A32)</td><td>Réservé</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Défaut com.bus (A34)</td><td>Réservé</td><td>–</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Alim. 24 V bas (A47)</td><td>Réservé</td><td>–</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Panne secteur (A36)</td><td>Réservé</td><td>–</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Alim. 1,8 V bas (A48)</td><td>Limite courant (A59)</td><td>Mode incendie</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Résis. freinage (A25)</td><td>Motor rotating unexpectedly (A122)</td><td>Sensor 4</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Frein IGBT (A27)</td><td>Réservé</td><td>Sensor 3</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Modif. option (A67)</td><td>Réservé</td><td>Sensor 2</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Init. variateur (A80)</td><td>Encoder loss (A90)</td><td>Sensor 1</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Arrêt sécurité (A68)</td><td>PTC thermistor (A74)</td><td>Charge</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Frein méca. bas (A63)</td><td>Panne danger (A72)</td><td>Stator</td></tr>
</table>
</div>

**Tableau 83: Description du mot d’avertissement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d’avertissement</strong></th><th><strong>Mot d’avertissement 2</strong></th><th><strong>Warning word 3</strong></th></tr>
<tr><td></td><td></td><td></td><td>Paramètre 16-92 Mot avertis.</td><td>Paramètre 16-93 Mot d’avertissement 2</td><td>Paramètre 16-98 Warning Word 3</td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Test frein (W28)</td><td>Démar. retardé</td><td>Err. entrée t°</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>Temp. carte puiss. (A69)</td><td>Arrêt retardé</td><td>–</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Défaut terre (W14)</td><td>Réservé</td><td>Avertissement venti-lateur interne</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>T° carte cmde (W65)</td><td>Réservé</td><td>–</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Dép.tps.mot ctrl (W17)</td><td>–</td><td>–</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Surcourant (W13)</td><td>Réservé</td><td>Test fonction MOC</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Limite couple (W12)</td><td>Réservé</td><td>Avertissement temps de convertis-seur Profibus</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Surt.therm.mot. (W11)</td><td>Réservé</td><td>FiremodeActive</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Surch.ETR mot. (W10)</td><td>Réservé</td><td>FiremodeHasBee-nActive</td></tr>
</table>
</div>

<span id="page-731"></span>

**Tableau 83: Description du mot d’avertissement -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot d’avertissement</strong></th><th><strong>Mot d’avertissement 2</strong></th><th><strong>Warning word 3</strong></th></tr>
<tr><td></td><td></td><td></td><td>Paramètre 16-92 Mot avertis.</td><td>Paramètre 16-93 Mot d’avertissement 2</td><td>Paramètre 16-98 Warning Word 3</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Surch.onduleur (W9)</td><td>Refoulement haut</td><td>FiremodeLimits ac-tives</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Soustension CC (W8)</td><td>Sous-charge mot. multiples</td><td>FiremodeServiceRe-quest en raison de li-mites</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Surtension CC (W7)</td><td>Surcharge moteur multiples</td><td>FiremodeNotRedy-ToOperate</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Tens.CCbus bas (W6)</td><td>Verrouill.comp</td><td>CBM réservé</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Tens.DC Bus Hte (W5)</td><td>Frein mécanique coulissant</td><td>CBM réservé</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Perte phase secteur (W4)</td><td>Avertissement de l’option de sécurité</td><td>CBM réservé</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>Pas de moteur (W3)</td><td>Freinage CC auto</td><td>CBM réservé</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Déf.zéro signal (W2)</td><td></td><td>CBM réservé</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>10 V bas (W1)</td><td>Avert. KTY</td><td>CBM réservé</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Frein surcharge (W26)</td><td>Avert. ventilateurs</td><td>Load low S2</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Résis. freinage (W25)</td><td>Avert. ECB</td><td>Load low</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Frein IGBT (W27)</td><td>Frein levage act (W22)</td><td>Sensor 4 S2</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Limite Vit. (W49)</td><td>Réservé</td><td>Sensor 4</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Défaut com.bus (W34)</td><td>Réservé</td><td>Sensor 3 S2</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Alim. 24 V bas (W47)</td><td>Réservé</td><td>Sensor 3</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Panne secteur (W36)</td><td>Réservé</td><td>Sensor 2 S2</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Limite courant (W59)</td><td>Limite de puissance moteur</td><td>Sensor 2</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Temp. basse (W66)</td><td>Power Limit Genera-tor</td><td>Sensor 1 S2</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Limite tension (W64)</td><td>Réservé</td><td>Sensor 1</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Encoder loss (W90)</td><td>Réservé</td><td>Load S2</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Lim.fréq. sortie (W62)</td><td>FCEM trop élevée</td><td>Charge</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Arrêt sécurité (W68)</td><td>PTC thermistor (W74)</td><td>Stator S2</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Mot d’état élargi</td><td>–</td><td>Stator</td></tr>
</table>
</div>

![](../_img/p0731-03.png){width=720px}

<span id="page-732"></span>

**Tableau 84: Description du mot d’état élargi**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot état élargi</strong></th><th><strong>Mot état élargi 2</strong></th><th><strong>Mot d’état élargi 3</strong></th></tr>
<tr><td></td><td></td><td></td><td>Paramètre 16-94 Mot état élargi</td><td>Paramètre 16-95 Mot état élargi 2</td><td>Paramètre 16-99 Ext. Status Word 3</td></tr>
<tr><td colspan="6"><strong>Mot d’état élargi</strong></td></tr>
<tr><td>0</td><td>00000001</td><td>1</td><td>Marche rampe</td><td>Inactif</td><td>Arrêt haute pression</td></tr>
<tr><td>1</td><td>00000002</td><td>2</td><td>AMA active</td><td>Hand/auto</td><td>Arrêt basse pression</td></tr>
<tr><td>2</td><td>00000004</td><td>4</td><td>Démarrage SH/SAH start_possible est actif, lorsque les sé-lections DI [12] OU [13] sont actives et que la direction de-mandée correspond au signe de réfé-rence</td><td>PROFIBUS OFF1 actif</td><td>Dégivrage</td></tr>
<tr><td>3</td><td>00000008</td><td>8</td><td>Ralentis.<br>ordre de ralentisse-ment actif, p. ex. via CTW bit 11 ou DI</td><td>PROFIBUS OFF2 actif</td><td>Pré/post-lubrifica-tion</td></tr>
<tr><td>4</td><td>00000010</td><td>16</td><td>Rattrapage<br>ordre de rattrapage actif, p. ex. via CTW bit 12 ou DI</td><td>PROFIBUS OFF3 actif</td><td>Alertes définies par l’utilisateur</td></tr>
<tr><td>5</td><td>00000020</td><td>32</td><td>Sign.retour ht retour &gt; paramètre 4-57 Avertis.retour haut</td><td>Relais 123 actif</td><td>–</td></tr>
<tr><td>6</td><td>00000040</td><td>64</td><td>Retour<br>retour bas &lt; paramètre 4-56 Avertis.retour bas</td><td>Démarrage empê-ché</td><td>–</td></tr>
<tr><td>7</td><td>00000080</td><td>128</td><td>Courant de sortie haut<br>courant &gt; paramètre 4-51 Avertis. courant haut</td><td>Comm.prete</td><td>–</td></tr>
<tr><td>8</td><td>00000100</td><td>256</td><td>Courant de sortie bas<br>courant &lt; paramètre 4-50 Avertis. courant bas</td><td>Variateur prêt</td><td>–</td></tr>
<tr><td>9</td><td>00000200</td><td>512</td><td>Fréq. sortie haute vitesse &gt;paramètre 4-53 Avertis. vitesse haute</td><td>Arrêt rapide</td><td>–</td></tr>
</table>
</div>

<span id="page-733"></span>

**Tableau 84: Description du mot d’état élargi -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot état élargi</strong></th><th><strong>Mot état élargi 2</strong></th><th><strong>Mot d’état élargi 3</strong></th></tr>
<tr><td></td><td></td><td></td><td>Paramètre 16-94 Mot état élargi</td><td>Paramètre 16-95 Mot état élargi 2</td><td>Paramètre 16-99 Ext. Status Word 3</td></tr>
<tr><td>10</td><td>00000400</td><td>1024</td><td>Fréq. sortie basse vitesse &lt; paramètre 4-52 Avertis. vitesse basse</td><td>Freinage CC</td><td>–</td></tr>
<tr><td>11</td><td>00000800</td><td>2048</td><td>Contrôle de freinage correct<br>Contrôle de freinage incorrect</td><td>Arrêt</td><td>–</td></tr>
<tr><td>12</td><td>00001000</td><td>4096</td><td>Freinage max. BrakePower &gt; paramètre 2-12 P. kW Frein Res.</td><td>En attente</td><td>–</td></tr>
<tr><td>13</td><td>00002000</td><td>8192</td><td>Freinage</td><td>Demande gel sortie</td><td>–</td></tr>
<tr><td>14</td><td>00004000</td><td>16384</td><td>Hors plage de vi-tesse</td><td>Gel sortie</td><td>–</td></tr>
<tr><td>15</td><td>00008000</td><td>32768</td><td>OVC active</td><td>Demande de jog-ging</td><td>–</td></tr>
<tr><td>16</td><td>00010000</td><td>65536</td><td>Frein CA</td><td>Jogging</td><td>–</td></tr>
<tr><td>17</td><td>00020000</td><td>131072</td><td>Serrure à horloge avec mot de passe nombre d’essais de mot de passe auto-risé dépassé – ser-rure à horloge active</td><td>Démarr. demandé</td><td>–</td></tr>
<tr><td>18</td><td>00040000</td><td>262144</td><td>Protection par mot de passe<br>0-61 = ALL_NO_ACCESS OR BUS_NO_ACCESS OR<br>BUS_READONLY</td><td>Démarrage</td><td>–</td></tr>
<tr><td>19</td><td>00080000</td><td>524288</td><td>Référence haute référence &gt; paramètre 4-55 Avertis. référence haute</td><td>Démarrage appliqué</td><td>–</td></tr>
<tr><td>20</td><td>00100000</td><td>1048576</td><td>Référence basse Référence &lt; paramètre 4-54 Avertis. référence basse</td><td>Retard démar.</td><td>–</td></tr>
</table>
</div>

<span id="page-734"></span>

**Tableau 84: Description du mot d’état élargi -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Hex</strong></th><th><strong>Déc</strong></th><th><strong>Mot état élargi</strong></th><th><strong>Mot état élargi 2</strong></th><th><strong>Mot d’état élargi 3</strong></th></tr>
<tr><td></td><td></td><td></td><td>Paramètre 16-94 Mot état élargi</td><td>Paramètre 16-95 Mot état élargi 2</td><td>Paramètre 16-99 Ext. Status Word 3</td></tr>
<tr><td>21</td><td>00200000</td><td>2097152</td><td>Référence locale Emplacement de la référence = A DIS-TANCE -&gt; Auto on actionnée et active</td><td>Veille</td><td>–</td></tr>
<tr><td>22</td><td>00400000</td><td>4194304</td><td>Mode protection</td><td>Augm. veille</td><td>–</td></tr>
<tr><td>23</td><td>00800000</td><td>8388608</td><td>Inutilisé</td><td>Fonction./remplis-sage des tuyaux</td><td>–</td></tr>
<tr><td>24</td><td>01000000</td><td>16777216</td><td>Inutilisé</td><td>Bipasse variateur</td><td>–</td></tr>
<tr><td>25</td><td>02000000</td><td>33554432</td><td>Inutilisé</td><td>Mode incendie</td><td>–</td></tr>
<tr><td>26</td><td>04000000</td><td>67108864</td><td>Inutilisé</td><td>Verrouillage étendu</td><td>–</td></tr>
<tr><td>27</td><td>08000000</td><td>134217728</td><td>Inutilisé</td><td>Hors lim.incendi</td><td>–</td></tr>
<tr><td>28</td><td>10000000</td><td>268435456</td><td>Inutilisé</td><td>Démarr. volée actif</td><td>–</td></tr>
<tr><td>29</td><td>20000000</td><td>536870912</td><td>Inutilisé</td><td>–</td><td>–</td></tr>
<tr><td>30</td><td>40000000</td><td>1073741824</td><td>Inutilisé</td><td>–</td><td>–</td></tr>
<tr><td>31</td><td>80000000</td><td>2147483648</td><td>Mode protection</td><td>Pas de fonction</td><td>–</td></tr>
</table>
</div>

Les mots d’alarme, d’avertissement et d’état élargi peuvent être consultés à des fins diagnostiques par l’intermédiaire du bus série ou du bus de terrain optionnel. Voir également le paramètre 16-94 Mot état élargi.
