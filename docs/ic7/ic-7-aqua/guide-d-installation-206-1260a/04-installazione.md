# 1 Installazione

## 1.1 Consapevolezza in materia di sicurezza e installazione

Insieme al convertitore di frequenza vengono fornite una guida di installazione e una guida alla sicurezza. Prima di installare il convertitore di frequenza, leggere tutte le linee guida e le precauzioni di sicurezza contenute nella guida alla sicurezza (BH319740379644). Per dettagli sulla cyber security, vedere _Caratteristiche di Sicurezza_ nella _guida applicativa dell'HVCAR serie iC7_ (AB528130368657) o nella _guida applicativa del convertitore di frequenza Aqua Drive serie iC7_ (AB493837940842). È possibile accedere a ulteriore documentazione, tra cui una guida alla progettazione e una guida applicativa, scansionando il codice QR sulla copertina anteriore.

## 1.2 Utensili richiesti

- Ausilio di sollevamento

- Nastro di misurazione

- Brugola con prolunghe e prese da 8, 13, 17, 19 mm

- Cacciaviti per viti Torx e intaglio semplice (T20, T25, SL1 e SL2)

- Crimpatrice per cavi

- Punzone e/o pinza punzonatrice per piastra ingresso cavo

## 1.3 Verica della spedizione e del suo contenuto

Assicurarsi che gli elementi forniti e le informazioni sulle etichette del prodotto corrispondano alla conferma d'ordine. L'etichetta del prodotto si trova nell'angolo in basso a destra della porta esterna e anche all'interno del convertitore. Utilizzare un lettore di codici a barre Data Matrix ECC 200 compatibile per ottenere il codice modello, il numero di codice, il numero seriale e la data di produzione dal codice 2D sull'etichetta del prodotto.

![](_img/p0017-14.png){width=682px}

**Figura 1: Esempio di etichetta di un prodotto**

<span id="page-18"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Codice modello (il codice 2D mostra il codice modello completo)</td><td>2</td><td>Numero di codice, numero seriale, data di fabbricazione (AASS)</td></tr>
<tr><td>3</td><td>Potenza nominale</td><td>4</td><td>Tensione, frequenza e corrente di ingresso e di uscita</td></tr>
<tr><td>5</td><td>Codice di conformità utilizzato sul certificato</td><td>6</td><td>Codice 2D</td></tr>
<tr><td>7</td><td>Sigla frame</td><td>8</td><td>Sigla scheda di controllo</td></tr>
</table>
</div>

## 1.4 Impianto conforme ai requisiti EMC

Per un'installazione conforme ai requisiti EMC, fare riferimento alla Guida alla Progettazione o al funzionamento e seguire le istruzioni per l'installazione elettrica.

