from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from datetime import datetime


def generate_report(data, prediction):

    styles = getSampleStyleSheet()

    name_clean = data["name"].replace(" ", "")
    patient_id = data["patient_id"]
    filename = f"reports/{name_clean}_{patient_id}.pdf"

    elements = []

    date = datetime.now().strftime("%d-%m-%Y")

    final_score = prediction["final_risk_score"]

    # Risk Category
    if final_score < 30:
        risk_category = "LOW RISK"
        risk_color = "green"
    elif final_score < 60:
        risk_category = "MODERATE RISK"
        risk_color = "orange"
    else:
        risk_category = "HIGH RISK"
        risk_color = "red"

    # Decode clinical values
    cp_map = {
        0: "Typical Chest Pain",
        1: "Atypical Chest Pain",
        2: "Non-cardiac Chest Pain",
        3: "No Chest Pain"
    }

    thal_map = {
        1: "Normal Blood Flow",
        2: "Previous Heart Muscle Damage",
        3: "Reduced Blood Flow"
    }

    exang_map = {
        0: "No Exercise Chest Pain",
        1: "Exercise-Induced Chest Pain"
    }

    chest_pain = cp_map.get(data["cp"], "Unknown")
    thal_status = thal_map.get(data["thal"], "Unknown")
    exercise_angina = exang_map.get(data["exang"], "Unknown")

    # Header
    title = Paragraph(
        "<b><font size=18>CARDIOVASCULAR HEALTH REPORT</font></b>",
        styles["Title"]
    )

    elements.append(title)
    elements.append(Spacer(1, 10))

    # -------------------------
    # Patient Info Table
    # -------------------------

    patient_table = Table([
        ["Patient Name", data["name"], "Patient ID", patient_id],
        ["Age", data["age"], "Gender", data["gender"]],
        ["Report Date", date, "", ""]
    ], colWidths=[120, 150, 120, 150])

    patient_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.grey),
        ("BACKGROUND",(0,0),(0,-1),colors.lightgrey),
        ("BACKGROUND",(2,0),(2,1),colors.lightgrey)
    ]))

    elements.append(patient_table)
    elements.append(Spacer(1, 20))

    # -------------------------
    # Lab Results
    # -------------------------

    def format_value(value, low, high):

        if value < low or value > high:
            return Paragraph(f'<font color="red">{value}</font>', styles["Normal"])

        return Paragraph(str(value), styles["Normal"])

    lab_data = [
        ["Test", "Result", "Normal Range"],

        ["Resting Blood Pressure (mmHg)",
         format_value(data["trestbps"],90,120),
         "90 - 120"],

        ["Cholesterol (mg/dL)",
         format_value(data["chol"],120,200),
         "120 - 200"],

        ["Maximum Heart Rate",
         format_value(data["thalach"],60,170),
         "60 - 170"],

        ["Heart Stress Indicator",
         format_value(data["oldpeak"],0,2),
         "0 - 2"]
    ]

    lab_table = Table(lab_data, colWidths=[260,120,120])

    lab_table.setStyle(TableStyle([
        ("GRID",(0,0),(-1,-1),1,colors.black),
        ("BACKGROUND",(0,0),(-1,0),colors.lightblue),
        ("ALIGN",(1,1),(-1,-1),"CENTER")
    ]))

    elements.append(Paragraph("<b>Laboratory Results</b>", styles["Heading2"]))
    elements.append(lab_table)

    elements.append(Spacer(1, 20))

    # -------------------------
    # Clinical Indicators
    # -------------------------

    clinical_table = Table([
        ["Indicator", "Result"],
        ["Chest Pain Type", chest_pain],
        ["Exercise-Induced Chest Pain", exercise_angina],
        ["Blood Flow Test", thal_status],
        ["Blocked Major Blood Vessels", data["ca"]]
    ], colWidths=[300,200])

    clinical_table.setStyle(TableStyle([
        ("GRID",(0,0),(-1,-1),1,colors.black),
        ("BACKGROUND",(0,0),(-1,0),colors.lightgrey)
    ]))

    elements.append(Paragraph("<b>Clinical Indicators</b>", styles["Heading2"]))
    elements.append(clinical_table)

    elements.append(Spacer(1, 20))

    # -------------------------
    # Risk Analysis
    # -------------------------

    elements.append(Paragraph("<b>Risk Analysis</b>", styles["Heading2"]))

    elements.append(Paragraph(
        f"Machine Learning Risk Score : {prediction['ml_score']}", styles["Normal"]
    ))

    elements.append(Paragraph(
        f"Clinical Risk Score : {prediction['statistical_score']}", styles["Normal"]
    ))

    elements.append(Paragraph(
        f"Final Combined Risk Score : {prediction['final_risk_score']}", styles["Normal"]
    ))

    elements.append(Spacer(1,10))

    elements.append(
        Paragraph(
            f"<b>Overall Risk Category:</b> <font color='{risk_color}'>{risk_category}</font>",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1,20))

    # -------------------------
    # Risk Factors
    # -------------------------

    feature_map = {
        "age": "Age",
        "cp": "Chest Pain Type",
        "trestbps": "Resting Blood Pressure",
        "chol": "Cholesterol Level",
        "thalach": "Maximum Heart Rate",
        "exang": "Exercise-Induced Chest Pain",
        "oldpeak": "Heart Stress Indicator",
        "ca": "Blocked Blood Vessels",
        "thal": "Blood Flow Disorder"
    }

    elements.append(Paragraph("<b>Important Risk Factors Identified</b>", styles["Heading2"]))

    for factor in prediction["top_risk_factors"]:
        readable = feature_map.get(factor, factor)
        elements.append(Paragraph(f"• {readable}", styles["Normal"]))

    elements.append(Spacer(1,20))

    # -------------------------
    # Recommendations
    # -------------------------

    if risk_category == "LOW RISK":

        advice = [
            "Maintain a balanced diet.",
            "Exercise regularly.",
            "Annual health check-up."
        ]

    elif risk_category == "MODERATE RISK":

        advice = [
            "Monitor blood pressure regularly.",
            "Reduce salt and unhealthy fats.",
            "Consult physician for preventive care."
        ]

    else:

        advice = [
            "Consult a cardiologist immediately.",
            "Further diagnostic tests may be required.",
            "Adopt strict heart-healthy lifestyle."
        ]

    elements.append(Paragraph("<b>Health Recommendations</b>", styles["Heading2"]))

    for a in advice:
        elements.append(Paragraph(f"• {a}", styles["Normal"]))

    elements.append(Spacer(1,20))

    elements.append(
        Paragraph(
            "<font size=9>This report was generated using an AI-assisted cardiovascular risk prediction system.</font>",
            styles["Normal"]
        )
    )

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    doc.build(elements)

    return filename