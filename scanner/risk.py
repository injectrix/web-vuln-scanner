def calculate_risk(issues):
    score = 0
    for issue in issues:
        if "SQL" in issue: score += 5
        elif "XSS" in issue: score += 4
        elif "header" in issue: score += 2
    return "HIGH" if score>=8 else "MEDIUM" if score>=4 else "LOW"
