"""
HTTP client module for making web requests with proxy support.
"""

import urllib2
from config import DEFAULT_HEADERS, PROXY_CONFIG


def create_opener(proxy=None):
    """Create a URL opener with optional proxy support."""
    if proxy:
        return urllib2.build_opener(
            urllib2.ProxyHandler({'http': proxy, 'https': proxy}),
            urllib2.HTTPHandler(debuglevel=1)
        )
    return urllib2.build_opener()


def get_url_content(url, headers=None, proxy=None):
    """
    Fetch content from a URL.
    
    Args:
        url: The URL to fetch
        headers: Optional dictionary of HTTP headers
        proxy: Optional proxy server address
        
    Returns:
        Response content as bytes
    """
    if headers is None:
        headers = DEFAULT_HEADERS
    
    if proxy:
        opener = create_opener(proxy)
        urllib2.install_opener(opener)
    
    req = urllib2.Request(url, headers=headers)
    response = urllib2.urlopen(req)
    return response.read()


def get_content_with_proxy(url, proxy):
    """
    Fetch content using a proxy server (legacy compatibility).
    
    Args:
        url: The URL to fetch
        proxy: Proxy server address
        
    Returns:
        Response content as bytes
    """
    return get_url_content(url, headers={'User-Agent': DEFAULT_HEADERS['User-Agent'], 
                                          'Referer': 'http://www.baidu.com'}, 
                          proxy=proxy)
