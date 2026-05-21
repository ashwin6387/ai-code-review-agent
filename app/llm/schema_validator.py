from app.models.review_schema import ReviewComment


def validate_reviews(reviews):

    validated = []

    for item in reviews:
        try:
            validated.append(ReviewComment(**item))
        except Exception:
            continue

    return validated