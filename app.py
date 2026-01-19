import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

st.title("AI-Assisted Household Energy Usage Insight System")

st.write(
    "This tool helps households understand appliance-level electricity consumption "
    "and estimate monthly energy usage for sustainable decision-making."
)

st.header("Enter Appliance Usage Details")

appliance = st.text_input("Appliance Name")
power = st.number_input("Power Rating (Watts)", min_value=0)
hours = st.number_input("Daily Usage (Hours)", min_value=0.0)

data = []

if st.button("Add Appliance"):
    data.append([appliance, power, hours])

if appliance and power and hours:
    df = pd.DataFrame([[appliance, power, hours]],
                      columns=["Appliance", "Power (W)", "Hours"])

    df["Daily Energy (Wh)"] = df["Power (W)"] * df["Hours"]
    df["Monthly Energy (kWh)"] = (df["Daily Energy (Wh)"] * 30) / 1000

    st.subheader("Energy Consumption Summary")
    st.write(df)

    X = df[["Power (W)", "Hours"]]
    y = df["Monthly Energy (kWh)"]

    model = LinearRegression()
    model.fit(X, y)

    prediction = model.predict(X)[0]

    st.subheader("Predicted Monthly Consumption")
    st.write(f"{prediction:.2f} kWh")

    fig, ax = plt.subplots()
    ax.bar(df["Appliance"], df["Monthly Energy (kWh)"])
    ax.set_ylabel("Energy (kWh)")
    ax.set_title("Appliance-wise Energy Consumption")

    st.pyplot(fig)
