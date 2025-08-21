import os
import time
import requests # We'll use requests for the actual downloading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Setup ---
options = webdriver.ChromeOptions()
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])

DOWNLOAD_DIR = "zip_files"
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

# --- Main Script ---
driver = webdriver.Chrome(options=options)
print("Starting data collection script...")

try:
    # --- Step 1: Find all the links using Selenium ---
    driver.get("https://cricsheet.org/matches/")
    print("Page opened, finding links...")
    wait = WebDriverWait(driver, 10)
    xpath_locator = "//div[@class='data']//a[contains(text(), 'JSON')]"
    link_elements = wait.until(EC.presence_of_all_elements_located((By.XPATH, xpath_locator)))
    all_hrefs = [elem.get_attribute('href') for elem in link_elements]
    print(f"Found {len(all_hrefs)} total links.")

    # --- Step 2: Filter for the specific ZIP files we need ---
    target_filenames = ["tests_json.zip", "odis_json.zip", "t20s_json.zip", "ipl_json.zip"]
    download_links = []
    for href in all_hrefs:
        for fname in target_filenames:
            if fname in href:
                download_links.append(href)
                break
    
    print(f"\nFound {len(download_links)} target files to download: {target_filenames}")

    # --- Step 3: Download the files using the 'requests' library ---
    print("\nStarting downloads...")
    for link in download_links:
        filename = link.split('/')[-1]
        file_path = os.path.join(DOWNLOAD_DIR, filename)
        
        print(f"Downloading {filename}...")
        response = requests.get(link)
        response.raise_for_status() # Ensure the download was successful
        
        with open(file_path, 'wb') as f:
            f.write(response.content)
        print(f" -> Saved to {file_path}")
        time.sleep(1) # Be polite to the server

    print("\nAll target files have been downloaded successfully!")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    driver.quit()
    print("\nScript finished.")