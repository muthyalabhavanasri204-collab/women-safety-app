import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open("model.pkl", "rb"))

st.title("Women Safety Predictor with Map")

# Inputs
lat = st.number_input("Latitude", value=17.3850)
lon = st.number_input("Longitude", value=78.4867)
time = st.slider("Time (0-23)", 0, 23)
area = st.selectbox("Area Type", ["Isolated", "Public"])
crime = st.slider("Crime Rate", 1, 10)
lighting = st.slider("Lighting", 1, 10)

area_val = 0 if area == "Isolated" else 1

# Prediction
if st.button("Check Safety"):
    result = model.predict([[lat, lon, time, area_val, crime, lighting]])

    # Show result
    if result[0] == 1:
        st.success("Safe Area ✅")
    else:
        st.error("Unsafe Area ⚠️")

    # Show map
    map_data = pd.DataFrame({
        "lat": [lat],
        "lon": [lon]
    })

    st.map(map_data)