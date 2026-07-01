# MANUAL NUMPY & PANDAS PENTRU INTERVIURI

## Capitolul 1 – NumPy Fundamentals & Memory Management

### 1.1 ndarray – Structura Fundamentală
* **Definiție directă**: `ndarray` (N-dimensional Array) este structura de date centrală din biblioteca NumPy. Toate funcționalitățile avansate se bazează pe ea.
* **Reprezentare**: Orice vector (1D), matrice (2D) sau tensor (ND) este reprezentat intern prin acest obiect.

```python
import numpy as np

# În Python standard (Listă eterogenă, fragmentată)
lista_py = [10, 20, 30, 40]

# În NumPy (Bloc continuu, omogen)
vector_np = np.array([10, 20, 30, 40])
# type(vector_np) -> <class 'numpy.ndarray'>
```

---

### 1.2 Gestiunea Memoriei: Python vs NumPy (Întrebare Critică NTT DATA)
* **Problema Listelor Python**: Fiecare număr dintr-o listă este stocat ca un obiect complet (`PyObject`). Acesta conține valoarea brută, tipul, contorul de referințe și metadate interne (overhead de ≈ 28 bytes per întreg). Elementele sunt stocate împrăștiat în memoria Heap prin pointeri.
* **Soluția NumPy**: Elimină antetele individuale. Stochează **doar valorile brute, consecutive (contigue) în memorie**, reducând spațiul RAM și permițând CPU-ului să le citească în rafală direct în memoria Cache.

```text
Listă Python (Pointeri risipiți în RAM):
+--------------------+   +--------------------+

| Obiect Python (1)  |   | Obiect Python (2)  | ...
| Tip / Ref / Val=1  |   | Tip / Ref / Val=2  |
+--------------------+   +--------------------+

NumPy ndarray (Bloc compact continuu):
+-----------------------------------------+

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
+-----------------------------------------+
```

---

### 1.3 Avantajele Arhitecturale în Producție
* **Memorie Minimizată**: Listele stochează pointeri pe 64 de biți; NumPy utilizează tipuri primitive compacte (ex: `int16`, `float32`).
* **Viteză prin Cache Hits**: Datele fiind consecutive, CPU-ul le încarcă prin blocuri numite *Cache Lines* (uzual 64 bytes), evitând salturile lente în RAM.
* **Operații Vectorizate (SIMD)**: Elimină buclele `for` din Python. Calculele se aplică prin instrucțiuni hardware paralele (*Single Instruction, Multiple Data*).
* **Ecosistem Standard**: Reprezintă liantul nativ pentru Pandas, Scikit-Learn, TensorFlow și PyTorch.

---

### 1.4 Atributele Structurale ale unui Array

#### 📌 Metadatele instanței
* `.shape`: Returnează un tuplu de întregi care indică dimensiunea pe fiecare axă. Citirea are complexitate \(\mathcal{O}(1)\) deoarece interoghează direct antetul structurii în C.
* `.ndim`: Returnează numărul de axe (dimensiuni). Este egal cu lungimea tuplului shape (`len(arr.shape)`).
* `.dtype`: Descriptorul global al tipului de date omogen. Garantează că toate celulele ocupă același număr de biți.
* `.size`: Numărul total de elemente din tablou (produsul valorilor din `shape`).
* `.itemsize`: Lungimea exprimată în octeți (bytes) a unui singur element din array.
* `.nbytes`: Consumul RAM al datelor brute (size × itemsize). Nu include overhead-ul obiectului antet Python, care este accesat prin `sys.getsizeof()`.

```python
import numpy as np

# Crearea unei matrice 2D cu 2 rânduri și 3 coloane
matrice = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)

print(matrice.shape)     # (2, 3)
print(matrice.ndim)      # 2
print(matrice.dtype)     # int32
print(matrice.size)      # 6
print(matrice.itemsize)  # 4 (32 biți / 8 biți per octet)
print(matrice.nbytes)    # 24 (6 elemente * 4 bytes)
```

---

### 1.5 Întrebări Capcană de Interviu – Partea 1

