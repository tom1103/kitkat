# 1 Installazione

## 1.1 Consapevolezza in materia di sicurezza e installazione

Insieme al convertitore di frequenza vengono fornite una guida di installazione rapida e una guida alla sicurezza. Prima di iniziare l'installazione, leggere tutte le linee guida e le precauzioni di sicurezza contenute nella guida alla sicurezza (136R0243). Per dettagli sulla sicurezza informatica, vedere _Caratteristiche di sicurezza_ nella guida applicativa (136R0283). La guida alla progettazione e la guida applicativa possono essere scaricate all'indirizzo <u>[https://www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Utensili richiesti

- Ausilio di sollevamento

- Nastro di misurazione

- Brugola con prolunghe e prese da 8, 17, 19 mm

- Cacciaviti per viti Torx e intaglio semplice (T25, SL1 e SL2)

- Crimpatrice per cavi

- Punzone e/o pinza punzonatrice per piastra ingresso cavo

## 1.3 Verica della spedizione e del suo contenuto

Assicurarsi che gli elementi forniti e le informazioni sulle etichette del prodotto corrispondano alla conferma d'ordine. L'etichetta del prodotto si trova nell'angolo in basso a destra della porta esterna e anche all'interno del convertitore.

![](_img/p0015-14.png){width=682px}

Figura **1: Esempio di etichetta di un prodotto**

![](_img/p0015-16.png){width=696px}

<span id="page-16"></span>

- 5 Data di produzione (AASS) 6 Codice 2D - accessibile tramite lettore di codici a barre compatibile con Datamatrix ECC 200 - contenente codice modello, codice, numero seriale e data di fabbricazione

- 7 Sigla frame 8 Codice di conformità

## 1.4 Impianto conforme ai requisiti EMC

Per un'installazione conforme ai requisiti EMC, fare riferimento alla Guida alla Progettazione o al funzionamento e seguire le istruzioni per l'installazione elettrica.

- Usare cavi schermati per il motore (sono ammessi cavi non schermati in canaline e i cavi di controllo.

- Collegare lo schermo dei contenitori a entrambe le estremità. Se i punti di collegamento dello schermo presentano potenziali di tensione differenti, collegare un filo di equalizzazione a bassa impedenza parallelamente al cavo schermato. In caso contrario, interrompere il collegamento dello schermo a una delle estremità per evitare correnti di terra ad anello.

- Assicurarsi che i cavi motore siano i più corti possibile per ridurre il livello di interferenza dell'intero sistema.

- Lasciare uno spazio minimo di 200 mm (7,9 pollici) tra l'ingresso della rete, i cavi motore e i cavi di comando.

- Ricondurre le correnti nell'unità con una piastra di montaggio in metallo. È necessario assicurare un buon contatto elettrico dalla piastra di montaggio allo chassis del convertitore di frequenza per mezzo delle viti di montaggio.

## 1.5 Installazione del convertitore di frequenza

### AVVISO

#### PERICOLO DI SCOSSE

Toccare un motore, una rete, una connettore di collegamento CC o un morsetto scoperto può causare la morte o lesioni gravi.

- Per ottenere un grado di protezione IP20, è necessario che tutti i tappi e i coprimorsetti di protezione per i collegamenti del motore, della rete e CC siano installati all'interno del contenitore IP20. Se il tappo e i coprimorsetti non sono installati, il grado di protezione è IP00.

La posizione di installazione è importante. La piena corrente di uscita è disponibile quando sono soddisfatte le seguenti condizioni di installazione. Per temperature e altitudini al di fuori di questo intervallo, consultare la sezione _Declassamento_ nella Guida alla Progettazione.

- Temperatura aria ambiente massima per funzionamento con sovraccarico elevato: 45 ºC (113 ºF) in media nelle 24 ore e 50 ºC (122 ºF) per 1 ora. Per sovraccarico basso, temperatura aria ambiente massima: 40 ºC (104 ºF) in media nelle 24 ore e 45 ºC (113 ºF) per 1 ora.

- Temperatura aria ambiente minima: -30 °C (-22 °F).

- Altitudine <1.000 m (3.280 piedi) sopra il livello del mare.

   1. Individuare la sigla frame. Vedere Figura <u>1.</u>

   2. Assicurarsi che l'ambiente operativo e l'installazione elettrica soddisfino i seguenti standard.

      - a. Interni non condizionati/grado di inquinamento 2.

      - b. Categoria di sovratensione 3.

   3. Esaminare lo schema elettrico. Vedere il passaggio illustrativo 1.

Tutti i fili devono essere conformi alle norme locali e nazionali relative ai requisiti in termini di sezioni trasversali e temperature ambiente. Collegamenti allentati possono causare guasti all'apparecchiatura o prestazioni ridotte. Serrare i morsetti secondo il valore di coppia corretto nel passaggio illustrativo 8.

<span id="page-17"></span>

4. Rivedere le specifiche dei fusibili. Vedere il passaggio illustrativo 2.

Questo convertitore di frequenza può essere adatto per l'uso su un circuito in grado di fornire 100 kA di corrente nominale di cortocircuito (SCCR) alla rispettiva tensione nominale del convertitore. Per i gradi SCCR del sezionatore, vedere la Guida alla Progettazione.

5. Rivedere le specifiche del cavo di potenza. Vedere il passaggio illustrativo 3.

Utilizzare un filo di rame con una resistenza minima di 70 ºC (158 ºF). Per il conduttore in alluminio, vedere la guida alla progettazione.

6. Installare il convertitore di frequenza seguendo i passaggi numerati nella sezione _Illustrazioni_ . Alcune illustrazioni/passaggi riguardano denominazioni specifiche del telaio e sono contrassegnate come tali. Se l'illustrazione o il passaggio sono validi per tutte le varianti, il secondo carattere della sigla frame viene sostituito da una x. ad esempio, Fx09 indica FA09, FB09a, FB09c, FK09a e FK09c. Nei casi in cui vengono utilizzate le sigle frame FK09 o FK10, l'illustrazione/il passaggio include sia la versione standard (a) che quella allungata (c).

   - a. Collegare i componenti contenuti nella busta per accessori al convertitore di frequenza (passaggio illustrativo 4).

   - b. Montare il convertitore di frequenza su o contro una superficie di montaggio solida e non combustibile, come cemento o metallo (passaggio 5 nell'illustrazione). Se configurato con l'opzione pannello di accesso del dissipatore, lasciare spazio per il pannello di accesso.

FK09a/FB09a, FK09c/FB09c e FK10a/FB10a possono essere standalone se installati con il kit piedistallo opzionale.

   - c. Assicurare un raffreddamento adeguato lasciando lo spazio necessario intorno al convertitore di frequenza. Le installazioni con montaggio a parete richiedono una distanza in alto e in basso di 225 mm (8,9 pollici), mentre le installazioni con montaggio a pavimento richiedono solo una distanza in alto di 225 mm (8,9 pollici).

   - d. Praticare le aperture nella piastra ingresso cavo (passaggio illustrativo 6).

   - e. Individuare i morsetti per le estensioni di funzionalità, il bus di campo, l'alimentazione e i collegamenti a massa (passaggio illustrativo 7).

   - f. Installare i cavi di controllo (passaggio illustrativo 8).

   - g. Installare i cavi motore, di rete e di messa a terra PE (passaggio illustrativo 9).

   - h. Posare i cavi di comando (passaggio illustrativo 10).

7. Fissare saldamente il coperchio al convertitore di frequenza.

8. Eseguire il setup iniziale del convertitore di frequenza e del motore. Consultare la _guida applicativa per l'industria della serie iC7_ .

9. Configurare il bus di campo. Consultare la _Guida all'applicazione bus di campo serie iC7_ .

## 1.6 Sicurezza funzionale (Safe Torque Off)

Il convertitore di frequenza viene spedito con tutti gli ingressi di sicurezza diseccitati. Senza cablaggio supplementare verso le morsettiere I/O sicure (X31 e X32), la funzione STO è sempre attiva e il motore non gira. Per ulteriori informazioni, fare riferimento alla _Guida operativa per la sicurezza funzionale della serie iC7_ (136R0268).

- Per disabilitare la funzione STO, collegare i cavi del ponticello ai morsetti X31 e X32. Vedere il passaggio 7.

- Per utilizzare la funzione STO, collegare un dispositivo di sicurezza a una o a entrambe le morsettiere I/O sicure. Vedere il passaggio 1. Per evitare guasti o avvisi errati, tutte le morsettiere I/O sicure inutilizzate devono essere disabilitate utilizzando cavi a ponticello o una clip per ponticello. Nella busta per accessori è inclusa una clip per ponticello.

<span id="page-18"></span>

### AVVISO

#### ROTAZIONE RESIDUA

La funzione STO può essere utilizzata per motori asincroni, sincroni e a magneti permanenti. Nel semiconduttore di potenza del convertitore di frequenza possono verificarsi due guasti. Quando si utilizzano motori sincroni o a magneti permanenti, i guasti possono causare una rotazione residua. La rotazione può essere calcolata come angolo = 360/(numero di poli). L'applicazione che fa uso di motori sincroni o a magneti permanenti deve tenere conto di questa rotazione residua e assicurarsi che non costituisca un rischio per la sicurezza. Tale situazione non è pertinente ai motori asincroni.

### NOTA

È necessario un test riuscito di messa in funzione dell'STO dopo l'installazione iniziale e dopo ogni modifica successiva dell'impianto o applicazione che preveda l'impiego della stessa.

#### Test di messa in funzione

Esistono due tipi di test di messa in funzione, a seconda che il parametro STO sia impostato per il riavvio manuale (M) o automatico (A).

Per ulteriori informazioni sul parametro STO, vedere la Guida applicativa.

- Se il _parametro 7.2.1 Safe Torque Off Response_ = _Fault, reset required_ , eseguire i passaggi di messa in funzione contrassegnate con una "M".

- Se il _parametro 7.2.1 Safe Torque Off Response_ = _Warning, no reset required_ , non è necessario alcun ripristino), eseguire le fasi di messa in funzione contrassegnate con una "A".

Tabella **1: Test di messa in funzione per la funzionalità STO**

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

Per i dati sulle perdite di potenza, incluse le perdite di carico parziali, vedere <u>https://energy.mydrive.danfoss.com</u>

<span id="page-19"></span>
