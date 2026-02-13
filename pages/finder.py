from tracemalloc import start
import streamlit as st
import pandas as pd
import os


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

st.logo('logo.png', size='large')

home_button = st.button(label='Home')
if home_button:
    st.switch_page('app.py')

st.title('Keeper Finder')
st.write('Browse our directory of keepers in your area')
st.write('---')

#-------------------------------------------------------------------------------------------

#data
df = pd.read_csv('keeper_directory.csv')
df['rating_map'] = df['rating'] * 100

#filter options
cities = sorted(list(df.city.unique()))
skill_level = sorted(list(df.skill_level.unique()))
highest_play = sorted(list(df.highest_play.unique()))

#filters
col1, col2, col3, col4 = st.columns(4, gap='medium')
select_city = col1.selectbox('City', cities)
select_skill_level = col2.pills('Skill Level', skill_level, selection_mode='multi', default=['Beginner', 'Intermediate'])
select_highest_play = col3.pills('Highest Play', highest_play, selection_mode='multi', default=['High School', 'Club'])
select_rating = col4.slider('Player Rating', min_value=0.0, max_value=5.0, step=0.25, value=3.0)

#filtered data
def filter_output(df, select_city, select_skill_level, select_highest_play, select_rating):
    df_output = df[
        (df['city'] == select_city) & 
        (df['skill_level'].isin(select_skill_level)) &
        (df['highest_play'].isin(select_highest_play)) & 
        (df['rating'] >= select_rating)
        ]

    return(df_output)

st.write('---')

df_output = filter_output(df, select_city, select_skill_level, select_highest_play, select_rating)

#-------------------------------------------------------------------------------------------

#output
tab1, tab2 = st.tabs(["Data", "Map"])
tab1.write(df_output)
tab2.map(data=df_output, latitude='None', longitude='None', size='rating_map', zoom=10,
height=500, use_container_width=True)

#-------------------------------------------------------------------------------------------
