# 📖 GLOSAR TEHNIC COMPLET: NUMPY & PANDAS (ENTERPRISE STANDARD)

Acest document reprezintă un punct de referință rapid pentru vocabularul tehnic, arhitectural și computațional utilizat în cadrul proiectului.

---

## 🧱 1. Concepte Core NumPy & Managementul Memoriei

*   **array** -> Structura centrală din NumPy (`ndarray`). O colecție ordonată, strict omogenă, alocată contiguu (secvențial) în RAM pentru a elimina pointerii rispisiți și a maximiza performanța.
*   **shape** -> Atribut citit în timp constant \(\mathcal{O}(1)\) care returnează un tuplu cu dimensiunile geometrice ale tabloului pe fiecare axă.
*   **ndim** -> Atribut care indică numărul total de axe (dimensiuni): `1` pentru vectori, `2` pentru matrice, `3+` pentru tensori.
*   **dtype** -> Descriptorul global al tipului de date primitiv (ex: `int16`, `float64`). Garantează omogenitatea elementelor.
*   **size** -> Numărul total de elemente din interiorul tabloului (produsul axelor din `shape`).
*   **itemsize** -> Dimensiunea brută exprimată în octeți (bytes) a unui singur element din array, determinată direct de `dtype`.
*   **nbytes** -> Memoria RAM totală consumată exclusiv de datele brute ale array-ului (`size * itemsize`).
*   **Strides** -> Tuplu intern în C care indică numărul exact de bytes peste care CPU-ul trebuie să sară pentru a avansa la următorul element de pe o anumită axă în RAM.
*   **Upcasting** -> Conversia implicită executată automat de NumPy către cel mai flexibil tip de date (ex: de la `int` la `float64`) când se amestecă tipuri la inițializare, prevenind pierderile de precizie.
*   **Integer Overflow** -> Fenomen distructiv în care depășirea limitei binare a unui tip de date fix (ex: `int16`) determină „rostogolirea” biților, transformând numerele mari în valori negative.

---

## ⚙️ 2. Metode de Generare, Slicing și Reorganizare

*   **np.zeros / np.ones** -> Funcții de fabrică optimizate în C care pre-alocă rapid blocuri de memorie umplute integral cu `0.0` sau `1.0`.
*   **np.full** -> Inițializează direct un array de o formă dată, umplut complet cu o valoare scalară customizată.
*   **np.eye** -> Generează o matrice identitate pătratică, având valoarea `1.0` pe diagonala principală și `0.0` în rest.
*   **np.arange** -> Alternativă vectorizată a funcției `range()`. Generează secvențe numerice pe baza unui pas fix, dar prezintă riscuri de *precision drift* la valori float.
*   **np.linspace** -> Generează un număr fix de valori distribuite perfect uniform într-un interval închis. Este standardul de producție pentru pași fracționari.
*   **slicing** -> Extragerea unei subsecțiuni dintr-un array utilizând coordonate delimitate prin virgulă (`[rânduri, coloane]`). Returnează un **View**, nu o copie.
*   **View** -> O fereastră virtuală (antet de metadate) care indică spre memoria array-ului original. Are complexitate \(\mathcal{O}(1)\) și economisește RAM-ul.
*   **Copy** -> Alocare complet nouă și independentă în RAM, forțată prin `.copy()`. Protejează tabloul sursă de mutații accidentale.
*   **.base** -> Atribut utilizat pentru verificare: returnează `None` dacă array-ul deține datele (copie) sau adresa obiectului mamă dacă este un View.
*   **.reshape** -> Schimbă forma geometrică a axelor fără a altera sau rearanja datele brute din RAM.
*   **.flatten** -> Colapsează o matrice într-un vector 1D, returnând **întotdeauna o copie** lentă în \(\mathcal{O}(N)\).
*   **.ravel** -> Efectuează aceeași liniarizare în 1D, dar returnează un **View** extrem de rapid în \(\mathcal{O}(1)\) ori de câte ori datele sunt contigue.
*   **np.vstack** -> Stivuiește sau unește array-uri pe axa verticală, promovând automat vectorii 1D la structuri 2D.
*   **np.hsplit** -> Divide o matrice pe axa orizontală în mod egal sau în puncte de index stabilite.

---

## 🧠 3. Vectorizare Hardware & Algebră Liniară (AI)

