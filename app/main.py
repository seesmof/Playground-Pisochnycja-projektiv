import pandas as pd
import streamlit as st
from statsmodels.tsa.statespace.sarimax import SARIMAX

st.set_page_config(page_title="Прогнозер погоди", layout="wide")
st.title("Прогнозер погоди")

CITIES = {"kyiv": "Київ", "zaporizhzhia": "Запоріжжя", "dnipro": "Дніпро"}
VARS = {
    "temperature_c": "Температура (°C)",
    "humidity_pct": "Вологість (%)",
    "pressure_hpa": "Тиск (гПа)",
}


@st.cache_data(ttl=600)
def load_history(city: str) -> pd.DataFrame:
    return pd.read_csv(
        f"data/{city}.csv", parse_dates=["timestamp"], index_col="timestamp"
    )


@st.cache_data(ttl=600, show_spinner=False)
def run_sarima(series: pd.Series, horizon: int) -> pd.Series:
    train = series.astype(float).iloc[-720:]
    fitted = SARIMAX(
        train,
        order=(1, 1, 0),
        seasonal_order=(1, 0, 0, 24),
        enforce_stationarity=False,
        enforce_invertibility=False,
    ).fit(disp=False, maxiter=50)
    idx = pd.date_range(
        train.index[-1] + pd.Timedelta(hours=1), periods=horizon, freq="h"
    )
    return pd.Series(fitted.forecast(steps=horizon).values, index=idx)


with st.sidebar:
    city = st.selectbox("Місто", CITIES, format_func=CITIES.get)
    var = st.selectbox("Показник", VARS, format_func=VARS.get)
    horizon = st.selectbox(
        "Горизонт прогнозу", [24, 48, 72, 168], format_func=lambda h: f"{h} год"
    )

    hist = load_history(city)
    min_date = (hist.index.min() + pd.Timedelta(days=30)).date()
    max_date = hist.index.max().date()

    date = st.date_input("Початкова дата", max_date, min_date, max_date)
    time = st.time_input("Час", pd.Timestamp("23:00").time(), step=3600)
    predict = st.button("Прогнозувати")

cutoff = pd.Timestamp.combine(date, time)
observable = hist.loc[:cutoff, var]
chart_data = {"Історія (7 днів)": observable.iloc[-168:]}

if predict:
    with st.spinner("Навчання моделі SARIMA…"):
        chart_data[f"Прогноз ({horizon} год)"] = run_sarima(observable, horizon)

st.subheader(f"{CITIES[city]} — {VARS[var]}")
st.line_chart(pd.DataFrame(chart_data))
