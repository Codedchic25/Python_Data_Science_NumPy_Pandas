# GHID ULTRA-AVANSAT DE ÎNTREBĂRI PENTRU INTERVIUL TEHNIC (NTT DATA)

Acest document reunește 20 de întrebări critice de arhitectură, memorie și performanță, concepute pentru a testa înțelegerea profundă a ecosistemului NumPy & Pandas în scenarii de tip Enterprise.

---

## 🧱 Modulul 1: NumPy & Arhitectură Hardware

### Q1: Ce este un `ndarray` și prin ce diferă fundamental de o listă Python din punct de vedere al stocării în RAM?
* **Răspuns**: Un `ndarray` este un bloc continuu (contiguu) și omogen de memorie în care se stochează exclusiv valorile brute ale elementelor. O listă Python este o colecție eterogenă care stochează pointeri (adrese de memorie) către obiecte independente alocate dispersat pe heap (`PyObject`). Fiecare element dintr-o listă poartă un antet masiv de metadate (de minimum 28 bytes per întreg), generând o risipă majoră de RAM.

### Q2: Cum explică structura internă a NumPy viteza masivă de execuție în comparație cu buclele Python?
* **Răspuns**: Performanța de top se datorează următorilor trei factori hardware-software:
  1. **Cod precompilat**: Operațiile sunt scrise în C și optimizate la nivel de mașină, eliminând interpretarea din Python.
  2. **Cache Hits**: Fiind consecutive în memorie, datele sunt încărcate în blocuri de tip *Cache Lines* (uzual 64 bytes). Procesorul găsește valorile direct în cache-ul L1/L2/L3, evitând accesările RAM lente.
  3. **Vectorizare SIMD**: CPU-ul aplică o singură instrucțiune pe mai multe elemente concomitent direct la nivel de registru hardware (*Single Instruction, Multiple Data*).

### Q3: Ce reprezintă conceptul de *Strides* în NumPy și cum influențează complexitatea atributului `.shape`?
* **Răspuns**: *Strides* este un tuplu care indică numărul exact de octeți (bytes) peste care unitatea de calcul a CPU-ului trebuie să sară în memorie pentru a trece la următorul element de pe o anumită axă. Datorită acestui mecanism de adresare matematică instantanee, atribute precum `.shape` sau `.ndim` sunt metadate citite în timp constant \(\mathcal{O}(1)\), fără scanarea tabloului.

### Q4: Care este diferența de performanță și gestionare a memoriei între metodele `.flatten()` și `.ravel()`?
* **Răspuns**: `.flatten()` colapsează array-ul într-un vector 1D alocând o zonă nouă în RAM, returnând **întotdeauna o copie** (\(\mathcal{O}(N)\) spațial și temporal). În schimb, `.ravel()` reconfigurează doar metadatele de Strides, returnând un **View** în timp constant \(\mathcal{O}(1)\) ori de câte ori datele sunt contigue. `.ravel()` este alegerea nativă pentru optimizare.

### Q5: Ce este un *Integer Overflow* în NumPy și cum poate fi prevenit în pipeline-urile de producție?
* **Răspuns**: Apare atunci când o operație generează o valoare care depășește limitele binare ale tipului de date fix alocat (ex: stocarea valorii 40.000 într-un `int16` care suportă doar intervalul \([-32.768, 32.767]\)). Biții se "rostogolesc", iar numărul devine negativ în mod silențios. Se previne prin analizarea prealabilă a valorilor maxime din date și utilizarea de tipuri sigure (`int32`, `float64`) sau tehnici de limitare precum `np.clip()`.

### Q6: Cum verifici dacă un array NumPy este proprietarul datelor sale sau este doar o fereastră virtuală (View) către un alt array?
* **Răspuns**: Se verifică prin interogarea atributului `.base`. Dacă `array.base` returnează `None`, înseamnă că array-ul deține propriile date (este o copie independentă). Dacă returnează o referință către un alt obiect `ndarray`, înseamnă că este un View creat peste acea structură de bază.

---

## 🧠 Modulul 2: Advanced NumPy, Broadcasting & Algebră

### Q7: Care sunt cele două reguli stricte pe care NumPy le evaluează de la dreapta la stânga pentru a permite *Broadcasting-ul*?
* **Răspuns**: NumPy compară formele (shapes) de la dreapta la stânga (de la axele interioare la cele exterioare). Pentru a permite operația aritmetică, pe fiecare axă evaluată:
  1. Dimensiunile trebuie să fie **perfect egale**, SAU
  2. Una dintre dimensiuni trebuie să fie **exact 1**. Dacă un array are mai puține axe globale, se aplică *pre-pending* (se completează virtual cu 1 la stânga).

