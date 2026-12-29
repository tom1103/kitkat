# 6.7.7 5-8* Options d’E/S

### 5-80 Temporisation reconnex° condens. AHF

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>25 s</td><td>Type de paramètre :</td><td>Plage, 1 à 120 s</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Garantit une période d’inactivité minimale des condensateurs. La temporisation démarre dès que le condensateur AHF se déconnecte et doit expirer avant que la sortie puisse être de nouveau activée. Elle est de nouveau activée uniquement si la puissance du variateur est comprise entre 20 et 30 %.
