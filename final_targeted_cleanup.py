#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def fix_remaining_issues(filepath):
    """Fix remaining specific translation issues"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Fix specific title issues
        content = re.sub(r'시작 가이드 :: the VelocityDRIVE-SP 문서', '시작 가이드 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'소개 :: the VelocityDRIVE-SP 문서', '소개 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'구성 가이드 :: the VelocityDRIVE-SP 문서', '구성 가이드 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'릴리스 노트 :: the VelocityDRIVE-SP 문서', '릴리스 노트 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'평가 보드 :: the VelocityDRIVE-SP 문서', '평가 보드 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'SW 사용자 정의 :: the VelocityDRIVE-SP 문서', 'SW 사용자 정의 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'SW 디버깅 :: the VelocityDRIVE-SP 문서', 'SW 디버깅 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'지원 도구 :: the VelocityDRIVE-SP 문서', '지원 도구 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'기술 :: the VelocityDRIVE-SP 문서', '기술 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'인터페이스 :: the VelocityDRIVE-SP 문서', '인터페이스 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'L2 전달 :: the VelocityDRIVE-SP 문서', 'L2 전달 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'L3 전달 :: the VelocityDRIVE-SP 문서', 'L3 전달 :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'TSN :: the VelocityDRIVE-SP 문서', 'TSN :: VelocityDRIVE-SP 문서', content)
        content = re.sub(r'관리 :: the VelocityDRIVE-SP 문서', '관리 :: VelocityDRIVE-SP 문서', content)
        
        # Fix style attribute issues
        content = re.sub(r'style="display: the none"', 'style="display: none"', content)
        content = re.sub(r'style="display:the none"', 'style="display: none"', content)
        
        # Fix broken links
        content = re.sub(r'href="doc-cg-rel참고\.html"', 'href="doc-cg-relnote.html"', content)
        content = re.sub(r'doc-cg-rel참고\.html', 'doc-cg-relnote.html', content)
        
        # Fix aria-label issues
        content = re.sub(r'aria-label="모두 펼치기/접기 토글"', 'aria-label="확장/축소 토글"', content)
        content = re.sub(r'aria-label="메인 메뉴 토글"', 'aria-label="네비게이션 토글"', content)
        
        # Fix any remaining "the " before Korean text
        content = re.sub(r'the ([\u3131-\u318E\uAC00-\uD7A3]+)', r'\1', content)
        
        # Fix specific navigation text issues
        content = re.sub(r'<a class="nav-link" href="([^"]*)">(.*?)</a>', 
                        lambda m: f'<a class="nav-link" href="{m.group(1)}">{m.group(2).replace("the ", "")}</a>', 
                        content)
        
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
        if fix_remaining_issues(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Fixed: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Fixed remaining issues in {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()