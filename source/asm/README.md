# 바리스 1 V.103 ASM 편집

프로젝트 루트에서 실행한다. WLA-DX 10.8의 wla-z80.exe와 wlalink.exe는 tools/wla_dx_v10.8에 둔다.

```powershell
python -m tools.valis_rebuild build --d88 import
```

## 조립 정의

| 파일 | 편집 대상 |
|---|---|
| [layout.asm](layout.asm) | 논리 섹터, 자원 번호, RAM 적재 주소, 대사 범위, 글꼴 포인터 |
| [resources.asm](resources.asm) | 오류창 섹터 수, 음악 15개 위치와 포인터, 글꼴 자원 57h·58h |
| [commands.asm](commands.asm) | 이벤트 명령, 인수 개수, 문자 토큰, 속성, REST, 종료 코드와 화면 제한 |

Python과 WLA-DX가 함께 읽는 `.define` 값은 십진수 또는 `$6000` 형식의 16진수로 쓴다. 주소 연산은 ASM 매크로와 엔진 명령에서 수행한다. 자원표의 `Patch`와 `End` 레이블은 같은 접미사를 사용한다. WLA-DX가 만든 두 레이블 사이만 원본 자원표에 반영한다.

## 대사

[scripts/event1.asm](scripts/event1.asm)부터 event6.asm까지 UTF-8로 편집한다.

```asm
    SPEECH "레이코"
    TEXT " "
    SPEECH "비를"
    PUNCT "？"
```

| 명령 | 동작 |
|---|---|
| SPEECH | 발화 속성 0. 한글은 그림 전환과 비프 요청을 동반한다. 공백은 16틱 대기한다 |
| TEXT | 이벤트에서는 속성 8. 비프 없이 10틱 대기한다 |
| PUNCT | 。 50틱, 、와 ・ 30틱, ？와 ！ 32틱 |
| REST | 인수 없이 사용한다. 출력 없이 16틱을 요청한다 |
| ANIM | 한 문자 다음에 그림 번호를 두 개씩 묶어 쓴다. 0에서 종료한다 |
| POSE, MOTION | 그림 동작과 가변 길이 인수 |
| PALETTE, EFFECT, LOAD, BACKDROP | 색상, 화면 효과, 자원 적재, 배경 처리 |
| CLEAR, MODE6, MODE7, MUSIC | 문자 지우기, 화면 모드, 음악 제어 |
| END_EVENT | 이벤트 종료 |

발화 속도와 음높이는 장면 데이터 2804h와 2805h에서 읽는다. [발화 분석](../../analysis/speech.md)에 실제 프레임과 ESC 정지, 스페이스 처리를 정리했다. 문자 사이 공백과 문장부호는 원하는 대기에 맞춰 따로 지정한다. 한글은 source/kanji의 글리프를 사용한다. 이벤트별 중복 제외 최대 263자다. 1–6의 스크립트 한도는 각각 2048, 4096, 2048, 2048, 3072, 1024바이트다.

## V.103 조립 크기

| 구간 | 사용 바이트 | 한도 | 남은 바이트 | 한글 종류 |
|---|---:|---:|---:|---:|
| 이벤트 1 | 1,562 | 2,048 | 486 | 151 |
| 이벤트 2 | 3,702 | 4,096 | 394 | 263 |
| 이벤트 3 | 2,033 | 2,048 | 15 | 213 |
| 이벤트 4 | 1,813 | 2,048 | 235 | 192 |
| 이벤트 5 | 3,023 | 3,072 | 49 | 214 |
| 이벤트 6 | 875 | 1,024 | 149 | 113 |
| 엔딩 | 3,622 | 3,622 | 0 | 137 |
| 게임오버 | 3,341 | 3,341 | 0 | 99 |

이벤트 2에서 새로운 한글을 추가하려면 기존 글자 중 한 종류를 줄여야 한다. 엔딩과 게임오버는 대사를 늘린 만큼 같은 구간의 다른 문장이나 공백을 줄인다. 스크롤은 각 줄의 폭을 유지한다.

## 엔딩과 게임오버

[scripts/ending.asm](scripts/ending.asm)은 24개 화면, 최대 3622바이트다. TEXT와 CREDIT은 연속으로 이어지며 20칸마다 줄이 바뀐다. END_PAGE가 화면을 끝낸다. [화면 원점과 기존 길이](../../analysis/tables/ending-credits.csv)를 확인한다.

[scripts/gameover.asm](scripts/gameover.asm)은 최대 3,341바이트다. 고정 화면 15개 뒤에 SCROLL 35줄이 이어진다. 스크롤은 공백 포함 한 줄 20칸이다. 스크롤 10·17·22·31·33·35줄 뒤에 END_PAGE를 둔다.

## 디스크 오류창

[scripts/error07.asm](scripts/error07.asm)은 디스크 오류 안내다. ErrorNo, DiskNo, DriveNo는 각각 오류 번호의 끝자리, 디스크 번호, 드라이브 번호다. 각 레이블 바로 뒤의 숫자 한 자리는 유지한다. 한글은 오류창 전용 RAM 글꼴을 사용한다. 최대 32종, 명령열 83바이트까지 지원한다. [실행 검증](../../analysis/error07.md)

## 엔진

[engine/event.asm](engine/event.asm)의 Dispatch, Character, Animated, WaitTicks, Beep, Face, DrawGlyph가 이벤트 출력을 담당한다. ending.asm, gameover.asm, error07.asm은 각 오버레이의 코드다. sub.asm과 table.asm은 자원 전송과 압축 해제, bootstrap.asm은 게임오버 초기화를 담당한다.

Python은 글리프 순번과 압축 위치를 계산하고 문자열을 조립식으로 변환한다. WLA-DX는 명령 바이트, 자원표, 장면별 글꼴 포인터를 조립한다. 엔진의 .org와 end 주석은 시작 주소와 끝 다음 주소를 지정한다. 링크 심벌로 경계를 검사한다.

[게임오버 50구간 실행 검증](../../analysis/gameover-check.md)
