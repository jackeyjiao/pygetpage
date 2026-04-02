#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Download videos from URLs using FFmpeg.

This script reads a file containing video URLs (one per line) and downloads them.
"""

import sys
import time
from video_downloader import download_video, download_from_file
from config import REQUEST_DELAY


def main(input_file, delay=REQUEST_DELAY):
    """
    Download videos from a file containing URLs.
    
    Args:
        input_file: Path to file containing video URLs (one per line)
        delay: Delay between downloads in seconds
    """
    try:
        print(f"Downloading videos from: {input_file}")
        print(f"Delay between downloads: {delay} seconds")
        download_from_file(input_file, delay)
        print("Download complete!")
        
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    input_file = sys.argv[1] if len(sys.argv) > 1 else '../2'
    delay = int(sys.argv[2]) if len(sys.argv) > 2 else REQUEST_DELAY
    main(input_file, delay)
