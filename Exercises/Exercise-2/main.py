import requests
import pandas as pd
import re

url = 'https://www.ncei.noaa.gov/data/local-climatological-data/access/2021/'
# OUTDATED search_text = "2024-01-19 10:27"
search_text = "2024-01-19 15:45"



def main():
    df = pd.read_html(url, flavor='bs4')[0]
    df = df.dropna(subset=['Last modified'])
    df = df[df['Last modified'] == search_text]


    output = []
    for name in df['Name']:
        csv_url = url + name
        df = pd.read_csv(csv_url)
        df.loc[:, 'HourlyDryBulbTemperature'] = pd.to_numeric(df['HourlyDryBulbTemperature'], errors='coerce')
        df = df.dropna(subset=['HourlyDryBulbTemperature'])

        if df.empty:
            continue

        records = df.loc[df['HourlyDryBulbTemperature'].idxmax()]

        output.append(records)
        
    print(pd.DataFrame(output))


if __name__ == "__main__":
    main()
