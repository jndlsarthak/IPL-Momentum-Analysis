import pandas as pd


# LOAD DATA

def load_data():
    deliveries = pd.read_csv('data/deliveries_updated_ipl_upto_2025.csv')
    matches = pd.read_csv('data/matches_updated_ipl_upto_2025.csv')

    deliveries.columns = deliveries.columns.str.lower()
    matches.columns = matches.columns.str.lower()

    return deliveries, matches



# PROCESS DATA + MOMENTUM

def process_data():
    df, matches = load_data()

    # fix column differences
    if 'runs_total' not in df.columns:
        df['runs_total'] = df['batsman_runs'] + df['extras']

    if 'runs_batter' not in df.columns:
        df['runs_batter'] = df['batsman_runs']

    if 'wicket_kind' not in df.columns:
        df['wicket_kind'] = df['dismissal_kind']

    # features
    df['is_dot'] = (df['runs_total'] == 0).astype(int)
    df['is_four'] = (df['runs_batter'] == 4).astype(int)
    df['is_six'] = (df['runs_batter'] == 6).astype(int)
    df['is_wicket'] = df['wicket_kind'].notna().astype(int)

    # over-level aggregation
    over_df = df.groupby(['matchid','inning','over']).agg({
        'runs_total':'sum',
        'is_wicket':'sum',
        'is_dot':'sum',
        'is_four':'sum',
        'is_six':'sum',
        'batting_team': 'first'
    }).reset_index()

    # momentum formula
    over_df['momentum'] = (
        over_df['runs_total']
        + over_df['is_wicket'] * 12
        - over_df['is_dot'] * 0.5
        + over_df['is_four'] * 2
        + over_df['is_six'] * 3
    )

    # swing
    over_df['prev'] = over_df.groupby(['matchid','inning'])['momentum'].shift(1)
    over_df['swing'] = over_df['momentum'] - over_df['prev']

    # merge match info
    merged = over_df.merge(matches, on='matchid', how='left')

    return merged



# CREATE MATCH LABELS

def create_match_labels(df):

    team_map = {
        "Royal Challengers Bangalore": "RCB",
        "Mumbai Indians": "MI",
        "Chennai Super Kings": "CSK",
        "Kolkata Knight Riders": "KKR",
        "Rajasthan Royals": "RR",
        "Delhi Capitals": "DC",
        "Sunrisers Hyderabad": "SRH",
        "Punjab Kings": "PBKS",
        "Gujarat Titans": "GT",
        "Lucknow Super Giants": "LSG"
    }

    df['team1'] = df['team1'].map(team_map).fillna(df['team1'])
    df['team2'] = df['team2'].map(team_map).fillna(df['team2'])

    df['match_label'] = (
        "Match " + df['match_number'].astype(str)
        + ": " + df['team1'] + " vs " + df['team2']
    )

    return df