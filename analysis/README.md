# 실행 검증과 엔진 분석

[디스크 A 검증 보고서](ramfont.md)에 V.103의 빌드 결과, QUASI88 실행 조건과 글꼴 적재 방식을 정리했습니다.

## 장면별 실행 기록

| 확인할 동작 | 분석 | 측정 자료 |
|---|---|---|
| 이벤트와 전투 전환 | [전투 결과를 제어해 이벤트 6개 진행](battle-clear.md) | [전투 5회 기록](logs/battle-clear.txt) |
| 대사 출력 | [발화·대기·공백·문장부호](speech.md) | [키 입력별 측정표](speech.md#측정-자료) |
| 엔딩 | [내레이션과 제작진 출력](ending-engine.md) | [24개 화면의 주소와 글자 수](tables/ending-credits.csv) |
| 게임오버 | [고정 화면 15개와 스크롤 35줄](gameover-check.md) | [50구간 비교](tables/gameover-check.csv) |
| 게임오버 배경 | [일본어판과 V.103의 스크롤 시점](gameover-check.md#일본어-원본과-v103의-상단-배경-차이) | [CPU 사이클 실측표](tables/gameover-cycles.csv) |
| 디스크 오류 | [ERROR 07 표시와 재시도](error07.md) | [전투 복귀 기록](logs/error07.txt) |

## 구현과 초기 조사

[스크립트 조립 과정](../docs/script-engine.md)과 [WLA-DX 전환 시험](wla-dx.md)은 현재 빌드가 명령과 자원표를 만드는 방식을 설명합니다.

아래 자료는 디스크 A에 한글 글꼴을 넣기 전에 조사한 기록입니다. 최종 배치는 [V.103 자원 배치](ramfont.md#자원-배치)를 기준으로 확인합니다.

| 조사 대상 | 근거 |
|---|---|
| [이벤트별 RAM 사용량](event-ram.md) | [메모리 접근 기록](logs/event-ram.txt) |
| [글리프 출력과 VRAM 전환](glyph-vram.md) | [뱅크 전환 기록](logs/glyph-vram.txt) |
| [디스크 저장 공간](disk-space.md) | [디스크 A](tables/disk-A.csv), [디스크 B](tables/disk-B.csv), [측정 도구](disk-space.py) |
| [기존 한글판과 참고 저장소 비교](mirror-repository-comparison.md) | KANJI1 패치 방식의 소스 구성 |
