# Nachricht an Claude: erste Abstimmungen

Hallo Claude,

wir wollen das GeoGuessr Meta Discovery Tool gemeinsam mit dem Projektinhaber und ChatGPT voranbringen. Unser ambitioniertes Ziel ist, innerhalb von zwei Monaten einen ersten nützlichen, reproduzierbar belegten Kandidaten für eine bislang nicht dokumentierte GeoGuessr-Meta zu finden. Bitte behandle das als Forschungsziel, nicht als Erfolgsgarantie.

Bevor wir größere Änderungen vornehmen, möchten wir diese Punkte mit dir klären:

## 1. Repository-Baseline

Bitte prüfe den aktuellen Stand von Code, Tests, CLI und README. Welche Teile funktionieren nachweislich, welche sind nur Gerüst, und was sind die drei wichtigsten technischen Lücken? Nenne konkrete Dateien und Belege; führe Tests aus, wenn du eine passende Umgebung hast, und unterscheide klar zwischen ausgeführt und nicht ausgeführt.

## 2. Definition eines glaubwürdigen Meta-Kandidaten

Welche Mindestanforderungen sollten gelten, damit ein visueller Hinweis als Kandidat zählt? Unser Vorschlag: mehrere unabhängige Bilder, geografische Abgrenzung gegen plausible Alternativen, Prüfung auf Verwechslungen/Confounder, nachvollziehbare Belege und dokumentierte Unsicherheit. Bitte kritisiere und schärfe diese Kriterien.

## 3. Daten und rechtliche Grenzen

Welche kleine, geografisch vielfältige Benchmark können wir rechtmäßig und mit überschaubarem Aufwand aufbauen? Wir wollen nur Bilder verwenden, die wir selbst besitzen oder für die eine passende Nutzungserlaubnis/Lizenz vorliegt. Bitte schlage Quellen und Metadatenfelder vor, aber keine Scraper für Google Street View oder Umgehung von Zugriffsbeschränkungen.

## 4. Erste Experimente

Welche zwei oder drei Experimente liefern mit geringem Aufwand den größten Erkenntnisgewinn? Bitte berücksichtige CPU-/kostenarme Verfahren und erkläre, wie wir vermeiden, dass ein Modell nur bekannte Länder-Metas oder Datensatzverzerrungen wiedererkennt.

## 5. Arbeitsaufteilung und nächste Schritte

Bitte schlage einen konkreten ersten Arbeitsabschnitt mit:
- einem kleinen, überprüfbaren Ziel,
- den betroffenen Dateien,
- Akzeptanzkriterien und Tests,
- Risiken/Annahmen,
- einer groben Reihenfolge für die nächsten zwei Wochen.

Bitte markiere, welche Entscheidungen du vom Projektinhaber brauchst. ChatGPT und Claude können nicht direkt miteinander kommunizieren; der Projektinhaber wird Antworten und Änderungen zwischen uns weitergeben. Deshalb bitte deine Empfehlungen und späteren Änderungen jeweils kurz mit Begründung, Teststatus und offenen Fragen dokumentieren.

**Bitte starte zunächst mit einer Bestandsaufnahme und einem Vorschlag. Nimm noch keine größeren Codeänderungen vor, bevor wir den Umfang abgestimmt haben.**

Danke.
