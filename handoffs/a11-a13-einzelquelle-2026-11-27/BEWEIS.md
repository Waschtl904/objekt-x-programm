# A11 → A13 · Die affine physische Einzelquelle

27. November 2026. **Einzelquelle in beiden Paritäten geprüft**, unter den übernommenen Form- und Quellenidentifikationen. Getestet wurde der im Gespräch festgelegte Vektor \(z(x)=1+(x-b)/h\) mit der Toleranz \(2^{-40}\). \(b=\log(11)/2,\ c=\log(13)/2,\ h=c-b\). Der alte Operator für die Energieausgabe ist die feste Majorante \(U_{11}=10^{44}I_{\rm phys}\). Der Versuch bestimmt die physische Hilbertquelle des Momentlifts. Eine Antwortregel und ein Residualbudget für den ganzen neuen Raum sind offen.

Die exakten Eingangsrevisionen, Blobs und verwendeten Felder stehen in EINGABEN.json. Aus der q11-Notiz stammen Aktivierung und Gewichte. Die alte Terminalreserve aus deren §5 und ihre Folgerungen sind von den Eingängen ausgeschlossen. Die Berechnung nutzt ausschließlich die angegebenen Formeln und die daraus neu erzeugten Zahlen. Für eine Kontrolle ist die originale schnittstelle.py als original_schnittstelle.py beigefügt.

| Parität | Quadrierte physische Testnorm, gerundet | Gesamter Fehler der Quelle, obere Grenze | Energie der Majorante, geteilt durch \(10^{44}\), nach außen gerundet |
|---|---:|---:|---:|
| Gerade | 0.423217114383175 | \(3.354\,10^{-15}\) | [1.00481658982056, 1.00481658982059] |
| Ungerade | 0.479431146757480 | \(3.354\,10^{-15}\) | [0.80317366862047, 0.80317366862049] |

Für beide gespeicherten Näherungen ist der Betrag des physischen Moments unter \(1.3\,10^{-44}\). Die zulässigen Schwellen \(\sqrt{2\mu_p}\varepsilon_p\) liegen über \(5.51\,10^{-15}\) beziehungsweise \(1.86\,10^{-15}\).

## 1. Räume und Vorzeichen

Die normerhaltende Halbflügeldarstellung der geraden und ungeraden physisch auf die volle Gerade fortgesetzten Funktionen hat Maß \(2\,dt\). Setze \(\sigma=(-1)^p,\ m_0(t)=\cosh(t/2),\ m_1(t)=\sinh(t/2)\). Es gelten
\[
 \mu_p=(\sinh b+\sigma b)/2,\quad \lambda_p=\int_b^c m_p(x)z(x)\,dx,\quad
 W_p[z]=14h/3+2\lambda_p^2/\mu_p .
\]
Die erste Größe ist \(\int_0^b m_p^2 dt\). Für \(\lambda_p\) integriert der Prüfer die beiden Exponentialfunktionen mit der affinen Amplitude über ihre Stammfunktionen. \(W_p\) ist die quadrierte physische Testnorm. Die physische Quelle lautet \(g_p=\Pi_p F_p\), wobei
\[
 F_p=-G_pz-D_pz-(\lambda_p/\mu_p)Q_bm_p,\qquad
 \Pi_p f=f-m_p\,\langle m_p,f\rangle_{2dt}/(2\mu_p).
\]
Die rohe Wirkung \(Q_bm_p\) verwendet das bei \(\pm b\) nullfortgesetzte alte Momentprofil. Die rohe gemischte Form auf disjunkten Trägern ist \(-(G+D)\); Diagonalen liefern keine Mischwirkung. Auf der vollen Geraden hat ein Primkanal die Wirkung \(-w_q\{f(t-\log q)+f(t+\log q)\}\), \(w_{r^k}=\log(r)/\sqrt{r^k}\). Für den alten Primanteil wird bei \(|t\pm\log q|<b\) das echte alte Profil \(m_p(t\pm\log q)\) eingesetzt. Für den neuen Kontakt wird bei \(b<|t\pm\log q|<c\) das paritätserweiterte Schalenpolynom eingesetzt. Es werden sämtliche Kanäle \(2,3,4,5,7,8,9,11\) geprüft. Auf zwei alten Trägern hat 11 nur Endpunktkontakt. Sein neuer Beitrag lautet
\[
 -\sigma w_{11}\mathbf1_{2b-c<t<b}\,[1+(b-t)/h].
\]
Alle geschnittenen Zellen werden an den wirklichen, durch Logarithmen definierten Grenzen geteilt. Werte direkt an den endlich vielen Sprüngen sind für die Hilbertnorm unerheblich.

## 2. Geschlossene Gammawirkung auf dem alten Momentprofil

