# 1 Instalacja

## 1.1 Świadomość bezpieczeństwa i instalacji

Do napędu dołączona jest skrócona instrukcja instalacji oraz podręcznik dotyczący bezpieczeństwa. Przed rozpoczęciem instalacji należy zapoznać się ze wszystkimi wytycznymi i środkami ostrożności opisanymi w niniejszym podręczniku dotyczącym bezpieczeństwa (136R0243). Szczegółowe informacje na temat cyberbezpieczeństwa patrz _Funkcje bezpieczeństwa_ w przewodniku po zastosowaniach (136R0283). Zalecenia projektowe i przewodnik po zastosowaniach można pobrać ze strony <u>[https://www.danfoss.com/service-and-](https://www.danfoss.com/service-and-support)</u>

<u>[support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Wymagane narzędzia

- Przyrząd do podnoszenia

- Taśma pomiarowa

- Klucz z przedłużkami i nasadkami 8, 17, 19 mm

- Wkrętaki Torx oraz płaskie (T25, SL1 i SL2)

- Zaciskarka do przewodów

- Przebijak do blachy i/lub szczypce do płyty wejściowej kabli

## 1.3 Werykacja przesyłki i jej zawartości

Należy się upewnić, że dostarczone elementy oraz informacje znajdujące się na etykiecie produktu odpowiadają informacjom zawartym w potwierdzeniu zamówienia. Etykieta produktu jest umieszczona w prawym dolnym rogu drzwi zewnętrznych, a także wewnątrz przetwornicy.

![](_img/p0031-15.png){width=682px}

Rysunek **1: Przykładowa etykieta produktu**

![](_img/p0031-17.png){width=696px}

<span id="page-32"></span>

- 5 Data produkcji (RRRR) 6 Kod 2D — dostępny za pomocą czytnika kodów kreskowych zgodnego z Datamatrix ECC 200 — zawiera kod modelu, numer kodu, numer seryjny oraz datę produkcji.

- 7 Oznaczenie obudowy 8 Kod zgodności

## 1.4 Instalacja zgodna z wymogami kompatybilności elektromagnetycznej (EMC)

W przypadku instalacji zgodnej z wymogami kompatybilności elektromagnetycznej (EMC) należy zapoznać się z instrukcją obsługi lub zaleceniami projektowymi oraz przestrzegać instrukcji instalacji elektrycznej.

- Używać kabli ekranowanych do okablowania silnika (dopuszczalne są kable nieekranowane w metalowych kanałach kablowych) i sterowania.

- Podłączyć ekranowanie do obudowy na obu końcach. Jeśli punkty połączeń ekranu mają różnicę potencjałów napięcia, podłączyć przewód wyrównawczy o niskiej impedancji równolegle do kabla ekranowanego. W przeciwnym razie należy przerwać połączenie ekranowania na jednym końcu, aby zapobiec powstawaniu pętli uziemienia.

- Kable silnika powinny być jak najkrótsze, aby ograniczyć poziom zakłóceń z całego systemu.

- Należy zapewnić co najmniej 200 mm (7,9 cala) odstępu między wejściem zasilania, kablami silnika oraz kablami sterującymi.

- Użyć metalowej płyty montażowej do odprowadzenia prądów z powrotem do jednostki. Należy zapewnić dobry styk elektryczny między płytą montażową a obudową przetwornicy częstotliwości poprzez wkręty montażowe.

## 1.5 Montaż przetwornicy

### OSTRZEŻENIE

#### RYZYKO PORAŻENIA PRĄDEM

Dotknięcie odsłoniętej wtyczki lub zacisku silnika, zasilania lub szyny DC może skutkować śmiercią lub doznaniem poważnych obrażeń ciała.

- W celu zapewnienia klasy ochrony IP20 wszystkie wtyczki i osłony zacisków silnika, zasilania i DC muszą pozostawać zainstalowane wewnątrz obudowy IP20. Brak zainstalowanych wtyczki i osłon zacisków będzie równoznaczny z klasą ochrony IP00.

Lokalizacja instalacji jest ważna. Praca ze znamionowym prądem wyjściowym jest możliwa jedynie wówczas, gdy spełnione są poniższe warunki instalacji. W przypadku temperatur i wysokości poza tym zakresem należy zapoznać się z rozdziałem _Obniżanie wartości znamionowych_ w zaleceniach projektowych konkretnego produktu.

- Maksymalna temperatura powietrza otoczenia dla pracy przy dużym przeciążeniu: 45°C (113°F) średnio przez 24 godziny oraz 50°C (122°F) przez 1 godzinę. Dla niskiego przeciążenia, maksymalna temperatura powietrza otoczenia: 40°C (104°F) średnio przez 24 godziny oraz 45°C (113°F) przez 1 godzinę.

- Minimalna temperatura powietrza otoczenia: -30°C (-22°F).

- Wysokość < 1000 m (3280 stóp) n.p.m.

   1. Zidentyfikować oznaczenie obudowy. Patrz <u>Rysunek 1.</u>

   2. Upewnić się, że środowisko pracy oraz instalacja elektryczna są zgodne z następującymi normami.

      - a. Wewnątrz budynku, bez klimatyzacji/stopień zanieczyszczenia 2.

      - b. Kategoria przepięcia 3.

   3. Zapoznać się ze schematem elektrycznym. Patrz ilustracja krok 1.

<span id="page-33"></span>

Całe okablowanie musi być zgodne z międzynarodowymi oraz lokalnymi przepisami dotyczącymi przekrojów poprzecznych kabli oraz temperatury otoczenia. Luźne połączenia mogą spowodować usterkę urządzenia lub obniżenie wydajności. Dokręć zaciski zgodnie z odpowiednią wartością momentu obrotowego podaną na ilustracji w kroku 8.

4. Sprawdź specyfikacje bezpieczników. Patrz ilustracja krok 2.

Przetwornicę można stosować w obwodzie zdolnym dostarczać maksymalnie 100 kA wartości znamionowej prądu zwarciowego (SCCR) przy odpowiednim napięciu znamionowym. Informacje na temat wartości znamionowych SCCR rozłącznika zasilania podano w zaleceniach projektowych.

5. Sprawdź specyfikacje przewodów silnoprądowych. Patrz ilustracja krok 3.

Należy używać przewodu miedzianego o wartości znamionowej co najmniej 70°C (158°F). Przewody aluminiowe — patrz zalecenia projektowe.

6. Zainstalować przetwornicę, wykonując czynności opisane numerami w rozdziale _Ilustracje_ . Niektóre ilustracje/kroki odnoszą się do określonych oznaczeń obudowy i są odpowiednio oznaczone. Jeśli ilustracja lub krok dotyczy wszystkich wariantów, drugi znak w oznaczeniu obudowy jest zastępowany znakiem x. Na przykład Fx09 oznacza FA09, FB09a, FB09c, FK09a oraz FK09c. W przypadku oznaczeń obudowy FK09 lub FK10 ilustracja/stopień zawiera zarówno warianty o standardowej wysokości (a), jak i o podwyższonej wysokości (c).

   - a. Przymocować komponenty z torby z wyposażeniem dodatkowym do przetwornicy (ilustracja, krok 4).

   - b. Przetwornicę częstotliwości należy zamontować do lub na solidnej, niepalnej powierzchni montażowej, takiej jak beton lub metal (ilustracja krok 5). W przypadku konfiguracji z opcjonalnym panelem dostępu do radiatora należy zapewnić wolną przestrzeń na panel dostępu.

      - FK09a/FB09a, FK09c/FB09c i FK10a/FB10a mogą być wolnostojące, jeśli zostaną zainstalowane z opcjonalnym zestawem podstawy.

   - c. Należy zapewnić odpowiednie chłodzenie, zapewniając niezbędną wolną przestrzeń wokół przetwornicy. Montaż ścienny wymaga 225 mm (8,9 cala) wolnej przestrzeni u góry i u dołu, natomiast montaż podłogowy wymaga 225 mm (8,9 cala) wolnej przestrzeni tylko u góry.

   - d. Wykonać otwory w płycie wejściowej kabli (ilustracja krok 6).

   - e. Zidentyfikować zaciski dla rozszerzeń funkcjonalnych, magistrali Fieldbus, zasilania i uziemienia (ilustracja krok 7).

   - f. Zamontować okablowanie sterowania (ilustracja krok 8).

   - g. Zainstalować okablowanie silnika, zasilania i uziemienia PE (ilustracja krok 9).

   - h. Ułożyć kable sterowania (ilustracja krok 10).

7. Dokładnie przymocować osłonę do przetwornicy.

8. Przeprowadzić wstępną konfigurację przetwornicy oraz silnika. Zapoznaj się z _Przewodnikiem po zastosowaniach przemysłowych serii iC7_ .

9. Konfiguracja magistrali komunikacyjnej. Zapoznaj się z _Przewodnikiem po zastosowaniach serii iC7 z magistralą komunikacyjną_ .

## 1.6 Bezpieczeństwo funkcjonalne (Safe Torque Off)

Napęd jest dostarczany z odłączonym zasilaniem wszystkich wejść bezpiecznych. Bez dodatkowego okablowania do bezpiecznych bloków zacisków we/wy (X31 i X32), funkcja STO jest zawsze aktywna oraz silnik nie obraca się. Więcej informacji można znaleźć w _instrukcji obsługi bezpieczeństwa funkcjonalnego serii iC7_ (136R0268).

- Aby wyłączyć funkcję STO, należy zainstalować przewody zwierające na zaciskach X31 oraz X32. Patrz krok 7.

<span id="page-34"></span>

- Aby użyć funkcji STO, należy podłączyć urządzenie zabezpieczające do jednego lub obu bezpiecznych bloków zacisków we/wy. Patrz krok 1. Aby zapobiec błędnym usterkom lub ostrzeżeniom, wszystkie nieużywane bloki zacisków bezpiecznego wejścia/ wyjścia należy wyłączyć za pomocą przewodów zwierających lub zworki. W torbie z wyposażeniem dodatkowym znajduje się zworka.

### OSTRZEŻENIE

#### ROTACJA SZCZĄTKOWA

Funkcja STO może być stosowana w przypadku silników asynchronicznych, synchronicznych oraz silników z magnesami trwałymi. Mogą wystąpić dwa błędy w półprzewodniku napędu. W przypadku silnika synchronicznego lub silnika z magnesami trwałymi może to spowodować szczątkową rotację. Rotację można obliczyć według wzoru: Kąt = 360/(liczba biegunów). W przypadku aplikacji z silnikami synchronicznymi i silnikami z magnesami trwałymi należy uwzględnić szczątkową rotację i upewnić się, że nie stanowi ona zagrożenia bezpieczeństwa. Ta sytuacja nie dotyczy silników asynchronicznych.

### UWAGA

Pomyślne przeprowadzenie próby uruchomienia funkcji STO jest wymagane po pierwszej instalacji oraz po każdej zmianie wprowadzonej w instalacji lub aplikacji obejmującej STO.

#### Próba uruchomienia

Istnieją 2 typy testów uruchomienia, w zależności od tego, czy parametr STO jest skonfigurowany na ręczny (M) czy automatyczny (A) restart. W celu uzyskania dalszych informacji dotyczących parametru STO zachęcamy do zapoznania się z przewodnikiem po zastosowaniach.

- Jeśli _parametr 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , wykonać kroki oznaczone literą „M”.

- Jeśli _parametr 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , wykonać kroki oznaczone literą „A”.

Tabela **1: Próba uruchomienia funkcji STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Rodzaj próby</strong></th><th><strong>Pierwsze uruchomienie</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Włączyć zasilanie przetwornicy częstotliwości.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy nie występują żadne usterki zabezpieczeń.</td><td></td></tr>
<tr><td>M/A</td><td>Uruchom silnik.</td><td></td></tr>
<tr><td>M/A</td><td>Nie przerywając zasilania, odłączyć napięcie 24 V DC od obydwu zacisków wejściowych STO za pomocą urządzenia zabezpieczającego.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy silnik obraca się z wybiegiem. Proces ten może potrwać pewien czas.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy na panelu sterującym lub w dzienniku zdarzeń wyświetlana jest informacja STO aktywne.</td><td></td></tr>
<tr><td>M/A</td><td>Jeśli używane jest sprzężenie zwrotne STO, należy sprawdzić, czy funkcja STO jest aktywowana, sprawdzając stan sprzężenia zwrotnego STO.</td><td></td></tr>
<tr><td>M/A</td><td>Ponownie doprowadzić zasilanie 24 V DC do obu zacisków wejściowych STO.</td><td></td></tr>
<tr><td>M/–</td><td>Sprawdzić, czy silnik pozostaje w stanie wybiegu, a wszystkie podłączone przekaźniki pozostają aktywne.</td><td></td></tr>
<tr><td>M/–</td><td>Wysłać sygnał Reset za pośrednictwem magistrali komunikacyjnej, wejścia/wyjścia cyfrowego lub panelu sterowania.</td><td></td></tr>
<tr><td>M/A</td><td>Sprawdzić, czy silnik uruchamia się i pracuje w pierwotnym zakresie prędkości.</td><td></td></tr>
</table>
</div>

<span id="page-35"></span>

## 1.7 Straty mocy i wydajność

Dane dotyczące strat mocy, w tym strat przy obciążeniu częściowym, patrz <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-36"></span>
