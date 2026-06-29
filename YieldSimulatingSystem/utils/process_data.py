# -*- coding: utf-8 -*-

# ==============================================================================
# [A막] Oxide(산화막) 전구체별 실제 양산 공정 윈도우 및 가중치 데이터 (SK하이닉스/표준 가이드 기준)
# ==============================================================================
OXIDE_PRECURSOR_PROFILES = {
    "SiH4_N2O": {
        "name": "SiH₄ + N₂O (PECVD 표준 산화막)",
        "target_temp": 400,        
        "target_press": 2.5,       
        "target_rf": 300,          
        "recommended_inert": "N2", 
        "inert_guidance": (
            "Silane(SiH₄) 가스는 공기 접촉 시 자연 발화하는 고위험 기체입니다. "
            "기상 반응으로 인한 불량 파티클 생성을 억제하고 박막 균일도를 제어하기 위해 "
            "대량의 고순도 N₂를 희석 및 캐리어 기체로 필수 매칭해야 합니다."
        ),
        "weights": {"temp": 0.4, "press": 0.4, "rf": 0.2}
    },
    "TEOS_O2": {
        "name": "TEOS + O₂ (PECVD 고균일 산화막)",
        "target_temp": 390,        
        "target_press": 3.0,       
        "target_rf": 450,          
        "recommended_inert": "He", 
        "inert_guidance": (
            "액체 상태인 TEOS 소스를 가열 기화하여 공급하는 공정입니다. "
            "열전도도가 매우 뛰어난 He(헬륨)을 캐리어 가스로 매칭해야만 플라즈마 임피던스가 안정화되고, "
            "챔버 내 국소 두께 편차(Uniformity)를 잡을 수 있습니다."
        ),
        "weights": {"temp": 0.3, "press": 0.3, "rf": 0.4}
    },
    "SiH4_O2_LTO": {
        "name": "SiH₄ + O₂ (APCVD 저온 산화막 / LTO)",
        "target_temp": 420,        # 400~450°C 저온 공정 표준
        "target_press": 760.0,     # 상압 (Atmospheric Pressure) 환경
        "target_rf": 0,            # 열 에너지만 이용하므로 플라즈마 불필요 (RF=0)
        "recommended_inert": "N2", 
        "inert_guidance": (
            "질의하신 SiH4 + O2 조합은 플라즈마 없이 상압(760 Torr)에서 반응하는 APCVD(LTO) 공정입니다. "
            "산소와 실란이 만나 매우 격렬하게 반응하므로, 조기 기상 반응을 억제하고 파티클 폭발을 막기 위해 "
            "노즐 전단까지 고유량의 N₂ 가스로 완벽히 격리 유송해야 하는 리스크가 있습니다."
        ),
        "weights": {"temp": 0.5, "press": 0.5, "rf": 0.0}
    },
    "TEOS_Thermal": {
        "name": "TEOS 단독 (LPCVD 고온 열분해막)",
        "target_temp": 710,        
        "target_press": 0.5,       
        "target_rf": 0,            
        "recommended_inert": "N2", 
        "inert_guidance": (
            "플라즈마 지원 없이 오직 순수 열 에너지로만 TEOS 분자를 파쇄합니다. "
            "라인 잔류 소스 배출 및 챔버 진공 퍼지 능력이 탁월한 고순도 N₂가 캐리어로 적합합니다."
        ),
        "weights": {"temp": 0.6, "press": 0.4, "rf": 0.0}
    },
    "TEOS_O3": {
        "name": "TEOS + O₃ (SACVD 준상압 갭필막)",
        "target_temp": 450,        
        "target_press": 200.0,     
        "target_rf": 0,            
        "recommended_inert": "He", 
        "inert_guidance": (
            "준상압 환경에서 강력한 산화제인 오존(O₃)을 믹싱하여 증착 유동성을 극대화하는 공정입니다. "
            "고압 상태이므로 기상 입자 간 뭉침을 막고 안정적 소스 이송을 위해 He(헬륨) 배합 지침이 권장됩니다."
        ),
        "weights": {"temp": 0.5, "press": 0.5, "rf": 0.0}
    }
}


# ==============================================================================
# [B막] Nitride(질화막) 전구체별 실제 양산 공정 윈도우 및 가중치 데이터 (신설)
# ==============================================================================
NITRIDE_PRECURSOR_PROFILES = {
    "SiH4_NH3": {
        "name": "SiH₄ + NH₃ (PECVD 패시베이션 질화막)",
        "target_temp": 400,
        "target_press": 2.0,
        "target_rf": 400,
        "recommended_inert": "N2",
        "inert_guidance": "소자 보호용 절연막으로 사용되며, 수소(H) 함량이 높아 특성 제어를 위해 N2 버퍼 가스 유량 조절이 생명입니다.",
        "weights": {"temp": 0.3, "press": 0.3, "rf": 0.4}
    },
    "DCS_NH3": {
        "name": "DCS(SiH₂Cl₂) + NH₃ (LPCVD 고온 질화막)",
        "target_temp": 780,
        "target_press": 0.3,
        "target_rf": 0,
        "recommended_inert": "N2",
        "inert_guidance": "STI 템플릿 등에 쓰이는 고순도 질화막 레시피입니다. NH4Cl 염화암모늄 파우더가 배기 라인을 막는 리스크가 커서 N2 퍼지가 필수입니다.",
        "weights": {"temp": 0.7, "press": 0.3, "rf": 0.0}
    }
}


