# 회귀 테스트

[빌드 환경](../README.md#빌드)을 준비하고 원본 디스크 A를 `import/`에 넣습니다. 저장소 루트에서 실행합니다.

```powershell
python -m unittest discover -s tests -v
```

## 검사 범위

| 테스트 | 확인하는 동작 |
|---|---|
| [한글 출력과 ASM](test_ramfont.py) | 정식 D88·IPS 해시, IPS 재적용, 발화 명령, 오류 번호 위치, 게임오버 페이지 경계 |
| [빌드 입력과 출력](test_build_contract.py) | 원본 탐색, 로고 PNG 6장 편집, 손상된 디스크 처리, 저장 실패 시 복구, 문서 링크 |
| [디스크 구조](test_d88_layout.py) | D88 트랙과 섹터 배치 |
| [데이터 변환](test_low_level.py) | 섹터 데이터 변환 |
| [IPS 처리](test_ips.py) | 패치 생성과 적용 |

## 특정 테스트만 실행

대사나 엔진을 수정했다면 다음 명령으로 관련 테스트를 실행합니다.

```powershell
python -m unittest discover -s tests -p "test_ramfont.py" -v
```

정식 배포본의 해시를 비교하는 검사는 편집한 소스에서 실패할 수 있습니다. 편집본은 [현재 소스와의 일치 여부](../docs/README.md#검증-결과-읽기)를 확인합니다. 게임에서 확인한 동작은 [QUASI88 실행 기록](../analysis/README.md)에 정리했습니다.
