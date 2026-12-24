# 3 Configuration

## 3.1 Préparations

Importer le dernier fichier .gsd dans l'outil de configuration de maître. Ce fichier est disponible auprès du fournisseur à l'adresse www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/#tab-downloads.

Si le maître utilise des icônes d'affichage, 2 fichiers graphiques bitmap sont disponibles sur le site Web. SSPM_N.bmp indique le mode normal. SSPM_D.bmp indique le mode de diagnostic.

## 3.2 Adresse PROFIBUS

Régler l'adresse réseau pour la carte à l'aide du démarreur progressif ( _paramètre 12-7 PROFIBUS Address (Adresse PROFIBUS)_ ). Pour savoir comment configurer le démarreur progressif, consulter le manuel d’utilisation du VLT<sup>®</sup> Soft Starter MCD 600.

**REMARQUE**

La carte PROFIBUS lit l'adresse réseau dans le démarreur progressif lorsque la puissance de commande est appliquée. Si des paramètres sont modifiés dans le démarreur progressif, effectuer un cycle de mise hors/sous tension de commande pour que les nouvelles valeurs prennent effet.

## 3.3 Activation du contrôle du réseau

Le démarreur progressif n'accepte que les ordres provenant de la carte PROFIBUS si le _paramètre 1-1 Command Source (Source d'ordre)_ est réglé sur _Network (Réseau)_ .

**REMARQUE**

Si l'entrée Reset est active, le démarreur progressif ne fonctionne pas. Si un commutateur Reset n'est pas requis, faire un pont entre les bornes RESET et COM+ du démarreur progressif.

En cas de panne du réseau PROFIBUS, le dispositif quitte le mode d'échange de données après l'expiration de la période de temporisation de surveillance du réseau. Cette période de temporisation est réglée dans l'outil de configuration du maître.

Un paramètre Communication Timeout (Temporisation de communication) dans le fichier GSD définit le laps de temps entre cet événement et l'état d'arrêt forcé du démarreur progressif.

Régler le paramètre Communication Timeout (Temporisation de communication) dans le fichier GSD entre 0 et 100 s. Le réglage par défaut est de 10 s.

**REMARQUE**

Si le paramètre Communication Timeout (Temporisation de communication) est réglé sur 0, l'état actuel du démarreur progressif reste inchangé lors d'une panne de réseau. Cela permet de faire fonctionner le démarreur progressif à l'aide de la commande locale, mais ce n'est PAS un fonctionnement de sécurité.

<span id="page-8"></span>

![](_img/p0008-02.png){width=68px}
