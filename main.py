from data_types import PatientInfo, Fact
from inference_engine import InferenceEngine
from explanation import ExplanationSystem


class DiabetesDiagnosisSystem:
    def __init__(self):
        self.engine = InferenceEngine()
        self.explainer = ExplanationSystem()
        self.patient = None

    def print_banner(self):
        print("\n" + "=" * 60)
        print("    2型糖尿病医疗辅助诊断专家系统 v2.0")
        print("        (基于 EMYCIN 骨架系统)")
        print("=" * 60)

    def print_section(self, title: str):
        print("\n" + "-" * 50)
        print(f"  【{title}】")
        print("-" * 50)

    def get_patient_info(self):
        self.print_section("患者基本信息")

        name = input("  患者姓名：").strip()
        while not name:
            print("  请输入患者姓名！")
            name = input("  患者姓名：").strip()

        while True:
            try:
                age = int(input("  患者年龄（岁）：").strip())
                if 0 <= age <= 150:
                    break
                else:
                    print("  请输入有效的年龄（0-150）")
            except ValueError:
                print("  请输入有效的数字")

        while True:
            gender = input("  患者性别（男/女）：").strip()
            if gender in ["男", "女"]:
                break
            else:
                print("  请输入 '男' 或 '女'")

        self.patient = PatientInfo(name, age, gender)
        print(f"\n  患者信息已录入：{name}，{age}岁，{gender}")

    def get_symptoms(self):
        self.print_section("临床症状评估")

        symptoms = [
            ("polydipsia", "多饮（每天饮水量明显增加）"),
            ("polyuria", "多尿（每天尿量明显增加）"),
            ("polyphagia", "多食（食欲亢进，容易饥饿）"),
            ("weight_loss", "不明原因体重减轻"),
            ("fatigue", "疲劳乏力"),
            ("blurred_vision", "视力模糊"),
            ("slow_healing", "伤口愈合缓慢"),
            ("numbness", "肢体麻木"),
            ("tingling", "肢体刺痛或灼烧感"),
            ("foot_ulcer", "足部溃疡或伤口不愈合"),
            ("family_history", "糖尿病家族史")
        ]

        print("  请回答以下症状情况（是/否）：")
        print()

        for key, desc in symptoms:
            while True:
                response = input(f"  {desc}？ (是/否)：").strip()
                if response in ["是", "否"]:
                    self.patient.symptoms[key] = (response == "是")
                    break
                else:
                    print("  请输入 '是' 或 '否'")

        has_symptoms = any(self.patient.symptoms.values())
        self.patient.symptoms["symptoms_present"] = has_symptoms

    def get_lab_results(self):
        self.print_section("实验室检查结果")

        print("  提示：如无此项检查，请输入 -1")
        print("  正常参考值范围见下方提示")
        print()

        lab_items = [
            ("fasting_glucose", "空腹血糖 (mmol/L)          ", "正常: <6.1"),
            ("random_glucose", "随机血糖 (mmol/L)          ", "正常: <7.8"),
            ("hba1c", "糖化血红蛋白 (%)           ", "正常: 4.0-6.0"),
            ("ogtt_2h", "OGTT 2h血糖 (mmol/L)      ", "正常: <7.8"),
            ("bmi", "体重指数 (BMI)             ", "正常: 18.5-23.9"),
            ("duration", "糖尿病病程（年）           ", "新诊断输入0"),
            ("egfr", "肾小球滤过率 eGFR (ml/min) ", "正常: >90"),
            ("albumin_creatinine_ratio", "尿白蛋白肌酐比 (mg/g)  ", "正常: <30")
        ]

        for key, desc, ref in lab_items:
            while True:
                try:
                    value = float(input(f"  {desc}：").strip())
                    if value >= 0 or value == -1:
                        if value != -1:
                            self.patient.lab_results[key] = value
                        break
                    else:
                        print("  请输入非负数或 -1")
                except ValueError:
                    print("  请输入有效的数字")

    def get_additional_info(self):
        self.print_section("并发症风险评估")

        print("  请回答以下问题（是/否/不确定）：")
        print()

        additional_items = [
            ("obesity", "是否肥胖（BMI≥28）"),
            ("hypertension", "是否患有高血压"),
            ("dyslipidemia", "是否有血脂异常"),
            ("insulin_resistance", "是否存在胰岛素抵抗"),
            ("poor_glycemic_control", "血糖控制是否长期不佳"),
            ("proteinuria", "是否有蛋白尿"),
            ("decreased_vibration_sense", "震动觉是否减退"),
            ("autonomic_symptoms", "是否有自主神经症状"),
            ("peripheral_artery_disease", "是否有外周血管疾病"),
            ("foot_deformity", "是否有足部畸形"),
            ("smoking", "是否吸烟"),
            ("chest_pain", "是否有胸痛"),
            ("ecg_abnormal", "心电图是否异常"),
            ("history_stroke", "是否有脑卒中史"),
            ("sudden_numbness", "是否有突发性麻木"),
            ("speech_difficulty", "是否有言语困难"),
            ("autoantibodies", "自身抗体检测是否阳性"),
            ("c_peptide_low", "C肽水平是否偏低")
        ]

        for key, desc in additional_items:
            while True:
                response = input(f"  {desc}？ (是/否/不确定)：").strip()
                if response in ["是", "否", "不确定"]:
                    if response == "不确定":
                        self.patient.lab_results[key] = None
                    else:
                        self.patient.lab_results[key] = (response == "是")
                    break
                else:
                    print("  请输入 '是' 或 '否' 或 '不确定'")

        print()
        while True:
            response = input("  眼底检查结果？ (正常/阳性/未做)：").strip()
            if response in ["正常", "阳性", "未做"]:
                if response != "未做":
                    self.patient.lab_results["fundus_examination"] = "positive" if response == "阳性" else "negative"
                break
            else:
                print("  请输入 '正常' 或 '阳性' 或 '未做'")

    def run_diagnosis(self):
        result = self.engine.run_inference(self.patient)

        print("\n" + "=" * 60)
        print("                      诊 断 报 告")
        print("=" * 60)

        print(f"\n  患者姓名：{self.patient.name}")
        print(f"  患者年龄：{self.patient.age} 岁")
        print(f"  患者性别：{self.patient.gender}")

        print("\n" + "-" * 50)
        print("  【主要诊断结论】")
        print(f"  诊断：{result.conclusion}")
        print(f"  可信度：{result.certainty * 100:.1f}%")
        print("-" * 50)

        print("\n  【触发的诊断规则】")
        if result.used_rules:
            for rule_id in result.used_rules:
                rule_desc = self.explainer.rule_descriptions.get(rule_id, "未定义")
                print(f"  ✓ {rule_id}: {rule_desc}")
        else:
            print("  无")

        print("\n  【诊断结论解释】")
        conclusion_key = result.conclusion
        for key, desc in self.explainer.conclusion_descriptions.items():
            if desc == conclusion_key:
                print(f"  {self.explainer.explain_conclusion(result.conclusion)}")
                break

        print("\n  【并发症风险评估】")
        complications = [
            ("diabetic_retinopathy", "糖尿病视网膜病变"),
            ("diabetic_nephropathy", "糖尿病肾病"),
            ("diabetic_neuropathy", "糖尿病神经病变"),
            ("diabetic_foot", "糖尿病足"),
            ("cardiovascular_disease_risk", "心血管疾病风险"),
            ("cerebrovascular_disease_risk", "脑血管疾病风险")
        ]

        complication_found = False
        for fact_name, comp_name in complications:
            fact = self.engine.get_fact(fact_name)
            if fact and fact.value == True and fact.certainty > 0.5:
                complication_found = True
                print(f"  ⚠ {comp_name}：可疑 (CF={fact.certainty:.2f})")

        if not complication_found:
            print("  未发现明显并发症迹象")

        print("\n  【管理建议】")
        if result.certainty >= 0.7:
            print("  1. 建议进行糖尿病规范化治疗")
            print("  2. 完善糖尿病并发症筛查")
            print("  3. 制定个体化血糖控制目标")
            print("  4. 进行饮食控制和运动指导")
            print("  5. 定期监测血糖、血压、血脂")
            if complication_found:
                print("  6. 建议针对已发现的并发症进行专项检查")

        print("\n" + "=" * 60)
        print("                      报 告 结 束")
        print("=" * 60)

        return result

    def show_menu(self):
        print("\n" + "=" * 50)
        print("           【系统功能菜单】")
        print("=" * 50)
        print("  1. 开始新的诊断")
        print("  2. 查看诊断规则列表")
        print("  3. 解释特定规则")
        print("  4. 系统信息")
        print("  5. 退出系统")
        print("=" * 50)

        while True:
            choice = input("\n  请选择操作（1-5）：").strip()
            if choice in ["1", "2", "3", "4", "5"]:
                return choice
            else:
                print("  请输入有效的选项（1-5）")

    def explain_specific_rule(self):
        print("\n  请输入要解释的规则ID（如 R001, R019 等）")
        print("  或输入 '返回' 回到主菜单")
        rule_id = input("\n  规则ID：").strip()

        if rule_id.lower() == "返回":
            return

        print("\n" + self.explainer.how(rule_id))

    def show_system_info(self):
        from knowledge_base import get_all_rules
        rules = get_all_rules()
        print("\n" + "=" * 50)
        print("           【系统信息】")
        print("=" * 50)
        print(f"  系统名称：2型糖尿病医疗辅助诊断专家系统")
        print(f"  系统版本：v2.0")
        print(f"  基于框架：EMYCIN 骨架系统")
        print(f"  规则总数：{len(rules)} 条")
        print(f"  知识库涵盖：")
        print(f"    - 糖尿病诊断标准")
        print(f"    - 1型/2型糖尿病分型")
        print(f"    - 糖尿病前期筛查")
        print(f"    - 糖尿病并发症评估")
        print("=" * 50)

    def run(self):
        self.print_banner()

        while True:
            choice = self.show_menu()

            if choice == "1":
                print("\n" + "=" * 50)
                print("           开始新的诊断流程")
                print("=" * 50)

                self.get_patient_info()
                self.get_symptoms()
                self.get_lab_results()
                self.get_additional_info()

                input("\n  信息采集完成，按回车键开始诊断...")
                self.run_diagnosis()

                input("\n  按回车键继续...")

            elif choice == "2":
                print("\n" + self.explainer.list_rules())
                input("\n  按回车键继续...")

            elif choice == "3":
                self.explain_specific_rule()
                input("\n  按回车键继续...")

            elif choice == "4":
                self.show_system_info()
                input("\n  按回车键继续...")

            elif choice == "5":
                print("\n" + "=" * 50)
                print("  感谢使用2型糖尿病医疗辅助诊断专家系统！")
                print("  系统退出。")
                print("=" * 50)
                break


if __name__ == "__main__":
    system = DiabetesDiagnosisSystem()
    system.run()