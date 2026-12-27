# 바리스 1 V.103 회귀 테스트

원본 디스크 A를 `import/`에 넣고 프로젝트 루트에서 실행한다.

```console
python -m unittest discover -s tests -v
```

- [ASM과 RAM 글꼴](test_ramfont.py) · 출력 파일명·출력 경로, D88·IPS SHA-256, IPS 재적용, 발화 명령, 오류 번호 위치, 게임오버 페이지 경계
- [빌드 계약](test_build_contract.py) · 로고 6장 편집, 원본 탐색, D88 손상, 출력 복구, 문서 링크
- [D88 구조](test_d88_layout.py) · [섹터 변환](test_low_level.py) · [IPS](test_ips.py)
- [QUASI88 검증](../analysis/ramfont.md)
