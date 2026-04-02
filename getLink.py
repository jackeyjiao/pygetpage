#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Get video links from Yizhibo user page.

This script fetches a user's video list page and extracts all video links.
"""

import sys
from http_client import get_url_content
from link_extractor import extract_video_links
from config import REQUEST_DELAY


def main(member_id='204136686'):
    """
    Fetch and print video links for a given member ID.
    
    Args:
        member_id: The user's member ID on Yizhibo
    """
    url = f"http://www.yizhibo.com/member/personel/user_works?memberid={member_id}"
    
    try:
        print(f"Fetching video list for member ID: {member_id}")
        html_content = get_url_content(url)
        
        links = extract_video_links(html_content)
        
        if not links:
            print("No video links found.")
            return
        
        print(f"Found {len(links)} video(s):")
        for link in links:
            print(link)
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    # Default member ID, can be overridden via command line
    member_id = sys.argv[1] if len(sys.argv) > 1 else '204136686'
    main(member_id)
