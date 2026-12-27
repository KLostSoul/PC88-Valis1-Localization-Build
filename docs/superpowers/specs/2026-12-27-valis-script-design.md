# 바리스 1 V.103 스크립트와 출력 엔진

## 입력과 출력

[빌드](../../../README.md)는 원본 디스크 A와 저장소의 ASM·글리프 TXT·로고 PNG를 사용한다. 한글판 D88과 원본 A용 IPS를 생성한다. 실행에는 원본 디스크 B와 원본 KANJI1이 필요하다.

## 조립과 배치

1. [대사 전처리기](../../../tools/valis_rebuild/assembly.py)가 UTF-8 문자열을 장면별 글리프 순번과 조립식으로 바꾸고 명령 인수를 검사한다.
2. [명령 정의](../../../source/asm/commands.asm)와 [Z80 엔진](../../../source/asm/engine/)을 WLA-DX로 조립한다. 각 엔진 패치의 링크 위치와 끝 주소를 대조한다.
3. [배치 도구](../../../tools/valis_rebuild/ramfont.py)가 압축 오프셋과 글리프 순번을 전달한다. [자원표](../../../source/asm/resources.asm)와 [주소 정의](../../../source/asm/layout.asm)로 자원 레코드와 포인터를 조립한다.
4. [빌드 파이프라인](../../../tools/valis_rebuild/pipeline.py)이 로고를 적용한 이미지에 조립 결과를 배치하고 원본 A에 IPS를 재적용해 출력과 비교한다.

## 검증

[장면별 용량](../../../source/asm/README.md) · [엔딩 24구간](../../../analysis/ending-engine.md) · [게임오버 50구간](../../../analysis/gameover-check.md) · [오류창](../../../analysis/error07.md) · [전투 5회와 이벤트 6개](../../../analysis/battle-clear.md)
