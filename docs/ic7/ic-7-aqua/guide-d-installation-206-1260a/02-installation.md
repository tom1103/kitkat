# 1 Installation

## 1.1 Sicherheits- und Installationshinweise

Eine Installationsanleitung und ein Sicherheitshandbuch sind im Lieferumfang des Frequenzumrichters enthalten. Lesen Sie alle Sicherheitsrichtlinien und Schutzmaßnahmen im Sicherheitshandbuch (BH319740379644), bevor Sie die Installation des Frequenzumrichters beginnen. Informationen zur Cybersicherheit finden Sie unter _Sicherheitsfunktionen_ im _HVACRApplikationshandbuch der iC7-Serie_ (AB528130368657) oder im _Aqua-Applikationshandbuch der iC7-Serie_ (AB493837940842). Weitere Dokumentationen – einschließlich eines Projektierungshandbuchs und eines Applikationshandbuchs – können Sie durch Scannen des QR-Codes auf der Vorderseite abrufen.

## 1.2 Erforderliche Werkzeuge

- Hebevorrichtung

- Maßband

- Schraubenschlüssel mit Verlängerungen sowie 8-, 13-, 17- und 19-mm-Steckschlüsseleinsätzen

- Torx- und Schlitzschraubendreher (T20, T25, SL1 und SL2)

- Kabel Crimpzange

- Blechstanze und/oder Zange für Kabeleinführungsplatte

## 1.3 Überprüfen der Lieferung und ihres Inhalts

Stellen Sie sicher, dass die gelieferten Teile und die Angaben auf dem Typenschild mit der Auftragsbestätigung übereinstimmen. Das Typenschild befindet sich an der unteren rechten Ecke der Außentür und auch im Inneren des Frequenzumrichters. Verwenden Sie ein ECC 200-kompatibles Data Matrix Barcode-Lesegerät, um Typencode, Artikelnummer, Seriennummer und Herstellungsdatum vom 2DCode des Typenschilds abzulesen.

![](_img/p0007-14.png){width=505px}

![](_img/p0007-15.png){width=8px}

**Abbildung 1: Beispiel für ein Typenschild**

<span id="page-8"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Typencode (2D-Code zeigt den vollständigen Typencode)</td><td>2</td><td>Bestellnummer, Seriennummer und Herstellungsdatum (JJWW)</td></tr>
<tr><td>3</td><td>Nennleistung</td><td>4</td><td>Ein- und Ausgangsspannung, Frequenz und Strom</td></tr>
<tr><td>5</td><td>Im Zertifikat verwendeter Konformitätscode</td><td>6</td><td>2D-Code:</td></tr>
<tr><td>7</td><td>Baugröße</td><td>8</td><td>Steuerkartenbezeichnung</td></tr>
</table>
</div>

## 1.4 EMV-gerechte Installation

Informationen zur EMV-gerechten Installation finden Sie im Betriebs- oder Projektierungshandbuch. Halten Sie sich außerdem an die Anweisungen zur fachgerechten Elektroinstallation.

- Verwenden Sie für die Motor- und Steuerkabel abgeschirmte Kabel (ungeschirmte Kabel in Metallrohren sind ebenfalls zulässig).

- Verbinden Sie das Schirmgeflecht an beiden Enden mit den Gehäusen. Schließen Sie einen niederohmigen Ausgleichsdraht parallel zum abgeschirmten Kabel an, wenn die Anschlusspunkte des Schirmgeflechts eine Spannungspotenzialdifferenz aufweisen. Anderenfalls unterbrechen Sie die Schirmgeflechtverbindung an einem Ende, um Erdstromschleifen zu vermeiden.

- Stellen Sie sicher, dass die Motorkabel so kurz wie möglich sind, um das Störungsniveau des gesamten Systems zu reduzieren.

- Halten Sie einen Mindestabstand von 200 mm zwischen Netzanschluss, Motorkabeln sowie Steuerleitungen ein.

- Führen Sie die Ströme vom Schirmgeflecht des Motorkabels über ein EMV-Abschirmblech mit Kabelschellen oder Kabelverschraubungen zur Einheit zurück. Durch die Montageschrauben muss stets ein guter elektrischer Kontakt von der Montageplatte zum Frequenzumrichtergehäuse gewährleistet sein.