### Q8: Ce înseamnă din punct de vedere computațional că o operație se execută pe `axis=0` vs `axis=1` într-o matrice 2D?
* **Răspuns**: Argumentul `axis` indică axa care se va reduce (colapsa) în urma agregării. `axis=0` înseamnă că operația rulează pe verticală (în jos, pe rânduri), eliminând dimensiunea rândurilor și rezultând un vector de lungimea coloanelor. `axis=1` înseamnă că operația se execută orizontal (de la stânga la dreapta, pe coloane), eliminând coloanele și lăsând un rezultat de lungimea rândurilor.

### Q9: De ce este recomandat să folosești `np.linalg.solve(A, b)` în loc de calculul manual al inversei `np.linalg.inv(A) @ b`?
* **Răspuns**: Calcularea explicită a inversei unei matrice (\(A^{-1}\)) este o operație instabilă numeric (predispusă la pierderi severe de precizie prin rotunjire float) și foarte ineficientă computațional. Funcția `np.linalg.solve` folosește direct algoritmul de descompunere LU implementat la nivel de cod C nativ în pachetele BLAS/LAPACK, fiind rapidă și sigură.

### Q10: Ce face sintaxa `x[...]` în interiorul unui iterator `np.nditer()`?
* **Răspuns**: Reprezintă o atribuire prin *Ellipsis* (modificare *in-place*). Ea indică interpretorului să modifice valoarea direct la adresa fizică din RAM către care punctează iteratorul în acel moment. Acest lucru previne reasignarea variabilei locale către un obiect nou din Python și asigură un consum zero de memorie.

### Q11: Care este diferența dintre operatorul asterisc `*` și operatorul `@` (sau `np.dot()`) pe două matrice 2D?
* **Răspuns**: Operatorul `*` execută înmulțirea element-cu-element (**Hadamard Product**), formă în care se aplică reguli standard de broadcasting. Operatorul `@` sau funcția `np.dot()` execută **înmulțirea matricială standard** din algebra liniară (linie de pe matricea stângă înmulțită cu coloană de pe cea dreaptă).

---

## 📊 Modulul 3: Pandas Core & Indexing

### Q12: Care este diferența fundamentală dintre interfețele `.loc` și `.iloc` în Pandas și cum afectează ele slicing-ul?
* **Răspuns**: `.loc` este un indexator bazat strict pe **etichete (numele explicite ale rândurilor/coloanelor)**, iar capătul din dreapta al intervalului este **inclusiv**. `.iloc` rulează selecția bazându-se pe **pozițiile numerice întregi (de la 0 la N-1)**, iar capătul din dreapta este **exclusiv**, respectând modelul clasic de feliere din Python.

### Q13: Ce este avertismentul `SettingWithCopyWarning` în Pandas și cum se previne în producție?
* **Răspuns**: Apare atunci când se încearcă modificarea unei valori utilizând o indexare înlănțuită (ex: `df[df['A'] > 5]['B'] = 10`). Pandas se blochează deoarece nu poate determina garantat dacă operația alterează o copie temporară sau tabloul de bază. Se previne utilizând indexatorul unificat `.loc`: `df.loc[df['A'] > 5, 'B'] = 10`.

### Q14: De ce este descurajată utilizarea parametrului `inplace=True` în pipeline-urile mari din Pandas?
* **Răspuns**: Pentru că blochează design pattern-ul de *Method Chaining* (înlănțuirea metodelor), returnând `None`. În plus, nu aduce un câștig real de performanță deoarece Pandas creează oricum o copie temporară în fundal în majoritatea algoritmilor interni.

### Q15: Ce este o funcție pură în contextul unui pipeline de date și cum o implementezi în Pandas?
* **Răspuns**: O funcție pură este deterministă, nu își modifică argumentele primite și nu produce efecte secundare în aplicație. În Pandas, o implementez efectuând toate modificările pe o copie explicită definită la începutul blocului (`df_lucru = dataframe.copy()`) și returnând acest obiect nou, protejând datele inițiale din RAM.

---

## 🚀 Modulul 4: Advanced Pandas, Vectorizare & ETL

### Q16: Ce reprezintă fenomenul de "Memory Explosion" în timpul unui `.merge()` în Pandas și cum îl oprești?
* **Răspuns**: Apare atunci când coloanele alese ca chei de legătură conțin duplicate în ambele tabele, generând o relație nediagnosticată de tip *Many-to-Many*. Pandas execută un produs cartezian al rândurilor, provocând multiplicarea exponențială a dimensiunii și epuizarea RAM-ului. Se oprește folosind parametrul de siguranță `validate="one_to_many"` sau `validate="many_to_one"`.

