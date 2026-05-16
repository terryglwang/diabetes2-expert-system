from typing import Dict, Any, List, Optional
from data_types import Fact, Rule, PatientInfo, InferenceResult, CertaintyFactor
from knowledge_base import get_rules_for_goal, get_all_rules


class InferenceEngine:
    def __init__(self):
        self.facts: Dict[str, Fact] = {}
        self.used_rules: List[str] = []
        self.inference_trace: List[str] = []

    def assert_fact(self, name: str, value: Any, certainty: float = 1.0):
        if name in self.facts:
            existing_cf = self.facts[name].certainty
            new_cf = CertaintyFactor.combine(existing_cf, certainty)
            self.facts[name] = Fact(name, value, new_cf)
        else:
            self.facts[name] = Fact(name, value, certainty)

    def get_fact(self, name: str) -> Optional[Fact]:
        return self.facts.get(name)

    def satisfies_condition(self, condition: Dict[str, Any]) -> bool:
        fact = self.get_fact(condition["name"])
        if fact is None:
            return False

        if fact.value is None:
            return False

        operator = condition["operator"]
        value = condition["value"]
        fact_value = fact.value

        if operator == "==":
            return fact_value == value
        elif operator == ">=":
            return fact_value >= value
        elif operator == "<":
            return fact_value < value
        elif operator == ">":
            return fact_value > value
        elif operator == "<=":
            return fact_value <= value
        elif operator == "!=":
            return fact_value != value
        return False

    def evaluate_antecedent(self, antecedent: List[Dict[str, Any]]) -> float:
        if not antecedent:
            return 1.0

        combined_cf = 1.0
        for condition in antecedent:
            fact = self.get_fact(condition["name"])
            if fact is None:
                return 0.0

            if fact.value is None:
                return 0.0

            if self.satisfies_condition(condition):
                combined_cf = CertaintyFactor.combine(combined_cf, fact.certainty)
            else:
                return 0.0

        return combined_cf

    def backward_chain(self, goal: str, depth: int = 0) -> float:
        if depth > 10:
            return 0.0

        if goal in self.facts:
            return self.facts[goal].certainty

        rules = get_rules_for_goal(goal)
        if not rules:
            return 0.0

        combined_certainty = 0.0
        for rule in rules:
            if rule.rule_id in self.used_rules:
                continue

            self.inference_trace.append(f"考虑规则: {rule.rule_id}")
            all_conditions_met = True
            condition_cfs = []

            for condition in rule.antecedent:
                cond_name = condition["name"]
                if cond_name not in self.facts:
                    self.inference_trace.append(f"  需要确认条件: {cond_name}")
                    sub_goal_cf = self.backward_chain(cond_name, depth + 1)
                    if sub_goal_cf == 0.0:
                        all_conditions_met = False
                        break
                else:
                    condition_cfs.append(self.facts[cond_name].certainty)

            if all_conditions_met:
                antecedent_cf = self.evaluate_antecedent(rule.antecedent)
                if antecedent_cf > 0:
                    rule_cf = antecedent_cf * rule.cf
                    self.inference_trace.append(f"  规则{rule.rule_id}触发，可信度: {rule_cf:.2f}")
                    self.used_rules.append(rule.rule_id)
                    combined_certainty = CertaintyFactor.combine(combined_certainty, rule_cf)

        if combined_certainty > 0:
            self.assert_fact(goal, True, combined_certainty)

        return combined_certainty

    def run_inference(self, patient: PatientInfo) -> InferenceResult:
        self.facts = {}
        self.used_rules = []
        self.inference_trace = []

        self.assert_fact("age", patient.age, 1.0)
        self.assert_fact("gender", patient.gender, 1.0)

        for key, value in patient.symptoms.items():
            self.assert_fact(key, value, 1.0)

        for key, value in patient.lab_results.items():
            if value is not None:
                self.assert_fact(key, value, 1.0)

        for finding in patient.findings:
            self.assert_fact(finding.name, finding.value, finding.certainty)

        type2_cf = self.backward_chain("type2_dm")
        type1_cf = self.backward_chain("type1_dm")
        prediabetes_cf = self.backward_chain("prediabetes")
        dm_confirmed_cf = self.backward_chain("dm_confirmed")
        risk_high_cf = self.backward_chain("complication_risk_high")

        self.backward_chain("diabetic_retinopathy")
        self.backward_chain("diabetic_nephropathy")
        self.backward_chain("diabetic_neuropathy")
        self.backward_chain("diabetic_foot")
        self.backward_chain("cardiovascular_disease_risk")
        self.backward_chain("cerebrovascular_disease_risk")
        self.backward_chain("multiple_complications")

        self.backward_chain("treatment_metformin")
        self.backward_chain("treatment_dual_therapy")
        self.backward_chain("treatment_intensive_insulin")
        self.backward_chain("treatment_insulin_initiation")
        self.backward_chain("treatment_sglt2_or_glp1")
        self.backward_chain("treatment_sglt2_renoprotective")
        self.backward_chain("treatment_neuropathy_specific")
        self.backward_chain("treatment_acei_arb")
        self.backward_chain("treatment_statin")
        self.backward_chain("treatment_basal_insulin")
        self.backward_chain("treatment_multidisciplinary")
        self.backward_chain("treatment_lifestyle_intervention")

        if type2_cf >= 0.7:
            conclusion = "2型糖尿病"
            certainty = type2_cf
        elif type1_cf >= 0.7:
            conclusion = "1型糖尿病"
            certainty = type1_cf
        elif prediabetes_cf >= 0.7:
            conclusion = "糖尿病前期"
            certainty = prediabetes_cf
        elif dm_confirmed_cf >= 0.7:
            conclusion = "糖尿病（类型待确定）"
            certainty = dm_confirmed_cf
        elif self.get_fact("dm_suspected"):
            conclusion = "疑似糖尿病，建议进一步检查"
            certainty = self.get_fact("dm_suspected").certainty
        else:
            conclusion = "未发现糖尿病证据"
            certainty = 0.3

        explanation = "\n".join(self.inference_trace)
        return InferenceResult(conclusion, certainty, self.used_rules, explanation)

    def get_used_rules(self) -> List[str]:
        return self.used_rules

    def get_inference_trace(self) -> List[str]:
        return self.inference_trace