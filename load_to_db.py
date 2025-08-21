import os
import json
import zipfile
import pandas as pd

# --- Setup ---
ZIP_DIR = "zip_files"
UNZIPPED_DIR = "unzipped_data"
CSV_DIR = "csv_for_powerbi" # NEW: Output folder for CSVs

# --- Create the output folder if it doesn't exist ---
os.makedirs(CSV_DIR, exist_ok=True)

# --- All the functions for processing and cleaning data remain the same ---

def process_data_from_folder(folder_path, league_name):
    # This function is unchanged...
    all_matches = []
    all_deliveries = []
    print(f" -> Processing {league_name} files in: {folder_path}")
    for file_name in os.listdir(folder_path):
        if file_name.endswith('.json'):
            file_path = os.path.join(folder_path, file_name)
            match_id = file_name.split('.')[0]
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            info = data.get('info', {})
            info['match_id'] = match_id
            info['league'] = league_name
            all_matches.append(info)
            for inning in data.get('innings', []):
                for over in inning.get('overs', []):
                    for delivery in over.get('deliveries', []):
                        delivery_dict = {
                            'match_id': match_id, 'league': league_name,
                            'inning_team': inning.get('team'), 'over': over.get('over'),
                            'batter': delivery.get('batter'), 'bowler': delivery.get('bowler'),
                            'runs_batter': delivery.get('runs', {}).get('batter'),
                            'runs_extras': delivery.get('runs', {}).get('extras'),
                            'wicket_kind': 'no wicket', 'player_out': 'no wicket'
                        }
                        if 'wickets' in delivery:
                            delivery_dict['wicket_kind'] = delivery['wickets'][0].get('kind')
                            delivery_dict['player_out'] = delivery['wickets'][0].get('player_out')
                        all_deliveries.append(delivery_dict)
    matches_df = pd.DataFrame(all_matches)
    deliveries_df = pd.DataFrame(all_deliveries)
    return matches_df, deliveries_df

def clean_matches_df(df):
    # This function is unchanged...
    if 'outcome' in df.columns:
        outcome_df = df['outcome'].apply(pd.Series)
        df['outcome_winner'] = outcome_df.get('winner')
        if 'by' in outcome_df.columns:
            by_df = outcome_df['by'].apply(pd.Series)
            df['margin_runs'] = by_df.get('runs')
            df['margin_wickets'] = by_df.get('wickets')
    if 'toss' in df.columns:
        toss_df = df['toss'].apply(pd.Series)
        df['toss_winner'] = toss_df.get('winner')
        df['toss_decision'] = toss_df.get('decision')
    if 'teams' in df.columns:
        teams_df = df['teams'].apply(pd.Series)
        df['team1'] = teams_df.get(0)
        df['team2'] = teams_df.get(1)
    final_cols = ['match_id', 'league', 'season', 'dates', 'venue', 'city', 'team1', 'team2', 'toss_winner', 'toss_decision', 'outcome_winner', 'margin_runs', 'margin_wickets', 'player_of_match']
    final_df = pd.DataFrame(columns=final_cols)
    for col in final_cols:
        if col in df.columns:
            final_df[col] = df[col]
    final_df = final_df.copy()
    final_df[['margin_runs', 'margin_wickets']] = final_df[['margin_runs', 'margin_wickets']].fillna(0)
    if 'dates' in final_df.columns and not final_df['dates'].empty:
        final_df['dates'] = pd.to_datetime(final_df['dates'].str[0], errors='coerce')
    if 'player_of_match' in final_df.columns and not final_df['player_of_match'].empty:
        final_df['player_of_match'] = final_df['player_of_match'].str[0]
    final_df.rename(columns={'dates': 'match_date'}, inplace=True)
    return final_df

def convert_columns_to_text(df, columns_to_convert):
    # This function is unchanged...
    df_copy = df.copy()
    for col in columns_to_convert:
        if col in df_copy.columns:
            df_copy[col] = df_copy[col].fillna('').astype(str)
    return df_copy

