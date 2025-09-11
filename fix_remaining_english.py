#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Extended translations for remaining English text
translations = {
    # Navigation and breadcrumbs
    'Configuration Guides': '구성 가이드',
    'IP Based Management': 'IP 기반 관리',
    'Interface counters': '인터페이스 카운터',
    
    # Technical terms in content
    'Getting Started': '시작 가이드',
    'Release Notes': '릴리스 노트',
    'Evaluation Boards': '평가 보드',
    'Software Package': '소프트웨어 패키지',
    'Technical Guides': '기술 가이드',
    'Support': '지원',
    'Tailoring': '맞춤 설정',
    'Debugging': '디버깅',
    
    # Common technical phrases
    'For more information': '자세한 정보는',
    'See also': '참고',
    'Example': '예제',
    'Note': '참고',
    'Warning': '경고',
    'Important': '중요',
    'Prerequisites': '사전 요구 사항',
    'Requirements': '요구 사항',
    'Overview': '개요',
    'Description': '설명',
    'Usage': '사용법',
    'Parameters': '매개변수',
    'Return values': '반환 값',
    'See the following': '다음을 참조하세요',
    'as shown below': '아래와 같이',
    'Default': '기본값',
    'Optional': '선택 사항',
    'Required': '필수',
    'Enabled': '활성화됨',
    'Disabled': '비활성화됨',
}

def fix_remaining_english(filepath):
    """Fix remaining English text in HTML files"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Apply translations
        for eng, kor in translations.items():
            # Fix breadcrumb links
            content = re.sub(
                f'(<a[^>]*href="[^"]*"[^>]*>){eng}(</a>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE
            )
            
            # Fix text in paragraphs and list items
            content = re.sub(
                f'(<p[^>]*>.*?){eng}(.*?</p>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE | re.DOTALL
            )
            
            content = re.sub(
                f'(<li[^>]*>.*?){eng}(.*?</li>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE | re.DOTALL
            )
            
            # Fix standalone text nodes
            content = re.sub(
                f'>{eng}<',
                f'>{kor}<',
                content,
                flags=re.IGNORECASE
            )
        
        # Special case for "Interface counters" in sentences
        content = re.sub(
            r'Interface counters of',
            '인터페이스 카운터 정보:',
            content,
            flags=re.IGNORECASE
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
        if fix_remaining_english(filepath):
            print(f"Updated: {filename}")
            updated_count += 1
    
    print(f"\n✅ Fixed remaining English text in {updated_count} files")

if __name__ == "__main__":
    main()