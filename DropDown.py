import streamlit as st
dropdown=st.selectbox(
    "choose a letter",
    ("A", "B", "C", "D", "F"),
)
st.write("you recieved an: ", dropdown)