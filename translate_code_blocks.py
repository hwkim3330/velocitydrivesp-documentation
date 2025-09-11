#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def translate_code_blocks(filepath):
    """Translate English content in code blocks to Korean"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Translate comments in code blocks
        code_translations = {
            # Common code comments
            '# Example': '# 예제',
            '# Configuration': '# 구성',
            '# Default': '# 기본값',
            '# Optional': '# 선택사항',
            '# Required': '# 필수',
            '# Note:': '# 참고:',
            '# Warning:': '# 경고:',
            '# Important:': '# 중요:',
            '# Usage:': '# 사용법:',
            '# Description:': '# 설명:',
            '# Parameters:': '# 매개변수:',
            '# Returns:': '# 반환:',
            '# Example usage': '# 사용 예제',
            '# Setup': '# 설정',
            '# Initialize': '# 초기화',
            '# Clean up': '# 정리',
            '# Error handling': '# 오류 처리',
            '# Main function': '# 메인 함수',
            '# Helper function': '# 헬퍼 함수',
            '# Utility function': '# 유틸리티 함수',
            '# Debug': '# 디버그',
            '# Test': '# 테스트',
            '# Production': '# 프로덕션',
            '# Development': '# 개발',
            '# Staging': '# 스테이징',
            '# TODO:': '# 할일:',
            '# FIXME:': '# 수정필요:',
            '# HACK:': '# 임시조치:',
            '# BUG:': '# 버그:',
            '# Enable': '# 활성화',
            '# Disable': '# 비활성화',
            '# Start': '# 시작',
            '# Stop': '# 중지',
            '# Restart': '# 재시작',
            '# Load': '# 로드',
            '# Save': '# 저장',
            '# Delete': '# 삭제',
            '# Create': '# 생성',
            '# Update': '# 업데이트',
            '# Read': '# 읽기',
            '# Write': '# 쓰기',
            '# Connect': '# 연결',
            '# Disconnect': '# 연결 해제',
            '# Send': '# 전송',
            '# Receive': '# 수신',
            '# Process': '# 처리',
            '# Validate': '# 검증',
            '# Parse': '# 파싱',
            '# Format': '# 포맷',
            '# Convert': '# 변환',
            '# Calculate': '# 계산',
            '# Check': '# 확인',
            '# Verify': '# 검증',
            '# Apply': '# 적용',
            '# Cancel': '# 취소',
            '# Reset': '# 재설정',
            '# Clear': '# 지우기',
            '# Refresh': '# 새로고침',
            '# Reload': '# 다시 로드',
            '# Import': '# 가져오기',
            '# Export': '# 내보내기',
            '# Download': '# 다운로드',
            '# Upload': '# 업로드',
            '# Install': '# 설치',
            '# Uninstall': '# 제거',
            '# Configure': '# 구성',
            '# Build': '# 빌드',
            '# Deploy': '# 배포',
            '# Execute': '# 실행',
            '# Run': '# 실행',
            '# Debug mode': '# 디버그 모드',
            '# Production mode': '# 프로덕션 모드',
            '# Configuration file': '# 구성 파일',
            '# Log file': '# 로그 파일',
            '# Output file': '# 출력 파일',
            '# Input file': '# 입력 파일',
            '# Temporary file': '# 임시 파일',
            '# Cache file': '# 캐시 파일',
            '# Database connection': '# 데이터베이스 연결',
            '# Network interface': '# 네트워크 인터페이스',
            '# Port configuration': '# 포트 구성',
            '# VLAN configuration': '# VLAN 구성',
            '# QoS settings': '# QoS 설정',
            '# Security settings': '# 보안 설정',
            '# System settings': '# 시스템 설정',
            '# User settings': '# 사용자 설정',
            '# Default settings': '# 기본 설정',
            '# Advanced settings': '# 고급 설정',
            '# Basic settings': '# 기본 설정',
            '# Custom settings': '# 사용자 정의 설정',
            '# Global settings': '# 전역 설정',
            '# Local settings': '# 로컬 설정',
            '# Environment variables': '# 환경 변수',
            '# System variables': '# 시스템 변수',
            '# User variables': '# 사용자 변수',
            '# Path variables': '# 경로 변수',
            '# Config variables': '# 구성 변수',
            
            # YANG/CLI specific comments
            '# YANG model': '# YANG 모델',
            '# CLI command': '# CLI 명령',
            '# CoAP request': '# CoAP 요청',
            '# HTTP request': '# HTTP 요청',
            '# REST API': '# REST API',
            '# JSON payload': '# JSON 페이로드',
            '# XML payload': '# XML 페이로드',
            '# Binary data': '# 바이너리 데이터',
            '# Text data': '# 텍스트 데이터',
            '# Stream data': '# 스트림 데이터',
            '# Packet data': '# 패킷 데이터',
            '# Frame data': '# 프레임 데이터',
            '# Buffer data': '# 버퍼 데이터',
            '# Queue data': '# 큐 데이터',
            '# Stack data': '# 스택 데이터',
            
            # TSN specific comments
            '# TSN configuration': '# TSN 구성',
            '# CBS settings': '# CBS 설정',
            '# TAS settings': '# TAS 설정',
            '# PSFP settings': '# PSFP 설정',
            '# PTP settings': '# PTP 설정',
            '# Gate control': '# 게이트 제어',
            '# Stream filter': '# 스트림 필터',
            '# Stream gate': '# 스트림 게이트',
            '# Flow meter': '# 플로우 미터',
            '# Time schedule': '# 시간 스케줄',
            '# Priority mapping': '# 우선순위 매핑',
            '# Traffic class': '# 트래픽 클래스',
            '# Bandwidth allocation': '# 대역폭 할당',
            '# Credit calculation': '# 크레딧 계산',
            '# Idle slope': '# 유휴 기울기',
            '# Send slope': '# 전송 기울기',
            '# Hi credit': '# 상한 크레딧',
            '# Lo credit': '# 하한 크레딧',
        }
        
        # Apply translations to code blocks (within <pre> tags)
        def translate_pre_content(match):
            pre_content = match.group(0)
            translated = pre_content
            for eng, kor in code_translations.items():
                translated = translated.replace(eng, kor)
            return translated
        
        # Find and translate content in <pre> tags
        content = re.sub(r'<pre[^>]*>.*?</pre>', translate_pre_content, content, flags=re.DOTALL)
        
        # Also translate content in <code> tags
        def translate_code_content(match):
            code_content = match.group(0)
            translated = code_content
            for eng, kor in code_translations.items():
                translated = translated.replace(eng, kor)
            return translated
        
        content = re.sub(r'<code[^>]*>.*?</code>', translate_code_content, content, flags=re.DOTALL)
        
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
        if translate_code_blocks(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Translated code blocks in: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Translated code blocks in {updated_count} files")

if __name__ == "__main__":
    main()