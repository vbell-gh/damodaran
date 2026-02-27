import os
class Damodaran:
    URL = "https://pages.stern.nyu.edu/~adamodar/pc/archives/"
    years_range = [str(yr)[2:] for yr in range(1997, 2026)] # The years in which the data is available on the website
    data_sets_us = ["margin", "capex", "wcdata", "dbtfund", "pedata", "vebitda"]
    data_sets_global = ["marginGlobal", "capexGlobal", "wcdataGlobal", "dbtfundGlobal", "pedataGlobal", "vebitdaGlobal"]
    historical_returns_data = "https://www.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls"
    data_folder = "data"
    sheet_name = "Industry Averages"