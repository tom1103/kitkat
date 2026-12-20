# 5 Configuration du dispositif

Pour configurer les attributs de manière permanente dans le module PROFINET, utiliser l'outil de configuration des dispositifs Ethernet et décocher la case Store settings temporary (enregistrer les réglages temporairement).

**AVIS!**

**La LED d'erreur clignote lorsque le dispositif est connecté à l'alimentation mais pas à un réseau. La LED d'erreur clignote tout au long du processus de configuration.**

- 5.1 Outil de configuration des dispositifs Ethernet

### Téléchargement de l'outil :

1. [Aller sur drives.danfoss.com/downloads/pc-tools/](http://drives.danfoss.com/downloads/pc-tools/) pour accéder à l'outil.

2. S'assurer de disposer de droits d'administrateur sur l'ordinateur avant de démarrer l'installation.

3. Accepter le contrat de licence d'utilisation.

4. Cliquer sur Yes (oui) dans la boîte de dialogue de contrôle du compte utilisateur.

**Configuration du dispositif à l'aide de l'outil de configuration des dispositifs Ethernet :**

1. Fixer le module sur un démarreur progressif.

2. Connecter le port Ethernet 1 ou 2 du module au réseau.

3. Appliquer l'alimentation de commande au démarreur progressif.

4. Lancer l'outil de configuration des dispositifs Ethernet.

5. Dans Options ⇒ Protocoles, sélectionner DCP et désélectionner NetIdent.

![](_img/p0013-19.png){width=308px}

6. Cliquer sur Search Devices (chercher les dispositifs).

   - 6a Le logiciel recherche les dispositifs connectés.

![](_img/p0013-22.png){width=306px}

**Illustration 5.2 L'outil affiche les dispositifs connectés**

7. Pour définir une adresse IP statique, cliquer sur Configure (configurer) et sélectionner Set IP address (définir l'adresse IP).

**AVIS!**

**Pour configurer les attributs de manière permanente, décocher la case Store settings temporary (enregistrer les réglages temporairement).**

![](_img/p0013-27.png){width=282px}

![](_img/p0013-28.png){width=7px}

**Illustration 5.3 Définition d'une adresse IP statique**

**Illustration 5.1 Démarrage de l'outil**

<span id="page-14"></span>

8. Pour configurer un nom de dispositif, cliquer sur Configure (configurer) puis sélectionner Device Name (nom du dispositif).

![](_img/p0014-04.png){width=294px}

![](_img/p0014-05.png){width=8px}

**Illustration 5.4 Configuration d'un nom de dispositif**

<span id="page-15"></span>
