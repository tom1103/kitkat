# 4.19 Groupe de paramètres 30- Special Features

## 4.19.1 30-2* Adv. Start Adjust

Groupe de paramètres pour les réglages de démarrage avancés.

#### 30-22 Locked Rotor Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la détection de rotor bloqué pour les moteurs PM.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Off</td></tr>
<tr><td>[1]</td><td>On</td></tr>
</table>
</div>

#### 30-23 Locked Rotor Detection Time [s]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.05–1.00 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler le temps de détection de rotor bloqué en secondes pour les moteurs PM.

## 4.19.2 30-5* Unit Configuration

Groupe de paramètres de configuration du fonctionnement de l’unité interne.

#### 30-58 LockPassword

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No</td><td>Le mot de passe défini au paramètre 0-60 Main Menu Password ne peut pas être contourné à l’aide des touches du LCP ([Menu] + [▲] + [▼]).</td></tr>
<tr><td>[1]</td><td>Yes</td><td>Le mot de passe défini au paramètre 0-60 Main Menu Password peut être contourné à l’aide des touches du LCP ([Menu] + [▲] + [▼]).</td></tr>
</table>
</div>

<span id="page-203"></span>
