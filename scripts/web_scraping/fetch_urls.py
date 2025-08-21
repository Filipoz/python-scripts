import requests
import xml.etree.ElementTree as ET
import sys  # Import sys module to access command-line arguments

# Function to get URLs from sitemap
def get_urls_from_sitemap(sitemap_url):
    response = requests.get(sitemap_url)
    # Parse XML
    root = ET.fromstring(response.content)
    namespaces = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'} # Add namespace if needed
    # Extract URLs
    urls = [url.find('ns:loc', namespaces).text for url in root.findall('.//ns:url', namespaces)]
    return urls

# Main function to fetch URLs and save to a text file
def main():
     # Check if a command-line argument (file path) is provided
    if len(sys.argv) < 3:
        print("Usage: python3 fetch_urls.py [sitemap_url] [filename].txt")
        sys.exit(1)

    sitemap_url = sys.argv[1] # Get the url
    urls_file = sys.argv[2]  # Get the file name

    urls = get_urls_from_sitemap(sitemap_url)
    with open(urls_file, 'w') as file:
        for url in urls:
            file.write(url + '\n')
    print(f"Saved {len(urls)} URLs to urls.txt.")

if __name__ == "__main__":
    main()
