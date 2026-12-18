# Was macht das Programm?

Das Tool überwacht einen Eingangsordner auf neue PDF-Prüfprotokolle. Du wählst einen Stempel, klickst ihn auf jede Seite der PDF, und drückst "Speichern". Das Programm sucht dann automatisch die passende DFQ-Messdatei (gleicher Programmname + gleicher Zeitstempel), kopiert beide Dateien in die entsprechenden Ausgabeordner und verschiebt die Originale ins Archiv. Dateien älter 7 Tage im Archiv werden automatisch gelöscht.

# Konfiguration

## PDF Öffnungspfad  (Einstellungen → PDF Öffnungspfad festlegen)

Der Ordner, den das Tool auf neue PDFs überwacht. Hier müssen auch die DFQ-Dateien liegen, sofern kein separater DFQ-Ordner gesetzt ist.

## PDF Speicherpfad  (Einstellungen → PDF Speicherpfad festlegen)

Wohin die gestempelte PDF und die DFQ-Datei nach dem Speichern kopiert werden.

## DFQ Eingang festlegen  (Einstellungen → DFQ Eingang festlegen)

Falls DFQ-Dateien in einem anderen Ordner als die PDFs liegen, kann hier ein separater Pfad gesetzt werden. Standardmäßig wird der Öffnungspfad verwendet.

## DFQ Ausgang festlegen (Einstellungen → DFQ Ausgang festlegen)

Speicherort für DFQ Dateien festlegen (für Upload)

## Programme konfigurieren  (Einstellungen → Programme zum Stempeln festlegen)

Legt fest, welche PDFs in der Liste angezeigt werden. Jeder Eintrag besteht aus drei Teilen, getrennt durch Semikolon:

```
Werkstück;Mblatt;Zustand
z. B.  0001_300_049_C_V1;0001_300_049_F;H_4PLT_da_df_MdK
```

Eine PDF erscheint in der Liste, wenn alle drei Teile im Dateinamen enthalten sind. Ist die Liste leer, werden alle PDFs im Öffnungsordner angezeigt (außer im Lernmodus, dort werden nur bekannte Programme angezeigt).

Mit dem Lernmodus (siehe unten) muss diese Liste nicht mehr von Hand gepflegt werden: Programme, die mit "Stempeltool" und "EiQMI" beantwortet werden, trägt das Tool hier automatisch ein.

## Programme für Stabilitätsprüfung festlegen (Einstellungen → Programme für Stabilitätsprüfung festlegen)

PDFs werden in Ordner zur Stabilitätsprüfung abgelegt und DFQ Dateien von diesen Programmen werden in den alten O-Qis_Eingang Ordner verschoben um den normalen O-Qis Uploadflow zu durchlaufen.
z.B. Programme zur Stabilitätsprüfung
Format gleich "Programme konfigurieren"

## Programme stempeln, DFQ nach O-Qis  (Einstellungen → Programme)

Diese PDFs werden ganz normal gestempelt und im PDF Speicherpfad abgelegt. Die zugehörige DFQ wird aber nicht in den DFQ Ausgang, sondern in den O-Qis Eingang Ordner kopiert (Programme, die nicht im EiQMI abgelegt werden). Format wie "Programme konfigurieren". Wird vom Lernmodus befüllt.

## Programme mit Gear4ZF  (Einstellungen → Programme)

Programme, die mit Gear4ZF ausgewertet werden. Ihre PDFs werden im Tool nicht angezeigt, sondern samt DFQ in den Unterordner "Eingang_Sonstige" des Öffnungspfads verschoben (unabhängig von der Option "Nicht zugeordnete Programme verschieben"). Format wie "Programme konfigurieren". Wird vom Lernmodus befüllt.

## PDF Stabilitätsprüfung Ordner festlegen (Einstellungen → Stabilitätsprüfung PDF Ordner festlegen)

In diesem Ordner werden die PDFs aus der Liste Programme für O-Qis abgelegt

## O-Qis Eingang Ordner festlegen (Einstellungen → O-Qis-Eingang Pfad festlegen)

Pfad zum normalen O-Qis Upload Ordner (standart C:\users\public\zff\O-Qis\O-Qis_Eingang)

## Lernmodus  (Einstellungen → Optionen → Lernmodus)

Mit aktivem Lernmodus werden nur Programme angezeigt, die in einer der Listen stehen. Der Programmname wird aus dem Dateinamen gelesen (alles vor dem Zeitstempel). Taucht eine PDF eines neuen Programms auf, fragt das Tool einmalig nach:

1. Auswertung mit **Stempeltool**, **Gear4ZF** oder **Stabilitätsprüfung**?
2. Bei Stempeltool: Ablage im **EiQMI**?

