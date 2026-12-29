# 1 Installazione

## 1.1 Consapevolezza in materia di sicurezza e installazione

Insieme al convertitore di frequenza vengono fornite una guida di installazione rapida e una guida alla sicurezza. Prima di iniziare l'installazione, leggere tutte le linee guida e le precauzioni di sicurezza contenute nella guida alla sicurezza (136R0243). Per dettagli sulla sicurezza informatica, vedere Caratteristiche di sicurezza nella guida applicativa (136R0283). La guida alla progettazione e la guida applicativa possono essere scaricate all'indirizzo <u>[https://www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Utensili richiesti

- Ausilio di sollevamento

- Nastro di misurazione

- Brugola con prolunghe e prese da 8, 17, 19 mm

- Cacciaviti per viti Torx e intaglio semplice (T25, SL1 e SL2)

- Crimpatrice per cavi

- Punzone e/o pinza punzonatrice per piastra ingresso cavo

## 1.3 Verifica della spedizione e del contenuto

Assicurarsi che gli elementi forniti e le informazioni sulle etichette del prodotto corrispondano alla conferma d'ordine. L'etichetta del prodotto è applicata sulla sommità del convertitore di frequenza.

![](_img/p0015-15.png){width=684px}

**Figura 1: Esempio di etichetta di un prodotto**

- **1** Codice modello (il codice 2D mostra il codice modello **2** Numero di codice, numero seriale, data di fabbricazione completo) (AASS)

- **3** Potenza nominale **4** Tensione, frequenza e corrente di ingresso e di uscita **5** Sigla frame **6** Codice di conformità **7** Codice 2D - accessibile tramite lettore di codici a barre

   - compatibile con Datamatrix ECC 200 - contenente codice

   - modello, codice, numero seriale e data di fabbricazione

<span id="page-16"></span>

## 1.4 Impianto conforme ai requisiti EMC

Per un'installazione conforme ai requisiti EMC, fare riferimento alla Guida alla Progettazione o al funzionamento e seguire le istruzioni per l'installazione elettrica.

- Usare cavi schermati per l'uscita motore (sono ammessi cavi non schermati all'interno di canaline metalliche), il freno, i cavi CC e i cavi di controllo.

- Collegare lo schermo dei contenitori a entrambe le estremità. Se i punti di collegamento dello schermo presentano potenziali di tensione differenti, collegare un filo di equalizzazione a bassa impedenza parallelamente al cavo schermato. In caso contrario, interrompere il collegamento dello schermo a una delle estremità per evitare correnti di terra ad anello.

- Assicurarsi che i cavi motore, i cavi del freno e i cavi CC siano il più possibile corti per ridurre il livello di interferenza dell'intero sistema.

- Se possibile, fornire uno spazio minimo di 200 mm (7,9 pollici) tra cavi di ingresso della rete, cavi motore e cavi di comando.

- Ricondurre le correnti nell'unità con una piastra EMC. È necessario assicurare un buon contatto elettrico dalla piastra EMC allo chassis del convertitore di frequenza per mezzo delle viti di montaggio.

- Le parti identificate con ( ! ) devono essere installate. Vedere il passaggio 4 della sezione Illustrazioni.

## 1.5 Installazione del convertitore di frequenza

### AVVISO

#### PERICOLO DI SCOSSE

Toccare un motore, una rete, una connettore di collegamento CC o un morsetto scoperto può causare la morte o lesioni gravi.

- Per ottenere un grado di protezione IP20, è necessario che tutti i tappi e i coprimorsetti di protezione per i collegamenti del motore, della rete e CC siano installati all'interno del contenitore IP20. Se il tappo e i coprimorsetti non sono installati, il grado di protezione è IP00.

La posizione di installazione è importante. La piena corrente di uscita è disponibile quando sono soddisfatte le seguenti condizioni di installazione. Per temperature e altitudini al di fuori di questo intervallo, consultare la sezione Declassamento nella Guida alla Progettazione.