### Q17: De ce este `.apply()` cu funcții Lambda considerat un "anti-pattern" de performanță dacă este folosit pentru operații matematice simple?
* **Răspuns**: Deoarece `.apply()` nu execută o operație vectorizată. Ea acționează ca o buclă `for` mascată la nivel de Python, trecând secvențial prin fiecare rând în parte și generând un overhead masiv de timp. Trebuie înlocuită mereu cu operații native primitive (ex: `df['A'] * 2` sau `np.where()`).

### Q18: Cum implementezi o structură condiționată de tip `if-elif-else` cu mai mult de două ramificații în mod complet vectorizat în Pandas?
* **Răspuns**: Utilizând funcția nativă `np.select(condlist, choicelist, default)`. Aceasta primește o listă de măști booleene vectorizate și o listă de valori mapate corespunzător fiecărui criteriu, aplicând modificarea global și paralel direct în codul C din fundal.

### Q19: De ce este utilizarea metodei `.isin()` mai eficientă decât filtrarea combinată cu operatorul bitwise OR (`|`)?
* **Răspuns**: Utilizarea operatorului `|` forțează Pandas să aloce în memorie multiple măști booleene intermediare independente, combinându-le ulterior într-un al treilea array. Metoda `.isin()` folosește intern o structură hash scrisă în C, verificând apartenența elementelor dintr-o singură trecere liniară, economisind timp și resurse RAM.

## 🧱 Modulul 5: NumPy Deep Dive

### Q21: Ce reprezintă flag-urile `OWNDATA` și `WRITEABLE` din atributul `.flags` al unui `ndarray` și cum influențează ele pipeline-urile?

**Răspuns**:
Atributul `.flags` expune metadatele de configurare a memoriei:
* **`OWNDATA`**: Indică dacă tabloul deține fizic blocul de memorie din RAM (`True` pentru o copie independentă) sau doar punctează spre memoria altui obiect (`False` pentru un View).
* **`WRITEABLE`**: Determină dacă elementele din array pot fi modificate pe loc. Trecerea unui array printr-un mod defensiv precum `arr.flags.writeable = False` protejează datele de bază împotriva mutațiilor accidentale în alte funcții.

---

### Q22: Ce este memoria alocată în format "C Order" (Row-major) vs "Fortran Order" (Column-major) și de ce contează când facem agregări?

**Răspuns**:
Diferența constă în modul în care elementele sunt așezate fizic în RAM:
* **`C Order`**: Elementele unui rând sunt stocate consecutiv în memorie.
* **`Fortran Order`**: Elementele unei coloane sunt stocate consecutiv.

**Impact**:
Agregarea pe o axă care nu respectă ordinea nativă de stocare (ex: calcularea sumei pe coloane într-un array C-Order) obligă CPU-ul să facă salturi masive de adrese în RAM, provocând *Cache Misses*. Transpunerea `.T` doar inversează metadatele de Strides fără a copia datele, transformând array-ul într-o structură necontiguă.

---

### Q23: Cum funcționează funcția `np.frombuffer()` și când este obligatorie în pipeline-urile de AI / IoT?

**Răspuns**:
`np.frombuffer()` creează un `ndarray` citind direct dintr-un flux brut de octeți (*raw byte stream / buffer*), partajând exact aceeași memorie, fără a copia datele. Este obligatorie în streaming video/audio în timp real sau aplicații IoT, unde datele vin din socket-uri de rețea sau senzori hardware ca fluxuri binare, permițând NumPy să le interpreteze matematic instantaneu în timp constant $\mathcal{O}(1)$.

---

### Q24: Ce este un *Structured Array* în NumPy și de ce reprezintă o alternativă de nișă pentru Pandas?

**Răspuns**:
Un *Structured Array* permite definirea unui `dtype` compus din câmpuri cu nume și tipuri diferite (similar cu o structură `struct` în C). Spre deosebire de Pandas, care introduce un overhead structural masiv pentru gestionarea indexilor, tablourile structurate NumPy păstrează datele într-un singur bloc contiguu de memorie, fiind ideale pentru optimizări de viteză extremă în grafică sau procesări de fișiere binare.

---

### Q25: Cum funcționează vectorizarea automată prin intermediul funcției `np.vectorize()` și de ce este considerată o capcană de performanță?

**Răspuns**:
`np.vectorize()` ia o funcție Python clasică (care acceptă scalari) și o transformă într-o funcție capabilă să accepte array-uri NumPy.

