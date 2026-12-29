# 10.10 Groupe de paramètres 6- Action protection

**Tableau 116: 6-1 – Compt auto-reset**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*0</td><td>0–5</td><td>Définit le nombre de resets automatiques du démarreur progressif s’il disjoncte de façon continue.<br>Le compteur de reset augmente de 1 à chaque fois que le démarreur progressif se réinitialise automatiquement ou qu’il est remis à zéro après un démarrage réussi.<br>Le réglage de ce paramètre sur 0 désactive le reset automatique.</td></tr>
</table>
</div>

**Tableau 117: 6-2 – Tempo auto-reset**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*5 s</td><td>0:05-15:00 (minutes:sec-ondes)</td><td>Définit un délai avant que le démarreur progressif ne réinitialise automatiquement un dé-clenchement.</td></tr>
</table>
</div>

**Tableau 118: 6-3 – Déséq. courant**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à chaque protection.<br>Tous les événements de protection sont consignés dans le journal des événements.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td>Le démarreur progressif arrête le moteur conformément à ce qui est programmé au paramètre 2-9 Mode d’arrêt ou au paramètre 3-11 Mode d’arrêt, puis passe en alarme. Le déclenchement doit être réinitialisé avant que le démarreur progressif ne puisse redémarrer.</td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td>Le démarreur progressif arrête le moteur conformément à ce qui est programmé au paramètre 2-9 Mode d’arrêt ou au paramètre 3-11 Mode d’arrêt, puis passe en alarme. Le déclenchement est réinitialisé après la temporisation du reset automatique.</td></tr>
<tr><td></td><td>Disjonction dé-marreur</td><td>Le démarreur progressif coupe l’alimentation et le moteur s’arrête en roue libre. Le déclenchement doit être réinitialisé avant que le démarreur progressif ne puisse redémarrer.</td></tr>
<tr><td></td><td>Disjonction &amp; Re-set</td><td>Le démarreur progressif coupe l’alimentation et le moteur s’arrête en roue libre. Le déclenchement est réinitialisé après la temporisation du reset automatique.</td></tr>
</table>
</div>

<span id="page-99"></span>

![](../_img/p0099-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Avert. &amp; journal</td><td>La protection est consignée dans le journal des événements et l’écran affiche un message d’avertisse-ment, mais le démarreur progressif continue à fonctionner.</td></tr>
<tr><td></td><td>Journal unique-ment</td><td>La protection est consignée dans le journal des événements, mais le démarreur progressif continue à fonctionner.</td></tr>
<tr><td></td><td>Disjonction + Re-lais de déclenche-ment</td><td>Le démarreur progressif coupe l’alimentation et le moteur s’arrête en roue libre. Le relais de dispositif de déclenchement (13, 14) s’active et le disjoncteur déconnecte la tension réseau du démarreur pro-gressif. Le disjoncteur doit être réinitialisé manuellement avant de reprendre le fonctionnement. Cette option n’est effective que si le paramètre 20-8 Mode dispositif de déclenchement est réglé sur Actif.</td></tr>
</table>
</div>

**Tableau 119: 6-4 – Courant minimum**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 120: 6-5 – Surcourant**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 121: 6-6 – Sous-tension**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
</table>
</div>

<span id="page-100"></span>

![](../_img/p0100-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 122: 6-7 – Surtension**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 123: 6-8 – Sous-puissance**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td>*</td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 124: 6-9 – Puissance excess.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
</table>
</div>

<span id="page-101"></span>

![](../_img/p0101-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td>*</td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 125: 6-10 – Tps démar. maxi**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 126: 6-11 – Sécurité entrée A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 127: 6-12 – Sécurité entrée B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
</table>
</div>

<span id="page-102"></span>

![](../_img/p0102-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 128: 6-13 – Comm. réseau**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Arrêt</td><td>Le démarreur progressif effectue un arrêt progressif et peut ensuite redémarrer sans acquittement.</td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 129: 6-14 – Err. clavier distant**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 130: 6-15 – Fréquence**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
</table>
</div>

<span id="page-103"></span>

![](../_img/p0103-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 131: 6-16 – Ordre des phases**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 132: 6-17 – Surchauf. moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 133: 6-18 – Protection thermique moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
</table>
</div>

<span id="page-104"></span>

![](../_img/p0104-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>

**Tableau 134: 6-19 – Fonct. 2 thyristors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Détermine si le démarreur progressif permet ou non le contrôle biphasé lorsque le démar-reur progressif est endommagé sur 1 phase. Le démarreur progressif a recours au contrôle biphasé, permettant ainsi au moteur de continuer à fonctionner dans des applications cri-tiques.</td></tr>
<tr><td>*</td><td>Ctrl triphasé seul</td><td></td></tr>
<tr><td></td><td>Contrôle 2 ph.</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de dé-clenchement</td><td></td></tr>
</table>
</div>

Pour plus de détails sur le fonctionnement du contrôle biphasé, voir la section 9.4 Contrôle 2 ph..

**Tableau 135: 6-20 – Pile/horloge**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la réponse du démarreur progressif à l’événement de protection.</td></tr>
<tr><td>*</td><td>Arrêt, Disjonction &amp; Journal</td><td></td></tr>
<tr><td></td><td>Arrêt, Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Disjonction démarreur</td><td></td></tr>
<tr><td></td><td>Disjonction &amp; Reset</td><td></td></tr>
<tr><td></td><td>Avert. &amp; journal</td><td></td></tr>
<tr><td></td><td>Journal uniquement</td><td></td></tr>
<tr><td></td><td>Disjonction + Relais de déclenchement</td><td></td></tr>
</table>
</div>
