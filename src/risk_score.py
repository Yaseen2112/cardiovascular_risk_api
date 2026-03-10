def statistical_risk_score(data):

    score = 0

    if data["age"] > 50:
        score += 15

    if data["chol"] > 240:
        score += 20

    if data["trestbps"] > 140:
        score += 15

    if data["thalach"] < 120:
        score += 10

    if data["exang"] == 1:
        score += 20

    return min(score, 100)