Die Antwort wird automatisch in die passende Liste eingetragen:

Gear4ZF → Eintrag in "Programme mit Gear4ZF": die PDF wird nicht angezeigt, sondern samt DFQ nach "Eingang_Sonstige" verschoben.

Stabilitätsprüfung → Eintrag in "Programme für O-Qis": die PDF wird ohne Stempeln in den Stabilitätsprüfung-Ordner verschoben, die DFQ in den O-Qis Eingang.

Stempeltool + EiQMI → Eintrag in "Programme zum Stempeln": normaler Ablauf.

Stempeltool, nicht EiQMI → Eintrag in "Programme stempeln, DFQ nach O-Qis": die PDF wird gestempelt, die DFQ geht in den O-Qis Eingang.

Eine falsche Antwort kann in den Einstellungen unter "Programme" korrigiert werden: Eintrag aus der Liste löschen und in die richtige Liste eintragen.

Die Abfrage erscheint nicht von selbst, damit sie das Stempeln nicht unterbricht. Stattdessen wird unter der Dateiliste ein roter Button "neue Programme – jetzt zuordnen" eingeblendet. Erst ein Klick darauf startet die Abfragen. Das Schließen-Kreuz bricht ab, die übrigen Programme bleiben im Button erhalten.

Programme, die bereits in einer Liste stehen, werden nicht erneut abgefragt. Im Einfachen Stempel-Modus hat der Lernmodus keine Wirkung.

# Programme bearbeiten  (Einstellungen → Programme → Programme bearbeiten)

Zeigt alle bekannten Programme aus den vier Listen. Mit dem Suchfeld wird gefiltert. Pro Programm kann der Typ (EiQMI, DFQ nach O-Qis, Stabilitätsprüfung, Gear4ZF) per Auswahlfeld geändert oder das Programm mit "✕" entfernt werden. Erst "Speichern" übernimmt die Änderungen. Die Textfelder der Listen in den Einstellungen werden danach neu geladen; ungespeicherte Änderungen darin gehen dabei verloren. Ein entferntes Programm wird im Lernmodus beim nächsten Auftreten erneut abgefragt.

# Verlauf  (Menü → Verlauf)

Listet, was das Tool zuletzt gemacht hat: Zuordnungen von Programmen, Verschiebungen nach Eingang_Sonstige oder in den Stabi-Ordner und gestempelte PDFs mit Zielordnern. Das Suchfeld filtert nach Dateiname, Aktion oder Ziel.

# Aufräumen

Der Ordner "Eingang_Sonstige" wird wie das Archiv automatisch bereinigt: Dateien, die älter als 7 Tage sind, werden gelöscht.

# Dateinamens-Format

PDFs und DFQ-Dateien müssen alle drei Programmteile sowie einen Zeitstempel im Namen tragen. Zwei Formate werden erkannt:

```
YYYYMMDDHHmmss        →  20260614143022
YYYYMMDD_HHmmss       →  20260614_143022
```

PDF und DFQ brauchen denselben Zeitstempel – so findet das Tool die zusammengehörenden Dateien. Beispiel für ein gültiges Dateinamens-Paar:

```
0001 300 049 (C);0001 300 049 (f);V1-SLF_20260614_143022.pdf
0001 300 049 (C);0001 300 049 (f);V1-SLF_20260614_143022.dfq

oder

0001 300 049 (C);0001 300 049 (f);V1-SLF_20260614_143022.pdf
0001 300 049 (f);0001 300 049 (C);V1-SLF_20260614143022.dfq
```

# Workflow

1. PDF in der Liste links auswählen → sie öffnet sich im Viewer.
2. Stempel oben links anklicken (iO, iT, niO ...) → Vorschau erscheint.
3. Auf jede Seite der PDF klicken um den Stempel zu platzieren.
4. "Speichern" drücken → DFQ wird gesucht, beide Dateien gespeichert (DFQ bei Programmen der Liste "DFQ nach O-Qis" im O-Qis Eingang), Originale archiviert.

# Einfacher Stempel-Modus  (Fallback)

Unter Einstellungen → "Einfacher Stempel-Modus (kein DFQ, kein Archiv)" kann ein vereinfachter Betrieb aktiviert werden: Die DFQ-Suche und das Verschieben der Originale entfallen. Es wird nur die gestempelte PDF gespeichert. Der Modus ist in der Titelleiste als [Einfacher Modus] sichtbar.

# Archiv

Originaldateien (PDF + DFQ) werden nach dem Speichern automatisch in den Unterordner "Archiv" im Öffnungspfad verschoben und nach 7 Tagen automatisch gelöscht.
