# 반도체 증착 수율 예측 Dashboard

## 🚀 빠른 시작

```bash
# 1. Python 3.9 이상 필요
python app.py
```

**`app.py` 실행 시 필요한 모든 라이브러리를 자동으로 확인하고 설치합니다.**

브라우저에서 http://localhost:8050 접속

---

## 📁 프로젝트 구조

```
semiconductor_dashboard/
├── app.py              # 메인 실행 파일 (전체 시스템 통합)
├── requirements.txt    # 패키지 목록 (수동 설치 시)
├── README.md           # 이 파일
├── models/             # 학습된 ML 모델 저장 (자동 생성)
├── data/               # 업로드 데이터 캐시 (자동 생성)
└── semiconductor.db    # SQLite 데이터베이스 (자동 생성)
```

---

## 📊 주요 기능

### 입력 (좌측 패널)
- 슬라이더: Temperature, Pressure, RF Power, Gas Flow, Gap
- 숫자 입력: Target Thickness, Wafer Count
- 드롭다운: Chamber Condition
- Excel 업로드: 기존 장비 / 신규 장비 데이터

### 예측 (중앙 패널)
- Gauge 차트: Predicted Yield (%)
- KPI 카드: Thickness, Uniformity, Def Rate, Confidence
- 기존 vs 신규 장비 비교 바
- 모델 성능 (R², MAE, RMSE)
- Excel / PDF 다운로드

### 분석 (우측 패널)
| 탭 | 내용 |
|---|---|
| Correlation | 파라미터 간 상관관계 히트맵 |
| Feature Imp | 모델 피처 중요도 |
| Scatter | 파라미터 vs Yield 산점도 |
| Dist | Yield 분포 히스토그램 |
| Trend | 시계열 Yield 트렌드 |
| Wafer Map | Die-level 수율 웨이퍼 맵 |
| Pair Plot | 다변수 산점도 행렬 |
| Sim 비교 | 이전 시뮬레이션 비교 |

---

## 🤖 ML 파이프라인

| 단계 | 내용 |
|---|---|
| 전처리 | 결측값(중앙값), 이상치(IQR), StandardScaler |
| 학습 | RandomForest, XGBoost, LightGBM, CatBoost |
| 선택 | R² 기준 자동 최적 모델 선택 |
| 보정 | 신규 장비 잔차 Domain Adaptation |
| 저장 | joblib 직렬화 (.pkl) |

---

## 📤 Excel 데이터 형식

업로드할 Excel 파일은 다음 컬럼을 포함해야 합니다:

```
Equipment | Temperature (°C) | Pressure (mTorr) | RF Power (W) |
Gas Flow SiH4 (sccm) | Gas Flow N2O (sccm) | Gap (mm) |
Target Thickness (Å) | Actual Thickness (Å) | Uniformity (1σ%) |
Def Rate (%) | Yield
```

- Sheet별로 막질(Film A~E) 구분
- `Equipment` 컬럼: "Existing" 또는 "New"
- `Yield` 컬럼: 0~100 수치

---

## ⚙️ 수동 설치

```bash
pip install -r requirements.txt
```

---

## 🔧 운영 배포

```bash
# gunicorn 사용 (프로덕션)
pip install gunicorn
gunicorn app:server -b 0.0.0.0:8050 --workers 2

# Docker (선택)
docker build -t semi-dashboard .
docker run -p 8050:8050 semi-dashboard
```
