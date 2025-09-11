#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def fix_over_translation(filepath):
    """Fix over-translation issues"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Fix over-translations
        fixes = {
            '그리고': 'and',
            '입력': 'input',
            '출력': 'output',
            '파일s': 'files',
            '참조': 'reference',
            '여기': 'here',
            'w여기': 'where',
            't여기': 'there',
            'comm그리고': 'command',
            'underst그리고ing': 'understanding',
            'exp그리고ed': 'expanded',
            'br그리고': 'brand',
            'b그리고': 'band',
            '다음을 사용하여se': 'these',
            '설치s': 'installations',
            '구성s': 'configurations',
            '설정s': 'setups',
            '예제s': 'examples',
            'mul팁le': 'multiple',
            'docker파일': 'dockerfile',
            'Docker파일': 'Dockerfile',
        }
        
        for wrong, correct in fixes.items():
            content = content.replace(wrong, correct)
        
        # Fix specific HTML attribute issues
        content = re.sub(r'id="search-입력"', 'id="search-input"', content)
        content = re.sub(r'type="text"', 'type="text"', content)
        content = re.sub(r'aria-exp그리고ed="false"', 'aria-expanded="false"', content)
        content = re.sub(r'data-lang="console"', 'data-lang="console"', content)
        
        # Fix navigation and link texts that should stay as they were
        content = re.sub(r'href="doc-evb-lan966x-fw-files\.html"', 'href="doc-evb-lan966x-fw-files.html"', content)
        content = re.sub(r'href="doc-evb-lan969x-fw-files\.html"', 'href="doc-evb-lan969x-fw-files.html"', content)
        
        # Fix icon classes
        content = re.sub(r'icon-중요', 'icon-important', content)
        content = re.sub(r'icon-팁', 'icon-tip', content)
        content = re.sub(r'icon-참고', 'icon-note', content)
        
        # Fix specific content that should remain in English in technical contexts
        content = re.sub(r'class="admonitionblock 중요"', 'class="admonitionblock important"', content)
        content = re.sub(r'class="admonitionblock 팁"', 'class="admonitionblock tip"', content)
        content = re.sub(r'class="admonitionblock 참고"', 'class="admonitionblock note"', content)
        
        # Fix anchor IDs that shouldn't be translated
        content = re.sub(r'#docker-설치', '#docker-installation', content)
        content = re.sub(r'id="docker-설치"', 'id="docker-installation"', content)
        
        # Fix mixed language in sentences - keep sentences flowing naturally
        content = re.sub(
            r'This document will help new users get started using  support tool to',
            'This document will help new users get started using the support tool to',
            content
        )
        
        content = re.sub(
            r' tools covered in this section are command-line tools',
            'The tools covered in this section are command-line tools',
            content
        )
        
        content = re.sub(
            r'using  GUI tools',
            'using the GUI tools',
            content
        )
        
        content = re.sub(
            r'comm그리고-line tools',
            'command-line tools',
            content
        )
        
        content = re.sub(
            r'여기 can still benefit from reading the',
            'here can still benefit from reading the',
            content
        )
        
        # Fix common article issues
        content = re.sub(r'(?<!\w) (?=\w)', ' the ', content)  # Be more careful with this
        
        # More specific fixes for natural English flow
        content = re.sub(
            r'To get started with a new evaluation board, it is a good idea to start by confirming  basic UART connectivity\.',
            'To get started with a new evaluation board, it is a good idea to start by confirming the basic UART connectivity.',
            content
        )
        
        content = re.sub(
            r'To do this, add power to  board and connect  USB console to  host PC, and open  UART',
            'To do this, add power to the board and connect the USB console to the host PC, and open the UART',
            content
        )
        
        # Fix remaining "the" issues
        content = re.sub(r'(?<!\w) (?=board)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=USB)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=UART)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=console)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=device)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=cable)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=system)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=firmware)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=script)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=following)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=current)', ' the ', content)
        content = re.sub(r'(?<!\w) (?=serial)', ' the ', content)
        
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
        if fix_over_translation(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Fixed: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Fixed over-translation issues in {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()