"""
================================================================================
NUMPY REFERENCE
================================================================================

Acest fișier reprezintă documentația practică pentru toate conceptele NumPy
studiate în cadrul proiectului.

Structură repetată pentru fiecare concept:
    1. Definiție
    2. Explicație intuitivă
    3. Explicație tehnică
    4. Exemple
    5. Cazuri reale din industrie
    6. Greșeli frecvente
    7. Întrebări de interviu
    8. Exerciții

Concept curent:
    ndarray
"""

from __future__ import annotations

import numpy as np


def ndarray_intro() -> None:
    """
    Demonstrează utilizarea de bază a unui ndarray.

    Returns
    -------
    None

    Example
    -------
    >>> ndarray_intro()
    [10 20 30 40]
    Shape: (4,)
    Dtype: int64
    """

    # Crearea unui vector simplu din listă
    vector = np.array([10, 20, 30, 40])

    print("Elementele array-ului:")
    print(vector)
    print(f"Forma (Shape): {vector.shape}")
    print(f"Tipul datelor (Dtype): {vector.dtype}")


if __name__ == "__main__":
    print("--- Rulare Modul NumPy Intro ---")
    ndarray_intro()

# ====================================================================================================
# 🧠 EXTENSIE PROIECT: EXERCIȚII AVANSATE (SESIUNEA 13 & 14)
# ====================================================================================================

def s13_ex1_creare_matrice_aleatoare() -> np.ndarray:
    """Creează un array 2D de 5x5 plin cu numere aleatoare între 1 și 100."""
    return np.random.randint(1, 101, size=(5, 5))


def s13_ex2_statistici_randuri(matrice: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Calculează media, maximul și minimul fiecărui rând dintr-o matrice (axis=1)."""
    medii = np.mean(matrice, axis=1)
    maxime = np.max(matrice, axis=1)
    minime = np.min(matrice, axis=1)
    return medii, maxime, minime


def s13_ex3_normalizare_vector(arr: np.ndarray) -> np.ndarray:
    """Normalizează un vector folosind formula standard: (x - mean) / std."""
    media = np.mean(arr)
    deviatia = np.std(arr)
    if deviatia == 0:
        return np.zeros_like(arr, dtype=float)
    return (arr - media) / deviatia


def s14_ex1_filtrare_miliard_divizibil_7() -> np.int64:
    """Generare 1 milion de numere aleatoare și calcul sumă doar pentru cele divizibile cu 7."""
    date = np.random.randint(1, 1000000, size=1000000)
    masca = (date % 7 == 0)
    return np.sum(date[masca])


def s14_ex5_optimizare_memorie_masiva() -> float:
    """Stochează 50 mil de numere pe 16 biți și calculează dimensiunea în Megabytes."""
    date_eficiente = np.ones(50000000, dtype=np.int16) * 5
    return date_eficiente.nbytes / (1024 ** 2)


if __name__ == "__main__":
    print("\n--- Rulare Modul NumPy Avansat ---")
    m = s13_ex1_creare_matrice_aleatoare()
    print("Matrice 5x5 Aleatoare:\n", m)
    
    medii, _, _ = s13_ex2_statistici_randuri(m)
    print("\nMedii pe rânduri (axis=1):", medii)
    
    dimensiune_mb = s14_ex5_optimizare_memorie_masiva()
    print(f"\nMemorie ocupată de 50 de milioane de elemente (int16): {dimensiune_mb:.2f} MB")
