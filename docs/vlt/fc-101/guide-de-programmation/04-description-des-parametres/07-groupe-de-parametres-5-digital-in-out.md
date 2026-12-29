# 4.7 Groupe de paramètres 5- Digital In/Out

## 4.7.1 5-0* Digital I/O mode

Paramètres de configuration du mode E/S (NPN ou PNP) et du choix entre entrée ou sortie.

#### 5-00 Digital Input Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] PNP</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Régler sur le mode NPN ou PNP pour les entrées digitales 18, 19 et 27.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>PNP</td><td>Action sur les impulsions directionnelles positives (0). Les systèmes PNP sont ramenés à la terre (GND).</td></tr>
<tr><td>[1]</td><td>NPN</td><td>Action sur les impulsions directionnelles négatives (1). Les systèmes NPN sont réglés sur +24 V en interne dans le variateur.</td></tr>
</table>
</div>

#### 5-03 Digital Input 29 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] PNP</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Régler sur le mode NPN ou PNP pour l’entrée digitale 29.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>PNP</td><td>Régler sur le mode PNP pour les entrées digitales 29.</td></tr>
<tr><td>[1]</td><td>NPN</td><td>Régler sur le mode NPN pour les entrées digitales 29.</td></tr>
</table>
</div>

## 4.7.2 5-1* Digital Inputs

Paramètres de configuration des fonctions d’entrée aux bornes d’entrée. Les entrées digitales permettent de sélectionner diverses fonctions du variateur.

**Tableau 11: Référence prédéfinie sélectionnée (** paramètre 3-10 Preset Reference **)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Référence prédéfinie sélectionnée :</strong></th><th><strong>Référence prédéfinie bit 2</strong></th><th><strong>Référence prédéfinie bit 1</strong></th><th><strong>Référence prédéfinie bit 0</strong></th></tr>
<tr><td>Référence prédéfinie 0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Référence prédéfinie 1</td><td>0</td><td>0</td><td>1</td></tr>
</table>
</div>

<span id="page-81"></span>

**Tableau 11: Référence prédéfinie sélectionnée (** paramètre 3-10 Preset Reference **) - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Référence prédéfinie sélectionnée :</strong></th><th><strong>Référence prédéfinie bit 2</strong></th><th><strong>Référence prédéfinie bit 1</strong></th><th><strong>Référence prédéfinie bit 0</strong></th></tr>
<tr><td>Référence prédéfinie 2</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>Référence prédéfinie 3</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>Référence prédéfinie 4</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td>Référence prédéfinie 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>Référence prédéfinie 6</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Référence prédéfinie 7</td><td>1</td><td>1</td><td>1</td></tr>
</table>
</div>

**Tableau 12: Référence prédéfinie de mode incendie multiple sélectionnée (** paramètre 24-08 Mul FM Preset Reference **)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Référence prédéfinie de</strong><br><strong>mode incendie multiple sélectionnée :</strong></th><th><strong>Référence de mode incendie bit 2</strong></th><th><strong>Référence de mode incendie bit 1</strong></th><th><strong>Référence de mode incendie bit 0</strong></th></tr>
<tr><td>Réf. prédéf. mode incendie 0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Réf. prédéf. mode incendie 1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>Réf. prédéf. mode incendie 2</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>Réf. prédéf. mode incendie 3</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>Réf. prédéf. mode incendie 4</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td>Réf. prédéf. mode incendie 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>Réf. prédéf. mode incendie 6</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Réf. prédéf. mode incendie 7</td><td>1</td><td>1</td><td>1</td></tr>
</table>
</div>

#### 5-10 Terminal 18 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[8] Start</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 18.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées peuvent être réinitialisées.</td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td>Laisser le moteur en fonctionnement libre. Logique 0=&gt;arrêt en roue libre.</td></tr>
<tr><td>[3]</td><td>Coast and reset inverse</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre et réinitialise. Logique 0=&gt;arrêt en roue libre et reset.</td></tr>
</table>
</div>

<span id="page-82"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini au paramètre 3-81 Quick Stop Ramp Time. Après la rampe de décélération, l’arbre se trouve en fonctionnement libre.</td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps, voir le paramètre 2-01 DC Brake Current. La fonction est uniquement active lorsque le paramètre 2-02 DC Braking Time est différent de 0. Cette sélection est impossible lorsque le paramètre 1-10 Motor Construction est réglé sur [1] PM non-salient SPM.</td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td>Génère la fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction du temps de rampe sélectionné.</td></tr>
<tr><td>[7]</td><td>External Interlock</td><td>Présente la même fonction que Coast stop, inverse, mais External interlock génère le message d’alarme external fault sur l’affichage lorsque la borne programmée pour Coast inverse est la logique 0. En cas de programmation pour verrouillage externe, le message d’alarme est aussi actif via les sorties digitales et les sorties relais. Si le problème à l’origine du verrouillage externe est corrigé, l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un bus de terrain ou de la touche [Reset].</td></tr>
<tr><td>[8]*</td><td>Start</td><td>Sélectionner le démarrage pour une commande de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale 18 par défaut).</td></tr>
<tr><td>[9]</td><td>Latched start</td><td>Si une impulsion est appliquée pendant au moins 2 ms, le moteur démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.</td></tr>
<tr><td>[10]</td><td>Reversing</td><td>Changer le sens de rotation de l’arbre moteur. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner [2] Both directions au paramètre 4-10 Motor Speed Direction. 0 = normal, 1 = reversing.</td></tr>
<tr><td>[11]</td><td>Start reversing</td><td>À utiliser pour un démarrage/arrêt et pour l’inversion au même moment. Aucun signal sur [8] Start n’est autorisé en même temps. 0 = stop, 1 = start reversing.</td></tr>
<tr><td>[14]</td><td>Jog</td><td>Utilisé pour activer la fréquence de jogging. Voir le paramètre 3-11 Jog Speed [Hz]. (Entrée digitale 29 par défaut).</td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
</table>
</div>

