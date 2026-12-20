# 6 Modes pris en charge

## 6.1 PROFIBUS Freeze Mode (Mode gel)

En mode gel, les entrées sont mises à jour avec des nouvelles données provenant du démarreur progressif uniquement lorsqu'une autre action de gel est effectuée. Une action de dégel fait revenir le dispositif en fonctionnement normal.

## 6.2 PROFIBUS Sync Mode (Mode sync.)

En mode sync., les ordres donnés au démarreur progressif ne sont pas traités tant qu'une autre action de sync. n'est pas effectuée. Une action de désync. fait revenir le dispositif en fonctionnement normal.

## 6.3 PROFIBUS Clear Mode (Mode effac.)

Si le maître envoie un ordre d'effacement global, le dispositif envoie un ordre d'arrêt rapide au démarreur progressif.

<span id="page-18"></span>

![](_img/p0018-02.png){width=68px}
