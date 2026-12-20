# 10.14 Conditions dU/dt

**AVIS!**

**Pour éviter le vieillissement prématuré des moteurs non prévus pour l'exploitation d'un variateur, par exemple les moteurs sans papier d'isolation de phase ou autre renforcement d'isolation, Danfoss recommande vivement de placer un filtre dU/dt ou un filtre sinus à la sortie du variateur. Pour plus d'informations sur les filtres dU/dt et sinus, se reporter au manuel de configuration des filtres de sortie.**

Quand un transistor est activé dans le pont de l'onduleur, la tension appliquée au moteur augmente selon un rapport dU/dt dépendant :

- du câble du moteur (type, section, longueur, blindage ou non) ;

- de l'inductance.

L'auto-induction provoque un pic de tension moteur UPIC avant de se stabiliser à un niveau déterminé par la tension présente dans le circuit intermédiaire. Le temps de montée et le pic de tension UPIC influencent tous deux la durée de vie du moteur. Un pic de tension trop élevé affecte particulièrement les moteurs dépourvus d'isolation de bobines entre phases. La longueur des câbles de moteur affecte le temps de montée et le pic de tension. Par exemple, sur les câbles de moteur de faible longueur (quelques mètres), le temps de montée et le pic de tension sont plus faibles. Sur les câbles de moteur de grande longueur (100 m (328 pi)), le temps de montée et le pic de tension sont plus élevés.

L'activation des IGBT cause le pic de tension sur les bornes du moteur. Le variateur est conforme aux exigences de la norme CEI 60034-25 concernant les moteurs conçus pour être contrôlés par des variateurs. Le variateur est également conforme à la norme CEI 60034-17 concernant les moteurs standard contrôlés par des variateurs.

### Gamme de forte puissance

Les puissances indiquées dans le Tableau 10.39 et dans le Tableau 10.40 aux tensions secteur appropriées sont conformes aux exigences de la norme CEI 60034-17 concernant les moteurs standard contrôlés par des variateurs, de la norme CEI 60034-25 concernant les moteurs conçus pour être contrôlés par des variateurs et de NEMA MG 1-1998 Partie 31.4.4.2 pour les moteurs alimentés par onduleur. Les puissances indiquées dans le Tableau 10.39 et dans le Tableau 10.40 ne satisfont pas aux exigences NEMA MG 1-1998 Partie 30.2.2.8 pour les moteurs à usage général.

<span id="page-187"></span>