<span id="page-83"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[19]</td><td>Freeze reference</td><td>Geler la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et le paramètre 3-52 Ramp 2 Ramp Down Time) dans la plage paramètre 3-02 Minimum Reference - paramètre 3-03 Maximum Reference.</td></tr>
<tr><td>[20]</td><td>Freeze output</td><td>Gèle la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération et la décélération puissent être utilisées. En cas d’utilisation de l’accélération/décélération, le changement de vitesse suit toujours la rampe 2.</td></tr>
<tr><td>[21]</td><td>Speed up</td><td>Pour contrôler de manière numérique l’accélération et la décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output. Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est activée pendant plus de 400 ms, la référence résultante accélère conformément à la rampe 1 du paramètre 3-41 Ramp 1 Ramp Up Time.</td></tr>
<tr><td>[22]</td><td>Speed down</td><td>Identique à [21] Speed up, mais la référence diminue.</td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td>Sélectionne l’un des deux process. Régler le paramètre 0-10 Active Set-up sur [9] Multi Set-up.</td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td>Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne rampe 1, alors que le niveau logique 1 sélectionne rampe 2.</td></tr>
<tr><td>[37]</td><td>Fire Mode</td><td>L’application d’un signal active le variateur en mode incendie et toutes les autres commandes sont ignorées. Voir le groupe de paramètres 24-0* Fire Mode.</td></tr>
</table>
</div>

<span id="page-84"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[52]</td><td>Run permissive</td><td>La borne d’entrée, pour laquelle l’autorisation de marche est programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche présente une fonction logique ET en rapport avec la borne programmée pour [8] Start, [14] Jog, ou [20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur puisse démarrer. Si l’autorisation de marche est programmée sur plusieurs bornes, elle ne doit être de niveau logique 1 que sur l’une des bornes pour pouvoir exécuter la fonction. L’autorisation de marche n’affecte pas le signal de sortie digitale de demande de marche ([8] Start, [14] Jog, ou [20] Freeze Output) programmé au groupe de paramètres 5-3* Digital Outputs, ou au groupe de paramètres 5-4* Relays.<br><strong>REMARQUE</strong><br>Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique Run Requested, Jog Requested, ou Freeze Requested.</td></tr>
<tr><td>[53]</td><td>Hand start</td><td>L’application d’un signal place le variateur en mode Hand on comme si la touche [Hand On] était enfoncée, et une commande d’arrêt normale est annulée. En cas de déconnexion du signal, le moteur s’arrête. Pour que les autres commandes de démarrage soient valides, attribuer une autre entrée digitale à Auto Start et appliquer un signal. Les touches [Hand On] et [Auto On] n’ont aucune incidence. La touche [Off] annule Hand Start et Auto Start. Appuyer sur [Hand On] ou [Auto On] pour réactiver Hand Start et Auto Start. En l’absence de signal sur Hand Start ou Auto Start, le moteur s’arrête même si une commande de démarrage normale a été appliquée. Si un signal est appliqué à la fois à Hand Start et Auto Start, la fonction activée est Auto Start.</td></tr>
<tr><td>[54]</td><td>Auto start</td><td>L’application d’un signal place le variateur en mode Auto comme si la touche [Auto On] était enfoncée. Voir également [53] Hand Start.</td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>[101]</td><td>Sleep</td><td>L’application d’un signal place le variateur en mode veille.</td></tr>
<tr><td>[190]</td><td>Fire Mode Ref Bit 0</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[191]</td><td>Fire mode ref bit 1</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
</table>
</div>

![](../_img/p0084-02.png){width=705px}

<span id="page-85"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[192]</td><td>Fire Mode Ref Bit 2</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[197]</td><td>Ref.source 1/2 selection</td><td>Sélectionner le paramètre 3-15 Reference 1 Source ou le paramètre 3-16 Reference 2 Source en tant que référence externe.</td></tr>
</table>
</div>

#### 5-11 Terminal 19 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No operation</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 19.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées peuvent être réinitialisées.</td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td>Laisser le moteur en fonctionnement libre. Logique 0=&gt;arrêt en roue libre.</td></tr>
<tr><td>[3]</td><td>Coast and reset inverse</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre et réinitialise le variateur. Logique 0=&gt;arrêt en roue libre et reset.</td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini au paramètre 3-81 Quick Stop Ramp Time. Après la rampe de décélération, l’arbre se trouve en fonctionnement libre.</td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps, voir le paramètre 2-01 DC Brake Current. La fonction est uniquement active lorsque le paramètre 2-02 DC Braking Time est différent de 0. Cette sélection est impossible lorsque le paramètre 1-10 Motor Construction est réglé sur [1] PM non-salient SPM.</td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td>Génère la fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction du temps de rampe sélectionné.</td></tr>
<tr><td>[7]</td><td>External Interlock</td><td>Présente la même fonction que Coast stop, inverse, mais External interlock génère le message d’alarme external fault sur l’affichage lorsque la borne programmée pour Coast inverse est la logique 0. En cas de programmation pour verrouillage externe, le message d’alarme est aussi actif via les sorties digitales et les sorties relais. Si le problème à l’origine du verrouillage externe est corrigé, l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un bus de terrain ou de la touche [Reset].</td></tr>
</table>
</div>

<span id="page-86"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[8]*</td><td>Start</td><td>Sélectionner le démarrage pour une commande de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale 18 par défaut).</td></tr>
<tr><td>[9]</td><td>Latched start</td><td>Si une impulsion est appliquée pendant au moins 2 ms, le moteur démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.</td></tr>
<tr><td>[10]</td><td>Reversing</td><td>Changer le sens de rotation de l’arbre moteur. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner [2] Both directions au paramètre 4-10 Motor Speed Direction. 0 = normal, 1 = reversing.</td></tr>
<tr><td>[11]</td><td>Start reversing</td><td>À utiliser pour un démarrage/arrêt et pour l’inversion au même moment. Aucun signal sur [8] Start n’est autorisé en même temps. 0 = stop, 1 = start reversing.</td></tr>
<tr><td>[14]</td><td>Jog</td><td>Utilisé pour activer la fréquence de jogging. Voir le paramètre 3-11 Jog Speed [Hz]. (Entrée digitale 29 par défaut).</td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[19]</td><td>Freeze reference</td><td>Geler la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et le paramètre 3-52 Ramp 2 Ramp Down Time) dans la plage paramètre 3-02 Minimum Reference - paramètre 3-03 Maximum Reference.</td></tr>
<tr><td>[20]</td><td>Freeze output</td><td>Gèle la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération et la décélération puissent être utilisées. En cas d’utilisation de l’accélération/décélération, le changement de vitesse suit toujours la rampe 2.</td></tr>
<tr><td>[21]</td><td>Speed up</td><td>Pour contrôler de manière numérique l’accélération et la décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output. Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est activée pendant plus de 400 ms, la référence résultante accélère conformément à la rampe 1 du paramètre 3-41 Ramp 1 Ramp Up Time.</td></tr>
<tr><td>[22]</td><td>Speed down</td><td>Identique à [21] Speed up, mais la référence diminue.</td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td>Sélectionne l’un des deux process. Régler le paramètre 0-10 Active Set-up sur [9] Multi Set-up.</td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td>Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne rampe 1, alors que le niveau logique 1 sélectionne rampe 2.</td></tr>
</table>
</div>

