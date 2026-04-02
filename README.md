# Video Scraper and Downloader

A modular Python toolkit for scraping video links from Yizhibo and downloading videos using FFmpeg.

## Project Structure

```
/workspace/
├── config.py              # Configuration settings
├── http_client.py         # HTTP request utilities with proxy support
├── link_extractor.py      # HTML parsing and link extraction
├── video_downloader.py    # Video download functionality using FFmpeg
├── getLink.py             # Script to extract video page links from user pages
├── getV.py                # Script to extract video source URLs from video pages
├── dowload.py             # Script to download videos from URLs
└── README.md              # This file
```

## Requirements

- Python 2.7 (original) or Python 3.x (recommended for new deployments)
- BeautifulSoup4
- lxml
- FFmpeg (for video downloads)

Install Python dependencies:
```bash
pip install beautifulsoup4 lxml
```

Install FFmpeg:
```bash
# Ubuntu/Debian
sudo apt-get install ffmpeg

# macOS
brew install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

## Usage

### 1. Extract Video Links from User Page

```bash
python getLink.py [member_id]
```

Default member ID: `204136686`

Example:
```bash
python getLink.py 204136686
```

Output will be a list of video page URLs. Save them to `links.txt`.

### 2. Extract Video Source URLs

```bash
python getV.py [links_file] [proxy]
```

- `links_file`: Path to file containing video page URLs (default: `links.txt`)
- `proxy`: Optional proxy server address

Example:
```bash
python getV.py links.txt http://172.32.1.75:3128
```

### 3. Download Videos

```bash
python dowload.py [input_file] [delay]
```

- `input_file`: Path to file containing video URLs (default: `../2`)
- `delay`: Delay between downloads in seconds (default: 30)

Example:
```bash
python dowload.py videos.txt 30
```

## Configuration

Edit `config.py` to customize:

- User agent strings
- Proxy settings
- Request delays
- Base URLs
- FFmpeg command

## Module API

### http_client

```python
from http_client import get_url_content, get_content_with_proxy

# Simple request
content = get_url_content('http://example.com')

# Request with proxy
content = get_content_with_proxy('http://example.com', 'http://proxy:port')
```

### link_extractor

```python
from link_extractor import extract_video_links, extract_video_source, read_links_from_file

# Extract video page links from HTML
links = extract_video_links(html_content)

# Extract video source URL from HTML
video_url = extract_video_source(html_content)

# Read links from file
links = read_links_from_file('links.txt')
```

### video_downloader

```python
from video_downloader import download_video, download_from_file

# Download single video
success = download_video('http://example.com/video.mp4')

# Download from file
download_from_file('videos.txt', delay=30)
```

## Notes

- The original code uses Python 2's `urllib2` module. For Python 3 compatibility, consider updating to `urllib.request`.
- Respect website terms of service and rate limits when scraping.
- Ensure you have the right to download and use the video content.

## License

This is a refactored version of the original code. Please respect the original license terms.
