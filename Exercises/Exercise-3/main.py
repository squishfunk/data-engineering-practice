import requests
import io
import gzip

KEY = 'crawl-data/CC-MAIN-2022-05/wet.paths.gz'

DATA_URL = "https://data.commoncrawl.org/"

def main():
    response = requests.get(DATA_URL + KEY)

    compressed_file = io.BytesIO(response.content)

    with gzip.open(compressed_file, 'rt') as f:
        target_uri = f.readline().strip()

    response = requests.get(DATA_URL + target_uri)

    with open('downloaded_file.gz', 'wb') as f:
        f.write(response.content)

    compressed_file = io.BytesIO(response.content)
    with gzip.open(compressed_file, 'rt') as f:
        for line in f:
            print(line)


if __name__ == "__main__":
    main()