<span id="page-87"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[37]</td><td>Fire Mode</td><td>L’application d’un signal active le variateur en mode incendie et toutes les autres commandes sont ignorées. Voir le groupe de paramètres 24-0* Fire Mode.</td></tr>
<tr><td>[52]</td><td>Run permissive</td><td>La borne d’entrée, pour laquelle l’autorisation de marche est programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche présente une fonction logique ET en rapport avec la borne programmée pour [8] Start, [14] Jog, ou [20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur puisse démarrer. Si l’autorisation de marche est programmée sur plusieurs bornes, elle ne doit être de niveau logique 1 que sur l’une des bornes pour pouvoir exécuter la fonction. L’autorisation de marche n’affecte pas le signal de sortie digitale de demande de marche ([8] Start, [14] Jog, ou [20] Freeze Output) programmé au groupe de paramètres 5-3* Digital Outputs, ou au groupe de paramètres 5-4* Relays.<br><strong>REMARQUE</strong><br>Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique Run Requested, Jog Requested, ou Freeze Requested.</td></tr>
<tr><td>[53]</td><td>Hand start</td><td>L’application d’un signal place le variateur en mode Hand on comme si la touche [Hand On] était enfoncée, et une commande d’arrêt normale est annulée. En cas de déconnexion du signal, le moteur s’arrête. Pour que les autres commandes de démarrage soient valides, attribuer une autre entrée digitale à Auto Start et appliquer un signal. Les touches [Hand On] et [Auto On] n’ont aucune incidence. La touche [Off] annule Hand Start et Auto Start. Appuyer sur [Hand On] ou [Auto On] pour réactiver Hand Start et Auto Start. En l’absence de signal sur Hand Start ou Auto Start, le moteur s’arrête même si une commande de démarrage normale a été appliquée. Si un signal est appliqué à la fois à Hand Start et Auto Start, la fonction activée est Auto Start.</td></tr>
<tr><td>[54]</td><td>Auto start</td><td>L’application d’un signal place le variateur en mode Auto comme si la touche [Auto On] était enfoncée. Voir également [53] Hand Start.</td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>[101]</td><td>Sleep</td><td>L’application d’un signal place le variateur en mode veille.</td></tr>
<tr><td>[190]</td><td>Fire Mode Ref Bit 0</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
</table>
</div>

![](../_img/p0087-02.png){width=705px}

<span id="page-88"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[191]</td><td>Fire mode ref bit 1</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[192]</td><td>Fire Mode Ref Bit 2</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[197]</td><td>Ref.source 1/2 selection</td><td>Sélectionner le paramètre 3-15 Reference 1 Source ou le paramètre 3-16 Reference 2 Source en tant que référence externe.</td></tr>
</table>
</div>

#### 5-12 Terminal 27 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2] Coast inverse</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 27.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées peuvent être réinitialisées.</td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td>Laisser le moteur en fonctionnement libre. Logique 0=&gt;arrêt en roue libre.</td></tr>
<tr><td>[3]</td><td>Coast and reset inverse</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre et réinitialise le variateur. Logique 0=&gt;arrêt en roue libre et reset.</td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini au paramètre 3-81 Quick Stop Ramp Time. Après la rampe de décélération, l’arbre se trouve en fonctionnement libre.</td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps, voir le paramètre 2-01 DC Brake Current. La fonction est uniquement active lorsque le paramètre 2-02 DC Braking Time est différent de 0. Cette sélection est impossible lorsque le paramètre 1-10 Motor Construction est réglé sur [1] PM non-salient SPM.</td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td>Génère la fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction du temps de rampe sélectionné.</td></tr>
<tr><td>[7]</td><td>External Interlock</td><td>Présente la même fonction que Coast stop, inverse, mais External interlock génère le message d’alarme external fault sur l’affichage lorsque la borne programmée pour Coast inverse est la logique 0. En cas de programmation pour verrouillage externe, le message d’alarme est aussi actif via les sorties digitales et les sorties relais. Si le problème à l’origine du verrouillage externe est corrigé, l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un bus de terrain ou de la touche [Reset].</td></tr>
</table>
</div>

<span id="page-89"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[8]*</td><td>Start</td><td>Sélectionner le démarrage pour une commande de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale 18 par défaut).</td></tr>
<tr><td>[9]</td><td>Latched start</td><td>Si une impulsion est appliquée pendant au moins 2 ms, le moteur démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.</td></tr>
<tr><td>[10]</td><td>Reversing</td><td>Changer le sens de rotation de l’arbre moteur. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner [2] Both directions au paramètre 4-10 Motor Speed Direction. 0 = normal, 1 = reversing.</td></tr>
<tr><td>[11]</td><td>Start reversing</td><td>À utiliser pour un démarrage/arrêt et pour l’inversion au même moment. Aucun signal sur [8] Start n’est autorisé en même temps. 0 = stop, 1 = start reversing.</td></tr>
<tr><td>[14]</td><td>Jog</td><td>Utilisé pour activer la fréquence de jogging. Voir le paramètre 3-11 Jog Speed [Hz]. (Entrée digitale 29 par défaut).</td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[19]</td><td>Freeze reference</td><td>Geler la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et le paramètre 3-52 Ramp 2 Ramp Down Time) dans la plage paramètre 3-02 Minimum Reference - paramètre 3-03 Maximum Reference.</td></tr>
<tr><td>[20]</td><td>Freeze output</td><td>Gèle la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération et la décélération puissent être utilisées. En cas d’utilisation de l’accélération/décélération, le changement de vitesse suit toujours la rampe 2.</td></tr>
<tr><td>[21]</td><td>Speed up</td><td>Pour contrôler de manière numérique l’accélération et la décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output. Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est activée pendant plus de 400 ms, la référence résultante accélère conformément à la rampe 1 du paramètre 3-41 Ramp 1 Ramp Up Time.</td></tr>
<tr><td>[22]</td><td>Speed down</td><td>Identique à [21] Speed up, mais la référence diminue.</td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td>Sélectionne l’un des deux process. Régler le paramètre 0-10 Active Set-up sur multi setup.</td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td>Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne rampe 1, alors que le niveau logique 1 sélectionne rampe 2.</td></tr>
</table>
</div>

