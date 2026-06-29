# callbacks/chart_callbacks.py
from dash import Input, Output
from utils.charts import make_dynamic_scatter
from ml.predictor import DEMO_DATA

def register_chart_callbacks(app):
    """우측 데이터 탐색 패널의 드롭다운 조작 시 차트 업데이트"""
    
    # 임시 정의된 막질 리스트 (ui/layout.py와 동일하게)
    film_types = ["film_a", "film_b"]

    for ft in film_types:
        @app.callback(
            Output(f"scatter-plot-{ft}", "figure"),
            Input(f"dd-x-axis-{ft}", "value"),
            Input(f"dd-y-axis-{ft}", "value")
        )
        def update_scatter_plot(x_col, y_col):
            # 사용자가 Dropdown에서 선택한 변수를 기반으로 차트를 다시 그림
            return make_dynamic_scatter(DEMO_DATA, x_col, y_col)