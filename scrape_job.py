"""
Script to scrape a specific job posting
"""

from src.page_saver import save_page_to_txt

# Job posting URL
url = "change_it_to_the_job_posting_url_you_want_to_scrape"
output_file = "job_posting.txt"

print(f"Scraping job posting from: {url}")
print(f"Saving to: {output_file}")
print()

try:
    success = save_page_to_txt(url, output_file, timeout=30, overwrite=True)
    
    if success:
        print("✓ Successfully saved job posting!")
        print(f"✓ Content saved to: {output_file}")
        
        # Show a preview of the content
        with open(output_file, 'r', encoding='utf-8') as f:
            content = f.read()
            preview_length = 500
            print(f"\nPreview (first {preview_length} characters):")
            print("-" * 50)
            print(content[:preview_length])
            if len(content) > preview_length:
                print(f"... ({len(content) - preview_length} more characters)")
    else:
        print("✗ Failed to save job posting")
        
except ValueError as e:
    print(f"✗ Invalid input: {e}")
except Exception as e:
    print(f"✗ Error: {type(e).__name__}: {e}")
