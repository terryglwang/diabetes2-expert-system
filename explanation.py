from typing import List
from knowledge_base import get_rule_by_id, get_all_rules


class ExplanationSystem:
    def __init__(self):
        self.rule_descriptions = {
            "R001": "糖尿病典型症状：多饮、多尿、多食、体重减轻",
            "R002": "空腹血糖≥7.0mmol/L 且随机血糖≥11.1mmol/L",
            "R003": "空腹血糖≥7.0mmol/L",
            "R004": "随机血糖≥11.1mmol/L 且伴有糖尿病症状",
            "R005": "糖化血红蛋白(HbA1c)≥6.5%",
            "R006": "口服葡萄糖耐量试验2小时血糖≥11.1mmol/L",
            "R007": "高危因素：年龄≥40岁、BMI≥28、有家族史",
            "R008": "低危因素：年龄<30岁、BMI<25、无家族史",
            "R009": "确诊糖尿病且年龄≥30岁、肥胖",
            "R010": "确诊糖尿病且年龄<30岁、自身抗体阳性",
            "R011": "确诊糖尿病且存在胰岛素抵抗",
            "R012": "确诊糖尿病且C肽水平低",
            "R013": "空腹血糖受损：6.1≤空腹血糖<7.0mmol/L",
            "R014": "糖耐量减低：7.8≤OGTT2h<11.1mmol/L",
            "R015": "糖化血红蛋白5.7%≤HbA1c<6.5%",
            "R016": "确诊糖尿病且伴有高血压、血脂异常",
            "R017": "2型糖尿病且病程≥10年",
            "R018": "2型糖尿病且血糖控制不佳",
            "R019": "2型糖尿病病程≥5年伴视力模糊（视网膜病变可疑）",
            "R020": "眼底检查阳性（确诊视网膜病变）",
            "R021": "血糖控制差且伴高血压（视网膜病变高危）",
            "R022": "2型糖尿病病程≥5年伴蛋白尿（肾病可疑）",
            "R023": "肾小球滤过率(eGFR)<60（肾功能减退）",
            "R024": "尿白蛋白肌酐比≥30mg/g（早期肾病）",
            "R025": "2型糖尿病病程≥5年伴肢体麻木（神经病变可疑）",
            "R026": "肢体麻木伴震动觉减退",
            "R027": "血糖控制差伴自主神经症状（自主神经病变）",
            "R028": "2型糖尿病病程≥10年伴足部溃疡",
            "R029": "外周动脉疾病伴足部畸形（糖尿病足高危）",
            "R030": "血糖控制差且吸烟（糖尿病足高危）",
            "R031": "高血压+血脂异常+肥胖（心血管疾病高危）",
            "R032": "胸痛伴心电图异常（糖尿病性心肌病）",
            "R033": "年龄≥55岁且病程≥10年（心血管风险）",
            "R034": "高血压伴脑卒中史（脑血管疾病风险）",
            "R035": "突发麻木伴言语困难（脑血管病疑似）",
            "R036": "病程≥10年且血糖控制差（多并发症风险）",
            "R037": "新诊断2型糖尿病且HbA1c<7.5%",
            "R038": "2型糖尿病伴肥胖",
            "R039": "二甲双胍禁忌的2型糖尿病患者",
            "R040": "2型糖尿病且HbA1c 7.5%-9.0%",
            "R041": "2型糖尿病且HbA1c≥9.0%",
            "R042": "2型糖尿病且HbA1c≥9.0%伴明显症状",
            "R043": "2型糖尿病伴心血管疾病风险",
            "R044": "2型糖尿病伴糖尿病肾病",
            "R045": "2型糖尿病伴早期糖尿病肾病",
            "R046": "2型糖尿病伴糖尿病神经病变",
            "R047": "2型糖尿病伴高血压",
            "R048": "2型糖尿病伴血脂异常",
            "R049": "1型糖尿病",
            "R050": "2型糖尿病血糖控制差且病程≥5年",
            "R051": "糖尿病足",
            "R052": "糖尿病前期伴肥胖"
        }

        self.conclusion_descriptions = {
            "type2_dm": "2型糖尿病",
            "type1_dm": "1型糖尿病",
            "prediabetes": "糖尿病前期",
            "dm_confirmed": "糖尿病确诊",
            "dm_suspected": "糖尿病疑似",
            "dm_risk_high": "糖尿病高风险",
            "dm_risk_low": "糖尿病低风险",
            "metabolic_syndrome": "代谢综合征",
            "complication_risk_high": "并发症高风险",
            "diabetic_retinopathy": "糖尿病视网膜病变",
            "diabetic_retinopathy_risk": "糖尿病视网膜病变风险",
            "diabetic_nephropathy": "糖尿病肾病",
            "diabetic_nephropathy_early": "糖尿病肾病早期",
            "diabetic_neuropathy": "糖尿病神经病变",
            "diabetic_autonomic_neuropathy": "糖尿病自主神经病变",
            "diabetic_foot": "糖尿病足",
            "diabetic_foot_risk": "糖尿病足风险",
            "cardiovascular_disease_risk": "心血管疾病风险",
            "diabetic_cardiomyopathy": "糖尿病性心肌病",
            "cerebrovascular_disease_risk": "脑血管疾病风险",
            "cerebrovascular_disease_suspected": "脑血管病疑似",
            "multiple_complications": "多并发症风险",
            "treatment_metformin": "二甲双胍治疗",
            "treatment_alternative_firstline": "替代一线药物治疗",
            "treatment_dual_therapy": "二联药物治疗",
            "treatment_intensive_insulin": "强化胰岛素治疗",
            "treatment_insulin_initiation": "启动胰岛素治疗",
            "treatment_sglt2_or_glp1": "SGLT-2抑制剂或GLP-1受体激动剂",
            "treatment_sglt2_renoprotective": "SGLT-2抑制剂（肾脏保护）",
            "treatment_neuropathy_specific": "神经病变特异性治疗",
            "treatment_acei_arb": "ACEI/ARB类降压药",
            "treatment_statin": "他汀类降脂药",
            "treatment_insulin_dependent": "胰岛素依赖治疗",
            "treatment_basal_insulin": "基础胰岛素治疗",
            "treatment_multidisciplinary": "多学科协作治疗",
            "treatment_lifestyle_intervention": "生活方式干预"
        }

    def explain_rule(self, rule_id: str) -> str:
        rule = get_rule_by_id(rule_id)
        if not rule:
            return f"规则 {rule_id} 不存在"

        description = self.rule_descriptions.get(rule_id, "未定义")
        return f"【规则 {rule_id}】{description}"

    def explain_inference(self, used_rules: List[str], conclusion: str, certainty: float) -> str:
        explanation = []
        explanation.append(f"诊断结论：{conclusion}")
        explanation.append(f"结论可信度：{certainty * 100:.1f}%")
        explanation.append("")
        explanation.append("推理过程：")

        for rule_id in used_rules:
            rule = get_rule_by_id(rule_id)
            if rule:
                desc = self.rule_descriptions.get(rule_id, "未定义")
                explanation.append(f"[+] 应用规则 {rule_id}：{desc}")
                explanation.append(f"   - 规则可信度：{rule.cf * 100:.1f}%")

        if not used_rules:
            explanation.append("未使用任何规则进行推理")

        explanation.append("")
        explanation.append("结论解释：")
        explanation.append(self.explain_conclusion(conclusion))

        return "\n".join(explanation)

    def explain_conclusion(self, conclusion: str) -> str:
        explanations = {
            "2型糖尿病": "患者符合2型糖尿病的诊断标准。2型糖尿病通常在30岁以上发病，与肥胖、胰岛素抵抗相关。建议进一步进行分型检查和并发症筛查。",
            "1型糖尿病": "患者符合1型糖尿病的诊断标准。1型糖尿病通常在青少年时期发病，与自身免疫损伤导致胰岛β细胞破坏有关，需要终身胰岛素治疗。",
            "糖尿病前期": "患者处于糖尿病前期状态，血糖水平高于正常但尚未达到糖尿病诊断标准。通过饮食控制、运动和体重管理，有可能延缓或逆转血糖异常。",
            "糖尿病（类型待确定）": "患者血糖指标达到糖尿病诊断标准，但现有信息不足以确定具体分型。建议进一步检查自身抗体、C肽水平等指标。",
            "疑似糖尿病，建议进一步检查": "患者有糖尿病相关症状或风险因素，但现有检查结果不足以确诊。建议进行空腹血糖、糖化血红蛋白等进一步检查。",
            "未发现糖尿病证据": "根据现有信息，未发现糖尿病或糖尿病前期的证据。建议定期监测血糖，保持健康生活方式。",
            "糖尿病视网膜病变": "患者可能已出现糖尿病视网膜病变，这是糖尿病微血管并发症之一。建议尽快进行眼底检查，并密切监测视力变化。",
            "糖尿病视网膜病变风险": "患者存在视网膜病变的高危因素，包括血糖控制不佳和高血压。建议严格控制血糖和血压，定期进行眼底筛查。",
            "糖尿病肾病": "患者可能已出现糖尿病肾病，这是糖尿病主要的微血管并发症之一。建议进行尿蛋白检测和肾功能评估。",
            "糖尿病肾病早期": "患者处于糖尿病肾病的早期阶段，尿白蛋白轻度升高。通过积极干预（如严格控制血糖、血压，使用ACEI/ARB类药物）可延缓进展。",
            "糖尿病神经病变": "患者可能已出现糖尿病神经病变，表现为肢体麻木、疼痛或感觉异常。建议进行神经电生理检查，并注意足部护理。",
            "糖尿病自主神经病变": "患者可能存在自主神经病变，涉及心血管、消化、泌尿等系统。建议进行自主神经功能评估。",
            "糖尿病足": "患者可能已出现糖尿病足，这是糖尿病严重的并发症之一，涉及神经病变和血管病变。需要多学科协作治疗。",
            "糖尿病足风险": "患者存在糖尿病足的高危因素，包括血糖控制不佳、吸烟、外周血管疾病和足部畸形。建议进行足部定期检查。",
            "心血管疾病风险": "患者存在较高的心血管疾病风险，这是糖尿病大血管并发症的主要表现。建议进行心血管风险评估（心电图、血脂等）。",
            "糖尿病性心肌病": "患者可能存在糖尿病性心肌病，表现为心脏功能异常。建议进行心脏功能评估（超声心动图等）。",
            "脑血管疾病风险": "患者存在脑血管疾病风险因素（如高血压、脑卒中史）。建议进行颈动脉超声等检查，评估脑血管状况。",
            "脑血管病疑似": "患者出现突发性麻木和言语困难，可能是脑血管意外的早期表现。建议立即进行头颅CT或MRI检查。",
            "多并发症风险": "患者病程长且血糖控制差，存在多种糖尿病并发症的较高风险。建议进行全面并发症筛查。",
            "代谢综合征": "患者符合代谢综合征的诊断标准，包括血糖异常、高血压、血脂异常和肥胖。代谢综合征显著增加心血管疾病风险。",
            "二甲双胍治疗": "推荐使用二甲双胍作为一线降糖药物。二甲双胍是2型糖尿病治疗的基石，可改善胰岛素敏感性，抑制肝糖输出，可能还有心血管保护作用。起始剂量500mg，每日1-2次，最大剂量2000mg/日。常见不良反应为胃肠道反应，禁忌症包括严重肝肾功能不全、酮症酸中毒等。",
            "替代一线药物治疗": "由于二甲双胍禁忌或不能耐受，推荐使用其他一线降糖药物，如磺脲类、格列奈类、DPP-4抑制剂或SGLT-2抑制剂。具体选择需根据患者具体情况。",
            "二联药物治疗": "HbA1c超过7.5%时，建议在二甲双胍基础上联合第二种降糖药物。可选方案包括：磺脲类、DPP-4抑制剂、SGLT-2抑制剂、GLP-1受体激动剂或胰岛素。具体选择需结合患者并发症情况、体重、低血糖风险等因素。",
            "强化胰岛素治疗": "当HbA1c≥9.0%时，建议启动强化胰岛素治疗以快速控制高血糖。可选择基础-餐时方案或预混胰岛素方案。强化治疗需密切监测血糖，预防低血糖发生。",
            "启动胰岛素治疗": "HbA1c≥9.0%伴明显症状（如多饮、多尿、体重减轻），提示血糖明显升高，需启动胰岛素治疗。可选择基础胰岛素+口服药方案或每日多次皮下注射方案。",
            "SGLT-2抑制剂或GLP-1受体激动剂": "患者存在心血管疾病高风险，推荐使用有心血管获益证据的降糖药。SGLT-2抑制剂（如恩格列净、达格列净）和GLP-1受体激动剂（如利拉鲁肽、司美格鲁肽）均已被证实可降低心血管事件风险。",
            "SGLT-2抑制剂（肾脏保护）": "患者存在糖尿病肾病，推荐使用SGLT-2抑制剂，此类药物具有明确的肾脏保护作用，可降低蛋白尿、延缓eGFR下降。代表药物包括恩格列净、达格列净、卡格列净。用药需监测eGFR（eGFR<45时不建议使用）。",
            "神经病变特异性治疗": "患者存在糖尿病神经病变，推荐使用α-硫辛酸或普瑞巴林/加巴喷丁缓解神经病理性疼痛。同时应严格控制血糖，给予神经营养药物（如甲钴胺、维生素B1）。",
            "ACEI/ARB类降压药": "患者合并高血压，推荐使用ACEI（普利类）或ARB（沙坦类）降压药。这两类药物不仅可有效降压，还具有肾脏保护作用，可延缓糖尿病肾病的进展。",
            "他汀类降脂药": "患者合并血脂异常，推荐使用他汀类降脂药（如阿托伐他汀、瑞舒伐他汀）。他汀类药物可降低LDL-C水平，减少心血管事件风险。目标LDL-C需控制在2.6mmol/L以下（高危患者<1.8mmol/L）。",
            "胰岛素依赖治疗": "1型糖尿病患者必须接受胰岛素治疗。这是由于自身免疫损伤导致胰岛β细胞被破坏，几乎无内源性胰岛素分泌。建议采用基础-餐时方案或胰岛素泵治疗。同时需要血糖监测、饮食管理和运动配合。",
            "基础胰岛素治疗": "患者血糖控制欠佳且病程较长，建议在口服降糖药基础上加用基础胰岛素（如甘精胰岛素、德谷胰岛素或地特胰岛素）。睡前注射，可有效控制空腹血糖，减少空腹高血糖对全天血糖的影响。",
            "多学科协作治疗": "患者存在糖尿病足，需要多学科协作治疗。包括：内分泌科（血糖管理）、血管外科（血管病变评估）、足病科（足部护理）、康复科（功能康复）等。治疗包括清创、抗感染、改善循环、减负等综合措施。",
            "生活方式干预": "患者处于糖尿病前期且合并肥胖，生活方式干预是治疗的基石。具体措施包括：限制总热量摄入、均衡饮食、规律运动（每周150分钟以上中等强度运动）、体重管理（目标减重5%-10%）、戒烟限酒。"
        }
        return explanations.get(conclusion, "无法解释此结论")

    def how(self, rule_id: str) -> str:
        rule = get_rule_by_id(rule_id)
        if not rule:
            return f"规则 {rule_id} 不存在"

        result = []
        result.append(f"规则 {rule_id} 的详细解释：")
        result.append("")
        result.append("前提条件：")
        for i, condition in enumerate(rule.antecedent, 1):
            op_map = {"==": "等于", ">=": "大于等于", "<": "小于", ">": "大于", "<=": "小于等于", "!=": "不等于"}
            op = op_map.get(condition["operator"], condition["operator"])
            result.append(f"  {i}. {condition['name']} {op} {condition['value']}")
        result.append("")
        result.append(f"结论：{rule.consequent['name']} = {rule.consequent['value']}")
        result.append(f"规则可信度：{rule.cf * 100:.1f}%")
        result.append(f"规则描述：{self.rule_descriptions.get(rule_id, '未定义')}")

        return "\n".join(result)

    def why(self, goal: str) -> str:
        result = []
        result.append(f"为什么需要确认 \"{goal}\"？")
        result.append("")
        result.append("以下规则需要此信息：")

        rules = get_all_rules()
        found = False
        for rule in rules:
            for condition in rule.antecedent:
                if condition["name"] == goal:
                    desc = self.rule_descriptions.get(rule.rule_id, "未定义")
                    result.append(f"[+] 规则 {rule.rule_id}：{desc}")
                    found = True

        if not found:
            result.append("没有找到需要此信息的规则")

        return "\n".join(result)

    def list_rules(self) -> str:
        result = []
        result.append("系统规则列表：")
        result.append("=" * 50)

        for rule in get_all_rules():
            desc = self.rule_descriptions.get(rule.rule_id, "未定义")
            result.append(f"{rule.rule_id}: {desc}")

        return "\n".join(result)