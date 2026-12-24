# 6.3.2 Sélection Moteur

## 6.3.2.1 Paramètres actifs, moteurs à induction et moteurs PM non saillants

**REMARQUE**

Ce groupe de paramètres ne peut pas être réglé quand le moteur est en marche.

**Tableau 15: Paramètres actifs avec moteurs à induction et moteurs PM non saillants**

|Paramètre 1-10 Construction moteur|**[0] Asynchrone**|**[1] PM, SPM non saillant**|
|---|---|---|
|Paramètre 1-00 Mode Config.|x|x|
|Paramètre 1-03 Caract.couple|x|–|
|Paramètre 1-06 Sens horaire|x|x|
|Paramètre 1-14 Gain d’amortissement|–|x|

<span id="page-84"></span>

|Paramètre 1-10 Construction moteur|**[0] Asynchrone**|**[1] PM, SPM non saillant**|
|---|---|---|
|Paramètre 1-15 Const. temps de filtre faible<br>vitesse|–|x|
|Paramètre 1-16 Const. temps de filtre<br>vitesse élevée|–|x|
|Paramètre 1-17 Const. temps de filtre<br>tension|–|x|
|Paramètre 1-20 Puissance moteur [kW]|x|–|
|Paramètre 1-21 Puissance moteur [CV]|x|–|
|Paramètre 1-22 Tension moteur|x|–|
|Paramètre 1-23 Fréq. moteur|x|–|
|Paramètre 1-24 Courant moteur|x|x|
|Paramètre 1-25 Vit.nom.moteur|x|x|
|Paramètre 1-26 Couple nominal cont.<br>moteur|–|x|
|Paramètre 1-28 Ctrl rotation moteur|x|x|
|Paramètre 1-29 Adaptation auto. au<br>moteur (AMA)|x|–|
|Paramètre 1-30 Résistance stator (Rs)|x|x|
|Paramètre 1-31 Résistance rotor (Rr)|x|–|
|Paramètre 1-35 Réactance principale (Xh)|x|–|
|Paramètre 1-37 Inductance axe d (Ld)|–|x|
|Paramètre 1-39 Pôles moteur|x|x|
|Paramètre 1-40 FCEM à 1000 tr/min.|–|x|
|Paramètre 1-50 Magnétisation moteur à<br>vitesse nulle|x|–|
|Paramètre 1-51 Magnétis. normale vitesse<br>min [tr/min]|x|–|
|Paramètre 1-52 Magnétis. normale vitesse<br>min [Hz]|x|–|
|Paramètre 1-58 Courant impuls° test<br>démarr. volée|x|x|
|Paramètre 1-59 Fréq. test démarr. à la volée|x|x|
|Paramètre 1-60 Comp.charge à vit.basse|x|–|
|Paramètre 1-61 Compens. de charge à<br>vitesse élevée|x|–|
|Paramètre 1-62 Comp. gliss.|x|–|
|Paramètre 1-63 Cste tps comp.gliss.|x|–|
|Paramètre 1-64 Amort. résonance|x|–|
|Paramètre 1-65 Tps amort.resonance|x|–|

<span id="page-85"></span>

|Paramètre 1-10 Construction moteur|**[0] Asynchrone**|**[1] PM, SPM non saillant**|
|---|---|---|
|Paramètre 1-66 Courant min. à faible<br>vitesse|–|x|
|Paramètre 1-70 Mode de démarrage|–|x|
|Paramètre 1-71 Retard démar.|x|x|
|Paramètre 1-72 Fonction au démar.|x|x|
|Paramètre 1-73 Démarr. volée|x|x|
|Paramètre 1-77 Vit. max. démar. compress.<br>[tr/mn]|x|–|
|Paramètre 1-78 Vit. max. démar. compress.<br>[Hz]|x|–|
|Paramètre 1-79 Tps max. démar. comp.<br>avant arrêt|x|–|
|Paramètre 1-80 Fonction à l’arrêt|x|x|
|Paramètre 1-81 Vit. min. pour fonct. à<br>l’arrêt [tr/min]|x|x|
|Paramètre 1-82 Vit. min. pour fonct. à<br>l’arrêt [Hz]|x|x|
|Paramètre 1-86 Arrêt vit. basse [tr/min]|x|x|
|Paramètre 1-87 Arrêt vit. basse [Hz]|x|x|
|Paramètre 1-90 Protect. thermique mot.|x|x|
|Paramètre 1-91 Ventil. ext. mot.|x|x|
|Paramètre 1-93 Source Thermistance|x|x|
|Paramètre 2-00 I maintien/préchauff.CC|x|–|
|Paramètre 2-01 Courant frein CC|x|x|
|Paramètre 2-02 Temps frein CC|x|–|
|Paramètre 2-03 Vitesse frein CC [tr/min]|x|–|
|Paramètre 2-04 Vitesse frein CC [Hz].|x|–|
|Paramètre 2-06 Courant de parking|–|x|
|Paramètre 2-07 Temps de parking|–|x|
|Paramètre 2-10 Fonction Frein et<br>Surtension|x|x|
|Paramètre 2-11 Frein Res (ohm)|x|x|
|Paramètre 2-12 P. kW Frein Res.|x|x|
|Paramètre 2-13 Frein Res Therm|x|x|
|Paramètre 2-15 Contrôle freinage|x|x|
|Paramètre 2-16 Courant max. frein CA|x|–|
|Paramètre 2-17 Contrôle Surtension|x|–|
|Paramètre 4-10 Sens de rotation du moteur|x|x|

<span id="page-86"></span>

|Paramètre 1-10 Construction moteur|**[0] Asynchrone**|**[1] PM, SPM non saillant**|
|---|---|---|
|Paramètre 4-11 Vit. mot., limite infér. [tr/<br>min]|x|x|
|Paramètre 4-12 Vitesse moteur limite basse<br>[Hz]|x|x|
|Paramètre 4-13 Vit.mot., limite supér. [tr/<br>min]|x|x|
|Paramètre 4-14 Vitesse moteur limite haute<br>[Hz]|x|x|
|Paramètre 4-16 Mode moteur limite couple|x|x|
|Paramètre 4-17 Mode générateur limite<br>couple|x|x|
|Paramètre 4-18 Limite courant|x|x|
|Paramètre 4-19 Frq.sort.lim.hte|x|x|
|Paramètre 4-58 Surv. phase mot.|x|–|
|Paramètre 14-40 Niveau VT|x|–|
|Paramètre 14-41 Magnétisation AEO<br>minimale|x|–|
|Paramètre 14-42 Fréquence AEO minimale|x|–|
|Paramètre 14-43 Cos phi moteur|x|–|
