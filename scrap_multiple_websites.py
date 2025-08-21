import requests
from bs4 import BeautifulSoup
import json
import sys  # Import sys module to access command-line arguments

# Function to scrape and isolate the biggest text chunk
def scrape_and_find_biggest_chunk(url):
    print(f"Starting the operation for the following url: {url}")
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    text_chunks = soup.get_text().split('\n\n')
    biggest_chunk = max(text_chunks, key=len)
    return biggest_chunk

# Function to save data to JSON file
def save_to_json(data, filepath='scraped_data.json'):
    try:
        with open(filepath, 'r+') as file:
            # Read current content
            file_data = json.load(file)
            # Append new data
            file_data.append(data)
            # Set file's current position at the beginning
            file.seek(0)
            # Update json file
            json.dump(file_data, file, ensure_ascii=False, indent=4)
    except FileNotFoundError:
        # If file doesn't exist, create it and write data
        with open(filepath, 'w') as file:
            json.dump([data], file, ensure_ascii=False, indent=4)

# Main function to read URLs and process them
def main():
    # Check if a command-line argument (file path) is provided
    if len(sys.argv) < 2:
        print("Usage: python3 script_name.py urls_file.json")
        sys.exit(1)
    
    urls_file = sys.argv[1]  # Get the file path from the command-line arguments
    
    try:
        with open(urls_file, 'r') as file:
            urls_data = json.load(file)
    except FileNotFoundError:
        print(f"File {urls_file} not found.")
        return
    except json.JSONDecodeError:
        print(f"Error decoding JSON from file {urls_file}.")
        return

    confirm_all = 0

    for entry in urls_data:
        url = entry['url']
        last_modified = entry.get('last_modified', 'Not Available')  # Use a default if not present
        biggest_chunk = scrape_and_find_biggest_chunk(url)
        print(biggest_chunk[:500])  # Print the first 500 characters for preview
        if confirm_all == 0:
            user_input = input("Confirm this chunk? (y/all/n/skip): ").lower()
        elif confirm_all == 1:
            user_input = 'y'
        if user_input == 'skip':
            continue
        if user_input == 'all':
            confirm_all = 1
        elif user_input == 'y':
            data_to_save = {'url': url, 'data': biggest_chunk, 'last_modified': last_modified}
            save_to_json(data_to_save)
            print(f"Operation confirmed for url: {url}. Data stored.")

    print("Scraping completed.")

if __name__ == "__main__":
    main()
