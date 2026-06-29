# ml/optimizer.py
import numpy as np
from ml.predictor import YieldPredictor

def optimize_recipe(film_type: str, target_yield: float, current_params: dict) -> dict:
    """
    목표 수율에 도달하기 위한 최적의 공정 파라미터 역산 알고리즘
    """
    best_params = current_params.copy()
    best_yield = 0.0
    closest_diff = float('inf')
    
    # 50번의 무작위 변형 탐색 (현재 공정 조건의 ±15% 마진 내에서 검색)
    np.random.seed(42)
    for _ in range(50):
        sim_params = {
            "Temperature (°C)": current_params["Temperature (°C)"] * np.random.uniform(0.85, 1.15),
            "Pressure (mTorr)": current_params["Pressure (mTorr)"] * np.random.uniform(0.85, 1.15),
            "RF Power (W)": current_params["RF Power (W)"] * np.random.uniform(0.85, 1.15),
            "Gap (mm)": current_params["Gap (mm)"] * np.random.uniform(0.90, 1.10)
        }
        
        # 장비 하드웨어 스펙 한계(Clipping) 적용
        sim_params["Temperature (°C)"] = np.clip(sim_params["Temperature (°C)"], 200, 600)
        sim_params["Pressure (mTorr)"] = np.clip(sim_params["Pressure (mTorr)"], 50, 500)
        sim_params["RF Power (W)"] = np.clip(sim_params["RF Power (W)"], 100, 1000)
        sim_params["Gap (mm)"] = np.clip(sim_params["Gap (mm)"], 5, 30)
        
        # 분리해 둔 ML 모델을 로드하여 가상 시뮬레이션 수율 계산
        predictor = YieldPredictor.load(film_type)
        pred_result = predictor.predict(sim_params)
        if pred_result is None:
            sim_yield = 85.0  # 예측 결과가 없으면 기본값인 85.0% 사용
        else:
             sim_yield = pred_result.get("yield", 85.0)
        
        # 목표 수율에 가장 가까운 최적 조건 업데이트
        diff = abs(sim_yield - target_yield)
        if diff < closest_diff:
            closest_diff = diff
            best_yield = sim_yield
            best_params = sim_params
            
    return {
        "optimized_params": best_params,
        "predicted_yield": round(best_yield, 2)
    }