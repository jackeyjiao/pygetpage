"""
Link extractor module for parsing HTML and extracting video links.
"""

from bs4 import BeautifulSoup
from config import BASE_URL


def extract_video_links(html_content):
    """
    Extract video page links from HTML content.
    
    Args:
        html_content: HTML string to parse
        
    Returns:
        List of absolute URLs
    """
    soup = BeautifulSoup(html_content, features='lxml')
    links = soup.find_all('a', {"class": "index_img_hover pa dn"})
    
    absolute_links = []
    for a in links:
        href = a.get('href')
        if href:
            if href.startswith('http'):
                absolute_links.append(href)
            else:
                absolute_links.append(BASE_URL + href)
    
    return absolute_links


def extract_video_source(html_content):
    """
    Extract video source URL from HTML content.
    
    Args:
        html_content: HTML string to parse
        
    Returns:
        Video source URL or None if not found
    """
    soup = BeautifulSoup(html_content, features='lxml')
    video_tag = soup.find('video')
    
    if video_tag and video_tag.get('src'):
        return video_tag['src']
    
    return None


def read_links_from_file(filepath):
    """
    Read links from a text file (one link per line).
    
    Args:
        filepath: Path to the file containing links
        
    Returns:
        List of stripped link strings
    """
    links = []
    with open(filepath, 'r') as fp:
        for line in fp:
            stripped = line.strip()
            if stripped:
                links.append(stripped)
    return links
