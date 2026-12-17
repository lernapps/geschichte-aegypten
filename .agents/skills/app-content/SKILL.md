---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

<!--
Skeleton. Delete this comment when you fill the guide.
- When: after the plan is confirmed, before any content. Replace every placeholder comment below; none may remain
  (`lernapps check`, rule app-content-guide, fails once the plan is in Commit).
- Keep the headings.
- Concrete, for an agent without your conversation: files, ids, data files, one example.
  - No: "Use varied exercises with figures where they help."
  - Yes: "Every page ends with section `uebung`: one `generated` exercise of pattern 'Ohmsches Gesetz' from
    `src/data/widerstaende.yaml`, one `matching` of symbols and parts."
- Content decision changes → update this file in the same commit.
- Public: no personal data, no goals of one learner.
-->

## Curriculum

<!-- FILL IN: Land, Schulform, Jahrgang; orientation (Lehrplan: document, issuer, year, address, page and unit per
part; welcome, not required); where the creator's material differs, and which one the app follows. -->

## Competencies

<!-- FILL IN: every competency as "Ich kann …", grouped by chapter; per competency: page or round (file, id),
exercise ids. -->

## Content structure

<!-- FILL IN: how a chapter, page or round is built: sections or question groups in order, ids or titles, what
each holds; length. -->

## Terminology

<!-- FILL IN: terms used and avoided (why); units, notation; how learners are addressed; glossary terms with
wording. -->

## Exercise patterns

<!-- FILL IN: per pattern: name, competency, archetype form (block or question type, fixed parts, what varies),
one example (file, id), data file. -->

## Figures

- **Gesellschaftspyramide (Vorlage für #501, #510, #515):** `labelled-figure` mit `image: images/gesellschaftspyramide-<n>.svg`, n = 3, 4 oder 5 Stufen. Die SVG enthält keinen Text; die Namen der Stufen sind die `labels` (je `{ de, en }`), die Marker 1 bis n zählen von oben (Spitze, wenige) nach unten (Basis, die meisten Menschen). Die Stufen-Mitten für `x: 50`, `y` in %: n=3: 23.1, 51.4, 79.8; n=4: 19.2, 40.4, 61.7, 82.9; n=5: 16.9, 33.8, 50.8, 67.8, 84.8. Zwei Randmarken über der Spitze (`▲`, x 50, y 4) und unter der Basis (`▼`, x 50, y 97) tragen „Wenige Menschen“ und „Die meisten Menschen“. In einer Übung (`matching` mit `pairsFrom: material`) steht dieselbe Figur mit `legend: false` und ohne die Randmarken. Die SVG erzeugt `.vibe/sketches/pyramide.py`. Beispiel: `src/pharao/pharao-und-gesellschaft.yaml`. Quelle: eigene Zeichnung, CC-BY-4.0.

## Sources

<!-- FILL IN: sources linked or relied on (Lehrplan, second explanations, videos, articles), how verified, what
is left out; the creator's material stays local, never committed. -->

## Adding a chapter or round

<!-- FILL IN: the steps for a new chapter (explainer) or round (quiz), in order, with the files: competencies,
content, exercises from the patterns, entry topics, check, commit. -->

## Rules learned from mistakes

<!-- FILL IN: one line per rule with the mistake it came from. "None yet." until the first. -->
