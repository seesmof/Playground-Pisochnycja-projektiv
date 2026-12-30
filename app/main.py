import streamlit as st

st.set_page_config(page_title="Калькулятор віку", page_icon="🎂")


def calculate_age() -> int:
    date = st.session_state.date_input
    year, month, day = date.strftime("%Y.%m.%d").split(".")
    print(year, month, day)


st.date_input(label="Дата вашого народження", key="date_input")

st.write("Ваш вік:", calculate_age())
