#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Complete translation dictionary
translations = {
    # Title translations
    'Getting Started :: VelocityDRIVE-SP Documentation': '시작 가이드 :: VelocityDRIVE-SP 문서',
    'Introduction :: VelocityDRIVE-SP Documentation': '소개 :: VelocityDRIVE-SP 문서',
    'Configuration Guides :: VelocityDRIVE-SP Documentation': '구성 가이드 :: VelocityDRIVE-SP 문서',
    'Release Notes :: VelocityDRIVE-SP Documentation': '릴리스 노트 :: VelocityDRIVE-SP 문서',
    'Interface :: VelocityDRIVE-SP Documentation': '인터페이스 :: VelocityDRIVE-SP 문서',
    'L2 Forwarding :: VelocityDRIVE-SP Documentation': 'L2 전달 :: VelocityDRIVE-SP 문서',
    'L3 Forwarding :: VelocityDRIVE-SP Documentation': 'L3 전달 :: VelocityDRIVE-SP 문서',
    'TSN :: VelocityDRIVE-SP Documentation': 'TSN :: VelocityDRIVE-SP 문서',
    'Management :: VelocityDRIVE-SP Documentation': '관리 :: VelocityDRIVE-SP 문서',
    'EVBs :: VelocityDRIVE-SP Documentation': '평가 보드 :: VelocityDRIVE-SP 문서',
    'Tailoring :: VelocityDRIVE-SP Documentation': 'SW 사용자 정의 :: VelocityDRIVE-SP 문서',
    'Debugging :: VelocityDRIVE-SP Documentation': 'SW 디버깅 :: VelocityDRIVE-SP 문서',
    'Support :: VelocityDRIVE-SP Documentation': '지원 도구 :: VelocityDRIVE-SP 문서',
    'Technical :: VelocityDRIVE-SP Documentation': '기술 :: VelocityDRIVE-SP 문서',
    
    # Navigation text
    'VelocityDRIVE-SP Documentation': 'VelocityDRIVE-SP 문서',
    'Documentation': '문서',
    'Getting Started': '시작 가이드',
    'Introduction': '소개',
    'Configuration Guides': '구성 가이드',
    'Release Notes': '릴리스 노트',
    'Interface': '인터페이스',
    'L2 Forwarding': 'L2 전달',
    'L3 Forwarding (Routing)': 'L3 전달 (라우팅)',
    'L3 Forwarding': 'L3 전달',
    'Management': '관리',
    'EVBs': '평가 보드',
    'Evaluation Boards': '평가 보드',
    'SW Tailoring': 'SW 사용자 정의',
    'Tailoring': 'SW 사용자 정의',
    'SW Debugging': 'SW 디버깅',
    'Debugging': 'SW 디버깅',
    'Support Tools': '지원 도구',
    'Support': '지원 도구',
    'Technical': '기술',
    'SW Packets': 'SW 패킷',
    
    # Specific navigation items
    'Naming': '명명',
    'Port': '포트',
    'QoS': 'QoS',
    'Link Aggregation': '링크 집계',
    'FDB': 'FDB',
    'VLAN': 'VLAN',
    'Mirroring': '미러링',
    'ACL': 'ACL',
    'RedBox': 'RedBox',
    'System': '시스템',
    'IP Based Management': 'IP 기반 관리',
    'Securing CoAP': 'CoAP 보안',
    'LLDP': 'LLDP',
    'CORECONF Yang': 'CORECONF YANG',
    'Firmware update': '펌웨어 업데이트',
    'Hardware': '하드웨어',
    'PTP/IEEE1588': 'PTP/IEEE1588',
    'TAS': 'TAS',
    'PSFP': 'PSFP',
    'Yang Catalog': 'YANG 카탈로그',
    'SBOM': 'SBOM',
    'LAN966x EVB': 'LAN966x EVB',
    'LAN969x EVB': 'LAN969x 평가보드',
    'EVB-LAN9662-EndNode': 'EVB-LAN9662-EndNode',
    'FW File Types': '펌웨어 파일 유형',
    'Strapping Modes': '스트래핑 모드',
    'Flashing and Debrick': '플래싱 및 디브릭',
    'Board Configuration': '보드 구성',
    'SW Variants': 'SW 변형',
    'Trace': '추적',
    'Register Access': '레지스터 액세스',
    'VelocityDRIVE-CT': 'VelocityDRIVE-CT',
    'Support Scripts': '지원 스크립트',
    'YANG': 'YANG',
    'CORECONF': 'CORECONF',
    
    # Page content
    'Search the docs': '문서 검색',
    'Toggle navigation': '네비게이션 토글',
    'Toggle expand/collapse': '확장/축소 토글',
    'Current': '현재',
    'Latest': '최신',
    'Default': '기본값',
    'This page was built using': '이 페이지는 다음을 사용하여 제작되었습니다',
    'Search placeholder': '문서 검색',
    
    # Breadcrumb placeholders
    'Home': '홈',
    'Docs': '문서',
    
    # Content specific
    'Overview': '개요',
    'Prerequisites': '사전 요구사항',
    'Configuration': '구성',
    'Examples': '예제',
    'Troubleshooting': '문제 해결',
    'Reference': '참조',
    'Installation': '설치',
    'Setup': '설정',
    'Testing': '테스트',
    'Validation': '검증',
}

