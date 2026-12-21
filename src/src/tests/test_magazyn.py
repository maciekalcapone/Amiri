
import pytest
from src import magazyn


def test_generowanie_towarow():
    df = magazyn.generuj_towary(seed=42)

    assert len(df) == 8
    assert list(df.columns) == ["nazwa", "liczba"]


def test_przyjecie_nowego_towaru():
    df = magazyn.generuj_towary()

    wynik = magazyn.przyjecie(df, "Kalkulator", 15)

    assert wynik.iloc[-1]["nazwa"] == "Kalkulator"
    assert wynik.iloc[-1]["liczba"] == 15


def test_przyjecie_istniejacego_towaru():
    df = magazyn.generuj_towary()

    nazwa = df.iloc[0]["nazwa"]
    stan = df.iloc[0]["liczba"]

    wynik = magazyn.przyjecie(df, nazwa, 10)

    assert wynik.iloc[0]["liczba"] == stan + 10


def test_wydanie_towaru():
    df = magazyn.generuj_towary()

    nazwa = df.iloc[0]["nazwa"]
    stan = df.iloc[0]["liczba"]

    wynik = magazyn.wydanie(df, nazwa, 5)

    assert wynik.iloc[0]["liczba"] == stan - 5


def test_wydanie_nieistniejacego_towaru():
    df = magazyn.generuj_towary()

    with pytest.raises(ValueError):
        magazyn.wydanie(df, "Dron dostawczy", 1)


def test_wydanie_zbyt_duzej_ilosci():
    df = magazyn.generuj_towary()

    nazwa = df.iloc[0]["nazwa"]
    stan = df.iloc[0]["liczba"]

    with pytest.raises(ValueError):
        magazyn.wydanie(df, nazwa, stan + 100)


def test_wydanie_do_zera():
    df = magazyn.generuj_towary()

    nazwa = df.iloc[0]["nazwa"]
    stan = df.iloc[0]["liczba"]

    wynik = magazyn.wydanie(df, nazwa, stan)

    assert wynik.iloc[0]["liczba"] == 0