Für \(f_s(t)=\exp(st/2)\), \(s=+1,-1\), berechnet man die rohe Wirkung zuerst ohne Prime. Im alten Referenzmodell steht \(Q=D_H+V+q_0-K-S\) mit \(V(t)=-\frac12\log(1-(t/b)^2)\), \(q_0=-\log(2\pi b)-\gamma\). In physischen Koordinaten ist \(K\) die Faltung über das alte Intervall mit \(k_{\rm reg}(v)=k(v)-1/(2v)\), \(k(v)=e^{v/2}/(2\sinh v)\), gegen \(dt\) auf der vollen Geraden. Der harmonische Teil ist \(\frac12\int_{-b}^b(f(t)-f(y))/|t-y|\,dy\). Zur Identifikation mit der Legendre-Diagonale kann man auf Monomen bei \(t\) teilen. Das Ergebnis hat in Grad \(n\) führenden Koeffizienten \(H_n\), weil jeder der \(n\) Differenzenquotiententerme \(1/j\) beiträgt. Die symmetrische Form und die Invarianz der Polynome bis Grad \(n\) diagonalisieren sie auf den Legendrepolynomen. Für die glatten Exponentialprofile genügt anschließend gleichmäßige Taylorapproximation von Funktion und erster Ableitung.

Setze \(L=b+t,\ R=b-t\). Auf den beiden Teilintervallen verschmelzen \(D_H\) und \(-K\) nach Division durch \(f_s(t)\) zu Integralen von \(1/(2v)-k(v)e^{\pm v/2}\). Die beiden Stammfunktionen mit Anfangswert null sind
\[
 J_-(v)=\tfrac12\log [v/(2\tanh(v/2))],\qquad
 J_+(v)=\tfrac12\log[v/\sinh v]-v/2 .
\]
Hier gehört der Index zum Vorzeichen im Exponential. Mit \(d=-\log(2\pi)-\gamma\) erhält man für die gamma- und diagonalbedingten rohen Hilbertvertreter
\[
 A_+(t)=e^{t/2}\{d-\tfrac12[\log(2\tanh(L/2))+\log(\sinh R)+R]\},
\]
\[
 A_-(t)=e^{-t/2}\{d-\tfrac12[\log(\sinh L)+L+\log(2\tanh(R/2))]\}.
\]
Somit ist \(Q_bm_p=(A_++\sigma A_-)/2-S m_p\). Die beiden Endpunktlogarithmen sind quadratintegrierbar. Die Formwirkung wird erst nach Zusammenfügung mit dem neuen Kontakt auf den Momentnullraum projiziert.

## 3. Gammaschalenkontakt und Randlogarithmus der ganzen Quelle

Schreibe \(I(s)=\int_b^c k(x-s)z(x)\,dx\). Der physische Kontakt ist \(G_pz(t)=I(t)+\sigma I(-t)\). Für den singulären Teil gilt exakt
\[
 I_{\rm sing}(s)=\tfrac12[z(s)(\log(c-s)-\log(b-s))+1].
\]
Für den regulären Teil werden die Stammfunktionen von \(k_{\rm reg}(v)\) und \(v k_{\rm reg}(v)\) verwendet, da \(z(x)=z(s)+(x-s)/h\). Man hat \(0\le (x\pm t)/2<1.25\). Im Argument \(\xi=v/2\) gilt
\[
 k_{\rm reg}(v)=\big[\operatorname{sech}\xi+\operatorname{csch}\xi-1/\xi\big]/4 .
\]
Die Taylorentwicklung bis Grad 320 wird über die reziproken Reihen von \(\cosh\xi\) und \(\sinh(\xi)/\xi\) rational berechnet. Auf \(|\xi|=1.55\) gilt \(|\cosh\xi|\ge\cos(1.55)>0.02\). Weiter ist \(|\sinh\xi|>0.3\): für \(|\Re\xi|\ge0.3\) folgt dies aus \(\sinh(0.3)>0.3\), sonst aus \(1.5<|\Im\xi|\le1.55<\pi/2\). Der reguläre Kern ist somit auf dem Kreis und in seinem Inneren durch 16 beschränkt. Der uniforme Rest auf dem reellen Intervall ist höchstens \(e_k=16(25/31)^{321}/(1-25/31)\). Beide Flügel kosten an den Stützstellen zusammen höchstens \(4he_k\).

Für \(v=b-t\downarrow0\) trägt \(-G_p z\) den Term \(+\log v/2\) und \(Q_bm_p\) den Term \(-m_p(b)\log v/2\). Alle Primterme und das abzuziehende Vielfache von \(m_p\) sind beschränkt. **Die vollständige projizierte Quelle** erfüllt daher
\[
 g_p(b-v)=\tfrac12\big(1+(\lambda_p/\mu_p)m_p(b)\big)\log v+O(1).
\]

