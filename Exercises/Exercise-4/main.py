import os
import glob
import json
import csv

def main():

    data_all = []
    for file in list(glob.glob('data/**/*.json', recursive=True)):                                       
        with open(file, 'rt') as f:
            content = f
            data = json.load(content)

            if 'geolocation' in data:
                data['geolocation_type'] = data['geolocation']['type']
                data['geolocation_coordinates_x'] = data['geolocation']['coordinates'][0]
                data['geolocation_coordinates_y'] = data['geolocation']['coordinates'][1]

                del data['geolocation']


            data_all.append(data)

    data_csv = []
    data_line = []

    for key, _ in data_all[0].items():
        data_line.append(key)

    data_csv.append(data_line)

    for line in data_all:
        data_line = []
        for key, value in line.items():
            data_line.append(value)
        data_csv.append(data_line)
            

    with open('output.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data_csv)

if __name__ == "__main__":
    main()
