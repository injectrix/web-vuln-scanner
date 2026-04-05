from scanner.crawler import extract_forms
from scanner.sqli import test_sqli
from scanner.xss import test_xss
from scanner.risk import calculate_risk
from scanner.report import generate_report

def scan(target):
    print(f"[+] Scanning {target}")
    forms = extract_forms(target)
    results = []

    for form in forms:
        issues = []
        if test_sqli(form): issues.append("SQL Injection")
        if test_xss(form): issues.append("XSS")
        risk = calculate_risk(issues)
        results.append({"url": form["action"], "issues": issues, "risk": risk})
        print(f"\n[+] {form['action']}\nIssues: {issues}\nRisk: {risk}")

    generate_report(results)
    print("\n[+] JSON report saved to reports/report.json")

if __name__ == "__main__":
    target = input("Enter target URL: ")
    scan(target)
