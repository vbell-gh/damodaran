from config import Damodaran
import requests
import os

def download_files_us():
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
