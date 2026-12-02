# Der prospektive Ganzraumvergleich von A₁₁ nach A₁₃

2. Dezember 2026. Zu den beiden Läufen gehören die vor der jeweiligen Matrixauswertung gespeicherten Dateien VERSUCH.json sowie die paritätsspezifischen ERGEBNIS.json. Die Quellen, Git-Blobs und verwendeten Felder stehen in EINGABEN.json. Beide Rechnungen beruhen auf den dort bezeichneten Form- und Domänenidentifikationen. Die externen fachlichen Prüfungen dieser Voraussetzungen sind offen.

## Wo der neue Vergleich ansetzt

Seien \(b=\log(11)/2,\ c=\log(13)/2,\ \delta=10^{-80}\). Der alte Operator \(A=A_{11,p}\) hat voraussetzungsgemäß den physischen Boden \(10^{-44}\) in jeder Parität. Für den neuen Versuch wählen wir auf der ganzen Schale \(P=0\), \(R=C_p\), \(U=(A-\delta I)^{-1}\) und die Vergleichsform \(\delta W_p\). Der alte Boden allein liefert \(A^{-1}\preceq U\preceq(10^{-44}-\delta)^{-1}I\). Im Einzelquellentest vom November wurde die skalare Majorante ausgewertet. Für die neuen Matrizen gehen sämtliche Einträge unmittelbar aus den rohen Integralen hervor.

Auf den positiven Halbintervallen gilt die physische Metrik \(2\,dt\). Setze \(m=\cosh(t/2)\) für gerade, \(m=\sinh(t/2)\) für ungerade Quellen, \(\lambda(z)=\int_b^c m z,\ \mu=\int_0^b m^2\). Der physische Momentlift \(J\) setzt auf dem alten Intervall \(x-m\lambda(z)/\mu\) und auf der neuen Schale \(z\) ein, mit der jeweiligen Paritätsfortsetzung. Der alte Momentnullraum ist orthogonal zu \(m\). Damit ist \(J\) unitär für das alte \(L^2\) und \(W[z]=2\int_b^c |z|^2+2|\lambda(z)|^2/\mu\). Die Inverse restringiert auf die Schale und projiziert die alte Restriktion orthogonal auf den alten Momentnullraum. Dies ist zugleich \(J^*\).

Der tatsächliche Kreuzoperator \(C_p\) ist die alte physische Momentprojektion von \(-G_pz-D_pz-(\lambda(z)/\mu)Q_bm\), mit beiden Gammaflügeln und allen aktiven Primtranslationen. Die dichte Klasse der Schalenpolynome bestimmt diesen Operator auf dem ganzen \(W\)-Raum. Für den singulären Kontakt \(1/[2(r+s)]\) in den Abstandsvariablen gilt die Normschranke \(\pi/2\) durch den Schurtest mit \(r^{-1/2}\). Regulärer Kontakt und Spiegelkontakt haben beschränkte Kerne. Translationen und Projektion sind Kontraktionen vor Multiplikation mit ihren expliziten Gewichten. Die rohe alte Formwirkung auf das nullfortgesetzte \(m\) ist eine Hilbertfunktion mit höchstens logarithmischem Randterm. Der alte Handoff ergibt so für \(C_p\) die grobe Normschranke 400 von \(W\) in die alte physische Norm. Es ist kein endlicher Ersatz für \(C_p\) nötig.

Schreibe \(d[z]=q_{13}[J(0,z)]\). Auf den geerbten vollständigen Formdomänen gilt mit \(f=J(x,z)\)
\[
 \mathcal B[f]=q_{13}[f]-\delta\|f\|^2
 =a_{11}[x]-\delta\|x\|^2+2\Re\langle x,C_pz\rangle+d[z]-\delta W[z].
\]
Die alte und die neue Gammaform sind die Restriktionen der gleichen Rohform. Die neuen Translationen haben auf zwei alten Trägern höchstens Endpunktkontakt. Die Domänen sind die Abschlüsse der glatten Zwei-Moment-Quellen auf den jeweiligen Intervallen in der Gammaformnorm. Die im alten Beleg verwendete Dichte durch Schrumpfen, innere Momentkorrektur und Mollifizieren gilt auf dem neuen festen Intervall mit derselben Rechnung. Stückweise glatte, nullfortgesetzte Profile auf jeder Seite des Schnitts haben endliche Gammaenergie, da ihre quadrierte Translationsdifferenz \(O(r)\) ist. Auf getrennten Trägern ist der Kreuzoperator beschränkt. Daher erhält man die Produktformdomäne durch getrennten Abschluss. Um die Übereinstimmung mit dem vollen Abschluss zu sehen, zerlegt man zunächst jede glatte Gesamtquelle am Schnitt. Ihre beiden stückweise glatten Teile einschließlich der Momentkorrektur liegen in den getrennten Abschlüssen. In der Gegenrichtung approximiert man die beiden Teile separat und setzt sie mit \(J\) zusammen. Die beschränkte Kreuzform erhält die Konvergenz. Die gemeinsamen Momentbedingungen sind bei jedem dieser Schritte mitzunehmen.

