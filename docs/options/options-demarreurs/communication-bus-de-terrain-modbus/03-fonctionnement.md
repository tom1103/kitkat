# 3 Fonctionnement

## 3.1 Conditions préalables

La Modbus RTU Card doit être commandée par un client Modbus (comme un PLC) conforme aux spécifications du protocole Modbus. Pour un fonctionnement réussi, le client doit aussi prendre en charge toutes les fonctions et interfaces décrites dans ce manuel.

## 3.2 Configuration du maître

Pour une transmission Modbus standard 11 bits, configurer le maître avec 2 bits d'arrêt sans parité et 1 bit d'arrêt avec une parité paire ou impaire.

Pour une transmission 10 bits, configurer le maître avec 1 bit d'arrêt.

Dans tous les cas, la vitesse de transmission maître et l'adresse esclave doivent correspondre à celles définies aux _paramètres 12-1_ à _12-4_ .

L'intervalle d'interrogation des données doit être assez long pour permettre au module de répondre. Des intervalles d'interrogation courts peuvent être à l'origine d'un comportement incompatible ou incorrect, en particulier lors de la lecture de multiples registres. L'intervalle d'interrogation minimum recommandé est de 300 ms.

## 3.3 Configuration

### 3.3.1 Réglages du réseau Modbus

Régler les paramètres de communication réseau de la carte via le démarreur progressif. Pour savoir comment configurer le démarreur progressif, consulter le manuel d’utilisation du VLT<sup>®</sup> Soft Starter MCD 600.

**Tableau 1: Réglage des paramètres**

|**Paramètre**|**Nom du paramètre**|**Description**|
|---|---|---|
|_12-1_|_Modbus Address (Adresse Modbus)_|Définit l'adresse de réseau de Modbus RTU pour le démarreur progressif.|
|_12-2_|_Modbus Baud Rate (Vit. transmission_<br>_Modbus)_|Sélectionne la vitesse de transmission des communications de Modbus<br>RTU.|
|_12-3_|_Modbus Parity (Parité Modbus)_|Sélectionne la parité des communications de Modbus RTU.|
|_12-4_|_Modbus Timeout (Tempo. Modbus)_|Sélectionne la temporisation des communications de Modbus RTU.|
|||**REMARQUE**|

La Modbus RTU Card lit le réglage des paramètres de communication dans le démarreur progressif lorsque la puissance de commande est appliquée. Si des paramètres sont modifiés dans le démarreur progressif, effectuer un cycle de mise hors/sous tension de commande pour que les nouvelles valeurs prennent effet.

### 3.3.2 Activation du contrôle du réseau

Le démarreur progressif n'accepte les ordres provenant de la carte d'extension que si le _paramètre 1-1 Command Source (Source d'ordre)_ est réglé sur _Network (Réseau)_ .

<span id="page-8"></span>

![](_img/p0008-02.png){width=68px}

**REMARQUE**

Si l'entrée Reset est active, le démarreur progressif ne fonctionne pas. Si un commutateur Reset n'est pas requis, faire un pont entre les bornes RESET et COM+ du démarreur progressif.

## 3.4 Voyants indicateurs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État du voyant</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Éteint</td><td>Le démarreur progressif n'est pas sous tension.</td></tr>
<tr><td>Allumé</td><td>Communication active.</td></tr>
<tr><td>Clignote</td><td>Communication inactive.</td></tr>
</table>
</div>

**REMARQUE**

Si la communication est inactive, le démarreur progressif peut s'arrêter dans Network Communications (Communications réseau). Si le _paramètre 6-13 Network Communications (Communications réseau)_ est réglé sur _Soft Trip and Log (Arrêt progressif et enregistrement)_ ou _Trip Starter (Déclenchement démarreur)_ , le démarreur progressif nécessite un Reset.

<span id="page-9"></span>

![](_img/p0009-02.png){width=68px}