- Temperatura massima dell'aria circostante: 45 ºC (113 ºF) in media nelle 24 ore e 50 ºC (122 ºF) per 1 ora.

- Temperatura minima dell'aria circostante: -30 °C (-22 °F).

- Altitudine <1.000 m (3.280 piedi) sopra il livello del mare.

   **1.** Individuare la sigla frame. Vedere **<u>Figura</u>** <u>1.</u>

   **2.** Assicurarsi che l'ambiente operativo e l'installazione elettrica soddisfino i seguenti standard.

      - **a.** Interni non condizionati/grado di inquinamento 2.

      - **b.** Categoria di sovratensione 3.

   **3.** Esaminare lo schema elettrico. Vedere il passaggio illustrativo 1.

Tutti i fili devono essere conformi alle norme locali e nazionali relative ai requisiti in termini di sezioni trasversali e temperature ambiente. Collegamenti allentati possono causare guasti all'apparecchiatura o prestazioni ridotte. Serrare i morsetti secondo il valore di coppia corretto nel passaggio illustrativo 8.

**4.** Rivedere le specifiche dei fusibili. Vedere il passaggio illustrativo 2.

<span id="page-17"></span>

Questo convertitore di frequenza può essere adatto per l'uso su un circuito in grado di fornire 100 kA di corrente nominale di cortocircuito (SCCR) alla rispettiva tensione nominale del convertitore. Per i gradi SCCR dell'interruttore/controllore motore combinato e del sezionatore di rete, consultare la guida alla progettazione.

**5.** Rivedere le specifiche del cavo di potenza. Vedere il passaggio illustrativo 3.

Utilizzare un filo di rame con un grado minimo di 70 ºC (158 ºF) per contenitori Fx02-Fx07 e 90 ºC (194 ºF) per contenitori Fx08. Per il conduttore in alluminio, vedere la guida alla progettazione.

**6.** Installare il convertitore di frequenza seguendo i passaggi numerati nella sezione Illustrazioni. Alcune illustrazioni/passaggi riguardano denominazioni specifiche del telaio e sono contrassegnate come tali. Se l'illustrazione o il passaggio sono validi per tutte le varianti, il secondo carattere della sigla frame viene sostituito da una x, ad esempio Fx06 indica FA06, FB06 e FK06.

   - **a.** Collegare i componenti contenuti nella busta per accessori al convertitore di frequenza (passaggio illustrativo 4).

   - **b.** Montare il convertitore di frequenza su o contro una superficie di montaggio solida, non combustibile, come cemento o metallo. Assicurare un corretto raffreddamento fornendo uno spazio minimo sopra e sotto il convertitore di frequenza (passaggio illustrativo 5).

   - **c.** Per i frame FK06-FK08, praticare dei fori per i cavi nella piastra ingresso cavo e montare i pressacavo (passaggio illustrativo 6).

   - **d.** Installare i cavi di controllo (passaggio illustrativo 7).

   - **e.** Installare i cavi motore, di rete e di messa a terra PE (passaggio illustrativo 8).

   - **f.** Disporre i cavi di comando sul lato del convertitore di frequenza (passaggio illustrativo 9).

**7.** Fissare saldamente il coperchio al convertitore di frequenza.

**8.** Eseguire l'impostazione iniziale del convertitore di frequenza e del motore. Consultare la guida applicativa per l'industria della serie iC7.

**9.** Configurare il bus di campo. Consultare la Guida all'applicazione bus di campo serie iC7.

## 1.6 Sicurezza funzionale (Safe Torque Off)

Il convertitore di frequenza viene spedito con tutti gli ingressi di sicurezza diseccitati. Senza cablaggio supplementare verso le morsettiere I/O sicure (X31 e X32), la funzione STO è sempre attiva e il motore non gira. Per ulteriori informazioni, fare riferimento alla Guida operativa per la sicurezza funzionale della serie iC7 (136R0268).

