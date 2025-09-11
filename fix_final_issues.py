#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def fix_final_issues(filepath):
    """Fix final translation issues and mixed language text"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Fix the typo in release notes link
        content = content.replace('doc-cg-rel참고.html', 'doc-cg-relnote.html')
        
        # Fix mixed English/Korean phrases
        replacements = {
            '인터페이스 카운터 of the ports and the aggregation group are retrieved 아래와 같이': '포트와 집계 그룹의 인터페이스 카운터는 아래와 같이 조회됩니다',
            'Securing CoAP': 'CoAP 보안',
            'SW Packets': 'SW 패킷',
            'EVBs': '평가 보드',
            'FW File Types': '펌웨어 파일 유형',
            'Strapping Modes': '스트래핑 모드',
            'Flashing and Debrick': '플래싱 및 디브릭',
            'SW Variants': 'SW 변형',
            '지원 tools': '지원 도구',
            '지원 Scripts': '지원 스크립트',
            'Documentation': '문서',
            'mode: 활성화됨': 'mode: enabled',  # Keep technical values in English
            'CORECONF Yang': 'CORECONF YANG',
            'Yang 카탈로그': 'YANG 카탈로그',
            'document_개요': 'document_overview',
        }
        
        for eng, kor in replacements.items():
            content = content.replace(eng, kor)
        
        # Fix remaining "Documentation" in breadcrumbs and navigation
        content = re.sub(
            r'<a href="doc-intro\.html">Documentation</a>',
            '<a href="doc-intro.html">문서</a>',
            content
        )
        
        content = re.sub(
            r'<div class="title"><a href="doc-intro\.html">Documentation</a></div>',
            '<div class="title"><a href="doc-intro.html">문서</a></div>',
            content
        )
        
        content = re.sub(
            r'<span class="title">Documentation</span>',
            '<span class="title">문서</span>',
            content
        )
        
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        return False
    except Exception as e:
        print(f"Error processing {filepath}: {e}")
        return False

def main():
    vd_docs_dir = r'C:\Users\parksik\velocitydrivesp-documentation\vd-docs'
    
    if not os.path.exists(vd_docs_dir):
        print(f"Directory not found: {vd_docs_dir}")
        return
    
    html_files = [f for f in os.listdir(vd_docs_dir) if f.endswith('.html')]
    print(f"Found {len(html_files)} HTML files")
    
    updated_count = 0
    for filename in html_files:
        filepath = os.path.join(vd_docs_dir, filename)
        if fix_final_issues(filepath):
            print(f"Updated: {filename}")
            updated_count += 1
    
    print(f"\n✅ Fixed final issues in {updated_count} files")

if __name__ == "__main__":
    main()