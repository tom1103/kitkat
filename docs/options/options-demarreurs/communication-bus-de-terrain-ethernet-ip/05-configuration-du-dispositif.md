# 5 Configuration du dispositif

## 5.1 Aperçu de la configuration

Le module Ethernet/IP est configuré avec une adresse IP statique par défaut. Pour éviter un conflit d'adresse IP et pour garantir une utilisation réussie, connecter directement le module sur un ordinateur fixe ou portable pour configurer l'adresse IP avant toute connexion au réseau. Pour configurer l'adresse IP ou pour activer l'adressage BootP ou DHCP, utiliser le serveur Web embarqué.

5. Modifier les réglages nécessaires.

6. Cliquer sur Submit (envoyer) pour enregistrer les nouveaux réglages.

7. Si une invitation apparaît, saisir le nom d'utilisateur et le mot de passe.

   - 7a Nom d'utilisateur : danfoss

   - 7b Mot de passe : danfoss

**AVIS!**

**AVIS!**

**La LED d'erreur clignote lorsque le dispositif est connecté à l'alimentation mais pas à un réseau. La LED d'erreur clignote tout au long du processus de configuration.**

**Si une adresse IP est modifiée et que sa trace est perdue, utiliser l'outil de configuration des dispositifs Ethernet pour analyser le réseau et identifier le module.**

**AVIS!**

## 5.2 Serveur Web embarqué

Les attributs Ethernet/IP peuvent être configurés directement dans le module Ethernet/IP à l'aide du serveur Web embarqué.

**AVIS!**

**Le serveur Web n'accepte que les connexions issues du même domaine de sous-réseau.**

Pour configurer le dispositif à l'aide du serveur Web embarqué :

1. Fixer le module sur un démarreur progressif.

2. Connecter le port Ethernet 1 ou 2 du module au réseau.

3. Appliquer l'alimentation de commande au démarreur progressif.

4. Lancer un navigateur sur l'ordinateur et saisir l'adresse du dispositif suivie de /ipconfig. L'adresse par défaut d'un nouveau module Ethernet/IP est 192.168.1.2.

![](_img/p0012-25.png){width=285px}

**Illustration 5.1 Saisie des réglages réseau**

**En cas de modification du masque sous-réseau, le serveur ne peut pas communiquer avec le module une fois que les nouveaux réglages sont enregistrés.**

## 5.3 Outil de configuration des dispositifs Ethernet

Si l'adresse IP est inconnue ou si le masque sous-réseau du serveur Web ne correspond pas, utiliser l'outil de configuration des dispositifs Ethernet pour connecter le module Ethernet/IP.

Les modifications effectuées dans l'outil de configuration des dispositifs Ethernet ne peuvent pas être enregistrées de façon permanente dans le module et sont perdues lorsque l'alimentation de commande est allumée puis éteinte. Utiliser l'outil de configuration des dispositifs Ethernet pour modifier les réglages de l'adresse IP temporairement, puis utiliser la nouvelle adresse pour se connecter au module à l'aide du serveur Web embarqué afin d'enregistrer les réglages de façon permanente.

Télécharger l'outil de configuration des dispositifs Ethernet. Pour installer le logiciel, des droits d'administrateur sont requis sur l'ordinateur.

### Téléchargement de l'outil :

1. [Aller sur drives.danfoss.com/services/pc-tools pour](http://drives.danfoss.com/services/pc-tools) accéder à l'outil.

2. S'assurer de disposer de droits d'administrateur sur l'ordinateur avant de démarrer l'installation.

3. Accepter le contrat de licence d'utilisation.

4. Cliquer sur Yes (oui) dans la boîte de dialogue de contrôle du compte utilisateur.

<span id="page-13"></span>

**AVIS!**

**Si un pare-feu est activé sur l'ordinateur, ajouter l'outil dans la liste des programmes autorisés.**

**Configuration du dispositif à l'aide de l'outil de configuration des dispositifs Ethernet :**

1. Fixer le module sur un démarreur progressif.

6. Pour définir une adresse IP, cliquer sur Configure (configurer) et sélectionner Set IP address (définir l'adresse IP).

2. Connecter le port Ethernet 1 ou 2 du module au réseau.

3. Appliquer l'alimentation de commande au démarreur progressif.

4. Lancer l'outil de configuration des dispositifs Ethernet.

![](_img/p0013-12.png){width=292px}

**Illustration 5.4 Définition d'une adresse IP statique**

**Illustration 5.2 Démarrage de l'outil**

5. Cliquer sur Search Devices (chercher les dispositifs).

   - 5a Le logiciel recherche les dispositifs connectés.

![](_img/p0013-18.png){width=301px}

**Illustration 5.3 L'outil affiche les dispositif connectés**

<span id="page-14"></span>
