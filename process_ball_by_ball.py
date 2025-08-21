import os
import json
import pandas as pd

# --- Setup ---
UNZIPPED_DIR = "unzipped_data"
ipl_dir = os.path.join(UNZIPPED_DIR, "ipl")

print(f"Reading all JSON files from '{ipl_dir}' for ball-by-ball processing...")

# --- Main Logic: Nested loops to extract every delivery ---
all_deliveries = [] # Create an empty list to store ball-by-ball data

try:
    # Loop through every match file
    for file_name in os.listdir(ipl_dir):
        if file_name.endswith('.json'):
            file_path = os.path.join(ipl_dir, file_name)
            match_id = file_name.split('.')[0] # Get match_id from filename
            
            with open(file_path, 'r') as f:
                data = json.load(f)

            # The 'innings' key contains a list of innings (usually 2)
            for inning in data['innings']:
                team_batting = inning['team']
                
                # Each inning has a list of 'overs'
                for over in inning['overs']:
                    over_number = over['over']
                    
                    # Each over has a list of 'deliveries'
                    for delivery in over['deliveries']:
                        ball_number = delivery.get('ball', 0) # Use .get for safety
                        batter = delivery.get('batter')
                        bowler = delivery.get('bowler')
                        runs = delivery.get('runs', {})
                        
                        # Create a dictionary for this single delivery
                        delivery_dict = {
                            'match_id': match_id,
                            'inning_team': team_batting,
                            'over': over_number,
                            'ball': ball_number,
                            'batter': batter,
                            'bowler': bowler,
                            'runs_batter': runs.get('batter'),
                            'runs_extras': runs.get('extras'),
                            'runs_total': runs.get('total')
                        }
                        
                        # Check if a wicket occurred
                        if 'wickets' in delivery:
                            delivery_dict['wicket_kind'] = delivery['wickets'][0].get('kind')
                            delivery_dict['player_out'] = delivery['wickets'][0].get('player_out')
                        else:
                            delivery_dict['wicket_kind'] = 'no wicket'
                            delivery_dict['player_out'] = 'no wicket'
                            
                        all_deliveries.append(delivery_dict)

    print(f"Successfully processed {len(all_deliveries)} deliveries.")
    
    # --- Convert the list into our second DataFrame ---
    df_deliveries = pd.DataFrame(all_deliveries)
    
    print("\n--- Final Deliveries DataFrame ---")
    print(df_deliveries.head())
    
    print("\nDeliveries DataFrame Info:")
    df_deliveries.info()

except Exception as e:
    print(f"An error occurred: {e}")