#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def fix_html_attributes(filepath):
    """Fix corrupted HTML attributes"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Fix corrupted HTML attributes where "the" was incorrectly inserted
        attribute_fixes = [
            # Meta tag fixes
            (r'the content="([^"]*)"', r'content="\1"'),
            (r'the name="([^"]*)"', r'name="\1"'),
            (r'the charset="([^"]*)"', r'charset="\1"'),
            (r'the http-equiv="([^"]*)"', r'http-equiv="\1"'),
            
            # Link tag fixes
            (r'the rel="([^"]*)"', r'rel="\1"'),
            (r'the href="([^"]*)"', r'href="\1"'),
            (r'the type="([^"]*)"', r'type="\1"'),
            
            # Script tag fixes
            (r'the src="([^"]*)"', r'src="\1"'),
            (r'the async="([^"]*)"', r'async="\1"'),
            
            # General attribute fixes
            (r'the class="([^"]*)"', r'class="\1"'),
            (r'the id="([^"]*)"', r'id="\1"'),
            (r'the data-([^=]+)="([^"]*)"', r'data-\1="\2"'),
            (r'the aria-([^=]+)="([^"]*)"', r'aria-\1="\2"'),
            (r'the role="([^"]*)"', r'role="\1"'),
            (r'the title="([^"]*)"', r'title="\1"'),
            (r'the alt="([^"]*)"', r'alt="\1"'),
            (r'the placeholder="([^"]*)"', r'placeholder="\1"'),
            (r'the value="([^"]*)"', r'value="\1"'),
            (r'the style="([^"]*)"', r'style="\1"'),
            (r'the target="([^"]*)"', r'target="\1"'),
            
            # Form attributes
            (r'the method="([^"]*)"', r'method="\1"'),
            (r'the action="([^"]*)"', r'action="\1"'),
            (r'the enctype="([^"]*)"', r'enctype="\1"'),
            
            # Media attributes
            (r'the width="([^"]*)"', r'width="\1"'),
            (r'the height="([^"]*)"', r'height="\1"'),
            (r'the controls="([^"]*)"', r'controls="\1"'),
            
            # Table attributes
            (r'the colspan="([^"]*)"', r'colspan="\1"'),
            (r'the rowspan="([^"]*)"', r'rowspan="\1"'),
        ]
        
        for pattern, replacement in attribute_fixes:
            content = re.sub(pattern, replacement, content, flags=re.IGNORECASE)
        
        # Fix specific cases where "the" appears before opening tags
        content = re.sub(r'the <', '<', content)
        
        # Fix cases where "the" appears in between attribute assignments
        content = re.sub(r'(\w+)="([^"]*)" the (\w+)="([^"]*)"', r'\1="\2" \3="\4"', content)
        
        # Remove any remaining "the " that appears before attribute names within tags
        content = re.sub(r'(<[^>]*?)the ([a-zA-Z-]+="[^"]*"[^>]*>)', r'\1\2', content)
        
        # Fix double spaces that might have been created
        content = re.sub(r'  +', ' ', content)
        
        # Fix specific broken HTML structures
        content = re.sub(r'<meta the charset', '<meta charset', content)
        content = re.sub(r'<meta the name', '<meta name', content)
        content = re.sub(r'<meta the content', '<meta content', content)
        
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
        if fix_html_attributes(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Cleaned: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Fixed HTML attributes in {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()