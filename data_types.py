from typing import List, Dict, Optional, Any


class Fact:
    def __init__(self, name: str, value: Any, certainty: float = 1.0):
        self.name = name
        self.value = value
        self.certainty = certainty

    def __repr__(self):
        return f"Fact(name='{self.name}', value={self.value}, certainty={self.certainty})"


class Rule:
    def __init__(self, rule_id: str, antecedent: List[Dict[str, Any]], consequent: Dict[str, Any], cf: float):
        self.rule_id = rule_id
        self.antecedent = antecedent
        self.consequent = consequent
        self.cf = cf
        self.used = False

    def __repr__(self):
        return f"Rule(rule_id='{self.rule_id}', cf={self.cf})"


class PatientInfo:
    def __init__(self, name: str, age: int, gender: str):
        self.name = name
        self.age = age
        self.gender = gender
        self.symptoms: Dict[str, Any] = {}
        self.lab_results: Dict[str, Any] = {}
        self.findings: List[Fact] = []

    def __repr__(self):
        return f"PatientInfo(name='{self.name}', age={self.age}, gender='{self.gender}')"


class InferenceResult:
    def __init__(self, conclusion: str, certainty: float, used_rules: List[str], explanation: str):
        self.conclusion = conclusion
        self.certainty = certainty
        self.used_rules = used_rules
        self.explanation = explanation

    def __repr__(self):
        return f"InferenceResult(conclusion='{self.conclusion}', certainty={self.certainty})"


class CertaintyFactor:
    @staticmethod
    def combine(cf1: float, cf2: float) -> float:
        if cf1 >= 0 and cf2 >= 0:
            return cf1 + cf2 * (1 - cf1)
        elif cf1 < 0 and cf2 < 0:
            return cf1 + cf2 * (1 + cf1)
        else:
            return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

    @staticmethod
    def negate(cf: float) -> float:
        return -cf

    @staticmethod
    def is_valid(cf: float) -> bool:
        return -1.0 <= cf <= 1.0