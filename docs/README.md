# 빌드 결과 확인과 오류 해결

[빌드](../README.md#빌드)가 끝나면 저장소 루트에서 다음 명령을 실행합니다.

```powershell
python -m tools.valis_rebuild verify --d88 output
```

## 검증 결과 읽기

아래 표의 첫 두 항목은 `verify`, 마지막 두 항목은 `build`가 출력하는 JSON에 있습니다.

| 확인할 내용 | 보고서 항목 | `true`의 의미 |
|---|---|---|
| 소스 반영 | `matches_current_source` | 현재 소스로 다시 빌드한 결과와 D88이 같습니다. |
| 패치 적용 | `ips.reapplied_matches_output` | 원본 A에 IPS를 적용한 결과와 D88이 같습니다. |
| 정식 D88 재현 | `exact_release_match` | D88의 SHA-256이 V.103과 같습니다. |
| 정식 IPS 재현 | `ips_release_match` | IPS의 SHA-256이 V.103과 같습니다. |

**정식 V.103을 재현할 때**는 네 항목을 모두 확인합니다. 원본과 산출물의 SHA-256은 [배포 기준표](../source/release-baseline.json)에 있습니다.

**대사나 그림을 편집한 뒤**에는 앞의 두 항목을 확인합니다. 편집 내용이 반영되면 정식 배포본과 해시가 달라질 수 있습니다.

## 문제가 생겼을 때

| 증상 | 확인할 내용 |
|---|---|
| 기준 디스크 A를 찾지 못함 | `import/` 바로 아래에 원본 A가 있는지 확인합니다. 크기는 414,992바이트이며 해시는 기준표의 `input.d88_sha256`과 같아야 합니다. |
| 어셈블러나 링커를 찾지 못함 | [WLA-DX 폴더](../tools/wla_dx_v10.8/)의 `wla-z80.exe`, `wlalink.exe`, `vcruntime140.dll`을 확인합니다. |
| 대사 편집 후 조립 실패 | [장면별 용량](../source/asm/README.md#장면별-용량)에서 스크립트 바이트와 서로 다른 한글 수를 각각 확인합니다. |
| 로고 인코딩 실패 | [PNG 규격](../source/tables/logo/README.md)과 압축 영역 한도를 확인합니다. |
| 출력 폴더 검증 실패 | `output/`에 검증할 D88 한 개와 같은 이름의 IPS를 남기고 두 파일을 같은 소스로 다시 생성합니다. |
| 전투 진입 시 ERROR 07 | 드라이브 2에 원본 B를 넣고 Return을 누릅니다. [재시도 시험](../analysis/error07.md)에서 복귀 경로를 확인할 수 있습니다. |

## 원본 해시 확인

```powershell
Get-ChildItem -File import | Get-FileHash -Algorithm SHA256
```

실행 환경을 점검할 때는 [디스크 B와 KANJI1의 원본 해시](../analysis/event-ram.md#근거와-재현)도 확인합니다.
