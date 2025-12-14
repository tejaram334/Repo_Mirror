def generate_summary(data, score):
    if score > 75:
        return "Well-structured repository with good development practices."
    elif score > 40:
        return "Decent project but needs improvements in documentation and consistency."
    else:
        return "Basic project structure with significant scope for improvement."
