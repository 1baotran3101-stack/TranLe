import streamlit as st
import pandas as pd

# Initialize session state for the table
def init_table():
    if 'df' not in st.session_state:
        st.session_state.df = pd.DataFrame({
            'First Name': [],
            'Last Name': []
        })

init_table()

# Input fields for first name and last name
first_name = st.text_input('First Name')
last_name = st.text_input('Last Name')

# Button to add entry to the table
if st.button('Add to Table'):
    if first_name and last_name:
        st.session_state.df = pd.concat([
            st.session_state.df,
            pd.DataFrame({'First Name': [first_name], 'Last Name': [last_name]})
        ], ignore_index=True)

st.title('Simple Table Example')
st.dataframe(st.session_state.df)