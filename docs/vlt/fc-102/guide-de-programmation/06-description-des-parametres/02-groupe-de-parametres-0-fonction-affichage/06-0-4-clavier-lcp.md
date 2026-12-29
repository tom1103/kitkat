# 6.2.6 0-4* Clavier LCP

Activer, désactiver et protéger par mot de passe les touches individuelles sur le LCP.

### 0-40 Touche [Hand On] sur LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-69"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Aucun effet lorsque [Hand On] est actionné. Sélectionner [0] Désactivé pour éviter tout démarrage accidentel du variateur en mode Hand on.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td>Le LCP passe en mode Hand on directement lorsque [Hand On] est actionné.</td></tr>
<tr><td>[2]</td><td>Mot de passe</td><td>Une fois [Hand On] actionné, un mot de passe est nécessaire. Si le paramètre 0-40 Touche [Hand on] sur LCP est compris dans Mon menu personnel, définir le mot de passe au paramètre 0-65 Mot de passe menu personnel. Sinon définir le mot de passe au paramètre 0-60 Mt de passe menu princ.</td></tr>
<tr><td>[3]</td><td>Activé sans OFF</td><td></td></tr>
<tr><td>[4]</td><td>Mot de passe ss OFF</td><td></td></tr>
<tr><td>[5]</td><td>Activé avec OFF</td><td></td></tr>
<tr><td>[6]</td><td>Mot passe avec OFF</td><td></td></tr>
<tr><td>[9]</td><td>Enabled, ref=0</td><td></td></tr>
</table>
</div>

### 0-41 Touche [Off] sur LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Évite tout arrêt accidentel du variateur.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
<tr><td>[2]</td><td>Mot de passe</td><td>Évite un arrêt non autorisé. Si le paramètre 0-41 Touche [Off] sur LCP est compris dans le menu rapide, définir le mot de passe au paramètre 0-65 Mot de passe menu personnel.</td></tr>
</table>
</div>

### 0-42 Touche [Auto On] sur LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-70"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Évite tout démarrage accidentel du variateur en mode Auto on.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
<tr><td>[2]</td><td>Mot de passe</td><td>Évite tout démarrage non autorisé en mode Auto on. Si le paramètre 0-42 Touche [Auto On] sur LCP est compris dans le menu rapide, définir le mot de passe au paramètre 0-65 Mot de passe menu personnel.</td></tr>
</table>
</div>

### 0-43 Touche [Reset] sur LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Aucun effet lorsque [Reset] est actionné. Évite tout reset d’alarme accidentel.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
<tr><td>[2]</td><td>Mot de passe</td><td>Évite tout démarrage non autorisé en mode Auto on. Si le paramètre 0-43 Touche [Reset] sur LCP est compris dans le menu rapide, définir le mot de passe au paramètre 0-65 Mot de passe menu personnel.</td></tr>
<tr><td>[3]</td><td>Activé sans OFF</td><td>Réinitialise le variateur sans le régler en mode Off.</td></tr>
<tr><td>[4]</td><td>Mot de passe ss OFF</td><td>Réinitialise le variateur sans le régler en mode Off. Un mot de passe est nécessaire lorsque la touche [Reset] est actionné (voir l’option [2] Mot de passe).</td></tr>
<tr><td>[5]</td><td>Activé avec OFF</td><td></td></tr>
<tr><td>[6]</td><td>Mot passe avec OFF</td><td></td></tr>
</table>
</div>

### 0-44 Touche [Off/Reset] sur LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre est uniquement disponible lorsqu’un VLT® Bypass Option MCB 104 est installé dans le variateur.

Activer ou désactiver la touche [Off/Reset].

<span id="page-71"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Aucun effet lorsque [Reset] est actionné. Évite tout reset d’alarme accidentel.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
<tr><td>[2]</td><td>Mot de passe</td><td>Évite tout démarrage non autorisé en mode Auto on. Si le paramètre 0-43 Touche [Reset] sur LCP est compris dans le menu rapide, définir le mot de passe au paramètre 0-65 Mot de passe menu personnel.</td></tr>
</table>
</div>

0-45 Touche [Drive Bypass] du LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est disponible que lorsqu’un VLT® Bypass Option MCB 114 est installé dans le variateur.

Appuyer sur [Off] et sélectionner [0] Désactivé pour éviter un arrêt accidentel du variateur. Appuyer sur [Off] et choisir [2] Mot de passe pour éviter tout bipasse non autorisé du variateur. Si le paramètre 0-45 Touche [Drive Bypass] du LCP est inclus dans le menu rapide, définir le mot de passe au paramètre 0-65 Mot de passe menu personnel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td>Désactive la touche.</td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
<tr><td>[2]</td><td>Mot de passe</td><td></td></tr>
</table>
</div>
