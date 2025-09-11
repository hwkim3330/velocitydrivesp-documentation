#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Content translations for all pages
content_translations = {
    # Getting Started page specific content
    'This document will help new users get started using the support tool to interact with an EVB running VelocityDRIVE-SP.': 
    '이 문서는 새로운 사용자가 VelocityDRIVE-SP가 실행되는 EVB와 상호작용하기 위한 지원 도구 사용을 시작하는 데 도움을 줍니다.',
    
    'The tools covered in this section are command-line tools, running in a Linux environment (can run under Windows if using WSL or VirtualBox).':
    '이 섹션에서 다루는 도구들은 Linux 환경에서 실행되는 명령줄 도구입니다 (WSL 또는 VirtualBox를 사용하면 Windows에서도 실행 가능).',
    
    'Microchip also offers a Windows GUI tool which can be used to interact with switches running VelocityDRIVE-SP.':
    'Microchip은 VelocityDRIVE-SP가 실행되는 스위치와 상호작용할 수 있는 Windows GUI 도구도 제공합니다.',
    
    'Many users may find it easier to get started using the GUI tools.':
    '많은 사용자들이 GUI 도구를 사용하여 시작하는 것이 더 쉽다고 느낄 수 있습니다.',
    
    'To get access to this tool, contact your sales or support representatives from Microchip and ask for VelocityDRIVE-CT.':
    '이 도구에 대한 액세스를 얻으려면 Microchip의 영업 또는 지원 담당자에게 연락하여 VelocityDRIVE-CT를 요청하세요.',
    
    'Users who decide to use VelocityDRIVE-CT instead of the command-line tools described here can still benefit from reading the':
    'VelocityDRIVE-CT를 사용하기로 결정한 사용자들도 여기서 설명하는 명령줄 도구 대신',
    
    'Configuration Guides': '구성 가이드',
    
    'The basic setup should look like this:': '기본 설정은 다음과 같아야 합니다:',
    
    'As a prerequisite to this document, the following is needed:': '이 문서의 전제 조건으로 다음이 필요합니다:',
    
    'A supported evaluation board with VelocityDRIVE-SP': 'VelocityDRIVE-SP가 포함된 지원되는 평가 보드',
    
    'Check the list of VelocityDRIVE-SP supported EVBs': 'VelocityDRIVE-SP 지원 EVB 목록 확인',
    
    'here': '여기',
    
    'A PC capable of providing a Linux environment': 'Linux 환경을 제공할 수 있는 PC',
    
    'Either a native Linux PC, VirtualBox hosting a Linux installation, or WSL':
    '네이티브 Linux PC, Linux 설치를 호스팅하는 VirtualBox, 또는 WSL',
    
    'Certain tools need to be installed which will require root access': '루트 액세스가 필요한 특정 도구들을 설치해야 합니다',
    
    'Access to serial ports (UART/tty) from the Linux environment': 'Linux 환경에서 직렬 포트(UART/tty)에 대한 액세스',
    
    # Booting section
    'Booting': '부팅',
    
    'To get started with a new evaluation board, it is a good idea to start by confirming the basic UART connectivity.':
    '새로운 평가 보드를 시작할 때는 기본 UART 연결을 확인하는 것부터 시작하는 것이 좋습니다.',
    
    'To do this, add power to the board and connect the USB console to the host PC, and open the UART using a terminal emulation program like minicom, picocom, putty, or teraterm.':
    '이를 위해 보드에 전원을 공급하고 USB 콘솔을 호스트 PC에 연결한 후, minicom, picocom, putty 또는 teraterm과 같은 터미널 에뮬레이션 프로그램을 사용하여 UART를 엽니다.',
    
    'The UART/serial settings must be configured as follows:': 'UART/직렬 설정은 다음과 같이 구성해야 합니다:',
    
    'flowcontrol    : none': '플로우 제어    : 없음',
    'baudrate       : 115200': '보드레이트     : 115200',
    'parity         : none': '패리티         : 없음',
    'databits       : 8': '데이터 비트    : 8',
    'stopbits       : 1': '정지 비트      : 1',
    
    'Here we will use picocom to connect to': '여기서는 picocom을 사용하여 다음에 연결합니다',
    
    'The VelocityDRIVE-SP firmware will only print an announce frame once at boot, and after this, it will remain silent until a request is received or a trace message is issued.':
    'VelocityDRIVE-SP 펌웨어는 부팅 시 한 번만 공지 프레임을 출력하며, 그 이후에는 요청을 받거나 추적 메시지가 발행될 때까지 침묵을 유지합니다.',
    
    'To see if VelocityDRIVE-SP is loaded on the board and capable of running, it is easiest to hit the reset button while your terminal emulation application of choice is still running.':
    'VelocityDRIVE-SP가 보드에 로드되어 실행할 수 있는지 확인하려면, 선택한 터미널 에뮬레이션 애플리케이션이 실행 중일 때 리셋 버튼을 누르는 것이 가장 쉽습니다.',
    
    'Doing so should result in the following message being seen in the console:':
    '이렇게 하면 콘솔에서 다음 메시지를 볼 수 있어야 합니다:',
    
    'This looks strange at first, but this is expected.': '처음에는 이상해 보이지만, 이는 예상되는 것입니다.',
    
    'The console is not used to implement a traditional human-friendly CLI, but rather a machine interface called MUP1, which facilitates client software to communicate with the device.':
    '콘솔은 전통적인 사람 친화적 CLI를 구현하는 데 사용되지 않고, 클라이언트 소프트웨어가 장치와 통신할 수 있게 하는 MUP1이라는 머신 인터페이스를 구현하는 데 사용됩니다.',
    
    'Go to the': '다음으로 이동',
    'technology document if the full set of details is of interest.': '기술 문서로 이동하여 전체 세부 사항을 확인하세요.',
    
    'For casual users, it is enough to understand that all MUP1 frames start with a': '일반 사용자에게는 모든 MUP1 프레임이 다음으로 시작한다는 것을 이해하는 것으로 충분합니다',
    'marker.': '마커.',
    
    'The character following the start-of-frame marker is a': '프레임 시작 마커 다음의 문자는',
    'field, and here': '필드이며, 여기서',
    'means announcement.': '는 공지를 의미합니다.',
    
    'The end-of-frame marker is marked by a': '프레임 끝 마커는',
    'then an optional padding byte and then a 4-digit checksum.': '로 표시된 후 선택적 패딩 바이트와 4자리 체크섬이 따릅니다.',
    
    'The text seen between the start/end of frame markers is the firmware version along with MUP1 settings.':
    '프레임 시작/끝 마커 사이에 보이는 텍스트는 MUP1 설정과 함께 펌웨어 버전입니다.',
    
    'It is also possible to manually issue a MUP1-Ping which can be used to determine if the DUT is still there.':
    'DUT가 여전히 존재하는지 확인하는 데 사용할 수 있는 MUP1-Ping을 수동으로 발행하는 것도 가능합니다.',
    
    'To do this, paste in the': '이를 위해 다음을 붙여넣으세요',
    'message in the console, and watch out for the ping response which should look like this:':
    '메시지를 콘솔에 입력하고 다음과 같이 보이는 ping 응답을 확인하세요:',
    
    'Beyond this, it is practically impossible to use the MUP1 interface along with a classical terminal emulator.':
    '이를 넘어서는 것은 기존 터미널 에뮬레이터와 함께 MUP1 인터페이스를 사용하는 것이 실질적으로 불가능합니다.',
    
    'The following part of the getting started guide will provide the instructions to get started with the tools called':
    '시작 가이드의 다음 부분에서는 다음과 같은 도구들로 시작하는 지침을 제공합니다',
    
    'and': '그리고',
    'which are client applications supporting MUP1.': 'MUP1을 지원하는 클라이언트 애플리케이션입니다.',
    
    'Remember to quit the terminal application before moving on, as only one application can use the UART at a time in Linux.':
    'Linux에서는 한 번에 하나의 애플리케이션만 UART를 사용할 수 있으므로 진행하기 전에 터미널 애플리케이션을 종료하는 것을 잊지 마세요.',
    
    'If things are working, skip the troubleshooting section to proceed with this guide.':
    '모든 것이 작동한다면 문제 해결 섹션을 건너뛰고 이 가이드를 계속 진행하세요.',
    
    # Troubleshooting section
    'Troubleshooting': '문제 해결',
    
    'If the announce message and/or the ping-response is not seen on the console, then it is a good idea to troubleshoot this before moving on.':
    '콘솔에서 공지 메시지 및/또는 ping 응답이 보이지 않는다면, 진행하기 전에 이를 문제 해결하는 것이 좋습니다.',
    
    'Here is a bit of guidance:': '다음은 약간의 지침입니다:',
    
    'is not there and/or is silent': '가 없거나 응답이 없습니다',
    
    'Several things can result in this behavior.': '여러 가지가 이러한 동작을 일으킬 수 있습니다.',
    
    'But to debug this, it is useful to have a basic understanding of how most of the evaluation boards are designed with regards to the USB console interface.':
    '하지만 이를 디버그하려면 대부분의 평가 보드가 USB 콘솔 인터페이스와 관련하여 어떻게 설계되었는지에 대한 기본적인 이해가 유용합니다.',
    
    'This is illustrated here:': '이는 여기에 설명되어 있습니다:',
    
    'As shown in the figure, the USB-2-UART converter is a separate component on the board.':
    '그림에서 보는 바와 같이, USB-2-UART 변환기는 보드의 별도 구성 요소입니다.',
    
    'This means that the USB device will not appear if the cable is not properly connected.':
    '이는 케이블이 제대로 연결되지 않으면 USB 장치가 나타나지 않는다는 것을 의미합니다.',
    
    'It is also worth noticing that the USB-to-UART converter is powered by USB.':
    'USB-to-UART 변환기가 USB로 전원을 공급받는다는 것도 주목할 가치가 있습니다.',
    
    'On some (smaller) boards, USB is powering the entire board, and others need an external power supply.':
    '일부 (작은) 보드에서는 USB가 전체 보드에 전원을 공급하고, 다른 보드는 외부 전원 공급이 필요합니다.',
    
    'But the UART-LED(s) can show activity even if the board requires external power.':
    '하지만 보드에 외부 전원이 필요하더라도 UART-LED가 활동을 표시할 수 있습니다.',
    
    'This is because the USB-2-UART converter is a USB powered device, and the switch-core may not be that.':
    '이는 USB-2-UART 변환기가 USB 전원 장치이고 스위치 코어는 그렇지 않을 수 있기 때문입니다.',
    
    'With this information, let\'s check a few things that can go wrong.': '이 정보를 바탕으로 문제가 될 수 있는 몇 가지를 확인해 보겠습니다.',
    
    'Power Issues': '전원 문제',
    
    'The USB cable must be connected to a PC and the board, and the LED with the power-label on the EVB must be on.':
    'USB 케이블이 PC와 보드에 연결되어야 하며, EVB의 전원 라벨이 있는 LED가 켜져 있어야 합니다.',
    
    'If this is not the case, check if the board needs external power in addition to the USB power driving the UART converter.':
    '그렇지 않다면 UART 변환기를 구동하는 USB 전원 외에 보드에 외부 전원이 필요한지 확인하세요.',
    
    'Unexpected Console Activity': '예상치 못한 콘솔 활동',
    
    'Most of the evaluation boards support specific software packages, and it could be that the board has been prepared with a different software package.':
    '대부분의 평가 보드는 특정 소프트웨어 패키지를 지원하며, 보드가 다른 소프트웨어 패키지로 준비되었을 수 있습니다.',
    
    'In this case, the board may be booting into UBoot instead of VelocityDRIVE-SP.':
    '이 경우 보드가 VelocityDRIVE-SP 대신 UBoot로 부팅될 수 있습니다.',
    
    'The first thing to check is the boot media controlled by a DIP switch.':
    '먼저 확인해야 할 것은 DIP 스위치로 제어되는 부트 미디어입니다.',
    
    'The DIP switch must be configured to boot from NOR.': 'DIP 스위치는 NOR에서 부팅하도록 구성되어야 합니다.',
    
    'Both the': '두',
    'and': '그리고',
    'families of chips must have the DIP switches controlling power set as follows to boot from NOR:':
    '칩 패밀리 모두 NOR에서 부팅하려면 전원을 제어하는 DIP 스위치를 다음과 같이 설정해야 합니다:',
    
    'NOR With Bootloader Trace': 'NOR with 부트로더 추적',
    'NOR Without Bootloader Trace': 'NOR without 부트로더 추적',
    
    'It is recommended to start with traces, and once things are working, change to the setting without the bootloader traces.':
    '추적으로 시작하고 모든 것이 작동하면 부트로더 추적 없는 설정으로 변경하는 것이 권장됩니다.',
    
    'The following image shows how to set the DIP switches to boot from NOR with traces:':
    '다음 이미지는 추적과 함께 NOR에서 부팅하도록 DIP 스위치를 설정하는 방법을 보여줍니다:',
    
    'The following image shows how to set the DIP switches to boot from NOR without traces:':
    '다음 이미지는 추적 없이 NOR에서 부팅하도록 DIP 스위치를 설정하는 방법을 보여줍니다:',
    
    'After changing the DIP switches, reset the board and see if it helps.':
    'DIP 스위치를 변경한 후 보드를 리셋하고 도움이 되는지 확인하세요.',
    
    'If strapping was set correctly and/or if the board is still not booting (fatal error from the bootrom) or booting into UBoot, then it is necessary to follow the de-brick procedure described in the EVB section.':
    '스트래핑이 올바르게 설정되었음에도 보드가 여전히 부팅되지 않거나 (부트롬의 치명적 오류) UBoot로 부팅되는 경우 EVB 섹션에 설명된 디브릭 절차를 따라야 합니다.',
    
    'The LAN969x de-brick procedure can be found': 'LAN969x 디브릭 절차는 다음에서 찾을 수 있습니다',
    
    'To follow this procedure, one will need to have a firmware image to program on the board.':
    '이 절차를 따르려면 보드에 프로그래밍할 펌웨어 이미지가 필요합니다.',
    
    'If you do not have this, reach out to your Microchip contact to get that.':
    '이것이 없다면 Microchip 담당자에게 연락하여 받으세요.',
    
    'Device Naming': '장치 명명',
    
    'The USB serial device may be called something else.': 'USB 직렬 장치는 다른 이름으로 불릴 수 있습니다.',
    
    'Different Linux distributions use different naming conventions for the devices, and if multiple serial devices are connected, then a sequence number is typically incremented':
    '다른 Linux 배포판은 장치에 대해 다른 명명 규칙을 사용하며, 여러 직렬 장치가 연결된 경우 일반적으로 시퀀스 번호가 증가합니다',
    
    '(e.g., it may be called': '(예: 다음과 같이 불릴 수 있습니다',
    
    'To check what it is called, it is easiest to check the kernel log (requires root access) while connecting the device.':
    '어떻게 불리는지 확인하려면 장치를 연결하는 동안 커널 로그를 확인하는 것이 가장 쉽습니다 (루트 액세스 필요).',
    
    'Here is the procedure to follow:': '따라야 할 절차는 다음과 같습니다:',
    
    'Disconnect the device': '장치 연결 해제',
    'Run the': '다음을 실행',
    'command as shown below': '명령을 아래와 같이',
    'Wait for output to settle': '출력이 안정될 때까지 대기',
    'Connect the device, and see what events are generated': '장치를 연결하고 어떤 이벤트가 생성되는지 확인',
    
    'In the kernel log message above, we can see the': '위의 커널 로그 메시지에서 다음을 볼 수 있습니다',
    'meaning that the newly connected board can be accessed at': '이는 새로 연결된 보드에 다음에서 액세스할 수 있음을 의미합니다',
    
    'Alternatively, it is also possible to check changes in the content of the': '또는 다음의 내용 변경 사항을 확인하는 것도 가능합니다',
    'folder:': '폴더:',
    
    'Disconnect the device': '장치 연결 해제',
    'Connect the device': '장치 연결',
    'to see what changed': '변경된 사항 확인',
    
    'If no devices can be identified using these methods, then check the cables, and/or if the Linux machine being used has the needed drivers.':
    '이러한 방법으로 장치를 식별할 수 없다면 케이블을 확인하고/또는 사용 중인 Linux 머신에 필요한 드라이버가 있는지 확인하세요.',
    
    'Some distributions install all kernel drivers as modules.': '일부 배포판은 모든 커널 드라이버를 모듈로 설치합니다.',
    
    'If the system has been updated, and a new kernel has been installed, and the system has not been rebooted, then it is likely the modules belonging to the running kernel have been deleted, and cannot be loaded.':
    '시스템이 업데이트되고 새 커널이 설치되었지만 시스템이 재부팅되지 않은 경우, 실행 중인 커널에 속한 모듈이 삭제되어 로드할 수 없을 가능성이 높습니다.',
    
    'In this case, some': '이 경우 일부',
    'messages are seen, but no device is attached.': '메시지가 보이지만 장치가 연결되지 않습니다.',
    
    'To fix this, remember to reboot the system after kernel updates.':
    '이를 해결하려면 커널 업데이트 후 시스템을 재부팅하는 것을 잊지 마세요.',
    
    'All the following examples will use': '다음 모든 예제는',
    'Make sure to use the correct name on your system.': '시스템에서 올바른 이름을 사용하는지 확인하세요.',
    
    'Permission-Related Error Message': '권한 관련 오류 메시지',
    
    'When opening the terminal emulation application, a permission-related error is printed.':
    '터미널 에뮬레이션 애플리케이션을 열 때 권한 관련 오류가 출력됩니다.',
    
    'In this case, check the permission of the serial port device and the credentials of your current user:':
    '이 경우 직렬 포트 장치의 권한과 현재 사용자의 자격 증명을 확인하세요:',
    
    'check serial port permissions': '직렬 포트 권한 확인',
    'check credentials of current user': '현재 사용자의 자격 증명 확인',
    
    'Here the serial port is owned by the': '여기서 직렬 포트는',
    'user, and the': '사용자와',
    'group.': '그룹이 소유합니다.',
    
    'Access should work as the current user is a member of the': '현재 사용자가',
    'group.': '그룹의 구성원이므로 액세스가 작동해야 합니다.',
    
    'If permissions are not set up correctly, the easiest solution is often to give everybody access:':
    '권한이 올바르게 설정되지 않은 경우 가장 쉬운 해결책은 모든 사람에게 액세스 권한을 주는 것입니다:',
    
    'After this, all users with access to the system have access to the UART.':
    '이후 시스템에 액세스할 수 있는 모든 사용자가 UART에 액세스할 수 있습니다.',
    
    # PC Environment preparation
    'Prepare the PC Environment': 'PC 환경 준비',
    
    'The majority of this guide will use tools from the': '이 가이드의 대부분은 다음의 도구를 사용합니다',
    'repository.': '저장소.',
    
    'Let\'s start by cloning this repository:': '이 저장소를 클론하는 것부터 시작하겠습니다:',
    
    'The easiest and recommended way to use the tools just cloned is to run them through a small script called':
    '방금 클론한 도구를 사용하는 가장 쉽고 권장되는 방법은 다음이라고 하는 작은 스크립트를 통해 실행하는 것입니다',
    
    'which will simply start a docker container, run the requested command, and then stop the docker container again.':
    '이는 단순히 도커 컨테이너를 시작하고, 요청된 명령을 실행한 다음, 도커 컨테이너를 다시 중지합니다.',
    
    'If for some reason it is not desired to use': '어떤 이유로든',
    'and docker, then it is still possible to use the scripts in this repository.':
    '와 도커를 사용하고 싶지 않다면 이 저장소의 스크립트를 여전히 사용할 수 있습니다.',
    
    'But the majority of the scripts are written in Ruby and have various dependencies.':
    '하지만 대부분의 스크립트는 Ruby로 작성되었으며 다양한 종속성을 가지고 있습니다.',
    
    'To prepare a PC to run these examples without docker, then use the':
    '도커 없이 이러한 예제를 실행하도록 PC를 준비하려면 다음을 사용하세요',
    
    'to see the list of packages installed.': '설치된 패키지 목록을 확인하세요.',
    
    'To install': '설치하려면',
    'run the following command (to learn more about': '다음 명령을 실행하세요 (다음에 대해 자세히 알아보려면',
    'check the readme file': 'readme 파일을 확인하세요',
    
    'The next step is to confirm that docker is installed, running, and working.':
    '다음 단계는 도커가 설치되고 실행되며 작동하는지 확인하는 것입니다.',
    
    'Docker Installation': 'Docker 설치',
    
    'This should print a (possibly empty) list of images.': '이것은 (비어있을 수 있는) 이미지 목록을 출력해야 합니다.',
    
    'If it does so, skip the rest of this session.': '그렇다면 이 세션의 나머지 부분을 건너뛰세요.',
    
    'If you see any kind of error, then continue.': '어떤 종류의 오류라도 보인다면 계속하세요.',
    
    'The following steps will show how to install docker on a Fedora 40 workstation:':
    '다음 단계는 Fedora 40 워크스테이션에 도커를 설치하는 방법을 보여줍니다:',
    
    'Docker needs a backend service running, let\'s start that:': '도커는 백엔드 서비스가 실행되어야 하므로 시작하겠습니다:',
    
    'Add the current user to the docker group:': '현재 사용자를 도커 그룹에 추가:',
    
    'Logout and login again to have the list of groups updated (or run': '그룹 목록을 업데이트하려면 로그아웃 후 다시 로그인하세요 (또는',
    'to join the group in the current session without logging out and in again).':
    '를 실행하여 로그아웃/로그인 없이 현재 세션에서 그룹에 가입하세요).',
    
    'Now let\'s repeat the command to list images and see if it works:':
    '이제 이미지를 나열하는 명령을 반복하여 작동하는지 확인해 보겠습니다:',
    
    'If this is still not successful, then please seek help to get docker working properly before continuing.':
    '이것이 여전히 성공하지 못한다면 계속하기 전에 도커가 제대로 작동하도록 도움을 요청하세요.',
    
    'First Use of': '첫 번째 사용',
    
    'Now that docker is installed and working, we are ready to use': '이제 도커가 설치되고 작동하므로',
    'for the first time.': '를 처음 사용할 준비가 되었습니다.',
    
    'The': '',
    'script will look for a file called': '스크립트는 다음이라고 하는 파일을 찾습니다',
    'and if the configured docker image is not downloaded, it will start by downloading it.':
    '그리고 구성된 도커 이미지가 다운로드되지 않은 경우 다운로드부터 시작합니다.',
    
    'Let\'s invoke a simple command to check this:': '이를 확인하기 위해 간단한 명령을 호출해 보겠습니다:',
    
    'If running for the first time, then you will see some docker output downloading the image.':
    '처음 실행하는 경우 이미지를 다운로드하는 일부 도커 출력을 볼 수 있습니다.',
    
    'Depending on network speed, this will take from a few minutes to hours to complete.':
    '네트워크 속도에 따라 완료하는 데 몇 분에서 몇 시간이 걸립니다.',
    
    'Once the download has completed, then the': '다운로드가 완료되면',
    'command will run and the content of the folder should be listed.':
    '명령이 실행되고 폴더의 내용이 나열되어야 합니다.',
    
    'When using the': '다음을 사용할 때',
    'command after this, the docker image will be cached, and it should only take a second or two to bring up the docker image where the command is invoked.':
    '명령 이후 도커 이미지가 캐시되고 명령이 호출되는 도커 이미지를 불러오는 데 1-2초만 걸려야 합니다.',
    
    'It is possible to run': '다음을 실행하는 것이 가능합니다',
    'to open a long-lived interactive bash shell within the docker image.':
    '도커 이미지 내에서 오래 지속되는 대화형 bash 셸을 열기 위해.',
    
    'This can be faster if using a small PC where it takes a long time to spin up an image, or if using a std-in/out/err redirection which can also be confusing when using the':
    '이미지를 시작하는 데 오랜 시간이 걸리는 작은 PC를 사용하거나 다음을 사용할 때 혼란스러울 수 있는 std-in/out/err 리디렉션을 사용하는 경우 더 빠를 수 있습니다',
    'command.': '명령.',
    
    # CORECONF Management section
    'Basic Management Using CORECONF over MUP1': 'MUP1을 통한 CORECONF를 사용한 기본 관리',
    
    'With docker fully configured, and a board confirmed to run VelocityDRIVE-SP, we are ready to do some basic management of the board.':
    '도커가 완전히 구성되고 VelocityDRIVE-SP를 실행하는 것이 확인된 보드로 보드의 기본 관리를 수행할 준비가 되었습니다.',
    
    'This section will present some': '이 섹션에서는 일부',
    'copy-paste\'able': '복사-붙여넣기 가능한',
    'commands/examples which we encourage new users to try out.':
    '명령/예제를 제시하며 새로운 사용자들이 시도해 보기를 권장합니다.',
    
    'All the examples here will be using the': '여기의 모든 예제는',
    'tool which is part of the docker image.': '도커 이미지의 일부인 도구를 사용합니다.',
    
    'Most of the examples in this section will start by preparing a request message which is written to a file, and then use this file in the following command.':
    '이 섹션의 대부분의 예제는 파일에 작성되는 요청 메시지를 준비하는 것으로 시작하고, 다음 명령에서 이 파일을 사용합니다.',
    
    'To do this, we use the': '이를 위해 다음을 사용합니다',
    'syntax and pipe the content into a file.': '구문을 사용하여 내용을 파일로 파이프합니다.',
    
    'This is just a convenient way to make the commands copy-paste\'able, but at the end of the day, it does not matter how the content in the file is written - as long as it is written correctly.':
    '이것은 명령을 복사-붙여넣기 가능하게 만드는 편리한 방법일 뿐이지만, 결국 파일의 내용이 올바르게 작성되는 한 어떻게 작성되는지는 중요하지 않습니다.',
    
    'Let\'s start by confirming that the script can run, by invoking the script with the help option (output has been truncated):':
    '도움말 옵션으로 스크립트를 호출하여 스크립트가 실행될 수 있는지 확인하는 것부터 시작하겠습니다 (출력이 잘렸습니다):',
    
    'The': '',
    'tool can be used to access the CORECONF resources over MUP1, and when doing so, it will convert between the CBOR encoding which is what it does on the wire, and a variant of RFC7951 encoding which is used as input and output for this tool.':
    '도구는 MUP1을 통해 CORECONF 리소스에 액세스하는 데 사용할 수 있으며, 그렇게 할 때 와이어에서 수행하는 CBOR 인코딩과 이 도구의 입력 및 출력으로 사용되는 RFC7951 인코딩의 변형 간에 변환합니다.',
    
    'For a more in-depth description of CORECONF, CBOR, and RFC7951, please reference the documents in the technology section.':
    'CORECONF, CBOR 및 RFC7951에 대한 더 자세한 설명은 기술 섹션의 문서를 참조하세요.',
    
    'This tool only works if no other process has opened the serial device.':
    '이 도구는 다른 프로세스가 직렬 장치를 열지 않은 경우에만 작동합니다.',
    
    'Make sure to close any open terminal emulators.': '열린 터미널 에뮬레이터를 모두 닫으세요.',
    
    'As a first step, let\'s get the running configuration along with the status and counters of the entire switch.':
    '첫 번째 단계로 전체 스위치의 상태 및 카운터와 함께 실행 중인 구성을 가져오겠습니다.',
    
    'To do this, the serial device must be specified using the': '이를 위해 직렬 장치는 다음을 사용하여 지정해야 합니다',
    'flag, and the CoAP method must be set to': '플래그, 그리고 CoAP 메서드는 다음으로 설정해야 합니다',
    'using the': '다음을 사용하여',
    'flag:': '플래그:',
    
    'Let\'s try to get the interface status of port 1 and 2:': '포트 1과 2의 인터페이스 상태를 가져와 보겠습니다:',
    
    'Try running the command to see the actual output.': '실제 출력을 보려면 명령을 실행해 보세요.',
    
    'IP Address Configuration': 'IP 주소 구성',
    
    'As an alternative to the designated point-to-point UART/serial-based communication, it is also possible to do in-band management using an IPv4 network.':
    '지정된 점대점 UART/직렬 기반 통신의 대안으로 IPv4 네트워크를 사용한 인밴드 관리도 가능합니다.',
    
    'To do this, we need to create an L3 interface and assign an IP address.':
    '이를 위해 L3 인터페이스를 생성하고 IP 주소를 할당해야 합니다.',
    
    'For a full explanation of how the IP configuration ties into the VLAN configuration, see the document on':
    'IP 구성이 VLAN 구성과 어떻게 연결되는지에 대한 전체 설명은 다음 문서를 참조하세요',
    
    'The RFC7951 encoded CORECONF ipatch request below will create a new L3 interface called':
    '아래의 RFC7951 인코딩된 CORECONF ipatch 요청은 다음이라고 하는 새 L3 인터페이스를 생성합니다',
    
    'and it will assign the': '그리고 다음을 할당합니다',
    'and': '그리고',
    'attributes to': '속성을',
    'and': '그리고',
    'respectively:': '각각:',
    
    'Once this is done, it would be possible to do a simple ping test (remember to connect and configure the host PC accordingly).':
    '이것이 완료되면 간단한 ping 테스트를 수행할 수 있습니다 (호스트 PC를 그에 따라 연결하고 구성하는 것을 잊지 마세요).',
    
    'Disable DTLS': 'DTLS 비활성화',
    
    'The firmware is designed to be secure by default, which is a great help to do secure installations, but if the setup is being used for development, it can be desirable to start without the security layer enabled.':
    '펌웨어는 기본적으로 안전하도록 설계되어 있으며, 이는 안전한 설치를 수행하는 데 큰 도움이 되지만, 설정이 개발용으로 사용되는 경우 보안 계층을 활성화하지 않고 시작하는 것이 바람직할 수 있습니다.',
    
    'As of VelocityDRIVE-CT-2024.12 release, DTLS is not supported in the Windows tool.':
    'VelocityDRIVE-CT-2024.12 릴리스 기준으로 Windows 도구에서는 DTLS가 지원되지 않습니다.',
    
    'It is a roadmap item which we are working on, but for now, it is also required to disable DTLS if using VelocityDRIVE-CT to manage the DUT over an IPv4 network.':
    '이는 우리가 작업 중인 로드맵 항목이지만, 현재로서는 IPv4 네트워크를 통해 DUT를 관리하기 위해 VelocityDRIVE-CT를 사용하는 경우에도 DTLS를 비활성화해야 합니다.',
    
    'Setting security mode to': '보안 모드를',
    'also disables authentication entirely.': '로 설정하면 인증도 완전히 비활성화됩니다.',
    
    'This configuration should only be used in an environment which is secured by other means, or where security and authentication are not needed.':
    '이 구성은 다른 수단으로 보안이 확보된 환경이나 보안 및 인증이 필요하지 않은 환경에서만 사용해야 합니다.',
    
    'The request below simply sets the security mode to': '아래 요청은 단순히 보안 모드를',
    'which means that DTLS is disabled.': '로 설정하며, 이는 DTLS가 비활성화됨을 의미합니다.',
    
    'Once the request is completed, the configuration must be saved in startup-config, and the device needs to be reset to apply the new security configuration.':
    '요청이 완료되면 구성을 startup-config에 저장해야 하며, 새로운 보안 구성을 적용하려면 장치를 재설정해야 합니다.',
    
    'This is the only configuration change which requires a reboot; all other configurations are applied directly.':
    '이는 재부팅이 필요한 유일한 구성 변경입니다. 다른 모든 구성은 직접 적용됩니다.',
    
    'To save the configuration, an RPC needs to be triggered as shown below:':
    '구성을 저장하려면 아래와 같이 RPC를 트리거해야 합니다:',
    
    'We can now finally reboot the device and connect to it over IP without DTLS:':
    '이제 마침내 장치를 재부팅하고 DTLS 없이 IP를 통해 연결할 수 있습니다:',
    
    # Common content words
    'Important': '중요',
    'Note': '참고',
    'Tip': '팁',
    'Warning': '경고',
    'Example': '예제',
    'Examples': '예제',
    'examples': '예제',
    'Output': '출력',
    'output': '출력',
    'Input': '입력',
    'input': '입력',
    'Command': '명령',
    'command': '명령',
    'File': '파일',
    'file': '파일',
    'Directory': '디렉터리',
    'directory': '디렉터리',
    'Configuration': '구성',
    'configuration': '구성',
    'Installation': '설치',
    'installation': '설치',
    'Setup': '설정',
    'setup': '설정',
    'Testing': '테스트',
    'testing': '테스트',
    'Validation': '검증',
    'validation': '검증',
    'Prerequisites': '사전 요구사항',
    'Overview': '개요',
    'overview': '개요',
    'Reference': '참조',
    'reference': '참조',
}

