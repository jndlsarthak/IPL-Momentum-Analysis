import streamlit as st
import plotly.express as px
from momentum import load_and_process

st.set_page_config(layout="wide")

st.title("🏏 Momentum is a Myth — IPL Analysis")

df = load_and_process()

match_list = df['matchid'].unique()
match_id = st.selectbox("Select Match", match_list)

temp = df[df['matchid'] == match_id]

# -------------------
# MOMENTUM GRAPH
# -------------------
fig = px.line(
    temp,
    x='over',
    y='momentum',
    color='inning',
    markers=True,
    title="Momentum Timeline — Each Over's Impact"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------
# TURNING POINTS
# -------------------
st.subheader("🔥 Top Turning Points in This Match")

turning = temp.sort_values('swing', ascending=False).head(5)

st.dataframe(
    turning[['over','inning','momentum','swing']]
    .rename(columns={
        'over':'Over',
        'inning':'Innings',
        'momentum':'Momentum Score',
        'swing':'Momentum Swing'
    })
)