**HINWEIS**

#### EMV-STÖRAUSSENDUNGSGRENZEN

Dieser Frequenzumrichter kann den Funkempfang stören und entspricht nicht den Störaussendungsgrenzen gemäß Kategorie C1. Bei Abtrennung des EMV-Filters erfüllt der Frequenzumrichter die Grenzwerte nach Kategorie C4, aber nicht die von Kategorie C2.

l Deshalb ist er nicht für den Einsatz in Wohngebieten vorgesehen.

l Wenden Sie sich an Danfoss, um Unterstützung zur Einhaltung der Kategorie C4 zu erhalten.

## 1.5 Installation des Frequenzumrichters

Der Einbauort ist wichtig. Der volle Ausgangsstrom steht zur Verfügung, wenn die folgenden Installationsbedingungen erfüllt sind. Für Temperaturen und Höhen außerhalb dieses Bereichs lesen Sie bitte den Abschnitt _Leistungsreduzierung_ im Projektierungshandbuch.

- Maximale Umgebungstemperatur beim Betrieb mit geringer Überlast: 40 ºC im Mittel über 24 Stunden und 45 ºC während 1 Stunde. Maximale Umgebungstemperatur bei hoher Überlast: 45 ºC im Mittel über 24 Stunden und 50 ºC während 1 Stunde.

- Minimale Umgebungslufttemperatur: -30<sup>º</sup> C.

- Höhe weniger als 1000 m über Meeresspiegel.

   1. Finden Sie die Bezeichnungen der Baugröße und der Steuerkarte heraus. Siehe **<u>Abbildung</u>** <u>1.</u>

   2. Stellen Sie sicher, dass die Betriebsumgebung und die elektrische Installation den folgenden Normen entsprechen.

      - a. Innenräume nicht klimatisiert/Verschmutzungsgrad 2.

      - b. Überspannungskategorie 3.

   3. Überprüfen Sie den Schaltplan auf Basis der Steuerkartenbezeichnung. Siehe Schritt 1 im Abschnitt _Abbildungen_ .

<span id="page-9"></span>

In Bezug auf Querschnitte und Umgebungstemperaturen müssen alle Leitungen lokale und nationale Vorschriften erfüllen. Lockere oder lose Anschlüsse können zu Gerätefehlern oder Leistungseinbußen führen. Ziehen Sie die Klemmen mit dem richtigen, in Schritt 8 im Abschnitt _Abbildungen_ angegebenen Drehmoment an.

4. Überprüfen Sie die Sicherungsspezifikationen. Siehe Schritt 2 im Abschnitt _Abbildungen_ .

Der Frequenzumrichter ist für den Einsatz in einem Stromkreis mit einem Kurzschluss-Nennstrom (SCCR) von maximal 100 kA bei der entsprechenden Nennspannung geeignet. Nähere Angaben finden Sie auf dem Typenschild. Den Nennwert des Kurzschlussstroms für Varianten mit eingebautem Trennschalter oder Hauptschalter/Kombinationsmotorregler finden Sie im Projektierungshandbuch. Verwenden Sie für IEC-Installationen mit Halbleitersicherungen einen geeigneten Schutz des Abzweigkreises gemäß den örtlichen Vorschriften.

5. Überprüfen Sie die Spezifikationen des Leistungskabels. Siehe Schritt 3 im Abschnitt _Abbildungen_ .

Verwenden Sie Kupferdraht mit einem Nennwert von mindestens 70 ºC.  Für Aluminiumdraht siehe Projektierungshandbuch.

6. Installieren Sie den Frequenzumrichter gemäß den nummerierten Schritten im Abschnitt _Abbildungen_ . Bestimmte Abbildungen/Schritte beziehen sich auf bestimmte Baugrößen und sind entsprechend gekennzeichnet. Wenn die Abbildung bzw. der betreffende Schritt für alle Varianten gilt, wird das 2. Zeichen in der Baugrößenbezeichnung durch ein x ersetzt. Zum Beispiel steht Fx09 für FA09, FB09a, FB09c, FK09a und FK09c. In Fällen, in denen die Baugrößenbezeichnungen FK09 oder FK10 verwendet werden, umfasst die Abbildung bzw. der Schritt sowohl die Varianten mit Standardhöhe (a), als auch die Varianten mit erweiterter Höhe (c).

