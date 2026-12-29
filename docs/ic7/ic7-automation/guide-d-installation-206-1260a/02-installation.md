# 1 Installation

## 1.1 Sicherheits- und Installationsbewusstsein

Eine Schnellinstallationsanleitung und ein Sicherheitshandbuch sind im Lieferumfang des Frequenzumrichters enthalten. Lesen Sie vor Beginn der Installation alle Sicherheitsrichtlinien und Schutzmaßnahmen im Sicherheitshandbuch (136R0243). Weitere Informationen zur Cybersicherheit finden Sie unter _Sicherheitsfunktionen_ im Applikationshandbuch (136R0283). Das Projektierungshandbuch und das Applikationshandbuch sind unter <u>https://www.danfoss.com/service-and-support</u> zum Download verfügbar.

## 1.2 Erforderliche Werkzeuge

- Hubvorrichtung

- Maßband

- Schraubenschlüssel mit Verlängerungen sowie 8-, 17- und 19-mm-Steckschlüsseleinsätzen

- Torx- und Schlitzschraubendreher (T25, SL1 und SL2)

- Kabelcrimper

- Blechstanze und/oder Zange für Kabeleinführungsplatte

## 1.3 Überprüfen der Lieferung und ihres Inhalts

Stellen Sie sicher, dass die gelieferten Teile und die Angaben auf dem Typenschild mit der Auftragsbestätigung übereinstimmen. Das Typenschild befindet sich an der unteren rechten Ecke der Außentür und auch im Inneren des Frequenzumrichters.

![](_img/p0007-14.png){width=682px}

Abbildung **1: Beispiel für ein Typenschild**

- 1 Typencode (2D-Code zeigt den vollständigen Typencode) 2 Bestellnummer (P/N) und Seriennummer (S/N) 3 Nennleistung 4 Ein- und Ausgangsspannung, Frequenz und Strom

<span id="page-8"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>5</td><td>Herstellungsdatum (JJWW)</td><td>6</td><td>2D-Code – mit einem Datamatrix ECC 200-kompatiblen Barcode-Lesegerät abrufbar – enthält Typencode, Bestellnummer, Seriennummer und Herstellungsdatum</td></tr>
<tr><td>7</td><td>Baugröße</td><td>8</td><td>Konformitätscode</td></tr>
</table>
</div>

## 1.4 EMV-gerechte Installation

Informationen zur EMV-gerechten Installation finden Sie im Betriebs- oder Projektierungshandbuch. Halten Sie sich außerdem an die Anweisungen zur fachgerechten Elektroinstallation.

- Verwenden Sie für die Motor- und Steuerkabel abgeschirmte Kabel (ungeschirmte Kabel in Metallrohren sind ebenfalls zulässig).

- Verbinden Sie das Schirmgeflecht an beiden Enden mit den Gehäusen. Schließen Sie einen niederohmigen Ausgleichsdraht parallel zum abgeschirmten Kabel an, wenn die Anschlusspunkte des Schirmgeflechts eine Spannungspotenzialdifferenz aufweisen. Anderenfalls unterbrechen Sie die Schirmgeflechtverbindung an einem Ende, um Erdstromschleifen zu vermeiden.

- Stellen Sie sicher, dass die Motorkabel so kurz wie möglich sind, um das Störungsniveau des gesamten Systems zu reduzieren.

- Halten Sie einen Mindestabstand von 200 mm zwischen Netzanschluss, Motorkabeln sowie Steuerleitungen ein.

- Führen Sie die Ableitströme mithilfe einer Montageplatte aus Metall zum Gerät zurück. Durch die Montageschrauben muss stets ein guter elektrischer Kontakt von der Montageplatte zum Frequenzumrichtergehäuse gewährleistet sein.

## 1.5 Installation des Frequenzumrichters

**WARNUNG**

#### STROMSCHLAGGEFAHR

Das Berühren eines nicht abgedeckten Motor-, Netz- oder DC-Anschlusssteckers oder -anschlusses kann zum Tod oder zu schweren Verletzungen führen.

- Alle Stecker und Klemmenschutzabdeckungen für die Motor-, Netz- und DC-Anschlüsse müssen innerhalb des IP20-Gehäuses installiert werden, um die Schutzart IP20 zu gewährleisten. Wenn Stecker und Klemmenabdeckungen nicht installiert sind, gilt die Schutzart IP00.

Der Einbauort ist wichtig. Der volle Ausgangsstrom steht zur Verfügung, wenn die folgenden Installationsbedingungen erfüllt sind. Für Temperaturen und Höhen außerhalb dieses Bereichs lesen Sie bitte den Abschnitt _Leistungsreduzierung_ im Projektierungshandbuch.

