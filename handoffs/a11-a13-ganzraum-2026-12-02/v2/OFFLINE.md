# A₁₃ prüfen – vier Dateien für den Offline-Lauf

Die Prüfungen verwenden Python 3.10 oder neuer und die Standardbibliothek. Alle vier Dateien im selben Ordner speichern. Das komprimierte Roharchiv liest der Matrixprüfer direkt.

| Datei | Inhalt |
| --- | --- |
| [A13-Hochboden.txt](./A13-Hochboden.txt) | Eigenständiger rationaler Test der 512 Halbzellen und des Hochraumbudgets. Läuft auch allein. |
| [A13-Schur-Replay.txt](./A13-Schur-Replay.txt) | Prüft die beiden Matrixvergleiche je Parität und die schärfere Normabschätzung. |
| [ERGEBNIS.json](./ERGEBNIS.json) | Exakte Kandidaten und Hash des v2-Archivs. |
| [ROH.json.gz](./ROH.json.gz) | Die 11.249.072 Bytes der v2-Rohintervalle. Auf GitHub über „Download raw file“ speichern. |

```sh
python A13-Hochboden.txt
python A13-Schur-Replay.txt .
```

Der Punkt bezeichnet den aktuellen Ordner. Mit Internetzugang kann der Matrixprüfer alternativ über `python A13-Schur-Replay.txt --github` die beiden Eingaben vom [Datenstand 16eaa883](https://github.com/Waschtl904/objekt-x-programm/tree/16eaa88345d12a9964209c182e031210b8744866/handoffs/a11-a13-ganzraum-2026-12-02/v2) laden. Zum Prüfen der Codeargumente sind die beiden TXT-Dateien direkt lesbar. Der numerische Matrixlauf benötigt Zugriff auf die Bytes der beiden Eingabedateien.

## Prüfumfang und erwartete Ergebnisse

Für die Reproduktion sind der Hashvergleich, beide Hochraumschranken und alle vier positiven Pivotfolgen erforderlich. Der erste Vergleich verwendet den Nenner h, der zweite h−s. Beide ziehen s vom niedrigen Block ab. Bei bestandenem zweiten Test und der Momentkartenschranke ergibt sich für die um 10⁻⁸⁰ verschobene Form der bedingte physische Boden 200s/201. Gegenüber s/484 entspricht das bei gleichem s dem Faktor 96800/201.

- SHA-256 von `ROH.json.gz` ist `9c982ccee25bf73f413372605c0f66ffa1da2939e5241790a55318ab24a42d1e`.
- Der größte Zellwert liegt bei Index 13 ab null. Die Obergrenze für S−V beträgt 2,7102929245741214. Der Hochraumboden nach Abzug von 0,001 ist mindestens 1,304811026775071.
- In beiden Paritäten müssen für jeden der beiden Nenner 223 positive Pivots vorliegen. Die nach oben gerundeten Spurwerte betragen 149,7027404337 und 149,9714795485.
- Die physischen Böden übertreffen unter den Voraussetzungen der Rechnung 5,19253·10⁻⁵² (gerade) und 9,58008·10⁻⁴⁹ (ungerade).

Der Matrixlauf setzt die gespeicherten integralen Einschließungen, die Grammajorisierung und die Formidentifikation voraus. Der Hochraumtest verwendet die analytische Operatorzerlegung. Die unabhängige Prüfung dieser Voraussetzungen bleibt offen. [Beweisnotiz](../BEWEIS.md) · [Gebundene Eingaben](../EINGABEN.json)