- Per disabilitare la funzione STO, collegare i cavi del ponticello ai morsetti X31 e X32. Vedere il passaggio 7.

- Per utilizzare la funzione STO, collegare un dispositivo di sicurezza a una o a entrambe le morsettiere I/O sicure. Vedere il passaggio 1. Per evitare guasti o avvisi errati, tutte le morsettiere I/O sicure inutilizzate devono essere disabilitate utilizzando cavi a ponticello o una clip per ponticello. Nella busta per accessori è inclusa una clip per ponticello.

### AVVISO

#### ROTAZIONE RESIDUA

La funzione STO può essere utilizzata per motori asincroni, sincroni e a magneti permanenti. Nel semiconduttore di potenza del convertitore di frequenza possono verificarsi due guasti. Quando si utilizzano motori sincroni o a magneti permanenti, i guasti possono causare una rotazione residua. La rotazione può essere calcolata come angolo = 360/(numero di poli). L'applicazione che fa uso di motori sincroni o a magneti permanenti deve tenere conto di questa rotazione residua e assicurarsi che non costituisca un rischio per la sicurezza. Tale situazione non è pertinente ai motori asincroni.

<span id="page-18"></span>

### NOTA

È necessario un test riuscito di messa in funzione dell'STO dopo l'installazione iniziale e dopo ogni modifica successiva dell'impianto o applicazione che preveda l'impiego della stessa.

### Test di messa in funzione

Esistono due tipi di test di messa in funzione, a seconda che il parametro STO sia impostato per il riavvio manuale (M) o automatico (A). Per ulteriori informazioni sul parametro STO, vedere la Guida applicativa.

- Se il _parametro 7.2.1 Safe Torque Off Response_ = _Fault, reset required_ , eseguire i passaggi di messa in funzione contrassegnate con una "M".

- Se il _parametro 7.2.1 Safe Torque Off Response_ = _Warning, no reset required_ , non è necessario alcun ripristino), eseguire le fasi di messa in funzione contrassegnate con una "A".

**Tabella 1: Test di messa in funzione per la funzionalità STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tipo di test</strong></th><th><strong>Fasi della messa in funzione</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Accendere il convertitore di frequenza.</td><td></td></tr>
<tr><td>M/A</td><td>Verificare che non siano presenti guasti di sicurezza.</td><td></td></tr>
<tr><td>M/A</td><td>Avviare il motore.</td><td></td></tr>
<tr><td>M/A</td><td>Senza interrompere l'alimentazione di rete, rimuovere la tensione di alimentazione a 24 V CC da entrambi i morsetti di ingresso STO usando il dispositivo di sicurezza.</td><td></td></tr>
<tr><td>M/A</td><td>Verificare che il motore giri a ruota libera. Questo processo può richiedere del tempo.</td><td></td></tr>
<tr><td>M/A</td><td>Verificare che "STO attivata" sia visualizzato sul pannello di controllo o nel registro eventi.</td><td></td></tr>
<tr><td>M/A</td><td>Se si utilizza la retroazione STO, verificare che la funzione STO sia attivata controllando lo stato della stessa.</td><td></td></tr>
<tr><td>M/A</td><td>Riapplicare l'alimentazione a 24 V CC a entrambi i morsetti di ingresso STO.</td><td></td></tr>
<tr><td>M/–</td><td>Verificare che il motore rimanga in rotazione libera e che tutti i relè collegati rimangano attivati.</td><td></td></tr>
<tr><td>M/–</td><td>Inviare un segnale di ripristino tramite bus di campo, I/O digitale o pannello di controllo.</td><td></td></tr>
<tr><td>M/A</td><td>Verificare che il motore si avvii e funzioni nell'intervallo di velocità originale.</td><td></td></tr>
</table>
</div>

## 1.7 Perdite di potenza ed efficienza

[Per i dati sulle perdite di potenza, incluse le perdite di carico parziali, vedere https://energy.mydrive.danfoss.com](https://energy.mydrive.danfoss.com)

<span id="page-19"></span>
