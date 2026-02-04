from concurrent.futures import ThreadPoolExecutor
import zipfile
import asyncio
import aiohttp
import aiofiles
import os

download_uris = [
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2018_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q2.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q3.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2020_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2220_Q1.zip",
]

async def download_file(session, link):
    async with session.get(link) as response:
        if response.status != 200:
            return

        content = await response.read()

        filename = link.split('/')[3]
        
        async with aiofiles.open('download/' + filename, mode='wb') as f:
            await f.write(content)
            

def unzip_file(filepath, download_path):
    with zipfile.ZipFile(filepath, 'r') as zip_ref:
        zip_ref.extractall(download_path)
    os.remove(filepath)


async def main():
    abspath = os.path.dirname(os.path.abspath(__file__))
    download_path = abspath + "/download/"

    os.makedirs(download_path, exist_ok=True)



    async with aiohttp.ClientSession() as session:
        tasks = [download_file(session, link) for link in download_uris]
        await asyncio.gather(*tasks)
    
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=4) as executor:
        tasks = [
            loop.run_in_executor(executor, unzip_file, os.path.join(download_path, f), download_path)
            for f in os.listdir(download_path)
        ]
        await asyncio.gather(*tasks)
        

if __name__ == "__main__":
    asyncio.run(main())