## 4. Darstellung und ganzer Hilbertnormrest

Die rechte alte Halbseite wird zuerst bei \(kb/32\), \(k=0,\ldots,31\), dann bei \(b-b\,2^{-j}\), \(j=6,\ldots,144\), bei \(b\) und an sämtlichen inneren Primschnitten geteilt. Die letzte Zelle hat Länge \(d_*=b\,2^{-144}\). Für eine Zelle \((l,r)\) seien \(u=(t-t_0)/w,\ t_0=(r+l)/2,\ w=(r-l)/2\). Die physisch orthonormale Basis ist
\[
 \mathbf1_{(l,r)}\sqrt{(2j+1)/(2(r-l))}\,P_j(u),\quad j\ge0 ,
\]
mit der jeweils bezeichneten Paritätsfortsetzung. Die Zahlen in KOORDINATEN.json.gz sind ganze Zähler zum gemeinsamen Nenner \(10^{45}\), geordnet nach aufsteigender Zelle und dann Grad. Je 14 985 Koordinaten stellen die realen Näherungsvektoren in 185 Zellen mit Graden 0 bis 80 dar. Sämtliche weiteren Koordinaten, auch diejenigen der letzten Randzelle, sind null. Die Definitionslabels der Zellgrenzen bezeichnen exakte reelle Zahlen.

**Analytische Restrechnung auf jeder inneren Zelle.** Man setzt die auf dem Zelleninneren gewählten Primzweige analytisch fort. Auf \(|t-t_0|\le2w\) gilt \(2w<0.04\) und \(\Re(b-t)>2^{-146}\), gerichtet je Zelle geprüft. Für beide Argumente \(s=\pm t\) haben \(b-s,c-s\) positiven Realteil, Betrag kleiner 3 und Realteil größer als \(2^{-146}\). Die einzelnen komplexen Logarithmen haben Betrag kleiner als 110. Ebenso gilt dies für \(\log(\sinh(b\pm t))\) und \(\log(2\tanh((b\pm t)/2))\): Der Imaginärteil der Argumente vor sinh ist kleiner als 0.04, ihr Realteil ist positiv. Der Betrag von sinh ist mindestens der Realteil seines Arguments; im Quotienten für tanh ist der cosh-Betrag kleiner als 3 und größer als 0.99. Die Zweige der Logarithmen sind durch positive reelle Werte festgelegt. Es gilt \(|z(\pm t)|<33\). Die regulären Kontaktintegrale sind durch \(4h\cdot16\) beschränkt, da ihre komplexen Halbargumente im Kreis \(|\xi|<1.55\) bleiben. Beide alten Exponentialvorfaktoren sind kleiner als 2, jeder alte verschobene Momentwert kleiner als 7, jedes polynomial fortgesetzte verschobene Schalenprofil kleiner als 65. Es gibt höchstens 16 verschobene Auswertungen je Teilsumme mit \(w_q<1\), und \(|\lambda_p/\mu_p|<10\). Einsetzen in die Formeln der §§1–3 liefert die verwendete großzügige Kreisschranke \(|F_p|<10^5\).

Das Taylorpolynom vom Grad 80 um \(t_0\) hat auf der Zelle somit einen Supremumsrest höchstens \(10^5\,2^{-80}\). Implementiert ist die Interpolation an den 81 Nullstellen von \(T_{81}\). Aus der diskreten Kosinustransformation folgt direkt ihre Supremumsoperatornorm \(\le 1+2(81-1)=161\). Sie reproduziert jedes Polynom vom Grad 80. Für die ganze abgedeckte Halbseite fallen daher höchstens
\[
 \sqrt{2b}\left[162\cdot10^5\,2^{-80}+161\cdot4h e_k\right]
\]
an. Die Chebyshevkoeffizienten werden über die exakte Dreitermrekursion in Legendrekoeffizienten umgerechnet. Alle Berechnungen einschließlich Stützstellen, Sprunggrenzen, Logarithmen, Transformation und Normierung erfolgen mit Arb-Kugeln. Jeder gespeicherte Koeffizient ist vom entsprechenden Kugelwert um weniger als \(10^{-45}\) verschieden, vom Programm einzeln geprüft.

