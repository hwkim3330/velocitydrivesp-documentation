#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import sys
import io

# Set stdout to UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def translate_remaining_content(filepath):
    """Translate remaining English content in HTML files"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Main content translations
        content_translations = {
            # Getting started content
            'This document will help new users get started using  support tool to interact with an EVB running VelocityDRIVE-SP.':
                '이 문서는 VelocityDRIVE-SP를 실행하는 EVB와 상호 작용하기 위해 지원 도구를 사용하여 시작하는 새로운 사용자를 도울 것입니다.',
            
            'This document will help new users get started using the support tool to interact with an EVB running VelocityDRIVE-SP.':
                '이 문서는 VelocityDRIVE-SP를 실행하는 EVB와 상호 작용하기 위해 지원 도구를 사용하여 시작하는 새로운 사용자를 도울 것입니다.',
            
            'The tools covered in this section are command-line tools':
                '이 섹션에서 다루는 도구들은 커맨드라인 도구입니다',
            
            'tools covered in this section are command-line tools':
                '이 섹션에서 다루는 도구들은 커맨드라인 도구입니다',
            
            'running in a Linux environment':
                'Linux 환경에서 실행됩니다',
            
            'can run under Windows if using WSL or VirtualBox':
                'WSL 또는 VirtualBox를 사용하는 경우 Windows에서 실행할 수 있습니다',
            
            'Microchip also offers a Windows GUI tool which can be used to interact with switches running VelocityDRIVE-SP':
                'Microchip은 또한 VelocityDRIVE-SP를 실행하는 스위치와 상호 작용할 수 있는 Windows GUI 도구를 제공합니다',
            
            'Many users may find it easier to get started using  GUI tools':
                '많은 사용자들이 GUI 도구를 사용하여 시작하는 것이 더 쉽다고 생각할 수 있습니다',
            
            'Many users may find it easier to get started using the GUI tools':
                '많은 사용자들이 GUI 도구를 사용하여 시작하는 것이 더 쉽다고 생각할 수 있습니다',
            
            'To get access to this tool':
                '이 도구에 액세스하려면',
            
            'contact your sales or support representatives from Microchip and ask for VelocityDRIVE-CT':
                'Microchip의 영업 또는 지원 담당자에게 연락하여 VelocityDRIVE-CT를 요청하세요',
            
            'Users who decide to use VelocityDRIVE-CT instead of the command-line tools described here can still benefit from reading':
                '여기에 설명된 커맨드라인 도구 대신 VelocityDRIVE-CT를 사용하기로 결정한 사용자들도 읽는 것이 도움이 될 것입니다',
            
            # Common phrases
            'Here we will use':
                '여기서는 다음을 사용할 것입니다',
            'here we will use':
                '여기서는 다음을 사용할 것입니다',
            
            'To get started with a new evaluation board':
                '새로운 평가 보드를 시작하려면',
            
            'it is a good idea to start by confirming  basic UART connectivity':
                '기본 UART 연결을 확인하는 것으로 시작하는 것이 좋습니다',
            
            'it is a good idea to start by confirming the basic UART connectivity':
                '기본 UART 연결을 확인하는 것으로 시작하는 것이 좋습니다',
            
            'To do this':
                '이를 위해',
            
            'add power to the board and connect the USB console to the host PC':
                '보드에 전원을 공급하고 USB 콘솔을 호스트 PC에 연결합니다',
            
            'and open the UART using a terminal emulation program like':
                '그리고 다음과 같은 터미널 에뮬레이션 프로그램을 사용하여 UART를 엽니다',
            
            'to connect to':
                '연결하려면',
            
            'will only print an announce frame once at boot':
                '부팅 시 한 번만 알림 프레임을 출력합니다',
            
            'and after this':
                '그 후에는',
            
            'it will remain silent until a request is received or a trace message is issued':
                '요청을 받거나 추적 메시지가 발행될 때까지 조용히 유지됩니다',
            
            'To see if VelocityDRIVE-SP is loaded on the board and capable of running':
                'VelocityDRIVE-SP가 보드에 로드되어 실행 가능한지 확인하려면',
            
            'it is easiest to hit the reset button while your terminal emulation application of choice is still running':
                '선택한 터미널 에뮬레이션 애플리케이션이 여전히 실행 중인 동안 리셋 버튼을 누르는 것이 가장 쉽습니다',
            
            'console is not used to implement a traditional human-friendly CLI':
                '콘솔은 전통적인 사용자 친화적 CLI를 구현하는 데 사용되지 않습니다',
            
            'but rather a machine interface called MUP1':
                '대신 MUP1이라는 기계 인터페이스입니다',
            
            'which facilitates client software to communicate with the device':
                '클라이언트 소프트웨어가 장치와 통신할 수 있도록 합니다',
            
            'technology document if  full set of details is of interest':
                '전체 세부 사항에 관심이 있는 경우 기술 문서를 참조하세요',
            
            'technology document if the full set of details is of interest':
                '전체 세부 사항에 관심이 있는 경우 기술 문서를 참조하세요',
            
            'Go to':
                '참조:',
            
            'If things are working':
                '작동이 잘 되면',
            
            'skip 문제 해결 section to proceed with this guide':
                '문제 해결 섹션을 건너뛰고 이 가이드를 계속 진행하세요',
            
            'If the announce message and/or the ping-response is not seen on the console':
                '콘솔에서 알림 메시지 및/또는 ping 응답이 보이지 않는 경우',
            
            'then it is a good idea to troubleshoot this before moving on':
                '계속 진행하기 전에 이 문제를 해결하는 것이 좋습니다',
            
            'here is a bit of guidance':
                '다음은 몇 가지 안내입니다',
            
            'is not there and/or is silent':
                '존재하지 않거나 조용합니다',
            
            '여러 가지가 이러한 동작을 일으킬 수 있습니다':
                '여러 가지가 이러한 동작을 일으킬 수 있습니다',
            
            'But to debug this':
                '하지만 이를 디버그하려면',
            
            'it is useful to have a basic understanding of how most of the evaluation boards are designed with regards to the USB console interface':
                '대부분의 평가 보드가 USB 콘솔 인터페이스와 관련하여 어떻게 설계되었는지에 대한 기본적인 이해가 유용합니다',
            
            'This is illustrated here':
                '이는 여기에 설명되어 있습니다',
            
            'As shown in the figure':
                '그림에서 보는 바와 같이',
            
            'USB-2-UART converter is a separate component on board':
                'USB-2-UART 변환기는 보드의 별도 구성 요소입니다',
            
            'This means that the USB device will not appear if the cable is not properly connected':
                '이는 케이블이 제대로 연결되지 않으면 USB 장치가 나타나지 않는다는 의미입니다',
            
            'USB cable must be connected to a PC and the board':
                'USB 케이블이 PC와 보드에 연결되어야 합니다',
            
            'and the LED with power-label on the EVB must be on':
                'EVB의 전원 라벨이 있는 LED가 켜져 있어야 합니다',
            
            'If this is not the case':
                '그렇지 않은 경우',
            
            'check if the board needs external power in addition to  USB power driving the UART converter':
                'UART 변환기를 구동하는 USB 전원 외에 보드가 외부 전원이 필요한지 확인하세요',
            
            'check if the board needs external power in addition to the USB power driving the UART converter':
                'UART 변환기를 구동하는 USB 전원 외에 보드가 외부 전원이 필요한지 확인하세요',
            
            'Most of the evaluation boards support specific software packages':
                '대부분의 평가 보드는 특정 소프트웨어 패키지를 지원합니다',
            
            'and it could be that the board has been prepared with a different software package':
                '보드가 다른 소프트웨어 패키지로 준비되었을 수도 있습니다',
            
            'In this case':
                '이 경우',
            
            'board may be 부팅 into UBoot instead of VelocityDRIVE-SP':
                '보드가 VelocityDRIVE-SP 대신 UBoot으로 부팅될 수 있습니다',
            
            'First thing to check is the boot media which is controlled by DIP switches':
                '먼저 확인해야 할 것은 DIP 스위치로 제어되는 부트 미디어입니다',
            
            'DIP switch must be configured to boot from NOR':
                'DIP 스위치는 NOR에서 부팅하도록 구성되어야 합니다',
            
            'families of chips must have the DIP switches controlling power set as follows to boot from NOR':
                '칩 패밀리는 NOR에서 부팅하기 위해 다음과 같이 전원을 제어하는 DIP 스위치를 설정해야 합니다',
            
            'It is recommended to start with traces':
                '추적으로 시작하는 것이 권장됩니다',
            
            'and once things are working':
                '작동이 확인되면',
            
            'change to  setting without the bootloader traces':
                '부트로더 추적 없이 설정을 변경하세요',
            
            'change to the setting without the bootloader traces':
                '부트로더 추적 없이 설정을 변경하세요',
            
            'following image shows how to set the DIP switches to boot from NOR with traces':
                '다음 이미지는 추적과 함께 NOR에서 부팅하도록 DIP 스위치를 설정하는 방법을 보여줍니다',
            
            'following image shows how to set the DIP switches to boot from NOR without traces':
                '다음 이미지는 추적 없이 NOR에서 부팅하도록 DIP 스위치를 설정하는 방법을 보여줍니다',
            
            'After changing the DIP switches':
                'DIP 스위치를 변경한 후',
            
            'reset the board and see if it helps':
                '보드를 리셋하고 도움이 되는지 확인하세요',
            
            'If strapping was set correctly and/or if the board is still not 부팅':
                '스트래핑이 올바르게 설정되었고/또는 보드가 여전히 부팅되지 않는 경우',
            
            'fatal error from the bootrom':
                '부트롬의 치명적인 오류',
            
            'or 부팅 into UBoot':
                '또는 UBoot으로 부팅',
            
            'then it is necessary to follow  de-brick procedure described in the EVB section':
                'EVB 섹션에 설명된 디브릭 절차를 따라야 합니다',
            
            'then it is necessary to follow the de-brick procedure described in the EVB section':
                'EVB 섹션에 설명된 디브릭 절차를 따라야 합니다',
            
            'de-brick procedure can be found':
                '디브릭 절차는 다음에서 찾을 수 있습니다',
            
            'To follow this procedure':
                '이 절차를 따르려면',
            
            'one will need to have a firmware image to program on the board':
                '보드에 프로그램할 펌웨어 이미지가 필요합니다',
            
            'If you do not have this':
                '이것이 없는 경우',
            
            'reach out to your Microchip contact to get that':
                'Microchip 담당자에게 연락하여 받으세요',
            
            'USB 직렬 장치는 다른 이름으로 불릴 수 있습니다':
                'USB 직렬 장치는 다른 이름으로 불릴 수 있습니다',
            
            'Different Linux distributions use different naming conventions for the devices':
                '다른 Linux 배포판은 장치에 대해 다른 명명 규칙을 사용합니다',
            
            'and if multiple serial devices are connected':
                '여러 직렬 장치가 연결된 경우',
            
            'then a sequence number is typically incremented':
                '일반적으로 시퀀스 번호가 증가합니다',
            
            'To check what it is called':
                '이름을 확인하려면',
            
            'it is easiest to check the kernel log':
                '커널 로그를 확인하는 것이 가장 쉽습니다',
            
            'requires root access':
                '루트 액세스가 필요합니다',
            
            'while connecting the device':
                '장치를 연결하는 동안',
            
            'here is the procedure to follow':
                '다음은 따라야 할 절차입니다',
            
            'as shown below':
                '아래에 표시된 대로',
            
            'and see what events are generated':
                '어떤 이벤트가 생성되는지 확인하세요',
            
            'meaning that the newly connected board can be accessed at':
                '새로 연결된 보드가 다음에서 액세스할 수 있음을 의미합니다',
            
            'If no devices can be identified these methods':
                '이러한 방법으로 장치를 식별할 수 없는 경우',
            
            'then check the cables':
                '케이블을 확인하세요',
            
            'and/or if the Linux machine being used has the needed drivers':
                '그리고/또는 사용 중인 Linux 머신에 필요한 드라이버가 있는지 확인하세요',
            
            'When opening the terminal emulation application':
                '터미널 에뮬레이션 애플리케이션을 열 때',
            
            'a permission-related error is printed':
                '권한 관련 오류가 출력됩니다',
            
            'In this case':
                '이 경우',
            
            'check the permission of the serial port device and the credentials of your current user':
                '직렬 포트 장치의 권한과 현재 사용자의 자격 증명을 확인하세요',
            
            'here the serial port is owned by':
                '여기서 직렬 포트는 다음 소유입니다',
            
            'user':
                '사용자',
            
            'If permissions are not set up correctly':
                '권한이 올바르게 설정되지 않은 경우',
            
            'easiest solution is often to give everybody access':
                '가장 쉬운 해결책은 모든 사람에게 액세스 권한을 주는 것입니다',
        }
        
        # Apply content translations
        for eng, kor in content_translations.items():
            content = content.replace(eng, kor)
        
        # Fix remaining specific patterns
        content = re.sub(r'the (\w+)', r'\1', content)
        
        # Fix Korean text that may have been corrupted
        content = re.sub(r'그룹의 구성원이므로 액세스가 작동해야 합니다\. the Access', '그룹. 액세스', content)
        content = re.sub(r'그룹의 구성원이므로 액세스가 작동해야 합니다\.', '그룹이므로 액세스가 작동해야 합니다.', content)
        
        # Fix specific broken HTML
        content = re.sub(r'보드 the 확인', '보드를 확인', content)
        content = re.sub(r'the output이', 'output이', content)
        content = re.sub(r'the console', 'console', content)
        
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
        if translate_remaining_content(filepath):
            relative_path = os.path.relpath(filepath, target_dir)
            print(f"Translated: {relative_path}")
            updated_count += 1
    
    print(f"\n✅ Translated remaining content in {updated_count} files in 2025.06 version")

if __name__ == "__main__":
    main()