- a. Entfernen oder öffnen Sie die Frontplatte/Tür mit einem T25-Schraubendreher.

- b. Nehmen Sie eventuell vorhandene Berührungsschutzbleche ab.

- c. Befestigen Sie die Komponenten aus dem Montagezubehör am Frequenzumrichter (Abbildung Schritt 4).

Für diesen Schritt sind die Komponenten des Montagezubehörs schraffiert in der Abbildung dargestellt.

- d. Montieren Sie den Frequenzumrichter auf oder an einer stabilen, nicht brennbaren Montagefläche wie Beton oder Metall. Siehe Schritt 5 im Abschnitt _Abbildungen_ . Bei Konfiguration mit der Option Kühlkörper-Zugang mit Abdeckung muss ausreichend Freiraum für die Zugangsabdeckung gewährleistet werden.

FK09a/FB09a, FK09c/FB09c und FK10a/FB10a können bei Installation mit dem optionalen Sockelbausatz freistehend aufgestellt werden.

   - e. Sorgen Sie für eine ordnungsgemäße Kühlung, indem Sie für den erforderlichen Freiraum rund um den Frequenzumrichter sorgen. Bei Wandmontage ist ein Mindestabstand von 225 mm nach oben und unten erforderlich, während bei Bodenmontage nur ein Mindestabstand von 225 mm nach oben eingehalten werden muss.

   - f. Stellen Sie die Öffnungen in der Kabeleinführungsplatte her. Siehe Schritt 6 im Abschnitt _Abbildungen_ .

   - g. Identifizieren Sie die Anschlüsse für Funktionserweiterungen, Feldbus, sowie für die Stromversorgungs- und Erdverbindungen. Siehe Schritt 7 im Abschnitt _Abbildungen_ .

   - h. Installieren Sie die Motor-, Netz- und Schutzerdungskabel (PE). Siehe Schritt 8 im Abschnitt _Abbildungen_ .

   - i. Installieren Sie die Steuerleitungen. Siehe Schritt 9 im Abschnitt _Abbildungen_ .

   - j. Verlegen Sie die Steuerleitungen mit den Kabelklemmen auf der linken Seite des Gehäuses. Siehe Schritt 10 im Abschnitt _Abbildungen_ .

   - k. Bringen Sie die Berührungsschutzbleche wieder an.

7. Befestigen Sie die Abdeckung mit einem T25-Schraubendreher am Frequenzumrichter. Ziehen Sie die Befestigungen mit einem Anzugsmoment von 2,3 Nm (20 in-lb) fest.

<span id="page-10"></span>

8. Führen Sie die Ersteinrichtung von Frequenzumrichter und Motor durch. Lesen Sie das _Aqua Applikationshandbuch der iC7-Serie_ oder das _HVACR Applikationshandbuch der iC7-Serie_ .

9. Konfigurieren Sie den Feldbus. Lesen die entsprechende iC7 Feldbus-Bedienungsanleitung.

## 1.6 Funktionale Sicherheit (Safe Torque Off)

Alle Sicherheitseingänge des Frequenzumrichters sind bei Auslieferung abgeschaltet. Ohne zusätzliche Verdrahtung zu den SicherheitsE/A-Klemmenblöcken (X31 und X32) ist die STO-Funktion immer aktiv und der Motor dreht sich nicht. Weitere Informationen finden Sie in der _Bedienungsanleitung zur funktionalen Sicherheit von iC7-Aqua ud iC7-HVACR_ (136R0448).

- Installieren Sie zur Deaktivierung der STO-Funktion Drahtbrücken an den Klemmen X31 und X32. Siehe Schritt 9 im Abschnitt _Abbildungen_ .

