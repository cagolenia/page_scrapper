"""
Web Page Content Saver

This module provides functionality to fetch web pages, extract their text content,
and save it to local files.
"""

import re
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
from requests.exceptions import RequestException


def fetch_page_content(url: str, timeout: int = 30) -> str:
    """
    Fetch HTML content from URL.
    
    Args:
        url: The URL to fetch
        timeout: Request timeout in seconds
        
    Returns:
        Raw HTML content as string
        
    Raises:
        requests.RequestException: On network errors
        ValueError: On invalid URL
    """
    # Validate URL
    if not url or not isinstance(url, str):
        raise ValueError("URL must be a non-empty string")
    
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        raise ValueError("Invalid URL format")
    
    if parsed.scheme not in ['http', 'https']:
        raise ValueError("URL must use http or https scheme")
    
    # Set up headers with User-Agent
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()  # Raise exception for 4xx/5xx status codes
        return response.text
    except RequestException:
        raise


def extract_text_from_html(html_content: str) -> str:
    """
    Extract plain text from HTML content.
    
    Args:
        html_content: Raw HTML string
        
    Returns:
        Extracted plain text with whitespace normalized
    """
    if not html_content:
        return ""
    
    try:
        # Parse HTML with BeautifulSoup
        soup = BeautifulSoup(html_content, 'lxml')
        
        # Remove script and style elements
        for script in soup(['script', 'style']):
            script.decompose()
        
        # Get text
        text = soup.get_text()
        
        # Normalize whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        return text
    except Exception:
        # If parsing fails, return empty string
        return ""


def save_text_to_file(text: str, file_path: str, overwrite: bool = True) -> None:
    """
    Save text content to file.
    
    Args:
        text: Content to save
        file_path: Destination file path
        overwrite: Whether to overwrite existing file
        
    Raises:
        FileExistsError: If file exists and overwrite=False
        PermissionError: If cannot write to file
        OSError: On other file system errors
    """
    path = Path(file_path)
    
    # Check if file exists and overwrite is False
    if path.exists() and not overwrite:
        raise FileExistsError(f"File already exists: {file_path}")
    
    # Create parent directories if needed
    path.parent.mkdir(parents=True, exist_ok=True)
    
    # Write file with UTF-8 encoding
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
    except PermissionError:
        raise
    except OSError:
        raise


def save_page_to_txt(url: str, output_file: str, timeout: int = 30, 
                     overwrite: bool = True) -> bool:
    """
    Main function to save web page content to text file.
    
    Args:
        url: URL of page to save
        output_file: Path to output text file
        timeout: Request timeout in seconds
        overwrite: Whether to overwrite existing file
        
    Returns:
        True if successful, False otherwise
        
    Raises:
        ValueError: On invalid inputs
        requests.RequestException: On network errors
        OSError: On file system errors
    """
    try:
        # Fetch the page content
        html_content = fetch_page_content(url, timeout)
        
        # Extract text from HTML
        text_content = extract_text_from_html(html_content)
        
        # Save to file
        save_text_to_file(text_content, output_file, overwrite)
        
        return True
    except (ValueError, RequestException, OSError):
        # Re-raise exceptions for the caller to handle
        raise
