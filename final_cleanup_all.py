#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def final_cleanup(filepath):
    """Final cleanup of all remaining English in HTML files"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # HTML attribute specific translations (preserve structure)
        # Only translate display text, not attribute names or values
        html_translations = {
            'type="image/x-icon"': 'type="image/x-icon"',  # Keep as is
            'class="article"': 'class="article"',  # Keep as is
            'class="header"': 'class="header"',  # Keep as is
            'class="navbar"': 'class="navbar"',  # Keep as is
            'class="navbar-brand"': 'class="navbar-brand"',  # Keep as is
            'class="navbar-item"': 'class="navbar-item"',  # Keep as is
            'class="field"': 'class="field"',  # Keep as is
            'class="body"': 'class="body"',  # Keep as is
            'class="nav-container"': 'class="nav-container"',  # Keep as is
            'class="nav"': 'class="nav"',  # Keep as is
            'class="panels"': 'class="panels"',  # Keep as is
            'class="nav-panel-menu is-active"': 'class="nav-panel-menu is-active"',  # Keep as is
            'class="nav-menu"': 'class="nav-menu"',  # Keep as is
            'class="nav-menu-toggle"': 'class="nav-menu-toggle"',  # Keep as is
            'class="title"': 'class="title"',  # Keep as is
            'class="nav-list"': 'class="nav-list"',  # Keep as is
            'class="nav-item"': 'class="nav-item"',  # Keep as is
            'data-depth="0"': 'data-depth="0"',  # Keep as is
            'data-depth="1"': 'data-depth="1"',  # Keep as is
            'data-depth="2"': 'data-depth="2"',  # Keep as is
            'aria-controls="topbar-nav"': 'aria-controls="topbar-nav"',  # Keep as is
            'aria-expanded="false"': 'aria-expanded="false"',  # Keep as is
            'aria-expanded="true"': 'aria-expanded="true"',  # Keep as is
            'style="display: none"': 'style="display: none"',  # Keep as is
            'data-panel="menu"': 'data-panel="menu"',  # Keep as is
        }
        
        # Text content translations (between tags)
        text_translations = {
            # Navigation and UI
            '>hide-for-print<': '>인쇄시 숨김<',
            'search hide-for-print': 'search hide-for-print',  # Keep class name
            '>search<': '>검색<',
            '>Search<': '>검색<',
            '>Documentation<': '>문서<',
            '>Configuration<': '>구성<',
            '>Settings<': '>설정<',
            '>Options<': '>옵션<',
            '>Tools<': '>도구<',
            '>Help<': '>도움말<',
            '>About<': '>정보<',
            '>Home<': '>홈<',
            '>Back<': '>뒤로<',
            '>Next<': '>다음<',
            '>Previous<': '>이전<',
            '>Up<': '>위로<',
            '>Down<': '>아래로<',
            '>Left<': '>왼쪽<',
            '>Right<': '>오른쪽<',
            '>Open<': '>열기<',
            '>Close<': '>닫기<',
            '>Save<': '>저장<',
            '>Cancel<': '>취소<',
            '>Apply<': '>적용<',
            '>Reset<': '>재설정<',
            '>Clear<': '>지우기<',
            '>Delete<': '>삭제<',
            '>Add<': '>추가<',
            '>Remove<': '>제거<',
            '>Edit<': '>편집<',
            '>Copy<': '>복사<',
            '>Paste<': '>붙여넣기<',
            '>Cut<': '>잘라내기<',
            '>Select<': '>선택<',
            '>All<': '>모두<',
            '>None<': '>없음<',
            '>Yes<': '>예<',
            '>No<': '>아니오<',
            '>OK<': '>확인<',
            '>Submit<': '>제출<',
            '>Continue<': '>계속<',
            '>Finish<': '>완료<',
            '>Start<': '>시작<',
            '>Stop<': '>중지<',
            '>Pause<': '>일시정지<',
            '>Resume<': '>재개<',
            '>Restart<': '>재시작<',
            '>Refresh<': '>새로고침<',
            '>Reload<': '>다시 로드<',
            '>Update<': '>업데이트<',
            '>Download<': '>다운로드<',
            '>Upload<': '>업로드<',
            '>Import<': '>가져오기<',
            '>Export<': '>내보내기<',
            '>Print<': '>인쇄<',
            '>Share<': '>공유<',
            '>Login<': '>로그인<',
            '>Logout<': '>로그아웃<',
            '>Register<': '>등록<',
            '>Profile<': '>프로필<',
            '>Account<': '>계정<',
            '>Dashboard<': '>대시보드<',
            '>Reports<': '>보고서<',
            '>Analytics<': '>분석<',
            '>Statistics<': '>통계<',
            '>Logs<': '>로그<',
            '>History<': '>기록<',
            '>Notifications<': '>알림<',
            '>Messages<': '>메시지<',
            '>Comments<': '>댓글<',
            '>Feedback<': '>피드백<',
            '>Support<': '>지원<',
            '>Contact<': '>연락처<',
            '>FAQ<': '>자주 묻는 질문<',
            '>Terms<': '>약관<',
            '>Privacy<': '>개인정보<',
            '>Security<': '>보안<',
            '>License<': '>라이선스<',
            '>Version<': '>버전<',
            '>Build<': '>빌드<',
            '>Release<': '>릴리스<',
            '>Changelog<': '>변경 로그<',
            '>Features<': '>기능<',
            '>Benefits<': '>이점<',
            '>Requirements<': '>요구사항<',
            '>Installation<': '>설치<',
            '>Configuration<': '>구성<',
            '>Usage<': '>사용법<',
            '>Examples<': '>예제<',
            '>Tutorials<': '>튜토리얼<',
            '>Guides<': '>가이드<',
            '>Reference<': '>참조<',
            '>API<': '>API<',
            '>SDK<': '>SDK<',
            '>CLI<': '>CLI<',
            '>GUI<': '>GUI<',
            '>Web<': '>웹<',
            '>Mobile<': '>모바일<',
            '>Desktop<': '>데스크톱<',
            '>Server<': '>서버<',
            '>Client<': '>클라이언트<',
            '>Database<': '>데이터베이스<',
            '>Network<': '>네트워크<',
            '>Storage<': '>저장소<',
            '>Memory<': '>메모리<',
            '>CPU<': '>CPU<',
            '>GPU<': '>GPU<',
            '>Hardware<': '>하드웨어<',
            '>Software<': '>소프트웨어<',
            '>Firmware<': '>펌웨어<',
            '>Driver<': '>드라이버<',
            '>Operating System<': '>운영 체제<',
            '>Application<': '>애플리케이션<',
            '>Service<': '>서비스<',
            '>Process<': '>프로세스<',
            '>Thread<': '>스레드<',
            '>Task<': '>작업<',
            '>Job<': '>작업<',
            '>Queue<': '>큐<',
            '>Stack<': '>스택<',
            '>Buffer<': '>버퍼<',
            '>Cache<': '>캐시<',
            '>Session<': '>세션<',
            '>Connection<': '>연결<',
            '>Request<': '>요청<',
            '>Response<': '>응답<',
            '>Error<': '>오류<',
            '>Warning<': '>경고<',
            '>Info<': '>정보<',
            '>Debug<': '>디버그<',
            '>Trace<': '>추적<',
            '>Monitor<': '>모니터<',
            '>Watch<': '>감시<',
            '>Alert<': '>경보<',
            '>Alarm<': '>알람<',
            '>Event<': '>이벤트<',
            '>Action<': '>동작<',
            '>Command<': '>명령<',
            '>Function<': '>함수<',
            '>Method<': '>메서드<',
            '>Property<': '>속성<',
            '>Variable<': '>변수<',
            '>Constant<': '>상수<',
            '>Parameter<': '>매개변수<',
            '>Argument<': '>인수<',
            '>Value<': '>값<',
            '>Key<': '>키<',
            '>Index<': '>인덱스<',
            '>Name<': '>이름<',
            '>Type<': '>유형<',
            '>Size<': '>크기<',
            '>Length<': '>길이<',
            '>Width<': '>너비<',
            '>Height<': '>높이<',
            '>Depth<': '>깊이<',
            '>Weight<': '>무게<',
            '>Color<': '>색상<',
            '>Style<': '>스타일<',
            '>Format<': '>형식<',
            '>Layout<': '>레이아웃<',
            '>Template<': '>템플릿<',
            '>Theme<': '>테마<',
            '>Mode<': '>모드<',
            '>State<': '>상태<',
            '>Status<': '>상태<',
            '>Level<': '>레벨<',
            '>Priority<': '>우선순위<',
            '>Order<': '>순서<',
            '>Sequence<': '>시퀀스<',
            '>Pattern<': '>패턴<',
            '>Rule<': '>규칙<',
            '>Policy<': '>정책<',
            '>Strategy<': '>전략<',
            '>Algorithm<': '>알고리즘<',
            '>Protocol<': '>프로토콜<',
            '>Standard<': '>표준<',
            '>Specification<': '>사양<',
            '>Implementation<': '>구현<',
            '>Integration<': '>통합<',
            '>Migration<': '>마이그레이션<',
            '>Deployment<': '>배포<',
            '>Production<': '>프로덕션<',
            '>Development<': '>개발<',
            '>Testing<': '>테스트<',
            '>Staging<': '>스테이징<',
            '>Sandbox<': '>샌드박스<',
            '>Environment<': '>환경<',
            '>Platform<': '>플랫폼<',
            '>Framework<': '>프레임워크<',
            '>Library<': '>라이브러리<',
            '>Module<': '>모듈<',
            '>Package<': '>패키지<',
            '>Component<': '>컴포넌트<',
            '>Plugin<': '>플러그인<',
            '>Extension<': '>확장<',
            '>Addon<': '>애드온<',
            '>Widget<': '>위젯<',
            '>Control<': '>컨트롤<',
            '>Panel<': '>패널<',
            '>Menu<': '>메뉴<',
            '>Toolbar<': '>도구 모음<',
            '>Sidebar<': '>사이드바<',
            '>Header<': '>헤더<',
            '>Footer<': '>푸터<',
            '>Content<': '>콘텐츠<',
            '>Body<': '>본문<',
            '>Main<': '>메인<',
            '>Section<': '>섹션<',
            '>Article<': '>문서<',
            '>Page<': '>페이지<',
            '>View<': '>보기<',
            '>List<': '>목록<',
            '>Table<': '>테이블<',
            '>Grid<': '>그리드<',
            '>Form<': '>폼<',
            '>Field<': '>필드<',
            '>Input<': '>입력<',
            '>Output<': '>출력<',
            '>Button<': '>버튼<',
            '>Link<': '>링크<',
            '>Image<': '>이미지<',
            '>Video<': '>비디오<',
            '>Audio<': '>오디오<',
            '>File<': '>파일<',
            '>Folder<': '>폴더<',
            '>Directory<': '>디렉토리<',
            '>Path<': '>경로<',
            '>URL<': '>URL<',
            '>URI<': '>URI<',
            '>IP<': '>IP<',
            '>Port<': '>포트<',
            '>Host<': '>호스트<',
            '>Domain<': '>도메인<',
            '>Subnet<': '>서브넷<',
            '>Gateway<': '>게이트웨이<',
            '>Router<': '>라우터<',
            '>Switch<': '>스위치<',
            '>Hub<': '>허브<',
            '>Bridge<': '>브리지<',
            '>Firewall<': '>방화벽<',
            '>Proxy<': '>프록시<',
            '>VPN<': '>VPN<',
            '>DNS<': '>DNS<',
            '>DHCP<': '>DHCP<',
            '>HTTP<': '>HTTP<',
            '>HTTPS<': '>HTTPS<',
            '>FTP<': '>FTP<',
            '>SSH<': '>SSH<',
            '>SSL<': '>SSL<',
            '>TLS<': '>TLS<',
            '>TCP<': '>TCP<',
            '>UDP<': '>UDP<',
            '>ICMP<': '>ICMP<',
            '>ARP<': '>ARP<',
            '>MAC<': '>MAC<',
            '>VLAN<': '>VLAN<',
            '>QoS<': '>QoS<',
            '>CoS<': '>CoS<',
            '>DSCP<': '>DSCP<',
            '>ToS<': '>ToS<',
            '>TTL<': '>TTL<',
            '>MTU<': '>MTU<',
            '>MSS<': '>MSS<',
            '>RTT<': '>RTT<',
            '>ACK<': '>ACK<',
            '>SYN<': '>SYN<',
            '>FIN<': '>FIN<',
            '>RST<': '>RST<',
            '>PSH<': '>PSH<',
            '>URG<': '>URG<',
            '>ECE<': '>ECE<',
            '>CWR<': '>CWR<',
            '>NS<': '>NS<',
        }
        
        # Apply text translations
        for eng, kor in text_translations.items():
            content = content.replace(eng, kor)
        
        # Remove standalone English articles and prepositions
        # But preserve them in HTML attributes
        articles_prepositions = [
            ' the ', ' a ', ' an ', ' of ', ' to ', ' in ', ' on ', ' at ', ' by ',
            ' for ', ' with ', ' from ', ' into ', ' onto ', ' upon ', ' over ',
            ' under ', ' through ', ' across ', ' between ', ' among ', ' within ',
            ' without ', ' during ', ' before ', ' after ', ' above ', ' below ',
            ' beside ', ' behind ', ' beyond ', ' beneath ', ' alongside ',
        ]
        
        # Only remove these outside of HTML tags
        for word in articles_prepositions:
            # This regex ensures we don't remove words inside HTML tags
            content = re.sub(rf'(?<=>){re.escape(word)}(?=[^<>]*<)', ' ', content)
        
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
        if final_cleanup(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Final cleanup: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Final cleanup completed for {updated_count} files")

if __name__ == "__main__":
    main()