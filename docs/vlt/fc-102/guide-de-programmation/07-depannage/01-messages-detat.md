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

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sél**<br>_24-09 Trait.al_<br>**alarmes crit**|**des alarmes e**<br>**ectionné dan**<br>_arm.mode inc_<br>**iques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|1|10 V bas|X|–|–|Paramètre<br>14-90.0<br>Niveau<br>panne|Ignoré|Ignoré|Avertisse-<br>ment|–|
|2|Défaut zéro<br>signal|X|(X)|–|Paramètre<br>6-01<br>Fonction/<br>Tempo60,<br>paramètre<br>6-02<br>Fonction/<br>tempo60<br>mode<br>incendie|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|3|Aucun mo-<br>teur conn.|X|(X)|–|Paramètre<br>1-80<br>Fonction à<br>l’arrêt|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|4|Perte phase<br>s.|X|(X)|X|Paramètre<br>14-12<br>Fonct.sur<br>désiqui.rése<br>au|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|X|
|5|Tens.DC Bus<br>Hte|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|6|Tens.CCbus<br>bas|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|7|Surtension<br>CC|X|X|–|–|Arrêt+RAZ|Arrêt|Avertisse-<br>ment/arrêt|–|
|8|Soustension<br>CC|X|X|–|–|Arrêt+RAZ|Arrêt|Avertisse-<br>ment/arrêt|–|

<span id="page-714"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait.a_<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_larm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|9|Surch.ondule<br>ur|–|X|–|Il est égale-<br>ment pos-<br>sible de<br>régler le<br>paramètre<br>14-61<br>Fonct. en<br>surcharge<br>onduleur<br>sur[0] Dé-<br>classer|Ignoré|Ignoré|Avertisse-<br>ment/arrêt|X|
|||X|–|–|Il est égale-<br>ment pos-<br>sible de<br>régler le<br>paramètre<br>14-90<br>Niveau<br>pannesur<br>[0] Inactif|||||
|10|Surch.ETR<br>mot.|X|X|–|Paramètre<br>1-90<br>Protect.<br>thermique<br>mot.|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|11|Surt. therm.<br>mot|X|X|–|Paramètre<br>1-90<br>Protect.<br>thermique<br>mot.|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|12|Limite couple|X|–|–|Paramètre<br>14-90.6<br>Niveau<br>panneet<br>paramètre<br>14-25<br>Délais Al./<br>C.limit ?|Ignoré|Ignoré|Avertisse-<br>ment/arrêt|–|
|13|Surcourant|–|–|X|_–_|Arrêt+RAZ|Arrêt|Alarme verr.|–|

<span id="page-715"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sél**<br>_24-09 Trait.al_<br>**alarmes crit**|**des alarmes e**<br>**ectionné dan**<br>_arm.mode inc_<br>**iques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|14|Défaut de<br>terre|–|X|–|Paramètre<br>14-90.4<br>Niveau<br>panne|Arrêt+RAZ|Arrêt|Arrêt|–|
|15|HW incomp.|–|X|X|–|Ignoré|Ignoré|Alarme/<br>Alarme verr.|–|
|16|Court-circuit|–|–|X|Paramètre<br>14-90.8<br>Niveau<br>panne<br>Alarme verr.<br>par défaut|Arrêt+RAZ|Arrêt|Alarme verr.|–|
|17|Dép.tps.mot<br>ctrl|(X)|(X)|–|Paramètre<br>8-04<br>Contrôle<br>Fonct.dépa<br>s.tps,[0]<br>Inactifpar<br>défaut|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|18|Échec au dé-<br>mar.|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|20|Err. entrée t°|–|X|–|–|||||
|21|Erreur par.|–|–|X|–|||||
|23|Ventil. int.|X|(X)|–|Paramètre<br>14-53<br>Surveillanc<br>e<br>ventilateur|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|24|Ventil. ext.|X|(X)|–|Paramètre<br>14-53<br>Surveillanc<br>e<br>ventilateur|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|25|Résis. frei-<br>nage|X|(X)|(X)|–|Ignoré|Ignoré||–|
|26|Frein sur-<br>charge|(X)|(X)|–|Paramètre<br>2-13 Frein<br>Res Therm,<br>[0] Inactif<br>par défaut|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|

