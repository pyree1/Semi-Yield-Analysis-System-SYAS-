# utils/validators.py

def validate_process_recipe(params: dict) -> dict:
    """
    반도체 증착 공정 조건 유효성 및 인터락(Interlock) 위험성 검사
    """
    warnings = []
    is_critical = False  # 예측을 차단할 수준의 위험 여부
    
    temp = params.get("Temperature (°C)", 350)
    rf_power = params.get("RF Power (W)", 500)
    sih4 = params.get("Gas Flow SiH4 (sccm)", 80)
    n2o = params.get("Gas Flow N2O (sccm)", 200)
    
    # 1. 하드웨어 임계 온도 검사 (Chamber Susceptor 보호)
    if temp > 550:
        warnings.append("❌ [Critical] 온도가 550°C를 초과하여 하부 서셉터(Susceptor) 열화 및 파티클 발생 위험이 매우 높습니다.")
        is_critical = True
    elif temp < 250:
        warnings.append("⚠️ [Warning] 온도가 너무 낮아 증착 반응 속도(Dep. Rate)가 급감할 수 있습니다.")

    # 2. 가스 유량 비율 검사 (파우더 발생 및 박리 Peeling 방지)
    if n2o > 0:
        gas_ratio = sih4 / n2o
        if gas_ratio > 0.5:
            warnings.append("⚠️ [Warning] N2O 대비 SiH4 비율이 과도하게 높습니다. 박막 내 실리콘 리치(Rich)화 및 파우더 발생 위험이 있습니다.")
    
    # 3. RF 파워 매칭 및 아킹(Arcing) 위험 검사
    if rf_power > 850:
        warnings.append("⚠️ [Warning] RF 파워가 850W 이상입니다. 챔버 내 아킹(Arcing) 발생 및 웨이퍼 번(Burn) 위험을 확인하세요.")

    return {
        "is_valid": len(warnings) == 0,
        "is_critical": is_critical,
        "messages": warnings
    }