- Usare cavi schermati per il motore (sono ammessi cavi non schermati in canaline e i cavi di controllo.

- Collegare lo schermo dei contenitori a entrambe le estremità. Se i punti di collegamento dello schermo presentano potenziali di tensione differenti, collegare un filo di equalizzazione a bassa impedenza parallelamente al cavo schermato. In caso contrario, interrompere il collegamento dello schermo a una delle estremità per evitare correnti di terra ad anello.

- Assicurarsi che i cavi motore siano i più corti possibile per ridurre il livello di interferenza dell'intero sistema.

- Lasciare uno spazio minimo di 200 mm (7,9 pollici) tra l'ingresso della rete, i cavi motore e i cavi di comando.

- Condurre le correnti dallo schermo del cavo motore all'unità utilizzando una piastra EMC con pressacavo o passacavo per cablaggio. È necessario assicurare un buon contatto elettrico dalla piastra di montaggio allo chassis del convertitore di frequenza per mezzo delle viti di montaggio.

### NOTA

#### LIMITI DI EMISSIONI EMC

Questo convertitore di frequenza può interferire con la ricezione radio e non è conforme ai limiti di emissione per la categoria C1. Con il filtro RFI scollegato, il convertitore di frequenza soddisfa i limiti della categoria C4, ma non quelli della categoria C2.

- Non utilizzare in ambienti residenziali.

- Contattare Danfoss per assistenza sulla conformità C4.

## 1.5 Installazione del convertitore di frequenza

La posizione di installazione è importante. La piena corrente di uscita è disponibile quando sono soddisfatte le seguenti condizioni di installazione. Per temperature e altitudini al di fuori di questo intervallo, consultare la sezione _Declassamento_ nella Guida alla Progettazione.

   - Temperatura aria ambiente massima per funzionamento con sovraccarico basso: 40<sup>º</sup> C (104<sup>º</sup> F) in media nelle 24 ore e 45<sup>º</sup> C (113<sup>º</sup> F)

- Temperatura aria ambiente massima per funzionamento con sovraccarico basso: 40<sup>º</sup> C (104<sup>º</sup> F) in media nelle 24 ore e 45<sup>º</sup> C (113<sup>º</sup> F) per 1 ora. Per sovraccarico elevato, temperatura aria ambiente massima: 45<sup>º</sup> C (113<sup>º</sup> F) in media nelle 24 ore e 50<sup>º</sup> C (122<sup>º</sup> F) per 1 ora.

   - Temperatura aria ambiente minima: -30<sup>º</sup> C (-22<sup>º</sup> F).

- l

   - Altitudine <1.000 m (3.280 piedi) sopra il livello del mare.

- l

1. Identificare le sigle del frame e della scheda di controllo. Vedere **<u>Figura</u>** <u>1.</u>

2. Assicurarsi che l'ambiente operativo e l'installazione elettrica soddisfino i seguenti standard.

   - a. Interni non condizionati/grado di inquinamento 2.

   - b. Categoria di sovratensione 3.

3. Esaminare lo schema elettrico in base alla sigla della scheda di controllo. Vedere il passaggio 1 nella sezione _Illustrazioni_ .

<span id="page-19"></span>

Tutti i fili devono essere conformi alle norme locali e nazionali relative ai requisiti in termini di sezioni trasversali e temperature ambiente. Collegamenti allentati possono causare guasti all'apparecchiatura o prestazioni ridotte. Serrare i morsetti secondo il valore di coppia corretto mostrato nel passaggio 8 della sezione _Illustrazioni_ .

4. Rivedere le specifiche dei fusibili. Vedere il passaggio 2 nella sezione _Illustrazioni_ .

Questo prodotto è adatto per l'uso su un circuito in grado di fornire 100 kA di corrente nominale di cortocircuito (SCCR) alla rispettiva tensione nominale del convertitore. Per i dettagli, vedere l'etichetta del prodotto. Per la corrente nominale di cortocircuito per le varianti con sezionatore integrato o interruttore automatico/controllore motore combinato, vedere la Guida alla progettazione. Per le installazioni IEC con fusibili a semiconduttore, utilizzare un'adeguata protezione del circuito di derivazione secondo le norme locali.

5. Rivedere le specifiche del cavo di potenza. Vedere il passaggio 3 nella sezione _Illustrazioni_ .

Utilizzare un filo di rame con una resistenza minima di 70<sup>º</sup> C (158<sup>º</sup> F). Per il conduttore in alluminio, vedere la guida alla progettazione.

6. Installare il convertitore di frequenza seguendo i passaggi numerati nella sezione _Illustrazioni_ . Alcune illustrazioni/passaggi riguardano denominazioni specifiche del telaio e sono contrassegnate come tali. Se l'illustrazione o il passaggio sono validi per tutte le varianti, il secondo carattere della sigla frame viene sostituito da una x. ad esempio, Fx09 indica FA09, FB09a, FB09c, FK09a e FK09c. Nei casi in cui vengono utilizzate le sigle frame FK09 o FK10, l'illustrazione/il passaggio include sia la versione standard (a) che quella allungata (c).

- a. Rimuovere o aprire il pannello anteriore/la porta utilizzando un cacciavite T25.

- b. Rimuovere eventuali pannelli di protezione da contatto.

- c. Collegare i componenti contenuti nella busta per accessori al convertitore di frequenza (passaggio illustrativo 4).

Per questo passaggio, i componenti della busta per accessori sono mostrati ombreggiati nell'illustrazione.

- d. Montare il drive su o contro una superficie di montaggio solida, non combustibile, come cemento o metallo. Vedere il passaggio 5 nella sezione _Illustrazioni_ . Se configurato con l'opzione pannello di accesso del dissipatore, lasciare spazio per il pannello di accesso.

FK09a/FB09a, FK09c/FB09c e FK10a/FB10a possono essere standalone se installati con il kit piedistallo opzionale.

   - e. Assicurare un raffreddamento adeguato lasciando lo spazio necessario intorno al convertitore di frequenza. Le installazioni con montaggio a parete richiedono una distanza in alto e in basso di 225 mm (8,9 pollici), mentre le installazioni con montaggio a pavimento richiedono solo una distanza in alto di 225 mm (8,9 pollici).

   - f. Praticare delle aperture nella piastra ingresso cavo. Vedere il passaggio 6 nella sezione _Illustrazioni_ .

   - g. Individuare i morsetti per le estensioni di funzionalità, il bus di campo, l'alimentazione e i collegamenti a massa. Vedere il passaggio 7 nella sezione _Illustrazioni_ .

   - h. Installare i cavi motore, di rete e di messa a terra PE. Vedere il passaggio 8 nella sezione _Illustrazioni_ .

   - i. Installare i cavi di controllo. Vedere il passaggio 9 nella sezione _Illustrazioni_ .

   - j. Posare il cavo di comando sul lato sinistro del contenitore utilizzando i fermacavi. Vedere il passaggio 10 nella sezione _Illustrazioni_ .

   - k. Riposizionare i pannelli di protezione da contatto.

7. Fissare saldamente il coperchio al convertitore di frequenza utilizzando un cacciavite T25. Serrare i dispositivi di fissaggio a 2,3 Nm (20 pollici-libbre).

<span id="page-20"></span>

8. Eseguire l'impostazione iniziale del drive e del motore. Consultare la _guida applicativa del'Aqua Drive serie iC7_ o la _guida applicativa dell'HVACR iC7_ .

9. Configurare il bus di campo. Consultare la Guida operativa del bus di campo iC7 appropriata.

## 1.6 Sicurezza funzionale (Safe Torque Off)

Il convertitore di frequenza viene spedito con tutti gli ingressi di sicurezza diseccitati. Senza cablaggio supplementare verso le morsettiere I/O sicure (X31 e X32), la funzione STO è sempre attiva e il motore non gira. Per ulteriori informazioni, fare riferimento alla _Guida operativa per la sicurezza funzionale di Aqua Drive iC7 e HVACR iC7_ (136R0448).

- Per disabilitare la funzione STO, collegare i cavi del ponticello ai morsetti X31 e X32. Vedere il passaggio 9 nella sezione _Illustrazioni_ .

- Per utilizzare la funzione STO, collegare un dispositivo di sicurezza a una o a entrambe le morsettiere I/O sicure. Vedere il passaggio 1 nella sezione _Illustrazioni_ . Per evitare guasti o avvisi errati, tutte le morsettiere I/O sicure inutilizzate devono essere disabilitate utilizzando cavi a ponticello o una clip per ponticello. Nella busta per accessori è inclusa una clip per ponticello.

### AVVISO

#### ROTAZIONE RESIDUA

La funzione STO può essere utilizzata per qualsiasi tipo di motore. Possono verificarsi 2 guasti nel semiconduttore di potenza del convertitore di frequenza. I guasti possono causare una rotazione residua. La rotazione può essere calcolata come angolo = 360/ (numero di poli).

- Assicurarsi che questa rotazione residua non costituisca un rischio per la sicurezza. Tale situazione non è pertinente ai motori a induzione.

### NOTA

È necessario un test riuscito di messa in funzione dell'STO dopo l'installazione iniziale e dopo ogni modifica successiva dell'impianto o applicazione che preveda l'impiego della stessa.

#### Test di messa in funzione

Esistono due tipi di test di messa in funzione, a seconda che il parametro STO sia impostato per il riavvio manuale (M) o automatico (A). Per ulteriori informazioni sul parametro STO, vedere la Guida applicativa.

- Se il _parametro 7.3.1 Safe Torque Off Response_ = _Fault, reset required_ (Risposta Safe Torque Off = Errore, ripristino necessario), eseguire i passaggi contrassegnati con una "M".

- Se il _parametro 7.3.1 Safe Torque Off Response_ = _Warning, no reset required_ (Risposta Safe Torque Off = Avviso, non è necessario alcun ripristino), eseguire i passaggi contrassegnati con una "A".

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
</table>
</div>

<span id="page-21"></span>

**Tabella 1: Test di messa in funzione per la funzionalità STO - (continua)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tipo di test</strong></th><th><strong>Fasi della messa in funzione</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Riapplicare l'alimentazione a 24 V CC a entrambi i morsetti di ingresso STO.</td><td></td></tr>
<tr><td>M/–</td><td>Verificare che il motore rimanga in rotazione libera e che tutti i relè collegati rimangano attivati.</td><td></td></tr>
<tr><td>M/–</td><td>Inviare un segnale di ripristino tramite bus di campo, I/O digitale o pannello di controllo.</td><td></td></tr>
<tr><td>M/A</td><td>Verificare che il motore si avvii e funzioni nell'intervallo di velocità originale.</td><td></td></tr>
</table>
</div>

## 1.7 Perdite di potenza ed efficienza

Per i dati sulle perdite di potenza, incluse le perdite di carico parziali, vedere <u>https://energy.mydrive.danfoss.com</u>

<span id="page-22"></span>
