# PC-88 몽환전사 바리스 1 한글 패치 V.103

원본 디스크 A로 한글판 D88과 IPS 패치를 만듭니다. 한글 476자는 디스크 A에 저장하고 장면마다 필요한 글자만 RAM으로 불러옵니다. 디스크 B와 KANJI1 ROM은 원본 그대로 사용합니다.

<p align="center">
  <img src="image/Mugen_Senshi_Valis_Disk_A(K)0000.png" alt="몽환전사 바리스 한글판 타이틀 화면">
</p>

## 빌드

1. Windows에 Python 3.11 이상을 설치합니다. [WLA-DX 10.8](tools/wla_dx_v10.8/)은 저장소에 포함되어 있습니다.
2. 저장소 루트의 `import/`에 원본 디스크 A를 넣습니다.
3. 저장소 루트에서 PowerShell을 열고 실행합니다.

```powershell
python -m tools.valis_rebuild build --d88 import
```

| 생성 파일 | 용도 |
|---|---|
| `output/valis_disk_a_V.103.d88` | 에뮬레이터에서 바로 실행할 한글판 디스크 A |
| `output/valis_disk_a_V.103.ips` | 원본 디스크 A에 적용할 패치 |

## 실행

드라이브 1에 한글판 디스크 A를, 드라이브 2에 원본 디스크 B를 넣습니다. QUASI88에서는 원본 `KANJI1.ROM`을 사용하고 V2 모드, 4 MHz, CPU 동기화 1, FDC 대기로 설정합니다.

## 결과 확인

```powershell
python -m tools.valis_rebuild verify --d88 output
```

현재 소스로 다시 만든 디스크와 출력 D88을 비교하고, IPS를 원본에 적용해 같은 결과가 나오는지 확인합니다. [검증 결과와 오류 해결](docs/README.md)에서 항목별 판정 기준을 확인할 수 있습니다.

## 편집과 개발

| 작업 | 안내 |
|---|---|
| 대사와 화면 편집 | [이벤트·엔딩·게임오버·오류창의 ASM 명령과 용량](source/asm/README.md) |
| 글꼴과 타이틀 편집 | [16×16 한글 글리프](source/README.md#한글-글리프)와 [로고 PNG 6장](source/tables/logo/README.md) |
| 빌드 도구 사용 | [명령별 옵션과 Python 모듈](tools/README.md) |
| 변경 사항 검증 | [자동 테스트 실행 방법](tests/README.md) |
| 게임 동작 확인 | [QUASI88 실행 기록과 메모리 분석](analysis/README.md) |

## 라이선스

자체 제작 코드, 빌드 스크립트와 테스트 코드는 [MIT 라이선스](LICENSE)를 따릅니다. 재배포 시 저작권 고지와 라이선스 문구를 유지하세요.

이 프로젝트는 비공식 한글 패치입니다. 번역과 분석 자료에 포함된 원작의 프로그램, 텍스트, 이미지, 음악, 캐릭터와 상표 등 제3자 저작물의 권리는 각 권리자에게 있습니다. 원본 디스크와 ROM은 직접 준비해야 합니다.