- Verdrahten Sie zur Nutzung der STO-Funktion eine Sicherungseinrichtung an einem oder beiden Sicherheits-E/A-Klemmenblöcken. Siehe Schritt 1 im Abschnitt _Abbildungen_ . Zur Verhinderung unzutreffender Fehler oder Warnungen müssen alle nicht verwendeten Sicherheits-E/A-Klemmenblöcke mithilfe von Drahtbrücken oder einer Steckbrückenklemme deaktiviert werden. Eine Steckbrückenklemme ist im Montagezubehör enthalten.

**WARNUNG**

#### RESTDREHUNG

Die STO-Funktion kann für jeden Motortyp verwendet werden. Im Leistungshalbleiter des Frequenzumrichters können 2 Fehler auftreten. Die Fehler können zu einer Restdrehung führen. Der Drehwinkel kann nach der Formel „Winkel = 360/(Polzahl)“ berechnet werden.

l Stellen Sie sicher, dass diese Restdrehung kein Sicherheitsrisiko darstellt. Dies trifft nicht auf Asynchronmotoren zu.

**HINWEIS**

Nach der Erstinstallation und jeder darauf folgenden Änderung der Installation oder Applikation ist eine erfolgreiche Inbetriebnahmeprüfung der STO-Funktion erforderlich.

#### Inbetriebnahmeprüfung

Es gibt zwei Arten von Inbetriebnahmeprüfungen, je nachdem, ob der STO-Parameter für manuellen (M) oder automatischen Wiederanlauf (A) konfiguriert ist. Weitere Informationen zu den STO-Parametern finden Sie im Applikationshandbuch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Fehler, Reset erforderlich_ steht, führen Sie die mit einem „M“ gekennzeichneten Schritte durch.

- Wenn der _Parameter 7.3.1 Safe Torque Off Response_ auf _Warnung, kein Reset erforderlich_ steht, führen Sie die mit einem „A“ gekennzeichneten Schritte aus.

**Tabelle 1: Inbetriebnahmeprüfung für STO-Funktion**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Art der Prüfung</strong></th><th><strong>Inbetriebnahmeschritte</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Den Frequenzumrichter einschalten.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass keine Sicherheitsfehler vorliegen.</td><td></td></tr>
<tr><td>M/A</td><td>Starten Sie den Motor.</td><td></td></tr>
<tr><td>M/A</td><td>Trennen Sie über die Sicherungseinrichtung die 24 V DC-Spannungsversorgung von beiden STO-Eingangsklemmen, ohne die Netzversorgung zu unterbrechen.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass der Motor in den Freilauf geht. Dieser Vorgang kann einige Zeit in An-spruch nehmen.</td><td></td></tr>
<tr><td>M/A</td><td>Überprüfen Sie, ob an der Bedieneinheit oder im Ereignisprotokoll „STO aktiviert“ angezeigt wird.</td><td></td></tr>
</table>
</div>

<span id="page-11"></span>

**Tabelle 1: Inbetriebnahmeprüfung für STO-Funktion - (Fortsetzung)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Art der Prüfung</strong></th><th><strong>Inbetriebnahmeschritte</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Überprüfen Sie bei Verwendung des STO-Istwertes, ob STO aktiviert ist, indem Sie den Status des STO-Istwerts überprüfen.</td><td></td></tr>
<tr><td>M/A</td><td>Legen Sie die 24 V DC-Versorgungsspannung wieder an beide STO-Eingangsklemmen an.</td><td></td></tr>
<tr><td>M/–</td><td>Stellen Sie sicher, dass der Motor im Freilauf und angeschlossene Relais aktiviert bleiben.</td><td></td></tr>
<tr><td>M/–</td><td>Senden Sie ein Reset-Signal über Feldbus, Digital-E/A oder die Bedieneinheit.</td><td></td></tr>
<tr><td>M/A</td><td>Stellen Sie sicher, dass der Motor anläuft und innerhalb des ursprünglichen Drehzahlbereichs läuft.</td><td></td></tr>
</table>
</div>

## 1.7 Verlustleistungen und Wirkungsgrad

Informationen zu Leistungsverlusten, inklusive Teillastverlusten, finden Sie unter <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-12"></span>
