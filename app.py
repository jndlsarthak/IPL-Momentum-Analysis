import streamlit as st
import plotly.express as px
import pandas as pd
from momentum import process_data, create_match_labels

st.set_page_config(layout="wide")

st.title("🏏 Momentum is a Myth — IPL Analysis")

# LOAD DATA
df = process_data()
df = create_match_labels(df)

 
# SELECT SEASON
 
seasons = sorted(df['season'].dropna().unique())
selected_season = st.selectbox("Select Season", seasons)

season_df = df[df['season'] == selected_season]

 
# SELECT MATCH 
matches = season_df[['matchid','match_label']].drop_duplicates()

selected_match_label = st.selectbox(
    "Select Match",
    matches['match_label']
)

match_id = matches[
    matches['match_label'] == selected_match_label
]['matchid'].values[0]


# FILTER MATCH
temp = df[df['matchid'] == match_id]
teams = temp['batting_team'].unique()

if len(teams) == 2:
    teamA, teamB = teams
else:
    teamA, teamB = "Team A", "Team B"
match_info = temp.iloc[0]

winner = match_info.get('winner', 'Unknown')
toss_winner = match_info.get('toss_winner', 'Unknown')
toss_decision = match_info.get('toss_decision', 'Unknown')

st.subheader(selected_match_label)

st.markdown(f"""
### 🏆 Match Summary

- **Match:** {teamA} vs {teamB}
- **Winner:** {winner}
- **Toss:** {toss_winner} won the toss and chose to **{toss_decision}**
""")

# MOMENTUM GRAPH

fig = px.line(
    temp,
    x='over',
    y='momentum',
    color='inning',
    markers=True,
    title="A Few Overs Decide the Match"
)

st.plotly_chart(fig, use_container_width=True)

 
# TURNING POINTS 
st.subheader("🔥 Key Turning Points")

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

st.info("💡 Insight: Matches are decided by moments, not momentum.")
# MATCH INSIGHTS
st.subheader("🧠 What Happened in This Match?")

top3 = temp.nlargest(3, 'momentum')
impact_share = top3['momentum'].sum() / temp['momentum'].sum()

top_over = temp.loc[temp['momentum'].idxmax()]
top_swing = temp.loc[temp['swing'].idxmax()]

volatility = temp['momentum'].std()

st.markdown(f"""
### 🔥 Key Takeaways

- **{impact_share:.0%} of the match was decided in just 3 overs**
- The biggest impact came in **Over {int(top_over['over']) + 1}**
- The sharpest swing happened in **Over {int(top_swing['over']) + 1}**
- Match volatility: **{volatility:.2f}** → {'Highly unpredictable' if volatility > 10 else 'Moderate'}

### 🧠 Interpretation

This match was shaped by **short bursts, not steady control**.

Momentum existed — but only in **critical moments**.
""")

st.markdown("### ⚔️ Momentum vs Reality")

# get team per innings (IMPORTANT FIX)
innings_teams = (
    temp.groupby('inning')['batting_team']
    .first()
    .to_dict()
)

# total momentum per innings
innings_momentum = temp.groupby('inning')['momentum'].sum()

if len(innings_momentum) < 2:
    st.warning("Not enough data to compare innings.")
else:
    winning_innings = innings_momentum.idxmax()

    # 🔥 correct mapping now
    momentum_team = innings_teams.get(winning_innings, "Unknown")

    if pd.isna(winner) or winner == "Unknown":
        st.info("Winner data not available.")
    else:
        if momentum_team.strip().lower() == str(winner).strip().lower():
            st.success(f"""
The team with higher momentum (**{momentum_team}**) won the match.

👉 Momentum aligned with the result.
""")
        else:
            st.warning(f"""
The team with higher momentum (**{momentum_team}**) lost the match.

👉 This proves timing matters more than total momentum.
""")