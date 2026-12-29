# 10.11 Groupe de paramètres 7- Entrées

**Tableau 136: 7-1 – Fonction entrée A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la fonction de l’entrée A.</td></tr>
<tr><td></td><td>Cmd ignorée : rés</td><td>Annule le réglage du paramètre 1-1 Origine commande et règle l’origine de la commande sur le réseau de communications.</td></tr>
<tr><td></td><td>Cmd ignorée : log</td><td>Annule le réglage du paramètre 1-1 Origine commande et règle l’origine de la commande sur les entrées digitales.</td></tr>
<tr><td></td><td>Cmd ignorée : clav</td><td>Annule le réglage du paramètre 1-1 Origine commande et règle l’origine de la commande sur le LCP à distance.</td></tr>
<tr><td>*</td><td>Sécurité entrée NO</td><td>Un circuit fermé au niveau des bornes DI-A, COM+ fait disjoncter le démarreur progressif.</td></tr>
</table>
</div>

<span id="page-105"></span>

![](../_img/p0105-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Sécur. entrée NF</td><td>Un circuit ouvert au niveau des bornes DI-A, COM+ fait disjoncter le démarreur progressif.</td></tr>
<tr><td></td><td>Mode urgence</td><td>Un circuit fermé au niveau des bornes DI-A, COM+ active le mode urgence. Lorsque le démarreur pro-gressif reçoit un ordre de démarrage, il fonctionne jusqu’à ce qu’il reçoive un ordre d’arrêt, ignorant tous les déclenchements et avertissements.</td></tr>
<tr><td></td><td>Impulsion AV</td><td>Active l’exploitation en jogging en marche avant.</td></tr>
<tr><td></td><td>Impulsion AR</td><td>Active l’exploitation en jogging en marche arrière.</td></tr>
<tr><td></td><td>Capteur vit nulle</td><td>Un circuit ouvert au niveau des bornes DI-A, COM+ indique au démarreur progressif que le moteur est à l’arrêt. Le démarreur progressif requiert un capteur de vitesse nulle normalement ouvert.</td></tr>
<tr><td></td><td>Sélection moteur</td><td>Un circuit fermé au niveau des bornes DI-A, COM + indique au démarreur progressif d’utiliser la configu-ration du moteur secondaire pour le prochain cycle de démarrage/arrêt.</td></tr>
<tr><td></td><td>Direction AR</td><td>Un circuit fermé au niveau des bornes DI-A, COM + indique au démarreur progressif d’inverser la sé-quence de phase pour le prochain démarrage.</td></tr>
<tr><td></td><td>Nettoyage pompe</td><td>Active la fonction de nettoyage de la pompe.</td></tr>
</table>
</div>

**Tableau 137: 7-2 – Securité entrée A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Détermine à quel moment un déclenchement d’entrée peut survenir.</td></tr>
<tr><td></td><td>Toujours actif</td><td>Un déclenchement peut se produire à tout moment lorsque le démarreur progressif est sous tension.</td></tr>
<tr><td>*</td><td>En fonctionnem.</td><td>Un déclenchement peut survenir alors que le démarreur progressif est en marche, s’arrête ou démarre.</td></tr>
<tr><td></td><td>En régime établi</td><td>Un déclenchement peut uniquement arriver lorsque le démarreur progressif est en marche.</td></tr>
</table>
</div>

**Tableau 138: 7-3 – Tempo secu. ent A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*0 s</td><td>0:00-4:00 (minutes:secondes)</td><td>Définit un délai entre l’activation de l’entrée et l’arrêt du démarreur progressif.</td></tr>
</table>
</div>

**Tableau 139: 7-4 – Tempo init. ent A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>00:00-30:00 (minutes:secondes)</td><td>Définit un délai avant qu’un déclenchement de l’entrée ne se produise.<br>Le délai initial s’écoule dès la réception d’un signal de démarrage.<br>L’état de l’entrée est ignoré jusqu’à l’expiration du délai initial.</td></tr>
</table>
</div>

**Tableau 140: 7-5 – Fonction entrée B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la fonction de l’entrée B. Voir le paramètre 7-1 Fonction entrée A pour plus de détails.</td></tr>
<tr><td>*</td><td>Sécurité entrée NO</td><td></td></tr>
<tr><td></td><td>Sécur. entrée NF</td><td></td></tr>
<tr><td></td><td>Mode urgence</td><td></td></tr>
<tr><td></td><td>Impulsion AV</td><td></td></tr>
<tr><td></td><td>Impulsion AR</td><td></td></tr>
</table>
</div>

<span id="page-106"></span>

![](../_img/p0106-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Capteur vit nulle</td><td></td></tr>
<tr><td></td><td>Sélection moteur</td><td></td></tr>
<tr><td></td><td>Direction AR</td><td></td></tr>
<tr><td></td><td>Nettoyage pompe</td><td></td></tr>
</table>
</div>

**Tableau 141: 7-6 – Securité entrée B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Détermine à quel moment un déclenchement d’entrée peut survenir.</td></tr>
<tr><td></td><td>Toujours actif</td><td></td></tr>
<tr><td>*</td><td>En fonctionnem.</td><td></td></tr>
<tr><td></td><td>En régime établi</td><td></td></tr>
</table>
</div>

**Tableau 142: 7-7 – Tempo secu. ent B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>0:00-4:00 (minutes:secondes)</td><td>Définit un délai entre l’activation de l’entrée et l’arrêt du démarreur progressif.</td></tr>
</table>
</div>

**Tableau 143: 7-8 – Tempo init. ent B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 0 s</td><td>00:00-30:00 (minutes:secondes)</td><td>Définit un délai avant qu’un déclenchement de l’entrée ne se produise.<br>Le délai initial s’écoule dès la réception d’un signal de démarrage.<br>L’état de l’entrée est ignoré jusqu’à l’expiration du délai initial.</td></tr>
</table>
</div>

**Tableau 144: 7-9 – Logiq. reset/actif**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Détermine si l’entrée de reset (RESET, COM+) est normalement ouverte ou normalement fermée.</td></tr>
<tr><td>*</td><td>Normal. fermé NF</td><td></td></tr>
<tr><td></td><td>Normal. ouvert NO</td><td><strong>R E M A R Q U E</strong><br>Si l’entrée de reset est active, le démarreur progressif ne fonctionne pas.</td></tr>
</table>
</div>

**Tableau 145: 7-10 – Nom entrée A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne un message à afficher sur le LCP lorsque l’entrée A est active.<br>Le message personnalisé peut être téléchargé via le port USB.</td></tr>
<tr><td>*</td><td>Sécurité entrée A</td><td></td></tr>
<tr><td></td><td>Pression faible</td><td></td></tr>
<tr><td></td><td>Pression haute</td><td></td></tr>
</table>
</div>

<span id="page-107"></span>

![](../_img/p0107-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Défaut pompe</td><td></td></tr>
<tr><td></td><td>Niveau bas</td><td></td></tr>
<tr><td></td><td>Niveau haut</td><td></td></tr>
<tr><td></td><td>Abs. de débit</td><td></td></tr>
<tr><td></td><td>Verrouillage Dém.</td><td></td></tr>
<tr><td></td><td>Contrôleur</td><td></td></tr>
<tr><td></td><td>API</td><td></td></tr>
<tr><td></td><td>Alarme vibrations</td><td></td></tr>
<tr><td></td><td>Sécurité externe</td><td></td></tr>
<tr><td></td><td>Sécu. verrouillage</td><td></td></tr>
<tr><td></td><td>Temp. moteur</td><td></td></tr>
<tr><td></td><td>Protection moteur</td><td></td></tr>
<tr><td></td><td>Protection alim.</td><td></td></tr>
<tr><td></td><td>Message personn A</td><td></td></tr>
</table>
</div>

**Tableau 146: 7-11 – Nom entrée B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne un message à afficher sur le LCP lorsque l’entrée B est active.</td></tr>
<tr><td>*</td><td>Sécurité entrée B</td><td></td></tr>
<tr><td></td><td>Pression faible</td><td></td></tr>
<tr><td></td><td>Pression haute</td><td></td></tr>
<tr><td></td><td>Défaut pompe</td><td></td></tr>
<tr><td></td><td>Niveau bas</td><td></td></tr>
<tr><td></td><td>Niveau haut</td><td></td></tr>
<tr><td></td><td>Abs. de débit</td><td></td></tr>
<tr><td></td><td>Verrouillage Dém.</td><td></td></tr>
<tr><td></td><td>Contrôleur</td><td></td></tr>
<tr><td></td><td>API</td><td></td></tr>
<tr><td></td><td>Alarme vibrations</td><td></td></tr>
<tr><td></td><td>Sécurité externe</td><td></td></tr>
<tr><td></td><td>Sécu. verrouillage</td><td></td></tr>
<tr><td></td><td>Temp. moteur</td><td></td></tr>
</table>
</div>

<span id="page-108"></span>

![](../_img/p0108-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Protection moteur</td><td></td></tr>
<tr><td></td><td>Protection alim.</td><td></td></tr>
<tr><td></td><td>Message personn B</td><td></td></tr>
</table>
</div>