##### Q1: Poate un ndarray să conțină tipuri de date diferite?
* **Răspuns**: Tehnic, se poate forța prin `dtype=object`, însă acest lucru anulează alocarea contiguă, vectorizarea și performanța hardware, transformând array-ul într-o listă deghizată. În plus, dacă amestecăm tipuri la inițializare (ex: întregi și float), NumPy aplică **Upcasting automat** către cel mai flexibil tip (ex: `float64`) pentru a preveni pierderile de precizie matematică.

##### Q2: Ce înseamnă un shape de `(5,)` și prin ce diferă de `(1, 5)`?
* **Răspuns**: `(5,)` reprezintă un vector 1D (unidimensional) curat. Nu are conceptul de rând sau coloană. `(1, 5)` este o matrice 2D linie (un rând și 5 coloane). Această diferență este critică în operațiile de aliniere și *Broadcasting*.

##### Q3: Când NU este recomandată utilizarea unui ndarray?
* **Răspuns**: Atunci când colecțiile de date sunt eterogene (șiruri de caractere amestecate arbitrar cu dicționare sau obiecte complexe). În acele scenarii se folosesc structurile native din Python sau obiecte de tip `DataFrame` în Pandas.

### 1.6 Metode de Inițializare Rapidă în C
NumPy oferă funcții din fabrică (*factory functions*) care alocă direct blocuri contigue în memorie, ocolind complet generarea lentă a listelor din Python.

```python
import numpy as np

# 1. np.zeros: Alocă și umple structura cu 0.0 (Implicit generează float64)
matrice_zero = np.zeros((2, 3))

# 2. np.ones: Alocă și umple structura cu 1 (Forțăm tip întreg)
vector_unu = np.ones((3,), dtype=int)

# 3. np.full: Inițializează direct tabloul cu o valoare customizată scalară
matrice_plina = np.full((2, 2), 99)

# 4. np.eye: Generează o matrice identitate de dimensiune N x N (1 pe diagonala principală)
matrice_identitate = np.eye(3)
```

⚠️ **Capcană de Interviu**: Pentru orice structură multidimensională (2D+), dimensiunile axelor trebuie grupate obligatoriu în interiorul unui singur obiect de tip **tuplu**. Apelul `np.zeros(2, 3)` va eșua cu eroare, deoarece valoarea `3` este interpretată eronat ca fiind argumentul dedicat pentru `dtype`. Varianta corectă este `np.zeros((2, 3))`.

---

### 1.7 Generarea de Secvențe: arange vs linspace

#### 📌 Diferența de Design Computațional
*   `np.arange(start, stop, step)`: Creează o secvență numerică pe baza unui **pas fix** cunoscut în amonte. Intervalul este deschis la dreapta (exclude valoarea de `stop`).
*   `np.linspace(start, stop, num)`: Distribuie uniform un **număr fix de elemente** (`num`) în interiorul unui interval. Intervalul este închis în mod implicit (**include** valoarea de `stop`).

```python
import numpy as np

# Folosim arange când cunoaștem pasul dintre elemente
v_pas = np.arange(0, 10, 2)  # Rezultat: [0, 2, 4, 6, 8]

# Folosim linspace când cunoaștem exact numărul final de puncte necesare
v_puncte = np.linspace(0, 1, 5)  # Rezultat: [0. , 0.25, 0.5 , 0.75, 1. ]
```

⚠️ **Notă de Producție (Floating-Point Precision Drift)**: Este complet descurajată utilizarea pașilor de tip zecimal (`float`) în `np.arange()`. Din cauza impreciziei matematice a reprezentării în virgulă mobilă la nivel de hardware, lungimea vectorului generat poate varia imprevizibil (un element în plus sau în minus). Pentru intervale fracționare, standardul industrial este utilizarea exclusivă a `np.linspace()`.

---

### 1.8 Slicing Multidimensional și Mecanismul Internal de View

