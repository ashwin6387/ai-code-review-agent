def normalize_confidence(score):

    if score >= 90:
        return "Very High"

    if score >= 70:
        return "High"

    if score >= 50:
        return "Medium"

    return "Verify This"