
import streamlit as st
from src import magazyn

st.set_page_config(
    page_title="System Magazynowy",
    page_icon="📦",
    layout="centered"
)

st.title("📦 Prosty System Magazynowy")
st.write(
    "Aplikacja do zarządzania stanem magazynowym. "
    "Możesz przyjmować i wydawać towary."
)

if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

with st.form("operacja_magazynowa"):
    st.subheader("Wprowadź operację")

    lista_towarow = sorted(
        st.session_state["towary"]["nazwa"].tolist()
    )

    wybor = st.radio(
        "Typ wyboru towaru:",
        ["Wybierz z listy", "Wpisz nowy towar"],
        horizontal=True
    )

    if wybor == "Wybierz z listy":
        nazwa_towaru = st.selectbox("Towar:", lista_towarow)
    else:
        nazwa_towaru = st.text_input("Nazwa towaru:")

    ilosc = st.number_input(
        "Ilość:",
        min_value=1,
        value=1,
        step=1
    )

    operacja = st.selectbox(
        "Typ operacji:",
        ["Przyjęcie", "Wydanie"]
    )

    zatwierdz = st.form_submit_button("Zatwierdź operację")

if zatwierdz:
    if not nazwa_towaru.strip():
        st.error("Nazwa towaru nie może być pusta!")
    else:
        try:
            df = st.session_state["towary"]

            if operacja == "Przyjęcie":
                st.session_state["towary"] = magazyn.przyjecie(
                    df, nazwa_towaru, ilosc
                )
                st.success(
                    f"Pomyślnie przyjęto {ilosc} szt. "
                    f"towaru: {nazwa_towaru}"
                )

            else:
                st.session_state["towary"] = magazyn.wydanie(
                    df, nazwa_towaru, ilosc
                )
                st.success(
                    f"Pomyślnie wydano {ilosc} szt. "
                    f"towaru: {nazwa_towaru}"
                )

        except ValueError as e:
            st.error(f"❌ Błąd operacji: {e}")

st.subheader("Aktualny stan magazynu")

st.dataframe(
    st.session_state["towary"],
    use_container_width=True,
    hide_index=True
)
