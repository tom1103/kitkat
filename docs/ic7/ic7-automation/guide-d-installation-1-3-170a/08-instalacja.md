# 1 Instalacja

## 1.1 Świadomość bezpieczeństwa i instalacji

Do napędu dołączona jest skrócona instrukcja instalacji oraz podręcznik dotyczący bezpieczeństwa. Przed rozpoczęciem instalacji należy zapoznać się ze wszystkimi wytycznymi i środkami ostrożności opisanymi w niniejszym podręczniku dotyczącym bezpieczeństwa (136R0243). Szczegółowe informacje na temat cyberbezpieczeństwa patrz Funkcje bezpieczeństwa w przewodniku po zastosowaniach (136R0283). Zalecenia projektowe i przewodnik po zastosowaniach można pobrać ze strony <u>[https://www.danfoss.com/service-and-](https://www.danfoss.com/service-and-support)</u>

<u>[support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Wymagane narzędzia

- Przyrząd do podnoszenia

- Taśma pomiarowa

- Klucz z przedłużkami i nasadkami 8, 17, 19 mm

- Wkrętaki Torx oraz płaskie (T25, SL1 i SL2)

- Zaciskarka do przewodów

- Przebijak do blachy i/lub szczypce do płyty wejściowej kabli

## 1.3 Weryfikacja przesyłki i zawartości

Należy się upewnić, że dostarczone elementy oraz informacje znajdujące się na etykiecie produktu odpowiadają informacjom zawartym w potwierdzeniu zamówienia. Etykieta produktu znajduje się na górnej stronie przetwornicy częstotliwości.

![](_img/p0031-16.png){width=387px}

![](_img/p0031-17.png){width=415px}

![](_img/p0031-18.png){width=8px}

**Rysunek 1: Przykładowa etykieta produktu**

- **1** Kod modelu (kod 2D przedstawia pełny kod modelu) **2** Numer kodu, numer seryjny, data produkcji (YYWW) **3** Moc znamionowa **4** Napięcie wejściowe oraz wyjściowe, częstotliwość i prąd **5** Oznaczenie obudowy **6** Kod zgodności

- **7** Kod 2D — dostępny za pomocą czytnika kodów kreskowych zgodnego z Datamatrix ECC 200 — zawiera kod modelu, numer kodu, numer seryjny oraz datę produkcji

<span id="page-32"></span>

## 1.4 Instalacja zgodna z wymogami kompatybilności elektromagnetycznej (EMC)

W przypadku instalacji zgodnej z wymogami kompatybilności elektromagnetycznej (EMC) należy zapoznać się z instrukcją obsługi lub zaleceniami projektowymi oraz przestrzegać instrukcji instalacji elektrycznej.

- Używać kabli ekranowanych do okablowania wyjścia silnikowego z przetwornicy (dopuszczalne są kable nieekranowane w metalowych kanałach kablowych), hamulca, DC i sterowania.

- Podłączyć ekranowanie do obudowy na obu końcach. Jeśli punkty połączeń ekranu mają różnicę potencjałów napięcia, podłączyć przewód wyrównawczy o niskiej impedancji równolegle do kabla ekranowanego. W przeciwnym razie należy przerwać połączenie ekranowania na jednym końcu, aby zapobiec powstawaniu pętli uziemienia.

- Kable silnika, hamulca i DC powinny być jak najkrótsze, aby ograniczyć poziom zakłóceń z całego systemu.

- Jeśli to możliwe, należy zapewnić co najmniej 200 mm (7,9 cala) odstępu między wejściem zasilania, kablami silnika oraz kablami sterującymi.

- Prądy należy odprowadzać z powrotem do urządzenia za pomocą płyty EMC. Należy zapewnić dobry styk elektryczny między płytą EMC a obudową napędu poprzez wkręty montażowe.

- Części oznaczone symbolem ( ! ) muszą być zainstalowane. Patrz krok 4 na rysunkach.

## 1.5 Montaż napędu

**OSTRZEŻENIE**

#### RYZYKO PORAŻENIA PRĄDEM

Dotknięcie odsłoniętej wtyczki lub zacisku silnika, zasilania lub szyny DC może skutkować śmiercią lub doznaniem poważnych obrażeń ciała.

- W celu zapewnienia klasy ochrony IP20 wszystkie wtyczki i osłony zacisków silnika, zasilania i DC muszą pozostawać zainstalowane wewnątrz obudowy IP20. Brak zainstalowanych wtyczki i osłon zacisków będzie równoznaczny z klasą ochrony IP00.

Lokalizacja instalacji jest ważna. Praca ze znamionowym prądem wyjściowym jest możliwa jedynie wówczas, gdy spełnione są poniższe warunki instalacji. W przypadku temperatur i wysokości poza tym zakresem należy zapoznać się z rozdziałem Obniżanie wartości znamionowych w zaleceniach projektowych konkretnego produktu.

- Maksymalna temperatura powietrza otoczenia: 45°C (113°F) średnio przez 24 godziny oraz 50°C (122°F) przez 1 godzinę.

- Minimalna temperatura powietrza otoczenia: -30°C (-22°F).

- Wysokość < 1000 m (3280 stóp) n.p.m.

   **1.** Zidentyfikować oznaczenie obudowy. Patrz **<u>Rysunek</u>** <u>1.</u>

   **2.** Upewnić się, że środowisko pracy oraz instalacja elektryczna są zgodne z następującymi normami.

      - **a.** Wewnątrz budynku, bez klimatyzacji/stopień zanieczyszczenia 2.

      - **b.** Kategoria przepięcia 3.

   **3.** Zapoznać się ze schematem elektrycznym. Patrz ilustracja krok 1.

Całe okablowanie musi być zgodne z międzynarodowymi oraz lokalnymi przepisami dotyczącymi przekrojów poprzecznych kabli oraz temperatury otoczenia. Luźne połączenia mogą spowodować usterkę urządzenia lub obniżenie wydajności. Dokręć zaciski zgodnie z odpowiednią wartością momentu obrotowego podaną na ilustracji w kroku 8.

**4.** Sprawdź specyfikacje bezpieczników. Patrz ilustracja krok 2.

<span id="page-33"></span>

Napęd można stosować w obwodzie zdolnym dostarczać maksymalnie 100 kA wartości znamionowej prądu zwarciowego (SCCR) przy odpowiednim napięciu znamionowym. Wartości znamionowe SCCR wyłącznika automatycznego/ kombinowanego sterownika silnika i rozłącznika zasilania znajdują się w zaleceniach projektowych.

**5.** Sprawdź specyfikacje przewodów silnoprądowych. Patrz ilustracja krok 3.

W obudowach Fx02-Fx07 należy stosować przewód miedziany o minimalnej temperaturze znamionowej 70°C (158°F), a w obudowach Fx08 o temperaturze znamionowej 90°C (194°F). Przewody aluminiowe — patrz zalecenia projektowe.

**6.** Zainstalować napęd, wykonując czynności opisane numerami w rozdziale Ilustracje. Niektóre ilustracje/kroki odnoszą się do określonych oznaczeń obudowy i są odpowiednio oznaczone. Jeśli ilustracja lub krok dotyczy wszystkich wariantów, drugi znak w oznaczeniu obudowy jest zastępowany znakiem x — na przykład Fx06 oznacza FA06, FB06 i FK06.

   - **a.** Przymocować komponenty z torby z wyposażeniem dodatkowym do napędu (ilustracja, krok 4).

   - **b.** Napęd należy zamontować do lub na solidnej, niepalnej powierzchni montażowej, takiej jak beton lub metal. Zapewnić odpowiednie chłodzenie, zostawiając minimalny odstęp nad i pod napędem (ilustracja krok 5).

   - **c.** W przypadku obudów FK06-FK08 wywiercić otwory w płycie wejściowej kabli oraz zamontować dławiki kablowe (ilustracja krok 6).

   - **d.** Zamontować okablowanie sterowania (ilustracja krok 7).

   - **e.** Zainstalować okablowanie silnika, zasilania i uziemienia PE (ilustracja krok 8).

   - **f.** Poprowadzić przewody sterownicze z boku napędu (ilustracja, krok 9).

**7.** Dokładnie przymocować osłonę do napędu.

**8.** Przeprowadzić wstępną konfigurację napędu oraz silnika. Zapoznaj się z Przewodnikiem po zastosowaniach przemysłowych serii iC7.

**9.** Konfiguracja magistrali komunikacyjnej. Zapoznaj się z Przewodnikiem po zastosowaniach serii iC7 z magistralą komunikacyjną.

## 1.6 Bezpieczeństwo funkcjonalne (Safe Torque Off)

Napęd jest dostarczany z odłączonym zasilaniem wszystkich wejść bezpiecznych. Bez dodatkowego okablowania do bezpiecznych bloków zacisków we/wy (X31 i X32), funkcja STO jest zawsze aktywna oraz silnik nie obraca się. Więcej informacji można znaleźć w instrukcji obsługi bezpieczeństwa funkcjonalnego serii iC7 (136R0268).

- Aby wyłączyć funkcję STO, należy zainstalować przewody zwierające na zaciskach X31 oraz X32. Patrz krok 7.

- Aby użyć funkcji STO, należy podłączyć urządzenie zabezpieczające do jednego lub obu bezpiecznych bloków zacisków we/wy. Patrz krok 1. Aby zapobiec błędnym usterkom lub ostrzeżeniom, wszystkie nieużywane bloki zacisków bezpiecznego wejścia/ wyjścia należy wyłączyć za pomocą przewodów zwierających lub zworki. W torbie z wyposażeniem dodatkowym znajduje się zworka.

### OSTRZEŻENIE

#### ROTACJA SZCZĄTKOWA

Funkcja STO może być stosowana w przypadku silników asynchronicznych, synchronicznych oraz silników z magnesami trwałymi. Mogą wystąpić dwa błędy w półprzewodniku napędu. W przypadku silnika synchronicznego lub silnika z magnesami trwałymi może to spowodować szczątkową rotację. Rotację można obliczyć według wzoru: Kąt = 360/(liczba biegunów). W przypadku aplikacji z silnikami synchronicznymi i silnikami z magnesami trwałymi należy uwzględnić szczątkową rotację i upewnić się, że nie stanowi ona zagrożenia bezpieczeństwa. Ta sytuacja nie dotyczy silników asynchronicznych.

<span id="page-34"></span>

### UWAGA

Pomyślne przeprowadzenie próby uruchomienia funkcji STO jest wymagane po pierwszej instalacji oraz po każdej zmianie wprowadzonej w instalacji lub aplikacji obejmującej STO.

### Próba uruchomienia

Istnieją 2 typy testów uruchomienia, w zależności od tego, czy parametr STO jest skonfigurowany na ręczny (M) czy automatyczny (A) restart. W celu uzyskania dalszych informacji dotyczących parametru STO zachęcamy do zapoznania się z przewodnikiem po zastosowaniach.

- Jeśli _parametr 7.2.1 Safe Torque Off Response_ = _Fault - reset required_ , wykonać kroki oznaczone literą „M”.

- Jeśli _parametr 7.2.1 Safe Torque Off Response_ = _Warning - no reset required_ , wykonać kroki oznaczone literą „A”.

**Tabela 1: Próba uruchomienia funkcji STO**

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

## 1.7 Straty mocy i wydajność

Dane dotyczące strat mocy, w tym strat przy obciążeniu częściowym, patrz <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-35"></span>
