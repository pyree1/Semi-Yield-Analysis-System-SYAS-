# ui/layout.py
from dash import html, dcc
import dash_bootstrap_components as dbc
from ui.components import build_param_input_panel, build_center_panel, build_encyclopedia_table

def build_left_panel(film_type: str) -> html.Div:
    """좌측: 조건 입력 및 실행 패널"""
    return html.Div([
        html.H6("⚙️ 공정 조건 입력", className="border-bottom pb-2 mb-3", style={"color": "#2c3e50"}),
        
        # 고도화된 인풋 패널 호출
        build_param_input_panel(film_type),
        
        html.Hr(className="my-3"),
        
        dbc.Button("🚀 수율 예측 실행", id=f"btn-predict-{film_type}", color="primary", size="md", className="w-100 fw-bold mb-2"),
        dbc.Button("💾 레시피 저장", id=f"btn-save-{film_type}", color="outline-secondary", size="sm", className="w-100 mb-2"),
        
        dcc.Download(id=f"download-current-recipe-{film_type}"),
        html.Div(id=f"alert-area-{film_type}", className="mt-2")
    ], className="p-3 bg-white border rounded shadow-sm h-100")

def build_right_panel(film_type: str) -> html.Div:
    """우측: 동적 변수 선택형 시각화 패널"""
    return html.Div([
        html.H6("📊 공정 데이터 탐색", className="border-bottom pb-2 mb-3", style={"color": "#2c3e50"}),
        
        dbc.Row([
            dbc.Col([
                html.Label("X축 변수", style={"fontSize": "12px"}),
                dcc.Dropdown(
                    id=f"dd-x-axis-{film_type}",
                    options=[
                        {"label": "온도 (°C)", "value": "Temperature (°C)"},
                        {"label": "압력 (mTorr)", "value": "Pressure (mTorr)"},
                        {"label": "RF 파워 (W)", "value": "RF Power (W)"}
                    ],
                    value="Temperature (°C)",
                    clearable=False,
                    style={"fontSize": "12px"}
                )
            ], width=6),
            dbc.Col([
                html.Label("Y축 변수", style={"fontSize": "12px"}),
                dcc.Dropdown(
                    id=f"dd-y-axis-{film_type}",
                    options=[
                        {"label": "수율 (%)", "value": "Yield"},
                        {"label": "균일도 (%)", "value": "Uniformity (1σ%)"},
                    ],
                    value="Yield",
                    clearable=False,
                    style={"fontSize": "12px"}
                )
            ], width=6),
        ], className="mb-3"),
        
        dcc.Graph(id=f"scatter-plot-{film_type}", style={"height": "300px"}),
        
    ], className="p-3 bg-white border rounded shadow-sm h-100")

def build_film_tab(film_type: str) -> html.Div:
    """개별 막질 탭 레이아웃 래퍼"""
    return html.Div([
        dbc.Row([
            dbc.Col(build_left_panel(film_type), width=3),
            dbc.Col(build_center_panel(film_type), width=5), 
            dbc.Col(build_right_panel(film_type), width=4),
        ], className="g-3 mt-1")
    ])

def create_app_layout(film_tabs: dict) -> html.Div:
    """전체 앱 레이아웃 반환 (메인 3대 탭 체제 구축 및 하단 Footer 추가)"""
    tabs = [\
        dbc.Tab(build_film_tab(ft), label=info["label"], tab_id=ft, \
                tab_style={"cursor": "pointer"}, active_tab_style={"fontWeight": "bold", "color": info["color"]})\
        for ft, info in film_tabs.items() \
    ]
    
    # 3번째 교육용 백과사전 메인 탭 결합
    tabs.append(
        dbc.Tab(
            build_encyclopedia_table(),
            label="📚 공정 백과사전 (신입 가이드)",
            tab_id="encyclopedia_tab",
            tab_style={"cursor": "pointer"},
            active_tab_style={"fontWeight": "bold", "color": "#2c3e50"}
        )
    )
    
    return html.Div([
        # 메인 탭 컨테이너
        dbc.Container(
            dbc.Tabs(tabs, id="main-tabs", active_tab="film_a", className="mt-3"),
            fluid=True
        ),
        
        # ⚙️ [신설] 시스템 공통 하단 주의 문구 (Footer)
        html.Footer([
            html.Hr(className="mx-4 my-4", style={"borderColor": "#cbd5e1"}),
            html.Div([
                html.P("💡 본 프로그램은 SK 신입사원 연수용 가상 프로젝트 과제 결과물입니다.", className="fw-bold mb-2 text-dark"),
                html.P("• 상기 대시보드에 활용된 데이터 및 예측 결과는 교육 목적으로 생성된 가상의 공정 데이터입니다.", className="mb-1 text-secondary"),
                html.P("• 시뮬레이터 알고리즘은 참고용 지표일 뿐이며, 실제 공정 설비 제어 및 업무의 최종 판단 책임은 사용자에게 있습니다.", className="text-secondary")
            ], className="text-center pb-4", style={"fontSize": "13px", "lineHeight": "1.6", "color": "#64748b"})
        ], className="container-fluid mt-auto")
    ], className="d-flex flex-column min-vh-100 bg-light")

