# ui/components.py
import dash_bootstrap_components as dbc
from dash import html, dcc

# --------------------------------------------------------------------------
# 📚 [신설] 신입사원 직무 교육용 CVD 화학물질 백과사전 마스터 데이터
# --------------------------------------------------------------------------
ENCYCLOPEDIA_DATA = [
    {
        "type": "산화막 (Oxide)",
        "precursor": "TEOS",
        "reactant": "O3 / O2",
        "inert": "He / Ar",
        "mechanism": "TEOS 열분해 및 오존 흡착 반응을 통해 우수한 단차 피복성(Step Coverage)을 가진 고밀도 Silicon Oxide 형성",
        "knowhow": "💡 챔버 온도가 400℃ 미만일 경우 가스 분해 효율이 급감하여 수율 저하 유발. 두께 균일도(Uniformity) 관리가 핵심 노하우."
    },
    {
        "type": "산화막 (Oxide)",
        "precursor": "SiH4 (Silane)",
        "reactant": "N2O / O2",
        "inert": "N2 / Ar",
        "mechanism": "Silane 가스와 N2O 가스의 플라즈마 반응(PECVD)으로 저온(200~400℃) 영역에서 빠른 박막 증착 속도 구현",
        "knowhow": "💡 Si-H 결합 잔류 시 박막 특성이 약화되므로 RF Power 및 Gas Ratio 제어를 통한 스트레스(Stress) 최적화 필수."
    },
    {
        "type": "질화막 (Nitride)",
        "precursor": "SiH4 (Silane)",
        "reactant": "NH3 / N2",
        "inert": "Ar",
        "mechanism": "플라즈마를 이용해 SiH4와 NH3를 반응시켜 절연성 및 확산 방지 특성이 우수한 Silicon Nitride(SiNx) 박막 증착",
        "knowhow": "💡 소스 유량이 과도할 경우 박막 내 Hydrogen 함량이 증가하여 후속 열공정 시 블리스터(Blister) 불량 유발 가능."
    },
    {
        "type": "질화막 (Nitride)",
        "precursor": "DCS (SiH2Cl2)",
        "reactant": "NH3",
        "inert": "N2",
        "mechanism": "고온 LPCVD 공정에서 DCS와 NH3의 표면 화학 반응을 통해 극도로 치밀한 박막 구조 및 우수한 두께 제어력 확보",
        "knowhow": "💡 Cl(염소) 부산물에 의한 설비 부식 및 Ammonium Chloride 파우더 오염 제어를 위해 주기적인 펌프 라인 베이킹 필요."
    }
]

def create_two_column_input(param_id: str, label: str, default_val: float, min_val: float, max_val: float, step: float = 1.0):
    """[사용자 입력 Input] | [권장값(Disabled)] 형태의 2단 입력 UI 생성 함수"""
    return dbc.Row([
        dbc.Col(
            html.Label(label, className="form-label mb-0", style={"fontSize": "13px", "fontWeight": "500", "color": "#2c3e50"}),
            width=5
        ),
        dbc.Col(
            dbc.Input(
                id=f"input-{param_id}",
                type="number",
                value=default_val,
                min=min_val,
                max=max_val,
                step=step,
                size="sm",
                placeholder="입력",
                className="text-end"
            ),
            width=4,
            style={"paddingRight": "2px"}
        ),
        dbc.Col(
            dbc.Input(
                id=f"target-{param_id}", 
                value=default_val,
                disabled=True,
                size="sm",
                className="text-end bg-light text-muted fw-bold"
            ),
            width=3,
            style={"paddingLeft": "2px"}
        )
    ], className="mb-2", align="center")

