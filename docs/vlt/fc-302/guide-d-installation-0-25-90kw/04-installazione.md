# 1 Installazione

## 1.1 Consapevolezza in materia di sicurezza e installazione

Prima di iniziare l'installazione del drive, leggere tutte le linee guida di sicurezza e le precauzioni contenute nella presente guida di installazione. È possibile accedere alla documentazione aggiuntiva, ovvero alla guida operativa specifica del prodotto, alla guida alla progettazione e alla guida alla programmazione, nonché alle guide alla sicurezza funzionale, scansionando il codice QR sulla copertina. [Gli strumenti per PC e il calcolatore di efficienza MyDrive® Energy possono essere scaricati all'indirizzo www.danfoss.com.](https://www.danfoss.com/en/products/dds/low-voltage-drives/)

## 1.2 Panoramica della sicurezza

Per installare il prodotto in sicurezza:

- Controllare che il contenuto della fornitura sia corretto e completo.

- Non installare o avviare mai unità danneggiate. In caso di danni, contattare immediatamente la compagnia di trasporto per presentare un reclamo.

- Seguire le istruzioni contenute in questa guida e nelle guide specifiche del prodotto.

- Assicurarsi che tutto il personale che lavora sul o con il prodotto abbia letto e compreso questa guida e le eventuali guide aggiuntive del prodotto. Contattare Danfoss se le informazioni fornite non sono chiare o sono assenti.

## 1.3 Gruppo target e qualiche necessarie

Il trasporto, l'immagazzinamento, l'installazione, l'uso e la manutenzione effettuati in modo corretto e affidabile sono essenziali per un funzionamento senza problemi e sicuro dei prodotti. Solo il personale qualificato è autorizzato a svolgere tutte le attività correlate a queste attività. Per personale qualificato si intendono dipendenti adeguatamente formati, che conoscono e sono autorizzati a installare, mettere in funzione e manutenere apparecchiature, sistemi e circuiti in conformità con le leggi e i regolamenti pertinenti. Inoltre, il personale qualificato deve avere dimestichezza con tutte le istruzioni e le misure di sicurezza descritte in questa guida e nelle altre guide pertinenti. Gli elettricisti non qualificati non sono autorizzati a eseguire installazioni elettriche o attività di ricerca guasti.

Per la riparazione è necessaria una formazione specifica. Solo il personale Danfoss autorizzato e qualificato può riparare questa apparecchiatura.

## 1.4 Simboli di sicurezza

Nella presente guida vengono usati i seguenti simboli:

### PERICOLO

Indica una situazione potenzialmente pericolosa che, se non evitata, causa morte o lesioni gravi.

### AVVISO

Indica una situazione potenzialmente pericolosa che, se non evitata, può causare morte o lesioni gravi.

### ATTENZIONE

Indica una situazione potenzialmente pericolosa che, se non evitata, può causare lesioni lievi o modeste.

### NOTA

Indica informazioni considerate importanti, ma non inerenti al pericolo (ad esempio messaggi relativi a danni materiali).

<span id="page-27"></span>

## 1.5 Precauzioni di sicurezza

### AVVISO

#### MANCANZA DI CONSAPEVOLEZZA IN MATERIA DI SICUREZZA

Prima di iniziare l'installazione, leggere tutte le linee guida di sicurezza e le precauzioni contenute nella presente guida di installazione. È possibile accedere alla documentazione aggiuntiva, come la guida operativa specifica del prodotto, la guida alla progettazione e la guida alla programmazione, nonché le guide alla sicurezza funzionale, scansionando il codice QR sulla copertina. Gli strumenti per PC e MyDrive® Energy possono essere scaricati all'indirizzo www.danfoss.com.

Questa guida fornisce informazioni importanti sulla prevenzione di lesioni e danni all'apparecchiatura o al sistema. Ignorare queste informazioni può causare morte, lesioni gravi o danni gravi all'apparecchiatura.

- Assicurarsi di comprendere appieno i pericoli e le misure di sicurezza presenti nell'applicazione.

- Prima di eseguire qualsiasi lavoro elettrico sul convertitore di frequenza, bloccare e segnalare tutte le fonti di alimentazione al convertitore stesso.

### AVVISO

#### SOLLEVAMENTO CARICO PESANTE

Il convertitore di frequenza può essere pesante. Il sollevamento scorretto di oggetti pesanti può causare morte, lesioni o danni materiali.

- Attenersi alle norme di sicurezza locali in materia di sollevamento.

- Verificare il peso del drive. Il peso è indicato all'esterno della scatola di spedizione.

- Se si utilizzano dispositivi di sollevamento, assicurarsi che siano in condizioni operative adeguate e che possano sollevare in sicurezza il peso del drive.

l Sollevare il drive per verificare il corretto baricentro. Riposizionare il punto di sollevamento se l'unità non è in piano.

### AVVISO

#### TENSIONE PERICOLOSA

I convertitori di frequenza contengono tensioni pericolose quando collegati alla rete CA o CC. Se

l'installazione, l'avviamento e la manutenzione non vengono eseguiti da personale qualificato, potrebbero presentarsi rischi di lesioni gravi o mortali.

- L'installazione, l'avviamento e la manutenzione devono essere effettuati esclusivamente da personale qualificato.

<span id="page-28"></span>

### AVVISO

#### TEMPO DI SCARICA

Il convertitore di frequenza contiene condensatori del collegamento CC che possono rimanere carichi anche quando il convertitore non è alimentato. Dopo lo spegnimento delle spie luminose può essere ancora presente alta tensione. Il mancato rispetto del tempo di attesa indicato dopo il disinserimento dell'alimentazione e prima di effettuare lavori di manutenzione o di riparazione può causare lesioni gravi o mortali.

- Arrestare il motore

- Scollegare tutte le fonti di alimentazione, inclusi i motori del tipo a magneti permanenti.

- Attendere che i condensatori si scarichino completamente. Il tempo di scarica è indicato sul convertitore di frequenza.

- Verificare che la scarica sia completa misurando i livelli di tensione bus CC e CA.

### AVVISO

#### AVVIO INVOLONTARIO

Quando il drive è collegato alla rete CA o ai morsetti CC, il motore può avviarsi in qualsiasi momento, determinando il rischio di morte, lesioni gravi, danni all'apparecchiatura o alle cose.

- Arrestare il drive e il motore prima di configurare i parametri.

- Assicurarsi che il drive non possa essere avviato tramite un interruttore esterno, un comando bus di campo, un segnale di riferimento in ingresso dal pannello di controllo, né dopo il ripristino di una condizione di guasto.

- Scollegare il drive dalla rete elettrica se per motivi di sicurezza è necessario evitare un avviamento del motore involontario.

- Controllare che il drive, il motore e ogni apparecchiatura azionata siano pronti per il funzionamento.

### AVVISO

#### PERICOLO DI SCOSSE ELETTRICHE E INCENDIO

Il convertitore di frequenza può causare una corrente CC nel conduttore di terra su una rete di alimentazione flottante/senza messa a terra quando 1 fase viene messa a terra. Il mancato utilizzo di un dispositivo a corrente residua (RCD) di tipo B può causare scosse elettriche o incendi.

l Utilizzare un dispositivo a corrente residua (RCD) di tipo B sul lato di alimentazione.

<span id="page-29"></span>

### AVVISO

#### PERICOLO SCOSSE ELETTRICHE

La capacità parassita del cavo motore schermato determina correnti di dispersione superiori a 3,5 mA. Una messa a terra non appropriata del convertitore di frequenza può causare morte o lesioni gravi.

- Assicurarsi che le dimensioni minime del conduttore di terra siano conformi alle norme di sicurezza locali per apparecchiature con considerevole corrente di dispersione.

- Utilizzare un conduttore di terra rinforzato in conformità con la norma IEC 60364-5-54 cl. 543.7 o con le norme di sicurezza locali per apparecchiature con corrente di dispersione >3,5 mA.

- Per la messa a terra rinforzata:

Utilizzare un conduttore di terra con una sezione trasversale di almeno 10 mm<sup>2</sup> (8 AWG) in rame o 16 mm<sup>2</sup> (6 AWG) in alluminio, oppure un conduttore di terra aggiuntivo della stessa area della sezione trasversale del conduttore di terra originale come specificato dalla norma IEC 60364-5-54, con una sezione trasversale minima di 2,5 mm<sup>2</sup> (14 AWG) protetto meccanicamente o 4 mm<sup>2</sup> (12 AWG) non protetto meccanicamente.

Utilizzare un conduttore di terra all'interno di un contenitore o comunque protetto per tutta la lunghezza da danni meccanici.

Utilizzare un conduttore di terra inserito in un cavo di potenza multiconduttore con una sezione trasversale minima del conduttore PE di 2,5 mm<sup>2</sup> (14 AWG) che sia permanentemente collegato o collegato da un connettore industriale. Il cavo di potenza a più conduttori deve essere installato con un pressacavo adeguato.

### AVVISO

#### RISCHIO DI GUASTO INTERNO

Un guasto interno nel convertitore di frequenza può provocare gravi lesioni se il convertitore di frequenza non è chiuso correttamente.

- Prima di applicare corrente elettrica, assicurarsi che tutte le coperture di sicurezza siano al loro posto e fissate in modo sicuro.

### AVVISO

#### ISOLAMENTO TERMISTORE

Rischio di lesioni personali o di danni alle apparecchiature.

l Per soddisfare i requisiti di isolamento PELV, utilizzare solo termistori con isolamento rinforzato o doppio.

### AVVISO

#### PERICOLO D'INCENDIO - CONDIZIONE SPECIALE

Open Type/IP20 con condizioni speciali sulle etichette dei prodotti non fornisce una mitigazione completa dei rischi di incendio.

- Installare il drive Open Type/IP20 all'interno di un involucro supplementare o in un'area non combustibile e ad accesso limitato che garantisca un'adeguata protezione contro la propagazione dell'incendio.

### NOTA

#### COLLEGAMENTO A TRIANGOLO A TERRA

Il convertitore di frequenza non è progettato per funzionare su una rete di alimentazione a triangolo a terra.

<span id="page-30"></span>

### NOTA

#### CALORE ECCESSIVO E DANNI MATERIALI

La sovracorrente può generare calore eccessivo all'interno del drive. La mancata applicazione di protezione da sovraccorrente può provocare rischio di incendi e danni materiali.

- Usare dispositivi di protezione aggiuntivi come la protezione fusibili, la protezione da sovraccarichi motore, la protezione del circuito motore (MCP) tra il convertitore di frequenza e il motore per applicazioni con motori multipli.

- Sono necessari dispositivi di protezione per fornire una protezione da cortocircuito e da sovracorrente. Se non sono stati installati in fabbrica, i fusibili e gli interruttori devono comunque essere forniti dall'installatore. Vedere la Guida alla Progettazione per ulteriori informazioni.

### NOTA

#### DANNI AL MOTORE

La protezione da sovraccarico motore non è attiva per impostazione predefinita. La mancata impostazione della funzione ETR significa non proteggere i motori da sovraccarico, con possibili danni al motore in caso di surriscaldamento del motore.

- Per fornire una protezione da sovraccarico motore classe 20, abilitare la funzione ETR. Per ulteriori informazioni vedere la Guida alla Programmazione.

## 1.6 Utensili richiesti

- Ausilio di sollevamento

- Metro a nastro

- Trapano con punte assortite

- Cacciaviti (torx, Phillips, a lama piatta)

- Brugola con bussole da 7–17 mm

- Estensioni prese

- Punzone e/o pinza per lamiera

- Crimpatrice per cavi

## 1.7 Verica della spedizione e del suo contenuto

Assicurarsi che gli elementi forniti e le informazioni sull'etichetta corrispondano all'ordine. L'etichetta del prodotto si trova all'esterno del drive. Utilizzare un lettore di codici a barre Data Matrix ECC 200 compatibile per ottenere il codice modello, il numero di codice, il numero seriale e la data di produzione dal codice 2D sull'etichetta del prodotto.

<span id="page-31"></span>

![](_img/p0031-02.png){width=653px}

![](_img/p0031-03.png){width=8px}

Figura **1: Esempio di etichetta di un prodotto**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Codice</td><td>2</td><td>Codice (P/N) e numero seriale (S/N)</td></tr>
<tr><td>3</td><td>Potenza nominale</td><td>4</td><td>Tensione, frequenza e corrente di ingresso/uscita</td></tr>
<tr><td>5</td><td>Grado di protezione contenitore</td><td>6</td><td>Dimensioni meccaniche</td></tr>
<tr><td>7</td><td>Codice 2D</td><td>8</td><td>Etichetta del prodotto con tempo di scarica</td></tr>
</table>
</div>

## 1.8 Impianto conforme ai requisiti EMC

Per maggiori informazioni, consultare la guida operativa o la guida alla progettazione.

- Usare cavi schermati per l'uscita motore (sono ammessi cavi non schermati in canaline metalliche), il freno, i cavi CC e i cavi di controllo.

- Assicurarsi che i cavi motore, i cavi del freno e i cavi CC siano il più possibile corti per ridurre il livello di interferenza dell'intero sistema. Fornire uno spazio minimo di 200 mm (7,9 pollici) tra cavi di ingresso della rete, cavi motore e cavi di comando.

- Utilizzare pressacavi di collegamento EMC per assicurare un buon contatto elettrico dalla piastra di montaggio al frame metallico del contenitore per mezzo delle viti di montaggio.

- Se i punti di collegamento dello schermo presentano potenziali di tensione differenti, collegare un filo di equalizzazione a bassa impedenza parallelamente al cavo schermato.

- Se si utilizzano relè, cavi di comando, un'interfaccia di segnale, bus di campo o freno collegare lo schermo al contenitore su entrambe le estremità. Se il percorso a terra ha un'impedenza elevata, provoca disturbo o trasporta corrente, interrompere il collegamento dello schermo a una delle estremità per evitare correnti di terra ad anello.

## 1.9 Installazione del drive

<span id="page-32"></span>

### AVVISO

#### PERICOLO DI SCOSSE

Toccare un motore, una rete, una connettore di collegamento CC o un morsetto scoperto può causare la morte o lesioni gravi.

l Per ottenere un grado di protezione IP20, è necessario che tutti i tappi e i coprimorsetti di protezione per i collegamenti del motore, della rete e CC siano installati all'interno del contenitore IP20. Se il tappo e i coprimorsetti non sono installati, il grado di protezione è IP00.

**La posizione di installazione è importante.** Per l'installazione del pannello, vedere la Guida alla Progettazione specifica del prodotto.

La piena corrente di uscita è disponibile quando sono soddisfatte le seguenti condizioni di installazione. Per temperature e altitudini al di fuori di questo intervallo, consultare la sezione _Declassamento_ nella Guida alla Progettazione.

- Temperatura massima dell'aria circostante: consultare l'etichetta del prodotto.

l

l

- Temperatura minima dell'aria circostante: 0<sup>º</sup> C (32<sup>º</sup> F).

- Altitudine <1.000 m (3.280 piedi) sopra il livello del mare.

1. Identificare le dimensioni del contenitore. Vedere Figura <u>1.</u>

2. Identificare eventuali opzioni che richiedono un cablaggio e una configurazione aggiuntivi utilizzando il codice tipo. Vedere il punto 1 nella sezione _Illustrazioni_ .

Tramite la scansione del codice QR sulla copertina si apre la pagina di ricerca della documentazione. Utilizzare il numero dell'opzione per cercare la documentazione correlata. Ad esempio, utilizzare MCA 120 per cercare la documentazione relativa a VLT® PROFINET MCA 120.

3. Assicurarsi che l'ambiente operativo e l'installazione elettrica soddisfino i seguenti requisiti.

   - a. Interni non condizionati/grado di inquinamento 2.

   - b. Categoria di sovratensione 3.

4. Esaminare lo schema elettrico. Vedere il punto 2 nella sezione _Illustrazioni_ .

Tutti i fili devono essere conformi alle norme locali e nazionali relative ai requisiti in termini di sezioni trasversali e temperature ambiente. Collegamenti allentati possono causare guasti all'apparecchiatura o prestazioni ridotte. Serrare i morsetti secondo il valore di coppia corretto mostrato nel passaggio 9 della sezione _Illustrazioni_ .

5. Controllare le specifiche del fusibile e dell'interruttore automatico. In alcuni casi una dimensione meccanica specifica è indicata tra parentesi, a indicare che l'elemento si applica solo a quella dimensione meccanica specifica. Vedere il passaggio 3 della sezione _Illustrazioni_ .

Questo drive è adatto per l'uso su un circuito in grado di fornire 100 kA di corrente nominale di cortocircuito (SCCR) a 480/600 V. Per i valori nominali dell'interruttore e dell'SCCR dell'interruttore, vedere la Guida alla Progettazione specifica del prodotto.

6. Rivedere le specifiche del cavo di potenza. Il passaggio 4 nella sezione _Illustrazioni_ mostra le dimensioni massime dei cavi.

Utilizzare un filo di rame con una resistenza minima di 70<sup>º</sup> C (158<sup>º</sup> F). Per il filo di alluminio consultare la Guida alla Progettazione specifica del prodotto.

7. Installare il drive seguendo i passaggi numerati nella sezione _Illustrazioni_ . Alcune illustrazioni si riferiscono a dimensioni meccaniche specifiche e sono contrassegnate come tali.

   - a. Fissare al drive i componenti della busta per accessori. Vedere il passaggio 5 della sezione _Illustrazioni_ .

<span id="page-33"></span>

Osservare l'etichetta del prodotto per identificare il tipo di protezione (Chassis/IP20 o Tipo 1/IP21). In alcune regioni le parti IP21 possono essere installate in fabbrica. Tuttavia, queste parti devono essere temporaneamente rimosse per installare altri accessori e il cavo di potenza.

- b. Montare il drive su o contro una superficie di montaggio solida, non combustibile, come cemento o metallo. Assicurare un corretto raffreddamento fornendo uno spazio minimo sopra e sotto il drive. Vedere il passaggio 6 della sezione _Illustrazioni_ .

- c. Praticare delle aperture nella piastra ingresso cavo. Vedere il passaggio 7 della sezione _Illustrazioni_ .

- d. Installare i cavi di controllo. Vedere il passaggio 8 della sezione _Illustrazioni_ .

- e. Installare il cablaggio di terra, quindi il cablaggio del motore e quindi il cablaggio di rete. Vedere il passaggio 9 della sezione _Illustrazioni_ .

Per le unità di tipo 1/IP21, installare le parti ombreggiate mostrate al punto 5.1 nella sezione _Illustrazioni_ .

   - f. Disporre i cavi di comando sul lato sinistro di tutti i drive ad eccezione di B3. Per i drive B3, disporre i cavi di comando sul lato destro.

8. Fissare saldamente il coperchio al drive.

9. Eseguire l'impostazione iniziale del drive e del motore. Consultare la Guida alla Programmazione specifica del prodotto.

Le opzioni di sicurezza funzionale richiedono un cablaggio supplementare e la configurazione dei parametri. Vedere la guida operativa specifica sulla sicurezza funzionale, come la _Guida operativa Safe Torque Off_ , per maggiori informazioni sull'installazione dell'opzione di sicurezza.

## 1.10 Modalità incendio/emergenza

Durante il funzionamento in modalità incendio/emergenza, il convertitore di frequenza può essere programmato per sacrificarsi in modo che le applicazioni (ad esempio la ventilazione o le pompe dell'acqua) continuino a funzionare il più a lungo possibile.

Prima di attivare la modalità incendio/emergenza, assicurarsi che tutti i parametri rilevanti per il motore e l'applicazione siano configurati correttamente. Danfoss consiglia di far funzionare l'applicazione dalla velocità minima a quella massima e di arrestarla completamente per verificare che funzioni correttamente senza attivare avvisi o allarmi sul pannello di controllo locale. Il mancato completamento di questo passaggio prima dell'attivazione della modalità incendio/emergenza può comportare la perdita della garanzia. Per ulteriori istruzioni sulla configurazione della modalità incendio/emergenza, vedere il gruppo di parametri 24-** Funzioni dell'applicazione 2 nella Guida alla Programmazione specifica del prodotto o contattare l'ufficio Danfoss locale.

## 1.11 Perdite di potenza ed efficienza

Per i dati sulle perdite di potenza, quali le perdite di carico parziali, vedere <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-34"></span>