<span id="page-90"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[37]</td><td>Fire Mode</td><td>L’application d’un signal active le variateur en mode incendie et toutes les autres commandes sont ignorées. Voir le groupe de paramètres 24-0* Fire Mode.</td></tr>
<tr><td>[52]</td><td>Run permissive</td><td>La borne d’entrée, pour laquelle l’autorisation de marche est programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche présente une fonction logique ET en rapport avec la borne programmée pour [8] Start, [14] Jog, ou [20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur puisse démarrer. Si l’autorisation de marche est programmée sur plusieurs bornes, elle ne doit être de niveau logique 1 que sur l’une des bornes pour pouvoir exécuter la fonction. L’autorisation de marche n’affecte pas le signal de sortie digitale de demande de marche ([8] Start, [14] Jog, ou [20] Freeze Output) programmé au groupe de paramètres 5-3* Digital Outputs, ou au groupe de paramètres 5-4* Relays.<br><strong>REMARQUE</strong><br>Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique Run Requested, Jog Requested, ou Freeze Requested.</td></tr>
<tr><td>[53]</td><td>Hand start</td><td>L’application d’un signal place le variateur en mode Hand on comme si la touche [Hand On] était enfoncée, et une commande d’arrêt normale est annulée. En cas de déconnexion du signal, le moteur s’arrête. Pour que les autres commandes de démarrage soient valides, attribuer une autre entrée digitale à Auto Start et appliquer un signal. Les touches [Hand On] et [Auto On] n’ont aucune incidence. La touche [Off] annule Hand Start et Auto Start. Appuyer sur [Hand On] ou [Auto On] pour réactiver Hand Start et Auto Start. En l’absence de signal sur Hand Start ou Auto Start, le moteur s’arrête même si une commande de démarrage normale a été appliquée. Si un signal est appliqué à la fois à Hand Start et Auto Start, la fonction activée est Auto Start.</td></tr>
<tr><td>[54]</td><td>Auto start</td><td>L’application d’un signal place le variateur en mode Auto comme si la touche [Auto On] était enfoncée. Voir également [53] Hand Start.</td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>[101]</td><td>Sleep</td><td>L’application d’un signal place le variateur en mode veille.</td></tr>
<tr><td>[190]</td><td>Fire Mode Ref Bit 0</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
</table>
</div>

![](../_img/p0090-02.png){width=705px}

<span id="page-91"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[191]</td><td>Fire mode ref bit 1</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[192]</td><td>Fire Mode Ref Bit 2</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[197]</td><td>Ref.source 1/2 selection</td><td>Sélectionner le paramètre 3-15 Reference 1 Source ou le paramètre 3-16 Reference 2 Source en tant que référence externe.</td></tr>
</table>
</div>

#### 5-13 Terminal 29 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[14] Jog</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Paramètre de configuration de la fonction d’entrée de la borne d’entrée 29.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Pas de réaction aux signaux transmis à la borne.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Réinitialiser après un arrêt/une alarme. Les alarmes verrouillées peuvent être réinitialisées.</td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td>Laisser le moteur en fonctionnement libre. Logique 0=&gt;arrêt en roue libre.</td></tr>
<tr><td>[3]</td><td>Coast and reset inverse</td><td>Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur en fonctionnement libre et réinitialise le variateur. Logique 0=&gt;arrêt en roue libre et reset.</td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td>Entrée inversée (NF). Génère un arrêt en fonction du temps<br>de rampe d’arrêt rapide défini au paramètre 3-81 Quick Stop Ramp Time. Après la rampe de décélération, l’arbre se trouve en fonctionnement libre.</td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td>Entrée inversée pour freinage par injection de courant continu (NF). Arrête le moteur par injection de courant CC durant un certain temps, voir le paramètre 2-01 DC Brake Current. La fonction est uniquement active lorsque le paramètre 2-02 DC Braking Time est différent de 0. Cette sélection est impossible lorsque le paramètre 1-10 Motor Construction est réglé sur [1] PM non-salient SPM.</td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td>Génère la fonction d’arrêt lorsque la borne sélectionnée passe du niveau logique 1 à 0 (non verrouillé). L’arrêt est réalisé en fonction du temps de rampe sélectionné.</td></tr>
<tr><td>[7]</td><td>External Interlock</td><td>Présente la même fonction que Coast stop, inverse, mais External interlock génère le message d’alarme external fault sur l’affichage lorsque la borne programmée pour Coast inverse est la logique 0. En cas de programmation pour verrouillage externe, le message d’alarme est aussi actif via les sorties digitales et les sorties relais. Si le problème à l’origine du verrouillage externe est corrigé, l’alarme peut être réinitialisée à l’aide d’une entrée digitale, d’un bus de terrain ou de la touche [Reset].</td></tr>
</table>
</div>

<span id="page-92"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[8]*</td><td>Start</td><td>Sélectionner le démarrage pour une commande de démarrage/d’arrêt. Logique 1 = démarrage, logique 0 = arrêt. (Entrée digitale 18 par défaut).</td></tr>
<tr><td>[9]</td><td>Latched start</td><td>Si une impulsion est appliquée pendant au moins 2 ms, le moteur démarre. Le moteur s’arrête lorsqu’arrêt NF est activé.</td></tr>
<tr><td>[10]</td><td>Reversing</td><td>Changer le sens de rotation de l’arbre moteur. Le signal d’inversion change seulement le sens de rotation. Il n’active pas la fonction au démarrage. Sélectionner [2] Both directions au paramètre 4-10 Motor Speed Direction. 0 = normal, 1 = reversing.</td></tr>
<tr><td>[11]</td><td>Start reversing</td><td>À utiliser pour un démarrage/arrêt et pour l’inversion au même moment. Aucun signal sur [8] Start n’est autorisé en même temps. 0 = stop, 1 = start reversing.</td></tr>
<tr><td>[14]</td><td>Jog</td><td>Utilisé pour activer la fréquence de jogging. Voir le paramètre 3-11 Jog Speed [Hz]. (Entrée digitale 29 par défaut).</td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td>Permet de choisir l’une des huit références prédéfinies, conformément au Tableau 11.</td></tr>
<tr><td>[19]</td><td>Freeze reference</td><td>Geler la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération<br>et la décélération puissent être utilisées. En cas d’utilisation<br>de l’accélération/décélération, un changement de vitesse suit toujours la rampe 2 (paramètre 3-51 Ramp 2 Ramp Up Time<br>et le paramètre 3-52 Ramp 2 Ramp Down Time) dans la plage paramètre 3-02 Minimum Reference - paramètre 3-03 Maximum Reference.</td></tr>
<tr><td>[20]</td><td>Freeze output</td><td>Gèle la référence réelle. La référence gelée représente maintenant le point activé/la condition afin que l’accélération et la décélération puissent être utilisées. En cas d’utilisation de l’accélération/décélération, le changement de vitesse suit toujours la rampe 2.</td></tr>
<tr><td>[21]</td><td>Speed up</td><td>Pour contrôler de manière numérique l’accélération et la décélération (potentiomètre moteur). Pour activer cette<br>fonction, sélectionner Freeze reference ou Freeze output. Lorsque l’accélération est activée pendant moins de 400 ms,<br>la référence résultante augmente de 0,1 %. Si l’accélération est activée pendant plus de 400 ms, la référence résultante accélère conformément à la rampe 1 du paramètre 3-41 Ramp 1 Ramp Up Time.</td></tr>
<tr><td>[22]</td><td>Speed down</td><td>Identique à [21] Speed up, mais la référence diminue.</td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td>Sélectionne l’un des deux process. Régler le paramètre 0-10 Active Set-up sur multi setup.</td></tr>
</table>
</div>

<span id="page-93"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[32]</td><td>Pulse input</td><td>Sélectionner Entrée impulsions si l’on utilise une séquence d’impulsions comme référence ou signal de retour. La mise à l’échelle est effectuée via le groupe de paramètres 5-5* Pulse Input. Disponible uniquement pour la borne 29.</td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td>Sélectionner la rampe à utiliser. Le niveau logique 0 sélectionne rampe 1, alors que le niveau logique 1 sélectionne rampe 2.</td></tr>
<tr><td>[37]</td><td>Fire Mode</td><td>L’application d’un signal active le variateur en mode incendie et toutes les autres commandes sont ignorées. Voir le groupe de paramètres 24-0* Fire Mode.</td></tr>
<tr><td>[52]</td><td>Run permissive</td><td>La borne d’entrée, pour laquelle l’autorisation de marche est programmée, doit être de logique 1 pour qu’une commande<br>de démarrage puisse être acceptée. L’autorisation de marche présente une fonction logique ET en rapport avec la borne programmée pour [8] Start, [14] Jog, ou [20] Freeze Output.<br>Les deux conditions doivent être remplies pour que le moteur puisse démarrer. Si l’autorisation de marche est programmée sur plusieurs bornes, elle ne doit être de niveau logique 1 que sur l’une des bornes pour pouvoir exécuter la fonction. L’autorisation de marche n’affecte pas le signal de sortie digitale de demande de marche ([8] Start, [14] Jog, ou [20] Freeze Output) programmé au groupe de paramètres 5-3* Digital Outputs, ou au groupe de paramètres 5-4* Relays.<br><strong>REMARQUE</strong><br>Si aucun signal d’autorisation de marche n’est appliqué<br>mais qu’une commande de fonctionnement, jogging ou<br>gel est activée, la ligne d’état de l’affichage indique Run Requested, Jog Requested, ou Freeze Requested.</td></tr>
<tr><td>[53]</td><td>Hand start</td><td>L’application d’un signal place le variateur en mode Hand on comme si la touche [Hand On] était enfoncée, et une commande d’arrêt normale est annulée. En cas de déconnexion du signal, le moteur s’arrête. Pour que les autres commandes de démarrage soient valides, attribuer une autre entrée digitale à Auto Start et appliquer un signal. Les touches [Hand On] et [Auto On] n’ont aucune incidence. La touche [Off] annule Hand Start et Auto Start. Appuyer sur [Hand On] ou [Auto On] pour réactiver Hand Start et Auto Start. En l’absence de signal sur Hand Start ou Auto Start, le moteur s’arrête même si une commande de démarrage normale a été appliquée. Si un signal est appliqué à la fois à Hand Start et Auto Start, la fonction activée est Auto Start.</td></tr>
<tr><td>[54]</td><td>Auto start</td><td>L’application d’un signal place le variateur en mode Auto comme si la touche [Auto On] était enfoncée. Voir également [53] Hand Start.</td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td>Entrée servant à la réinitialisation du compteur A.</td></tr>
</table>
</div>

<span id="page-94"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td>Entrée servant à l’incrémentation du compteur SLC.</td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td>Entrée servant à la décrémentation du compteur SLC.</td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td>Entrée servant à la réinitialisation du compteur B.</td></tr>
<tr><td>[101]</td><td>Sleep</td><td>L’application d’un signal place le variateur en mode veille.</td></tr>
<tr><td>[190]</td><td>Fire Mode Ref Bit 0</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[191]</td><td>Fire mode ref bit 1</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[192]</td><td>Fire Mode Ref Bit 2</td><td>Permet de choisir l’une des huit références de mode incendie, conformément au Tableau 12.</td></tr>
<tr><td>[197]</td><td>Ref.source 1/2 selection</td><td>Sélectionner le paramètre 3-15 Reference 1 Source ou le paramètre 3-16 Reference 2 Source en tant que référence externe.</td></tr>
</table>
</div>

## 4.7.3 5-4* Relays

Paramètres de configuration des fonctions de temporisation et de sortie des relais.

#### 5-40 Function Relay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No operation</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [2]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner des options pour définir la fonction des relais.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>Inactif.</td></tr>
<tr><td>[1]</td><td>Control Ready</td><td>La carte de commande reçoit la tension d’alimentation.</td></tr>
<tr><td>[2]</td><td>Drive ready</td><td>Le variateur est prêt à fonctionner et applique un signal d’alimentation à la carte de commande.</td></tr>
<tr><td>[3]</td><td>Drive ready/remote control</td><td>Le variateur est prêt à fonctionner en mode Auto on.</td></tr>
<tr><td>[4]</td><td>Standby/no warning</td><td>Le variateur est prêt à fonctionner. Aucune commande de démarrage ou d’arrêt n’a été donnée. Aucun avertissement n’a été émis.</td></tr>
<tr><td>[5]</td><td>Drive running</td><td>Le moteur fonctionne.</td></tr>
<tr><td>[6]</td><td>Running/no warning</td><td>Le moteur tourne et aucun avertissement n’a été émis.</td></tr>
<tr><td>[7]</td><td>Run in range/no warning</td><td>Le moteur fonctionne dans les plages de courant programmées, voir le paramètre 4-50 Warning Current Low et le paramètre 4-51 Warning Current High. Aucun avertissement n’a été émis.</td></tr>
<tr><td>[8]</td><td>Run on ref/no warning</td><td>Le moteur fonctionne à la vitesse de référence et sans avertissement.</td></tr>
<tr><td>[9]</td><td>Alarm</td><td>Une alarme active la sortie.</td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td>La sortie est activée par une alarme ou un avertissement.</td></tr>
</table>
</div>

<span id="page-95"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[12]</td><td>Out of current range</td><td>Le courant du moteur n’est pas dans la plage définie au paramètre 4-50 Warning Current Low et au paramètre 4-51 Warning Current High.</td></tr>
<tr><td>[13]</td><td>Below current, low</td><td>Le courant du moteur est inférieur à la limite définie au paramètre 4-50 Warning Current Low.</td></tr>
<tr><td>[14]</td><td>Above current, high</td><td>Le courant du moteur est supérieur à la limite définie au paramètre 4-51 Warning Current High.</td></tr>
<tr><td>[16]</td><td>Below speed, low</td><td>La fréquence de sortie du variateur est inférieure à la valeur définie au paramètre 4-40 Warning Freq. basse.</td></tr>
<tr><td>[17]</td><td>Above speed, high</td><td>La fréquence de sortie du variateur est supérieure à la limite définie au paramètre 4-41 Warning Freq. haute.</td></tr>
<tr><td>[19]</td><td>Below feedback, low</td><td>Le signal de retour est inférieur à la limite définie au paramètre 4-56 Warning Feedback Low.</td></tr>
<tr><td>[20]</td><td>Above feedback, high</td><td>Le signal de retour est supérieur à la limite définie au paramètre 4-57 Warning Feedback High.</td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td>L’avertissement thermique s’active lorsque la limite de température est dépassée dans le moteur, le variateur ou la thermistance.</td></tr>
<tr><td>[22]</td><td>Ready, no thermal warning</td><td>Le variateur est prêt à fonctionner et il n’y a pas d’avertissement thermique.</td></tr>
<tr><td>[23]</td><td>Remote, ready, no thermal warning</td><td>Le variateur est prêt à fonctionner en mode Auto et il n’y a pas d’avertissement thermique.</td></tr>
<tr><td>[24]</td><td>Ready, Voltage OK</td><td>Le variateur est prêt à fonctionner et la tension réseau se situe dans la plage spécifiée.</td></tr>
<tr><td>[25]</td><td>Reverse</td><td>Le moteur fonctionne/est prêt à fonctionner dans le sens horaire lorsque le niveau logique est 0 et dans le sens antihoraire<br>lorsque le niveau logique est 1. La sortie change lorsqu’un signal d’inversion est appliqué.</td></tr>
<tr><td>[26]</td><td>Bus OK</td><td>Active un échange de données au niveau du port de communication série (absence de temporisation).</td></tr>
<tr><td>[35]</td><td>External Interlock</td><td>Voir entrée digitale.</td></tr>
<tr><td>[36]</td><td>Control word bit 11</td><td>Le bit 11 du mot de contrôle commande le relais.</td></tr>
<tr><td>[37]</td><td>Control word bit 12</td><td>Le bit 12 du mot de contrôle commande le relais.</td></tr>
<tr><td>[41]</td><td>Below reference, low</td><td>La référence est inférieure à la limite définie au paramètre 4-54 Warning Reference Low.</td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td>La référence est supérieure à la limite définie au paramètre 4-55 Warning Reference High.</td></tr>
<tr><td>[45]</td><td>Bus Control</td><td>La sortie est configurée au paramètre 5-90 Digital &amp; Relay Bus Control.</td></tr>
<tr><td>[60]</td><td>Comparator 0</td><td>Voir le groupe de paramètres 13-1* Comparators. Si Comparator 0 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
</table>
</div>

<span id="page-96"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[61]</td><td>Comparator 1</td><td>Voir le groupe de paramètres 13-1* Comparators. Si Comparator 1 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[62]</td><td>Comparator 2</td><td>Voir le groupe de paramètres 13-1* Comparators. Si Comparator 2 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[63]</td><td>Comparator 3</td><td>Voir le groupe de paramètres 13-1* Comparators. Si Comparator 3 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[64]</td><td>Comparator 4</td><td>Voir le groupe de paramètres 13-1* Comparators. Si Comparator 4 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[65]</td><td>Comparator 5</td><td>Voir le groupe de paramètres 13-1* Comparators. Si Comparator 5 est évalué comme étant vrai, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[70]</td><td>Logic rule 0</td><td>Voir le groupe de paramètres 13-4* Logic Rules. Si la règle logique 0 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[71]</td><td>Logic rule 1</td><td>Voir le groupe de paramètres 13-4* Logic Rules. Si la règle logique 1 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td>Voir le groupe de paramètres 13-4* Logic Rules. Si la règle logique 2 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td>Voir le groupe de paramètres 13-4* Logic Rules. Si la règle logique 3 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td>Voir le groupe de paramètres 13-4* Logic Rules. Si la règle logique 4 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td>Voir le groupe de paramètres 13-4* Logic Rules. Si la règle logique 5 est évaluée comme étant vraie, la sortie augmente. Sinon, elle est basse.</td></tr>
<tr><td>[80]</td><td>SL digital output A</td><td>Voir le paramètre 13-52 SL Controller Action. L’entrée augmente dès lors que l’action logique avancée [38] Déf. sort. dig. A high est exécutée. L’entrée diminue dès lors que l’action logique avancée [32] Action Set dig. out. A low est exécutée.</td></tr>
<tr><td>[81]</td><td>SL digital output B</td><td>Voir le paramètre 13-52 SL Controller Action. L’entrée augmente dès lors que l’action logique avancée [39] Set dig. out. B high est exécutée. L’entrée diminue dès lors que l’action logique avancée [33] Action Set dig. out. B low est exécutée.</td></tr>
<tr><td>[82]</td><td>SL digital output C</td><td>Voir le paramètre 13-52 SL Controller Action. L’entrée augmente dès lors que l’action logique avancée [40] Set dig. out. C high est exécutée. L’entrée diminue dès lors que l’action logique avancée [34] Action Set dig. out. C low est exécutée.</td></tr>
</table>
</div>

<span id="page-97"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[83]|SL digital output D|Voir leparamètre 13-52 SL Controller Action. L’entrée augmente<br>dès lors que l’action logique avancée[41] Set dig. out. D highest<br>exécutée. L’entrée diminue dès lors que l’action logique avancée<br>[35] Action Set dig. out. D lowest exécutée.|
|[97]|Check Valve Monitor|Une condition de surveillance du clapet anti-retour a été détectée.<br>Activer la fonction auparamètre 22-04 Check Valve Monitor.|
|[160]|No alarm|La sortie est haute en l’absence d’alarmes.|
|[161]|Running reverse|La sortie est haute dès lors que le variateur fonctionne dans<br>le sens antihoraire (produit logique des bits d’état running et<br>reverse).|
|[165]|Local ref. active|La sortie est haute dès lors que la référence locale est activée par<br>la touche [_Hand On_] du LCP ou par une commande Hand On de<br>l’entrée digitale.|
|[166]|Remote ref. active|La sortie est haute dès lors que la référence distante est activée<br>par la touche [_Auto On_] du LCP ou par une commande Auto On de<br>l’entrée digitale.|
|[167]|Start command activ|La sortie est haute dès lors qu’il existe une commande de<br>démarrage active (à savoir via le raccordement du bus de l’entrée<br>digitale, [_Hand On_] ou [_Auto On_]) et qu’aucune commande d’arrêt<br>n’est active.|
|[168]|Drive in hand mode|La sortie est haute dès lors que le variateur est en mode Hand on<br>(comme indiqué par le voyant LED au-dessus de [_Hand On_]).|
|[169]|Drive in Auto mode|La sortie est haute dès lors que le variateur est en mode Auto on<br>(comme indiqué par le voyant LED au-dessus de [_Auto On_]).|
|[188]|AHF Capacitor Connect|Connecter ou déconnecter le condensateur AHF.|
|[190]|No-Flow|Une condition d’absence de débit a été détectée. Voir legroupe de<br>paramètres 22-2* No-Flow Detection.|
|[191]|Dry Pump|Une condition de pompe à sec a été détectée. Activer la fonction<br>dans leparamètre 22-26 Dry Pump Function.|
|[192]|End Of Curve|Une condition de fin de courbe a été détectée. Activer cette<br>fonction auparamètre 22-50 End of Curve Function.|
|[193]|Sleep Mode|Le variateur/système est passé en mode veille. Voir legroupe de<br>paramètres 22-4* Sleep Mode.|
|[194]|Broken Belt Function|Une condition de courroie cassée a été détectée. Activer la<br>fonction dans leparamètre 22-60 Broken Belt Function.|
|[196]|Fire Mode|Le variateur fonctionne en mode incendie. Voir legroupe de<br>paramètres 24-0* Fire Mode.|
|[198]|Drive Bypass|À utiliser comme signal pour activer un bipasse électromécanique<br>externe qui commute le moteur directement sur le secteur. Voir le<br>groupe de paramètres 24-1* Drive Bypass.|
|**5-41 On Delay, Relay**|||
|**Valeur par défaut :**|0.01 s|**Type de paramètre :**<br>Plage (0.00–600.00 s), tableau<br>[2]|

<span id="page-98"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la temporisation de la durée d’enclenchement du relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Function Relay pour plus de détails.

![](../_img/p0098-03.png){width=684px}

**Illustration 12: On Delay, Relay**

Si la condition d’événement sélectionné est modifiée avant l’expiration du retard ON, la sortie relais n’est pas affectée.

#### 5-42 Off Delay, Relay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.01 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–600.00 s), tableau [2]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le délai de désactivation des relais. Choisir un des deux relais mécaniques internes dans une fonction de tableau. Voir le paramètre 5-40 Function Relay pour plus de détails. Si la condition d’événement sélectionné est modifiée avant l’expiration d’une temporisation, la sortie relais n’est pas affectée.

![](../_img/p0098-09.png){width=684px}

**Illustration 13: Off Delay, Relay**

Si la condition d’événement sélectionné est modifiée avant l’expiration du retard OFF, la sortie relais n’est pas affectée.

<span id="page-99"></span>

## 4.7.4 5-5* Pulse Input

Paramètres d’entrées impulsions servant à définir une fenêtre adaptée à la zone de référence des impulsions (configuration mise à l’échelle et filtre pour entrées impulsions). Les bornes d’entrée 29 agissent comme des entrées de référence de fréquence. Régler la borne 29 (paramètre 5-13 Terminal 29 Digital Input) sur [32] Pulse input. Si la borne 29 est utilisée comme entrée, régler le paramètre 5-02 Terminal 29 Mode sur [0] Input.

![](../_img/p0099-03.png){width=684px}

**Illustration 14: Pulse Input**

#### 5-50 Term. 29 Low Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (20–31999 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite de fréquence basse correspondant à la vitesse basse de l’arbre moteur (c.-à-d. la valeur de référence basse) au paramètre 5-52 Term. 29 Low Ref./Feedb. Value.

#### 5-51 Term. 29 High Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>32000 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (21–32000 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la limite de fréquence haute correspondant à la vitesse élevée de l’arbre moteur (c.-à-d. la valeur de référence haute) au paramètre 5-53 Term. 29 High Ref./Feedb. Value.

#### 5-52 Term. 29 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, p. ex.) correspondant à la fréq. d’impulsion définie au paramètre 5-50 Term. 29 Low Frequency.

<span id="page-100"></span>

#### 5-53 Term. 29 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, p. ex.) correspondant à la fréq. d’impulsion définie au paramètre 5-51 Term. 29 High Frequency.

#### 5-54 Term. 29 Pulse Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100 ms</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–1000 ms)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir la constante du temps du filtre d’impulsions. Filtre d’impulsions atténue oscillations du signal de retour (avantage en cas de bruit). Une valeur élevée assure une meilleure atténuation mais accroît le retard via le filtre.

## 4.7.5 5-8* I/O Options

#### 5-80 AHF Cap Reconnect Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>25 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–120 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Temporisation entre deux raccordements de condensateurs AHF consécutifs. La temporisation démarre à la déconnexion du condensateur AHF (qui se reconnectera à l’expiration de la temporisation) et lorsque la puissance du variateur est comprise entre 20 % et 30 % de la puissance nominale.

## 4.7.6 5-9* Bus Controlled

Ce groupe de paramètres sélectionne les sorties relais et digitales à l’aide du réglage du bus de terrain.

#### 5-90 Digital & Relay Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre contient l’état des sorties digitales et des relais contrôlé par bus. Une logique 1 indique que la sortie est haute ou active. Une logique 0 indique que la sortie est basse ou inactive.

**Tableau 13: Fonctions de bit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bits</strong></th><th><strong>Fonctions</strong></th></tr>
<tr><td>Bit 0–3</td><td>Réservé</td></tr>
<tr><td>Bit 4</td><td>Borne sortie relais 1</td></tr>
</table>
</div>

<span id="page-101"></span>

**Tableau 13: Fonctions de bit - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bits</strong></th><th><strong>Fonctions</strong></th></tr>
<tr><td>Bit 6–23</td><td>Réservé</td></tr>
<tr><td>Bit 24</td><td>Sortie digitale borne 42</td></tr>
<tr><td>Bit 26–31</td><td>Réservé</td></tr>
</table>
</div>
