# Python Scripts Collection

A collection of utility scripts for various common tasks including file operations, web scraping, and image conversion.

## 📁 Repository Structure

```
python-scripts/
├── scripts/
│   ├── file_utils/          # File manipulation utilities
│   ├── web_scraping/        # Web scraping and URL extraction tools
│   └── image_conversion/    # Image format conversion utilities
├── data/                    # Data files and outputs
├── examples/                # Example files and usage demonstrations
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🛠️ Available Scripts

### File Utilities
- **`concatenate_txt_files.py`** - Concatenates multiple text files in a directory into a single output file

### Web Scraping
- **`fetch_urls.py`** - Extracts URLs from a single XML sitemap
- **`fetch_multiple_sitesmap_urls.py`** - Processes multiple sitemaps and extracts URLs with metadata to JSON

### Image Conversion
- **`png2ico.py`** - Converts PNG images to ICO format with multiple resolutions

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd python-scripts
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## 📖 Usage Examples

### File Utilities

**Concatenate Text Files:**
```bash
python scripts/file_utils/concatenate_txt_files.py
```
*Note: Edit the script to specify your input folder and output file path*

### Web Scraping

**Fetch URLs from a single sitemap:**
```bash
python scripts/web_scraping/fetch_urls.py https://example.com/sitemap.xml output_urls.txt
```

**Process multiple sitemaps:**
```bash
python scripts/web_scraping/fetch_multiple_sitesmap_urls.py sitemaps_list.txt
```

### Image Conversion

**Convert PNG to ICO:**
```bash
python scripts/image_conversion/png2ico.py input.png output.ico
```

## 📦 Dependencies

- **requests** - HTTP library for web scraping
- **Pillow** - Python Imaging Library for image processing
- **beautifulsoup4** - HTML/XML parsing (if needed for future enhancements)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-script`)
3. Commit your changes (`git commit -am 'Add new utility script'`)
4. Push to the branch (`git push origin feature/new-script`)
5. Create a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 📧 Contact

Felipe Pinto - [Your Contact Information]

---

*Feel free to contribute by adding new utility scripts or improving existing ones!*
