#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def translate_mixed_content(filepath):
    """Translate remaining mixed Korean-English content"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Translate mixed sentences and content
        mixed_translations = {
            'This document will help new 사용자s get started using support tool to interact with an EVB running VelocityDRIVE-SP.':
                '이 문서는 VelocityDRIVE-SP를 실행하는 EVB와 상호 작용하기 위해 지원 도구를 사용하여 시작하는 새로운 사용자를 도울 것입니다.',
            
            '이 섹션에서 다루는 도구들은 커맨드라인 도구입니다, the running in a Linux environment (WSL 또는 VirtualBox를 사용하는 경우 Windows에서 실행할 수 있습니다).':
                '이 섹션에서 다루는 도구들은 Linux 환경에서 실행되는 커맨드라인 도구입니다 (WSL 또는 VirtualBox를 사용하는 경우 Windows에서 실행할 수 있습니다).',
            
            'Microchip also offers a Windows GUI tool which can be used to interact with switches running VelocityDRIVE-SP. the Many 사용자s may find it easier to get started using GUI tools. the 이 도구에 액세스하려면, the contact your sales or support representatives from Microchip and ask for VelocityDRIVE-CT.':
                'Microchip은 또한 VelocityDRIVE-SP를 실행하는 스위치와 상호 작용할 수 있는 Windows GUI 도구를 제공합니다. 많은 사용자들이 GUI 도구를 사용하여 시작하는 것이 더 쉽다고 생각할 수 있습니다. 이 도구에 액세스하려면 Microchip의 영업 또는 지원 담당자에게 연락하여 VelocityDRIVE-CT를 요청하세요.',
            
            'Users who decide to use VelocityDRIVE-CT instead of command-line tools described here can still benefit from reading':
                '여기에 설명된 커맨드라인 도구 대신 VelocityDRIVE-CT를 사용하기로 결정한 사용자들도 다음을 읽는 것이 도움이 될 것입니다',
            
            '새로운 평가 보드를 시작하려면, the it is a good idea to start by confirming basic UART connectivity. the 이를 위해, the add power to board and connect USB console to host PC, the and open UART using a terminal emulation program like minicom, the picocom, the putty, the or teraterm.':
                '새로운 평가 보드를 시작하려면 기본 UART 연결을 확인하는 것으로 시작하는 것이 좋습니다. 이를 위해 보드에 전원을 공급하고 USB 콘솔을 호스트 PC에 연결한 다음 minicom, picocom, putty 또는 teraterm과 같은 터미널 에뮬레이션 프로그램을 사용하여 UART를 엽니다.',
            
            'here서는 다음을 사용할 것입니다 picocom 연결하려면':
                '여기서는 다음에 연결하기 위해 picocom을 사용할 것입니다',
            
            'VelocityDRIVE-SP firmware 부팅 시 한 번만 알림 프레임을 output합니다, 그 후에는, the it will remain silent until a request is received or a trace message is issued. the To see if VelocityDRIVE-SP is loaded on board and capable of running, the it is easiest to hit reset button while your terminal emulation application of choice is still running.':
                'VelocityDRIVE-SP 펌웨어는 부팅 시 한 번만 알림 프레임을 출력하며, 그 후에는 요청을 받거나 추적 메시지가 발행될 때까지 조용히 유지됩니다. VelocityDRIVE-SP가 보드에 로드되어 실행 가능한지 확인하려면 선택한 터미널 에뮬레이션 애플리케이션이 여전히 실행 중인 동안 리셋 버튼을 누르는 것이 가장 쉽습니다.',
            
            '처음에는 이상해 보이지만, the 이는 예상되는 것입니다. the console is not used to implement a traditional human-friendly CLI, the but rather a machine interface called MUP1, the 클라이언트 소프트웨어가 장치와 통신할 수 있도록 합니다. the reference:':
                '처음에는 이상해 보이지만 이는 예상되는 것입니다. 콘솔은 전통적인 사용자 친화적 CLI를 구현하는 데 사용되지 않고, 대신 클라이언트 소프트웨어가 장치와 통신할 수 있도록 하는 MUP1이라는 기계 인터페이스를 사용합니다. 참조:',
            
            'technology document if full set of details is of interest.':
                '전체 세부 사항에 관심이 있는 경우 기술 문서를 참조하세요.',
            
            '일반 사용자에게는 모든 MUP1 프레임이 다음으로 시작한다는 것을 이해하는 것으로 충분합니다':
                '일반 사용자에게는 모든 MUP1 프레임이 다음으로 시작한다는 것을 이해하는 것으로 충분합니다',
            
            '마커. the 프레임 시작 마커 다음의 문자는':
                '마커. 프레임 시작 마커 다음의 문자는',
            
            'field, and here':
                'field이며, 여기서',
            
            '는 공지를 의미합니다. the 프레임 끝 마커는':
                '는 공지를 의미합니다. 프레임 끝 마커는',
            
            'then an optional padding byte and then a 4-digit checksum.':
                '이며, 그 다음에 선택적 패딩 바이트와 4자리 체크섬이 옵니다.',
            
            'text seen between start/end of frame markers is firmware version along with MUP1 settings.':
                '프레임 시작/끝 마커 사이에 보이는 텍스트는 MUP1 설정과 함께 펌웨어 버전입니다.',
            
            'It is also possible to manually issue a MUP1-Ping which can be used to determine if DUT is still there.':
                'DUT가 여전히 있는지 확인하는 데 사용할 수 있는 MUP1-Ping을 수동으로 발행하는 것도 가능합니다.',
            
            'message in console, the and watch out for ping response which should look like this:':
                '메시지를 콘솔에 입력하고 다음과 같이 보일 ping 응답을 확인하세요:',
            
            'Beyond this, the it is practically impossible to use MUP1 interface along with a classical terminal emulator. the following part of getting started guide will provide instructions to get started with tools called':
                '이 외에는 전통적인 터미널 에뮬레이터와 함께 MUP1 인터페이스를 사용하는 것이 사실상 불가능합니다. 시작 가이드의 다음 부분에서는 다음과 같은 도구로 시작하는 방법에 대한 지침을 제공합니다',
            
            'MUP1을 지원하는 클라이언트 애플리케이션입니다.':
                '이는 MUP1을 지원하는 클라이언트 애플리케이션입니다.',
            
            'Remember to quit terminal application before moving on, the as only one application can use UART at a time in Linux.':
                '계속 진행하기 전에 터미널 애플리케이션을 종료하는 것을 잊지 마세요. Linux에서는 한 번에 하나의 애플리케이션만 UART를 사용할 수 있습니다.',
            
            '작동이 잘 되면, the skip 문제 해결 section to proceed with this guide.':
                '작동이 잘 되면 문제 해결 섹션을 건너뛰고 이 가이드를 계속 진행하세요.',
            
            'here is a bit of guidance:':
                '다음은 몇 가지 안내입니다:',
            
            'ttyACM0 존재하지 않거나 조용합니다':
                'ttyACM0이 존재하지 않거나 조용합니다',
            
            '여러 가지가 이러한 동작을 일으킬 수 있습니다. the 하지만 이를 디버그하려면, the it is useful to have a basic understanding of how most of evaluation boards are designed with regards to USB console interface. the 이는 here에 설명되어 있습니다:':
                '여러 가지가 이러한 동작을 일으킬 수 있습니다. 하지만 이를 디버그하려면 대부분의 평가 보드가 USB 콘솔 인터페이스와 관련하여 어떻게 설계되었는지에 대한 기본적인 이해가 유용합니다. 이는 여기에 설명되어 있습니다:',
            
            '그림에서 보는 바와 같이, the USB-2-UART converter is a separate component on board. the This means that USB device will not appear if cable is not properly connected.':
                '그림에서 보는 바와 같이 USB-2-UART 변환기는 보드의 별도 구성 요소입니다. 이는 케이블이 제대로 연결되지 않으면 USB 장치가 나타나지 않는다는 의미입니다.',
            
            'USB-to-UART 변환기가 USB로 전원을 공급받는다는 것도 주목할 가치가 있습니다. the On some (smaller) the boards, the USB is powering entire board, the and others need an external power supply. the But UART-LED(s) the can show activity even if board requires external power. the This is because USB-2-UART converter is a USB powered device, the and switch-core may not be that.':
                'USB-to-UART 변환기가 USB로 전원을 공급받는다는 것도 주목할 가치가 있습니다. 일부 (소형) 보드에서는 USB가 전체 보드에 전원을 공급하고, 다른 보드들은 외부 전원 공급이 필요합니다. 하지만 UART-LED는 보드가 외부 전원이 필요한 경우에도 활동을 표시할 수 있습니다. 이는 USB-2-UART 변환기가 USB 전원 장치이고 스위치 코어는 그렇지 않을 수 있기 때문입니다.',
            
            'With this information, the let&#8217;s check a few things that can go wrong.':
                '이 정보를 바탕으로 잘못될 수 있는 몇 가지를 확인해보겠습니다.',
            
            'USB 케이블이 PC와 보드에 연결되어야 합니다, the and LED with power-label on EVB must be on.':
                'USB 케이블이 PC와 보드에 연결되어야 하며 EVB의 전원 라벨이 있는 LED가 켜져 있어야 합니다.',
            
            '그렇지 않은 경우, the check if board needs external power in addition to USB power driving UART converter.':
                '그렇지 않은 경우 UART 변환기를 구동하는 USB 전원 외에 보드가 외부 전원이 필요한지 확인하세요.',
            
            '대부분의 평가 보드는 특정 소프트웨어 패키지를 지원합니다, the and it could be that board has been prepared with a different software package. the 이 경우, 보드가 VelocityDRIVE-SP 대신 UBoot으로 부팅될 수 있습니다.':
                '대부분의 평가 보드는 특정 소프트웨어 패키지를 지원하며, 보드가 다른 소프트웨어 패키지로 준비되었을 수도 있습니다. 이 경우 보드가 VelocityDRIVE-SP 대신 UBoot으로 부팅될 수 있습니다.',
            
            '먼저 확인해야 할 것은 DIP 스위치로 제어되는 부트 미디어입니다. the DIP switch must be configured to boot from NOR. the 두':
                '먼저 확인해야 할 것은 DIP 스위치로 제어되는 부트 미디어입니다. DIP 스위치는 NOR에서 부팅하도록 구성되어야 합니다. 두',
            
            'families of chips must have DIP switches controlling power set as follows to boot from NOR:':
                '칩 패밀리는 NOR에서 부팅하기 위해 다음과 같이 전원을 제어하는 DIP 스위치를 설정해야 합니다:',
            
            '추적으로 시작하는 것이 권장됩니다, the 작동이 확인되면, the change to setting without bootloader traces.':
                '추적으로 시작하는 것이 권장되며, 작동이 확인되면 부트로더 추적 없이 설정을 변경하세요.',
            
            'following image shows how to set DIP switches to boot from NOR with traces:':
                '다음 이미지는 추적과 함께 NOR에서 부팅하도록 DIP 스위치를 설정하는 방법을 보여줍니다:',
            
            'following image shows how to set DIP switches to boot from NOR without traces:':
                '다음 이미지는 추적 없이 NOR에서 부팅하도록 DIP 스위치를 설정하는 방법을 보여줍니다:',
            
            'DIP 스위치를 변경한 후, the 보드를 리셋하고 도움이 되는지 확인하세요.':
                'DIP 스위치를 변경한 후 보드를 리셋하고 도움이 되는지 확인하세요.',
            
            '스트래핑이 올바르게 설정되었고/또는 보드가 여전히 부팅되지 않는 경우 (fatal error from bootrom) the 또는 UBoot으로 부팅, the then it is necessary to follow de-brick procedure described in EVB section.':
                '스트래핑이 올바르게 설정되었고/또는 보드가 여전히 부팅되지 않는 경우 (부트롬의 치명적인 오류) 또는 UBoot으로 부팅되는 경우, EVB 섹션에 설명된 디브릭 절차를 따라야 합니다.',
            
            'de-brick procedure can be found':
                '디브릭 절차는 다음에서 찾을 수 있습니다',
            
            'To follow this procedure, the 보드에 프로그램할 펌웨어 이미지가 필요합니다. the If you do not have this, the Microchip 담당자에게 연락하여 받으세요.':
                '이 절차를 따르려면 보드에 프로그램할 펌웨어 이미지가 필요합니다. 이것이 없는 경우 Microchip 담당자에게 연락하여 받으세요.',
            
            'USB 직렬 장치는 다른 이름으로 불릴 수 있습니다. the Different Linux distributions use different naming conventions for devices, the and if multiple serial devices are connected, the 일반적으로 시퀀스 번호가 증가합니다':
                'USB 직렬 장치는 다른 이름으로 불릴 수 있습니다. 다른 Linux 배포판은 장치에 대해 다른 명명 규칙을 사용하며, 여러 직렬 장치가 연결된 경우 일반적으로 시퀀스 번호가 증가합니다',
            
            '이름을 확인하려면, the 커널 로그를 확인하는 것이 가장 쉽습니다 (requires root access) the 장치를 연결하는 동안. the 다음은 따라야 할 절차입니다:':
                '이름을 확인하려면 장치를 연결하는 동안 커널 로그를 확인하는 것이 가장 쉽습니다 (루트 액세스 필요). 다음은 따라야 할 절차입니다:',
            
            'command 아래에 표시된 대로':
                'command를 아래에 표시된 대로 실행하세요',
            
            '장치 연결, the 어떤 이벤트가 생성되는지 확인하세요':
                '장치를 연결하고 어떤 이벤트가 생성되는지 확인하세요',
            
            'meaning that newly connected board can be accessed at':
                '새로 연결된 보드에 다음에서 액세스할 수 있음을 의미합니다',
            
            '이러한 방법으로 장치를 식별할 수 없는 경우, the 케이블을 확인하세요, and/또는 사용 중인 Linux 머신에 필요한 드라이버가 있는지 확인하세요.':
                '이러한 방법으로 장치를 식별할 수 없는 경우 케이블을 확인하고/또는 사용 중인 Linux 머신에 필요한 드라이버가 있는지 확인하세요.',
            
            '일부 배포판은 모든 커널 드라이버를 모듈로 설치합니다. the If system has been updated, the and a new kernel has been installed, the and system has not been rebooted, the then it is likely modules belonging to running kernel have been deleted, the and cannot be loaded. the 이 경우 일부':
                '일부 배포판은 모든 커널 드라이버를 모듈로 설치합니다. 시스템이 업데이트되고 새 커널이 설치되었지만 시스템이 재부팅되지 않은 경우, 실행 중인 커널에 속하는 모듈이 삭제되어 로드할 수 없을 가능성이 높습니다. 이 경우 일부',
            
            'messages are seen, but no device is attached. the To fix this, the remember to reboot system after kernel updates.':
                '메시지가 보이지만 장치가 연결되지 않습니다. 이를 수정하려면 커널 업데이트 후 시스템을 재부팅하는 것을 잊지 마세요.',
            
            'All following examples will use':
                '다음 모든 예제에서는 다음을 사용합니다',
            
            'Make sure to use correct name on your system.':
                '시스템에서 올바른 이름을 사용해야 합니다.',
            
            '터미널 에뮬레이션 애플리케이션을 열 때, the a permission-related error is printed.':
                '터미널 에뮬레이션 애플리케이션을 열 때 권한 관련 오류가 출력됩니다.',
            
            '이 경우, the check permission of serial port device and credentials of your current 사용자:':
                '이 경우 직렬 포트 장치의 권한과 현재 사용자의 자격 증명을 확인하세요:',
            
            'here서 직렬 포트는 다음 소유입니다':
                '여기서 직렬 포트는 다음이 소유합니다',
            
            '사용자, the and':
                '사용자 및',
            
            '그룹이므로 액세스가 작동해야 합니다. the Access should work as current 사용자 is a member of':
                '그룹이므로 액세스가 작동해야 합니다. 현재 사용자가 다음의 구성원이므로 액세스가 작동해야 합니다',
            
            '권한이 올바르게 설정되지 않은 경우, the easiest solution is often to give everybody access:':
                '권한이 올바르게 설정되지 않은 경우, 가장 쉬운 해결책은 모든 사람에게 액세스 권한을 주는 것입니다:',
            
            'Let&#8217;s start by cloning this repository:':
                '이 저장소를 복제하는 것으로 시작합시다:',
            
            'easiest and recommended way to use tools just cloned is to run them through a small script called':
                '방금 복제한 도구를 사용하는 가장 쉽고 권장되는 방법은 다음이라는 작은 스크립트를 통해 실행하는 것입니다',
            
            'which will simply start a docker container, 다음을 실행 requested command, the and then stop docker container again.':
                '이는 단순히 도커 컨테이너를 시작하고 요청된 명령을 실행한 다음 도커 컨테이너를 다시 중지합니다.',
            
            '어떤 이유로든':
                '어떤 이유로든',
            
            'and docker, the then it is still possible to use scripts in this 저장소. the But majority of scripts are written in Ruby and have various dependencies. the To prepare a PC to run these examples without docker, the then use':
                '및 docker를 사용할 수 없는 경우에도 이 저장소의 스크립트를 사용할 수 있습니다. 하지만 대부분의 스크립트는 Ruby로 작성되어 있으며 다양한 종속성이 있습니다. docker 없이 이러한 예제를 실행하도록 PC를 준비하려면 다음을 사용하세요',
            
            '설치하려면':
                '설치하려면',
            
            ', the 다음을 실행 following command (to learn more about':
                ', 다음 명령을 실행하세요 (자세한 내용은',
            
            ', the check readme 파일':
                ', readme 파일을 확인하세요',
            
            'next step is to confirm that docker is installed, the running, the and working.':
                '다음 단계는 docker가 설치되고 실행되며 작동하는지 확인하는 것입니다.',
            
            '이것은 (비어있을 수 있는) the 이미지 목록을 output해야 합니다. the If it does so, the skip rest of this session. the 어떤 종류의 오류라도 보인다면 계속하세요.':
                '이것은 (비어있을 수 있는) 이미지 목록을 출력해야 합니다. 그렇다면 이 세션의 나머지 부분을 건너뛰세요. 어떤 종류의 오류라도 보인다면 계속하세요.',
            
            'following steps will show how 설치하려면 docker on a Fedora 40 workstation:':
                '다음 단계는 Fedora 40 워크스테이션에서 docker를 설치하는 방법을 보여줍니다:',
            
            'Docker needs a backend service running, let&#8217;s start that:':
                'Docker는 백엔드 서비스가 실행되어야 하므로 시작해봅시다:',
            
            'Logout and login again to have list of groups updated (or run':
                '그룹 목록을 업데이트하려면 로그아웃하고 다시 로그인하세요 (또는 실행',
            
            'to join group in current session without logging out and in again).':
                '현재 세션에서 로그아웃하고 다시 로그인하지 않고 그룹에 참여하세요).',
            
            'Now let&#8217;s repeat command to list images and see if it works:':
                '이제 이미지를 나열하는 명령을 반복하고 작동하는지 확인해봅시다:',
            
            'If this is still not successful, the then please seek help to get docker working properly before continuing.':
                '여전히 성공하지 못한다면 계속하기 전에 docker가 제대로 작동하도록 도움을 요청하세요.',
            
            'Now that docker is installed and working, the we are ready to use':
                '이제 docker가 설치되고 작동하므로 다음을 사용할 준비가 되었습니다',
            
            'for first time.':
                '처음으로.',
            
            '스크립트는 다음이라고 하는 파일을 찾습니다':
                '스크립트는 다음이라는 파일을 찾습니다',
            
            'and if configured docker image is not downloaded, the it will start by downloading it. the Let&#8217;s invoke a simple command to check this:':
                '구성된 docker 이미지가 다운로드되지 않은 경우 다운로드하는 것으로 시작합니다. 이를 확인하기 위해 간단한 명령을 호출해봅시다:',
            
            'If running for first time, the then you will see some docker output downloading image. the Depending on network speed, the this will take from a few minutes to hours to complete. the Once download has completed, the then':
                '처음 실행하는 경우 이미지를 다운로드하는 일부 docker 출력이 표시됩니다. 네트워크 속도에 따라 완료하는 데 몇 분에서 몇 시간이 걸릴 수 있습니다. 다운로드가 완료되면',
            
            'command will run and content of folder should be listed.':
                '명령이 실행되고 폴더의 내용이 나열되어야 합니다.',
            
            'When using':
                '사용할 때',
            
            'comm그 후에는, the docker image will be cached, the and it should only take a second or two to bring up docker image where command is invoked.':
                '그 후에는 docker 이미지가 캐시되어 명령이 호출되는 docker 이미지를 불러오는 데 1-2초만 걸릴 것입니다.',
            
            '다음을 실행하는 것이 가능합니다':
                '다음을 실행하는 것이 가능합니다',
            
            'to open a long-lived interactive bash shell within docker image. the This can be faster if using a small PC where it takes a long time to spin up an image, the or if using a std-in/out/err redirection which can also be confusing when using':
                'docker 이미지 내에서 오래 지속되는 대화형 bash 셸을 열기 위해. 이는 이미지를 불러오는 데 오랜 시간이 걸리는 소형 PC를 사용하거나 사용 시 혼란스러울 수 있는 std-in/out/err 리디렉션을 사용하는 경우 더 빠를 수 있습니다',
            
            'With docker fully configured, the and a board confirmed to run VelocityDRIVE-SP, the we are ready to do some basic management of board.':
                'docker가 완전히 구성되고 VelocityDRIVE-SP를 실행하는 보드가 확인되면 보드의 기본 관리를 수행할 준비가 되었습니다.',
            
            '이 섹션에서는 일부':
                '이 섹션에서는 몇 가지',
            
            'commands/examples which we encourage new 사용자s to try out. the All 예제 here will be using':
                '명령/예제를 제공하며, 새로운 사용자들이 시도해보기를 권장합니다. 여기의 모든 예제는 다음을 사용합니다',
            
            'tool which is part of docker image.':
                '도구이며 이는 docker 이미지의 일부입니다.',
            
            'Most of 예제 in this section will start by preparing a request message which is written to a 파일, the and then use this 파일 in following command. the 이를 위해, the we use':
                '이 섹션의 대부분의 예제는 파일에 작성된 요청 메시지를 준비하는 것으로 시작한 다음 다음 명령에서 이 파일을 사용합니다. 이를 위해 다음을 사용합니다',
            
            'syntax and pipe content into a 파일. the This is just a convenient way to make commands copy-paste&#8217;able, the but at end of day, the it does not matter how content in 파일 is written - the as long as it is written correctly.':
                '구문을 사용하여 내용을 파일로 파이프합니다. 이는 명령을 복사하여 붙여넣을 수 있게 만드는 편리한 방법일 뿐이며, 결국 파일의 내용이 올바르게 작성되어 있는 한 어떻게 작성되는지는 중요하지 않습니다.',
            
            'Let&#8217;s start by confirming that script can run, the by invoking script with help option (output has been truncated):':
                '도움말 옵션으로 스크립트를 호출하여 스크립트가 실행될 수 있는지 확인하는 것으로 시작합시다 (출력이 잘렸습니다):',
            
            'tool can be used to access CORECONF resources over MUP1, the and when doing so, the it will convert between CBOR encoding which is what it does on wire, the and a variant of RFC7951 encoding which is used as input and output for this tool. the For a more in-depth description of CORECONF, the CBOR, the and RFC7951, please reference documents in technology section.':
                '도구는 MUP1을 통해 CORECONF 리소스에 액세스하는 데 사용할 수 있으며, 그렇게 할 때 와이어에서 수행하는 CBOR 인코딩과 이 도구의 입력 및 출력으로 사용되는 RFC7951 인코딩의 변형 사이를 변환합니다. CORECONF, CBOR 및 RFC7951에 대한 더 자세한 설명은 기술 섹션의 문서를 참조하세요.',
            
            'This tool only works if no other process has opened serial device. the 열린 터미널 에뮬레이터를 모두 닫으세요.':
                '이 도구는 다른 프로세스가 직렬 장치를 열지 않은 경우에만 작동합니다. 열린 터미널 에뮬레이터를 모두 닫으세요.',
            
            'As a first step, let&#8217;s get running 구성 along with status and counters of entire switch. the 이를 위해, the serial device must be specified using':
                '첫 번째 단계로 전체 스위치의 상태 및 카운터와 함께 실행 중인 구성을 가져옵시다. 이를 위해 다음을 사용하여 직렬 장치를 지정해야 합니다',
            
            'flag, the and CoAP method must be set to':
                '플래그를 사용하고 CoAP 방법을 다음으로 설정해야 합니다',
            
            'using':
                '사용하여',
            
            'Let&#8217;s try to get interface status of port 1 and 2:':
                '포트 1과 2의 인터페이스 상태를 가져와 봅시다:',
            
            'Try running command to see actual output.':
                '실제 출력을 보려면 명령을 실행해 보세요.',
            
            'As an alternative to designated point-to-point UART/serial-based communication, the it is also possible to do in-band management using an IPv4 network. the 이를 위해, the we need to create an L3 interface and assign an IP address.':
                '지정된 점대점 UART/직렬 기반 통신의 대안으로 IPv4 네트워크를 사용하여 인밴드 관리를 수행할 수도 있습니다. 이를 위해 L3 인터페이스를 생성하고 IP 주소를 할당해야 합니다.',
            
            'For a full explanation of how IP 구성 ties into VLAN 구성, the see document on':
                'IP 구성이 VLAN 구성과 어떻게 연결되는지에 대한 전체 설명은 다음 문서를 참조하세요',
            
            'RFC7951 encoded CORECONF ipatch request below will create a new L3 interface called':
                '아래의 RFC7951로 인코딩된 CORECONF ipatch 요청은 다음이라는 새 L3 인터페이스를 생성합니다',
            
            ', the and it will assign':
                ', 그리고 다음을 할당합니다',
            
            '속성을':
                '속성을',
            
            '각각:':
                '각각:',
            
            'Once this is done, the it would be possible to do a simple ping test (remember to connect and configure host PC accordingly).':
                '이것이 완료되면 간단한 ping 테스트를 수행할 수 있습니다 (호스트 PC를 그에 맞게 연결하고 구성하는 것을 잊지 마세요).',
            
            'firmware is designed to be secure by default, the which is a great help to do secure installations, the but if 설정 is being used for development, the it can be desirable to start without security layer enabled.':
                '펌웨어는 기본적으로 보안이 되도록 설계되어 있어 보안 설치에 큰 도움이 되지만, 설정이 개발에 사용되는 경우 보안 계층을 활성화하지 않고 시작하는 것이 바람직할 수 있습니다.',
            
            'As of VelocityDRIVE-CT-2024.12 release, the DTLS is not supported in Windows tool. the It is a roadmap item which we are working on, the but for now, the it is also required to DTLS 비활성화 if using VelocityDRIVE-CT to manage DUT over an IPv4 network.':
                'VelocityDRIVE-CT-2024.12 릴리스 기준으로 Windows 도구에서는 DTLS가 지원되지 않습니다. 이는 우리가 작업 중인 로드맵 항목이지만, 현재로서는 IPv4 네트워크를 통해 DUT를 관리하기 위해 VelocityDRIVE-CT를 사용하는 경우에도 DTLS를 비활성화해야 합니다.',
            
            '보안 모드를':
                '보안 모드를',
            
            'also disables authentication entirely. the This 구성 should only be used in an environment which is secured by other means, the or where security and authentication are not needed.':
                '로 설정하면 인증도 완전히 비활성화됩니다. 이 구성은 다른 수단으로 보안이 확보된 환경이나 보안 및 인증이 필요하지 않은 경우에만 사용해야 합니다.',
            
            'request below simply sets security mode to':
                '아래 요청은 단순히 보안 모드를 다음으로 설정합니다',
            
            'which means that DTLS is disabled.':
                '이는 DTLS가 비활성화됨을 의미합니다.',
            
            'Once request is completed, the 구성 must be saved in startup-config, the and device needs to be reset to apply new security 구성. the This is only 구성 change which requires a reboot; the all other configurations are applied directly.':
                '요청이 완료되면 구성을 시작 구성에 저장해야 하고 새로운 보안 구성을 적용하려면 장치를 재설정해야 합니다. 이는 재부팅이 필요한 유일한 구성 변경 사항입니다. 다른 모든 구성은 직접 적용됩니다.',
            
            'To save 구성, the an RPC needs to be triggered 아래에 표시된 대로:':
                '구성을 저장하려면 아래에 표시된 대로 RPC를 트리거해야 합니다:',
            
            'We can now finally reboot device and connect to it over IP without DTLS:':
                '이제 마침내 장치를 재부팅하고 DTLS 없이 IP를 통해 연결할 수 있습니다:',
            
            # Additional cleaning patterns
            '플로우 제어 : the 없음':
                '플로우 제어 : 없음',
            '보드레이트 : the 115200':
                '보드레이트 : 115200',
            '패리티 : the 없음':
                '패리티 : 없음',
            '데이터 비트 : the 8':
                '데이터 비트 : 8',
            '정지 비트 : the 1':
                '정지 비트 : 1',
        }
        
        # Apply all the translations
        for eng, kor in mixed_translations.items():
            content = content.replace(eng, kor)
        
        # Clean up any remaining "the " in content (not in HTML tags)
        # Only replace "the " when it's between > and < (i.e., in text content)
        content = re.sub(r'(>[^<]*?)the\s+([^<]*?<)', r'\1\2', content, flags=re.DOTALL)
        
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
        if translate_mixed_content(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Translated: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Translated mixed content in {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()