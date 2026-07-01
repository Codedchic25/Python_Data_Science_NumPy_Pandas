import pandas as pd
import numpy as np


def s16_rulare_exercitii_complete():
    stoc_cifre = [int(x) for x in "15,30,8,12,50".split(",")]
    date_produse = {
        "Produs": ["Tastatură", "Mouse", "Monitor", "Căști", "Cablu HDMI"],
        "Preț": [45.0, 25.0, 650.0, 120.0, 15.0],
        "Stoc": stoc_cifre,
    }
    df = pd.DataFrame(date_produse)
    produse_scumpe = df[df["Preț"] > 50]
    df_sortat = df.sort_values(by="Preț", ascending=False)
    df_sortat["TVA"] = df_sortat["Preț"] * 0.19
    try:
        df_sortat.to_excel("output_produse.xlsx", index=False)
    except Exception:
        df_sortat.to_csv("output_produse.csv", index=False)
    return df_sortat, produse_scumpe


def s17_ex1_si_ex2_serii_temporale():
    date_index = pd.date_range(start="2026-01-01", end="2026-01-31", freq="D")
    df_temporal = pd.DataFrame(
        {"Valoare": np.random.randint(100, 500, size=len(date_index))}, index=date_index
    )
    saptamana_filtrata = df_temporal.loc["2026-01-07":"2026-01-14"]
    return df_temporal, saptamana_filtrata


def s17_ex3_pivot_table_vânzări():
    vanzari_cifre = [int(x) for x in "1000,900,850,1200,1100,1050,1050,1150".split(",")]
    date_vanzari = {
        "Oraș": [
            "București",
            "Cluj",
            "Iași",
            "București",
            "Cluj",
            "Iași",
            "București",
            "Cluj",
        ],
        "Produs": [
            "Laptop",
            "Laptop",
            "Laptop",
            "Telefon",
            "Telefon",
            "Telefon",
            "Laptop",
            "Telefon",
        ],
        "Vânzări": vanzari_cifre,
    }
    df = pd.DataFrame(date_vanzari)
    return df.pivot_table(
        values="Vânzări", index="Oraș", columns="Produs", aggfunc="mean"
    )


def s17_ex4_si_ex5_pipeline_curatare():
    df_murdar = pd.DataFrame(
        {
            "Magazin": ["M1", "M2", "M3", "M4"],
            "Vânzări": [2500, np.nan, 4100, np.nan],
            "Vizitatori": [100, 85, np.nan, 120],
        }
    )

    def pipeline_procesare_date(dataframe):
        df_lucru = dataframe.copy()
        df_lucru["Vânzări"] = df_lucru["Vânzări"].fillna(df_lucru["Vânzări"].mean())
        df_lucru = df_lucru.dropna()
        df_lucru["Vânzări"] = df_lucru["Vânzări"].astype(int)
        df_lucru["Vizitatori"] = df_lucru["Vizitatori"].astype(int)
        return df_lucru

    return df_murdar, pipeline_procesare_date(df_murdar)


def s17_ex6_groupby_si_agregare_multipla():
    venit_cifre = [int(x) for x in "5000,3000,7000,4000,6000,4500,2000,3500".split(",")]
    profit_cifre = [int(x) for x in "1500,800,2000,1100,1700,1200,400,900".split(",")]
    date_tranzactii = {
        "Magazin": ["M1", "M1", "M2", "M2", "M3", "M1", "M3", "M2"],
        "Categorie": [
            "Tech",
            "Fashion",
            "Tech",
            "Tech",
            "Fashion",
            "Tech",
            "Tech",
            "Fashion",
        ],
        "Venit": venit_cifre,
        "Profit": profit_cifre,
    }
    df_vanzari = pd.DataFrame(date_tranzactii)
    df_agregat = (
        df_vanzari.groupby("Magazin")
        .agg({"Venit": "sum", "Profit": "mean"})
        .rename(columns={"Venit": "Total_Venit", "Profit": "Medie_Profit"})
    )
    return df_vanzari, df_agregat


def s17_ex7_jonctiuni_tabele(df_stanga):
    date_magazine_meta = {
        "Magazin": ["M1", "M2", "M3", "M5"],
        "Regiune": ["Nord", "Sud", "Centru", "Vest"],
        "Manager": ["Popescu", "Ionescu", "Vasilescu", "Radu"],
    }
    df_meta = pd.DataFrame(date_magazine_meta)
    return pd.merge(df_stanga, df_meta, on="Magazin", how="left")