def translate_file(filepath):
    """Translate HTML file content comprehensively"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # 1. Title translations
        for eng, kor in translations.items():
            # Translate page titles
            content = re.sub(
                f'<title>{re.escape(eng)}</title>',
                f'<title>{kor}</title>',
                content,
                flags=re.IGNORECASE
            )
            
            # Translate navigation links
            content = re.sub(
                f'(<a[^>]*class="nav-link"[^>]*>){re.escape(eng)}(</a>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE
            )
            
            # Translate span text
            content = re.sub(
                f'(<span[^>]*class="nav-text"[^>]*>){re.escape(eng)}(</span>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE
            )
            
            # Translate breadcrumb links
            content = re.sub(
                f'(<a[^>]*href="[^"]*"[^>]*>){re.escape(eng)}(</a>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE
            )
            
            # Translate navbar brand
            content = re.sub(
                f'(<a[^>]*class="navbar-item"[^>]*>){re.escape(eng)}(</a>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE
            )
            
            # Translate general text content
            content = re.sub(
                f'>{re.escape(eng)}<',
                f'>{kor}<',
                content,
                flags=re.IGNORECASE
            )
        
        # 2. Specific HTML element translations
        # Search placeholder
        content = re.sub(
            r'placeholder="[^"]*"',
            'placeholder="문서 검색"',
            content
        )
        
        # Aria labels
        content = re.sub(
            r'aria-label="Toggle navigation"',
            'aria-label="네비게이션 토글"',
            content
        )
        
        content = re.sub(
            r'aria-label="Toggle expand/collapse"',
            'aria-label="확장/축소 토글"',
            content
        )
        
        # Page version text
        content = re.sub(
            r'title="Show other versions of page"',
            'title="페이지의 다른 버전 보기"',
            content
        )
        
        # Footer text
        content = re.sub(
            r'This page was built using',
            '이 페이지는 다음을 사용하여 제작되었습니다',
            content
        )
        
        # 3. Handle common English patterns in content
        # Headers and section titles
        section_titles = {
            'What is VelocityDRIVE': 'VelocityDRIVE란',
            'License': '라이선스',
            'Audience': '대상 독자',
            'Product Context': '제품 컨텍스트',
            'Document Overview': '문서 개요',
            'Quick Start': '빠른 시작',
            'Installation Guide': '설치 가이드',
            'Configuration Examples': '구성 예제',
            'Advanced Configuration': '고급 구성',
            'Performance Tuning': '성능 조정',
            'Best Practices': '모범 사례',
            'Common Issues': '일반적인 문제',
            'FAQ': '자주 묻는 질문',
            'See also': '참고',
            'Note': '참고',
            'Warning': '경고',
            'Important': '중요',
            'Example': '예제',
            'Tip': '팁',
        }
        
        for eng, kor in section_titles.items():
            # Header tags
            content = re.sub(
                f'(<h[1-6][^>]*>.*?){re.escape(eng)}(.*?</h[1-6]>)',
                f'\\1{kor}\\2',
                content,
                flags=re.IGNORECASE | re.DOTALL
            )
            
            # Strong/bold text
            content = re.sub(
                f'(<strong[^>]*>){re.escape(eng)}(</strong>)',
                f'\\1{kor}\\2',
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
        if translate_file(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Updated: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Translated {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()