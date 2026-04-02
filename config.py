"""
Configuration settings for the video scraper and downloader.
"""

# User agent strings for HTTP requests
USER_AGENTS = {
    'chrome': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.113 Safari/537.36',
    'windows': 'Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/37.0.2062.124 Safari/537.36',
}

# Default request headers
DEFAULT_HEADERS = {
    'User-Agent': USER_AGENTS['chrome'],
    'Accept': '*/*',
    'Accept-Language': 'zh-CN,zh;q=0.8',
    'Accept-Encoding': 'gzip,deflate,sdch',
    'Cache-Control': 'max-age=0',
    'Connection': 'Keep-Alive',
}

# Proxy configuration (set to None to disable)
PROXY_CONFIG = {
    'http': 'http://172.32.1.75:3128',
    'https': 'http://172.32.1.75:3128',
}

# Timing configuration
REQUEST_DELAY = 30  # seconds between requests

# Base URLs
BASE_URL = 'http://www.yizhibo.com'
REFERER_URL = BASE_URL + '/l/CRgbmReqm0Cizr46.html'

# File paths
LINKS_FILE = 'links.txt'
OUTPUT_DIR = '.'

# FFmpeg configuration
FFMPEG_COMMAND = 'ffmpeg'
