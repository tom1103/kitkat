# 1 Instalace

## 1.1 Povědomí o bezpečnosti a instalaci

K měniči je přiložena stručná instalační příručka a bezpečnostní příručka. Před zahájením instalace měniče si přečtěte všechny bezpečnostní pokyny a opatření v této bezpečnostní příručce (BH319740379644). Pro podrobnosti o kybernetické bezpečnosti viz _Bezpečnostní funkce_ v _průvodci aplikací iC7 Series HVACR_ (AB528130368657) nebo v _průvodci aplikací iC7 Series Aqua_ (AB493837940842). Další dokumentaci – včetně příručky projektanta a průvodce aplikacemi – získáte naskenováním QR kódu na předním krytu.

## 1.2 Potřebné nářadí

- Zdvihací zařízení

- Měřicí pásmo

- Klíč s nástavci a nástrčnými klíči 8, 17, 19 mm

- Šroubováky Torx a ploché (T15, T20, T25, T30, T40, T50, SL1 a SL2)

- Krimpovací kleště

- Průbojník na plech a/nebo kleště pro vstupní kabelovou desku

## 1.3 Kontrola zásilky a jejího obsahu

Přesvědčte se, zda obsah balení a informace na typovém štítku odpovídají objednávce. Typový štítek je umístěn na horní straně měniče. Pomocí kompatibilní čtečky čárových kódů Data Matrix ECC 200 zjistěte kód modelu, objednací číslo, sériové číslo a datum výroby z 2D kódu na štítku výrobku.

![](_img/p0040-14.png){width=683px}

Obrázek **1: Příklad typového štítku**

- 1 Kód modelu (2D kód zobrazuje kompletní kód modelu) 2 Objednací číslo, sériové číslo, datum výroby (RRTT) 3 Jmenovitý výkon 4 Vstupní a výstupní napětí, frekvence a proud 5 Kód shody použitý v certifikátu 6 2D kód 7 Označení konstrukce 8 Označení řídicí desky

## 1.4 EMC kompatibilní instalace

Informace o EMC kompatibilní instalaci naleznete v příručce projektanta. Dodržujte pokyny k elektrické instalaci.

- Použijte stíněné kabely (nestíněné kabely v kovovém kabelovodu jsou přípustné) pro motorové kabely, meziobvod a řídicí kabely.

<span id="page-41"></span>

- Na obou koncích připojte stínění ke krytí. Pokud mají připojovací body stínění rozdíl napěťových potenciálů, připojte vyrovnávací vodič s nízkou impedancí paralelně ke stíněnému kabelu. Jinak stínění na jednom konci přerušte, abyste zamezili smyčkám zemního proudu.

- Aby byla snížena úroveň rušení z celého systému, zkraťte co nejvíce kabely motoru a kabely DC.

- Mezi napájecími, motorovými a řídicími kabely musí být minimální vzdálenost 200 mm (7,9 palce) (pokud je to možné).

- Proudy ze stínění motorového kabelu veďte zpět do jednotky pomocí desky EMC a kabelových svorek nebo kabelových průchodek. Zajistěte dobrý elektrický kontakt desky EMC a šasi frekvenčního měniče přes montážní šrouby.

- Díly označené ( ! ) musí být nainstalovány. Viz krok 4 v části _Obrázky_ .

### OZNÁMENÍ

#### LIMITY EMISÍ EMC

Tato jednotka může ovlivňovat rádiový příjem a nesplňuje limity emisí pro kategorii C1. Když je RFI filtr odpojen, měnič splňuje limity kategorie C4, ale ne kategorie C2.

- Nepoužívejte v obytných prostorách.

- Potřebujete-li pomoc se shodou s C4, obraťte se na společnost Danfoss.

## 1.5 Instalace měniče

### VÝSTRAHA

#### NEBEZPEČÍ ÚRAZU ELEKTRICKÝM PROUDEM

Pokud byste se dotkli nezakryté zástrčky nebo svorky připojení motoru, napájení nebo meziobvodu, hrozí smrt nebo vážný úraz.

- Všechny ochranné kryty zástrček a svorek pro připojení motoru, napájení nebo meziobvodu musí být nainstalovány uvnitř krytí IP20, aby byla zajištěna třída ochrany IP20. Bez nainstalovaných krytů zástrček a svorek platí třída ochrany IP00.

Místo instalace je důležité. Plný výstupní proud je k dispozici, když jsou splněny následující instalační podmínky. Informace o teplotách a nadmořských výškách mimo tento rozsah naleznete v části _Odlehčení_ v příručce projektanta.

