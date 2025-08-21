import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
import os

# --- Setup ---
DB_NAME = "cricsheet.db"
engine = create_engine(f'sqlite:///{DB_NAME}')
OUTPUT_DIR = "plots"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# --- Load all necessary tables ---
print("Loading data from all tables...")
t20_matches = pd.read_sql_table('t20_matches', engine)
t20_deliveries = pd.read_sql_table('t20_deliveries', engine)
odi_matches = pd.read_sql_table('odi_matches', engine)
odi_deliveries = pd.read_sql_table('odi_deliveries', engine)
test_matches = pd.read_sql_table('test_matches', engine)
print("All data loaded successfully.")

# ==============================================================================
# --- Visualization 1: Top 10 Winning Countries in T20 Internationals ---
# ==============================================================================
print("\nGenerating Plot 1: Top T20I Winning Countries...")
t20i_df = t20_matches[t20_matches['league'] == 'T20I'].copy()
win_counts = t20i_df['outcome_winner'].value_counts().head(10)

sns.set_style("darkgrid")
plt.figure(figsize=(12, 7))
barplot = sns.barplot(y=win_counts.index, x=win_counts.values, palette="mako", orient='h')
plt.title('Top 10 Winning Countries in T20 Internationals', fontsize=18, fontweight='bold')
plt.xlabel('Number of Wins', fontsize=14)
plt.ylabel('Country', fontsize=14)
for i, v in enumerate(win_counts.values):
    barplot.text(v + 0.5, i, str(v), va='center', fontsize=12)
plt.savefig(os.path.join(OUTPUT_DIR, "1_top_t20i_wins.png"), bbox_inches='tight')
plt.close() # Close the plot to free up memory

