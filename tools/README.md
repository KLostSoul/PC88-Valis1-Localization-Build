# 빌드 도구

저장소 루트에서 Python 3.11 이상으로 실행합니다. Z80 코드 조립에는 [WLA-DX 10.8](wla_dx_v10.8/)을 사용합니다.

## 명령

```powershell
python -m tools.valis_rebuild build --d88 import
python -m tools.valis_rebuild verify --d88 output
```

| 명령 | 입력과 출력 |
|---|---|
| `build` | `--d88`로 지정한 원본 파일 또는 폴더에서 디스크 A를 찾습니다. `--out`의 기본 위치는 `output/`입니다. |
| `verify` | 폴더를 지정하면 D88 한 개와 같은 이름의 IPS를 검사합니다. D88 파일을 지정하면 IPS가 있을 때 함께 검사합니다. 원본 경로는 `--original-d88`로 지정합니다. |
| `compare` | `--built`와 `--reference`로 지정한 D88을 바이트 단위로 비교합니다. `--fail-on-diff`를 붙이면 차이가 있을 때 실패 코드로 종료합니다. |
| `export-original` | `--d88 import`로 원본 구조를 조사합니다. `--out`의 기본 위치는 `build/export-original/`입니다. |

`verify`와 `compare`는 `--report`로 JSON 파일을 저장할 수 있습니다. [결과 해석](../docs/README.md#검증-결과-읽기)에서 정식 배포본과 편집본의 확인 항목을 구분합니다.

## 모듈별 역할

| 모듈 | 역할 |
|---|---|
| [assembly.py](valis_rebuild/assembly.py) | 대사와 Z80 코드 조립, 명령 인수와 화면 경계 검사 |
| [ramfont.py](valis_rebuild/ramfont.py) | 글꼴, 장면별 색인, 엔진과 스크립트 배치 |
| [cli.py](valis_rebuild/cli.py), [pipeline.py](valis_rebuild/pipeline.py) | 원본 해시 검사, 빌드와 검증 |
| [kanji.py](valis_rebuild/kanji.py) | 한글 글리프 TXT를 32바이트로 변환 |
| [logo.py](valis_rebuild/logo.py) | 로고 PNG 인코딩 |
| [codec.py](valis_rebuild/codec.py), [d88.py](valis_rebuild/d88.py) | 데이터 변환과 디스크 구조 처리 |
| [ips.py](valis_rebuild/ips.py), [outputs.py](valis_rebuild/outputs.py) | IPS 생성·재적용과 결과 저장 |