# --- Main Script ---
if __name__ == "__main__":
    # Unzipping, Processing, and Cleaning steps are unchanged...
    zip_files = ["tests_json.zip", "odis_json.zip", "t20s_json.zip", "ipl_json.zip"]
    for zf in zip_files:
        folder_name = zf.replace('_json.zip', '')
        output_dir = os.path.join(UNZIPPED_DIR, folder_name)
        if not os.path.exists(output_dir) or not os.listdir(output_dir):
            os.makedirs(output_dir, exist_ok=True)
            with zipfile.ZipFile(os.path.join(ZIP_DIR, zf), 'r') as zip_ref:
                zip_ref.extractall(output_dir)
            print(f"Unzipped {zf} to {output_dir}")
            
    print("\nProcessing data...")
    test_matches_raw, test_deliveries = process_data_from_folder(os.path.join(UNZIPPED_DIR, "tests"), 'Test')
    odi_matches_raw, odi_deliveries = process_data_from_folder(os.path.join(UNZIPPED_DIR, "odis"), 'ODI')
    t20_matches_raw, t20_deliveries = process_data_from_folder(os.path.join(UNZIPPED_DIR, "t20s"), 'T20I')
    ipl_matches_raw, ipl_deliveries = process_data_from_folder(os.path.join(UNZIPPED_DIR, "ipl"), 'IPL')
    
    print("\nCleaning Match DataFrames...")
    test_matches_clean = clean_matches_df(test_matches_raw)
    odi_matches_clean = clean_matches_df(odi_matches_raw)
    t20_combined_matches_raw = pd.concat([t20_matches_raw, ipl_matches_raw], ignore_index=True)
    t20_combined_deliveries = pd.concat([t20_deliveries, ipl_deliveries], ignore_index=True)
    t20_matches_clean = clean_matches_df(t20_combined_matches_raw)
    
    matches_text_cols = ['league', 'season', 'venue', 'city', 'team1', 'team2', 'toss_winner', 'toss_decision', 'outcome_winner', 'player_of_match']
    deliveries_text_cols = ['league', 'inning_team', 'batter', 'bowler', 'wicket_kind', 'player_out']

    print("\nApplying data type fix...")
    test_matches_final = convert_columns_to_text(test_matches_clean, matches_text_cols)
    test_deliveries_final = convert_columns_to_text(test_deliveries, deliveries_text_cols)
    odi_matches_final = convert_columns_to_text(odi_matches_clean, matches_text_cols)
    odi_deliveries_final = convert_columns_to_text(odi_deliveries, deliveries_text_cols)
    t20_matches_final = convert_columns_to_text(t20_matches_clean, matches_text_cols)
    t20_deliveries_final = convert_columns_to_text(t20_combined_deliveries, deliveries_text_cols)

    # --- CHANGED: Save to CSV instead of SQLite ---
    print(f"\nSaving clean data to CSV files in '{CSV_DIR}' folder...")
    
    test_matches_final.to_csv(os.path.join(CSV_DIR, 'test_matches.csv'), index=False)
    test_deliveries_final.to_csv(os.path.join(CSV_DIR, 'test_deliveries.csv'), index=False)
    print(" -> Saved Test data.")
    
    odi_matches_final.to_csv(os.path.join(CSV_DIR, 'odi_matches.csv'), index=False)
    odi_deliveries_final.to_csv(os.path.join(CSV_DIR, 'odi_deliveries.csv'), index=False)
    print(" -> Saved ODI data.")

    t20_matches_final.to_csv(os.path.join(CSV_DIR, 't20_matches.csv'), index=False)
    t20_deliveries_final.to_csv(os.path.join(CSV_DIR, 't20_deliveries.csv'), index=False)
    print(" -> Saved T20 data.")
    
    print("\nCSV FILE SETUP COMPLETE! The files are now ready for Power BI.")