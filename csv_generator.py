import json
import csv

INPUT_PATH = "../data/selected/selected_40.json"
OUTPUT_PATH = "../data/selected/selected_40.csv"

with open(INPUT_PATH, "r") as f:
    questions = json.load(f)

with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Question", "A", "B", "C", "D", "Answer"])

    for q in questions:
        writer.writerow([
            q["question"],
            q["options"][0],
            q["options"][1],
            q["options"][2],
            q["options"][3],
            q["answer"]
        ])

print("✅ CSV generated successfully")
