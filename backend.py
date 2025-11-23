import os
import json
import groq
from dotenv import load_dotenv

load_dotenv()
import os

def generate(grade: int, topic: str, questions: int, time: int, file):
    client = groq.Client(api_key=os.environ['API_KEY'])

    all_questions = []  # List that stores all generated question dicts

    for i in range(questions):
        resp = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": f"Generate ONE VERY UNIQUE assignment question WITH A\
                 VERY UNIQUE ANSWER for grade {grade} on topic {topic}. \
Format MUST be:\n<question>\n1. <option>\n2. <option>\n3. <option>\n4. <option>\n<correct option number>\nNo extra text."}
            ]
        )

        model_output = resp.choices[0].message.content.strip()
        lines = [line.strip() for line in model_output.split("\n") if line.strip()]

        # Validate format
        if len(lines) < 6:
            print("Incorrect format, skipping question.")
            continue

        question = lines[0]
        options = lines[1:5]

        try:
            solution = int(lines[5])
        except:
            print("Invalid answer format:", lines[5])
            continue

        # Add to list
        all_questions.append({
            "question": question,
            "options": options,
            "answer": solution
        })

    true_result = {
        "quiz": all_questions, 
        "time": time           
    }

    json.dump(true_result, file, indent=4)

    print(f"Saved {len(all_questions)} questions to JSON.")
    return true_result
