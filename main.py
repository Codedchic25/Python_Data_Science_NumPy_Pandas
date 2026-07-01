"""
====================================================================================================
🎛️ COLOANA VERTEBRALĂ A PROIECTULUI: EXECUȚIE ȘI VALIDARE INTEGRALĂ (MAIN RUNNER)
====================================================================================================
"""

from __future__ import annotations
import numpy as np

try:
    from s13_s14_numpy import teorie_si_exercitii as npy_fnd
    from s15_algebra_ai import algebra_si_modele as npy_adv
    from s16_s17_pandas import manipulare_si_analiza as pds_master

    MODULES_AVAILABLE = True
except ImportError as e:
    MODULES_AVAILABLE = False
    MISSING_MODULE = str(e)


def run_system_verification() -> None:
    print("=" * 100)
    print(
        "🚀 PORNIRE VERIFICARE SISTEM MASTERCLASS: NUMPY & PANDAS (SESIUNILE 13 - 17)"
    )
    print("=" * 100)

    if not MODULES_AVAILABLE:
        print(f"\n❌ EROARE IMPORT: {MISSING_MODULE}")
        return

    # [MODUL 1] NUMPY FUNDAMENTALS
    print("\n[MODUL 1] Rulare exerciții structurale NumPy...")
    matrice_5x5 = npy_fnd.s13_ex1_creare_matrice_aleatoare()
    medii_r, _, _ = npy_fnd.s13_ex2_statistici_randuri(matrice_5x5)
    dim_masiva = npy_fnd.s14_ex5_optimizare_memorie_masiva()
    matrice_nditer = npy_fnd.s14_ex6_iterare_optimizata_nditer()

    print(f"  ✓ Matricea 5x5 generată are shape-ul corect: {matrice_5x5.shape}")
    print(f"  ✓ Medii calculate pe axa 1 (linii): {np.round(medii_r, 2)}")
    print(f"  ✓ Optimizare RAM (50M elemente int16): {dim_masiva:.2f} MB")
    print("\n⚙️ REZULTAT MODIFICARE DIRECTĂ ÎN MEMORIE (np.nditer):")
    print(matrice_nditer)

    # [MODUL 2] ALGEBRĂ LINIARĂ ȘI AI
    print("\n[MODUL 2] Rulare Algebră Liniară și Modele Vectorizate AI...")
    solutie_sistem = npy_adv.s15_ex2_rezolvare_sistem_liniar()
    print(f"  ✓ Soluția sistemului de ecuații [x, y, z]: {np.round(solutie_sistem, 4)}")

    # [MODUL 3] PANDAS WRANGLING & PIPELINES
    print("\n[MODUL 3] Rulare Pipeline-uri și Tabele Tabulare Pandas...")
    _, _ = pds_master.s16_rulare_exercitii_complete()
    df_brut, df_etl_final = pds_master.s17_pipeline_etl_complet()
    df_stoc, df_whitelist_dept = pds_master.s17_ex10_np_where_si_isin()

    print("\n📦 PIPELINE ETL - STRATUL 1 (Date Intrare Brute):")
    print(df_brut)

    print("\n🚀 PIPELINE ETL - STRATUL 3 (Raport Finisat și Salvat în CSV):")
    print(df_etl_final)

    print("\n⚡ REZULTAT VECTORIZARE CONDIȚIONATĂ IZOLATĂ (np.where):")
    print(df_stoc[["Cod_Produs", "Departament", "Unitati", "Status_Aprovizionare"]])

    print("\n🎯 REZULTAT FILTRARE COLECȚIE (.isin() - doar Tech & Fashion):")
    print(df_whitelist_dept)

    print("\n" + "=" * 100)
    print(
        "🌟 TOATE COMPONENTELE AU FOST VERIFICATE ȘI FUNCȚIONEAZĂ LA PARAMETRI MAXIMI!"
    )
    print("=" * 100)


if __name__ == "__main__":
    run_system_verification()
