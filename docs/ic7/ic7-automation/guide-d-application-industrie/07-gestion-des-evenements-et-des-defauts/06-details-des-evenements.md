# 7.6 Détails des événements

Chaque événement possède un numéro d’événement unique, un nom descriptif court et une description plus détaillée. Les événements sont regroupés selon les codes d’erreur définis dans la norme CEI 61800-7-201.

Contrairement aux numéros d’événements individuels, les groupes ne sont pas uniques, puisque plusieurs erreurs peuvent être liées entre elles. Par exemple, différents défauts de terre côté moteur partagent le même numéro de groupe 0x2330.

![](../_img/p0344-08.png){width=683px}

**Illustration 89: Parties de la notification d’événement dans le panneau de commande**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Explication</strong></th></tr>
<tr><td>1</td><td>Une icône indiquant le type d’événement.</td></tr>
<tr><td>2</td><td>Un numéro de groupe d’événements (hexadécimal).</td></tr>
<tr><td>3</td><td>Un numéro d’événement unique.</td></tr>
</table>
</div>

<span id="page-345"></span>

##### Numéro Explication

- 4 Un titre descriptif court.

- 5 Une description détaillée divisée en 1 à 3 éléments :

   - Une description de l’événement.

   - Pour les avertissements et les défauts :

      - Une description de la cause potentielle de l’événement.

      - Une brève description des actions d’atténuation pour éviter ou effacer l’événement.

Dans l’image exemple de la <u>Illustration 89 :</u>

- L’icône de cloche indique que l’événement est un défaut.

- Le groupe d’événements est 3130h et le numéro d’événement est 4160.

- Le titre de l’événement est Absence de phase réseau.

- La description détaillée indique que le défaut est dû à l’absence d’une phase du réseau et indique de vérifier l’alimentation du réseau, le câblage et les connexions.
