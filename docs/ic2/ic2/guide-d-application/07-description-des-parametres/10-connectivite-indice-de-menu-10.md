# 7.10 Connectivité (indice de menu 10)

## 7.10.1 Réglages port FC (indice de menu 10.1)

#### P 10.1.1 Protocole

Sélectionner le protocole pour le port RS-485 intégré.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [FC]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>830</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>FC</td><td>Communication conforme au protocole FC.</td></tr>
<tr><td>2</td><td>Modbus RTU</td><td>Communication conforme au protocole Modbus RTU.</td></tr>
<tr><td>26</td><td>Modbus RTU FC 51 existant</td><td>Communication conforme au protocole Modbus RTU, et convertit les paramètres sélectionnés au format de VLT® Micro Drive FC 51.</td></tr>
</table>
</div>

#### P 10.1.2 Adresse

Entrer l’adresse du port RS-485. Plage, valide : 1-126 pour bus FC ou 1-247 pour Modbus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>(0-247)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>831</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 10.1.3 Vitesse de transmission

Choisir la vitesse de transmission du port RS-485.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 [9600]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>832</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>2400 bauds</td></tr>
<tr><td>1</td><td>4800 bauds</td></tr>
<tr><td>2</td><td>9600 bauds</td></tr>
<tr><td>3</td><td>19200 bauds</td></tr>
<tr><td>4</td><td>38400 bauds</td></tr>
<tr><td>5</td><td>57600 bauds</td></tr>
</table>
</div>

![](../_img/p0256-16.png){width=701px}

<span id="page-257"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>6</td><td>76800 bauds</td></tr>
<tr><td>7</td><td>115200 bauds</td></tr>
</table>
</div>

#### P 10.1.4 Parité/bits d’arrêt

Définit la parité et les bits d’arrêt du protocole à l’aide du port FC. Pour certains protocoles, les options ne sont pas toutes disponibles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Parité paire, 1 bit d’arrêt]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>833</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Parité paire, 1 bit d’arrêt</td></tr>
<tr><td>1</td><td>Parité impaire, 1 bit d’arrêt</td></tr>
<tr><td>2</td><td>Pas de parité, 1 bit d’arrêt</td></tr>
<tr><td>3</td><td>Pas de parité, 2 bits d’arrêt</td></tr>
</table>
</div>

#### P 10.1.5 Retard réponse max.

Spécifier le retard maximal autorisé entre la réception d’une demande et la transmission de la réponse. Si ce temps est dépassé, aucune réponse n’est envoyée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,100-10,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>836</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 10.1.6 Retard réponse min.

Spécifier un retard minimum entre la réception d’une demande et la transmission d’une réponse. Cela permet de surmonter les délais d’exécution du modem.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,010</td><td><strong>Type de paramètre :</strong></td><td>Plage (1-500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>835</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.10.2 Diagnostics du port FC (indice de menu 10.2)

#### P 10.2.1 Compt. message bus

Ce paramètre indique le nombre de télégrammes valides détectés sur le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>880</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0257-17.png){width=720px}

<span id="page-258"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 10.2.1 Compt.erreur bus

Ce paramètre indique le nombre de télégrammes avec erreurs (p. ex. erreur CRC) détectés sur le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>881</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 10.2.3 Compt.message suiveur

Ce paramètre indique le nombre de télégrammes valides envoyés au suiveur par le variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>882</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 10.2.4 Compt.erreur suiveur

Ce paramètre indique le nombre de télégrammes valides envoyés au suiveur par le variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>883</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 10.2.5 Mess. suiveurs envoyés

Ce paramètre indique le nombre de messages envoyés par le suiveur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>884</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 10.2.6 Erreurs tempo suiveur

Ce paramètre indique le nombre d’erreurs de temporisation du suiveur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-4294967295)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>885</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 10.2.7 Reset diagnostics port FC

Réinitialiser ts compteurs diagnostics port FC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-259"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>888</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de reset</td></tr>
<tr><td>1</td><td>Reset compteur</td></tr>
</table>
</div>

<span id="page-260"></span>
