import random
import pandas as pd


def generuj_towary(seed: int = 42) -> pd.DataFrame:
    """Generuje początkową tabelę z towarami."""
    rng = random.Random(seed)

    przykladowe_nazwy = [
        "Segregator A4",
        "Długopis niebieski",
        "Papier ksero A4",
        "Zszywacz biurowy",
        "Nożyczki biurowe",
        "Zakreślacz żółty",
        "Notes samoprzylepny",
        "Teczka z gumką"
    ]

    dane = []

    for nazwa in przykladowe_nazwy:
        liczba = rng.randint(10, 100)
        dane.append({
            "nazwa": nazwa,
            "liczba": liczba
        })

    return pd.DataFrame(dane, columns=["nazwa", "liczba"])


def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """Przyjmuje towar do magazynu."""

    nazwa_strip = nazwa.strip()

    if not nazwa_strip:
        raise ValueError("Nazwa towaru nie może być pusta.")

    if n <= 0:
        raise ValueError(
            "Ilość przyjmowanego towaru musi być większa od zera."
        )

    df_copy = df.copy()

    maska = (
        df_copy["nazwa"].str.casefold()
        == nazwa_strip.casefold()
    )

    if maska.any():
        idx = df_copy[maska].index[0]
        df_copy.loc[idx, "liczba"] += n
    else:
        nowy_wiersz = pd.DataFrame([{
            "nazwa": nazwa_strip,
            "liczba": n
        }])

        df_copy = pd.concat(
            [df_copy, nowy_wiersz],
            ignore_index=True
        )

    return df_copy


def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """Wydaje towar z magazynu."""

    nazwa_strip = nazwa.strip()

    if not nazwa_strip:
        raise ValueError("Nazwa towaru nie może być pusta.")

    if n <= 0:
        raise ValueError(
            "Ilość wydawanego towaru musi być większa od zera."
        )

    df_copy = df.copy()

    maska = (
        df_copy["nazwa"].str.casefold()
        == nazwa_strip.casefold()
    )

    if not maska.any():
        raise ValueError(
            f"Brak towaru '{nazwa_strip}' w magazynie!"
        )

    idx = df_copy[maska].index[0]
    obecna_ilosc = df_copy.loc[idx, "liczba"]

    if obecna_ilosc < n:
        raise ValueError(
            f"Niewystarczająca ilość towaru '{nazwa_strip}'. "
            f"Dostępne: {obecna_ilosc}, żądano: {n}."
        )

    df_copy.loc[idx, "liczba"] = obecna_ilosc - n

    return df_copy