# ==============================================================================
# --- Visualization 2: Top 10 Run Scorers in IPL ---
# ==============================================================================
print("Generating Plot 2: Top IPL Run Scorers...")
ipl_deliveries = t20_deliveries[t20_deliveries['league'] == 'IPL'].copy()
top_scorers = ipl_deliveries.groupby('batter')['runs_batter'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 7))
sns.barplot(x=top_scorers.index, y=top_scorers.values, palette="magma")
plt.title('Top 10 Run Scorers in IPL History', fontsize=18, fontweight='bold')
plt.xlabel('Player', fontsize=14)
plt.ylabel('Total Runs', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.savefig(os.path.join(OUTPUT_DIR, "2_top_ipl_scorers.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 3: Top 10 Wicket Takers in ODIs ---
# ==============================================================================
print("Generating Plot 3: Top ODI Wicket Takers...")
odi_wickets = odi_deliveries[odi_deliveries['wicket_kind'].notna() & (odi_deliveries['wicket_kind'] != 'no wicket') & (odi_deliveries['wicket_kind'] != 'run out')]
top_bowlers = odi_wickets['bowler'].value_counts().head(10)

plt.figure(figsize=(12, 7))
sns.barplot(x=top_bowlers.index, y=top_bowlers.values, palette="crest")
plt.title('Top 10 Wicket Takers in ODI History', fontsize=18, fontweight='bold')
plt.xlabel('Player', fontsize=14)
plt.ylabel('Total Wickets', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.savefig(os.path.join(OUTPUT_DIR, "3_top_odi_bowlers.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 4: Distribution of Toss Decisions in Test Matches ---
# ==============================================================================
print("Generating Plot 4: Toss Decisions in Test Matches...")
toss_decision_counts = test_matches['toss_decision'].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(toss_decision_counts, labels=toss_decision_counts.index, autopct='%1.1f%%', startangle=90, colors=sns.color_palette("Set2"), textprops={'fontsize': 14})
plt.title('Distribution of Toss Decisions in Test Matches', fontsize=18, fontweight='bold')
plt.ylabel('') # Hides the 'toss_decision' label on the side
plt.savefig(os.path.join(OUTPUT_DIR, "4_test_toss_decisions.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 5: Win Margin Distribution in ODIs (Runs vs Wickets) ---
# ==============================================================================
print("Generating Plot 5: ODI Win Margin Distribution...")
odi_wins_by_runs = odi_matches[odi_matches['margin_runs'] > 0]['margin_runs']
odi_wins_by_wickets = odi_matches[odi_matches['margin_wickets'] > 0]['margin_wickets']

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
sns.histplot(odi_wins_by_runs, kde=True, ax=ax1, color='skyblue')
ax1.set_title('Win Margin Distribution by Runs (ODIs)', fontsize=16)
ax1.set_xlabel('Runs')
ax1.set_ylabel('Number of Matches')

sns.histplot(odi_wins_by_wickets, kde=True, ax=ax2, color='salmon')
ax2.set_title('Win Margin Distribution by Wickets (ODIs)', fontsize=16)
ax2.set_xlabel('Wickets')
ax2.set_ylabel('Number of Matches')

plt.suptitle('Comparison of ODI Win Margins', fontsize=20, fontweight='bold')
plt.savefig(os.path.join(OUTPUT_DIR, "5_odi_win_margins.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 6: Number of IPL Matches Played Per Season ---
# ==============================================================================
print("Generating Plot 6: IPL Matches Per Season...")
ipl_matches = t20_matches[t20_matches['league'] == 'IPL'].copy()
matches_per_season = ipl_matches.groupby('season').size()

plt.figure(figsize=(12, 7))
sns.lineplot(x=matches_per_season.index, y=matches_per_season.values, marker='o', color='purple')
plt.title('Number of IPL Matches Played Per Season', fontsize=18, fontweight='bold')
plt.xlabel('Season', fontsize=14)
plt.ylabel('Number of Matches', fontsize=14)
plt.xticks(rotation=45)
plt.grid(True)
plt.savefig(os.path.join(OUTPUT_DIR, "6_ipl_matches_per_season.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 7: Top 10 Players with Most Player of the Match in Tests ---
# ==============================================================================
print("Generating Plot 7: Top Test Player of the Match...")
top_pom_test = test_matches['player_of_match'].value_counts().head(10)

plt.figure(figsize=(12, 7))
sns.barplot(y=top_pom_test.index, x=top_pom_test.values, palette="rocket", orient='h')
plt.title('Top 10 Players by "Player of the Match" Awards in Tests', fontsize=18, fontweight='bold')
plt.xlabel('Number of Awards', fontsize=14)
plt.ylabel('Player', fontsize=14)
plt.savefig(os.path.join(OUTPUT_DIR, "7_top_test_pom.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 8: Dismissal Types in the IPL ---
# ==============================================================================
print("Generating Plot 8: Dismissal Types in IPL...")
ipl_wickets = ipl_deliveries[ipl_deliveries['wicket_kind'].notna() & (ipl_deliveries['wicket_kind'] != 'no wicket')]
dismissal_counts = ipl_wickets['wicket_kind'].value_counts()

plt.figure(figsize=(10, 10))
plt.pie(dismissal_counts, labels=dismissal_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("viridis", len(dismissal_counts)))
plt.title('Distribution of Dismissal Types in the IPL', fontsize=18, fontweight='bold')
plt.ylabel('')
plt.savefig(os.path.join(OUTPUT_DIR, "8_ipl_dismissal_types.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 9: Top 10 Busiest Venues (All Formats) ---
# ==============================================================================
print("Generating Plot 9: Busiest Cricket Venues...")
all_matches = pd.concat([test_matches, odi_matches, t20_matches], ignore_index=True)
top_venues = all_matches['venue'].value_counts().head(10)

plt.figure(figsize=(12, 8))
sns.barplot(y=top_venues.index, x=top_venues.values, palette="cubehelix", orient='h')
plt.title('Top 10 Busiest Venues by Matches Hosted (All Formats)', fontsize=18, fontweight='bold')
plt.xlabel('Number of Matches', fontsize=14)
plt.ylabel('Venue', fontsize=14)
plt.savefig(os.path.join(OUTPUT_DIR, "9_busiest_venues.png"), bbox_inches='tight')
plt.close()

# ==============================================================================
# --- Visualization 10: Runs Scored Per Over in T20s ---
# ==============================================================================
print("Generating Plot 10: T20 Runs Per Over...")
plt.figure(figsize=(14, 8))
sns.boxplot(x='over', y='runs_batter', data=t20_deliveries, palette="coolwarm")
plt.title('Distribution of Runs Scored Per Over (All T20s)', fontsize=18, fontweight='bold')
plt.xlabel('Over Number', fontsize=14)
plt.ylabel('Runs Scored by Batter', fontsize=14)
plt.ylim(0, 30) # Limit y-axis for better readability
plt.savefig(os.path.join(OUTPUT_DIR, "10_t20_runs_per_over.png"), bbox_inches='tight')
plt.close()

print("\nEDA COMPLETE! All 10 plots have been generated and saved in the 'plots' folder.")