- Maximální teplota okolního vzduchu: 40<sup>º</sup> C (104<sup>º</sup> F) při nízkém přetížení nebo 50<sup>º</sup> C (122<sup>º</sup> F) při vysokém přetížení.

- Minimální teplota okolního vzduchu: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Nadmořská výška < 1 000 m (3 280 ft).

   1. Identifikujte označení konstrukce a řídicí desky. Viz <u>Obrázek 1.</u>

   2. Zajistěte, aby provozní prostředí a elektrická instalace splňovaly následující standardy:

      - a. Vnitřní prostory bez klimatizace/stupeň znečištění 2.

      - b. Kategorie přepětí 3.

   3. Zkontrolujte schéma zapojení podle označení řídicí desky. Viz krok 1 v části _Obrázky_ .

Veškerá kabeláž musí vyhovovat platným národním a místním předpisům pro průřezy kabelů a okolní teplotu. Uvolněné spoje mohou způsobit poruchy zařízení nebo zhoršení výkonu. Utáhněte svorky správným momentem uvedeným v kroku 7 v části _Obrázky_ .

4. Zkontrolujte specifikace pojistek. Viz krok 2 v části _Obrázky_ .

Výrobek je vhodný pro použití v obvodu se zkratovým proudem (SCCR) maximálně 100 kA při příslušném jmenovitém napětí měniče. Podrobnosti naleznete na typovém štítku výrobku. Jmenovitý pro varianty s vestavěným jističem nebo

<span id="page-42"></span>

vypínačem/kombinací řízení motoru naleznete v Příručce projektanta. U instalací IEC s polovodičovými pojistkami použijte vhodnou ochranu větve obvodu podle místních předpisů.

5. Zkontrolujte specifikace napájecího kabelu. Viz krok 3 v části _Obrázky_ .

Použijte měděný vodič s minimální charakteristikou 70<sup>º</sup> C (158<sup>º</sup> F) pro skříně Fx02–Fx07 a 90<sup>º</sup> C (194<sup>º</sup> F) pro skříně Fx08 . Informace pro hliníkový vodič naleznete v příručce projektanta.

6. Nainstalujte frekvenční měnič podle očíslovaných kroků v části Obrázky. Některé ilustrace/kroky se týkají konkrétních označení rámu a jsou takto označeny. Pokud se obrázek nebo krok týká všech variant, je 2. znak v označení rámu nahrazen znakem x – například Fx06 označuje FA06, FB06 a FK06.

   - a. Instalute součástky ze sady s příslušenstvím na měnič. Viz krok 4 v části _Obrázky_ .

   - b. Měnič namontujte na pevný, nehořlavý montážní povrch, např. na beton nebo kov. Viz krok 5 v části _Obrázky_ . Zajistěte dostatečné chlazení tím, že dodržíte minimální volný prostor (C) nad a pod měničem.

   - c. U konstrukcí FB06–FB08 a FK06–FK08 odstraňte ze základny měniče vstupní kabelovou desku. Připravte vstupní kabelovou desku, jak je znázorněno v kroku 6 v sekci _Obrázky_ . Nakonec namontujte zpět vstupní kabelovou desku.

Některé vstupní kabelové desky se dodávají s předvrtanými otvory.

Pro konstrukce FB06–FB08 se těsnění, které obklopuje vstupní kabelovou desku zobrazenou v kroku 6.4 v sekci _Obrázky_ , nachází v sadě s příslušenstvím.

   - d. Nainstalujte a připojte motor, napájecí a uzemňovací kabely podle pokynů uvedených v kroku 7 v sekci _Obrázky_ . Pro konstrukce FB06–FB08 vložte odizolovaný kabel, dokud se kryt kabeláže nedotkne plastové stěny (A), jak je znázorněno v kroku 7.6 v sekci _Obrázky_ .

   - e. Připojte řídicí kabely. Viz krok 8 v části _Obrázky_ .

   - f. Veďte řídicí kabely směrem k levé straně měniče. Zajistěte řídicí kabely pomocí stíněných upevňovacích bodů, jak je znázorněno v kroku 9 v sekci _Obrázky_ .

7. Pevně upevněte kryt k měniči.

8. Proveďte počáteční nastavení měniče a motoru. Konzultujte _průvodce aplikací iC7 Series Aqua_ nebo _průvodce aplikací iC7 HVACR_ .

