# 1 Installation

## 1.1 Sicherheits- und Installationshinweise

Eine Installationsanleitung und ein Sicherheitshandbuch sind im Lieferumfang des Frequenzumrichters enthalten. Lesen Sie alle Sicherheitsrichtlinien und Schutzmaßnahmen im Sicherheitshandbuch (BH319740379644), bevor Sie die Installation des Frequenzumrichters beginnen. Informationen zur Cybersicherheit finden Sie unter _Sicherheitsfunktionen_ im _HVACRApplikationshandbuch der iC7-Serie_ (AB528130368657) oder im _Aqua-Applikationshandbuch der iC7-Serie_ (AB493837940842). Weitere Dokumentationen – einschließlich eines Projektierungshandbuchs und eines Applikationshandbuchs – können Sie durch Scannen des QR-Codes auf der Vorderseite abrufen.

## 1.2 Erforderliche Werkzeuge

- Hubvorrichtung

- Maßband

- Schraubenschlüssel mit Verlängerungen sowie 8-, 17- und 19-mm-Steckschlüsseleinsätzen

- Torx- und Schlitzschraubendreher (T15, T20, T25, T30, T40, T50, SL1 und SL2)

- Kabelcrimper

- Blechstanze und/oder Zange für Kabeleinführungsplatte

## 1.3 Überprüfung der Sendung und des Inhalts

Stellen Sie sicher, dass die gelieferten Teile und die Angaben auf dem Typenschild mit der Auftragsbestätigung übereinstimmen. Das Typenschild befindet sich oben auf dem Frequenzumrichter. Verwenden Sie ein ECC 200-kompatibles Data Matrix-Barcodelesegerät, um Typencode, Bestellnummer, Seriennummer und Herstellungsdatum vom 2D-Code auf dem Typenschild abzulesen.

![](_img/p0007-14.png){width=558px}

![](_img/p0007-15.png){width=8px}

Abbildung **1: Beispiel für ein Typenschild**

- 1 Typencode (2D-Code zeigt den vollständigen Typencode) 2 Bestellnummer, Seriennummer und Herstellungsdatum (JJWW)

- 3 Nennleistung 4 Ein- und Ausgangsspannung, Frequenz und Strom 5 Auf dem Zertifikat verwendeter Konformitätscode 6 2D-Code: 7 Baugröße 8 Steuerkartenbezeichnung

<span id="page-8"></span>

## 1.4 EMV-gerechte Installation

Informationen zur EMV-gerechten Installation finden Sie im Projektierungshandbuch. Halten Sie sich außerdem an die Anweisungen zur fachgerechten Elektroinstallation.

- Verwenden Sie für Motorausgangs-, DC- und Steuerkabel abgeschirmte Kabel (ungeschirmte Kabel in Metallrohren sind ebenfalls zulässig).

- Verbinden Sie das Schirmgeflecht an beiden Enden mit den Gehäusen. Schließen Sie einen niederohmigen Ausgleichsdraht parallel zum abgeschirmten Kabel an, wenn die Anschlusspunkte des Schirmgeflechts eine Spannungspotenzialdifferenz aufweisen. Anderenfalls unterbrechen Sie die Schirmgeflechtverbindung an einem Ende, um Erdstromschleifen zu vermeiden.

- Stellen Sie sicher, dass die Motor- und DC-Kabel so kurz wie möglich sind, um das Störungsniveau des gesamten Systems zu reduzieren.

- Halten Sie, wenn möglich, zwischen Netzeingang, Motorkabeln und Steuerleitungen einen Mindestabstand von 200 mm (7.9 in) ein.

- Führen Sie die Ströme vom Schirmgeflecht des Motorkabels über ein EMV-Abschirmblech mit Kabelschellen oder Kabelverschraubungen zum Gerät zurück. Durch die Montageschrauben muss stets ein guter elektrischer Kontakt vom Abschirmblech zum Frequenzumrichtergehäuse gewährleistet sein.

- Mit ( ! ) gekennzeichnete Teile müssen installiert werden. Siehe Schritt 4 im Abschnitt _Abbildungen_ .

**HINWEIS**

#### EMV-STÖRAUSSENDUNGSGRENZEN

- Dieser Frequenzumrichter kann den Funkempfang stören und entspricht nicht den Emissionsgrenzwerten der Kategorie C1. Bei abgetrenntem EMV-Filter erfüllt der Frequenzumrichter die Grenzwerte nach Kategorie C4, aber nicht nach Kategorie C2.

- Nicht für den Einsatz in Wohngebieten vorgesehen.

- Wenden Sie sich an Danfoss, um Unterstützung zur Einhaltung der Kategorie C4 zu erhalten.

## 1.5 Installation des Frequenzumrichters

**WARNUNG**

#### STROMSCHLAGGEFAHR

Das Berühren eines nicht abgedeckten Motor-, Netz- oder DC-Anschlusssteckers oder -anschlusses kann zum Tod oder zu schweren Verletzungen führen.

