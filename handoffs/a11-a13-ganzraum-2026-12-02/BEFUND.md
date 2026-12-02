# Objekt X · A₁₁ → A₁₃

**2. Dezember 2026. Der prospektive Ganzraumtest ist in beiden Paritäten projektintern bedingt bestanden.** Die neue Regel liefert einen positiven Vergleich auf der ganzen Schale einschließlich aller Kreuzterme und eine physische Inversmajorante für \(A_{13}\). Die Form- und Domänenidentifikationen sowie der alte physische Boden sind die in EINGABEN.json ausgewiesenen Projektvoraussetzungen.

| Gerichteter Befund | Gerade | Ungerade |
|---|---:|---:|
| Freie niedrige Richtungen | 223 | 223 |
| Gemeinsamer Nenner für sämtliche übrigen Grade | 1,30 | 1,30 |
| Physischer Boden für \(q_{13}-10^{-80}\|\cdot\|^2\), strikt größer als | \(1{,}07820\cdot10^{-54}\) | \(1{,}98925\cdot10^{-51}\) |
| Sichere skalare Majorante für \(A_{13,p}^{-1}\) | \(9{,}275\cdot10^{53}I_{\rm phys}\) | \(5{,}028\cdot10^{50}I_{\rm phys}\) |

Die Regel verwendet \(P=0\) und \(U=(A_{11}-10^{-80}I)^{-1}\). Für die vollständige physische Quelle \(C_pz\) und die direkte Schalenform \(d_p[z]\) gilt auf der ganzen Schalenformdomäne
\[
 d_p[z]-\langle C_pz,U C_pz\rangle\ \ge\ (g_p+10^{-80})W_p[z].
\]
\(g_p\) ist der exakte positive rationale Boden aus v2/ERGEBNIS.json. Die zweite Zeile mit Untergrenzen in physischer Norm ist in v2/ZWEITE_MATRIXPRUEFUNG.json unabhängig von der ersten Kongruenzrechnung erneut abgenommen. Eine gemeinsame, einfach gerundete physische Inversausgabe ist \(10^{54}I_{\rm phys}\).

**Wie die Entscheidung zustande kam.** In Version 1 lagen die niedrigen Grade bei 0 bis 383, der preisbereinigte hohe Nenner bei 1,15. In beiden Paritäten hatte die hinreichende Untermatrix am 189. Kandidatenpivot eine gerichtet nachgewiesene negative Richtung. Für dieselben Modellmatrizen genügt gerade ein Nenner von 1,19 und ungerade 1,18. Das war die Diagnose vor Festlegung der zweiten Gradgrenze.

In Version 2 wurden alle Formmatrizen und vollständigen Kopplungsgrame für die Grade 0 bis 447 neu integriert. Der hohe Nenner von 1,30 folgt analytisch und gerichtet numerisch für das gesamte Komplement. Alle acht Primzahlpotenzkanäle, der reguläre und singuläre Gammaanteil, die physische Momentkorrektur, Modellfehler sowie die Verschiebung der Form sind enthalten. Die abschließende ganzzahlige Kongruenz hat in beiden Paritäten eine strikt positive Gershgorinreserve. Ein zweiter Prüfer begann mit den rohen Intervallfeldern, bildete eine eigene rationale Untermatrix und eliminierte die Grade in umgekehrter Reihenfolge. Er bestätigte in jeder Parität alle 223 positiven Pivots auch nach Abzug der für die gerundeten physischen Böden erforderlichen Marge.

**Umfang der Gegenrechnung.** Je Version wurden sechs niedrige Formeinträge durch eine Polynomautokorrelation und sechs Einträge des vollständigen hohen Grams einschließlich zweier gemischter Einträge durch eine separat implementierte Integration geprüft. Beide Ganzraumentscheidungen und beide Datensätze wurden in dieser Sitzung für A₁₃ erzeugt. Die älteren A₁₁-Integrationen wurden als Vorarbeit übernommen. Diese Kontrollen stammen aus derselben Autorenrechnung. Die unabhängige fachliche Gesamtprüfung und die Registerabnahme stehen aus.

Der Stand betrifft diesen einzelnen Horizontschritt. Die arithmetische Zielrohform wurde über das neue Fenster vollständig ausgewertet. Für einen allgemeinen Fortsetzungssatz fehlen insbesondere eine Garantie für den Erfolg bei jedem weiteren Schritt und die Kontrolle einer unbeschränkten Horizontfolge. Der nächste Wandkontakt aktiviert \(q=13\). Ein anschließendes Fenster bis \(A_{16}\) verlangt eine eigene Festlegung und Abnahme.

**Material zum Prüfen.** BEWEIS.md enthält die Herleitung mit vollständigem Fehlertransport, physischer Inverse und Readout. REPRODUKTION.md führt die ausführbaren Schritte auf. Der Hauptordner enthält den ersten Versuch einschließlich seiner negativen Zeugen. In v2 liegen die neuen Rohintervalle, beide Matrixabnahmen und die zusätzlichen Stichproben. ZERTIFIKAT.json benennt die einzelnen Zertifikatsfelder.
