# 2.7 Isolation galvanique

La norme PELV offre une protection grâce à une tension extrêmement basse. La protection contre l'électrocution est assurée lorsque l'alimentation électrique est de type PELV et que l'installation est réalisée selon les dispositions des réglementations locales et nationales concernant les alimentations PELV.

Toutes les bornes de commande et de relais 01-03 sont conformes à la PELV (Protective Extra Low Voltage). Cela ne s'applique pas aux unités sur trépied mis à la terre audessus de 400 V.

L'isolation galvanique est obtenue en respectant les exigences en matière d'isolation renforcée avec les lignes de fuite et les distances correspondantes. Ces exigences sont décrites dans la norme EN 61800-5-1.

Les composants qui forment l'isolation électrique, conformément à l'Illustration 2.28, répondent également aux exigences en matière d'isolation renforcée avec les essais correspondants décrits dans EN 61800-5-1. L'isolation galvanique PELV existe à 3 endroits (voir l'Illustration 2.28) :

Pour conserver l'isolation PELV, toutes les connexions réalisées sur les bornes de commande doivent être de type PELV, par exemple la thermistance doit être à isolation double/renforcée.

![](../_img/p0044-09.png){width=308px}

- 1 Alimentation (SMPS) pour carte de commande 2 Communication entre la carte de commande et la carte de puissance

- 3 Isolation entre les entrées STO et le circuit IGBT 4 Relais client

**Illustration 2.28 Isolation galvanique**

L'isolation galvanique fonctionnelle (a et b sur l'Illustration 2.28) est destinée à l'option de secours 24 V et à l'interface du bus standard RS485.

**AVERTISSEMENT**

**Avant tout contact avec les parties électriques, s'assurer que les autres entrées de tension, comme la répartition de charge (connexion de circuit intermédiaire CC) et le raccordement moteur en cas de sauvegarde cinétique, ont été déconnectées. Respecter le temps de décharge indiqué dans le chapitre Sécurité du Manuel d'utilisation du VLT**<sup>®</sup> **Midi Drive FC 280. Le non-respect de ces recommandations peut entraîner le décès ou des blessures graves.**
