# PC-88 몽환전사 바리스 1 한글 패치 V.103

원본 디스크 A에서 한글판 D88과 IPS를 만든다. 한글 476자는 디스크 A에 저장하고 장면마다 필요한 글리프를 RAM에 불러온다.

<p align="center">
  <img src="image/Mugen_Senshi_Valis_Disk_A(K)0000.png">

</p>
[소스](source/README.md) · [빌드 도구](tools/README.md) · [테스트](tests/README.md) · [분석 기록](analysis/README.md) · [전체 문서](docs/README.md)

## 빌드

Windows에서 Python 3.11 이상과 [WLA-DX 10.8](tools/wla_dx_v10.8/)의 `wla-z80.exe`, `wlalink.exe`를 사용한다. 원본 디스크 A를 `import/`에 넣고 프로젝트 루트에서 실행한다.

```powershell
python -m tools.valis_rebuild build --d88 import
```

| 산출물 | 사용 방법 |
|---|---|
| `output/valis_disk_a_V.103.d88` | 드라이브 1에 장착 |
| `output/valis_disk_a_V.103.ips` | 원본 디스크 A에 적용 |

## 실행

드라이브 1에 한글판 디스크 A, 드라이브 2에 원본 디스크 B를 장착한다. 에뮬레이터에는 원본 KANJI1.ROM을 사용한다. [실행 설정](analysis/ramfont.md#실행-설정)

## 검증

```powershell
python -m tools.valis_rebuild verify --d88 "output/valis_disk_a_V.103.d88"
python -m unittest discover -s tests -v
```

[기준 해시](source/release-baseline.json) · [실행 검증 기록](analysis/ramfont.md)

## 편집

- [대사·엔딩·게임오버·오류창](source/asm/README.md) · [글리프](source/kanji/) · [로고 PNG](source/tables/logo/README.md)
- [자원표](source/asm/resources.asm) · [RAM 적재 주소](source/asm/layout.asm) · [명령과 제어 코드](source/asm/commands.asm)

## 라이선스

이 저장소의 자체 제작 코드, 빌드 스크립트와 테스트 코드는 [MIT License](LICENSE)로 배포합니다.

MIT License에 따라 사용·수정·재배포가 가능하며, 재배포 시에는 기존 저작권 고지와 라이선스 문구를 유지하면 됩니다.

이 저장소에 포함된 분석 자료, 패치 데이터, 번역 및 기타 프로젝트 자료는 원작을 분석해 제작된 자료를 포함할 수 있습니다. 원작 게임의 프로그램, D88/ROM 내용, 원문 텍스트, 이미지, 음악, 캐릭터, 상표 등 제3자 저작물의 권리는 각 권리자에게 있습니다.

이 저장소는 원본 상용 게임의 D88/ROM 이미지를 배포하지 않으며, 빌드에 필요한 원본 미디어는 사용자가 직접 준비해야 합니다.

## 주의
이 빌드는 비공식 한글 패치 빌드이며, 모든 권리는 각 권리자에게 있습니다.
