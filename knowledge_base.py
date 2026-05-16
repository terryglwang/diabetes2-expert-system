from data_types import Rule

rules = [
    Rule(
        rule_id="R001",
        antecedent=[
            {"name": "polydipsia", "operator": "==", "value": True},
            {"name": "polyuria", "operator": "==", "value": True},
            {"name": "polyphagia", "operator": "==", "value": True},
            {"name": "weight_loss", "operator": "==", "value": True}
        ],
        consequent={"name": "dm_suspected", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R002",
        antecedent=[
            {"name": "fasting_glucose", "operator": ">=", "value": 7.0},
            {"name": "random_glucose", "operator": ">=", "value": 11.1}
        ],
        consequent={"name": "dm_confirmed", "value": True},
        cf=0.95
    ),
    Rule(
        rule_id="R003",
        antecedent=[
            {"name": "fasting_glucose", "operator": ">=", "value": 7.0}
        ],
        consequent={"name": "dm_suspected", "value": True},
        cf=0.80
    ),
    Rule(
        rule_id="R004",
        antecedent=[
            {"name": "random_glucose", "operator": ">=", "value": 11.1},
            {"name": "symptoms_present", "operator": "==", "value": True}
        ],
        consequent={"name": "dm_confirmed", "value": True},
        cf=0.92
    ),
    Rule(
        rule_id="R005",
        antecedent=[
            {"name": "hba1c", "operator": ">=", "value": 6.5}
        ],
        consequent={"name": "dm_confirmed", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R006",
        antecedent=[
            {"name": "ogtt_2h", "operator": ">=", "value": 11.1}
        ],
        consequent={"name": "dm_confirmed", "value": True},
        cf=0.93
    ),
    Rule(
        rule_id="R007",
        antecedent=[
            {"name": "age", "operator": ">=", "value": 40},
            {"name": "bmi", "operator": ">=", "value": 28},
            {"name": "family_history", "operator": "==", "value": True}
        ],
        consequent={"name": "dm_risk_high", "value": True},
        cf=0.75
    ),
    Rule(
        rule_id="R008",
        antecedent=[
            {"name": "age", "operator": "<", "value": 30},
            {"name": "bmi", "operator": "<", "value": 25},
            {"name": "family_history", "operator": "==", "value": False}
        ],
        consequent={"name": "dm_risk_low", "value": True},
        cf=0.70
    ),
    Rule(
        rule_id="R009",
        antecedent=[
            {"name": "dm_confirmed", "operator": "==", "value": True},
            {"name": "age", "operator": ">=", "value": 30},
            {"name": "obesity", "operator": "==", "value": True}
        ],
        consequent={"name": "type2_dm", "value": True},
        cf=0.95
    ),
    Rule(
        rule_id="R010",
        antecedent=[
            {"name": "dm_confirmed", "operator": "==", "value": True},
            {"name": "age", "operator": "<", "value": 30},
            {"name": "autoantibodies", "operator": "==", "value": True}
        ],
        consequent={"name": "type1_dm", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R011",
        antecedent=[
            {"name": "dm_confirmed", "operator": "==", "value": True},
            {"name": "insulin_resistance", "operator": "==", "value": True}
        ],
        consequent={"name": "type2_dm", "value": True},
        cf=0.88
    ),
    Rule(
        rule_id="R012",
        antecedent=[
            {"name": "dm_confirmed", "operator": "==", "value": True},
            {"name": "c_peptide_low", "operator": "==", "value": True}
        ],
        consequent={"name": "type1_dm", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R013",
        antecedent=[
            {"name": "fasting_glucose", "operator": ">=", "value": 6.1},
            {"name": "fasting_glucose", "operator": "<", "value": 7.0}
        ],
        consequent={"name": "prediabetes", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R014",
        antecedent=[
            {"name": "ogtt_2h", "operator": ">=", "value": 7.8},
            {"name": "ogtt_2h", "operator": "<", "value": 11.1}
        ],
        consequent={"name": "prediabetes", "value": True},
        cf=0.82
    ),
    Rule(
        rule_id="R015",
        antecedent=[
            {"name": "hba1c", "operator": ">=", "value": 5.7},
            {"name": "hba1c", "operator": "<", "value": 6.5}
        ],
        consequent={"name": "prediabetes", "value": True},
        cf=0.80
    ),
    Rule(
        rule_id="R016",
        antecedent=[
            {"name": "dm_confirmed", "operator": "==", "value": True},
            {"name": "hypertension", "operator": "==", "value": True},
            {"name": "dyslipidemia", "operator": "==", "value": True}
        ],
        consequent={"name": "metabolic_syndrome", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R017",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "duration", "operator": ">=", "value": 10}
        ],
        consequent={"name": "complication_risk_high", "value": True},
        cf=0.75
    ),
    Rule(
        rule_id="R018",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "poor_glycemic_control", "operator": "==", "value": True}
        ],
        consequent={"name": "complication_risk_high", "value": True},
        cf=0.80
    ),
    Rule(
        rule_id="R019",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "duration", "operator": ">=", "value": 5},
            {"name": "blurred_vision", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_retinopathy", "value": True},
        cf=0.75
    ),
    Rule(
        rule_id="R020",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "fundus_examination", "operator": "==", "value": "positive"}
        ],
        consequent={"name": "diabetic_retinopathy", "value": True},
        cf=0.95
    ),
    Rule(
        rule_id="R021",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "poor_glycemic_control", "operator": "==", "value": True},
            {"name": "hypertension", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_retinopathy_risk", "value": True},
        cf=0.80
    ),
    Rule(
        rule_id="R022",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "duration", "operator": ">=", "value": 5},
            {"name": "proteinuria", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_nephropathy", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R023",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "egfr", "operator": "<", "value": 60}
        ],
        consequent={"name": "diabetic_nephropathy", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R024",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "albumin_creatinine_ratio", "operator": ">=", "value": 30}
        ],
        consequent={"name": "diabetic_nephropathy_early", "value": True},
        cf=0.88
    ),
    Rule(
        rule_id="R025",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "duration", "operator": ">=", "value": 5},
            {"name": "tingling", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_neuropathy", "value": True},
        cf=0.80
    ),
    Rule(
        rule_id="R026",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "numbness", "operator": "==", "value": True},
            {"name": "decreased_vibration_sense", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_neuropathy", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R027",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "poor_glycemic_control", "operator": "==", "value": True},
            {"name": "autonomic_symptoms", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_autonomic_neuropathy", "value": True},
        cf=0.82
    ),
    Rule(
        rule_id="R028",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "duration", "operator": ">=", "value": 10},
            {"name": "foot_ulcer", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_foot", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R029",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "peripheral_artery_disease", "operator": "==", "value": True},
            {"name": "foot_deformity", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_foot_risk", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R030",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "poor_glycemic_control", "operator": "==", "value": True},
            {"name": "smoking", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_foot_risk", "value": True},
        cf=0.78
    ),
    Rule(
        rule_id="R031",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "hypertension", "operator": "==", "value": True},
            {"name": "dyslipidemia", "operator": "==", "value": True},
            {"name": "obesity", "operator": "==", "value": True}
        ],
        consequent={"name": "cardiovascular_disease_risk", "value": True},
        cf=0.88
    ),
    Rule(
        rule_id="R032",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "chest_pain", "operator": "==", "value": True},
            {"name": "ecg_abnormal", "operator": "==", "value": True}
        ],
        consequent={"name": "diabetic_cardiomyopathy", "value": True},
        cf=0.82
    ),
    Rule(
        rule_id="R033",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "age", "operator": ">=", "value": 55},
            {"name": "duration", "operator": ">=", "value": 10}
        ],
        consequent={"name": "cardiovascular_disease_risk", "value": True},
        cf=0.80
    ),
    Rule(
        rule_id="R034",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "hypertension", "operator": "==", "value": True},
            {"name": "history_stroke", "operator": "==", "value": True}
        ],
        consequent={"name": "cerebrovascular_disease_risk", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R035",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "sudden_numbness", "operator": "==", "value": True},
            {"name": "speech_difficulty", "operator": "==", "value": True}
        ],
        consequent={"name": "cerebrovascular_disease_suspected", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R036",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "duration", "operator": ">=", "value": 10},
            {"name": "poor_glycemic_control", "operator": "==", "value": True}
        ],
        consequent={"name": "multiple_complications", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R037",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "newly_diagnosed", "operator": "==", "value": True},
            {"name": "hba1c", "operator": "<", "value": 7.5}
        ],
        consequent={"name": "treatment_metformin", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R038",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "obesity", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_metformin", "value": True},
        cf=0.92
    ),
    Rule(
        rule_id="R039",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "metformin_contraindicated", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_alternative_firstline", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R040",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "hba1c", "operator": ">=", "value": 7.5},
            {"name": "hba1c", "operator": "<", "value": 9.0}
        ],
        consequent={"name": "treatment_dual_therapy", "value": True},
        cf=0.88
    ),
    Rule(
        rule_id="R041",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "hba1c", "operator": ">=", "value": 9.0}
        ],
        consequent={"name": "treatment_intensive_insulin", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R042",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "hba1c", "operator": ">=", "value": 9.0},
            {"name": "symptoms_present", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_insulin_initiation", "value": True},
        cf=0.95
    ),
    Rule(
        rule_id="R043",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "cardiovascular_disease_risk", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_sglt2_or_glp1", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R044",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "diabetic_nephropathy", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_sglt2_renoprotective", "value": True},
        cf=0.92
    ),
    Rule(
        rule_id="R045",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "diabetic_nephropathy_early", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_sglt2_renoprotective", "value": True},
        cf=0.88
    ),
    Rule(
        rule_id="R046",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "diabetic_neuropathy", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_neuropathy_specific", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R047",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "hypertension", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_acei_arb", "value": True},
        cf=0.88
    ),
    Rule(
        rule_id="R048",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "dyslipidemia", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_statin", "value": True},
        cf=0.90
    ),
    Rule(
        rule_id="R049",
        antecedent=[
            {"name": "type1_dm", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_insulin_dependent", "value": True},
        cf=0.98
    ),
    Rule(
        rule_id="R050",
        antecedent=[
            {"name": "type2_dm", "operator": "==", "value": True},
            {"name": "poor_glycemic_control", "operator": "==", "value": True},
            {"name": "duration", "operator": ">=", "value": 5}
        ],
        consequent={"name": "treatment_basal_insulin", "value": True},
        cf=0.85
    ),
    Rule(
        rule_id="R051",
        antecedent=[
            {"name": "diabetic_foot", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_multidisciplinary", "value": True},
        cf=0.92
    ),
    Rule(
        rule_id="R052",
        antecedent=[
            {"name": "prediabetes", "operator": "==", "value": True},
            {"name": "obesity", "operator": "==", "value": True}
        ],
        consequent={"name": "treatment_lifestyle_intervention", "value": True},
        cf=0.88
    )
]


def get_rule_by_id(rule_id: str) -> Rule:
    for rule in rules:
        if rule.rule_id == rule_id:
            return rule
    return None


def get_rules_for_goal(goal: str) -> list:
    return [rule for rule in rules if rule.consequent["name"] == goal]


def get_all_rules() -> list:
    return rules.copy()