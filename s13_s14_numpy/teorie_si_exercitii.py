import numpy as np


def s13_ex1_creare_matrice_aleatoare():
    return np.random.randint(1, 101, size=(5, 5))


def s13_ex2_statistici_randuri(matrice):
    medii = np.mean(matrice, axis=1)
    maxime = np.max(matrice, axis=1)
    minime = np.min(matrice, axis=1)
    return medii, maxime, minime


def s13_ex3_normalizare_vector(arr):
    media = np.mean(arr)
    deviatia = np.std(arr)
    if deviatia == 0:
        return np.zeros_like(arr, dtype=float)
    return (arr - media) / deviatia


def s14_ex1_filtrare_miliard_divizibil_7():
    date = np.random.randint(1, 1000000, size=1000000)
    masca = date % 7 == 0
    return np.sum(date[masca])


def s14_ex5_optimizare_memorie_masiva():
    date_eficiente = np.ones(50000000, dtype=np.int16) * 5
    return date_eficiente.nbytes / (1024**2)


def s14_ex6_iterare_optimizata_nditer():
    vals = [int(x) for x in "10,20,30,40,55,60,70,80,95".split(",")]
    matrice = np.array(vals).reshape(3, 3)
    with np.nditer(matrice, op_flags=["readwrite"]) as it:
        for x in it:
            if x > 50:
                x[...] = x * 2
    return matrice