#### 📌 Indexarea eficientă pe axe multiple
Slicing-ul în NumPy extinde sintaxa standard `[start:stop:step]`. Spre deosebire de listele Python imbricate unde indexarea se face secvențial (`lista[r][c]`), NumPy rulează interogarea pe toate axele simultan în interiorul aceleiași paranteze drepte, separând axele prin virgulă: `[rânduri, coloane]`.

```python
import numpy as np

matrice = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Extragere: rândurile de la index 0 la 1 (2 exclusiv), coloanele de la 1 la final
sub_matrice = matrice[0:2, 1:]
# Rezultat: [[2, 3], [5, 6]]
```

---

#### 🧠 View vs Copy: Gestionarea Pointerilor în RAM
*   **View (Vizualizare)**: Slicing-ul de bază în NumPy **nu alocă spațiu pentru date în RAM**. Returnează un nou antet (*internal header*) care indică o fereastră către *aceeași zonă de memorie brută* a array-ului original. Dacă modifici o valoare din slice, datele din array-ul inițial sunt alterate instantaneu!
*   **Copy (Copie)**: Alocă un bloc complet nou și independent în memorie. Se forțează în producție apelând metoda `.copy()`.

```python
import numpy as np

original = np.array([1, 2, 3, 4, 5])

# Crearea unui VIEW (Consum de memorie zero, viteză constantă O(1))
fereastra = original[0:3]
fereastra[0] = 99  # Alterează direct memoria de bază

print(original)  # Rezultat: [99, 2, 3, 4, 5] -> Sursa a fost modificată!

# Crearea unei COPII (Alocare nouă independentă în RAM)
copie_sigura = original[0:3].copy()
copie_sigura[1] = -7

print(original)  # Rezultat: [99, 2, 3, 4, 5] -> Sursa rămâne protejată
```

💡 **Truc de Interviu**: Cum verifici programatic dacă un obiect deține datele proprii sau este doar o fereastră virtuală? Inspectând atributul `.base`. Dacă `arr.base` returnează tabloul original, obiectul este un View. Dacă returnează `None`, este o copie stabilă, proprietară a datelor.

---

### 1.9 Reorganizare Spațială: reshape, flatten, ravel

#### 📌 Modificarea geometriei vectoriale
*   `.reshape(new_shape)`: Reconfigurează dimensiunile axelor unui array fără a rearanja sau atinge elementele brute din RAM. Modifică doar tuplul de Strides și returnează un **View** în majoritatea cazurilor. Produsul noilor dimensiuni trebuie să egaleze numărul total de elemente (`size`).
*   `.flatten()`: Liniarizează orice structură multidimensională într-un vector 1D. Alocă memorie RAM nouă și returnează **întotdeauna o copie**.
*   `.ravel()`: Efectuează aceeași liniarizare în 1D, dar returnează un **View** ori de câte ori datele sunt contigue în memorie, fiind mult mai rapid și eficient.

```python
import numpy as np

# Generăm o secvență de la 0 la 5 (size = 6)
arr = np.arange(6)

# Modificăm geometria la o structură 2D de 2x3
matrice = arr.reshape(2, 3)

# Utilizarea dimensiunii automate folosind -1
# NumPy deduce automat că -1 înseamnă 3 rânduri (6 elemente totale / 2 coloane = 3)
matrice_auto = arr.reshape(-1, 2)
```

---

### 1.10 Stivuirea și Divizarea Datelor (np.vstack, np.hsplit)

```python
import numpy as np

# vstack: Unește array-urile pe axa verticală (adaugă rânduri noi)
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
matrice_stivuita = np.vstack((a, b))  # Rezultat: [[1, 2, 3], [4, 5, 6]]

# hsplit: Divide o matrice pe axa orizontală în sub-matrice egale
matrice_masiva = np.arange(16).reshape(4, 4)
sub_stanga, sub_dreapta = np.hsplit(matrice_masiva, 2)  # Două matrice de 4x2
```

---
## Capitolul 2 – Advanced NumPy Processing & Linear Algebra for AI

