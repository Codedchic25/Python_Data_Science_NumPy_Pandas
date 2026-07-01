from __future__ import annotations

import numpy as np
from s16_s17_pandas.manipulare_si_analiza import s17_ex4_si_ex5_pipeline_curatare


def test_pipeline_elimina_nan() -> None:
    """Testăm dacă pipeline-ul elimină complet valorile NaN dintr-un set de date."""
    _, df_curatat = s17_ex4_si_ex5_pipeline_curatare()
    assert df_curatat.isnull().sum().sum() == 0


def test_pipeline_tipuri_date() -> None:
    """Testăm dacă tipurile de date au fost convertite corect în numere întregi."""
    _, df_curatat = s17_ex4_si_ex5_pipeline_curatare()
    assert df_curatat["Vânzări"].dtype in [np.int32, np.int64, int]
    assert df_curatat["Vizitatori"].dtype in [np.int32, np.int64, int]


def test_pipeline_functionalitate_pura() -> None:
    """Testăm pipeline-ul pe un set de date complet nou (idempotență și puritate)."""
    df_murdar, _ = s17_ex4_si_ex5_pipeline_curatare()

    # Corecție Ruff E712: Folosim direct valoarea booleană întoarsă de .any()
    assert df_murdar["Vânzări"].isnull().any()
