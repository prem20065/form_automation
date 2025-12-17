import json
import random

INPUT_PATH = "../data/structure/question_bank.json"
OUTPUT_PATH = "../data/selected/selected_40.json"

with open(INPUT_PATH, "r") as f:
    questions = json.load(f)

selected = random.sample(questions, 40)

with open(OUTPUT_PATH, "w") as f:
    json.dump(selected, f, indent=2)

print("✅ 40 random questions selected")