# ==============================================================================
# [백과사전] 3번째 탭에 렌더링할 신입사원 교육용 마스터 데이터 (산화막 확장 및 질화막 추가)
# ==============================================================================
ENCYCLOPEDIA_DATA = [
    # --- OXIDE (산화막 계열) ---
    {
        "type": "산화막 (Oxide)",
        "precursor": "SiH₄ (Silane)",
        "reactant": "N₂O (Nitrous Oxide)",
        "inert": "N₂ (Nitrogen)",
        "mechanism": "PECVD (350~400ºC) / 플라즈마 기상 반응",
        "knowhow": "ILD, IMD 등 표준 층간 절연막에 사용. Silane은 공기 노출 시 즉각 폭발하므로 배관 퍼지용 고유량 N₂가 필수적임. 패턴이 미세해지면 갭필에 한계가 있음."
    },
    {
        "type": "산화막 (Oxide)",
        "precursor": "TEOS (Liquid)",
        "reactant": "O₂ (Oxygen)",
        "inert": "He (Helium)",
        "mechanism": "PECVD (350~400ºC) / 표면 흡착 반응 중심",
        "knowhow": "표면 이동도가 좋아 패턴 내부를 잘 메움. 단, 분자량이 커서 기화기 마모 리스크가 존재하므로 열전도도와 플라즈마 안정성이 우수한 He를 밀어주는 것이 양산 정석임."
    },
    {
        "type": "산화막 (Oxide)",
        "precursor": "SiH₄ (Silane)",
        "reactant": "O₂ (Oxygen)",
        "inert": "N₂ (Nitrogen)",
        "mechanism": "APCVD (400~450ºC) / 상압 저온 LTO 공정",
        "knowhow": "질의하신 가스 조합. 플라즈마 없이 오직 상압 가열로만 증착. 알루미늄 배선 형성 후 열적 대미지를 최소화해야 하는 층간 절연막에 쓰이나, 기상 반응(화학적 폭발) 제어가 극도로 까다로움."
    },
    {
        "type": "산화막 (Oxide)",
        "precursor": "TEOS (Liquid)",
        "reactant": "O₃ (Ozone)",
        "inert": "He (Helium)",
        "mechanism": "SACVD (400 snuff~500ºC) / 준상압 오존 반응",
        "knowhow": "오존의 유동적 화학 거동을 활용해 최고의 미세 패턴 Gap-fill 능력 발휘. 단, 하부 막질의 표면 상태에 따라 증착 속도가 바뀌는 표면 민감성 리스크가 큼."
    },
    # --- NITRIDE (질화막 계열 신설) ---
    {
        "type": "질화막 (Nitride)",
        "precursor": "SiH₄ (Silane)",
        "reactant": "NH₃ (Ammonia) + N₂",
        "inert": "N₂ (Nitrogen)",
        "mechanism": "PECVD (300~400ºC) / 저온 플라즈마",
        "knowhow": "반도체 칩 맨 윗부분을 수분과 충격으로부터 보호하는 보호막(Passivation) 공정의 정석.膜 내부에 수소(H) 함량이 높아 소자의 전기적 특성에 영향을 주므로 RF 파워 제어가 핵심임."
    },
    {
        "type": "질화막 (Nitride)",
        "precursor": "SiH₂Cl₂ (DCS)",
        "reactant": "NH₃ (Ammonia)",
        "inert": "N₂ (Nitrogen)",
        "mechanism": "LPCVD (750~800ºC) / 고온 고진공 열분해",
        "knowhow": "DRAM 하부 커패시터 지지대(Supporter)나 소자 격리막(STI) 라이너로 사용. 고온 공정이라 막질이 매우 치밀하고 단단함. 단, 반응 부산물로 소금 같은 흰색 가루(NH4Cl 하얀 파우더)가 배기 펌프 라인에 쌓여 설비 PM 주기를 단축시키는 고질적 리스크가 있음."
    },
    {
        "type": "질화막 (Nitride)",
        "precursor": "Si₂Cl₆ (HCDS)",
        "reactant": "NH₃ (Ammonia)",
        "inert": "N₂ (Nitrogen)",
        "mechanism": "LPCVD (550~600ºC) / 중저온 열분해",
        "knowhow": "DCS보다 결합이 약해 저온에서도 반응이 매우 잘 일어남. 하부 패턴 변형을 막으면서도 고품질 질화막이 필요할 때 쓰는 최신 메모리 공정의 약방의 감초 레시피. ALD 공정으로도 자주 전용됨."
    }
]