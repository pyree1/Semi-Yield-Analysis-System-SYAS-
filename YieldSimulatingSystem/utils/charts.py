# utils/charts.py
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# 현업 보고서용 밝은 테마 레이아웃
WHITE_LAYOUT = dict(
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(color="#2c3e50", family="Noto Sans KR"),
    margin=dict(l=40, r=20, t=40, b=30),
    xaxis=dict(showgrid=True, gridcolor="#ecf0f1", zeroline=False),
    yaxis=dict(showgrid=True, gridcolor="#ecf0f1", zeroline=False),
)

def make_dynamic_scatter(df: pd.DataFrame, x_col: str, y_col: str) -> go.Figure:
    """우측 패널의 동적 드롭다운과 연동될 Scatter Plot"""
    if df.empty or x_col not in df.columns or y_col not in df.columns:
        fig = go.Figure().update_layout(title="데이터가 부족합니다.", **WHITE_LAYOUT)
        return fig

    fig = px.scatter(
        df, x=x_col, y=y_col, 
        color="Equipment",
        color_discrete_map={"Existing": "#2980b9", "New": "#27ae60"},
        opacity=0.7, 
        trendline="ols",
        title=f"{x_col} 대비 {y_col} 분포"
    )
    
    fig.update_traces(marker=dict(size=7, line=dict(width=1, color='DarkSlateGrey')))
    fig.update_layout(**WHITE_LAYOUT)
    fig.update_layout(legend_title_text="장비 구분", legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01))
    
    return fig