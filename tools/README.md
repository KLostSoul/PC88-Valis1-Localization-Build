# 바리스 1 V.103 빌드 도구

## 디스크 A RAM판

Python 3.11 이상과 WLA-DX 10.8을 사용한다. [빌드·검증 명령](../README.md) · [ASM 편집](../source/asm/README.md) · [QUASI88 시험](../analysis/ramfont.md)

- [assembly.py](valis_rebuild/assembly.py)는 대사와 Z80 코드를 조립하고 명령 인수와 화면 경계를 검사한다.
- [ramfont.py](valis_rebuild/ramfont.py)는 글꼴과 장면별 색인, 조립한 엔진과 스크립트를 디스크 A에 배치한다.
- [엔딩 24구간](../analysis/ending-engine.md) · [화면별 주소표](../analysis/tables/ending-credits.csv)

## 명령과 보고서

| 명령 | 동작 |
|---|---|
| `build --d88 import` | 원본 A를 확인하고 `output/`에 D88과 IPS를 생성한다. `--out`으로 출력 폴더를 지정한다. |
| `verify --d88 output/valis_disk_a_V.103.d88` | 현재 소스로 다시 빌드해 비교한다. 같은 이름의 IPS가 있으면 재적용한다. |
| `compare --built 파일 --reference 기준파일 --fail-on-diff` | D88 전체를 바이트 단위로 대조한다. |
| `export-original --d88 import` | 원본 디스크의 구조와 데이터를 내보낸다. |

프로젝트 루트에서 `python -m tools.valis_rebuild` 뒤에 명령을 붙인다. `verify`에 출력 폴더를 지정하면 D88 한 개와 해당 IPS가 필요하다. 다른 원본 경로는 `--original-d88`로 지정한다.

`exact_release_match`와 `ips_release_match`는 각각 D88과 IPS가 [배포 기준](../source/release-baseline.json)에 일치하는지 나타낸다. 편집한 빌드는 `verify`의 `matches_current_source`와 `ips.reapplied_matches_output`을 확인한다.

## 빌드 구성

| 모듈 | 역할 |
|---|---|
| [cli.py](valis_rebuild/cli.py) · [pipeline.py](valis_rebuild/pipeline.py) | 원본 해시 검사, 빌드와 검증 |
| [kanji.py](valis_rebuild/kanji.py) | 한글 글리프 TXT를 32바이트로 변환 |
| [logo.py](valis_rebuild/logo.py) | 로고 PNG 인코딩 |
| [codec.py](valis_rebuild/codec.py) · [d88.py](valis_rebuild/d88.py) | 데이터 변환과 디스크 구조 처리 |
| [ips.py](valis_rebuild/ips.py) · [outputs.py](valis_rebuild/outputs.py) | IPS 생성·재적용과 결과 저장 |
