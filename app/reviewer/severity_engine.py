def assign_severity(category):

    category = category.lower()

    if category == "security":
        return "critical"

    if category == "bug":
        return "high"

    if category == "performance":
        return "medium"

    return "low"