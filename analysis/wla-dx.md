# 디스크 A WLA-DX 전환 검증

[편집 방법](../source/asm/README.md)

## 자원표와 명령 전환

[배치 정의](../source/asm/layout.asm)에서 섹터 번호와 RAM 주소를 관리한다. [자원표](../source/asm/resources.asm)는 압축된 음악의 오프셋으로 트랙, 섹터와 RAM 포인터를 조립한다. 자원 00h의 읽기 길이와 57h·58h의 레코드도 이 파일에서 생성한다. [명령 정의](../source/asm/commands.asm)는 발화·무음·동작 속성과 종료 토큰을 정하고 엔진과 대사 조립에 함께 쓰인다.

시험 사본에서 CLEAR를 35h, REST를 1234h로 변경했을 때 `CLEAR $01`, `REST`, `END_EVENT`가 `35 01 34 12 0F`로 조립됐다. EventLoad를 6100h로 바꾸면 자원 57h의 레코드는 `0E 03 0C 00 00 61 00 00`이 됐다.

D88과 IPS는 전환 전 파일과 각각 일치했다. QUASI88에서 일반판 전투 5회와 이벤트 6개, 오류창과 복귀, 엔딩 28,784행, 게임오버 고정 15화면과 스크롤 35줄을 검사했다. [게임오버 비교표](tables/gameover-check.csv)의 SHA-256은 이전과 같다.

## 기존 엔진 분석

PC88 REA에서 자원 05h, 06h, 07h를 0100h 기준으로 해석했다. 이벤트는 [명령 실행표](tables/speech-normal.csv)의 바로 다음 HL까지를 한 명령으로 분리했다. 각 장면의 0Fh까지 순서대로 조립하고 그 뒤 원본 영역은 유지한다. [엔딩](ending-engine.md)은 0B62h 포인터, 게임오버는 046Ah 포인터가 종료 표식을 따라 이동한다.

원본 A에서 RAM판을 조립해 [기존 SHA-256](ramfont.md)과 일치했다. 이 경로는 이벤트·엔딩 raw 변경표, 게임오버 JSONL, 홀드 패치를 적용하지 않는다. WLA-DX가 코드와 전처리된 스크립트를 조립하며 Python은 문자표 생성과 디스크 배치를 담당한다.

[일반판 전투 경로](battle-clear.md)와 [엔딩 24구간](ending-engine.md)을 QUASI88에서 검사했다.

ERROR 07은 [전용 RAM 글꼴과 디스크 재시도](error07.md)를 검증했다. 게임오버는 실제 전투 패배로 실행 검증했다.

[게임오버 50구간 실행 검증](gameover-check.md)
