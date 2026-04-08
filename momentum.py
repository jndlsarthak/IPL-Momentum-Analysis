import pandas as pd

def load_and_process():
    df = pd.read_csv('data/deliveries_updated_ipl_upto_2025.csv')

    # standardize column names (in case different dataset)
    df.columns = df.columns.str.lower()

    # handle column naming differences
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

    # group to over level
    over_df = df.groupby(['matchid','inning','over']).agg({
        'runs_total':'sum',
        'is_wicket':'sum',
        'is_dot':'sum',
        'is_four':'sum',
        'is_six':'sum'
    }).reset_index()

    # momentum formula
    over_df['momentum'] = (
        over_df['runs_total']
        + over_df['is_wicket'] * 12
        - over_df['is_dot'] * 0.5
        + over_df['is_four'] * 2
        + over_df['is_six'] * 3
    )

    # swing (turning point)
    over_df['prev'] = over_df.groupby(['matchid','inning'])['momentum'].shift(1)
    over_df['swing'] = over_df['momentum'] - over_df['prev']

    return over_df




def load_data():
    deliveries = pd.read_csv('data/deliveries_updated_ipl_upto_2025.csv')
    matches = pd.read_csv('data/matches.csv')

    deliveries.columns = deliveries.columns.str.lower()
    matches.columns = matches.columns.str.lower()

    return deliveries, matches