<span id="page-716"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait.a_<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_larm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|27|Frein IGBT|X|X|–|–|Ignoré|Ignoré|Avertisse-<br>ment/arrêt|–|
|28|Test frein|(X)|(X)|(X)|Paramètre<br>2-15<br>Contrôle<br>freinage|Ignoré|Ignoré|(Avertissem<br>ent/alarme<br>verrouillée)|–|
|29|Power mo-<br>dule temp|–|–|X|Paramètre<br>14-90.9<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|X|
|30|Phase U abs.|–|–|–|Il est égale-<br>ment pos-<br>sible de<br>régler le<br>paramètre<br>4-58 Surv.<br>phase mot.<br>sur[0]<br>Désactivé.|Ignoré|Ignoré|Alarme verr.|–|
|||–|–|X|Paramètre<br>14-90.16<br>Niveau<br>panne|||||
|31|Phase V abs.|–|–|–|Il est égale-<br>ment pos-<br>sible de<br>régler le<br>paramètre<br>4-58 Surv.<br>phase mot.<br>sur[0]<br>Désactivé.|Ignoré|Ignoré|Alarme verr.|–|
|||–|–|X|Paramètre<br>14-90.16<br>Niveau<br>panne|||||

<span id="page-717"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait.a_<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_larm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|32|Phase W abs.|–|–|–|Il est égale-<br>ment pos-<br>sible de<br>régler le<br>paramètre<br>4-58 Surv.<br>phase mot.<br>sur[0]<br>Désactivé.|Ignoré|Ignoré|Alarme verr.|–|
|||–|–|X|Paramètre<br>14-90.16<br>Niveau<br>panne|||||
|33|Erreur charge|–|–|X|–|Ignoré|Ignoré|Alarme verr.|X|
|34|Défaut<br>com.bus|X|–|–|Paramètre<br>14-90.27<br>Niveau<br>panne|Ignoré|Ignoré|Avertisse-<br>ment/arrêt|–|
|35|Erreur option|â€“|X|–|â€“|Ignoré|Ignoré|Avertisse-<br>ment|–|
|36|Panne sec-<br>teur|(X)|(X)|–|Paramètre<br>14-10<br>Panne<br>secteur, [0]<br>Inactif par<br>défaut|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|38|Erreur in-<br>terne|–|–|X|–|Ignoré|Ignoré|Alarme/<br>Alarme verr.|X|
|39|Capteur ra-<br>diat|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|X|
|40|Surcharge<br>T27|(X)|–|–|Paramètre<br>5-00<br>Mode E/S<br>digitalet<br>paramètre<br>5-01 Mode<br>born.27|Ignoré|Ignoré|(Avertisse-<br>ment)|–|

<span id="page-718"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|41|Surcharge<br>T29|(X)|–|–|Paramètre<br>5-00 Mode<br>E/S digital,<br>paramètre<br>5-02 Mode<br>born.29|Ignoré|Ignoré|(Avertisse-<br>ment)|–|
|42|Surcharge<br>X30/6-7|(X)|–|–|–|||||
|43|Alim. externe<br>(opt°)|X|–|–|–|||||
|45|Défaut terre<br>2|–|X<sup>(1)(1)</sup>|–|Paramètre<br>14-90.5<br>Niveau<br>panne|Ignoré|Ignoré|Arrêt|–|
|46|Alim. carte<br>puis.|–|–|X|–|Ignoré|Ignoré|Alarme/<br>Alarme verr.|–|
|47|Alim. 24 V<br>basse|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|–|
|48|Alim 1,2 V<br>bas|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|–|
|49|Limite Vit.|X|(X)|–|Paramètre<br>1-86 Arrêt<br>vit. basse<br>[tr/min]|Ignoré|Ignoré|Avertisse-<br>ment/(ar-<br>rêt)|–|
|50|Étalonnage<br>AMA|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|51|AMA Vérif. U<br>et Inom.|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|52|AMA Inombas|–|X|–|–|||||
|53|AMA gros<br>moteur|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|54|AMA-petit<br>mot|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|55|AMA hors<br>gam.|–|X|–|–|Ignoré|Ignoré|Arrêt|–|

<span id="page-719"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|56|Interrup.<br>AMA|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|57|AMA<br>dépas.tps|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|58|AMA déf. Int.|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|59|Limite cou-<br>rant|X|–|–|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Avertisse-<br>ment|–|
|60|Verrouillage<br>ext.|–|X|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|61|Err. traînée|(X)|(X)|–||||||
|62|Lim.fréq. sor-<br>tie|X|X|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|63|Frein méca.<br>bas|–|X|–||||||
|64|Limite ten-<br>sion|X|–|–|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Avertisse-<br>ment|–|
|65|Ctrl T° carte|–|–|X|Paramètre<br>14-90.11<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|X|
|66|Temp. basse|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|67|Modif. option|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|68|Arrêt sécurité|(X)|X<sup>(1)</sup>|–|Paramètre<br>5-19 Arrêt<br>de sécurité<br>borne 37|Arrêt|Arrêt|Arrêt|–|
|69|T° carte puis.|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|X|
|70|ConfigFCpro-<br>hibé|–|–|X|–|Ignoré|Ignoré|Alarme verr.|–|

