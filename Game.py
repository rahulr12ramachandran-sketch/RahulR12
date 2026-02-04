import random

print("🎮 WELCOME TO DATA SCIENCE QUEST 🎮")
print("Answer the questions to level up!\n")

questions = [
    {
        "question": "Which component involves gathering raw information?",
        "options": ["A. Data Cleaning", "B. Data Collection", "C. Data Visualization", "D. Machine Learning"],
        "answer": "B"
    },
    {
        "question": "Which component removes errors and missing values?",
        "options": ["A. Data Cleaning", "B. Data Collection", "C. Machine Learning", "D. Deployment"],
        "answer": "A"
    },
    {
        "question": "Which component finds patterns in data?",
        "options": ["A. Visualization", "B. Data Storage", "C. Data Analysis", "D. Networking"],
        "answer": "C"
    },
    {
        "question": "Which component uses algorithms to make predictions?",
        "options": ["A. Data Collection", "B. Data Cleaning", "C. Visualization", "D. Machine Learning"],
        "answer": "D"
    },
    {
        "question": "Which component shows data using graphs and charts?",
        "options": ["A. Data Visualization", "B. Machine Learning", "C. Databases", "D. Sensors"],
        "answer": "A"
    }
]

score = 0
lives = 3

random.shuffle(questions)

for q in questions:
    print("\n" + q["question"])
    for opt in q["options"]:
        print(opt)

    user_answer = input("Your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("✅ Correct!")
        score += 10
    else:
        print("❌ Wrong! The correct answer was:", q["answer"])
        lives -= 1

    print("Score:", score, "Lives:", lives)

    if lives == 0:
        print("\n💀 GAME OVER!")
        break

if lives > 0:
    print("\n🏆 CONGRATULATIONS! YOU COMPLETED DATA SCIENCE QUEST!")
    print("Final Score:", score)
