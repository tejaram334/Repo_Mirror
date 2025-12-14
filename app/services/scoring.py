def calculate_score(data):
    score = 0

    if data["has_readme"]:
        score += 20

    score += min(data["commits"], 30)
    score += min(len(data["languages"]) * 10, 30)

    return min(score, 100)
