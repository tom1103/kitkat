# 5 Télégramme et indication de diagnostic PROFIBUS

## 5.1 Structure du télégramme de diagnostic

La carte PROFIBUS prend en charge des diagnostics externes. Le télégramme suivant est envoyé au maître si le démarreur progressif s'arrête ou si un paramètre est modifié au niveau du démarreur progressif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Détail</strong></th></tr>
<tr><td>0</td><td>Longueur de diagnostic utilisateur (toujours régler = 3)</td></tr>
<tr><td>1</td><td>Code d'arrêt</td></tr>
<tr><td>2</td><td>Numéro de paramètre modifié</td></tr>
</table>
</div>

### 5.1.1 Code d'arrêt PROFIBUS

Lorsque le démarreur progressif s'arrête, une indication de diagnostic est définie au niveau du maître et le code d'arrêt est notifié dans l'octet 1. Lorsque le démarreur progressif est réinitialisé, les données d'indication de diagnostic et de code d'arrêt sont réinitialisées = 0, si la condition d'arrêt n'existe plus (voir 4.5 Codes d'arrêt).

### 5.1.2 Numéro de paramètre modifié

Si un numéro du paramètre est modifié via le LCP, le numéro de paramètre concerné est notifié dans l'octet 2. Lorsque le maître lit ou écrit le paramètre modifié, l'octet 2 est réinitialisé = 0.

Un numéro de paramètre modifié ne définit pas une indication de diagnostic.

<span id="page-17"></span>

![](_img/p0017-02.png){width=68px}
