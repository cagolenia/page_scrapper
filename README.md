# Page Saver

Save web page content to text files.

## Overview

Page Saver is a Python module that fetches web pages, extracts their text content, and saves it to local files. It's designed with a Test-Driven Development (TDD) approach and includes comprehensive error handling.

## Features

- Fetch HTML content from URLs
- Extract plain text (strips HTML tags, scripts, and styles)
- Save content to text files with UTF-8 encoding
- Comprehensive error handling
- 95%+ test coverage
- Type hints for all functions

## Installation

1. Clone or download the repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

For development (includes testing tools):

```bash
pip install -r requirements-dev.txt
```

## Usage

### Basic Usage

```python
from src.page_saver import save_page_to_txt

# Save a web page to a text file
url = "https://example.com/page"
output = "output.txt"
success = save_page_to_txt(url, output)

if success:
    print(f"Page saved to {output}")
else:
    print("Failed to save page")
```

### Advanced Usage

```python
from src.page_saver import save_page_to_txt

# With custom options
save_page_to_txt(
    url="https://example.com/page",
    output_file="output.txt",
    timeout=60,          # Custom timeout in seconds
    overwrite=False      # Don't overwrite if file exists
)
```

### Using Individual Functions

```python
from src.page_saver import fetch_page_content, extract_text_from_html, save_text_to_file

# Fetch HTML
html = fetch_page_content("https://example.com", timeout=30)

# Extract text
text = extract_text_from_html(html)

# Save to file
save_text_to_file(text, "output.txt", overwrite=True)
```

## Error Handling

```python
from src.page_saver import save_page_to_txt
from requests.exceptions import RequestException

try:
    save_page_to_txt(url, output_file)
except ValueError as e:
    # Invalid URL or parameters
    print(f"Invalid input: {e}")
except RequestException as e:
    # Network error
    print(f"Network error: {e}")
except PermissionError as e:
    # Cannot write file
    print(f"Permission denied: {e}")
except OSError as e:
    # Other file system error
    print(f"File error: {e}")
```

## API Reference

### `save_page_to_txt(url, output_file, timeout=30, overwrite=True)`

Main function to save web page content to text file.

**Parameters:**
- `url` (str): URL of page to save
- `output_file` (str): Path to output text file
- `timeout` (int): Request timeout in seconds (default: 30)
- `overwrite` (bool): Whether to overwrite existing file (default: True)

**Returns:** `bool` - True if successful

**Raises:**
- `ValueError`: On invalid inputs
- `requests.RequestException`: On network errors
- `OSError`: On file system errors

### `fetch_page_content(url, timeout=30)`

Fetch HTML content from URL.

**Parameters:**
- `url` (str): The URL to fetch
- `timeout` (int): Request timeout in seconds

**Returns:** `str` - Raw HTML content

**Raises:**
- `requests.RequestException`: On network errors
- `ValueError`: On invalid URL

### `extract_text_from_html(html_content)`

Extract plain text from HTML content.

**Parameters:**
- `html_content` (str): Raw HTML string

**Returns:** `str` - Extracted plain text with whitespace normalized

### `save_text_to_file(text, file_path, overwrite=True)`

Save text content to file.

**Parameters:**
- `text` (str): Content to save
- `file_path` (str): Destination file path
- `overwrite` (bool): Whether to overwrite existing file

**Raises:**
- `FileExistsError`: If file exists and overwrite=False
- `PermissionError`: If cannot write to file
- `OSError`: On other file system errors

## Development

### Running Tests

Run all tests:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=src/page_saver --cov-report=html
```

Run specific test file:
```bash
pytest tests/test_fetch.py
```

Run tests matching a pattern:
```bash
pytest -k "test_fetch"
```

### Code Quality

Format code with Black:
```bash
black src/ tests/
```

Run type checking with mypy:
```bash
mypy src/
```

Run linting with flake8:
```bash
flake8 src/ tests/
```

## Project Structure

```
job_scraper/
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── src/
│   └── page_saver/
│       ├── __init__.py
│       └── saver.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_fetch.py
    ├── test_extract.py
    ├── test_save.py
    └── test_integration.py
```

## Requirements

- Python 3.8+
- requests >= 2.31.0
- beautifulsoup4 >= 4.12.0
- lxml >= 4.9.0

## Test Coverage

Current test coverage: 95%+
- 26+ test cases covering all functionality
- Unit tests for each function
- Integration tests for complete workflow
- Error handling tests

## License

This project is provided as-is for educational and personal use.

## Contributing

This project follows Test-Driven Development (TDD):
1. Write test first (it will fail)
2. Write minimal code to pass the test
3. Refactor while keeping tests green
4. Repeat for next feature

## Future Enhancements

- CLI interface
- JavaScript-rendered pages support
- Batch processing multiple URLs
- Format preservation (Markdown output)
- Async/await support
- Retry with exponential backoff
