#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Extract video source URLs from video pages.

This script reads a list of video page URLs and extracts the actual video source URLs.
"""

import sys
import time
from http_client import get_content_with_proxy
from link_extractor import extract_video_source, read_links_from_file
from config import PROXY_CONFIG, REQUEST_DELAY


def main(links_file='links.txt', proxy=None):
    """
    Read video page URLs from file and extract video source URLs.
    
    Args:
        links_file: Path to file containing video page URLs
        proxy: Optional proxy server address
    """
    if proxy is None:
        proxy = PROXY_CONFIG.get('http')
    
    try:
        links = read_links_from_file(links_file)
        
        if not links:
            print(f"No links found in {links_file}")
            return
        
        print(f"Processing {len(links)} video page(s)...")
        
        for i, url in enumerate(links, 1):
            print(f"[{i}/{len(links)}] Processing: {url}")
            
            try:
                html_content = get_content_with_proxy(url, proxy)
                video_src = extract_video_source(html_content)
                
                if video_src:
                    print(f"  Video URL: {video_src}")
                else:
                    print(f"  No video source found")
                    
            except Exception as e:
                print(f"  Error: {e}", file=sys.stderr)
            
            # Rate limiting
            if i < len(links):
                time.sleep(REQUEST_DELAY)
                
    except FileNotFoundError:
        print(f"Error: File '{links_file}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    links_file = sys.argv[1] if len(sys.argv) > 1 else 'links.txt'
    proxy = sys.argv[2] if len(sys.argv) > 2 else None
    main(links_file, proxy)
