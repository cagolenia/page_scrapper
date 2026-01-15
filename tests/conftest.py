import pytest


@pytest.fixture
def sample_html():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Test Page</title>
        <style>body { color: red; }</style>
    </head>
    <body>
        <h1>Test Heading</h1>
        <p>This is a test paragraph.</p>
        <script>console.log('test');</script>
    </body>
    </html>
    """


@pytest.fixture
def expected_text():
    return "Test Page\nTest Heading\nThis is a test paragraph."


@pytest.fixture
def sample_url():
    return "https://example.com/test"