![](../_img/p0719-03.png){width=720px}

<span id="page-720"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|71|Arrêt de sécu<br>PTC 1|(X)|X<sup>(1)</sup>|–|–|Ignoré|Ignoré|Avertisse-<br>ment/arrêt|–|
|72|Panne dan-<br>ger|–|–|X<sup>(1)</sup>|–|Ignoré|Ignoré|Alarme verr.|–|
|73|Arrêt redém.<br>auto|(X)|(X)|–|Paramètre<br>5-19 Arrêt<br>de sécurité<br>borne 37|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|76|Config alim.|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|77|M puiss. ré-<br>duit|X|–|–|Paramètre<br>14-59<br>Nombre<br>effectif<br>d’onduleurs|||||
|79|ConfigPSpro-<br>hib|–|–|X|–|Ignoré|Ignoré|Alarme/<br>Alarme verr.|–|
|80|Init. variateur|–|X|–|–|Ignoré|Ignoré|Arrêt|–|
|81|CSIV cor-<br>rompu|–|X|–|–|||||
|82|Err.par. CSIV|–|X|–|–|||||
|88|Option de-<br>tection|–|–|X|–|||||
|90|Surv. codeur|X|X|–||||||
|91|Erreur<br>déf.AI54|â€“|X|–||Ignoré|Ignoré|Alarme verr.|–|
|92|Abs. de débit|(X)|(X)|–|Paramètre<br>22-23<br>Fonct. abs<br>débit|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|93|Pompe à sec|(X)|(X)|–|Paramètre<br>22-26<br>Fonct.<br>pompe à<br>sec|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|

<span id="page-721"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|94|Fin de<br>courbe|(X)|(X)|–|_Paramètre_<br>_22-50 Fonc-_<br>_tion fin_<br>_courbe_|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|â€“|
|95|Courroie cas-<br>sée|(X)|(X)|–|Paramètre<br>22-60<br>Fonct.<br>courroi.<br>cassée|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|96|Démar. re-<br>tardé|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|97|Arrêt retardé|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|98|Déf. horloge|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|99|Rotor ver-<br>rouill|–|(X)|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme/<br>Alarme verr.|–|
|103|Num. axe illé-<br>gal|–|X|–|–|||||
|104|Ventil. in-<br>terne|X|X|–|Paramètre<br>14-53<br>Surveillanc<br>e<br>ventilateur|Ignoré|Ignoré|(Avertisse-<br>ment/Arrêt)|–|
|105|Err.non réinit.|||||||||
|106|Orig. inexé-<br>cutée|||||||||
|108|Erreur posi-<br>tion|||||||||
|109|Index introu-<br>vable|||||||||
|110|Cmd. incon-<br>nue|||||||||
|111|Fin course<br>SW|||||||||

<span id="page-722"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait.a_<br>**alarmes cri**<br>|**des alarmes e**<br>**lectionné dan**<br>_larm.mode inc_<br>**tiques provoq**<br>|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**<br>|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|112|Param. in-<br>connu|||||||||
|113|FC non activé|||||||||
|114|Trop de<br>boucles|||||||||
|115|Échec enr.<br>par.|||||||||
|116|Mémoire pa-<br>ram.|||||||||
|117|Mémoire<br>progr.|||||||||
|118|Reset par<br>CPU|||||||||
|119|Abandon uti-<br>lis.|||||||||
|122|Mot. rotat.<br>unexp.|–|X|–|–|||||
|124|User alert|X|(X)|(X)||||||
|125|Fin course<br>HW|||||||||
|129|I2C comm.<br>failure|X|–|–||||||
|144|Inrush supply|||||||||
|145|Ext. SCR di-<br>sable|–|X|–||||||
|146|Mains vol-<br>tage|X|X|–||||||
|147|Mains fre-<br>quency|X|X|–||||||
|148|System temp|X|X|–||||||
|149|Trop d’interr.|||||||||
|150|Pas de 24V<br>ext.|||||||||
|151|GOSUB > li-<br>mite|||||||||

![](../_img/p0722-03.png){width=701px}

