---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

Explainer „Ägypten: eine Hochkultur am Nil“ (`strand: geschichte/urgeschichte`, issue lernapps/apps#501), Deutsch und Englisch, beide vollständig. Gemeinsame Regeln des Fachs: `docs/konzepte/epic/regeln.md` im Branch `konzepte/geschichte` von lernapps/app-templates.

## Curriculum

Lernlandkarte Geschichte (`map/geschichte.yaml` in lernapps/apps), Strang `urgeschichte`. Orientierung: Lehrpläne Hessen, Bayern, Nordrhein-Westfalen (siehe `.vibe/research-geschichte.md` in lernapps/apps). Keine Klassenstufe in Titeln und Texten.

## Competencies

- Kapitel `nil` (Leben am Nil), recap `geschichte/neolithische-revolution` in `src/nil/wiederholung.yaml`:
  - `nil-und-hochkultur`: Ich kann erklären, warum am Nil eine Hochkultur entstand und wie die Nilschwemme das Leben der Menschen bestimmte. Seite `src/nil/nil-und-hochkultur.yaml`; Übungen `nil-jahreslauf`, `nil-schlamm`, `nil-karte`, `nil-regen`, `nil-folgen`.
  - `merkmale-hochkultur`: Ich kann die Merkmale einer Hochkultur nennen … Seite `src/nil/merkmale-hochkultur.yaml`; `merkmale-kette`, `merkmale-beispiele`, `merkmale-dorf`, `merkmale-arbeitsteilung`.
  - `hieroglyphen`: Seite `src/nil/hieroglyphen.yaml`; `hiero-zeichen`, `hiero-warum`, `hiero-bilder`, `hiero-quelle`, `hiero-rosette`.
  - `leistungen-aegypten`: Seite `src/nil/leistungen-aegypten.yaml`; `leistungen-tage`, `leistungen-anlass`, `leistungen-wirkung`, Urteil `urteil-belege`, `urteil-antwort`.
- Kapitel `pharao` (Pharao, Götter und Gesellschaft):
  - `pharao-und-gesellschaft`: `src/pharao/pharao-und-gesellschaft.yaml`; `pyramide-stufen`, `pyramide-sennu`, `pyramide-bauern`, `pyramide-sklaven`, `pyramide-befehl`.
  - `religion-aegypten`: `src/pharao/religion-aegypten.yaml`; `religion-quelle`, `religion-goetter`, `religion-weg`, `religion-pyramide`, `religion-beigaben`.
  - `monarchie`: `src/pharao/monarchie.yaml`; `monarchie-begriff`, `monarchie-gehorsam`, `monarchie-begruendung`, `monarchie-merkmale`, Urteil `urteil-belege-pharao`, `urteil-antwort-pharao`.

## Content structure

- Jede Seite: Abschnitte `einstieg` (Leitfrage fett am Anfang, Szene mit Sennu), `erklaerung` (Text, Figur oder Tabelle, `definition`), `uebung` (mindestens vier Übungen verschiedener Art). Letzte Seite eines Kapitels: Abschnitt `rueckblick` mit Urteil (Belege als `multiple-choice`, Antwort als `single-choice`).
- Die erste inhaltliche Seite jedes Kapitels beginnt mit der `ZeitstrahlAnzeige` (G-01, `massstab: gross`, Abschnitt −3000 bis −30). Ihr `texte`-Block steht in jeder Seite gleich; den Vergleich `frueher: Jungsteinzeit` hat nur die Seite, die nach ihr fragt (`nil-und-hochkultur`).
- Bilder: ausser dem Pyramiden-Schaubild nur Originale (NASA, Hunefer, Rosette, Nachbildung des Nacht-Wandbilds, Cheops, Tutanchamun, Nachweise in den figure-Blöcken). Ein Bild mit unbekanntem Urheber kommt nicht in die App: Die Seite beschreibt es im Text und verlinkt es (Palette des Narmer auf `monarchie`: Wikimedia Commons und Ägyptisches Museum Kairo, egymonuments.gov.eg). Ungeprüftes zu einem Bild steht als YAML-Kommentar beim Nachweis, nicht in der Unterschrift.
- Die Checkliste der Hochkultur (sieben Merkmale) ist eine `table` auf `merkmale-hochkultur`; jede Seite sagt am Ende des Erklärteils, welches Merkmal „abgehakt“ ist.
- Länge: höchstens 350 Wörter Lesetext je Seite, Text-Blöcke nie mehr als vier hintereinander.

## Components

Die Seite der Einführung erklärt in einer kleinen Szene, was man sieht und was man bedienen kann; spätere Seiten und Übungen nennen nur die Aufgabe. Begriffe und Beschriftungen bleiben gleich.

| Komponente | Einführung | Bedienung | Begriffe (de / en) | Beschriftungen und Farben |
|---|---|---|---|---|
| Zeitstrahl (`ZeitstrahlAnzeige`) | `nil-und-hochkultur` | nur ablesen | Zeitstrahl / timeline; v. Chr. / BC; ≈ = ausgelassene Zeit | „Überblick: die ganze Geschichte“, „Zum Vergleich:“; Balken schwarz, Zeitabschnitte mit eigener Farbe und Muster (aus der Komponente) |
| Satellitenbild (`labelled-figure`) | `nil-und-hochkultur` | nur ansehen, Zahlen nicht anklickbar; in `nil-karte` Auswahlliste je Zahl | Satellitenbild / satellite picture (nicht „Karte“); Nildelta / Nile delta | Zahlen 1 Mittelmeer, 2 Nildelta, 3 Nil, 4 Wüste |
| Schaubild Gesellschaftspyramide (`labelled-figure`) | `pharao-und-gesellschaft` | nur ansehen; in `pyramide-stufen` Auswahlliste je Zahl | Schaubild / diagram; Stufe / layer | 1 bis 5 von oben, ▲ wenige, ▼ die meisten; Farben aus der SVG |
| Quellenkärtchen (`table`, `rowHeaders`) | `hieroglyphen` | nur lesen | Quellenkärtchen / source card; Überrest / remains | Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition? |
| Checkliste der Hochkultur (`table`) | `nil-und-hochkultur` (Begriff „abgehakt“), Tabelle auf `merkmale-hochkultur` | nichts anklicken, im Kopf abhaken | abgehakt / ticked off | sieben Merkmale, immer gleich benannt („große Bauwerke“ / “great buildings”) |

Kurven kommen nicht vor.

## Terminology

„du“ (de) und „you“ (en). Figur **Sennu**, ein erfundener Schreiberlehrling (immer „erfunden“ genannt). „Pharao“ (pharaoh), „Wesir“ (vizier), „Nilflut“ (Nile flood), „Hochkultur“ (advanced civilisation). Jahreszahlen „3000 v. Chr.“ / „3000 BC“. Jeder Glossarbegriff (`definition`) steht nur einmal in der App. Keine Zahl in den Optionen eines `ordering`.

## Exercise patterns

- Reihenfolge (`ordering`): Kette von Ursache und Folge, ohne Zahlen (`merkmale-kette`, `pyramide-befehl`).
- Zuordnen (`matching`): Beispiel zu Merkmal (`merkmale-beispiele`), Zahl am Bild zu Name (`pyramide-stufen`, `nil-karte`, mit `legend: false`).
- Eine Übung zielt nur auf Fehler, die die Seite vorher im Erklärteil behandelt hat (nicht erst in `info`, Merkkasten oder nach der Übung).
- Auswahl (`single-choice`, `multiple-choice`, `true-false`): immer mit `info` je Option; Fehlvorstellungen: Sklaven bauten die Pyramiden, Regen im Nilland, Monarchie wird gewählt.
- Offene Aufgabe (`open-task`): am Ende eines Kapitels, in dem die Lage einer Gruppe zu erklären ist (`pharao-bauern-lage` auf `monarchie`); Musterantwort nur mit Gründen aus dem Kapitel.
- Zahl (`number`): `leistungen-tage` mit Rückmeldung zur Fehlzahl 360.
- Quelle oder Darstellung: `hiero-quelle`; Quellenkärtchen als `table` mit `rowHeaders` (Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition?).

## Figures

- **Gesellschaftspyramide (Vorlage für #501, #510, #515):** `labelled-figure` mit `image: images/gesellschaftspyramide-<n>.svg`, n = 3, 4 oder 5 Stufen. Die SVG enthält keinen Text; die Namen der Stufen sind die `labels` (je `{ de, en }`), die Marker 1 bis n zählen von oben (Spitze, wenige) nach unten (Basis, die meisten Menschen). Die Stufen-Mitten für `x: 50`, `y` in %: n=3: 23.1, 51.4, 79.8; n=4: 19.2, 40.4, 61.7, 82.9; n=5: 16.9, 33.8, 50.8, 67.8, 84.8. Zwei Randmarken über der Spitze (`▲`, x 50, y 4) und unter der Basis (`▼`, x 50, y 97) tragen „Wenige Menschen“ und „Die meisten Menschen“. In einer Übung (`matching` mit `pairsFrom: material`) steht dieselbe Figur mit `legend: false` und ohne die Randmarken. Die SVG erzeugt `.vibe/sketches/pyramide.py`. Beispiel: `src/pharao/pharao-und-gesellschaft.yaml`. Quelle: eigene Zeichnung, CC-BY-4.0.

## Sources

Lernlandkarte (`map/geschichte.yaml`) und `.vibe/research-geschichte.md` in lernapps/apps; Fakten mit allgemein bekannter Fachliteratur geprüft (Kalender mit 12 mal 30 und 5 Tagen, Cheops-Pyramide um 2560 v. Chr. und rund 146 m, Stein von Rosette um 196 v. Chr., gefunden 1799, entziffert 1822, Totengericht mit Herzwägung). Bilder von Wikimedia Commons: Nil aus dem All (NASA, gemeinfrei), Totengericht aus dem Totenbuch des Hunefer (gemeinfrei), Stein von Rosette (Hans Hillewaert, CC BY-SA 4.0). Das Zitat aus dem Totenbuch ist eine eigene Nacherzählung und so gekennzeichnet. Nicht geprüft: Einzelheiten der Zuordnung des Hunefer-Bildes (Horus führt den Toten) gegen die Sammlung des British Museum.

## Adding a chapter or round

1. Kapitelordner `src/<kapitel>/` mit `chapter.yaml` (Titel, `summary` mit Leitfrage, `pages`), Kapitel in `chapters` von `src/app.yaml`.
2. Pro Kompetenz der Karte eine Seite mit `competencies: [id]`; Vorwissen von außerhalb auf einer Seite mit `recap`.
3. Seite nach dem Muster von `src/pharao/pharao-und-gesellschaft.yaml`; Zeitstrahl-Block aus `.vibe/sketches/zeit.yaml` (bei Bedarf Abschnitt anpassen) (`frueher` nur, wenn die Seite danach fragt) mit `python3 .vibe/sketches/assemble.py <datei>` einsetzen, das auch die Sprachfelder in Anführungszeichen setzt.
4. Pyramide: siehe Abschnitt Figures.
5. `npx vp check --fix`, `npx vp build`, `npx --no -- lernapps check`, Commit auf `work`.

## Rules learned from mistakes

- Ein Text mit „, “ oder „: “ in einer Sprachtabelle `{ de: …, en: … }` steht in Anführungszeichen; `.vibe/sketches/quote.py` setzt sie.
- `source` einer Figur ist eine Sprachtabelle oder eine Adresse, nie ein einfacher Text bei zwei Sprachen. Laute oder Zahlen in Tabellenzellen brauchen ebenfalls `{ de, en }`.
- Eine Tabelle mit drei Spalten läuft bei 360 px seitlich aus dem Bild: zwei Spalten nehmen.
- Mehr als vier Text- oder Definitionsblöcke hintereinander meldet der Check: eine Figur, Tabelle oder Übung dazwischen setzen.
- Eine Übung mit nur Auswahlfragen meldet der Check: Reihenfolge, Zuordnen oder Zahl dazu nehmen.
- Der Check zählt für die 350 Wörter die deutschen Text-, Definitions- und Zitatblöcke; Link-Adressen zählen mit.
