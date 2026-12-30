import streamlit as st

st.set_page_config(page_title="Калькулятор віку", page_icon="🎂")

st.date_input(label="Дата вашого народження", key="date_input")

print(st.session_state.date_input.strftime("%d.%m.%Y"))
