import datetime as dt
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestRegressor

FEATURES = ["yr", "mnth", "hr", "holiday", "weekday", "workingday",
            "season", "weathersit", "temp", "hum", "windspeed"]

@st.cache_resource
def train():
    df = pd.read_csv("hour.csv")
    model = RandomForestRegressor(n_estimators=60, min_samples_leaf=2, random_state=42)
    return model.fit(df[FEATURES], df["cnt"])

st.title("🚲 Bike Rental Predictor")
st.write("Choose the day and weather to estimate rentals for one hour.")

date = st.date_input("Date", dt.date(2012, 6, 15),
                     min_value=dt.date(2011, 1, 1), max_value=dt.date(2012, 12, 31))
hour = st.slider("Hour of day (0 = midnight)", 0, 23, 8)
holiday = st.checkbox("It is a public holiday")
weather = st.selectbox("Weather", ["Clear", "Mist or cloudy", "Light rain or snow", "Heavy rain or snow"])
temp = st.slider("Temperature (°C)", -8, 39, 22)
hum = st.slider("Humidity (%)", 0, 100, 60)
wind = st.slider("Wind speed (km/h)", 0, 57, 12)

# Same codes and scaling as the dataset
md = (date.month, date.day)
season = 1 if md >= (12, 21) or md < (3, 21) else 2 if md < (6, 21) else 3 if md < (9, 23) else 4
weekday = (date.weekday() + 1) % 7  # 0 = Sunday
row = pd.DataFrame([[date.year - 2011, date.month, hour, int(holiday), weekday,
                     int(weekday not in (0, 6) and not holiday), season,
                     ["Clear", "Mist or cloudy", "Light rain or snow", "Heavy rain or snow"].index(weather) + 1,
                     (temp + 8) / 47, hum / 100, wind / 67]], columns=FEATURES)

if st.button("Predict"):
    with st.spinner("Working..."):
        result = train().predict(row)[0]
    st.success(f"About {result:.0f} bikes would be rented in that hour.")