**Capcana**:
Această funcție **nu aduce niciun câștig de viteză hardware**. Ea rulează sub capotă o simplă buclă `for` în Python standard peste elemente. Este doar un artificiu sintactic (*syntactic sugar*), fiind de multe ori chiar mai lentă decât o buclă explicită.

---

### Q26: Ce este funcția `np.broadcast_to()` și cum o folosești pentru a inspecta un shape virtual fără consum RAM?

**Răspuns**:
`np.broadcast_to(array, new_shape)` extinde în mod explicit forma unui array conform regulilor de broadcasting. Rezultatul returnat este întotdeauna un **View** cu un consum de memorie RAM de $\mathcal{O}(1)$. Orice încercare de scriere în acest array va arunca o eroare dacă tabloul original nu suportă modificarea, fiind utilizat pentru a previzualiza cum se va alinia un vector în ecuații complexe.

---

### Q27: Ce reprezintă conceptul de "Fancy Indexing" în NumPy și prin ce diferă fundamental de Slicing-ul de bază?

**Răspuns**:
*Fancy Indexing* reprezintă trecerea unui array de numere întregi sau a unei liste ca index (de exemplu: `arr[[0, 2, 4]]`). Diferența fundamentală este că **Fancy Indexing returnează întotdeauna o Copie independentă a datelor**, în timp ce slicing-ul standard returnează un **View**. Modificarea elementelor extrase prin Fancy Indexing nu va afecta tabloul de bază.

---

### Q28: Ce este funcția `np.share_memory()` și cum o utilizezi în faza de depanare (debugging)?

**Răspuns**:
Este o funcție utilitară care verifică dacă două array-uri NumPy au pointeri care indică spre aceleași adrese fizice din RAM. Returnează `True` dacă cele două tablouri împart aceleași date (sunt views parțiale sau totale ale aceleiași resurse), fiind critică în debugging pentru a depista mutațiile in-place accidentale.

---

### Q29: Cum implementezi o căutare binară ultra-rapidă într-un array NumPy sortat și ce complexitate are?

**Răspuns**:
Se implementează utilizând funcția `np.searchsorted(arr, valoare)`. Aceasta folosește algoritmul de căutare binară și returnează indexul unde valoarea ar trebui inserată pentru a menține ordinea sortării. Are o complexitate de $\mathcal{O}(\log N)$, fiind mult mai rapidă decât o filtrare booleană clasică ce scanează liniar tot tabloul în $\mathcal{O}(N)$.

---

### Q30: Ce reprezintă operațiile in-place efectuate prin parametrul `out` în funcțiile NumPy?

**Răspuns**:
Parametrul `out` specifică array-ul de destinație în care va fi salvat rezultatul operației matematice. Utilizarea unui apel precum `np.add(A, B, out=A)` suprascrie direct elementele din array-ul `A`, eliminând alocarea unui tablou temporar în RAM pentru stocarea rezultatului intermediar.

---

## 📊 Modulul 6: Enterprise Pandas & Optimization

### Q31: Ce reprezintă conceptul de "Chained Indexing" și cum afectează performanța internă în Pandas?

**Răspuns**:
*Chained Indexing* reprezintă scrierea succesivă a mai multor paranteze drepte (ex: `df['Coloana1'][0]`). Această abordare obligă Pandas să execute două apeluri interne separate la nivel de motor (mai întâi extrage o serie, apoi accesează indexul). Utilizarea `.loc[0, 'Coloana1']` rezolvă interogarea printr-un singur apel direct, optimizând viteza și eliminând complet riscul de avertismente.

---

### Q32: Ce este extensia de tipuri `Int64` (cu "I" mare) din Pandas și prin ce diferă de tipul primitiv standard `int64` din NumPy?

**Răspuns**:
Tipul primitiv `int64` din NumPy nu poate stoca nativ valori lipsă (`NaN`). Dacă o singură celulă devine nulă, NumPy convertește automat toată coloana la `float64` pentru a putea folosi reprezentarea `np.nan`. Tipul `Int64` din Pandas este un tip extensibil (*Extension Array*) care utilizează o mască booleană internă separată pentru a permite stocarea de numere întregi brute și valori nule (`pd.NA`) concomitent, fără upcasting la float.

---

### Q33: Cum optimizezi radical consumul de memorie al unei coloane de tip string care conține un număr limitat de valori unice?

**Răspuns**:
Convertind coloana în tipul de date `category` folosind `.astype('category')`. Sub capotă, Pandas va stoca textul unic o singură dată într-un dicționar intern de mapare, iar în tabelul principal va reține doar indici numerici întregi mici (ex: note pe 8 biți). Pe seturi mari de date, această tehnică reduce consumul RAM cu până la 90%.

