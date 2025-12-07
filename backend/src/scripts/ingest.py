import os
import glob
import frontmatter

def get_markdown_files(docs_path="frontend/docs"):
    """
    Finds all markdown files in the specified docs path.
    """
    markdown_files = glob.glob(os.path.join(docs_path, '**/*.md'), recursive=True)
    return markdown_files

def parse_markdown_file(filepath):
    """
    Parses a markdown file to extract frontmatter and content.
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        post = frontmatter.load(f)
    return post

if __name__ == "__main__":
    docs_path = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'frontend', 'docs')
    print(f"Scanning for markdown files in: {docs_path}")
    
    markdown_files = get_markdown_files(docs_path)
    if not markdown_files:
        print("No markdown files found. Ensure 'frontend/docs' contains your content.")
    
    for md_file in markdown_files:
        print(f"Found: {md_file}")
        try:
            post = parse_markdown_file(md_file)
            print(f"  Title: {post.metadata.get('title', 'N/A')}")
            print(f"  Content length: {len(post.content)} characters")
        except Exception as e:
            print(f"  Error parsing {md_file}: {e}")