- Alle Stecker und Klemmenschutzabdeckungen für die Motor-, Netz- und DC-Anschlüsse müssen innerhalb des IP20-Gehäuses installiert werden, um die Schutzart IP20 zu gewährleisten. Wenn Stecker und Klemmenabdeckungen nicht installiert sind, gilt die Schutzart IP00.

Der Einbauort ist wichtig. Der volle Ausgangsstrom steht zur Verfügung, wenn die folgenden Installationsbedingungen erfüllt sind. Für Temperaturen und Höhen außerhalb dieses Bereichs lesen Sie bitte den Abschnitt _Leistungsreduzierung_ im Projektierungshandbuch.

- Maximale Umgebungslufttemperatur: 40 ºC bei geringer Überlast beziehungsweise 50 ºC bei hoher Überlast.

- Maximale Temperatur der Umgebungsluft: -30<sup>º</sup> C.

- Höhe weniger als 1000 m über Meeresspiegel.

   1. Identifizieren Sie die Bezeichnungen von Baugröße und Steuerkarte. Siehe Abbildung <u>1.</u>

   2. Stellen Sie sicher, dass die Betriebsumgebung und die elektrische Installation den folgenden Normen entsprechen:

      - a. Innenräume nicht klimatisiert/Verschmutzungsgrad 2.

      - b. Überspannungskategorie 3.

   3. Überprüfen Sie den Schaltplan auf Basis der Steuerkartenbezeichnung. Siehe Schritt 1 im Abschnitt _Abbildungen_ .

<span id="page-9"></span>

In Bezug auf Querschnitte und Umgebungstemperaturen müssen alle Leitungen lokale und nationale Vorschriften erfüllen. Lockere oder lose Anschlüsse können zu Gerätefehlern oder Leistungseinbußen führen. Ziehen Sie die Klemmen gemäß dem in Schritt 7 im Abschnitt _Abbildungen_ angegebenen Drehmoment an.

4. Überprüfen Sie die Sicherungsspezifikationen. Siehe Schritt 2 im Abschnitt _Abbildungen_ .

Dieses Produkt ist für den Einsatz in einem Stromkreis mit einem Kurzschluss-Nennstrom (SCCR) von maximal 100 kA bei der entsprechenden Nennspannung des Frequenzumrichters geeignet. Weitere Informationen finden Sie auf dem Typenschild. Den Nennwert für den Kurzschlussstrom für Varianten mit eingebautem Trennschalter oder Leistungsschalter/Kombinationsmotorregler finden Sie im Projektierungshandbuch. Verwenden Sie bei IEC-Installationen mit Halbleitersicherungen einen geeigneten Schutz des Abzweigkreises gemäß den örtlichen Vorschriften.

5. Überprüfen Sie die Spezifikationen des Leistungskabels. Siehe Schritt 3 im Abschnitt _Abbildungen_ .

Verwenden Sie Kupferdraht mit einem Nennwert von mindestens 70<sup>°</sup> C  für die Gehäuse Fx02–Fx07 und 90<sup>°</sup> C  für Gehäuse des Typs Fx08. Für Aluminiumdraht siehe Projektierungshandbuch.

6. Installieren Sie den Frequenzumrichter gemäß den nummerierten Schritten im Abschnitt Abbildungen. Bestimmte Abbildungen/Schritte beziehen sich auf bestimmte Baugrößen und sind entsprechend gekennzeichnet. Wenn die Abbildung bzw. der betreffende Schritt für alle Varianten gilt, wird das 2. Zeichen in der Baugrößenbezeichnung durch ein x ersetzt – z. B. steht Fx06 für FA06, FB06 und FK06.

   - a. Befestigen Sie die Komponenten aus dem Montagezubehör am Frequenzumrichter. Siehe Schritt 4 im Abschnitt _Abbildungen_ .

   - b. Montieren Sie den Frequenzumrichter auf oder an einer stabilen, nicht brennbaren Montagefläche wie Beton oder Metall. Siehe Schritt 5 im Abschnitt _Abbildungen_ . Sorgen Sie für ausreichende Kühlung, indem Sie einen freien Mindestabstand (C) über und unter dem Frequenzumrichter einhalten.

   - c. Entfernen Sie bei den Baugrößen FB06–FB08 und FK06–FK08 die Kabeleinführungsplatte vom Sockel des Frequenzumrichters. Bereiten Sie die Kabeleinführungsplatte wie in Schritt 6 im Abschnitt _Abbildungen_ dargestellt vor. Bringen Sie zum Schluss wieder die Kabeleinführungsplatte an.

Einige Kabeleinführungsplatten sind mit vorgebohrten Löchern versehen.