<span id="page-723"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait.a_<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_larm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|152|Trop de ’re-<br>turn’|||||||||
|154|Surcharge<br>s.dig.|||||||||
|155|Échec liaison|||||||||
|161|Feedback not<br>ready|X|–|–||||||
|162|Erreur mé-<br>moire|||||||||
|163|ATEX ETR<br>cur.lim.warni<br>ng|X|–|–||||||
|164|ATEX ETR<br>cur.lim.alarm|–|X|–||||||
|165|ATEX ETR<br>freq.lim.warn<br>ing|X|–|–||||||
|166|ATEX ETR<br>freq.lim.alar<br>m|–|X|–||||||
|170|Taille tab.<br>(DIM)|||||||||
|171|Tab. trop pe-<br>tit|||||||||
|179|Dépas.<br>Waitndx|||||||||
|184|ONTIME > li-<br>mite|||||||||
|187|Mémoire in-<br>suff.|||||||||
|190|Mémoire<br>verr.|||||||||
|191|Tab.cameillé<br>gal|||||||||
|192|Erreur codeur|||||||||
|199|Err. int. MCO|||||||||

![](../_img/p0723-03.png){width=720px}

<span id="page-724"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|200|Mode incen-<br>die|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|201|M incend. a<br>été actif|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|202|Hors<br>lim.incendi|X|–|X|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|203|Moteur man-<br>qnt|X|–|–|–|Ignoré|Ignoré|Avertisse-<br>ment|–|
|204|Rotor ver-<br>rouill|X|–|–||Ignoré|Ignoré|Avertisse-<br>ment|–|
|219|Pump inter-<br>lock|X|–|–||||||
|220|Arrêt sur-<br>charge|–|X|–|–|||||
|221|Verrouill by-<br>pass|–|X|–||||||
|222|Échec ouvert.<br>M2|–|–|X||||||
|223|Échec ferm.<br>M2|–|–|X||||||
|224|Échec ouvert.<br>M3|–|–|X||||||
|225|Surch.X59/3-<br>6|X|–|–||||||
|226|Échec fermé<br>M3|–|–|X||||||
|227|Err.comm.by<br>pas|||||||||
|228|Tens° bas<br>APU|X|–|–||||||
|229|Déconnex.<br>mot.|X|–|–||||||
|230|Échec lecture|–|X|–||||||
|231|Fin lecture|–|X|–||||||
|232|Lecture en<br>cours|–|X|–||||||

![](../_img/p0724-03.png){width=701px}

<span id="page-725"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|239|SAS file inva-<br>lid|–|X|–||||||
|240|Échec écri-<br>ture|–|X|–||||||
|241|Fin écriture|–|X|–||||||
|242|Écriture en<br>cours|–|X|–||||||
|243|Frein IGBT|(X)|(X)|(X)|Paramètre<br>2-13 Frein<br>Res Therm,<br>[0] Inactif<br>par défaut|Ignoré|Ignoré|Avertisse-<br>ment/arrêt|–|
|244|Temp. radia-<br>teur|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|X|
|245|Capteur ra-<br>diatr|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|X|
|246|Alim. carte<br>puis.|–|–|X|–|Ignoré|Ignoré|Alarme/<br>Alarme verr.|–|
|247|T° carte puis.|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignoré|Ignoré|Alarme verr.|X|
|248|ConfigPSpro-<br>hib|–|–|X|–|Ignoré|Ignoré|Alarme/<br>Alarme verr.|–|
|249|T° basse<br>redres|X|–|–||||||
|250|Nouvelle<br>pièce|–|–|X|–|Ignoré|Ignoré|Alarme verr.|–|
|251|Nouv. code<br>type|–|–|X|–|Ignoré|Ignoré|Alarme/<br>Alarme verr.|–|
|252|Surcharge<br>X49/7|||||||||
|253|Surcharge<br>X49/9|||||||||

![](../_img/p0725-03.png){width=720px}

<span id="page-726"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|254|Surcharge<br>X49/11|||||||||
|280|Fire m service<br>warning|X|–|–|–|||||
|281|FM OPR<br>unexpected|X|–|–|–|||||
|290|Connection<br>to one mas-<br>ter is lost|X|–|–||||||
|300|Déf. cont.<br>sect.|–|–|X|Paramètre<br>14-90<br>Niveau<br>panne|Ignorer|Ignorer|Alarme verr.||
|301|Déf.cont<br>faib.ch|||||||||
|421|FPC temp|–|X|–||||||
|423|FPC updating|–|X|–||||||
|424|FPC update<br>success|–|X|–||||||
|425|FPC update<br>failure|–|–|X||||||
|426|FPC config|–|–|X||||||
|427|FPC supply|–|X|–||||||
|432|Inrush mode<br>error|–|X|–||||||
|500<sup>(2), (3)</sup>|Stator S2|(X)|(X)||Paramètre<br>45-00.0<br>Function|Ignoré|Ignoré|Ignoré||
|501|Load high S2|(X)|(X)||Paramètre<br>45-00.1<br>Function|Ignoré|Ignoré|Ignoré||
|502|Sensor 1 high<br>S2|(X)|(X)||Paramètre<br>45-00.2<br>Function|Ignoré|Ignoré|Ignoré||
|503|Sensor 2 high<br>S2|(X)|(X)||Paramètre<br>45-00.3<br>Function|Ignoré|Ignoré|Ignoré||

