# Reproduktion

Python 3.13 und python-flint 0.9.0. Alle Befehle laufen nach dem Entpacken im Verzeichnis dieser Datei. Die Skripte rechnen lokal. Wer die mitgelieferten Ergebnisse unverändert aufbewahren möchte, führt die Wiederholung in einer Arbeitskopie aus.

Die Datei EINGABEN.json enthält die Git-Bindungen. Der erste Lauf steht im Hauptverzeichnis, die neue Version im Unterverzeichnis v2. Beide Unterlagen VERSUCH.json wurden jeweils vor der Erzeugung der betreffenden Matrizen geschrieben. Ihre SHA-256-Werte sind in den Prüfskripten festgelegt. Die Anpassungen der zweiten Integrationsrechnung betreffen die festgelegte Gradgrenze und Arbeitsgenauigkeit. Gemeinsame Quellenangaben und die mathematische Herleitung stehen in BEWEIS.md.

## Ersten Lauf nachrechnen

    python integrieren.py
    python pruefen.py
    python gramkontrolle.py .
    python nenner.py

Der Vergleich des ersten Laufs verwendet 1,15 als hohen Nenner. NENNER.json protokolliert eine anschließend berechnete Sensitivitätsdiagnose mit hypothetischen höheren Nennern auf denselben Rohdaten. Die dort für solche Nenner gespeicherten rechnerischen Konsequenzen haben erst dann physische Bedeutung, wenn der jeweilige Nenner auch auf dem gesamten hohen Raum bewiesen ist.

## Zweiten Lauf nachrechnen

    python v2/integrieren.py
    python v2/pruefen.py
    python gramkontrolle.py v2
    python zweite_matrixpruefung.py
    python folgeschnittstelle.py

zweite_matrixpruefung.py prüft die in BEFUND.md gerundeten physischen Böden auf einem separaten Weg. Es schließt jeden Eintrag der hinreichenden Matrix direkt aus den rationalen Rohendpunkten ein, bezahlt die Zeilensummen der Rundungsfehler und testet die verbleibende rationale Matrix mit Intervall-Elimination in umgekehrter Gradreihenfolge. folgeschnittstelle.py prüft die Verwendung der gemeinsamen physischen Majorante je Parität mit und ohne Approximationsfehler.

Für einen Nachvollzug der Matrixentscheidung aus den mitgelieferten Rohintervallen kann man jeweils direkt mit pruefen.py beginnen. Das Skript berechnet den hohen Boden und die Modellfehler erneut. Eine vollständige Neuintegration beginnt mit integrieren.py. Das jeweilige INTEGRATION.log dokumentiert den ursprünglich ausgeführten Gang durch alle Zellen und Kanäle. Der SHA-256-Wert des jeweiligen Roharchivs steht in ERGEBNIS.json. Die mathematischen Intervallfelder sind für einen Vergleich über Betriebssysteme hinweg maßgeblich. Als Metadatum speichert der Generator auch den lokalen Skriptdateihash.

Die sechs Formstichproben je Lauf sind Bestandteil von pruefen.py. Die sechs weiteren Gramstichproben je Lauf haben einen eigenen Rechenweg in gramkontrolle.py. Die Methode verwendet die alte universelle Rohform unter den verzeichneten Voraussetzungen. Eine unabhängige fachliche Prüfung der analytischen Grundlagen bleibt offen.
