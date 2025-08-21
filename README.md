Markdown

# Cricsheet Match Data Analysis & Visualization

This project is a comprehensive analysis of international and franchise cricket match data sourced from Cricsheet. The entire data pipeline is covered, from web scraping and data cleaning to in-depth analysis with SQL and the creation of a final interactive dashboard in Power BI.

## Key Features & Insights
* **Player Performance Analysis:** Identifies top 10 run-scorers and wicket-takers across different formats (Test, ODI, T20).
* **Team Analysis:** Visualizes team win counts, matches per season, and the impact of the toss on match outcomes.
* **Interactive Dashboard:** A dynamic Power BI dashboard that allows users to filter all stats by match format (league) and season.
* **In-depth SQL Queries:** A set of 20 analytical SQL queries to extract specific, granular insights from the data.

## Technology Stack
* **Data Scraping:** Python, Selenium
* **Data Processing:** Python, Pandas
* **Database:** SQLite
* **Data Analysis:** SQL, Python (Pandas, Matplotlib, Seaborn)
* **Dashboarding:** Microsoft Power BI
* **Version Control:** Git & GitHub

## Project Structure
The repository is organized as follows:
├── Cricsheet Dashboard.pbix    # Final Power BI interactive dashboard file
├── EDA_Presentation.pptx       # PowerPoint presentation of EDA findings
├── eda.py                      # Python script to generate the 10 EDA plots
├── load_to_db.py               # Main Python script to process data and create outputs
├── queries.sql                 # File containing the 20 analytical SQL queries
├── requirements.txt            # Required Python libraries for this project
├── csv_for_powerbi/            # Folder containing the final, clean CSV files for Power BI
└── plots/                      # Folder containing the 10 generated plot images for the EDA


## Setup & Usage

To run this project locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/Vinesh96000/Cricsheet-Match-Analysis.git](https://github.com/Vinesh96000/Cricsheet-Match-Analysis.git)
    cd Cricsheet-Match-Analysis
    ```
2.  **Set up a Python virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```
3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run the data processing script:**
    (Note: This requires having the raw `zip_files/` from Cricsheet in your project folder)
    ```bash
    python load_to_db.py
    ```
5.  **View the Dashboard:**
    * Open the `Cricsheet Dashboard.pbix` file using Microsoft Power BI Desktop.