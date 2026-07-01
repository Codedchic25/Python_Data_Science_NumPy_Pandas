import numpy as np
import sys
import time

def analizeaza_memoria():
    print("=" * 80)
    print("🧠 STUDIU DE CAZ: PROFILING MEMORIE PENTRU 50 MILIOANE DE ELEMENTE")
    print("=" * 80)
    
    N = 50_000_000
    
    # Scenariul 1: Lista nativă din Python
    print("\n[Scenariul 1] Alocare listă standard Python...")
    t_start = time.time()
    # Generăm o listă simplă. Atenție: consumă mult RAM!
    lista_python = [5] * N
    t_lista = time.time() - t_start
    
    # Calculăm memoria aproximata a listei (obiecte + pointeri)
    memorie_lista_mb = (sys.getsizeof(lista_python) + (N * sys.getsizeof(5))) / (1024 ** 2)
    print(f"  ❌ Listă Python: {memorie_lista_mb:.2f} MB | Timp alocare: {t_lista:.4f} sec")
    
    # Eliberăm memoria listei pentru a nu bloca calculatorul
    del lista_python
    
    # Scenariul 2: NumPy implicit (int64 pe sisteme 64-bit)
    print("\n[Scenariul 2] Alocare NumPy standard (int64)...")
    t_start = time.time()
    arr_int64 = np.ones(N, dtype=np.int64) * 5
    t_int64 = time.time() - t_start
    memorie_int64_mb = arr_int64.nbytes / (1024 ** 2)
    print(f"  ⚠️ NumPy int64:  {memorie_int64_mb:.2f} MB | Timp alocare: {t_int64:.4f} sec")
    
    # Scenariul 3: NumPy optimizat dinamic (int16 - S14 Ex 5)
    print("\n[Scenariul 3] Alocare NumPy optimizat la nivel de micro (int16)...")
    t_start = time.time()
    arr_int16 = np.ones(N, dtype=np.int16) * 5
    t_int16 = time.time() - t_start
    memorie_int16_mb = arr_int16.nbytes / (1024 ** 2)
    print(f"  ✅ NumPy int16:  {memorie_int16_mb:.2f} MB | Timp alocare: {t_int16:.4f} sec")
    
    # 📈 CONCLUZII PENTRU INTERVIU
    print("\n" + "-" * 50)
    print("📊 RAPORT METRICI PENTRU RECRUTOR:")
    print(f"  • Economie RAM prin trecerea de la Listă la int16: ~{((1 - (memorie_int16_mb / memorie_lista_mb)) * 100):.1f}%")
    print(f"  • Reducere RAM strict în NumPy (int64 -> int16):  ~{((1 - (memorie_int16_mb / memorie_int64_mb)) * 100):.1f}%")
    print("-" * 50)

if __name__ == "__main__":
    analizeaza_memoria()