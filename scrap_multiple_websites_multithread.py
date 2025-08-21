import requests
from bs4 import BeautifulSoup
import json
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

# Function to scrape and isolate the biggest text chunk
def scrape_and_find_biggest_chunk(url):
    try:
        print(f"Starting the operation for the following url: {url}")
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        text_chunks = soup.get_text().split('\n\n')
        biggest_chunk = max(text_chunks, key=len)
        return biggest_chunk
    except Exception as e:
        print(f"Error processing {url}: {e}")
        return None

# Function to process a single URL entry
def process_url(entry, already_scraped_urls):
    url = entry['url']
    if url in already_scraped_urls:
        print(f"Skipping already processed URL: {url}")
        return None
    last_modified = entry.get('last_modified', 'Not Available')  # Use a default if not present
    biggest_chunk = scrape_and_find_biggest_chunk(url)
    if biggest_chunk:
        return {'url': url, 'data': biggest_chunk, 'last_modified': last_modified}
    else:
        return None

# Function to save data to JSON file
def save_to_json(data, filepath='scraped_data.json'):
    try:
        with open(filepath, 'r+') as file:
            # Read current content
            file_data = json.load(file)
    except FileNotFoundError:
        # If file doesn't exist, create it with data
        with open(filepath, 'w') as file:
            json.dump([data], file, ensure_ascii=False, indent=4)
            return
    # Append new data if file exists
    file_data.append(data)
    with open(filepath, 'w') as file:
        # Update json file
        json.dump(file_data, file, ensure_ascii=False, indent=4)

# Main function to read URLs and process them with multithreading
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 script_name.py urls_file.json")
        sys.exit(1)

    urls_file = sys.argv[1]

    # Load already scraped URLs
    try:
        with open('scraped_data.json', 'r') as file:
            already_scraped_data = json.load(file)
            already_scraped_urls = {item['url'] for item in already_scraped_data}
    except (FileNotFoundError, json.JSONDecodeError):
        already_scraped_urls = set()

    try:
        with open(urls_file, 'r') as file:
            urls_data = json.load(file)
    except FileNotFoundError:
        print(f"File {urls_file} not found.")
        return
    except json.JSONDecodeError:
        print(f"Error decoding JSON from file {urls_file}.")
        return

    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(process_url, entry, already_scraped_urls) for entry in urls_data]

        for future in as_completed(futures):
            data = future.result()
            if data:
                save_to_json(data)
                print(f"Operation confirmed for url: {data['url']}. Data stored.")

    print("Scraping completed.")

if __name__ == "__main__":
    main()