![](../_img/p0726-03.png){width=701px}

<span id="page-727"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait._<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_alarm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|504|Sensor 3 high<br>S2|(X)|(X)||Paramètre<br>45-00.4<br>Function|Ignoré|Ignoré|Ignoré||
|505|Sensor 4 high<br>S2|(X)|(X)||Paramètre<br>45-00.5<br>Function|Ignoré|Ignoré|Ignoré||
|506|Load low S2|(X)|(X)||Paramètre<br>45-00.1<br>Function|Ignoré|Ignoré|Ignoré||
|510|Stator|(X)|(X)||Paramètre<br>45-00.0<br>Function|Ignoré|Ignoré|Ignoré||
|511|Charge|(X)|(X)||Paramètre<br>45-00.1<br>Function|Ignoré|Ignoré|Ignoré||
|512|Sensor 1 high<br>S1|(X)|(X)||Paramètre<br>45-00.2<br>Function|Ignoré|Ignoré|Ignoré||
|513|Sensor 2 high<br>S1|(X)|(X)||Paramètre<br>45-00.3<br>Function|Ignoré|Ignoré|Ignoré||
|514|Sensor 3 high<br>S1|(X)|(X)||Paramètre<br>45-00.4<br>Function|Ignoré|Ignoré|Ignoré||
|515|Sensor 4 high<br>S1|(X)|(X)||Paramètre<br>45-00.5<br>Function|Ignoré|Ignoré|Ignoré||
|516|Load low S1|(X)|(X)||Paramètre<br>45-00.1<br>Function|Ignoré|Ignoré|Ignoré||
|520|Stator thld at<br>max/min|(X)||||||||
|521|Load thld at<br>max/min|(X)||||||||

<span id="page-728"></span>

