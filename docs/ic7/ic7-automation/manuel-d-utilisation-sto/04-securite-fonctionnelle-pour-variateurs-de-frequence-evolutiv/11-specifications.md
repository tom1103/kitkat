# 4.11 Spécifications

## 4.11.1 Normes et performances en matière de sécurité fonctionnelle

Toutes les fonctions de sécurité des variateurs de fréquence iC7 répondent aux exigences des normes répertoriées dans ce chapitre.

**Tableau 40: Normes et performances en matière de sécurité fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Directive ou norme</strong></th><th><strong>Version</strong></th></tr>
<tr><td rowspan="5"><strong>Directives européennes</strong></td><td rowspan="2">Directive Machines (2006/42/CE)</td><td>EN ISO 13849-1:2015, EN ISO 13849-2:2012</td></tr>
<tr><td>EN CEI 61800-5-2:2007</td></tr>
<tr><td rowspan="2">Directive CEM (2014/30/UE)</td><td>EN CEI 61800-3:2018 – second environne-ment</td></tr>
<tr><td>EN CEI 61326-3-1:2017</td></tr>
<tr><td>Directive basse tension (2014/35/UE)</td><td>EN CEI 61800-5-1:2017</td></tr>
</table>
</div>

<span id="page-56"></span>

**Tableau 40: Normes et performances en matière de sécurité fonctionnelle -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Directive ou norme</strong></th><th><strong>Version</strong></th></tr>
<tr><td rowspan="2"><strong>Normes de sécurité</strong></td><td>Sécurité des machines</td><td>EN ISO 13849-1:2015, CEI 60204-1:2018</td></tr>
<tr><td>Sécurité fonctionnelle</td><td>CEI 61508-1:2010, CEI 61508-2:2010,<br>CEI 61508-3:2010, EN CEI 61800-5-2:2017</td></tr>
<tr><td rowspan="2" colspan="2"><strong>Fonction de sécurité</strong></td><td>EN CEI 61800-5-2:2017 Safe Torque<br>Off (STO), Arrêt de sécurité 1 (SS1-t)</td></tr>
<tr><td>CEI 60204-1:2018 Catégorie d’arrêt 0, Caté-gorie d’arrêt 1</td></tr>
<tr><td rowspan="13"><strong>Performance de sécurité</strong></td><td colspan="2"><strong>CEI 61508:2010</strong></td></tr>
<tr><td>Niveau d’intégrité de sécurité</td><td>SIL 3</td></tr>
<tr><td>Tolérance aux défauts du matériel (HFT)</td><td>1</td></tr>
<tr><td>Classement du sous-système</td><td>Type B</td></tr>
<tr><td>Probabilité moyenne de pannes dange-reuses sur demande (PFDavg)<sup>(1)(1)(2)(2)</sup></td><td>&lt; 1,5*10<sup>-4</sup></td></tr>
<tr><td>Fréquence moyenne de pannes dange-reuses par heure (1/h) (PFH)<sup>(1)(2)</sup></td><td>&lt; 7,5*10<sup>-9</sup></td></tr>
<tr><td>Intervalle des essais de validité (T1)</td><td>20 ans</td></tr>
<tr><td>Durée de mission (TM)</td><td>20 ans</td></tr>
<tr><td colspan="2"><strong>ISO 13849-1:2015</strong></td></tr>
<tr><td>Catégorie</td><td>Cat. 3</td></tr>
<tr><td>Niveau de performance (PL)</td><td>PL e</td></tr>
<tr><td>Durée moyenne de fonctionnement avant défaillance (MTTFD)</td><td>Élevée (&gt; 100 ans)</td></tr>
<tr><td>Couverture du diagnostic (DCavg)</td><td>&gt;90 %</td></tr>
<tr><td><strong>Temps de réaction</strong></td><td>Temps de réaction en cas de défaut (FRT)</td><td>&lt;40 ms</td></tr>
<tr><td><strong>Temps de réponse</strong></td><td>Temps de réponse (de l’entrée à l’état de sé-curité)</td><td>&lt;30 ms<sup>(3)</sup></td></tr>
<tr><td colspan="2"><strong>Mode de fonctionnement</strong></td><td>Demande élevée, demande faible</td></tr>
</table>
</div>

_1) Au niveau de la mer_

_2) Les essais de validité peuvent uniquement être effectués dans les installations Danfoss lorsque le variateur est reconditionné._

_3) Temps de réponse entre l’entrée et la sortie avec des câbles blindés. Sinon, un maximum de 20 ms peut être ajouté à cette valeur dans les conditions CEM les plus défavorables._

## 4.11.2 Caractéristiques techniques

