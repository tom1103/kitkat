# 10.5 Groupe de paramètres 1- Informations moteur

**Tableau 30: 1-1 – Origine commande**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Sélectionne la source de commande du démarreur progressif.</td></tr>
<tr><td>*</td><td>Entrée logi-que</td><td>Le démarreur progressif accepte les ordres de démarrage et d’arrêt émis par les entrées digitales.</td></tr>
<tr><td></td><td>Réseau</td><td>Le démarreur progressif accepte les ordres de démarrage et d’arrêt émis par la carte d’extension pour la communication.</td></tr>
<tr><td></td><td>LCP à distance</td><td>Le démarreur progressif accepte les ordres de démarrage et d’arrêt émis par le LCP à distance.</td></tr>
<tr><td></td><td>Horloge</td><td>Le démarreur progressif accepte les ordres de démarrage et d’arrêt planifiés aux paramètres 4-1 à 4-24.</td></tr>
<tr><td></td><td>Smart Card</td><td>Le démarreur progressif accepte les ordres de démarrage et d’arrêt émis par la carte avancée.</td></tr>
<tr><td></td><td>Smart Card +Horloge</td><td>Le démarreur progressif accepte les ordres de démarrage émis par la carte avancée lorsqu’ils se trouvent dans la plage de fonctionnement programmée aux paramètres 4-1 à 4-24. Un ordre d’arrêt émis par la carte avancée est toujours accepté, indépendamment de la plage de fonctionnement programmée.</td></tr>
<tr><td></td><td>Temporisa-tion</td><td>Après la réception d’un signal de démarrage, le démarreur progressif démarre et arrête le moteur en fonc-tion des temporisations programmées au paramètre 4-2 Tps régime établi et au paramètre 4-3 Tps en arrêt.</td></tr>
</table>
</div>

<span id="page-86"></span>

![](../_img/p0086-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

**Tableau 31: 1-2 – I nom. moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td>Dépend du mod-èle</td><td>Adapte le démarreur progressif au courant de pleine charge du moteur. Entrer le courant de pleine charge (FLC) nominal indiqué sur la plaque signalétique du moteur.</td></tr>
</table>
</div>

**Tableau 32: 1-3 – kW moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*0</td><td>0-9 999 kW</td><td>Règle la puissance de fonctionnement du moteur raccordé en kW. Ce réglage est à la base du signalement de la puissance et de la protection contre la puissance.<br><strong>R E M A R Q U E</strong><br>La plaque signalétique du moteur peut indiquer différents dimensionnements puissance pour différentes tensions d’alimentation ou raccordements électriques. S’assurer que le réglage kW du moteur est précis<br>pour l’installation.</td></tr>
</table>
</div>

**Tableau 33: 1-4 – Tps rotor bloqué**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*10 s</td><td>0:01-2:00 (mi-nutes:secondes)</td><td>Règle la durée maximale de fonctionnement du moteur avec le courant lié au rotor bloqué depuis le démarrage à froid avant qu’il n’atteigne sa température maximale. Configurer conformément à la fi-che technique du moteur.</td></tr>
</table>
</div>

**Tableau 34: 1-5 I rotor bloqué**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*600%</td><td>400-1200%InMot</td><td>Règle le courant du rotor verrouillé du moteur raccordé sous la forme d’un pourcentage du courant de pleine charge. Configurer conformément à la fiche technique du moteur.</td></tr>
</table>
</div>

**Tableau 35: 1-6 – Fact. service mot**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*105%</td><td>100– 130%</td><td>Règle le facteur de surcharge du moteur utilisé par le modèle thermique. Si le moteur fonctionne avec un courant de pleine charge, il atteint 100 %. Configurer conformément à la fiche technique du moteur.<br><strong>R E M A R Q U E</strong><br>Les paramètres 1-4 à 1-6 déterminent le courant de déclenchement de la protection du moteur contre la surcharge. Le réglage par défaut des paramètres 1-4 à 1-6 fournit au moteur une protection contre la sur-charge : classe 10, courant de déclenchement 105 % de FLA (ampérage à pleine charge) ou équivalent.</td></tr>
</table>
</div>

**Tableau 36: 1-7 – Réservé**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Ce paramètre est réservé à un usage ultérieur.</td></tr>
</table>
</div>
