# 1 Instalace

## 1.1 Povědomí o bezpečnosti a instalaci

K měniči je přiložena stručná instalační příručka a bezpečnostní příručka. Před zahájením instalace si přečtěte všechny bezpečnostní pokyny a opatření v této bezpečnostní příručce (136R0243). Podrobnosti o kybernetické bezpečnosti naleznete v části Bezpečnostní funkce v průvodci aplikací (136R0283). Příručka projektanta a průvodce aplikací jsou k dispozici ke stažení na adrese <u>[https://www.danfoss.com/](https://www.danfoss.com/service-and-support)</u>

<u>[service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Potřebné nářadí

- Zdvihací zařízení

- Měřicí pásmo

- Klíč s nástavci a nástrčnými klíči 8, 17, 19 mm

- Šroubováky Torx a rovné (T25, SL1 a SL2)

- Krimpovací kleště

- Průbojník na plech a/nebo kleště pro vstupní kabelovou desku

## 1.3 Kontrola zásilky a jejího obsahu

Přesvědčte se, zda obsah balení a informace na typovém štítku odpovídají objednávce. Typový štítek je umístěn na horní straně měniče.

![](_img/p0035-16.png){width=684px}

**Obrázek 1: Příklad typového štítku**

- **1** Kód modelu (2D kód zobrazuje kompletní kód modelu) **2** Objednací číslo, sériové číslo, datum výroby (RRTT) **3** Jmenovitý výkon **4** Vstupní a výstupní napětí, frekvence a proud **5** Označení konstrukce **6** Kód shody

- **7** 2D kód – dostupný pomocí čtečky čárových kódů kompatibilní s Datamatrix ECC 200 – obsahuje kód modelu, objednací číslo, sériové číslo a datum výroby

<span id="page-36"></span>

## 1.4 Instalace vyhovující EMC

Informace o instalaci vyhovující EMC naleznete v návodu k používání nebo v příručce projektanta. Dodržujte pokyny k elektrické instalaci.

- Použijte stíněné kabely pro výstup motoru (nestíněné kabely v kovovém kabelovodu jsou přípustné), brzdu, meziobvod a řídicí kabely.

- Na obou koncích připojte stínění ke krytí. Pokud mají připojovací body stínění rozdíl napěťových potenciálů, připojte vyrovnávací vodič s nízkou impedancí paralelně ke stíněnému kabelu. Jinak stínění na jednom konci přerušte, abyste zamezili smyčkám zemního proudu.

- Aby byla snížena úroveň rušení z celého systému, zkraťte co nejvíce kabely motoru, brzdy a meziobvodu.

- Mezi napájecími, motorovými a řídicími kabely musí být minimální vzdálenost 200 mm (7,9 palce) (pokud je to možné).

- Sveďte proudy zpět do měniče pomocí desky EMC. Zajistěte dobrý elektrický kontakt desky EMC a šasi frekvenčního měniče přes montážní šrouby.

- Díly označené ( ! ) musí být nainstalovány. Viz krok 4 v části Obrázky.

## 1.5 Instalace měniče

### VÝSTRAHA

#### NEBEZPEČÍ ÚRAZU ELEKTRICKÝM PROUDEM

Pokud byste se dotkli nezakryté zástrčky nebo svorky připojení motoru, napájení nebo meziobvodu, hrozí smrt nebo vážný úraz.

- Všechny ochranné kryty zástrček a svorek pro připojení motoru, napájení nebo meziobvodu musí být nainstalovány uvnitř krytí IP20, aby byla zajištěna třída ochrany IP20. Bez nainstalovaných krytů zástrček a svorek platí třída ochrany IP00.

Místo instalace je důležité. Plný výstupní proud je k dispozici, když jsou splněny následující instalační podmínky. Informace o teplotách a nadmořských výškách mimo tento rozsah naleznete v části Odlehčení v příručce projektanta.

- Maximální teplota okolního vzduchu: 45 °C (113 °F) průměr za 24 hodin a 50 °C (122 °F) za 1 hodinu.

- Minimální teplota okolního vzduchu: -30 °C (-22 °F).

- Nadmořská výška < 1 000 m (3 280 ft) nad mořem.

   **1.** Identifikujte označení rámu. Viz **<u>Obrázek</u>** <u>1.</u>

   **2.** Zajistěte, aby provozní prostředí a elektrická instalace splňovaly následující standardy.

      - **a.** Vnitřní prostory bez klimatizace/stupeň znečištění 2.

      - **b.** Kategorie přepětí 3.

   **3.** Zkontrolujte schéma zapojení. Viz obrázek, krok 1.

Veškerá kabeláž musí vyhovovat platným národním a místním předpisům pro průřezy kabelů a okolní teplotu. Uvolněné spoje mohou způsobit závady zařízení nebo zhoršení výkonu. Utáhněte svorky správným momentem uvedeným na obrázku, krok 8.

**4.** Zkontrolujte specifikace pojistek. Viz obrázek, krok 2.

Měnič je vhodný pro použití v obvodu dodávajícím zkratový proud (SCCR) maximálně 100 kA při příslušném jmenovitém napětí měniče. Jmenovité hodnoty SCCR jističe/kombinované řídicí jednotky motoru a hlavního vypínače naleznete v příručce projektanta.

**5.** Zkontrolujte specifikace napájecího kabelu. Viz obrázek, krok 3.

<span id="page-37"></span>

Použijte měděný vodič s minimální charakteristikou 70 °C (158 °F) pro skříně Fx02–Fx07 a 90 °C (194 °F) pro skříně Fx08. Informace pro hliníkový vodič naleznete v příručce projektanta.

**6.** Nainstalujte frekvenční měnič podle očíslovaných kroků v části Obrázky. Některé ilustrace/kroky se týkají konkrétních označení rámu a jsou takto označeny. Pokud se obrázek nebo krok týká všech variant, je 2. znak v označení rámu nahrazen znakem x – například Fx06 označuje FA06, FB06 a FK06.

   - **a.** Připevněte součásti ze sady s příslušenstvím k měniči (obrázek, krok 4).

   - **b.** Měnič namontujte na pevný, nehořlavý montážní povrch, např. na beton nebo kov. Zajistěte dostatečné chlazení tím, že dodržíte minimální volný prostor nad a pod měničem (obrázek, krok 5).

   - **c.** U rámů FK06–FK08 vyvrtejte otvory pro kabely ve vstupní kabelové desce a nainstalujte kabelové průchodky (obrázek, krok 6).

   - **d.** Nainstalujte řídicí kabely (obrázek, krok 7).

   - **e.** Nainstalujte kabely motoru, napájení a uzemnění (obrázek, krok 8).

   - **f.** Veďte řídicí kabely po straně měniče (obrázek, krok 9).

**7.** Pevně upevněte kryt k měniči.

**8.** Proveďte počáteční nastavení měniče a motoru. Podívejte se do příručky Průvodce průmyslových aplikací řady iC7.

**9.** Nakonfigurujte komunikační sběrnici. Podívejte se do příručky Průvodce aplikací pro komunikační sběrnici řady iC7.

## 1.6 Provozní bezpečnost (Safe Torque Off)

U frekvenčního měniče jsou při dodání všechny bezpečné vstupy deaktivovány. Bez dalšího zapojení do svorkovnic bezpečných vstupů a výstupů (X31 a X32) je funkce STO vždy aktivní a motor se neotáčí. Další informace naleznete v uživatelské příručce k provozní bezpečnosti řady iC7 (136R0268).

- Chcete-li funkci STO vypnout, nainstalujte na svorky X31 a X32 propojky. Viz krok 7.

- Chcete-li použít funkci STO, připojte bezpečnostní zařízení k jedné nebo k oběma svorkovnicím bezpečných vstupů a výstupů. Viz krok 1. Aby nedocházelo k chybným poruchám nebo varováním, nepoužité svorkovnice bezpečných vstupů a výstupů musí být deaktivovány pomocí propojek. Jedna propojka je součástí sady s příslušenstvím.

### VÝSTRAHA

#### ZBYTKOVÁ ROTACE

Funkci STO lze použít pro asynchronní a synchronní motory a motory s permanentními magnety. Může se stát, že ve výkonovém polovodiči měniče dojde ke dvěma poruchám. Při použití synchronních motorů nebo motorů s permanentními magnety mohou poruchy způsobit zbytkovou rotaci. Rotaci lze vypočítat jako Úhel = 360/(počet pólů). Se zbytkovou rotací je třeba počítat v aplikacích, které používají synchronní motor nebo motor s permanentními magnety a je třeba se ujistit, že se nejedná o bezpečnostní riziko. U asynchronních motorů není tato situace podstatná.

### OZNÁMENÍ

Úspěšná zkouška funkce STO je vyžadována po počáteční instalaci a po každé následné změně instalace nebo aplikace zahrnující funkci STO.

<span id="page-38"></span>

### Test uvedení do provozu

Existují 2 typy testů uvedení do provozu podle toho, zda je parametr STO nakonfigurován na ruční restartování (M) nebo automatické restartování (A). Další informace o parametru STO naleznete v průvodci aplikací.

- Pokud _parametr 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , proveďte kroky označené písmenem „M“.

- Pokud _parametr 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , proveďte kroky označené písmenem „A“.

**Tabulka 1: Test uvedení do provozu pro funkci STO**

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
<tr><td>M/–</td><td>Zkontrolujte, zda motor zůstane ve stavu volného doběhu a všechna připojená relé zůstanou ak-tivována.</td><td></td></tr>
<tr><td>M/–</td><td>Odešlete signál resetu prostřednictvím komunikační sběrnice, digitálního vstupu/výstupu nebo ovládacího panelu.</td><td></td></tr>
<tr><td>M/A</td><td>Zkontrolujte, zda se motor rozběhne a běží v původním rozsahu otáček.</td><td></td></tr>
</table>
</div>

## 1.7 Výkonové ztráty a účinnost

[Údaje o výkonových ztrátách včetně ztrát při částečném zatížení naleznete na adrese https://ecosmart.mydrive.danfoss.com.](https://ecosmart.mydrive.danfoss.com)

<span id="page-39"></span>