**Tableau 41: Entrée digitale 24 V pour les variateurs de fréquence avec STO, SS1-t et prise en charge du bus de terrain de sécurité (+BEF2)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Type d’entrée</td><td>À une seule extrémité/flottante</td></tr>
<tr><td>Logique</td><td>PNP</td></tr>
<tr><td>Niveau de tension</td><td>0-24 V CC</td></tr>
<tr><td>Niveau de tension, logique 0 PNP</td><td>&lt;5 V</td></tr>
<tr><td>Niveau de tension, logique 1 PNP</td><td>&gt;11 V</td></tr>
</table>
</div>

<span id="page-57"></span>

**Tableau 41: Entrée digitale 24 V pour les variateurs de fréquence avec STO, SS1-t et prise en charge du bus de terrain de sécurité (+BEF2) -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Tension maximale sur l’entrée au niveau de l’état fonctionnel</td><td>30 V</td></tr>
<tr><td>Tension maximale sur l’entrée au niveau de l’état de sécurité</td><td>60 V</td></tr>
<tr><td>Courant d’entrée</td><td>8 mA &gt; Ic &gt; 5 mA à 24 V</td></tr>
<tr><td>Résistance interne équivalente</td><td>3 kΩ &lt; Ri &lt; 4,7 kΩ à 24 V</td></tr>
<tr><td>Isolation</td><td>Fonctionnel</td></tr>
<tr><td>Protection contre l’inversion de polarité</td><td>Oui</td></tr>
<tr><td>Courant d’entrée maximal à l’état désactivé</td><td>&lt; 2 mA</td></tr>
</table>
</div>

**Tableau 42: Sorties digitales 24 V pour retour STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Type de sortie</td><td>Radiateur/source</td></tr>
<tr><td>Tension nominale</td><td>Collecteur ouvert 24 V CC/60 V maximum</td></tr>
<tr><td>Courant nominal</td><td>50 mA</td></tr>
<tr><td>Isolation</td><td>Oui</td></tr>
<tr><td>Protection surcharge</td><td>Oui</td></tr>
<tr><td>Protection contre l’inversion de polarité</td><td>Oui</td></tr>
<tr><td>Tension à l’état ON</td><td>&gt;17,4 V</td></tr>
<tr><td>Courant de fuite dans l’état désactivé</td><td>0,1 mA</td></tr>
</table>
</div>

**Tableau 43: Tensions auxiliaires**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td rowspan="2">Sortie 24 V, sécurité fonctionnelle (X33)</td><td>Tension de sortie</td><td>24 V ±15 %</td></tr>
<tr><td>Charge maximale</td><td>100 mA</td></tr>
</table>
</div>

## 4.11.3 Conditions de fonctionnement

**Tableau 44: Conditions de fonctionnement pour la sécurité fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Données</strong></th></tr>
<tr><td>Température de fonctionnement</td><td>Selon les spécifications du variateur de fréquence.</td></tr>
<tr><td>Température de stockage</td><td>-40 °C...+70 °C (-40 °F...+158 °F)</td></tr>
<tr><td>Humidité relative de l’air</td><td>Selon les spécifications du variateur de fréquence (sans condensation).</td></tr>
<tr><td>Altitude de fonctionnement</td><td>Selon les spécifications du variateur de fréquence.</td></tr>
<tr><td>Conditions environnementales</td><td>Le produit doit être installé dans un environnement conforme à la norme<br>EN CEI 61800-5-1:2017 Degré de pollution 2 – sans condensation.<br>Pour les environnements de degré de pollution 2 avec condensation, le pro-<br>duit doit être installé dans une armoire IP54/NEMA 12 conformément à la norme<br>EN CEI 60529 AMD 2:2013 ou équivalente.</td></tr>
</table>
</div>

<span id="page-58"></span>

Vérifier les conditions de fonctionnement de chaque variateur dans le manuel de configuration ou le manuel d’utilisation spécifique au produit. Les dernières versions des manuels de produit Danfoss peuvent être téléchargées sur <u>[https://www.danfoss.com/en/service-and-](https://www.danfoss.com/en/service-and-support/documentation/) [support/documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

## 4.11.4 Spécifications des câbles

**Tableau 45: Dimensionnement des câbles pour les connecteurs X31, X32**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de fil</strong></th><th><strong>Section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Longueur de dénudage [mm (po)]</strong></th></tr>
<tr><td>Solide</td><td>0,5-1,5 (24-16)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible</td><td>0,5-1,5 (24-16)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible avec embout sans manchon en plastique</td><td>0,5-1,5 (24-16)</td><td>10 (0,4)</td></tr>
<tr><td>Flexible avec embout et manchon en plas-tique</td><td>0,5 (24)</td><td>10 (0,4)</td></tr>
</table>
</div>

<span id="page-59"></span>

<span id="page-60"></span>

![](../_img/p0060-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.
