# 1 Instalace

## 1.1 Povědomí o bezpečnosti a instalaci

K měniči je přiložena stručná instalační příručka a bezpečnostní příručka. Před zahájením instalace si přečtěte všechny bezpečnostní pokyny a opatření v této bezpečnostní příručce (136R0243). Podrobnosti o kybernetické bezpečnosti naleznete v části _Bezpečnostní funkce_ v průvodci aplikací (136R0283). Příručka projektanta a průvodce aplikací jsou k dispozici ke stažení na adrese <u>[https://](https://www.danfoss.com/service-and-support) [www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Potřebné nářadí

- Zdvihací zařízení

- Měřicí pásmo

- Klíč s nástavci a nástrčnými klíči 8, 17, 19 mm

- Šroubováky Torx a rovné (T25, SL1 a SL2)

- Krimpovací kleště

- Průbojník na plech a/nebo kleště pro vstupní kabelovou desku

## 1.3 Kontrola zásilky a jejího obsahu

Přesvědčte se, zda obsah balení a informace na typovém štítku odpovídají objednávce. Typový štítek je umístěn v pravém dolním rohu vnějších dvířek a také uvnitř měniče.

![](_img/p0036-14.png){width=683px}

Obrázek **1: Příklad typového štítku**

![](_img/p0036-16.png){width=698px}

<span id="page-37"></span>

- 5 Datum výroby (RRTT) 6 2D kód – dostupný pomocí čtečky čárových kódů kompatibilní s Datamatrix ECC 200 – obsahuje kód modelu, objednací číslo, sériové číslo a datum výroby

- 7 Označení rámu 8 Kód shody

## 1.4 Instalace vyhovující EMC

Informace o instalaci vyhovující EMC naleznete v návodu k používání nebo v příručce projektanta. Dodržujte pokyny k elektrické instalaci.

- Použijte stíněné kabely pro motor (nestíněné kabely v kovovém kabelovodu jsou přípustné) a řídicí kabely.

- Na obou koncích připojte stínění ke krytí. Pokud mají připojovací body stínění rozdíl napěťových potenciálů, připojte vyrovnávací vodič s nízkou impedancí paralelně ke stíněnému kabelu. Jinak stínění na jednom konci přerušte, abyste zamezili smyčkám zemního proudu.

- Aby byla snížena úroveň rušení z celého systému, zkraťte co nejvíce kabely motoru.

- Mezi napájecími, motorovými a řídicími kabely musí být minimální vzdálenost 200 mm (7,9").

- Sveďte proudy zpět do jednotky pomocí kovové montážní desky. Zajistěte dobrý elektrický kontakt montážní desky a šasi měniče kmitočtu přes montážní šrouby.

## 1.5 Instalace měniče

**VÝSTRAHA**

#### NEBEZPEČÍ ÚRAZU ELEKTRICKÝM PROUDEM

Pokud byste se dotkli nezakryté zástrčky nebo svorky připojení motoru, napájení nebo meziobvodu, hrozí smrt nebo vážný úraz.

- Všechny ochranné kryty zástrček a svorek pro připojení motoru, napájení nebo meziobvodu musí být nainstalovány uvnitř krytí IP20, aby byla zajištěna třída ochrany IP20. Bez nainstalovaných krytů zástrček a svorek platí třída ochrany IP00.

Místo instalace je důležité. Plný výstupní proud je k dispozici, když jsou splněny následující instalační podmínky. Informace o teplotách a nadmořských výškách mimo tento rozsah naleznete v části _Odlehčení_ v příručce projektanta.

- Maximální teplota okolního vzduchu pro provoz s vysokým přetížením: 45 °C (113 °F) průměr za 24 hodin a 50 °C (122 °F) za 1 hodinu. Maximální teplota okolního vzduchu pro nízké přetížení: 40 °C (104 °F) průměr za 24 hodin a 45 °C (113 °F) za 1 hodinu.

- Minimální teplota okolního vzduchu: -30 °C (-22 °F).

- Nadmořská výška < 1 000 m (3 280 ft) nad mořem.

   1. Identifikujte označení rámu. Viz <u>Obrázek 1.</u>

   2. Zajistěte, aby provozní prostředí a elektrická instalace splňovaly následující standardy.

      - a. Vnitřní prostory bez klimatizace/stupeň znečištění 2.

      - b. Kategorie přepětí 3.

   3. Zkontrolujte schéma zapojení. Viz obrázek, krok 1.

Veškerá kabeláž musí vyhovovat platným národním a místním předpisům pro průřezy kabelů a okolní teplotu. Uvolněné spoje mohou způsobit závady zařízení nebo zhoršení výkonu. Utáhněte svorky správným momentem uvedeným na obrázku, krok 8.

4. Zkontrolujte specifikace pojistek. Viz obrázek, krok 2.

<span id="page-38"></span>

Měnič je vhodný pro použití v obvodu dodávajícím zkratový proud (SCCR) maximálně 100 kA při příslušném jmenovitém napětí měniče. Jmenovité hodnoty SCCR hlavního vypínače naleznete v příručce projektanta.

5. Zkontrolujte specifikace napájecího kabelu. Viz obrázek, krok 3.

   - Použijte měděný vodič s minimální charakteristikou 70 °C (158 °F). Informace pro hliníkový vodič naleznete v příručce projektanta.

6. Nainstalujte frekvenční měnič podle očíslovaných kroků v části _Obrázky_ . Některé ilustrace/kroky se týkají konkrétních označení rámu a jsou takto označeny. Pokud se obrázek nebo krok týká všech variant, je 2. znak v označení rámu nahrazen znakem x. Například Fx09 označuje varianty FA09, FB09a, FB09c, FK09a a FK09c. V případech, kdy se používají rámy s označením FK09 nebo FK10, obsahuje obrázek/krok varianty se standardní výškou (a) i s prodlouženou výškou (c).

   - a. Připevněte součásti ze sady s příslušenstvím k měniči (obrázek, krok 4).

   - b. Měnič namontujte na pevný, nehořlavý montážní povrch, např. na beton nebo kov (obrázek, krok 5). Pokud je nakonfigurován s volitelným přístupovým panelem k chladiči, zajistěte volný prostor pro přístupový panel.

      - Modely FK09a/FB09a, FK09c/FB09c a FK10a/FB10a mohou být volně stojící, pokud jsou instalovány s volitelným podstavcem.

   - c. Zajistěte dostatečné chlazení tím, že dodržíte potřebný volný prostor kolem měniče. Nástěnná montáž vyžaduje volný prostor nahoře a dole 225 mm (8,9"), zatímco instalace na podlaze vyžadují pouze volný prostor nahoře 225 mm (8,9").

   - d. Vytvořte ve vstupní kabelové desce otvory (obrázek, krok 6).

   - e. Vyhledejte svorky pro připojení funkčních rozšíření, komunikační sběrnice, napájení a uzemnění (obrázek, krok 7).

   - f. Nainstalujte řídicí kabely (obrázek, krok 8).

   - g. Nainstalujte kabely motoru, napájení a uzemnění (obrázek, krok 9).

   - h. Nainstalujte řídicí kabely (obrázek, krok 10).

7. Pevně upevněte kryt k měniči.

8. Proveďte počáteční nastavení měniče a motoru. Podívejte se do příručky _Průvodce průmyslových aplikací řady iC7_ .

9. Nakonfigurujte komunikační sběrnici. Podívejte se do příručky _Průvodce aplikací pro komunikační sběrnici řady iC7_ .

## 1.6 Provozní bezpečnost (Safe Torque Off)

U frekvenčního měniče jsou při dodání všechny bezpečné vstupy deaktivovány. Bez dalšího zapojení do svorkovnic bezpečných vstupů a výstupů (X31 a X32) je funkce STO vždy aktivní a motor se neotáčí. Další informace naleznete v _uživatelské příručce k provozní bezpečnosti řady iC7_ (136R0268).

- Chcete-li funkci STO vypnout, nainstalujte na svorky X31 a X32 propojky. Viz krok 7.

- Chcete-li použít funkci STO, připojte bezpečnostní zařízení k jedné nebo k oběma svorkovnicím bezpečných vstupů a výstupů. Viz krok 1. Aby nedocházelo k chybným poruchám nebo varováním, nepoužité svorkovnice bezpečných vstupů a výstupů musí být deaktivovány pomocí propojek. Jedna propojka je součástí sady s příslušenstvím.

### VÝSTRAHA

#### ZBYTKOVÁ ROTACE

Funkci STO lze použít pro asynchronní a synchronní motory a motory s permanentními magnety. Může se stát, že ve výkonovém polovodiči měniče dojde ke dvěma poruchám. Při použití synchronních motorů nebo motorů s permanentními magnety mohou poruchy způsobit zbytkovou rotaci. Rotaci lze vypočítat jako Úhel = 360/(počet pólů). Se zbytkovou rotací je třeba počítat v aplikacích, které používají synchronní motor nebo motor s permanentními magnety a je třeba se ujistit, že se nejedná o bezpečnostní riziko. U asynchronních motorů není tato situace podstatná.

<span id="page-39"></span>

### OZNÁMENÍ

Úspěšná zkouška funkce STO je vyžadována po počáteční instalaci a po každé následné změně instalace nebo aplikace zahrnující funkci STO.

#### Test uvedení do provozu

Existují 2 typy testů uvedení do provozu podle toho, zda je parametr STO nakonfigurován na ruční restartování (M) nebo automatické restartování (A). Další informace o parametru STO naleznete v průvodci aplikací.

- Pokud _parametr 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , proveďte kroky označené písmenem „M“.

- Pokud _parametr 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , proveďte kroky označené písmenem „A“.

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

Údaje o výkonových ztrátách včetně ztrát při částečném zatížení naleznete na adrese <u>[https://ecosmart.mydrive.danfoss.com.](https://ecosmart.mydrive.danfoss.com)</u>

<span id="page-40"></span>
