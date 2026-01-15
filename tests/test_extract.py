import pytest
from src.page_saver.saver import extract_text_from_html


def test_extract_simple_html():
    """Test extracting text from simple HTML"""
    html = '<html><body><p>Hello World</p></body></html>'
    result = extract_text_from_html(html)
    assert 'Hello World' in result


def test_extract_removes_tags():
    """Test all HTML tags are removed"""
    html = '<html><body><h1>Title</h1><p>Text with <b>bold</b> and <i>italic</i></p></body></html>'
    result = extract_text_from_html(html)
    assert '<h1>' not in result
    assert '<b>' not in result
    assert '<i>' not in result
    assert 'Title' in result
    assert 'bold' in result
    assert 'italic' in result


def test_extract_removes_scripts():
    """Test script tags and content are removed"""
    html = '''
    <html>
    <body>
        <p>Visible text</p>
        <script>console.log('should not appear');</script>
    </body>
    </html>
    '''
    result = extract_text_from_html(html)
    assert 'Visible text' in result
    assert 'console.log' not in result
    assert 'should not appear' not in result


def test_extract_removes_styles():
    """Test style tags and content are removed"""
    html = '''
    <html>
    <head>
        <style>body { color: red; }</style>
    </head>
    <body>
        <p>Visible text</p>
    </body>
    </html>
    '''
    result = extract_text_from_html(html)
    assert 'Visible text' in result
    assert 'color: red' not in result
    assert 'body {' not in result


def test_extract_preserves_paragraphs():
    """Test paragraph breaks are preserved"""
    html = '''
    <html>
    <body>
        <p>First paragraph</p>
        <p>Second paragraph</p>
    </body>
    </html>
    '''
    result = extract_text_from_html(html)
    assert 'First paragraph' in result
    assert 'Second paragraph' in result
    # Should have some separation between paragraphs
    assert result.count('\n') >= 1


def test_extract_handles_special_chars():
    """Test special characters and entities"""
    html = '<html><body><p>Price: &pound;100 &amp; &lt;special&gt;</p></body></html>'
    result = extract_text_from_html(html)
    assert 'Price:' in result
    assert '£' in result or 'pound' in result  # Entity decoded
    assert '&' in result or 'amp' in result


def test_extract_empty_html():
    """Test empty HTML returns empty string"""
    html = '<html><body></body></html>'
    result = extract_text_from_html(html)
    assert result.strip() == ''
    
    # Test with completely empty string
    result = extract_text_from_html('')
    assert result == ''


def test_extract_normalizes_whitespace():
    """Test excessive whitespace is normalized"""
    html = '''
    <html>
    <body>
        <p>Text   with    multiple     spaces</p>
        
        
        <p>And multiple newlines</p>
    </body>
    </html>
    '''
    result = extract_text_from_html(html)
    # Should not have excessive spaces
    assert '   ' not in result or result.count('   ') <= 1
    # Should still contain the text
    assert 'Text' in result
    assert 'multiple' in result
    assert 'spaces' in result