---

### Q34: Ce este metoda `.groupby().transform()` și prin ce diferă geometric rezultatul ei față de `.groupby().agg()`?

**Răspuns**:
* `.groupby().agg()` colapsează datele, returnând câte un singur rând agregat pentru fiecare grup unic (reduce dimensiunea tabelului).
* `.groupby().transform()` aplică funcția pe grup, dar returnează o structură care are **exact aceeași lungime cu tabelul inițial**, difuzând valoarea calculată pe fiecare rând corespunzător. Este ideală pentru calcularea abaterilor sau normalizări locale.

---

### Q35: Cum funcționează funcția `pd.concat()` în comparație cu `.merge()` și când folosești axa `axis=1` la concatenare?

**Răspuns**:
`.merge()` execută joncțiuni de tip relațional (SQL Joins) bazate pe potrivirea valorilor din chei. `pd.concat()` execută o stivuire structurală brută. `axis=0` (implicit) lipește tabelele unul sub altul (adaugă rânduri), în timp ce `axis=1` le lipește unul lângă altul (adaugă coloane), aliniindu-le strict pe baza indexului de rând.

---

### Q36: Ce este algoritmul "Downcasting" în faza de optimizare a datelor și cum îl aplici în Pandas?

**Răspuns**:
*Downcasting* reprezintă reducerea automată a tipului de date la cea mai mică reprezentare binară sigură pentru valorile curente (ex: de la `int64` la `int8` dacă valorile maxime nu depășesc 127). În Pandas, se aplică folosind funcția:
`pd.to_numeric(df['Coloana'], downcast='integer')`

---

### Q37: Ce este o operație de tip "Vectorized String Method" în Pandas și de ce nu trebuie confundată cu o buclă pe caractere?

**Răspuns**:
Reprezintă utilizarea accesorului `.str` (ex: `df['Nume'].str.upper()`). Aceste metode apelează direct funcții optimizate în C peste array-urile de caractere de sub capotă, procesând datele la nivel nativ. Deși seamănă cu procesările clasice de text, sunt mult mai rapide decât trecerea coloanei printr-o funcție Python customizată sau o buclă iterativă standard.

---

### Q38: Cum poate funcția `pd.get_dummies()` (One-Hot Encoding) să provoace o criză de memorie în producție și cum o eviți?

**Răspuns**:
`pd.get_dummies()` transformă o coloană categorială în multiple coloane binare (0 și 1) pentru fiecare valoare unică existentă. Dacă coloana de bază conține mii de valori unice (cardinalitate ridicată), tabelul va exploda pe orizontală, generând o matrice uriașă plină de zerouri. Se evită folosind formatul de stocare `sparse=True` în interiorul funcției, care reține doar coordonatele valorilor de 1, salvând RAM-ul.

---
---

### Q39: Ce reprezintă parametrul `dropna=False` în interiorul metodelor `.groupby()` sau `.value_counts()` și de ce este critic pentru Data Quality?

**Răspuns**:
În mod implicit, Pandas ignoră complet valorile lipsă (`NaN`) atunci când grupează sau numără elementele dintr-un set de date. Dacă ai înregistrări care nu au o cheie sau un identificator alocat, acestea dispar din rapoartele agregate în mod silențios, mascând problemele grave de colectare a datelor din amonte.

Specificarea parametrului `dropna=False` forțează crearea unui grup dedicat pentru stările de `NaN`, asigurând transparența totală și vizibilitatea anomaliilor la nivel corporativ.

---

### Q40: Ce este un *Method Chaining* (Înlănțuirea metodelor) și ce reguli de Clean Code trebuie respectate pentru a-și păstra lizibilitatea?

**Răspuns**:
Reprezintă legarea succesivă a operațiilor Pandas într-o singură instrucțiune cursivă (de exemplu: `df.dropna().assign().groupby().sum()`), profitând de faptul că fiecare metodă returnează un obiect DataFrame nou.

Pentru a păstra lizibilitatea conform standardelor enterprise și a nu scrie o linie infinită de cod greu de citit, întregul bloc este înconjurat de paranteze rotunde `()`, lucru care îi permite interpretorului Python să spargă fiecare metodă pe un rând nou, ordonat structural:

```python
# Exemplu Enterprise de Method Chaining curat
df_raport = (
    df_raw.dropna(subset=["Vânzări"])
    .query("Vânzări > 0")
    .groupby("Oraș", as_index=False)
    .sum()
)
```