### 2.1 Mecanismul de Broadcasting (Aliniere Dimensională Virtuală)
* **Definiție**: Broadcasting reprezintă setul de reguli interne prin care NumPy permite executarea de operații aritmetice element-cu-element între tablouri cu dimensiuni (`shape`) diferite.
* **Mecanismul Virtual**: Array-ul cu dimensiuni mai mici este tratat ca și cum ar fi duplicat de-a lungul axelor deficitare pentru a egala forma array-ului mai mare. Acest proces are loc **exclusiv la nivel logic**, direct în codul C din fundal, fără a copia sau clona efectiv datele în memoria RAM (\(\mathcal{O}(1)\) spațial).

---

#### 📐 Cele Două Reguli Stricte de Aliniere
Pentru ca două array-uri să fie compatibile, NumPy compară formele lor axă cu axă, **începând obligatoriu de la dreapta la stânga**:
1. Dimensiunile de pe axa respectivă trebuie să fie **perfect egale**.
2. Una dintre dimensiuni trebuie să fie **exact 1**. Dacă un array are mai puține dimensiuni, NumPy adaugă virtual dimensiuni de `1` la stânga (*pre-pending*).

```text
Exemplu: Matrice (1000, 1000) minus Vector (1000,)
Pasul 1: Aliniem formele la dreapta și aplicăm pre-pending:
Array A: 1000 x 1000
Array B:        1000  -> Devine automat (1, 1000)

Pasul 2: Evaluăm axele de la dreapta la stânga:
Axa 1: 1000 și 1000 (Sunt egale -> Compatibil)
Axa 0: 1000 și 1    (Una este 1 -> Compatibil. Vectorul se multiplică virtual de 1000 de ori)
```

```python
import numpy as np

# Normalizarea unei matrice 1000x1000 pe coloane în mod vectorizat
matrice = np.random.rand(1000, 1000)
media = np.mean(matrice, axis=0)  # Shape rezultat: (1000,) -> Virtual (1, 1000)
std = np.std(matrice, axis=0)    # Shape rezultat: (1000,) -> Virtual (1, 1000)

# Broadcasting-ul scade automat media și împarte la std pe fiecare rând în paralel
matrice_normalizata = (matrice - media) / std
```

---

### 2.2 Agregări Statistice pe Axe (axis=0 vs axis=1 vs axis=2)
În NumPy, argumentul `axis` specifică axa **de-a lungul căreia se prăbușește (colapsează sau se reduce)** dimensiunea în urma unei operații de agregare (`sum`, `mean`, `min`, `max`).

*   **`axis=0` (Pe Verticală / Coloane)**: Operația rulează de sus în jos, de-a lungul rândurilor. Dimensiunea rândurilor dispare. Lungimea vectorului rezultat este egală cu numărul de coloane.
*   **`axis=1` (Pe Orizontală / Rânduri)**: Operația rulează de la stânga la dreapta, de-a lungul coloanelor. Dimensiunea coloanelor dispare. Lungimea vectorului rezultat este egală cu numărul de rânduri.
*   **`axis=2` (Pe Adâncime / Axa Z)**: Folosită în tensori 3D (ex: imagini RGB sau serii temporale volumetrice). Rulează perpendicular, colapsând adâncimea.

```text
Vizualizare axis pe o matrice 2D:
       axis=0 (Se mișcă în jos, pe verticală, prăbușește rândurile)
         ↓
  [,
    [4,  5,  6] ]  ➡️  axis=1 (Se mișcă la dreapta, pe orizontală, prăbușește coloanele)
```

```python
import numpy as np

matrice = np.array([[1, 2, 3], [4, 5, 6]])

print(np.sum(matrice, axis=0))  # Rezultat: [5, 7, 9] (Suma pe coloane)
print(np.sum(matrice, axis=1))  # Rezultat: [6, 15]  (Suma pe rânduri)
```

---

### 2.3 Măști Booleene, Filtrare Vectorizată și Iterare Optimizată

#### 📌 Filtrarea SIMD fără bucle for
O mască booleană este un array NumPy de exact aceeași formă cu cel original, compus exclusiv din stări de `True` sau `False`, obținut în urma unei evaluări logice element-cu-element.

