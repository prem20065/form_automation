import json

INPUT_PATH = "../data/extracted_text/questions.txt"
OUTPUT_PATH = "../data/structure/question_bank.json"

with open(INPUT_PATH, "r", encoding="utf-8") as f:
    content = f.read()

blocks = content.split("Q")[1:]
question_bank = []

for block in blocks:
    lines = block.strip().split("\n")

    try:
        question = lines[0].split(".", 1)[1].strip()
        options = [lines[1], lines[2], lines[3], lines[4]]
        options = [opt.split(")", 1)[1].strip() for opt in options]
        answer = lines[5].split(":")[1].strip()

        question_bank.append({
            "question": question,
            "options": options,
            "answer": answer
        })

    except:
        continue

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(question_bank, f, indent=2)

print(f"✅ Parsed {len(question_bank)} questions")