Für die Baugrößen FB06–FB08 finden Sie die Dichtung, die um die Kabeleinführungsplatte herum verläuft (in Schritt 6.4 im Abschnitt _Abbildungen_ dargestellt), im Montagezubehör.

   - d. Installieren Sie die Motor-, Netz- und Erdungskabel und schließen Sie diese wie gemäß Schritt 7 im Abschnitt _Abbildungen_ an. Führen Sie bei den Baugrößen FB06–FB08 das abisolierte Kabel so weit ein, bis das Kabelgehäuse die Kunststoffwand (A), wie in Schritt 7.6 im Abschnitt _Abbildungen_ dargestellt, berührt.

   - e. Installieren Sie die Steuerleitungen. Siehe Schritt 8 im Abschnitt _Abbildungen_ .

   - f. Verlegen Sie die Steuerleitungen auf der linken Seite des Frequenzumrichters. Sichern Sie die Steuerleitungen mit den schattiert abgebildeten Befestigungspunkten, wie in Schritt 9 im Abschnitt _Abbildungen_ dargestellt.

7. Befestigen Sie die Abdeckung sicher am Frequenzumrichter.

8. Führen Sie die Ersteinrichtung von Frequenzumrichter und Motor durch. Lesen Sie das _Aqua-Applikationshandbuch der iC7-Serie_ beziehungsweise das _HVACR-Applikationshandbuch der iC7-Serie_ .

9. Konfigurieren Sie den Feldbus. Lesen Sie die entsprechende iC7 Feldbus-Bedienungsanleitung.

<span id="page-10"></span>

## 1.6 Funktionale Sicherheit (Safe Torque Off)

Alle Sicherheitseingänge des Frequenzumrichters sind bei Auslieferung abgeschaltet. Ohne zusätzliche Verdrahtung zu den SicherheitsE/A-Klemmenblöcken (X31 und X32) ist die STO-Funktion immer aktiv und der Motor dreht sich nicht. Weitere Informationen finden Sie in der _Bedienungsanleitung zur funktionalen Sicherheit von iC7-Aqua und iC7-HVACR_ (136R0448).

- Installieren Sie zur Deaktivierung der STO-Funktion Drahtbrücken an den Klemmen X31 und X32. Siehe Schritt 8 im Abschnitt _Abbildungen_ .

- Verdrahten Sie zur Nutzung der STO-Funktion eine Sicherungseinrichtung an einem oder beiden Sicherheits-E/A-Klemmenblöcken. Siehe Schritt 1 im Abschnitt _Abbildungen_ . Zur Verhinderung unzutreffender Fehler oder Warnungen müssen alle nicht verwendeten Sicherheits-E/A-Klemmenblöcke mithilfe von Drahtbrücken oder einer Steckbrückenklemme deaktiviert werden. Eine Steckbrückenklemme ist im Montagezubehör enthalten.

**WARNUNG**

#### RESTDREHUNG

Die STO-Funktion kann für jeden Motortyp verwendet werden. Im Leistungshalbleiter des Frequenzumrichters können 2 Fehler auftreten. Die Fehler können zu einer Restdrehung führen. Der Drehwinkel kann nach der Formel „Winkel = 360/(Polzahl)“ berechnet werden.

l Stellen Sie sicher, dass diese Restdrehung kein Sicherheitsrisiko darstellt. Dies trifft nicht auf Asynchronmotoren zu.

**HINWEIS**

Nach der Erstinstallation und jeder darauf folgenden Änderung der Installation oder Applikation ist eine erfolgreiche Inbetriebnahmeprüfung der STO-Funktion erforderlich.

#### Inbetriebnahmeprüfung

Es gibt zwei Arten von Inbetriebnahmeprüfungen, je nachdem, ob der STO-Parameter für manuellen (M) oder automatischen

Wiederanlauf (A) konfiguriert ist. Weitere Informationen zu den STO-Parametern finden Sie im Applikationshandbuch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Fehler, Reset erforderlich_ steht, führen Sie die mit einem „M“ gekennzeichneten Schritte durch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Warnung, kein Reset erforderlich_ steht, führen Sie die mit einem „A“ gekennzeichneten Schritte durch.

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
</table>
</div>

<span id="page-11"></span>

Tabelle **1: Inbetriebnahmeprüfung für STO-Funktion -** (Fortsetzung)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Art der Prüfung</strong></th><th><strong>Inbetriebnahmeschritte</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/–</td><td>Stellen Sie sicher, dass der Motor im Freilauf und angeschlossene Relais aktiviert bleiben.</td><td></td></tr>
<tr><td>M/–</td><td>Senden Sie ein Reset-Signal über Feldbus, Digital-E/A oder die Bedieneinheit.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass der Motor anläuft und innerhalb des ursprünglichen Drehzahlbereichs läuft.</td><td></td></tr>
</table>
</div>

## 1.7 Verlustleistungen und Wirkungsgrad

Informationen zu Leistungsverlusten, inklusive Teillastverlusten, finden Sie unter <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-12"></span>
