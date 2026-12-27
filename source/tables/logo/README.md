# 타이틀 로고 편집

1. [source/GFX](../../GFX/)에서 아래 표에 해당하는 PNG를 엽니다.
2. 파일명과 해상도를 유지하고 검정과 흰색만 사용합니다. 안티앨리어싱과 투명도를 끄고 흑백 1비트 PNG로 저장합니다.
3. [빌드](../../../README.md#빌드) 후 타이틀에서 로고가 움직이는 과정과 최종 위치를 확인합니다.

| 화면 | 이미지 | 해상도 | RAM 시작 | 압축 한도 | 인코더 |
|---|---|---|---|---:|---|
| VALIS | [빨간 본체](../../GFX/VALIS_5D_red_body_640x119_EDIT_1x.png), [그림자 마스크](../../GFX/VALIS_5E_black_shadow_mask_640x119_EDIT_1x.png) | 640×119 | 2800h | 6,503바이트 | 061F |
| 몽환 이동 | [이동용 열 데이터](../../GFX/MUGEN_MOVEMENT_05CE_columns_520x24_EDIT_1x.png) | 520×24 | 4167h | 670바이트 | 05CE |
| 몽환 정지 | [5C](../../GFX/MUGEN_FINAL_5C_200x24_EDIT_1x.png), [5D](../../GFX/MUGEN_FINAL_5D_200x24_EDIT_1x.png), [5E](../../GFX/MUGEN_FINAL_5E_200x24_EDIT_1x.png) | 200×24 | 4405h | 990바이트 | 061F |

## 인코딩과 검증

빌드할 때마다 PNG 6장을 읽어 세 그룹을 모두 인코딩합니다. 각 그룹을 다시 풀어 픽셀과 저장 길이를 확인한 뒤 디스크 A에 기록합니다. 압축 한도를 넘으면 해당 그룹의 픽셀 패턴을 단순화합니다.

[영역 설정표](source-map.csv)는 PNG 경로, 그룹, 평면, RAM 주소, 길이, 해상도, 인코더와 기준 픽셀 해시를 담습니다. [디스크 위치표](ram-to-raw-map.csv)는 RAM 주소와 디스크의 기록 위치를 연결합니다.

## 분석 자료

[VALIS](valis-call-map.csv), [몽환 이동](mugen-movement-call-map.csv), [몽환 정지](mugen-fixed-call-map.csv) 호출표에서 그룹별 처리 순서를 확인할 수 있습니다. [검수 기록](report.json)에 설정표와 이미지 대조 결과를 정리했습니다.