- Maximale Umgebungslufttemperatur beim Betrieb mit hoher Überlast: 45 ºC im Mittel über 24 Stunden und 50 ºC während 1 Stunde. Maximale Umgebungslufttemperatur bei geringer Überlast: 40 ºC im Mittel über 24 Stunden und 45 ºC während 1 Stunde.

- Minimale Umgebungslufttemperatur: -30 °C.

- Höhe weniger als 1000 m über Meeresspiegel.

   1. Ermitteln Sie die Baugröße. Siehe Abbildung <u>1.</u>

   2. Stellen Sie sicher, dass die Betriebsumgebung und die elektrische Installation den folgenden Normen entsprechen.

      - a. Innenräume nicht klimatisiert/Verschmutzungsgrad 2.

      - b. Überspannungskategorie 3.

   3. Überprüfen Sie den Schaltplan. Siehe Abbildung Schritt 1.

In Bezug auf Querschnitte und Umgebungstemperaturen müssen alle Leitungen lokale und nationale Vorschriften erfüllen. Lockere oder lose Anschlüsse können zu Gerätefehlern oder Leistungseinbußen führen. Ziehen Sie die Klemmen gemäß den in der Abbildung in Schritt 8 angegebenen Drehmomenten fest.

4. Überprüfen Sie die Sicherungsspezifikationen. Siehe Abbildung Schritt 2.

<span id="page-9"></span>

Der Frequenzumrichter kann für den Einsatz in einem Stromkreis mit einem Kurzschluss-Nennstrom (SCCR) von maximal 100 kA bei der entsprechenden Nennspannung geeignet sein. Die SCCR-Nennwerte des Netztrennschalters finden Sie im Projektierungshandbuch.

5. Überprüfen Sie die Spezifikationen des Leistungskabels. Siehe Abbildung Schritt 3.

Verwenden Sie Kupferdraht mit einem Nennwert von mindestens 70 ºC. Für Aluminiumdraht siehe Projektierungshandbuch.

6. Installieren Sie den Frequenzumrichter gemäß den nummerierten Schritten im Abschnitt _Abbildungen_ . Bestimmte Abbildungen/Schritte beziehen sich auf bestimmte Baugrößen und sind entsprechend gekennzeichnet. Wenn die Abbildung bzw. der betreffende Schritt für alle Varianten gilt, wird das 2. Zeichen in der Baugrößenbezeichnung durch ein x ersetzt. Zum Beispiel steht Fx09 für FA09, FB09a, FB09c, FK09a und FK09c. In Fällen, in denen die Baugrößenbezeichnungen FK09 oder FK10 verwendet werden, umfasst die Abbildung bzw. der Schritt sowohl die Varianten mit Standardhöhe (a), als auch die Varianten mit erweiterter Höhe (c).

   - a. Befestigen Sie die Komponenten aus dem Montagezubehör am Frequenzumrichter (Abbildung Schritt 4).

   - b. Montieren Sie den Frequenzumrichter auf oder an einer festen, nicht brennbaren Montagefläche, wie Beton oder Metall (Abbildung Schritt 5). Bei Konfiguration mit der Option Kühlkörper-Zugang mit Abdeckung muss ausreichend Freiraum für die Zugangsabdeckung gewährleistet werden.

      - FK09a/FB09a, FK09c/FB09c und FK10a/FB10a können bei Installation mit dem optionalen Sockelbausatz freistehend aufgestellt werden.

   - c. Sorgen Sie für eine ordnungsgemäße Kühlung, indem Sie für den erforderlichen Freiraum rund um den Frequenzumrichter sorgen. Bei Wandmontage ist ein Mindestabstand von 225 mm nach oben und unten erforderlich, während bei Bodenmontage nur ein Mindestabstand von 225 mm nach oben eingehalten werden muss.

   - d. Stellen Sie die Öffnungen in der Kabeleinführungsplatte her (Abbildung Schritt 6).

   - e. Identifizieren Sie die Anschlüsse für Funktionserweiterungen, vom Feldbus, sowie für die Stromversorgungs- und Erdverbindungen. (Abbildung Schritt 7).

   - f. Installieren Sie die Steuerleitungen (Abbildung Schritt 8).

   - g. Installieren Sie die Motor-, Netz- und Schutzerdungskabel (Abbildung Schritt 9).

   - h. Verlegen Sie die Steuerleitungen (Abbildung Schritt 10).

7. Befestigen Sie die Abdeckung sicher am Frequenzumrichter.

8. Führen Sie die Ersteinrichtung von Freqenzumrichter und Motor durch. Lesen Sie das _Industrie-Applikationshandbuch zur iC7Serie._

9. Konfigurieren Sie den Feldbus. Lesen Sie die _Feldbus-Anwendungsanleitung der iC7-Serie_ .

## 1.6 Funktionale Sicherheit (Safe Torque Off)

