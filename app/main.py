from datetime import datetime, date
from dateutil.relativedelta import relativedelta
import streamlit as st

st.set_page_config(page_title="Калькулятор віку", page_icon="🎂")


def calculate_age() -> int:
    date = st.session_state.date_input
    year, month, day = date.strftime("%Y.%m.%d").split(".")
    delta = relativedelta(datetime.today(), date)
    return f"{delta.years} років, {delta.months} місяців, {delta.days} днів."


st.date_input(
    label="Дата вашого народження",
    key="date_input",
    min_value=date(year=1900, month=1, day=1),
)

st.write("Ваш вік:", calculate_age())

print(date(year=1900, month=1, day=1).strftime("%Y.%m.%d"))