def build_param_input_panel(film_type: str) -> html.Div:
    """좌측 공정 파라미터 입력 패널 구성 (전구체/불활성가스 고도화 및 3대 데이터셋 동적 분기)"""
    is_oxide = (film_type == "film_a")
    
    precursor_options = [
        {"label": "SiH₄ + N₂O (PECVD 표준 산화막)", "value": "SiH4_N2O"},
        {"label": "TEOS + O₂ (PECVD 고균일 산화막)", "value": "TEOS_O2"},
        {"label": "SiH₄ + O₂ (APCVD 저온 LTO 공정)", "value": "SiH4_O2_LTO"},
        {"label": "TEOS 단독 (LPCVD 고온 열분해막)", "value": "TEOS_Thermal"},
        {"label": "TEOS + O₃ (SACVD 준상압 갭필막)", "value": "TEOS_O3"}
    ] if is_oxide else [
        {"label": "SiH₄ + NH₃ (PECVD 패시베이션)", "value": "SiH4_NH3"},
        {"label": "DCS(SiH₂Cl₂) + NH₃ (LPCVD 고온)", "value": "DCS_NH3"}
    ]
    default_precursor = "SiH4_N2O" if is_oxide else "SiH4_NH3"

    # 💡 콜백(main_callbacks.py) 구조와 연동하기 위해 ID를 dd-에서 dropdown-으로 통일 완료
    precursor_section = html.Div([
        html.Label("🧪 소스 물질 및 전구체 선택", style={"fontSize": "12px", "fontWeight": "bold", "color": "#34495e"}),
        dcc.Dropdown(
            id=f"dropdown-precursor-{film_type}",
            options=precursor_options,
            value=default_precursor,
            clearable=False,
            className="mb-2",
            style={"fontSize": "12px"}
        )
    ], className="mb-3")

    inert_section = html.Div([
        html.Label("🎈 캐리어 및 희석 불활성 가스 투입", style={"fontSize": "12px", "fontWeight": "bold", "color": "#34495e"}),
        dcc.Dropdown(
            id=f"input-inert-{film_type}",
            options=[
                {"label": "N₂ (Nitrogen)", "value": "N2"},
                {"label": "He (Helium)", "value": "He"},
                {"label": "Ar (Argon)", "value": "Ar"}
            ],
            value="N2",
            clearable=False,
            className="mb-3",
            style={"fontSize": "12px"}
        )
    ], className="mb-3")

    params = [
        {"id": f"temp-{film_type}", "label": "온도 (°C)", "def": 400, "min": 200, "max": 850, "step": 10},
        {"id": f"pres-{film_type}", "label": "압력 (mTorr)", "def": 120, "min": 50, "max": 500, "step": 10},
        {"id": f"rf-{film_type}", "label": "RF 파워 (W)", "def": 500, "min": 0, "max": 1200, "step": 50},
        {"id": f"gap-{film_type}", "label": "간극 (mm)", "def": 12, "min": 5, "max": 30, "step": 0.5},
    ]
    inputs = [create_two_column_input(p["id"], p["label"], p["def"], p["min"], p["max"], p["step"]) for p in params]
    
    header = dbc.Row([
        dbc.Col(width=5),
        dbc.Col(html.Div("엔지니어", style={"fontSize": "11px", "textAlign": "center", "color": "#7f8c8d"}), width=4),
        dbc.Col(html.Div("양산정석", style={"fontSize": "11px", "textAlign": "center", "color": "#7f8c8d"}), width=3),
    ], className="mb-1")
    
    return html.Div([precursor_section, inert_section, html.Hr(className="my-2"), header] + inputs)

