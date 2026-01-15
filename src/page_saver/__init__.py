"""
Page Saver - Web Page Content Saver

A Python module for extracting and saving web page text content to files.
"""

from .saver import (
    fetch_page_content,
    extract_text_from_html,
    save_text_to_file,
    save_page_to_txt
)

__version__ = "1.0.0"
__all__ = [
    'fetch_page_content',
    'extract_text_from_html',
    'save_text_to_file',
    'save_page_to_txt'
]