NumPy execută filtrarea la nivel hardware prin instrucțiuni vectorizate SIMD. Când masca este aplicată ca index (`array[masca]`), motorul intern în C scanează adresele consecutive de memorie, extrage valorile mapate pe pozițiile de `True` și le compactează într-un vector nou de tip 1D.

```python
import numpy as np

# Procesarea unui flux masiv de date (1 milion de elemente)
date = np.random.randint(1, 1000000, size=1000000)

# Pasul 1: Generarea măștii în mod vectorizat (Instrucțiune C instantanee)
masca = (date % 7 == 0)

# Pasul 2: Filtrarea și agregarea directă
suma_divizibile_7 = np.sum(date[masca])
```

⚠️ **Regulă de Producție**: Este o greșeală eliminatorie utilizarea operatorilor logici nativi din Python (`and`, `or`, `not`) pentru a combina măști booleene. Trebuie folosiți operatorii bitwise: `&` (AND), `|` (OR), `~` (NOT), iar fiecare condiție individuală trebuie izolată obligatoriu între paranteze rotunde: `(date > 10) & (date < 50)`.

---

#### ⚙️ Parcurgerea și Modificarea In-Place: np.nditer()
Când este absolut necesară parcurgerea unui tablou multidimensional fără a genera copii și fără a scrie bucle imbricate în Python, utilizăm `np.nditer()`. Sintaxa `x[...]` (atribuire prin *Ellipsis*) permite modificarea directă la adresa de memorie curentă (modificare in-place).

```python
import numpy as np

vals_cifre = [int(x) for x in "10,20,30,40,55,60,70,80,95".split(",")]
matrice = np.array(vals_cifre).reshape(3, 3)

# Folosim steagul 'readwrite' pentru a permite modificarea elementelor pe loc
with np.nditer(matrice, op_flags=['readwrite']) as it:
    for x in it:
        if x > 50:
            x[...] = x * 2  # Modificăm direct valoarea din celula RAM respectivă

print(matrice)
```

---

### 2.4 Algebră Liniară Computațională și Modele AI

#### 📌 Operații Matriciale Enterprise în Deep Learning
În rețelele neuronale, datele sunt procesate sub formă de vectori și matrice pentru a exploata calculul paralel oferit de nucleele CPU/GPU, apelând sub capotă librăriile matematice de nivel înalt BLAS/LAPACK.

*   `np.dot(A, B)` sau operatorul `@`: Execută înmulțirea matricială standard (produsul dintre liniile lui A și coloanele lui B). Pentru ca operația să fie validă, numărul de coloane al lui A trebuie să fie egal cu numărul de rânduri al lui B.
*   `np.linalg.solve(A, b)`: Rezolvă sisteme de ecuații liniare de forma \(Ax = b\) în mod analitic, utilizând descompunerea LU, fiind mult mai rapid și stabil numeric decât calcularea manuală a inversei matricei (\(A^{-1}b\)).

```python
import numpy as np

# Rezolvarea analitică a unui sistem liniar de ecuații
A = np.array([[3, 1, -1], [1, -2, 2], [1, 1, 1]])
b = np.array([4, -2, 5])

solutie = np.linalg.solve(A, b)  # Returnează vectorul de soluții [x, y, z]
```

---

#### 🧠 Implementarea Vectorizată a Funcției de Activare ReLU
Funcția de activare **ReLU** (Rectified Linear Unit), definită ca \(\max(0, z)\), este implementată în producție eliminând complet condiționalele lente `if` prin intermediul funcției `np.maximum(0, z)`.

```python
import numpy as np

# Simularea unui Neuron Artificial (Forward Pass: z = X · W + b)
X_intrari = np.array([1.5, -2.0, 3.0])
W_ponderi = np.array([0.8, 1.2, -0.4])
b_bias = 0.5

# Pasul 1: Combinația liniară matricială
z = np.dot(X_intrari, W_ponderi) + b_bias

# Pasul 2: Aplicarea funcției de activare vectorizate ReLU
iesire_neuron = np.maximum(0.0, z)
```