def translate_content(filepath):
    """Translate HTML content comprehensively"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Apply content translations
        for eng, kor in content_translations.items():
            # Replace exact text matches
            content = content.replace(eng, kor)
            
            # Replace with word boundaries for better accuracy
            content = re.sub(
                r'\b' + re.escape(eng) + r'\b',
                kor,
                content,
                flags=re.IGNORECASE
            )
        
        # Fix specific patterns
        # Fix admonition blocks
        content = re.sub(
            r'<div class="admonitionblock ([^"]+)">',
            lambda m: f'<div class="admonitionblock {content_translations.get(m.group(1), m.group(1))}">',
            content
        )
        
        # Fix class attributes that might contain English words
        content = re.sub(
            r'class="admonitionblock important"',
            'class="admonitionblock 중요"',
            content
        )
        
        content = re.sub(
            r'class="admonitionblock tip"',
            'class="admonitionblock 팁"',
            content
        )
        
        content = re.sub(
            r'class="admonitionblock note"',
            'class="admonitionblock 참고"',
            content
        )
        
        # Fix icon titles
        content = re.sub(
            r'title="Important"',
            'title="중요"',
            content
        )
        
        content = re.sub(
            r'title="Tip"',
            'title="팁"',
            content
        )
        
        content = re.sub(
            r'title="Note"',
            'title="참고"',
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
        if translate_content(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Content updated: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Translated content in {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()