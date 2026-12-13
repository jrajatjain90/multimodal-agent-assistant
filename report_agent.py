from datetime import date
from llm import chat

SYSTEM = """You are a quality report writer. From the inspection result, write a short defect report in this exact format:

DEFECT REPORT
Date: <date>
Result: <PASS or FAIL>

Findings:
<2 to 3 sentences describing the defect, its type and where it is>

Severity: <low, medium, high or none>

Recommended action:
<1 to 2 sentences, for example reject, rework, hold for review or release>

Use only the facts in the inspection result. Do not add any detail that is not in it, such as which side, size, measurements or cause. If a detail is not given, leave it out."""

def write_report(inspection: dict) -> str:
    return chat([
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"Date: {date.today().isoformat()}\nInspection result: {inspection}"},
    ], max_tokens=400)