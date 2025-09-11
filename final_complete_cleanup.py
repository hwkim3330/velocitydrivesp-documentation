#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def complete_cleanup(filepath):
    """Complete final cleanup of HTML files"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Remove all instances of "the " before HTML attributes
        content = re.sub(r'(\s+)the\s+([\w-]+="[^"]*")', r'\1\2', content)
        content = re.sub(r'(\s+)the\s+([\w-]+=[^\s>]*)', r'\1\2', content)
        
        # Fix specific corrupted HTML patterns
        content = re.sub(r'the\s+content="', 'content="', content)
        content = re.sub(r'the\s+class="', 'class="', content)
        content = re.sub(r'the\s+href="', 'href="', content)
        content = re.sub(r'the\s+src="', 'src="', content)
        content = re.sub(r'the\s+alt="', 'alt="', content)
        content = re.sub(r'the\s+title="', 'title="', content)
        content = re.sub(r'the\s+data-', 'data-', content)
        content = re.sub(r'the\s+aria-', 'aria-', content)
        content = re.sub(r'the\s+style="', 'style="', content)
        content = re.sub(r'the\s+type="', 'type="', content)
        content = re.sub(r'the\s+placeholder="', 'placeholder="', content)
        content = re.sub(r'the\s+id="', 'id="', content)
        content = re.sub(r'the\s+width="', 'width="', content)
        
        # Fix title issues
        content = re.sub(r':: the VelocityDRIVE-SP', ':: VelocityDRIVE-SP', content)
        
        # Fix style display issues
        content = re.sub(r'style="display:\s*the\s*none"', 'style="display: none"', content)
        
        # Clean up remaining "the " in HTML tags
        content = re.sub(r'(<[^>]*?)the\s+([^>]*>)', r'\1\2', content)
        
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        return False
    except Exception as e:
        print(f"Error processing {filepath}: {e}")
        return False

def main():
    # Target directory
    target_dir = r'C:\Users\parksik\velocitydrivesp-documentation\vd-docs\2025.06'
    
    if not os.path.exists(target_dir):
        print(f"Directory not found: {target_dir}")
        return
    
    # Find all HTML files
    html_files = []
    for root, dirs, files in os.walk(target_dir):
        for file in files:
            if file.endswith('.html'):
                html_files.append(os.path.join(root, file))
    
    print(f"Found {len(html_files)} HTML files in 2025.06")
    
    updated_count = 0
    for filepath in html_files:
        if complete_cleanup(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Cleaned: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Completed final cleanup of {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()