9. Nakonfigurujte komunikační sběrnici. Viz příslušná uživatelská příručka komunikační sběrnice iC7.

## 1.6 Provozní bezpečnost (Safe Torque Off)

U frekvenčního měniče jsou při dodání všechny bezpečné vstupy deaktivovány. Bez dalšího zapojení do svorkovnic bezpečných vstupů a výstupů (X31 a X32) je funkce STO vždy aktivní a motor se neotáčí. Další informace naleznete v _uživatelské příručce k provozní bezpečnosti řady iC7-Aqua a iC7-HVACR_ (136R0448).

- Chcete-li funkci STO vypnout, nainstalujte na svorky X31 a X32 propojky. Viz krok 8 v části _Obrázky_ .

- Chcete-li použít funkci STO, připojte bezpečnostní zařízení k jedné nebo k oběma svorkovnicím bezpečných vstupů a výstupů. Viz krok 1 v části _Obrázky_ . Aby nedocházelo k chybným poruchám nebo varováním, nepoužité svorkovnice bezpečných vstupů a výstupů musí být deaktivovány pomocí propojek. Jedna propojka je součástí sady s příslušenstvím.

**VÝSTRAHA**

#### ZBYTKOVÁ ROTACE

Funkci STO lze použít pro libovolný typ motoru. Ve výkonovém polovodiči měniče se mohou vyskytnout 2 poruchy. Zbytkové otáčení může být způsobeno poruchami. Rotaci lze vypočítat jako Úhel = 360/(počet dvojpólů).

l Zajistěte, aby toto zbytkové otáčení nepředstavovalo bezpečnostní riziko. U indukčních motorů není tato situace podstatná.

<span id="page-43"></span>

### OZNÁMENÍ

Úspěšná zkouška funkce STO je vyžadována po počáteční instalaci a po každé následné změně instalace nebo aplikace zahrnující funkci STO.

#### Test uvedení do provozu

Existují 2 typy testů uvedení do provozu podle toho, zda je parametr STO nakonfigurován na ruční restartování (M) nebo automatické restartování (A). Další informace o parametru STO naleznete v průvodci aplikací.

- Pokud _parametr 7.3.1 Safe Torque Off Response_ = _Poplach - reset vyžadován_ , proveďte kroky označené písmenem „M“.

- Pokud _parametr 7.3.1 Safe Torque Off Response_ = _Výstraha - reset není vyžadován_ , proveďte kroky označené písmenem „A“.

Tabulka **1: Test uvedení do provozu pro funkci STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Typ testu</strong></th><th><strong>Kroky při uvedení do provozu</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Zapněte frekvenční měnič.</td><td></td></tr>
<tr><td>M/A</td><td>Ověřte, že nedošlo k žádným bezpečnostním poruchám.</td><td></td></tr>
<tr><td>M/A</td><td>Spusťte motor.</td><td></td></tr>
<tr><td>M/A</td><td>Bez přerušení síťového napájení odpojte napájecí napětí 24 V DC z obou vstupních svorek STO pomocí bezpečnostního zařízení.</td><td></td></tr>
<tr><td>M/A</td><td>Ověřte, zda motor volně doběhne. Tento proces může chvíli trvat.</td><td></td></tr>
<tr><td>M/A</td><td>Zkontrolujte, zda je na ovládacím panelu nebo v protokolu událostí zobrazena aktivace STO.</td><td></td></tr>
<tr><td>M/A</td><td>Pokud je použita zpětná vazba STO, zkontrolujte aktivaci STO kontrolou stavu zpětné vazby STO.</td><td></td></tr>
<tr><td>M/A</td><td>Znovu přiveďte napětí 24 V DC na obě vstupní svorky STO.</td><td></td></tr>
<tr><td>M/–</td><td>Zkontrolujte, zda motor zůstane ve stavu volného doběhu a všechna připojená relé zůstanou akti-vována.</td><td></td></tr>
<tr><td>M/–</td><td>Odešlete signál resetu prostřednictvím komunikační sběrnice, digitálního vstupu/výstupu nebo ovládacího panelu.</td><td></td></tr>
<tr><td>M/A</td><td>Zkontrolujte, zda se motor rozběhne a běží v původním rozsahu otáček.</td><td></td></tr>
</table>
</div>

## 1.7 Výkonové ztráty a účinnost

Údaje o výkonových ztrátách včetně ztrát při částečném zatížení naleznete na adrese <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-44"></span>
