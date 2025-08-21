import os
import json
import pandas as pd
import numpy as np # We'll use numpy for handling missing values

# --- Setup ---
UNZIPPED_DIR = "unzipped_data"
ipl_dir = os.path.join(UNZIPPED_DIR, "ipl")

print(f"Reading all JSON files from '{ipl_dir}'...")

# --- Part 1: Create the Initial DataFrame ---
all_match_info = []
try:
    for file_name in os.listdir(ipl_dir):
        if file_name.endswith('.json'):
            file_path = os.path.join(ipl_dir, file_name)
            with open(file_path, 'r') as f:
                data = json.load(f)
            # Add a match_id column from the filename
            info = data['info']
            info['match_id'] = file_name.split('.')[0]
            all_match_info.append(info)

    df = pd.DataFrame(all_match_info)
    print(f"Successfully created a raw DataFrame with {len(df)} matches.")

    # --- Part 2: Flatten all nested columns ---
    print("\n--- Flattening all nested columns ---")

    # Flatten 'outcome'
    outcome_df = df['outcome'].apply(pd.Series)
    df['outcome_winner'] = outcome_df.get('winner')
    
    # Flatten 'outcome_by'
    by_df = outcome_df['by'].apply(pd.Series)
    df['margin_runs'] = by_df.get('runs')
    df['margin_wickets'] = by_df.get('wickets')

    # Flatten 'toss'
    toss_df = df['toss'].apply(pd.Series)
    df['toss_winner'] = toss_df.get('winner')
    df['toss_decision'] = toss_df.get('decision')

    # Flatten 'teams'
    teams_df = df['teams'].apply(pd.Series)
    df['team1'] = teams_df[0]
    df['team2'] = teams_df[1]

    print("Successfully flattened 'outcome', 'toss', and 'teams'.")

    # --- Part 3: Clean up and display ---
    # Select and reorder the columns we want to keep
    final_df = df[[
        'match_id', 'season', 'dates', 'venue', 'city', 'match_type', 'overs',
        'team1', 'team2', 'toss_winner', 'toss_decision',
        'outcome_winner', 'margin_runs', 'margin_wickets', 'player_of_match'
    ]]

    # Replace any NaN (Not a Number) values in margin columns with 0
    final_df[['margin_runs', 'margin_wickets']] = final_df[['margin_runs', 'margin_wickets']].fillna(0)

    print("\n--- Final Cleaned DataFrame ---")
    print(final_df.head())

    print("\nFinal DataFrame Info:")
    final_df.info()

except Exception as e:
    print(f"An error occurred: {e}")