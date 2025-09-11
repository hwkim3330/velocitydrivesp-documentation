# VelocityDRIVE-SP 문서

이 저장소는 VelocityDRIVE-SP 문서를 게시하는 데 사용됩니다.

문서를 확인하려면 다음 링크를 사용하세요: https://hwkim3330.github.io/velocitydrivesp-documentation/index.html

## 소개

VelocityDRIVE-SP는 Microchip의 고급 네트워크 스위치 솔루션입니다. 이 문서는 다음을 포함합니다:

- **시작 가이드**: VelocityDRIVE-SP를 처음 사용하는 사용자를 위한 가이드
- **구성 가이드**: 인터페이스, L2/L3 전달, TSN, 관리 기능 설정
- **기술 문서**: YANG, CoAP, MUP1 등 기술적 세부사항
- **평가 보드 가이드**: LAN966x, LAN969x 평가 보드 사용법
- **디버깅 도구**: 레지스터 액세스, 추적 기능
- **맞춤 설정**: 보드 구성 및 소프트웨어 변형

## 문서 구조

```
vd-docs/
├── 2025.03/        # 2025년 3월 릴리스
├── 2025.06/        # 2025년 6월 릴리스
├── _attachments/   # 첨부 파일
├── _images/        # 이미지 파일
└── *.html          # 문서 페이지
```

## 주요 섹션

### 1. 시작하기
- [소개](vd-docs/doc-intro.html)
- [시작 가이드](vd-docs/doc-getting-started.html)
- [릴리스 노트](vd-docs/doc-cg-relnote.html)

### 2. 구성 가이드
- **인터페이스 구성**
  - [네이밍](vd-docs/doc-cg-if-naming.html)
  - [포트](vd-docs/doc-cg-if-port.html)
  - [QoS](vd-docs/doc-cg-if-qos.html)
  - [링크 집계](vd-docs/doc-cg-if-aggr.html)
  
- **L2 전달**
  - [FDB](vd-docs/doc-cg-l2-fdb.html)
  - [VLAN](vd-docs/doc-cg-l2-vlan.html)
  - [미러링](vd-docs/doc-cg-l2-mirror.html)
  - [ACL](vd-docs/doc-cg-l2-acl.html)
  - [RedBox](vd-docs/doc-cg-l2-redbox.html)
  
- **L3 전달 (라우팅)**
  - [L3 구성](vd-docs/doc-cg-l3.html)
  
- **TSN (Time-Sensitive Networking)**
  - [PTP/IEEE1588](vd-docs/doc-cg-tsn-1588.html)
  - [PSFP](vd-docs/doc-cg-tsn-psfp.html)
  - [TAS](vd-docs/doc-cg-tsn-tas.html)
  
- **관리**
  - [시스템](vd-docs/doc-cg-mgmt-system.html)
  - [IP 관리](vd-docs/doc-cg-mgmt-ip.html)
  - [LLDP](vd-docs/doc-cg-mgmt-lldp.html)
  - [펌웨어 업데이트](vd-docs/doc-cg-mgmt-fwup.html)
  - [하드웨어](vd-docs/doc-cg-mgmt-hw.html)
  - [사이버보안](vd-docs/doc-cg-mgmt-cy.html)
  - [CoAP](vd-docs/doc-cg-mgmt-coap.html)

### 3. 평가 보드
- **LAN966x 시리즈**
  - [LAN966x 개요](vd-docs/doc-evb-lan966x.html)
  - [디브릭](vd-docs/doc-evb-lan966x-debrick.html)
  - [펌웨어 파일](vd-docs/doc-evb-lan966x-fw-files.html)
  - [스트래핑](vd-docs/doc-evb-lan966x-strapping.html)
  
- **LAN969x 시리즈**
  - [LAN969x 개요](vd-docs/doc-evb-lan969x.html)
  - [디브릭](vd-docs/doc-evb-lan969x-debrick.html)
  - [펌웨어 파일](vd-docs/doc-evb-lan969x-fw-files.html)
  - [스트래핑](vd-docs/doc-evb-lan969x-strapping.html)
  - [평가 보드 모델](vd-docs/doc-evb-lan969x-ev09p11a.html)

### 4. 기술 문서
- [YANG](vd-docs/doc-tech-yang.html)
- [CoAP](vd-docs/doc-tech-coap.html)
- [MUP1](vd-docs/doc-tech-mup1.html)
- [명령 완성](vd-docs/doc-tech-cc.html)

### 5. 디버깅
- [레지스터 액세스](vd-docs/doc-dbg-regaccess.html)
- [추적](vd-docs/doc-dbg-trace.html)

### 6. 맞춤 설정
- [맞춤 설정 개요](vd-docs/doc-tailor.html)
- [보드 구성](vd-docs/doc-tailor-boardconf.html)
- [시작 가이드](vd-docs/doc-tailor-getting-started.html)
- [소프트웨어 변형](vd-docs/doc-tailor-sw-variants.html)

### 7. 추가 정보
- [소프트웨어 패킷](vd-docs/doc-sw-packets.html)
- [SBOM](vd-docs/doc-sw-sbom.html)
- [지원 - GitHub](vd-docs/doc-sup-gh.html)
- [지원 - 문의](vd-docs/doc-sup-ct.html)

## 버전 정보

현재 문서는 다음 버전을 포함합니다:
- **2025.03**: 2025년 3월 릴리스
- **2025.06**: 2025년 6월 릴리스 (최신)

각 버전별 문서는 해당 버전 폴더에서 확인할 수 있습니다.

## 라이선스

이 문서는 Microchip Technology Inc.의 소유입니다. 자세한 라이선스 정보는 각 문서 파일을 참조하세요.

## 지원

- **GitHub Issues**: [이슈 제출](https://github.com/hwkim3330/velocitydrivesp-documentation/issues)
- **Microchip 지원**: [공식 지원 페이지](https://www.microchip.com/support)

## 기여

문서 개선을 위한 기여를 환영합니다. Pull Request를 제출하거나 Issue를 등록해주세요.

---

*이 문서는 Microchip의 VelocityDRIVE-SP 공식 문서의 한국어 번역본입니다.*