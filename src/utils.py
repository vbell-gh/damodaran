from config import Damodaran
import requests
import os

def download_files_us():
    """
    Download US financial datasets from Damodaran's data repository.
    Creates necessary directory structure and downloads Excel files for each dataset
    and year combination specified in the Damodaran configuration. Files are saved
    locally in the configured data folder organized by dataset type.
    For each dataset and year combination, attempts to download the corresponding
    .xls file from the Damodaran URL. If a download fails, logs the error and
    continues with the next file.
    Directory Structure Created:
        - Damodaran.data_folder/
            - dataset1/
                - dataset1year1.xls
                - dataset1year2.xls
                ...
            - dataset2/
                ...
    Raises:
        None - Exceptions are caught and logged during download attempts.
    Side Effects:
        - Creates Damodaran.data_folder if it doesn't exist
        - Creates subdirectories for each dataset
        - Downloads and saves .xls files to disk
        - Prints download progress messages to stdout
        - Prints error messages for failed downloads
    """
    
    if not os.path.exists(Damodaran.data_folder):
        os.makedirs(Damodaran.data_folder)
    for data_set in Damodaran.data_sets_us:
        data_set_folder = os.path.join(Damodaran.data_folder, data_set)
        if not os.path.exists(data_set_folder):
            os.makedirs(data_set_folder)
        for year in Damodaran.years_range:
            url = f"{Damodaran.URL}{data_set}{year}.xls"
            print(f"Downloading {url}...")
            try:
                response = requests.get(url)
                response.raise_for_status()  # Check if the request was successful
                with open(f"{data_set_folder}/{data_set}{year}.xls", "wb") as file:
                    file.write(response.content)
            except requests.exceptions.RequestException:
                print(f"Failed to download {url}. Skipping.")
