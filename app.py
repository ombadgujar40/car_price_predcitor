import streamlit as st
import pickle
import pandas as pd
import numpy as np
import math
pipe = pickle.load(open("LinearRegressionModel.pkl","rb"))
companies = ['Maruti', 'Hyundai', 'Mahindra', 'Tata', 'Honda', 'luxury_cars', 'Toyota', 'Chevrolet', 'Renault', 'Ford', 'Volkswagen', 'raer_cars', 'Skoda', 'Audi']
fuels = ['Petrol', 'Diesel', 'LPG']
st.text("Car price predcitor")
cols = ["company", "year", "kms_driven", "fuel_type"]

cols[0] = st.selectbox(label=cols[0], options=companies)
cols[1] = st.number_input(cols[1])
cols[2] = st.number_input(cols[2])
cols[3] = st.selectbox(cols[3], options=fuels)


btn = st.button("Predict car Price")

if btn:
    prediction= pipe.predict(pd.DataFrame(columns=['company', 'year', 'kms_driven', 'fuel_type'],
                              data=np.array(cols).reshape(1, 4)))
    st.text(math.floor(prediction[0]))

