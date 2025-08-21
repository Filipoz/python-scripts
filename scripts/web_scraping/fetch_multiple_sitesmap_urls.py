import requests
import xml.etree.ElementTree as ET
import sys  # Import sys module to access command-line arguments
import json

# Function to get URLs and last modified dates from a sitemap
def get_urls_from_sitemap(sitemap_url):
    response = requests.get(sitemap_url)
    # Parse XML
    root = ET.fromstring(response.content)
    namespaces = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}  # Add namespace if needed
    # Extract URLs and last modified dates
    urls_data = [{'url': url.find('ns:loc', namespaces).text,
                  'last_modified': url.find('ns:lastmod', namespaces).text if url.find('ns:lastmod', namespaces) is not None else 'Not Available'}
                 for url in root.findall('.//ns:url', namespaces)]
    return urls_data

# Function to append data to a JSON file
def append_to_json(data, filepath='urls_data.json'):
    try:
        with open(filepath, 'r+') as file:
            # Read current content
            file_data = json.load(file)
            # Append new data
            file_data.extend(data)
            # Set file's current position at the beginning
            file.seek(0)
            # Update json file
            json.dump(file_data, file, ensure_ascii=False, indent=4)
    except FileNotFoundError:
        # If file doesn't exist, create it and write data
        with open(filepath, 'w') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

# Main function to read sitemap URLs and process them
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 script.py sitemaps_urls.txt")
        sys.exit(1)
    
    sitemaps_file = sys.argv[1]  # Get the sitemaps file name

    try:
        with open(sitemaps_file, 'r') as file:
            sitemap_urls = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        print(f"File {sitemaps_file} not found.")
        return

    for sitemap_url in sitemap_urls:
        urls_data = get_urls_from_sitemap(sitemap_url)
        append_to_json(urls_data)
        print(f"Processed {len(urls_data)} URLs from {sitemap_url}.")

    print("All sitemap URLs processed and saved to urls_data.json.")

if __name__ == "__main__":
    main()