def s17_ex8_filtrare_si_merge_chei_multiple():
    units = [int(x) for x in "45,12,35,18,50".split(",")]
    targets = [int(x) for x in "40,15,30,20,40".split(",")]
    df_tranzactii = pd.DataFrame(
        {
            "Magazin": ["M1", "M1", "M2", "M2", "M3"],
            "Categorie": ["Tech", "Fashion", "Tech", "Fashion", "Tech"],
            "Unitati_Vandute": units,
        }
    )
    df_targete = pd.DataFrame(
        {
            "Magazin": ["M1", "M1", "M2", "M2", "M3"],
            "Categorie": ["Tech", "Fashion", "Tech", "Fashion", "Tech"],
            "Target_Unitati": targets,
            "Manager": ["Popescu", "Popescu", "Ionescu", "Ionescu", "Vasilescu"],
        }
    )
    df_imbinat = pd.merge(
        df_tranzactii, df_targete, on=["Magazin", "Categorie"], how="inner"
    )
    masca = (df_imbinat["Unitati_Vandute"] > df_imbinat["Target_Unitati"]) & ~(
        df_imbinat["Manager"] == "Popescu"
    )
    return df_imbinat[masca]


def s17_ex9_transformari_lambda_si_apply():
    venit_vals = [int(x) for x in "12000,8000,15000".split(",")]
    df_clienti = pd.DataFrame(
        {
            "Nume_Raw": ["  ion popescu ", "ANA IONESCU  ", " vasilescu George "],
            "Venit": venit_vals,
            "Profit": [1500, -200, 4500],
        }
    )
    df_clienti["Nume_Curat"] = df_clienti["Nume_Raw"].apply(
        lambda text: text.strip().title()
    )
    df_clienti["Segment_Client"] = df_clienti.apply(
        lambda rand: (
            "Risc"
            if rand["Profit"] < 0
            else ("VIP" if rand["Venit"] > 10000 else "Standard")
        ),
        axis=1,
    )
    return df_clienti


def s17_ex10_np_where_si_isin():
    # Protecție text string pentru cifre separate prin virgulă
    unitati_vals = [int(x) for x in "5,25,3,40,12".split(",")]
    df_stoc = pd.DataFrame(
        {
            "Cod_Produs": ["P1", "P2", "P3", "P4", "P5"],
            "Departament": ["Tech", "Fashion", "Home", "Tech", "Office"],
            "Unitati": unitati_vals,
        }
    )
    df_stoc["Status_Aprovizionare"] = np.where(
        df_stoc["Unitati"] < 10, "Reaprovizionare Criticală", "Stoc Optim"
    )
    departamente_cheie = ["Tech", "Fashion"]
    df_filtrat = df_stoc[df_stoc["Departament"].isin(departamente_cheie)]
    return df_stoc, df_filtrat


def s17_ex11_query_si_str_accessor():
    # Protecție text string pentru cifre separate prin virgulă
    vanzari_vals = [int(x) for x in "1500,800,3200,450,2100".split(",")]
    vechime_vals = [int(x) for x in "5,2,4,1,3".split(",")]
    df_ecom = pd.DataFrame(
        {
            "Cod_Tranzactie": [
                "TX_101",
                "TX_202_REFUND",
                "TX_303",
                "TX_404_REFUND",
                "TX_505",
            ],
            "Client": [
                "Alice Pop",
                "Bob Ionescu",
                "Charlie Vasilescu",
                "David Popescu",
                "Elena Radu",
            ],
            "Vânzări": vanzari_vals,
            "Vechime_Ani": vechime_vals,
        }
    )
    limita_vanzari = 1000  # noqa: F841
    df_valoroase = df_ecom.query("Vânzări > @limita_vanzari and Vechime_Ani >= 3")
    masca_refund = df_ecom["Cod_Tranzactie"].str.contains(
        "REFUND", case=False, na=False
    )
    df_refunduri = df_ecom[masca_refund]
    return df_valoroase, df_refunduri


def s17_pipeline_etl_complet():
    date_brute = {
        "ID_Tranzactie": ["T1", "T2", "T3", "T4", "T5"],
        "Client_Nume": ["  Vasile ", "ana maria", "Gheorghe  ", "MARIA", "  ioan  "],
        "Regiune": ["Nord", "Sud", "Est", "Vest", "Nord"],
        "Valoare_Bruta": [5500, 1200, np.nan, 8900, 450],
    }
    df_raw = pd.DataFrame(date_brute)
    df_clean = df_raw.copy()
    mediana_valori = df_clean["Valoare_Bruta"].median()
    df_clean["Valoare_Bruta"] = df_clean["Valoare_Bruta"].fillna(mediana_valori)
    df_clean["Client_Nume"] = df_clean["Client_Nume"].apply(lambda n: n.strip().title())
    regiuni_tinta = ["Nord", "Sud", "Vest"]
    df_clean = df_clean[df_clean["Regiune"].isin(regiuni_tinta)]
    df_clean["Nivel_Risc"] = np.where(
        df_clean["Valoare_Bruta"] > 5000, "Risc Ridicat", "Risc Scăzut"
    )
    df_clean.to_csv("raport_tranzactii_final.csv", index=False)
    return df_raw, df_clean
