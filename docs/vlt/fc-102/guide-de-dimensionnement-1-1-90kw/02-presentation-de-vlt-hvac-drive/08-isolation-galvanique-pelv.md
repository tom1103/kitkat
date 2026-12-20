# 2.10 Isolation galvanique (PELV)

## 2.10.1 PELV - Protective Extra Low Voltage

La norme PELV offre une protection grâce à une tension extrêmement basse. La protection contre l'électrocution est assurée lorsque l'alimentation électrique est de type PELV et que l'installation est réalisée selon les dispositions des réglementations locales et nationales concernant les alimentations PELV.

Toutes les bornes de commande et de relais 01-03/04-06 sont conformes à PELV (Protective Extra Low Voltage) à l'exception des unités au sol sur trépied au-dessus de 400 V.

L'isolation galvanique est obtenue en respectant les exigences en matière d'isolation renforcée avec les lignes de fuite et les distances correspondantes. Ces exigences sont décrites dans la norme EN 61800-5-1.

![](../_img/p0054-08.png){width=313px}

**Illustration 2.34 Isolation galvanique**

L'isolation galvanique fonctionnelle (a et b sur le schéma) est destinée à l'option de secours 24 V et à l'interface du bus standard RS-485.

**AVERTISSEMENT**

**Installation à haute altitude :**

Les composants qui forment l'isolation électrique décrite ci-dessous répondent également aux exigences en matière d'isolation renforcée avec les essais correspondants décrits dans EN 61800-5-1.

L'isolation galvanique PELV existe à six endroits (voir l'Illustration 2.34) :

Pour conserver l'isolation PELV, toutes les connexions réalisées sur les bornes de commande doivent être de type PELV : la thermistance doit être à isolation double/ renforcée.

1. Alimentation (SMPS), isolation du signal de UCC incluse, indiquant la tension du circuit intermédiaire CC.

2. Pilotage des IGBT par transformateurs d'impulsions/coupleurs optoélectroniques.

3. Transformateurs de courant.

4. Coupleur optoélectronique, module de freinage.

5. Courant d'appel interne, RFI et circuits de mesure de la température.

6. Relais personnalisés.

7. Frein mécanique.

**380-500 V, protections de types A, B et C : à des altitudes supérieures à 2000 m, contacter Danfoss en ce qui concerne la norme PELV. 525-690 V : à des altitudes supérieures à 2000 m, contacter Danfoss en ce qui concerne la norme PELV.**

**AVERTISSEMENT**

**Tout contact avec les pièces électriques, même après la mise hors tension de l'appareil, peut entraîner des blessures graves voire mortelles. Veiller également à déconnecter d'autres entrées de tension, par exemple la répartition de charge (connexion de circuit intermédiaire CC) et le raccordement du moteur en cas de sauvegarde cinétique. Avant de toucher une pièce électrique, patienter au moins le temps indiqué dans le Tableau 2.19.**

**Ce laps de temps peut être raccourci uniquement si les indications portées sur la plaque signalétique de l'unité spécifique le permettent.**