---

### 2.5 Memory Profiling & Structuri int16/uint8 (Studiu de Caz: 50M)
Modul implicit în care NumPy alocă numerele pe arhitecturile moderne este pe 64 de biți (`int64` sau `float64`), însemnând că fiecare element reține \(8 \text{ bytes}\) în RAM.

În proiectul nostru, stocarea a 50 de milioane de elemente folosind `dtype=np.int16` (\(2 \text{ bytes}\) per element) în loc de formatul implicit pe 64 de biți aduce o economie masivă de resurse, optimizând utilizarea liniilor de cache ale procesorului.

```python
import numpy as np

# 50 de milioane de elemente pe 16 biți ocupă doar ~95.37 MB în RAM în loc de ~381.5 MB (int64)
date_eficiente = np.ones(50000000, dtype=np.int16) * 5

# Calcularea exactă a dimensiunii brute ocupate în memorie
dimensiune_mb = date_eficiente.nbytes / (1024 ** 2)
print(f"Consum RAM: {dimensiune_mb:.2f} MB")
```

💡 **Regulă de Aur pentru Date Vizuale (uint8)**: Pentru imagini color (RGB), pixelii au valori cuprinse strict în intervalul \([0, 255]\). În producție se utilizează exclusiv `dtype=np.uint8` (\(1 \text{ byte}\) per element). Orice scalare matematică (ex: contrast) se execută prin upcasting la `float32`, urmată obligatoriu de limitare prin `np.clip(matrice, 0, 255).astype(np.uint8)` pentru a preveni alterarea datelor prin *Integer Overflow*.


## Capitolul 3.14 – Arhitecturi Complete: Pipeline-uri de tip ETL (Extract, Transform, Load)

#### 📌 Conceptul de ETL în Producție
Un proces ETL industrial unifică toate conceptele studiate într-un flux de producție complet izolat și sigur. Acesta extrage datele brute din surse (Extract), execută transformările matematice, curățările text și clasificările vectorizate (Transform) și încarcă rezultatul optimizat în fișiere persistente pe disc (Load).

```python
import pandas as pd
import numpy as np

def s17_pipeline_etl_complet():
    # 1. EXTRACT: Simulăm citirea datelor brute dintr-o sursă externă (cu probleme și NaN-uri)
    valori_brute_cifre = [int(x) if x != "nan" else np.nan for x in "5500,1200,nan,8900,450".split(",")]

    date_brute = {
        "ID_Tranzactie": ["T1", "T2", "T3", "T4", "T5"],
        "Client_Nume": ["  Vasile ", "ana maria", "Gheorghe  ", "MARIA", "  ioan  "],
        "Regiune": ["Nord", "Sud", "Est", "Vest", "Nord"],
        "Valoare_Bruta": valori_brute_cifre
    }
    df_raw = pd.DataFrame(date_brute)

    # 2. TRANSFORM: Curățare text, tratare NaN, filtrare .isin și clasificare vectorizată np.where
    df_clean = df_raw.copy()

    # Imputarea valorii lipsă cu mediana tranzacțiilor valide
    df_clean["Valoare_Bruta"] = df_clean["Valoare_Bruta"].fillna(df_clean["Valoare_Bruta"].median())

    # Curățare text prin Lambda (Title Case și eliminare spații)
    df_clean["Client_Nume"] = df_clean["Client_Nume"].apply(lambda n: n.strip().title())

    # Filtrare prin whitelist pe regiuni strategice (.isin)
    df_clean = df_clean[df_clean["Regiune"].isin(["Nord", "Sud", "Vest"])]

    # Clasificare de risc ultra-rapidă prin np.where
    df_clean["Nivel_Risc"] = np.where(df_clean["Valoare_Bruta"] > 5000, "Risc Ridicat", "Risc Scăzut")

    # 3. LOAD: Persistența datelor curățate și formatate într-un fișier CSV optimizat de producție
    df_clean.to_csv("raport_tranzactii_final.csv", index=False)

    return df_raw, df_clean
```