def build_center_panel(film_type: str) -> html.Div:
    """중앙: AI 분석 결과 및 Recipe Optimizer 패널"""
    return html.Div([
        html.H6("🤖 AI 공정 진단 및 레시피 최적화", className="border-bottom pb-2 mb-3", style={"color": "#2c3e50"}),
        
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.Div("종합 공정 수율", className="small text-muted mb-1"),
                    html.Div("🔘 대기중", id=f"risk-indicator-{film_type}", className="fs-5 fw-bold text-secondary")
                ], className="p-3 border rounded text-center bg-light")
            ], width=5),
            
            dbc.Col([
                html.Div([
                    html.Div("AI 실시간 종합 진단 의견", className="small text-muted mb-1"),
                    html.Div("공정 조건을 입력하고 예측을 실행하면 오매칭 리스크와 양산 마진 진단 의견이 실시간 출력됩니다.", 
                             id=f"ai-comment-{film_type}", className="small text-start text-muted", style={"minHeight": "42px", "lineHeight":"1.4"})
                ], className="p-3 border rounded bg-light")
            ], width=7),
        ], className="g-2 mb-3"),
        
        html.Hr(),
        
        html.Div([
            html.Label("🎯 목표 수율 기반 AI 레시피 추천", className="fw-bold mb-2", style={"fontSize": "14px", "color": "#34495e"}),
            dbc.InputGroup([
                dbc.InputGroupText("목표 수율 (%)"),
                dbc.Input(id=f"input-target-yield-{film_type}", type="number", value=95.0, min=80.0, max=100.0, step=0.5),
                dbc.Button("추천 조건 탐색", id=f"btn-optimize-{film_type}", color="dark", className="fw-bold")
            ], size="sm", className="mb-3"),
            
            html.Div(id=f"optimizer-result-{film_type}", className="p-3 border border-dashed rounded bg-white text-muted small text-center", style={"minHeight": "100px"})
        ])
    ], className="p-3 bg-white border rounded shadow-sm h-100")

def build_encyclopedia_table() -> html.Div:
    """📚 신입사원 직무 교육용 CVD 화학물질 조합 매트릭스 (디자인 및 비율 최적화 버전)"""
    headers = [
        html.Th("구분", style={"fontSize": "14px", "backgroundColor": "#f8f9fa", "width": "10%", "textAlign": "center"}),
        html.Th("주요 전구체", style={"fontSize": "14px", "backgroundColor": "#f8f9fa", "width": "12%", "textAlign": "center"}),
        html.Th("반응 가스", style={"fontSize": "14px", "backgroundColor": "#f8f9fa", "width": "12%", "textAlign": "center"}),
        html.Th("희석/불활성 가스", style={"fontSize": "14px", "backgroundColor": "#f8f9fa", "width": "12%", "textAlign": "center"}),
        html.Th("증착 메커니즘", style={"fontSize": "14px", "backgroundColor": "#f8f9fa", "width": "24%"}),
        html.Th("💡 공정 가이드 & 운영 노하우", style={"fontSize": "14px", "backgroundColor": "#f8f9fa", "width": "30%"})
    ]
    
    rows = []
    for row in ENCYCLOPEDIA_DATA:
        badge_color = "success" if "산화막" in row["type"] else "warning"
        rows.append(html.Tr([
            html.Td(dbc.Badge(row["type"], color=badge_color, className="px-2 py-1"), 
                    style={"fontSize": "14px", "textAlign": "center", "verticalAlign": "middle"}),
            html.Td(row["precursor"], className="fw-bold text-center", style={"fontSize": "14px", "verticalAlign": "middle"}),
            html.Td(row["reactant"], className="text-primary fw-bold text-center", style={"fontSize": "14px", "verticalAlign": "middle"}),
            html.Td(row["inert"], className="table-info fw-bold text-center text-dark", style={"fontSize": "14px", "verticalAlign": "middle"}),
            html.Td(row["mechanism"], style={"fontSize": "14px", "verticalAlign": "middle", "lineHeight": "1.5"}),
            html.Td(row["knowhow"], style={"fontSize": "14px", "verticalAlign": "middle", "whiteSpace": "normal", "lineHeight": "1.5"})
        ]))
        
    return html.Div([
        html.H5("📚 신입사원 직무 교육용 CVD 화학물질 조합 매트릭스", className="fw-bold mb-3 mt-2", style={"color": "#2c3e50"}),
        dbc.Table([
            html.Thead(html.Tr(headers)),
            html.Tbody(rows)
        ], bordered=True, hover=True, responsive=True, className="align-middle bg-white shadow-sm rounded")
    ], className="p-3")

