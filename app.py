import pandas as pd
import os
import streamlit as st

#-------------------------------------------------------------------------------------------

st.html("""
<style>
    .stMainBlockContainer {
        max-width: 70rem;
    }
</style>
""")

st.markdown(
    """
    <style>
        [data-testid="stSidebar"] {
            display: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

#-------------------------------------------------------------------------------------------

st.image('logo.png', width=150)

tab1, tab2 = st.tabs(["Find a Keeper", "Register as a Keeper"])
st.write()

with tab1:

    col1, col2 = tab1.columns([1,1], gap='large')
    
    col2.image('home_page_find.png', width=500)
    col1.write('')
    col1.write('')
    col1.write('')
    col1.title('Never Play Without a Goalie Again')
    col1.write('')
    col1.write('#### Get matched with goalies based on skill, distance, and availability.')
    col1.write('')
    col1.write('')
    submit_finder = col1.button('Find a Keeper Now', use_container_width=False, type='primary')
    if submit_finder:
        st.switch_page('pages/finder.py')

with tab2:

    col1, col2 = tab2.columns([1,1], gap='large')

    col2.image('home_page_register.png', width=500)
    col1.write('')
    col1.write('')
    col1.write('')
    col1.title('Get Discovered. Get Booked. Get Playing.')
    col1.write('')
    col1.write('#### Join our network of goalies and get connected to local games in your area.')
    col1.write('')
    col1.write('')
    submit_register = col1.button('Register as a Keeper', use_container_width=False, type='primary', )
    if submit_register:
        st.switch_page('pages/register.py')


