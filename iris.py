import pickle
import streamlit as st

m=pickle.load(open("iris.pkl","rb"))

def mydeploy():
    st.title("Iris Prediction")
    SL=st.number_input("Enter the Value of SL")
    SW=st.number_input("Enter the Value of SW")
    PL=st.number_input("Enter the Value of PL")
    PW=st.number_input("Enter the Value of PW")
    pred=st.button("Predict")

    if pred:
        x=m.predict([[SL,SW,PL,PW]])
        st.write("The Species of Iris is :",x[0])








mydeploy()