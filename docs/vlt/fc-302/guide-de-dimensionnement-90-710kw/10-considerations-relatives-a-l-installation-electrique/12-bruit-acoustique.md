# 10.12 Bruit acoustique

Le bruit acoustique du variateur a 3 sources :

- Bobines du circuit intermédiaire CC.

- Ventilateurs internes.

- Inductance du filtre RFI.

Le Tableau 10.24 répertorie les valeurs de bruit acoustique typiques mesurées à une distance d’1 m (9 pi) de l’unité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille de boîtier</strong></th><th><strong>dBA à vitesse maximale du ventilateur</strong></th></tr>
<tr><td>D1h/D3h/D5h/D6h</td><td>73</td></tr>
<tr><td>D2h/D4h/D7h/D8h</td><td>75</td></tr>
<tr><td>E1h–E4h</td><td>80</td></tr>
</table>
</div>

**Tableau 10.24 Bruit acoustique**

Résultats des essais effectués conformément à ISO 3744 pour déterminer l’intensité des niveaux de bruit dans un environnement contrôlé. La tonalité du bruit a été quantifiée à des fins d’enregistrement de données techniques et de performances du matériel, conformément à ISO 1996-2 Annexe D.

Un nouvel algorithme de commande du ventilateur pour les boîtiers de tailles E1h-E4h améliore les performances sonores en permettant à l’opérateur de sélectionner différents modes de fonctionnement du ventilateur en fonction de conditions spécifiques. Voir le paramétre 30-50 Heat Sink Fan Mode pour plus d’informations.

L'auto-induction provoque un pic de tension du moteur UPIC avant de se stabiliser à un niveau déterminé par la tension présente dans le circuit intermédiaire. Le temps de montée et le pic de tension UPIC influencent tous deux la durée de vie du moteur. Un pic de tension trop élevé affecte particulièrement les moteurs dépourvus d'isolation de bobines entre phases. La longueur des câbles de moteur affecte le temps de montée et le pic de tension. Sur les câbles de moteur de faible longueur (quelques mètres), le temps de montée et le pic de tension sont plus faibles. Sur les câbles de moteur de grande longueur (100 m (328 pi)), le temps de montée et le pic de tension sont plus élevés.

Le pic de tension sur les bornes du moteur est causé par l'activation des IGBT. Le variateur est conforme aux exigences de la norme CEI 60034-25:2007 édition 2.0 concernant les moteurs conçus pour être contrôlés par des variateurs. Le variateur est également conforme à la norme CEI 60034-17:2006 édition 4 concernant les moteurs standard contrôlés par des variateurs.

### Gamme de forte puissance

Les puissances indiquées du Tableau 10.25 au Tableau 10.36 aux tensions secteur appropriées sont conformes aux exigences de la norme CEI 60034-17:2006 édition 4 en matière de moteurs standard contrôlés par des variateurs, de la norme CEI 60034-25:2007 édition 2.0 en matière de moteurs conçus pour être contrôlés par des variateurs et de NEMA MG 1-1998 Partie 31.4.4.2 pour les moteurs alimentés par onduleur. Les puissances indiquées du Tableau 10.25 au Tableau 10.36 ne satisfont pas aux exigences NEMA MG 1-1998 Partie 30.2.2.8 pour les moteurs à usage général.
