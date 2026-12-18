import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
input_file = BASE_DIR / "students.json"
output_file = BASE_DIR / "students_result.json"

with input_file.open("r", encoding="utf-8") as file:
    data = json.load(file)

for student in data["students"]:
    scores = student["scores"]
    student["average"] = round(sum(scores) / len(scores), 2) if scores else 0

with output_file.open("w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)
