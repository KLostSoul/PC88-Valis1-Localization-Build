# 스크립트와 출력 엔진의 조립 과정

## 입력과 출력

[빌드](../README.md)는 원본 디스크 A와 저장소의 ASM·글리프 TXT·로고 PNG를 사용한다. 한글판 D88과 원본 A용 IPS를 생성한다. 실행에는 원본 디스크 B와 원본 KANJI1이 필요하다.

## 조립과 배치

1. [대사 전처리기](../tools/valis_rebuild/assembly.py)가 UTF-8 문자열을 장면별 글리프 순번과 조립식으로 바꾸고 명령 인수를 검사한다.
2. [명령 정의](../source/asm/commands.asm)와 [Z80 엔진](../source/asm/engine/)을 WLA-DX로 조립한다. 각 엔진 패치의 링크 위치와 끝 주소를 대조한다.
3. [배치 도구](../tools/valis_rebuild/ramfont.py)가 압축 오프셋과 글리프 순번을 전달한다. [자원표](../source/asm/resources.asm)와 [주소 정의](../source/asm/layout.asm)로 자원 레코드와 포인터를 조립한다.
4. [빌드 파이프라인](../tools/valis_rebuild/pipeline.py)이 로고를 적용한 이미지에 조립 결과를 배치하고 원본 A에 IPS를 재적용해 출력과 비교한다.

## 조립 결과 확인

[장면별 용량](../source/asm/README.md#장면별-용량)에서 각 스크립트의 남은 공간을 확인한다. [WLA-DX 검증 기록](../analysis/wla-dx.md)은 명령 코드와 자원표를 변경했을 때 실제 디스크에 반영된 바이트를 설명한다.

출력 엔진을 수정한 뒤에는 [회귀 테스트](../tests/README.md)를 실행하고 [장면별 실행 기록](../analysis/README.md)을 기준으로 화면 전환과 문자 출력을 점검한다.