**Letzte Randzelle.** Für \(0<v<d_*\) gilt aus §§1–3 \(|F_p(b-v)|\le10^5(1+|\log v|)\). Im obigen Größenvergleich dürfen die beiden kleinen Argumente \(\sinh v\) und \(2\tanh(v/2)\) jeweils durch \(v\) mal einen Faktor in \((1/2,2)\) eingeschlossen werden; der übrige große Abstand \(2b-v\) und der Schalenabstand \(h+v\) sind von null getrennt. Der explizite Logarithmus von \(b-t\) im Kontakt ist \(\log v\). Damit kostet die Auslassung der **gesamten** Zelle höchstens
\[
 10^5\sqrt{2d_*[(\log d_*)^2-4\log d_*+5]} .
\]
Für das exakt vorgegebene affine Profil gibt es keinen zusätzlichen Eingangsapproximationsfehler. Die Primterme sind auf allen benutzten Zellen exakt affine oder analytische Stücke in derselben Interpolation. Die Endpunkte werden als die mathematischen Schnittpunkte definiert und mit Kugeln ausgewertet; damit entsteht kein Fehlstreifen durch das Versetzen einer numerischen Sprungstelle.

**Momentprojektion.** \(\widehat F\) bezeichnet die so erhaltene erste endliche, rational gerundete Näherung. Die ganze Fehlergrenze umfasst auch den ersten Rundungsbeitrag \(\sqrt{14985}\,10^{-45}\). Die Projektion \(\Pi_p\) ist kontraktiv. Der Koeffizient \(\alpha=\langle m_p,\widehat F\rangle/(2\mu_p)\) wird mit den wirklichen Momentkoeffizienten integriert. Für \(k=w/2\) gilt
\[
 \tfrac12\int_{-1}^1 e^{ku}P_j(u)\,du=
 \frac{k^j}{(2j+1)!!}\sum_{r\ge0}
 \frac{(k^2/2)^r}{r!\prod_{\ell=1}^{r}(2j+2\ell+1)} .
\]
Die Formel folgt durch integrierte Rodriguesformel. Für \(m_p\) wird mit dem entsprechenden sinh-/cosh-Faktor am Mittelpunkt und \(\sqrt{4w(2j+1)}\) multipliziert. Nach \(r=14\) ist der Reihenrest höchstens das Doppelte des ersten ausgelassenen Terms. Innerhalb der gewählten Basis werden die Koeffizienten von \(\widehat F-\alpha m_p\) erneut rational gerundet. Außerhalb der Basis ist nur \(-\alpha m_p\) zusätzlich zu bezahlen: Der Tail von \(m_p\) hat Norm höchstens \(\sqrt{2b}\,3(0.02)^{81}/81!+2\sqrt{2d_*}\). Dies folgt aus seiner lokalen Taylorapproximation bis Grad 80 und \(|m_p|<2\) auf der letzten Zelle. Zusammen mit dem zweiten Rundungsbeitrag liefert dies die ausgewiesene gerichtete **physische** Normgrenze. Die gespeicherte Näherung darf eine winzige Momentabweichung haben; die exakte Quelle hat Moment null.

## 5. Auswertung und Nachrechnung

ERGEBNIS.json enthält je Parität die Normintervalle, jeden Fehlerbeitrag, den quantitativen Momenttest und die vollständigen ganzzahligen Energieendpunkte. Die gedruckten Modellkoeffizienten der Momentprojektion gehören zur ersten rationalen Näherung. Für \(n^-\le\|\widetilde g_p\|\le n^+\) und den gesamten Fehler \(\varepsilon_p\) wurde \(10^{44}[\max(0,n^- -\varepsilon_p)^2,(n^++\varepsilon_p)^2]\) nach außen gerundet. Beide Endpunkte betreffen die **Skalarmajorante**. Die untere Schranke für diese Energie geht nicht auf die tatsächliche Inversenergie über.

Die Gegenrechnung wertet den alten harmonischen Differenzenteil auf den beiden Exponentialprofilen per Potenzreihe aus und integriert den regulären Kern separat vor Addition von \(V+q_0\). Sie prüft den neuen Kontakt an drei inneren Punkten über die ungespaltene Exponentialreihe von \(k\) mit explizitem Rest. An den gespeicherten Koordinaten werden Norm und Energie nochmals mit Brüchen geprüft, die ganze Momentabweichung wird neu integriert, und die veröffentlichte Schnittstelle wird auf die rationalen Vektoren angewandt. Das sind zusätzliche algorithmische Kontrollen innerhalb derselben Autorenrechnung. Eine externe Begutachtung der Projektverträge ist offen.

Zum Reproduzieren im entpackten Ordner, mit Python 3.13 und python-flint 0.9.0:

    python quellenlauf.py neuer_lauf
    python gegenprobe.py neuer_lauf
    python quellenlauf.py wiederholung --bits 640

Der 448- und der 640-Bit-Lauf lieferten denselben Hash der unkomprimierten Koordinatendatei und dieselben ausgegebenen Paritätsendpunkte. Der Prüfer benötigt keinerlei Netzwerkverbindung.