*   **vectorizare** -> Tehnica de delegare a calculelor matematice către cod nativ compilat în C, eliminând ineficiența buclelor `for` din Python.
*   **SIMD (Single Instruction, Multiple Data)** -> Capabilitate hardware a procesoarelor moderne de a aplica o singură instrucțiune matematică pe un vector întreg de date, dintr-un singur ciclu de ceas.
*   **Cache Lines** -> Blocuri continue de memorie (uzual 64 bytes) încărcate de CPU direct în cache-ul ultra-rapid (L1/L2/L3), optimizate prin stocarea contiguă din NumPy (*Cache Hits*).
*   **np.nditer** -> Iterator de înaltă performanță scris în C pentru parcurgerea matricelor multidimensionale, permițând modificări in-place prin sintaxa `x[...]`.
*   **np.dot / @** -> Operatori dedicați pentru calcularea produsului matricial standard (linie înmulțită cu coloană), distinct de înmulțirea element-cu-element (*Hadamard Product* `*`).
*   **np.linalg.solve** -> Algoritm analitic bazat pe descompunere LU (prin BLAS/LAPACK) pentru rezolvarea rapidă a sistemelor de ecuații liniare de forma \(Ax = b\).
*   **ReLU (Rectified Linear Unit)** -> Funcție de activare non-liniară utilizată în AI, implementată complet vectorizat în NumPy prin `np.maximum(0, z)`.
*   **np.where** -> Expresie condiționată complet vectorizată în C, echivalentul ultra-rapid al structurilor `if-else`.
*   **np.select** -> Extensia vectorizată a lui `np.where`, utilizată pentru a gestiona curat structuri complexe cu ramificații multiple de tip `if-elif-else`.

---

## 📊 4. Structuri Tabulare & Data Wrangling (Pandas)

*   **Series** -> Structură unidimensională etichetată din Pandas, acționând ca un vector NumPy dotat cu un index explicit de etichete.
*   **DataFrame** -> Tabel bidimensional etichetat cu coloane eterogene (ce pot deține tipuri de date diferite), structura centrală din Pandas.
*   **.loc** -> Indexator strict bazat pe **etichete (nume)**; capătul intervalului de slicing este **inclusiv**.
*   **.iloc** -> Indexator strict bazat pe **poziții numerice întregi** (de la 0 la N-1); capătul intervalului este **exclusiv**.
*   **SettingWithCopyWarning** -> Avertisment critic generat de indexările înlănțuite (ex: `df[][]`), prevenit prin utilizarea corectă a indexatorului `.loc`.
*   **Int64 (cu "I" mare)** -> Tip de date extensibil (*Extension Array*) din Pandas care permite stocarea de întregi și stări nule (`pd.NA`) simultan, fără upcasting la float.
*   **.astype('category')** -> Optimizare enterprise care convertește string-urile repetitive în indici numerici mici mapați pe un dicționar intern, reducând consumul RAM cu până la 90%.

---

## ⏳ 5. Agregări, Joncțiuni Enterprise & Pipeline-uri

*   **Split-Apply-Combine** -> Paradigma din spatele `.groupby()`: sparge datele pe grupuri unice, aplică o funcție și reasamblează rezultatul într-un tabel compact.
*   **.groupby().agg()** -> Metodă de agregare care colapsează (reduce) dimensiunea geometrică a tabelului, permițând funcții diferite per coloană prin dicționare.
*   **.groupby().transform()** -> Aplică funcția pe grup, dar returnează o structură de **aceeași lungime cu tabelul inițial**, difuzând valoarea agregată pe fiecare rând.
*   **Memory Explosion** -> Fenomen devastator în care un `.merge()` pe chei cu duplicate generează accidental un produs cartezian masiv (Many-to-Many), prevenit prin parametrul `validate`.
*   **Hash Join** -> Algoritm intern optimizat utilizat în `.merge()` atunci când cheia tabelului secundar este setată ca index, reducând căutarea la timp constant \(\mathcal{O}(1)\).
*   **Pipeline Funcțional Pur** -> Design pattern în care datele trec secvențial prin funcții izolate care lucrează pe copii explicitive (`.copy()`), fără a folosi parametrul `inplace=True`.
*   **Idempotență** -> Proprietate a pipeline-urilor sigure de a produce exact același rezultat curat, fără a altera starea sau datele inițiale din memorie.
*   **Code Linting (Ruff)** -> Analiză statică a codului conform standardelor PEP 8, utilizată pentru eliminarea importurilor moarte (`F401`) sau adăugarea suprimărilor controlate (`# noqa: F841`).
*   **.query()** -> Filtrare declarativă optimizată în C (prin `numexpr`) care evaluează string-uri de tip SQL direct la nivel hardware, utilizând prefixul `@` pentru variabile locale.
*   **Accesorul .str** -> Interfață vectorizată aplicată pe coloane pentru manipularea textelor simultan, gestionând nativ celulele `NaN` fără a arunca erori.
*   **ETL (Extract, Transform, Load)** -> Pipeline-ul macro industrial care extrage datele brute din surse, execută transformările în mod curat și încarcă rezultatul final într-un fișier fizic `.csv` sau `.xlsx`.