|**Numéro**|**Description**|**Avertisse-**<br>**ment**|**Alarme/**<br>**arrêt**|**Alarme/**<br>**ver-**<br>**rouillée**|**Référence**<br>**du para-**<br>**mètre**|**Traitement**<br>**incendie sé**<br>_24-09 Trait.a_<br>**alarmes cri**|**des alarmes e**<br>**lectionné dan**<br>_larm.mode inc_<br>**tiques provoq**|**n mode**<br>**s le**_paramètre_<br>_endie_**. Les**<br>**uent un arrêt**|**Alarmes**<br>**affectant**<br>**la garantie**<br>**en mode**<br>**incendie**|
|---|---|---|---|---|---|---|---|---|---|
|||||||**[0] Arrêt**<br>**+RAZ**|**[1] Arrêt**|**[2] Test**||
|522|Le calcul du<br>seuil du cap-<br>teur 1 dé-<br>passe la va-<br>leur maxi-<br>male|(X)||||||||
|523|Le calcul du<br>seuil du cap-<br>teur 2 dé-<br>passe la va-<br>leur maxi-<br>male|(X)||||||||
|524|Le calcul du<br>seuil du cap-<br>teur 3 dé-<br>passe la va-<br>leur maxi-<br>male|(X)||||||||
|525|Le calcul du<br>seuil du cap-<br>teur 4 dé-<br>passe la va-<br>leur maxi-<br>male|(X)||||||||
|600|Thread ti-<br>ming|||||||||

_1) Ne peut pas être réinitialisé automatiquement via le_ paramètre 14-20 Mode reset _._

_2) Tous les avertissements et alarmes 500 à 525 nécessitent une licence CBM._

_3) Tous les avertissements et alarmes CBM peuvent être réglés sur avertissement et alarme/arrêt, l’avertissement étant défini par défaut si la licence CBM est installée et la surveillance activée._

Un arrêt (trip) est l’action qui suit une alarme. L’arrêt met le moteur en roue libre et est réinitialisé en appuyant sur [ _Reset_ ] ou via une entrée digitale ( _groupe de paramètres 5-1* Entrées digitales_ ). L’événement à l’origine d’une alarme ne peut pas endommager le variateur ni provoquer de conditions dangereuses.

Une alarme verrouillée est une action qui se produit en cas d’alarme pouvant endommager le variateur ou les éléments raccordés. Une situation d’alarme verrouillée ne peut être réinitialisée que par un cycle de puissance.

<span id="page-729"></span>

## 7.1.3 Voyant

**Tableau 81: Voyant**

|Avertissement|Jaune|
|---|---|
|Alarme|Rouge clignotant|
|Alarme verrouillée|Jaune et rouge|

## 7.1.4 Mot d’alarme, mot d’avertissement et mot d’état élargi

**Tableau 82: Description du mot d’alarme**

|**Bit**|**Hex**|**Déc**|**Mot d’alarme**|**Mot d’alarme 2**|**Mot d’alarme 3**|
|---|---|---|---|---|---|
||||Paramètre 16-90<br>Mot d’alarme|Paramètre 16-91<br>Mot d’alarme 2|Paramètre 16-97<br>Mot d’alarme 3|
|0|00000001|1|Test frein (A28)|Arrêt pour interven-<br>tion, lecture/écriture|Err. entrée t°|
|1|00000002|2|Temp. carte puiss.<br>(A69)|Arrêt pour interven-<br>tion, (réservé)|Défaut Memory Mo-<br>dule|
|2|00000004|4|Défaut terre (A14)|Arrêt pour inter-<br>vention, code type/<br>pièce de rechange|Erreur ventilateur in-<br>terne|
|3|00000008|8|Ctrl T° carte (A65)|Arrêt pour interven-<br>tion, (réservé)|Défaut sync.|
|4|00000010|16|Dép.tps.mot ctrl<br>(A17)|Arrêt pour interven-<br>tion, (réservé)|Défaut OPM|
|5|00000020|32|Surcourant (A13)|Réservé|–|
|6|00000040|64|Limite couple (A12)|Réservé|Convertisseur Profi-<br>bus non valide|
|7|00000080|128|Surt.therm.mot.<br>(A11)|Réservé|–|
|8|00000100|256|Surch.ETR mot. (A10)|Réservé|–|
|9|00000200|512|Surch.onduleur (A9)|Refoulement haut|–|
|10|00000400|1024|Soustension CC (A8)|Échec au démar.|–|
|11|00000800|2048|Surtension CC (A7)|Limite Vit.|–|
|12|00001000|4096|Court-circuit (A16)|Verrouillage ext.|–|
|13|00002000|8192|Erreur charge (A33)|Combi. d’options<br>illégale|–|
|14|00004000|16384|Perte phase s. (A4)|Aucune option de<br>sécurité|–|
|15|00008000|32768|AMA pas OK|Réservé|–|
|16|00010000|65536|Déf.zéro signal (A2)|Réservé|–|
|17|00020000|131072|Erreur interne (A38)|Erreur KTY|–|
|18|00040000|262144|Frein surcharge<br>(A26)|Erreur ventilateurs|–|
|19|00080000|524288|Phase U abs. (A30)|Erreur ECB|–|

<span id="page-730"></span>

**Tableau 82: Description du mot d’alarme -** (suite)

|**Bit**|**Hex**|**Déc**|**Mot d’alarme**|**Mot d’alarme 2**|**Mot d’alarme 3**|
|---|---|---|---|---|---|
||||Paramètre 16-90<br>Mot d’alarme|Paramètre 16-91<br>Mot d’alarme 2|Paramètre 16-97<br>Mot d’alarme 3|
|20|00100000|1048576|Phase V abs. (A31)|Hoist mechanical<br>brake (A22)|–|
|21|00200000|2097152|Phase W abs. (A32)|Réservé|–|
|22|00400000|4194304|Défaut com.bus<br>(A34)|Réservé|–|
|23|00800000|8388608|Alim. 24 V bas (A47)|Réservé|–|
|24|01000000|16777216|Panne secteur (A36)|Réservé|–|
|25|02000000|33554432|Alim. 1,8 V bas (A48)|Limite courant (A59)|Mode incendie|
|26|04000000|67108864|Résis. freinage (A25)|Motor rotating<br>unexpectedly (A122)|Sensor 4|
|27|08000000|134217728|Frein IGBT (A27)|Réservé|Sensor 3|
|28|10000000|268435456|Modif. option (A67)|Réservé|Sensor 2|
|29|20000000|536870912|Init. variateur (A80)|Encoder loss (A90)|Sensor 1|
|30|40000000|1073741824|Arrêt sécurité (A68)|PTC thermistor (A74)|Charge|
|31|80000000|2147483648|Frein méca. bas<br>(A63)|Panne danger (A72)|Stator|

**Tableau 83: Description du mot d’avertissement**

|**Bit**|**Hex**|**Déc**|**Mot**<br>**d’avertissement**|**Mot**<br>**d’avertissement 2**|**Warning word 3**|
|---|---|---|---|---|---|
||||Paramètre 16-92<br>Mot avertis.|Paramètre 16-93<br>Mot d’avertissement<br>2|Paramètre 16-98<br>Warning Word 3|
|0|00000001|1|Test frein (W28)|Démar. retardé|Err. entrée t°|
|1|00000002|2|Temp. carte puiss.<br>(A69)|Arrêt retardé|–|
|2|00000004|4|Défaut terre (W14)|Réservé|Avertissement venti-<br>lateur interne|
|3|00000008|8|T° carte cmde (W65)|Réservé|–|
|4|00000010|16|Dép.tps.mot ctrl<br>(W17)|–|–|
|5|00000020|32|Surcourant (W13)|Réservé|Test fonction MOC|
|6|00000040|64|Limite couple (W12)|Réservé|Avertissement<br>temps de convertis-<br>seur Profibus|
|7|00000080|128|Surt.therm.mot.<br>(W11)|Réservé|FiremodeActive|
|8|00000100|256|Surch.ETR mot.<br>(W10)|Réservé|FiremodeHasBee-<br>nActive|

<span id="page-731"></span>

**Tableau 83: Description du mot d’avertissement -** (suite)

|**Bit**|**Hex**|**Déc**|**Mot**<br>**d’avertissement**|**Mot**<br>**d’avertissement 2**|**Warning word 3**|
|---|---|---|---|---|---|
||||Paramètre 16-92<br>Mot avertis.|Paramètre 16-93<br>Mot d’avertissement<br>2|Paramètre 16-98<br>Warning Word 3|
|9|00000200|512|Surch.onduleur (W9)|Refoulement haut|FiremodeLimits ac-<br>tives|
|10|00000400|1024|Soustension CC (W8)|Sous-charge mot.<br>multiples|FiremodeServiceRe-<br>quest en raison de li-<br>mites|
|11|00000800|2048|Surtension CC (W7)|Surcharge moteur<br>multiples|FiremodeNotRedy-<br>ToOperate|
|12|00001000|4096|Tens.CCbus bas (W6)|Verrouill.comp|CBM réservé|
|13|00002000|8192|Tens.DC Bus Hte<br>(W5)|Frein mécanique<br>coulissant|CBM réservé|
|14|00004000|16384|Perte phase secteur<br>(W4)|Avertissement de<br>l’option de sécurité|CBM réservé|
|15|00008000|32768|Pas de moteur (W3)|Freinage CC auto|CBM réservé|
|16|00010000|65536|Déf.zéro signal (W2)||CBM réservé|
|17|00020000|131072|10 V bas (W1)|Avert. KTY|CBM réservé|
|18|00040000|262144|Frein surcharge<br>(W26)|Avert. ventilateurs|Load low S2|
|19|00080000|524288|Résis. freinage (W25)|Avert. ECB|Load low|
|20|00100000|1048576|Frein IGBT (W27)|Frein levage act<br>(W22)|Sensor 4 S2|
|21|00200000|2097152|Limite Vit. (W49)|Réservé|Sensor 4|
|22|00400000|4194304|Défaut com.bus<br>(W34)|Réservé|Sensor 3 S2|
|23|00800000|8388608|Alim. 24 V bas (W47)|Réservé|Sensor 3|
|24|01000000|16777216|Panne secteur (W36)|Réservé|Sensor 2 S2|
|25|02000000|33554432|Limite courant<br>(W59)|Limite de puissance<br>moteur|Sensor 2|
|26|04000000|67108864|Temp. basse (W66)|Power Limit Genera-<br>tor|Sensor 1 S2|
|27|08000000|134217728|Limite tension (W64)|Réservé|Sensor 1|
|28|10000000|268435456|Encoder loss (W90)|Réservé|Load S2|
|29|20000000|536870912|Lim.fréq. sortie<br>(W62)|FCEM trop élevée|Charge|
|30|40000000|1073741824|Arrêt sécurité (W68)|PTC thermistor<br>(W74)|Stator S2|
|31|80000000|2147483648|Mot d’état élargi|–|Stator|

![](../_img/p0731-03.png){width=720px}

<span id="page-732"></span>

**Tableau 84: Description du mot d’état élargi**

|**Bit**|**Hex**|**Déc**|**Mot état élargi**|**Mot état élargi 2**|**Mot d’état élargi 3**|
|---|---|---|---|---|---|
||||Paramètre 16-94<br>Mot état élargi|Paramètre 16-95<br>Mot état élargi 2|Paramètre 16-99<br>Ext. Status Word 3|
|**Mot d’état élargi**||||||
|0|00000001|1|Marche rampe|Inactif|Arrêt haute pression|
|1|00000002|2|AMA active|Hand/auto|Arrêt basse pression|
|2|00000004|4|Démarrage SH/SAH<br>start_possible est<br>actif, lorsque les sé-<br>lections DI [12] OU<br>[13] sont actives et<br>que la direction de-<br>mandée correspond<br>au signe de réfé-<br>rence|PROFIBUS OFF1 actif|Dégivrage|
|3|00000008|8|Ralentis.<br>ordre de ralentisse-<br>ment actif, p. ex. via<br>CTW bit 11 ou DI|PROFIBUS OFF2 actif|Pré/post-lubrifica-<br>tion|
|4|00000010|16|Rattrapage<br>ordre de rattrapage<br>actif, p. ex. via CTW<br>bit 12 ou DI|PROFIBUS OFF3 actif|Alertes définies par<br>l’utilisateur|
|5|00000020|32|Sign.retour ht<br>retour >paramètre<br>4-57 Avertis.retour<br>haut|Relais 123 actif|–|
|6|00000040|64|Retour<br>retour bas <<br>paramètre 4-56<br>Avertis.retour bas|Démarrage empê-<br>ché|–|
|7|00000080|128|Courant de sortie<br>haut<br>courant >paramètre<br>4-51 Avertis. courant<br>haut|Comm.prete|–|
|8|00000100|256|Courant de sortie<br>bas<br>courant <paramètre<br>4-50 Avertis. courant<br>bas|Variateur prêt|–|
|9|00000200|512|Fréq. sortie haute<br>vitesse >paramètre<br>4-53 Avertis. vitesse<br>haute|Arrêt rapide|–|

<span id="page-733"></span>

**Tableau 84: Description du mot d’état élargi -** (suite)

|**Bit**|**Hex**|**Déc**|**Mot état élargi**|**Mot état élargi 2**|**Mot d’état élargi 3**|
|---|---|---|---|---|---|
||||Paramètre 16-94<br>Mot état élargi|Paramètre 16-95<br>Mot état élargi 2|Paramètre 16-99<br>Ext. Status Word 3|
|10|00000400|1024|Fréq. sortie basse<br>vitesse <paramètre<br>4-52 Avertis. vitesse<br>basse|Freinage CC|–|
|11|00000800|2048|Contrôle de freinage<br>correct<br>Contrôle de freinage<br>incorrect|Arrêt|–|
|12|00001000|4096|Freinage max.<br>BrakePower ><br>paramètre 2-12 P.<br>kW Frein Res.|En attente|–|
|13|00002000|8192|Freinage|Demande gel sortie|–|
|14|00004000|16384|Hors plage de vi-<br>tesse|Gel sortie|–|
|15|00008000|32768|OVC active|Demande de jog-<br>ging|–|
|16|00010000|65536|Frein CA|Jogging|–|
|17|00020000|131072|Serrure à horloge<br>avec mot de passe<br>nombre d’essais de<br>mot de passe auto-<br>risé dépassé – ser-<br>rure à horloge active|Démarr. demandé|–|
|18|00040000|262144|Protection par mot<br>de passe<br>0-61 =<br>ALL_NO_ACCESS OR<br>BUS_NO_ACCESS<br>OR<br>BUS_READONLY|Démarrage|–|
|19|00080000|524288|Référence haute<br>référence ><br>paramètre 4-55<br>Avertis. référence<br>haute|Démarrage appliqué|–|
|20|00100000|1048576|Référence basse<br>Référence <<br>paramètre 4-54<br>Avertis. référence<br>basse|Retard démar.|–|

<span id="page-734"></span>

**Tableau 84: Description du mot d’état élargi -** (suite)

|**Bit**|**Hex**|**Déc**|**Mot état élargi**|**Mot état élargi 2**|**Mot d’état élargi 3**|
|---|---|---|---|---|---|
||||Paramètre 16-94<br>Mot état élargi|Paramètre 16-95<br>Mot état élargi 2|Paramètre 16-99<br>Ext. Status Word 3|
|21|00200000|2097152|Référence locale<br>Emplacement de la<br>référence = A DIS-<br>TANCE -> Auto on<br>actionnée et active|Veille|–|
|22|00400000|4194304|Mode protection|Augm. veille|–|
|23|00800000|8388608|Inutilisé|Fonction./remplis-<br>sage des tuyaux|–|
|24|01000000|16777216|Inutilisé|Bipasse variateur|–|
|25|02000000|33554432|Inutilisé|Mode incendie|–|
|26|04000000|67108864|Inutilisé|Verrouillage étendu|–|
|27|08000000|134217728|Inutilisé|Hors lim.incendi|–|
|28|10000000|268435456|Inutilisé|Démarr. volée actif|–|
|29|20000000|536870912|Inutilisé|–|–|
|30|40000000|1073741824|Inutilisé|–|–|
|31|80000000|2147483648|Mode protection|Pas de fonction|–|

Les mots d’alarme, d’avertissement et d’état élargi peuvent être consultés à des fins diagnostiques par l’intermédiaire du bus série ou du bus de terrain optionnel. Voir également le paramètre 16-94 Mot état élargi.
