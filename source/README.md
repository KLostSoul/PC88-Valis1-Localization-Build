# 한글 패치 소스 편집

편집할 장면이나 그림을 아래 표에서 선택합니다. 텍스트 파일은 UTF-8로 저장합니다.

| 편집 대상 | 파일 | 확인할 항목 |
|---|---|---|
| 이벤트 대사 | [event1.asm](asm/scripts/event1.asm)부터 [event6.asm](asm/scripts/event6.asm)까지 | [발화 명령과 장면별 용량](asm/README.md) |
| 엔딩과 제작진 | [ending.asm](asm/scripts/ending.asm) | 24개 화면의 줄 폭과 종료 위치 |
| 게임오버 | [gameover.asm](asm/scripts/gameover.asm) | 고정 15화면과 스크롤 35줄 |
| 디스크 오류창 | [error07.asm](asm/scripts/error07.asm) | 오류·디스크·드라이브 번호 위치 |
| 한글 모양 | [글리프 TXT 476개](kanji/) | 한 글자당 16×16픽셀 |
| 타이틀 로고 | [PNG 6장](GFX/) | [그림별 크기와 색상](tables/logo/README.md) |

## 한글 글리프

1. [글리프 폴더](kanji/)에서 바꿀 음절을 찾습니다. 예를 들어 ‘가’는 파일명에 `U+AC00`이 들어 있고 머리말에 `syllable=가`가 적혀 있습니다.
2. 머리말 아래의 16행을 편집합니다. 한 줄에 16칸씩 `■`는 켜진 픽셀, `□`는 꺼진 픽셀입니다.
3. 파일명과 머리말을 유지하고 저장합니다. 같은 글자를 쓰는 모든 장면에 적용됩니다.

## 편집 결과 확인

저장소 루트에서 [빌드](../README.md#빌드) 후 [현재 소스와 IPS 적용 결과](../docs/README.md#검증-결과-읽기)를 확인합니다. 에뮬레이터에서는 새로 생성된 디스크 A를 다시 장착합니다.

엔진을 수정할 때는 [ASM 정의와 출력 루틴](asm/README.md#엔진) 및 [조립 순서](../docs/script-engine.md)를 참고합니다.
