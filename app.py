import streamlit as st
from checker import check_sql

st.title("AI SQL Assistant")

query = st.text_area("Enter SQL Query")

if st.button("Check Query"):
    result = check_sql(query)
    st.write(result)