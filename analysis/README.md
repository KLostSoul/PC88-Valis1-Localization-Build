# 바리스 1 V.103 분석 자료

[RAM판 빌드](../README.md) · [ASM 편집](../source/asm/README.md)

## RAM판 설계와 검증

| 항목 | 분석 | 근거 |
|---|---|---|
| 디스크 A 통합 | [글꼴 476자와 이벤트 6개](ramfont.md) | [V.103 기준 해시](../source/release-baseline.json) |
| ASM 전환 | [WLA-DX 조립과 수정 시험](wla-dx.md) | [명령과 제어 코드](../source/asm/commands.asm) |
| 전투 | [일반판 진행 경로](battle-clear.md) | [5회 클리어 기록](logs/battle-clear.txt) |
| 발화 | [효과음·대기·공백·문장부호](speech.md) | [기본](tables/speech-normal.csv) · [유지](tables/speech-held.csv) · [전환](tables/speech-toggle.csv) · [포트](logs/speech-ports.txt) · [ESC](logs/speech-esc.txt) |
| 엔딩 | [내레이션과 크레딧](ending-engine.md) | [24개 화면](tables/ending-credits.csv) |
| 게임오버 | [고정 화면 15개와 스크롤 35줄](gameover-check.md) | [50구간 비교](tables/gameover-check.csv) · [진입 경로](logs/gameover-route.txt) |
| 디스크 오류 | [ERROR 07과 재시도](error07.md) | [실행 기록](logs/error07.txt) |

## RAM판 설계 전 측정 자료

| 항목 | 측정 자료 |
|---|---|
| [이벤트별 RAM 사용량](event-ram.md) | [접근 기록](logs/event-ram.txt) |
| [글리프 출력과 VRAM 전환](glyph-vram.md) | [뱅크 전환 기록](logs/glyph-vram.txt) |
| [디스크 저장 공간](disk-space.md) | [디스크 A](tables/disk-A.csv) · [디스크 B](tables/disk-B.csv) · [측정 도구](disk-space.py) |

[저장소 비교](mirror-repository-comparison.md)