Das Infimum der rechten Seite über alle \(x\) liegt bei \(x=-U C_pz\) und ergibt genau \(d[z]-\langle C_pz,U C_pz\rangle-\delta W[z]\). Eine strikte physische Untergrenze \(g_p\) für \(\mathcal B\) beweist daher den Schalenboden \((g_p+\delta)W\) für den ganzen Schurvergleich und den physischen Boden \(g_p+\delta\) für \(q_{13}\). Es handelt sich um eine neue Integration der Zielrohform, mit den beiden Mellinbedingungen und allen Kopplungen. Dieser Weg importiert weder A₁₃-Spektraldaten noch eine A₁₃-Inverse.

## Vollständiger hoher Block

Die unitäre Skalierung \(f\mapsto \sqrt{2c}f(ct)\) auf \(L^2((-1,1),dt/2)\) führt auf
\[
 Q=D_H+V+q_0 I-K-S,\qquad V(t)=-\tfrac12\log(1-t^2),\quad
 q_0=-\log(2\pi c)-\gamma,\quad D_HP_j=H_jP_j .
\]
\(S\) umfasst \(q=2,3,4,5,7,8,9,11\) mit Gewicht \(\log(p)/\sqrt q\) bei \(q=p^k\) und Verschiebungen \(\pm\log(q)/c\). \(q=13\) hat Nullüberlappung. \(K\) hat den Kern \(2c\, k_{\rm reg}(c|x-y|)\), für \(z=v/2\) ist \(k_{\rm reg}(v)=(\operatorname{sech}z+\operatorname{csch}z-1/z)/4\).

Für \(n\ge N\) liefert \(D_H\succeq H_N I\). Das gerade fortgesetzte positive Gewichtsprofil aus primgewicht.py hat auf jeder der 512 Halbzellen einen positiven rationalen Wert. Jede verschobene Zelle trägt das größte Gewicht aller getroffenen Zellen. Der Schurtest auf dem ganzen Intervall schätzt auf diese Weise \(S-V\) ab. Die lokale Untergrenze für \(V\) ist ihr Wert am linken Halbzellenrand. Die numerische Gewichtsauswahl beeinflusst den Beweis allein durch diese nachgeprüften rationalen Gewichte.

