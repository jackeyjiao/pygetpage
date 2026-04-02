"""
Video downloader module using FFmpeg.
"""

import re
import time
import subprocess
from config import FFMPEG_COMMAND, REQUEST_DELAY, OUTPUT_DIR


def extract_filename_from_url(url):
    """
    Extract a filename from a URL.
    
    Args:
        url: The video URL
        
    Returns:
        A sanitized filename string
    """
    parts = re.split(r'[;/\s]+', url)
    if len(parts) > 3:
        return parts[3]
    return 'video'


def download_video(url, output_path=None, timeout=None):
    """
    Download a video using FFmpeg.
    
    Args:
        url: The video URL to download
        output_path: Optional output file path (default: auto-generated)
        timeout: Optional timeout for the download
        
    Returns:
        True if successful, False otherwise
    """
    if output_path is None:
        filename = extract_filename_from_url(url)
        output_path = f"{filename}.mp4"
    
    command = [
        FFMPEG_COMMAND,
        '-i', url,
        output_path
    ]
    
    try:
        result = subprocess.run(
            command,
            shell=False,
            check=True,
            capture_output=True,
            text=True
        )
        print(f"Downloaded: {output_path}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error downloading {url}: {e}")
        return False
    except FileNotFoundError:
        print(f"FFmpeg not found. Please install FFmpeg.")
        return False


def download_from_file(input_file, delay=REQUEST_DELAY):
    """
    Download videos from a file containing URLs (one per line).
    
    Args:
        input_file: Path to file containing URLs
        delay: Delay between downloads in seconds
    """
    with open(input_file, 'r') as fp:
        for line in fp:
            url = line.strip()
            if url:
                download_video(url)
                time.sleep(delay)
