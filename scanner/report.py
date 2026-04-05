import json
def generate_report(results):
    with open("reports/report.json", "w") as f:
        json.dump(results, f, indent=4)
