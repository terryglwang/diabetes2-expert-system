# -*- coding: utf-8 -*-
from flask import Flask, render_template, request, jsonify, send_file
from inference_engine import InferenceEngine
from explanation import ExplanationSystem
from data_types import PatientInfo, Fact
from fpdf import FPDF
from datetime import datetime
import io
import os
from database_manager import DatabaseManager, create_record_from_result

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

explainer = ExplanationSystem()
db = DatabaseManager()
TREATMENT_GOALS = [
    "treatment_metformin",
    "treatment_alternative_firstline",
    "treatment_dual_therapy",
    "treatment_intensive_insulin",
    "treatment_insulin_initiation",
    "treatment_sglt2_or_glp1",
    "treatment_sglt2_renoprotective",
    "treatment_neuropathy_specific",
    "treatment_acei_arb",
    "treatment_statin",
    "treatment_insulin_dependent",
    "treatment_basal_insulin",
    "treatment_multidisciplinary",
    "treatment_lifestyle_intervention"
]

COMPLICATION_GOALS = [
    "diabetic_retinopathy",
    "diabetic_nephropathy",
    "diabetic_neuropathy",
    "diabetic_foot",
    "cardiovascular_disease_risk",
    "cerebrovascular_disease_risk",
    "multiple_complications"
]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/diagnose', methods=['POST'])
def diagnose():
    try:
        data = request.get_json()

        patient = PatientInfo(
            name=data.get('name', ''),
            age=int(data.get('age', 0)),
            gender=data.get('gender', 'male')
        )

        symptoms = data.get('symptoms', {})
        for key, value in symptoms.items():
            if value is not None:
                patient.symptoms[key] = bool(value)

        lab_results = data.get('lab_results', {})
        for key, value in lab_results.items():
            if value is not None and value != '':
                try:
                    patient.lab_results[key] = float(value)
                except (ValueError, TypeError):
                    pass

        findings = data.get('findings', {})
        for key, value in findings.items():
            if value is not None:
                if isinstance(value, bool):
                    patient.findings.append(Fact(key, value, 1.0))
                elif isinstance(value, str):
                    patient.findings.append(Fact(key, value, 1.0))
                elif isinstance(value, (int, float)):
                    patient.findings.append(Fact(key, value, 1.0))

        engine = InferenceEngine()
        result = engine.run_inference(patient)

        treatment_recommendations = []
        for goal in TREATMENT_GOALS:
            fact = engine.get_fact(goal)
            if fact and fact.value == True and fact.certainty > 0.5:
                treatment_recommendations.append({
                    "name": explainer.conclusion_descriptions.get(goal, goal),
                    "cf": fact.certainty,
                    "explanation": explainer.explain_conclusion(explainer.conclusion_descriptions.get(goal, goal))
                })

        complications = []
        for goal in COMPLICATION_GOALS:
            fact = engine.get_fact(goal)
            if fact and fact.value == True and fact.certainty > 0.5:
                complications.append({
                    "name": explainer.conclusion_descriptions.get(goal, goal),
                    "cf": fact.certainty,
                    "explanation": explainer.explain_conclusion(explainer.conclusion_descriptions.get(goal, goal))
                })

        used_rules_info = []
        for rule_id in result.used_rules:
            if rule_id in explainer.rule_descriptions:
                used_rules_info.append({
                    "id": rule_id,
                    "description": explainer.rule_descriptions[rule_id]
                })

        response = {
            "success": True,
            "patient_data": data,
            "diagnosis": {
                "conclusion": result.conclusion,
                "certainty": result.certainty,
                "explanation": explainer.explain_conclusion(result.conclusion)
            },
            "complications": complications,
            "treatments": treatment_recommendations,
            "used_rules": used_rules_info
        }

        # 自动保存诊断记录
        record = create_record_from_result(data, response)
        record_id = db.save_record(record)
        response["record_id"] = record_id

        return jsonify(response)

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/records', methods=['GET'])
def get_records():
    try:
        patient_name = request.args.get('name', '')
        if patient_name:
            records = db.get_records_by_patient(patient_name)
        else:
            records = db.get_all_records()
        
        records_json = []
        for record in records:
            records_json.append({
                "record_id": record.record_id,
                "patient_name": record.patient_name,
                "age": record.age,
                "gender": record.gender,
                "diagnosis_date": record.diagnosis_date,
                "diagnosis": record.diagnosis,
                "certainty": record.certainty,
                "complications": record.complications,
                "treatments": record.treatments
            })
        
        return jsonify({
            "success": True,
            "records": records_json
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/records/<int:record_id>', methods=['GET'])
def get_record_detail(record_id):
    try:
        record = db.get_record_by_id(record_id)
        if not record:
            return jsonify({
                "success": False,
                "error": "记录不存在"
            }), 404
        
        return jsonify({
            "success": True,
            "record": {
                "record_id": record.record_id,
                "patient_name": record.patient_name,
                "age": record.age,
                "gender": record.gender,
                "diagnosis_date": record.diagnosis_date,
                "diagnosis": record.diagnosis,
                "certainty": record.certainty,
                "complications": record.complications,
                "treatments": record.treatments,
                "used_rules": record.used_rules,
                "patient_data": record.patient_data
            }
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/records/<int:record_id>', methods=['DELETE'])
def delete_record(record_id):
    try:
        if db.delete_record(record_id):
            return jsonify({"success": True})
        else:
            return jsonify({
                "success": False,
                "error": "删除失败"
            }), 404
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/statistics', methods=['GET'])
def get_statistics():
    try:
        stats = db.get_statistics()
        return jsonify({
            "success": True,
            "statistics": stats
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/export_pdf', methods=['POST'])
def export_pdf():
    try:
        data = request.get_json()
        patient_data = data.get('patient_data', {})
        diagnosis = data.get('diagnosis', {})
        complications = data.get('complications', [])
        treatments = data.get('treatments', [])
        used_rules = data.get('used_rules', [])

        pdf = FPDF()
        pdf.add_font('SimHei', '', 'C:/Windows/Fonts/simhei.ttf', uni=True)
        pdf.add_font('SimHei', 'B', 'C:/Windows/Fonts/simhei.ttf', uni=True)
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)

        pdf.set_font('SimHei', 'B', 20)
        pdf.set_text_color(102, 126, 234)
        pdf.cell(0, 15, '2型糖尿病辅助诊疗报告', ln=True, align='C')

        pdf.set_font('SimHei', '', 10)
        pdf.set_text_color(128, 128, 128)
        pdf.cell(0, 8, 'Diabetes Auxiliary Diagnosis Report', ln=True, align='C')
        pdf.ln(5)

        pdf.set_draw_color(102, 126, 234)
        pdf.set_line_width(0.5)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(5)

        pdf.set_font('SimHei', 'B', 12)
        pdf.set_text_color(51, 51, 51)
        pdf.cell(0, 8, '患者信息', ln=True)
        pdf.set_font('SimHei', '', 10)
        pdf.set_text_color(80, 80, 80)

        name = patient_data.get('name', '匿名')
        age = patient_data.get('age', 0)
        gender = '男' if patient_data.get('gender') == 'male' else '女'
        pdf.cell(0, 6, '姓名: %s    年龄: %d岁    性别: %s' % (name, age, gender), ln=True)
        pdf.cell(0, 6, '报告生成时间: %s' % datetime.now().strftime('%Y-%m-%d %H:%M:%S'), ln=True)
        pdf.ln(5)

        pdf.set_font('SimHei', 'B', 12)
        pdf.set_text_color(51, 51, 51)
        pdf.cell(0, 8, '诊断结论', ln=True)
        pdf.set_draw_color(102, 126, 234)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(3)

        pdf.set_font('SimHei', 'B', 14)
        pdf.set_text_color(102, 126, 234)
        conclusion_text = diagnosis.get('conclusion', '')
        certainty_text = diagnosis.get('certainty', 0) * 100
        pdf.cell(0, 10, '%s (可信度: %.1f%%)' % (conclusion_text, certainty_text), ln=True)
        pdf.ln(2)

        pdf.set_font('SimHei', '', 9)
        pdf.set_text_color(80, 80, 80)
        explanation = diagnosis.get('explanation', '')
        pdf.multi_cell(0, 5, explanation)
        pdf.ln(5)

        if complications:
            pdf.set_font('SimHei', 'B', 12)
            pdf.set_text_color(51, 51, 51)
            pdf.cell(0, 8, '并发症评估', ln=True)
            pdf.set_draw_color(102, 126, 234)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(3)

            for comp in complications:
                risk_level = '高危' if comp.get('cf', 0) >= 0.9 else ('中危' if comp.get('cf', 0) >= 0.75 else '低危')
                if risk_level == '高危':
                    pdf.set_text_color(200, 100, 100)
                else:
                    pdf.set_text_color(200, 150, 50)
                pdf.set_font('SimHei', 'B', 10)
                comp_name = comp.get('name', '')
                comp_cf = comp.get('cf', 0) * 100
                pdf.cell(0, 6, '[%s] %s (CF=%.0f%%)' % (risk_level, comp_name, comp_cf), ln=True)
                pdf.set_font('SimHei', '', 9)
                pdf.set_text_color(100, 100, 100)
                pdf.multi_cell(0, 5, '     ' + comp.get('explanation', '')[:100] + '...')
            pdf.ln(3)

        if treatments:
            pdf.set_font('SimHei', 'B', 12)
            pdf.set_text_color(51, 51, 51)
            pdf.cell(0, 8, '药物治疗推荐', ln=True)
            pdf.set_draw_color(102, 126, 234)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(3)

            pdf.set_font('SimHei', '', 10)
            pdf.set_text_color(50, 150, 80)
            for treat in treatments:
                treat_name = treat.get('name', '')
                treat_cf = treat.get('cf', 0) * 100
                pdf.cell(0, 6, '[+] %s (CF=%.0f%%)' % (treat_name, treat_cf), ln=True)
                pdf.set_font('SimHei', '', 9)
                pdf.set_text_color(100, 100, 100)
                pdf.multi_cell(0, 5, '     ' + treat.get('explanation', '')[:100] + '...')
                pdf.set_font('SimHei', '', 10)
            pdf.ln(3)

        if used_rules:
            pdf.set_font('SimHei', 'B', 12)
            pdf.set_text_color(51, 51, 51)
            pdf.cell(0, 8, '诊断依据规则 (%d条)' % len(used_rules), ln=True)
            pdf.set_draw_color(200, 200, 200)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(3)

            pdf.set_font('SimHei', '', 9)
            pdf.set_text_color(100, 100, 100)
            for rule in used_rules[:15]:
                rule_id = rule.get('id', '')
                rule_desc = rule.get('description', '')[:60]
                pdf.cell(0, 5, '%s: %s' % (rule_id, rule_desc), ln=True)
            if len(used_rules) > 15:
                pdf.cell(0, 5, '... 还有%d条规则' % (len(used_rules) - 15), ln=True)

        pdf.ln(10)
        pdf.set_font('SimHei', '', 8)
        pdf.set_text_color(150, 150, 150)
        pdf.cell(0, 5, '本报告由2型糖尿病辅助诊疗专家系统v3.0自动生成，仅供辅助参考，不作为临床诊断依据。', ln=True)

        buffer = io.BytesIO()
        pdf_output = pdf.output(dest='S')
        buffer.write(pdf_output)
        buffer.seek(0)

        filename = 'diabetes_report_%s_%s.pdf' % (
            name,
            datetime.now().strftime('%Y%m%d_%H%M%S')
        )

        return send_file(
            buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/rules')
def rules():
    all_rules = []
    for rule in explainer.rule_descriptions.items():
        all_rules.append({
            "id": rule[0],
            "description": rule[1]
        })
    return jsonify({"rules": all_rules})


@app.route('/explain/<rule_id>')
def explain_rule(rule_id):
    result = explainer.how(rule_id)
    return jsonify({"explanation": result})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'True').lower() == 'true'
    app.run(debug=debug, host='0.0.0.0', port=port)