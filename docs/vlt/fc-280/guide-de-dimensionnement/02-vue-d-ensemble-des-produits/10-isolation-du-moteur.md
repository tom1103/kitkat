# 2.10 Isolation du moteur

La conception moderne des moteurs à utiliser avec des variateurs de fréquence présente un niveau élevé d'isolation pour représenter la nouvelle génération d'IGBT haute fréquence avec un dU/dt élevé. Pour un réajustement sur des moteurs anciens, il est nécessaire de confirmer l'isolation du moteur ou d'atténuer avec un filtre dU/dt ou si nécessaire un filtre sinus.

## 2.10.1 Filtres sinus

Lorsqu'un moteur est contrôlé par un variateur de fréquence, il émet un bruit de résonance. Ce bruit, dû à la construction du moteur, se produit à chaque commutation de l'onduleur du variateur de fréquence. La fréquence du bruit des résonances correspond ainsi à la fréquence de commutation du variateur de fréquence.

Danfoss peut proposer un filtre sinus qui atténue le bruit acoustique du moteur.

Le filtre réduit le temps de rampe d'accélération de la tension, la tension de charge de pointe UPIC et le courant d'ondulation ΔI vers le moteur, ce qui signifie que le courant et la tension deviennent quasiment sinusoïdaux. Le bruit acoustique du moteur est ainsi réduit au strict minimum.

Le courant d'ondulation des bobines du filtre sinus génère aussi un certain bruit. Remédier au problème en intégrant le filtre dans une armoire ou une installation similaire.

## 2.10.2 Filtres dU/dt

Danfoss fournit des filtres dU/dt. Les filtres dU/dt sont des filtres passe-bas à mode différentiel qui réduisent les pics de tensions entre phases de la borne du moteur et diminuent le temps de montée jusqu'à un niveau qui réduit la contrainte sur l'isolation des bobinages du moteur. Ce problème est particulièrement important pour les câbles courts du moteur.

Comparés aux filtres sinus (voir le chapitre 2.10.1 Filtres sinus), les filtres dU/dt comportent une fréquence d'arrêt supérieure à la fréquence de commutation.
