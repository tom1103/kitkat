# 10.7 Groupe de paramètres 3- Dém/arrêt Moteur-2

Les paramètres de ce groupe contrôlent le fonctionnement de la configuration secondaire du moteur. Utiliser l’entrée programmable pour sélectionner les réglages actifs du moteur. Voir 9.14 Réglages secondaires du moteur pour en savoir plus.

**Tableau 55: 3-1 – I nom. mot. 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Dépend du modèle</td><td>Règle le courant de pleine charge du moteur secondaire.</td></tr>
</table>
</div>

<span id="page-90"></span>

![](../_img/p0090-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

**Tableau 56: 3-2 – kW moteur-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0</td><td>0-9999 kW</td><td>Règle la puissance de fonctionnement du moteur secondaire en kW.</td></tr>
</table>
</div>

**Tableau 57: 3-3 – Mode démarrage-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne le mode de démarrage progressif.</td></tr>
<tr><td>*</td><td>Courant constant</td><td></td></tr>
<tr><td></td><td>Contrôle progress</td><td></td></tr>
</table>
</div>

**Tableau 58: 3-4 – Tps rampe démar-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*10 s</td><td>0:01-3:00 (mi-nutes:secondes)</td><td>Règle le temps de démarrage total pour un démarrage par régulation adaptative ou le temps de rampe pour un démarrage par rampe de courant (depuis le courant initial à la limite de courant).</td></tr>
</table>
</div>

**Tableau 59: 3-5 – Courant initial-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*200%</td><td>100-600 % FLC</td><td>Règle le niveau du courant de démarrage initial pour le démarrage par rampe de courant, sous forme de pourcentage du courant de pleine charge du moteur. Le régler de manière à ce que le moteur com-mence à accélérer immédiatement après qu’un démarrage a été lancé. Si le démarrage par rampe de courant n’est pas nécessaire, régler le courant initial équivalent à la limite de courant.</td></tr>
</table>
</div>

**Tableau 60: 3-6 – Limite de courant-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*350 %</td><td>100-600 % FLC</td><td>Règle la limite de courant pour le courant constant et le démarrage progressif par rampe de courant sous la forme d’un pourcentage du courant de pleine charge du moteur.<br><strong>R E M A R Q U E</strong><br>Le VLT® Soft Starter MCD 600 applique la limite de courant à tous les démarrages progressifs, y comp-ris ceux par contrôle progressif. Si la limite de courant est trop faible ou si le temps de rampe de dé-marrage (paramètre 2-2 Tps rampe démar.) est trop court, le moteur peut ne pas démarrer.</td></tr>
</table>
</div>

**Tableau 61: 3-7 – Profil dém prog-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne le profil utilisé par le VLT® Soft Starter MCD 600 pour un démarrage progressif par contrôle progressif.</td></tr>
<tr><td></td><td>Accel. rapide</td><td></td></tr>
<tr><td>*</td><td>Accel. constante</td><td></td></tr>
<tr><td></td><td>Accel. lente</td><td></td></tr>
</table>
</div>

**Tableau 62: 3-8 – Tps dégommage-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0000 ms</td><td>0–2000 ms</td><td>Sélectionne la durée du démarrage kick.</td></tr>
</table>
</div>

<span id="page-91"></span>

![](../_img/p0091-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Un réglage de 0 désactive le démarrage kick.</td></tr>
</table>
</div>

**Tableau 63: 3-9 – Niv. dégommage-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*500%</td><td>100-700 % FLC</td><td>Règle le niveau de courant du démarrage kick.</td></tr>
</table>
</div>

**Tableau 64: 3-10 – Couple impuls.-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*50%</td><td>20–100%</td><td>Définit la limite de courant pour l’exploitation en jogging.</td></tr>
</table>
</div>

**Tableau 65: 3-11 – Mode d’arrêt-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne le mode d’arrêt.</td></tr>
<tr><td></td><td>Arrêt roue libre</td><td></td></tr>
<tr><td>*</td><td>Arrêt rampe tension</td><td></td></tr>
<tr><td></td><td>Contrôle progress</td><td></td></tr>
<tr><td></td><td>Freinage DC</td><td></td></tr>
<tr><td></td><td>Freinage progress</td><td></td></tr>
</table>
</div>

**Tableau 66: 3-12 – Temps d’arrêt-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*0 s</td><td>0:00-4:00 (mi-nutes:sec-ondes)</td><td>Règle le temps pour arrêter progressivement le moteur à l’aide de la rampe de tension temporisée ou la régulation adaptative. Si un contacteur principal est installé, le contacteur doit rester fermé jusqu’à la fin du temps d’arrêt. Utiliser la sortie du contacteur principal (13, 14) pour contrôler le contacteur principal.</td></tr>
</table>
</div>

**Tableau 67: 3-13 – Profil arrêt prog-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne le profil utilisé par le démarreur progressif pour un arrêt progressif par régulation adaptative.</td></tr>
<tr><td></td><td>Décel. rapide</td><td></td></tr>
<tr><td>*</td><td>Décel. constante</td><td></td></tr>
<tr><td></td><td>Décel. lente</td><td></td></tr>
</table>
</div>

**Tableau 68: 3-14 – Gain progress.-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*75%</td><td>1–200%</td><td>Ajuste la performance de la régulation adaptative.<br>Ce réglage affecte la commande de démarrage et d’arrêt.</td></tr>
</table>
</div>

<span id="page-92"></span>

![](../_img/p0092-02.png){width=68px}

## Paramètres programmables

**Tableau 69: 3-15 – Multi-pompe-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Ajuste la performance de la régulation adaptative pour s’adapter aux installations avec plusieurs pompes raccordées à un même collecteur de sortie.</td></tr>
<tr><td>*</td><td>Pompe unique</td><td></td></tr>
<tr><td></td><td>Pompe en réseau</td><td></td></tr>
</table>
</div>

**Tableau 70: 3-16 – Tempo. démarr.-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>0:00-60:00 (mi-nutes:secondes)</td><td>Définit un délai entre le moment où le démarreur reçoit un ordre de démarrage et celui où il dé-marre le moteur.</td></tr>
</table>
</div>

**Tableau 71: 3-17 – Couple frein. DC-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*20%</td><td>20–100%</td><td>Règle le niveau du couple de freinage utilisé par le démarreur progressif pour ralentir le moteur.</td></tr>
</table>
</div>

**Tableau 72: 3-18 – Durée frein. DC-2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*1 s</td><td>0:01-0:30 (minutes:secondes)</td><td>Définit la durée d’injection de courant continu pendant un arrêt par freinage.</td></tr>
</table>
</div>

**Tableau 73: 3-19 – Limit cour frein2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*250%</td><td>100-600 % FLC</td><td>Définit la limite de courant pour le freinage progressif.</td></tr>
</table>
</div>

**Tableau 74: 3-20 – Tempo frein.prog2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*400 ms</td><td>400-2000 ms</td><td>Définit le temps qu’attend le démarreur progressif après la réception d’un signal d’arrêt avant de com-mencer à fournir du courant de freinage au moteur. Régler pour laisser le temps à K1 et à K2 de com-muter.</td></tr>
</table>
</div>
