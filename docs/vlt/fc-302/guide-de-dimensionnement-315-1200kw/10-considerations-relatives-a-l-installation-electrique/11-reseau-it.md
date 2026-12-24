# 10.11 Réseau IT

### Alimentation secteur isolée de la terre

Si le variateur est alimenté par une source électrique isolée (réseau IT, triangle isolé de la terre ou triangle mis à la terre) ou un réseau TT/TN-S avec triangle mis à la terre, il est recommandé de désactiver le commutateur RFI via le paramétre 14-50 Filtre RFI sur le variateur et le paramétre 14-50 Filtre RFI sur le filtre. Pour plus de détails, voir la norme CEI 364-3. En position OFF, les condensateurs de filtrage entre le châssis et le circuit intermédiaire sont coupés pour éviter d'endommager le circuit intermédiaire et pour réduire les courants à effet de masse, selon la norme CEI 61800-3.

<span id="page-185"></span>

Si une performance CEM optimale est exigée, si des moteurs parallèles sont connectés ou si la longueur des câbles du moteur est supérieure à 25 m (82 pi), Danfoss recommande de régler le paramétre 14-50 Filtre RFI sur [Actif]. Voir aussi la Note applicative, VLT<sup>®</sup> sur réseau IT. Il est important d'utiliser des moniteurs d'isolement compatibles avec l'électronique de puissance (CEI 61557-8).

Danfoss ne recommande pas d'utiliser un contacteur de sortie pour les variateurs 525-690 V reliés à un réseau IT.
