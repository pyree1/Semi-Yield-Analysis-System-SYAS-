import sys
from ml.predictor import YieldPredictor

# Python을 속여서 __main__ 모듈에 YieldPredictor를 강제로 등록합니다.
sys.modules['__main__'].YieldPredictor = YieldPredictor

import dash
import dash_bootstrap_components as dbc
from ui.layout import create_app_layout

app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.FLATLY,
        "https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.5/font/bootstrap-icons.css",
        "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700&display=swap"
    ],
    suppress_callback_exceptions=True,
    title="반도체 수율 예측 시스템"
)
app = dash.Dash(...)

# 🔗 이 줄을 반드시 추가해주세요!
server = app.server

app.server.secret_key = "semi-yield-secret-2026"

# 1. 대시보드 탭 구성을 위한 설정 상수 정의
FILM_TABS = {
    "film_a": {"label": "막질 A (Oxide)", "color": "#2c3e50"},
    "film_b": {"label": "막질 B (Nitride)", "color": "#e74c3c"}
}

# 2. 레이아웃 조립 (정의한 FILM_TABS 상수를 인자로 전달)
app.layout = create_app_layout(FILM_TABS)

# 3. 콜백 등록 및 구동을 위한 모듈 임포트
from callbacks.chart_callbacks import register_chart_callbacks
from callbacks.main_callbacks import register_main_callbacks

# register_chart_callbacks(app)
register_main_callbacks(app)

if __name__ == "__main__":
    print("\n============================================================")
    print("  ◈ 반도체 증착 수율 예측 Dashboard (Production v2.0)")
    print("  🌐 http://localhost:8050 에서 접속하세요.")
    print("============================================================\n")

    app.run(
        host="0.0.0.0",
        port=8050,
        debug=True
    )

