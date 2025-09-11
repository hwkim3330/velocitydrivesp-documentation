#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
from pathlib import Path

# 번역 매핑
translations = {
    # 네비게이션 메뉴
    'VelocityDRIVE-SP Documentation': 'VelocityDRIVE-SP 문서',
    'Search the docs': '문서 검색',
    'Documentation': '문서',
    'Introduction': '소개',
    'Getting Started': '시작 가이드',
    'Release note': '릴리스 노트',
    'Configuration Guides': '구성 가이드',
    'Interface': '인터페이스',
    'Naming': '네이밍',
    'Port': '포트',
    'Link aggregation': '링크 집계',
    'L2 Forwarding': 'L2 전달',
    'FDB': 'FDB',
    'VLAN': 'VLAN',
    'Mirroring': '미러링',
    'ACL': 'ACL',
    'RedBox': 'RedBox',
    'L3 Forwarding \\(routing\\)': 'L3 전달 (라우팅)',
    'TSN': 'TSN',
    'PTP/IEEE1588': 'PTP/IEEE1588',
    'PSFP': 'PSFP',
    'TAS': 'TAS',
    'Management': '관리',
    'System': '시스템',
    'IP': 'IP',
    'LLDP': 'LLDP',
    'Firmware Update': '펌웨어 업데이트',
    'Hardware': '하드웨어',
    'Cyber Security': '사이버보안',
    'CoAP': 'CoAP',
    'Evaluation boards': '평가 보드',
    'LAN966x EVBs': 'LAN966x 평가보드',
    'Debrick': '디브릭',
    'Firmware files': '펌웨어 파일',
    'Strapping': '스트래핑',
    'LAN969x EVBs': 'LAN969x 평가보드',
    'LAN9662 EV09D37A': 'LAN9662 EV09D37A',
    'LAN969x EV09P11A': 'LAN969x EV09P11A',
    'LAN969x EV23X71A': 'LAN969x EV23X71A',
    'LAN969x EV89P81A': 'LAN969x EV89P81A',
    'Technology': '기술',
    'YANG': 'YANG',
    'MUP1': 'MUP1',
    'Command completion': '명령 완성',
    'Debug': '디버그',
    'Register access': '레지스터 액세스',
    'Trace': '추적',
    'Tailoring': '맞춤 설정',
    'Board Configuration': '보드 구성',
    'Getting started': '시작하기',
    'Software variants': '소프트웨어 변형',
    'Software': '소프트웨어',
    'Packets': '패킷',
    'SBOM': 'SBOM',
    'Support': '지원',
    'GitHub': 'GitHub',
    'Contact': '문의',
    
    # 페이지 제목
    'Switch Configuration Guide': '스위치 구성 가이드',
    'Switch L2 Forwarding': '스위치 L2 전달',
    'Switch ACL': '스위치 ACL',
    'Quality Of Service': 'QoS (서비스 품질)',
    'Management System': '관리 시스템',
    'Management IP': '관리 IP',
    
    # 버튼 및 UI
    'Toggle main menu': '메인 메뉴 토글',
    'Toggle expand/collapse all': '모두 펼치기/접기 토글',
    
    # 브레드크럼
    'Home': '홈',
    
    # 기타 공통 텍스트
    'Overview': '개요',
    'Prerequisites': '전제 조건',
    'Examples': '예제',
    'Example': '예제',
    'Note': '참고',
    'Warning': '경고',
    'Important': '중요',
    'Tip': '팁',
    'See also': '참고 항목',
    'Table of Contents': '목차',
}

def translate_file(filepath):
    """HTML 파일의 텍스트를 한글로 번역"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # 번역 적용
        for eng, kor in translations.items():
            # 네비게이션 링크 텍스트
            content = re.sub(
                f'(<a[^>]*class="nav-link"[^>]*>){eng}(</a>)',
                f'\\1{kor}\\2',
                content
            )
            content = re.sub(
                f'(<a[^>]*class="nav-text"[^>]*>){eng}(</a>)',
                f'\\1{kor}\\2',
                content
            )
            
            # span.nav-text
            content = re.sub(
                f'(<span[^>]*class="nav-text"[^>]*>){eng}(</span>)',
                f'\\1{kor}\\2',
                content
            )
            
            # 브레드크럼
            content = re.sub(
                f'(<a[^>]*class="breadcrumb"[^>]*>){eng}(</a>)',
                f'\\1{kor}\\2',
                content
            )
            
            # 타이틀
            content = re.sub(
                f'(<h3[^>]*class="title"[^>]*><a[^>]*>){eng}(</a></h3>)',
                f'\\1{kor}\\2',
                content
            )
            
            # navbar-item
            content = re.sub(
                f'(<a[^>]*class="navbar-item"[^>]*>){eng}(</a>)',
                f'\\1{kor}\\2',
                content
            )
            
            # placeholder
            if eng == 'Search the docs':
                content = re.sub(
                    r'placeholder="Search the docs"',
                    f'placeholder="{kor}"',
                    content
                )
            
            # aria-label
            if eng in ['Toggle main menu', 'Toggle expand/collapse all']:
                content = re.sub(
                    f'aria-label="{eng}"',
                    f'aria-label="{kor}"',
                    content
                )
        
        # 파일이 변경된 경우에만 저장
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        return False
        
    except Exception as e:
        print(f"Error processing {filepath}: {e}")
        return False

def main():
    """모든 HTML 파일 번역"""
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    vd_docs_dir = Path('vd-docs')
    
    if not vd_docs_dir.exists():
        print("vd-docs directory not found.")
        return
    
    # 모든 HTML 파일 찾기
    html_files = list(vd_docs_dir.glob('**/*.html'))
    
    print(f"Found {len(html_files)} HTML files.")
    
    translated_count = 0
    for filepath in html_files:
        if translate_file(filepath):
            translated_count += 1
            print(f"Translated: {filepath.name}")
    
    print(f"\nTranslation complete: {translated_count} files")

if __name__ == '__main__':
    main()