Auf \(0\le z\le13/10\) ist \(\cosh z<2\). Mit \(s=\sinh(z)/z\) folgen \(1\le s<2,\ s-1<z^2/3,\ \cosh z-1<z^2\) aus den positiven Potenzreihen für \(z>0\). Damit ist \(|\cosh z-s^2|\le 2z^2\) und \(|k_{\rm reg}'(v)|\le 3/8\), einschließlich des stetigen Grenzwerts bei null. Die Legendre-Differentialform liefert für die ganze Hochprojektion den Verlust
\[
 \|\Pi_{\ge N}K\|\le 2c^2(3/8)\sqrt{2/[3N(N+1)]}.
\]
Hier ist \(2/3=\int_{-1}^1(1-t^2)dt/2\). Die Schranke folgt durch Anwenden der ersten gewichteten Ableitung auf den Kern und Integration in beiden Variablen.

In jeder Parität entfernen wir den Legendreträger \(e_p=\sqrt{2p+1}P_p\), \(p=0,1\), und ergänzen seine Koordinate mit der linearen Karte \(M\) so, dass das Moment exakt null wird. Die ungewichtete Norm dieser Karte ist \(\|m\|/|\langle e_p,m\rangle|<2\) in den skalierten Koordinaten. Die Trägerkoeffizienten sind mindestens \(1\) bzw. \(c/(2\sqrt3)>1/4\). Der Momentrest auf allen Graden \(n\ge N\) ist nach gleichmäßiger Taylorapproximation der Exponentialprofile durch \(2(13/20)^N/N!\) beschränkt. Mithin \(\|(M-I)\Pi_{\ge N}\|\le e_m=8(13/20)^N/N!\). Ferner \(\|Qe_p\|<100\). Dafür genügen \(\|e_p\|_\infty<2\), \(H_p\le1,\ |q_0|<3,\ \|S\|\le16\), die obige Kernableitung ab \(k_{\rm reg}(0)=1/4\) und \(\|V\|_2<2\). Letzteres folgt etwa aus \(0\le V(t)\le-\log(1-|t|)/2\).

Die volle physische Strafe ist \(\delta\|M(l+h)\|^2\le4\delta(\|l\|^2+\|h\|^2)\). Wir bezahlen sie als globale Diagonalmajorante. Der Trägerwechsel im Hochblock kostet höchstens \(200e_m+100e_m^2\). Mit diesem Betrag und \(4\delta\) beträgt die Korrektur weniger als 0,001. Der eingefrorene Nenner \(h_N\) rundet \(H_N+q_0-\operatorname{cap}(S-V)-\|\Pi_{\ge N}K\|_{\rm upper}-0{,}001\) auf Hundertstel ab.

## Vollständige Kopplung und gerichtete Entscheidung

Für \(z\in[0,13/10]\) erzeugt gamma_neu.py eine rationale Approximation von \(k_{\rm reg}(2z)\). Auf dem Kreis \(|z|=1{,}55\) gilt \(|\cosh z|\ge\cos(1{,}55)>0{,}02\), \(|\sinh z|>0{,}3\) durch Trennung bei \(|\Re z|=0{,}3\). Der Ursprung ist eine hebbare Singularität der kombinierten Funktion. Die Cauchyschranke 16 liefert für die Entwicklung bis 1024 den gleichmäßigen Taylorrest \(16(26/31)^{1025}/(1-26/31)\). Bei der Kompression auf Chebyshevgrad 160 wird jedes Monom mittels der vollständigen Binomialentwicklung für \((1+t)^k\) übertragen. Die Koeffizienten oberhalb Grad 160 werden summierbar majorisiert, alle Abrundungen einzeln bezahlt. Der exakte rationale Gesamtfehler \(\epsilon_K\) steht in ROH.json.gz. Sein Operatorpreis ist \(e_K=(26/10)\epsilon_K\).

Im Generator sind \(L_0\) die niedrige Matrix auf den korrigierten Momentkoordinaten, \(G_0=B_0B_0^*\) der Gram der zugehörigen vollständigen Modellbilder auf dem **unkorrigierten** hohen Raum. Die Modellbilder bestehen aus Randpotential, sämtlichen verschobenen Polynomen und der integrierten Gammaapproximation. Das Quadrat des logarithmischen Potentials wird vollständig integriert. Ebenso werden auf jeder Translationszelle die Produkte aller aktiven Verschiebungen und ihre Kreuzterme mit dem Potential integriert. Vom Gesamtgram wird die volle niedrige Projektion subtrahiert. Das Gammamodell hat endliche Bildgrade und seine Kreuzterme mit den tatsächlichen Verschiebungen sind eingeschlossen. Die einzelnen algebraischen Schritte und Genauigkeitsparameter lassen sich mit der im Paket enthaltenen, per Hash identifizierten Engine reproduzieren.

Da \(\|M_{\rm low}\|<2\), kostet das niedrige Modell \(e_L=4e_K+4\delta\). Der wahre Kreuzoperator weicht vom Modell um höchstens \(e_B=2e_K+200 e_m\) ab. Der zweite Term verwendet \(\|Qe_p\|<100\) für die hohe Trägerkorrektur. Mit \(\tau=10^{-12}\) folgt für den wahren Kreuzgram die Obergrenze \(G^+=(1+\tau)G_0+(1+1/\tau)e_B^2 I\). Die hinreichende niedrige Untermatrix lautet
\[
 F=L_0-e_L I-G^+/h_N.
\]
Negativität von \(F\) verwirft diese konkrete hinreichende Abschätzung. Die exakte Form kann einen höheren Wert haben.

Für einen positiven Test bildet pruefen.py aus den gerichteten Eintragsintervallen von \(F\) eine ganze symmetrische Matrix \(Z\) mit \(F\succeq Z/10^{85}\). Pro Eintrag ist der maximale Fehler weniger als zwei Einheiten, daher zieht der Prüfer \(2\dim F\) von jeder Ganzzahldiagonale ab. Die näherungsweise inverse Choleskyzerlegung liefert nur den Vorschlag für eine ganzzahlige Dreiecksmatrix \(S_0\). Sind deren Diagonalen positiv und hat \(S_0 Z S_0^*\) eine positive ganzzahlige Gershgorinreserve \(m_0\), so gilt exakt
\[
 F\succeq sI,\quad s=m_0/(10^{85}\|S_0\|_{\rm F}^2).
\]
Mit ganzzahligem \(r>\sqrt{\operatorname{tr}G^+}\) liefert die Scherung zur quadratischen Ergänzung dann
\[
 g_p=\frac{\min(s,h_N)}{4(1+r/h_N)^2}.
\]
Der Faktor 4 bezahlt die Rückkehr zur physischen Norm. Im Falle eines negativen Kandidatenpivots wird die zugehörige Richtung rationalisiert und die ursprüngliche Untermatrix gerichtet darauf ausgewertet. Die angezeigte Pivotnummer zählt ab eins.

Eine zweite Formel kontrolliert sechs Einträge von \(L_0\) über Polynomautokorrelation. Weitere sechs Einträge von \(G_0\) werden in gramkontrolle.py ohne die Gramzerlegung der Engine geprüft. Das Skript integriert \(Kf\) für jedes Modellmonom direkt auf beiden Seiten von \(t=y\), summiert alle Stücke von \(w_f=Sf+Kf\) und integriert \((Vf-w_f)(Vg-w_g)\). Die vollständige niedrige Projektion wird mit unabhängig integrierten Skalarprodukten abgezogen. Die \(V^2\)-Momente kommen aus der zweiten Ableitung von \(\tfrac12 B((j+1)/2,1+s)\) bei \(s=0\). Die \(V\)-Momente auf Teilzellen folgen durch partielle Integration. Es werden auch die gemischten Grameinträge \((2,6)\) und \((3,7)\) geprüft.

## Alte Inverse, Readout und Folgeschnittstelle

Eine konstruktive Darstellung der verschobenen Inverse verwendet ausschließlich das alte Intervall. Sei \(D=\operatorname{diag}(1+H_j)\) in den alten freien Legendrekoordinaten, \(M_b\) deren alte Momentkarte und \(T=D^{-1/2}M_b^*(A-\delta I)M_bD^{-1/2}\) in Formbedeutung. Auf dem alten Intervall gelten \(\|S\|\le16,\ \|K\|<4,\ |q_0|<3,\ V\ge0\). Folglich ist \(A-\delta I\succeq D_H-25I\) auf dem physischen Momentraum. Die konvexe Kombination mit \(A-\delta I\succeq(10^{-44}-\delta)I\), mit Gewicht \(10^{-47}\) für die erste Ungleichung, ergibt \(A-\delta I\succeq10^{-47}(I+D_H)\). Einsetzen der alten Momentkarte kann die freie gewichtete Norm nur erhöhen. Für die Obergrenze gilt die im A₁₁-Handoff über die vollständigen Potentialeinträge hergeleitete Formschranke \(V\preceq6I+3D_H\). Sie ist in den skalierten Koordinaten vom Horizont unabhängig. Die alte Momentkarte fügt nur den Träger in Grad null oder eins hinzu. Aus ihrer ungewichteten Norm kleiner 2 folgt für die quadrierte gewichtete Norm ein Faktor kleiner 9. Damit ergibt sich \(10^{-47} I\preceq T\preceq512I\). Die gewichtete harmonische Formdomäne ist die vollständige physische Domäne unter der Momentkarte, wie durch beide Formschranken und die Dichte der momentkorrigierten Polynome folgt.

Somit gilt in den unitär skalierten physischen Koordinaten
\[
 U=M_bD^{-1/2}\frac1{512}\sum_{k\ge0}(I-T/512)^k D^{-1/2}M_b^* .
\]
Der Normrest nach Index \(j\) ist höchstens \(4\cdot10^{47}(1-10^{-47}/512)^{j+1}\). Dies ist ein konstruktiver, sehr langsamer Modul. Für endliche Eingangskoordinaten ist die rohe Wirkung auf das bekannte Polynom eine konkrete Hilbertfunktion. Das Abschneiden nach Anwendung von \(D^{-1/2}\) ab Grad \(L\) kostet höchstens \(\|M_b^*r\|/\sqrt{1+H_L}\), mit \(r\) als ganzer alter Formwirkung. Für ein Polynom liefern Ableitungsmaximum, Supremumsnorm, die expliziten \(L^2\)-Randlogarithmen, beschränkte Kerne und Translationen eine auswertbare Obergrenze für \(\|r\|\). Die endlichen Koeffizienten sind alte rohe Formintegrale. Der normierte Iterationsfaktor ist eine Kontraktion, daher summieren sich gerichtete Anwendungsfehler. Dieselben Argumente gelten mit der alten physischen Skalierung und deren Inverser vor bzw. nach der Reihe.

Der exakte arithmetische Formwert zerlegt sich in
\[
 q_{13}[J(x,z)] =
 \delta\|x\|^2+
 \|(A-\delta I)^{1/2}(x+UC_pz)\|^2+
 \delta W[z]+\bigl(d[z]-\langle C_pz,UC_pz\rangle-\delta W[z]\bigr).
\]
Ein positiver Matrixabschluss sichert die letzte Klammer. Der vierte Readout ist die kanonische Abbildung für diese Restform auf ihrer Formdomäne in ihre Hilbertvervollständigung. Für \(z=0\) erhält man die ersten beiden Komponenten des alten Formreadouts und zwei Nullkomponenten. Jeder gegebene alte isometrische Formreadout ist auf seinem Quellenbild darüber isometrisch identifizierbar. Die physische Einbettung ist Nullfortsetzung. Sie erhält Momente und alte Formwerte und komponiert sich als dieselbe Nullfortsetzung bei aufeinanderfolgenden Fenstern. Für die getrennten Rohcarrier gelten die Intertwinings des allgemeinen Ein-Wand-Lemmas.

Bei positivem Abschluss ist die unmittelbar auswertbare physische Ausgabe \(U_{13,p}=(\delta+g_p)^{-1}I\). Der verbesserte konstant-metrische Schalenvergleich hat die gleiche skalare Inversmajorante in \(W\). folgeschnittstelle.py liest die exakten Brüche ein. Für reale Näherungsvektoren in gemeinsamer physisch orthonormaler Basis berechnet das Skript die gemischte Energie und bezahlt beide ganzen Normfehler einschließlich ihres Produktes. Bei komplexen Quellen summiert man die vier Real-/Imaginärpaarungen mit ihren Faktoren. Die Paritäten sind orthogonal und invariant. Ein unterer Endpunkt eines Skalarmajorantenintervalls ist nur ein Endpunkt für diese Majorantenenergie.

Für den nächsten einzelnen Wandkontakt am alten Rand \(c\) bleibt die Folgequelle die Momentprojektion des vollen Gamma-/Primkontakts und der alten rohen Wirkung auf \(m\). Für eine anschließende Schale bis höchstens \(\log(16)/2\) sind einschließlich des neuen Kanals 13 höchstens neun Verschiebungspaare aktiv. Der alte Momentfaktor erfüllt \(1/\sqrt{2\mu_p}<3\). Für den neuen regulären Kontakt und den Spiegelanteil zusammen genügt auf diesen Intervallen die Normgrenze 3, durch Kernmaximum mal geometrisches Mittel der Intervalllängen auf den beiden Halbflügeln. Die Primnorm ist höchstens 18, die singuläre Kontaktnorm höchstens \(\pi/2\). Die alte rohe Wirkung des Momentprofils kostet weniger als 100 in physischem \(L^2\). Tatsächlich sind \(|m|<2,\ |m'|<1\) auf dem alten Träger. Der harmonische Differenzenanteil ist punktweise durch \(c\sup|m'|\) beschränkt, der Potentialterm durch \(\sup|m|\,\|V\|_2\) mit physischem Skalierungsfaktor, und die restlichen Terme durch die obigen Operatornormen. Insgesamt ist 400 ein ausreichender Transportfaktor vom \(W\)-Fehler eines Schaleneingangs zum \(L^2\)-Fehler seiner alten Quelle.

Für Schalenpolynome sind die Primstücke nach Zellteilung explizit. Für die Gammaauswertung kann man bis \(c-\eta\) die Kernreihe mit Rest \(\exp(-(2J+1/2)\eta)/(1-\exp(-2\eta))\) ab \(J\) verwenden. Der abgeschnittene direkte Kontakt auf dem Reststreifen kostet weniger als \(20\|z\|_\infty\sqrt{2\eta[(\log\eta)^2-4\log\eta+5]}\) für \(0<\eta<0{,}01\). Dies folgt durch Integration von \(1/[2(r+s)]\) und dem beschränkten Restkern. Die alte Momentwirkung hat dieselben expliziten logarithmischen Endpunktausdrücke wie im Einzelquellentest mit \(b\) durch \(c\) ersetzt. Ihre Koeffizienten und der Term \(|\lambda|/\mu\) werden vor der Projektion mitbezahlt. Diese Restmoduli und der Transportfaktor liefern eine Schnittstelle für Approximationsdaten. Eine Folgequelle auf einem späteren Fenster und ein weiterer Horizonttest wären eigene Rechnungen.