Alle Sicherheitseingänge des Frequenzumrichters sind bei Auslieferung abgeschaltet. Ohne zusätzliche Verdrahtung zu den SicherheitsE/A-Klemmenblöcken (X31 und X32) ist die STO-Funktion immer aktiv und der Motor dreht sich nicht. Weitere Informationen finden Sie in der _Bedienungsanleitung zur funktionalen Sicherheit der iC7-Serie_ (136R0268).

- Installieren Sie zur Deaktivierung der STO-Funktion Drahtbrücken an den Klemmen X31 und X32. Siehe Schritt 7.

- Verdrahten Sie zur Nutzung der STO-Funktion eine Sicherungseinrichtung an einem oder beiden Sicherheits-E/A-Klemmenblöcken. Siehe Schritt 1. Zur Verhinderung unzutreffender Fehler oder Warnungen müssen alle nicht verwendeten Sicherheits-E/AKlemmenblöcke mithilfe von Drahtbrücken oder einer Steckbrückenklemme deaktiviert werden. Eine Steckbrückenklemme ist im Montagezubehör enthalten.

<span id="page-10"></span>

**WARNUNG**

#### RESTDREHUNG

Sie können die STO-Funktion für asynchrone, synchrone und Permanentmagnetmotoren verwenden. Im Leistungshalbleiter des Frequenzumrichters können zwei Fehler auftreten. Bei Verwendung synchroner oder Permanentmagnetmotoren kann dies zu einer Restdrehung führen. Die Drehung ergibt sich mit Winkel = 360/(Polzahl). Bei Anwendungen, die synchrone oder Permanentmagnetmotoren einsetzen, müssen Sie die Restdrehung berücksichtigen und sicherstellen, dass dadurch kein sicherheitskritisches Problem entsteht. Dies trifft nicht auf Asynchronmotoren zu.

**HINWEIS**

Nach der Erstinstallation und jeder darauf folgenden Änderung der Installation oder Applikation ist eine erfolgreiche Inbetriebnahmeprüfung der STO-Funktion erforderlich.

#### Inbetriebnahmeprüfung

Es gibt zwei Arten von Inbetriebnahmeprüfungen, je nachdem, ob der STO-Parameter für manuellen (M) oder automatischen

Wiederanlauf (A) konfiguriert ist. Weitere Informationen zu den STO-Parametern finden Sie im Applikationshandbuch.

- Wenn der _Parameter 7.2.1 Safe Torque Off Response_ auf _Fehler, Reset erforderlich_ steht, führen Sie die mit einem „M“ gekennzeichneten Schritte durch.

- Wenn der _Parameter 7.2.1 Safe Torque Off Response_ auf _Warnung, kein Reset erforderlich_ steht, führen Sie die mit einem „A“ gekennzeichneten Inbetriebnahmeschritte aus.

Tabelle **1: Inbetriebnahmeprüfung für STO-Funktion**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Art der Prüfung</strong></th><th><strong>Inbetriebnahmeschritte</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Den Frequenzumrichter einschalten.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass keine Sicherheitsfehler vorliegen.</td><td></td></tr>
<tr><td>M/A</td><td>Starten Sie den Motor.</td><td></td></tr>
<tr><td>M/A</td><td>Trennen Sie über die Sicherungseinrichtung die 24 V DC-Spannungsversorgung von beiden STO-Eingangsklemmen, ohne die Netzversorgung zu unterbrechen.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass der Motor in den Freilauf geht. Dieser Vorgang kann einige Zeit in An-spruch nehmen.</td><td></td></tr>
<tr><td>M/A</td><td>Überprüfen Sie, ob an der Bedieneinheit oder im Ereignisprotokoll „STO aktiviert“ angezeigt wird.</td><td></td></tr>
<tr><td>M/A</td><td>Überprüfen Sie bei Verwendung des STO-Istwertes, ob STO aktiviert ist, indem Sie den Status des STO-Istwerts überprüfen.</td><td></td></tr>
<tr><td>M/A</td><td>Legen Sie die 24 V DC-Versorgungsspannung wieder an beide STO-Eingangsklemmen an.</td><td></td></tr>
<tr><td>M/–</td><td>Stellen Sie sicher, dass der Motor im Freilauf und angeschlossene Relais aktiviert bleiben.</td><td></td></tr>
<tr><td>M/–</td><td>Senden Sie ein Reset-Signal über Feldbus, Digital-E/A oder die Bedieneinheit.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass der Motor anläuft und innerhalb des ursprünglichen Drehzahlbereichs läuft.</td><td></td></tr>
</table>
</div>

## 1.7 Verlustleistungen und Wirkungsgrad

[Informationen zu Leistungsverlusten, inklusive Teillastverlusten, finden Sie unter https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)

<span id="page-11"></span>
