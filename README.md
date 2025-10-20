# streamlit-50-startups

간단한 Streamlit 웹앱으로, 50 Startups 데이터셋을 사용하여 회사의 수익(Profit)을 탐색(EDA)하고 ML 파이프라인으로 수익을 예측하는 예제 프로젝트입니다.

## 주요 기능
- 데이터 로드 및 기본 통계 보기 (pandas)
- 시각화: 히스토그램, 산점도, 히트맵, 박스플롯 (matplotlib, seaborn)
- 간단한 입력 폼을 통한 수익 예측(학습된 파이프라인 로드, joblib)

## 파일 구조

```
.
├─ app.py             # Streamlit 엔트리포인트
├─ app_home.py        # 앱 소개 및 기본 데이터 요약
├─ app_eda.py         # EDA(탐색적 데이터 분석) 페이지
├─ app_ml.py          # ML 예측 페이지 (saved pipeline 사용)
├─ data/
│   └─ 50_Startups.csv
├─ model/
│   └─ pipe.pkl       # 저장된 학습 파이프라인 (예: scikit-learn)
├─ requirements.txt
└─ README.md
```

## 요구사항
- Python 3.8+ 권장
- 주요 패키지: streamlit, pandas, matplotlib, seaborn, joblib, scikit-learn, numpy

예시 `requirements.txt`(간단):

```
streamlit
pandas
matplotlib
seaborn
joblib
scikit-learn
numpy
```

## 설치 및 실행 (로컬, Windows cmd 기준)

1. 가상환경 생성 및 활성화 (선택)

```cmd
python -m venv .venv
.\.venv\Scripts\activate
```

2. 의존성 설치

```cmd
pip install -r requirements.txt
```

3. 앱 실행

```cmd
streamlit run app.py
```

브라우저가 자동으로 열리며, 사이드바에서 `Home`, `EDA`, `ML` 메뉴를 선택할 수 있습니다.

## 데이터
- `data/50_Startups.csv` 파일을 사용합니다. 예시 데이터에는 R&D 비용, Administration, Marketing Spend, State, Profit 등의 칼럼이 포함되어 있습니다.

## 모델
- `model/pipe.pkl`에 저장된 파이프라인(예: 전처리 + 회귀 모델)을 불러와서 예측을 수행합니다.
- 파이프라인을 처음부터 재생성하거나 재학습하려면 별도 스크립트가 필요합니다(현재 저장된 `pipe.pkl`을 사용하도록 설계됨).

## 개발/기여
- 간단한 기능 추가나 버그 수정은 Pull Request를 통해 환영합니다.
- `app_ml.py`의 입력값 범위 및 `model/pipe.pkl`의 호환성을 확인하세요.

## 라이선스
- 이 저장소의 내용은 특별한 표기가 없는 한 MIT 또는 개인 프로젝트 규약에 따릅니다. 필요하면 LICENSE 파일을 추가하세요.

---

프로젝트에 대해 더 수정하거나, `requirements.txt`를 자동으로 채워 넣어 드리거나, `model/pipe.pkl`을 분석해 정확한 의존성을 추출해 드릴까요?
