import random
import time
import json
import os

QUESTIONS = {
    "Science": [
        {"q": "What planet is closest to the Sun?", "options": ["Venus", "Mercury", "Mars", "Earth"], "answer": "Mercury"},
        {"q": "What gas do plants absorb from the atmosphere?", "options": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], "answer": "Carbon Dioxide"},
        {"q": "How many bones are in the adult human body?", "options": ["196", "206", "216", "186"], "answer": "206"},
        {"q": "What is the chemical symbol for gold?", "options": ["Go", "Gd", "Au", "Ag"], "answer": "Au"},
        {"q": "What is the speed of light (approx)?", "options": ["300,000 km/s", "150,000 km/s", "500,000 km/s", "1,000,000 km/s"], "answer": "300,000 km/s"},
    ],
    "Technology": [
        {"q": "Who created Python?", "options": ["Linus Torvalds", "Guido van Rossum", "James Gosling", "Brendan Eich"], "answer": "Guido van Rossum"},
        {"q": "What does CPU stand for?", "options": ["Central Process Unit", "Core Processing Unit", "Central Processing Unit", "Computer Power Unit"], "answer": "Central Processing Unit"},
        {"q": "What does HTML stand for?", "options": ["Hyper Text Markup Language", "High Text Machine Language", "Hyper Transfer Markup Language", "None"], "answer": "Hyper Text Markup Language"},
        {"q": "Which company made the first iPhone?", "options": ["Samsung", "Nokia", "Apple", "Sony"], "answer": "Apple"},
        {"q": "What does 'open source' mean?", "options": ["Free software", "Publicly available source code", "Paid software", "Government software"], "answer": "Publicly available source code"},
    ],
    "General Knowledge": [
        {"q": "What is the capital of France?", "options": ["London", "Berlin", "Paris", "Madrid"], "answer": "Paris"},
        {"q": "How many continents are there on Earth?", "options": ["5", "6", "7", "8"], "answer": "7"},
        {"q": "Who wrote Romeo and Juliet?", "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Homer"], "answer": "William Shakespeare"},
        {"q": "What is the largest ocean?", "options": ["Atlantic", "Indian", "Arctic", "Pacific"], "answer": "Pacific"},
        {"q": "How many sides does a hexagon have?", "options": ["5", "6", "7", "8"], "answer": "6"},
    ],
}

SCORES_FILE = "highscores.json"

def load_scores():
    if os.path.exists(SCORES_FILE):
        with open(SCORES_FILE) as f:
            return json.load(f)
    return []

def save_score(name, score, total, category):
    scores = load_scores()
    scores.append({"name": name, "score": score, "total": total, "category": category})
    scores = sorted(scores, key=lambda x: x["score"], reverse=True)[:10]
    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f)

def show_leaderboard():
    scores = load_scores()
    if not scores:
        print("\n  No scores yet. Be the first!\n")
        return
    print("\n" + "=" * 45)
    print("          🏆 TOP SCORES LEADERBOARD")
    print("=" * 45)
    for i, s in enumerate(scores, 1):
        print(f"  {i}. {s['name']:<15} {s['score']}/{s['total']}  [{s['category']}]")
    print("=" * 45 + "\n")

def get_grade(score, total):
    pct = (score / total) * 100
    if pct == 100:  return "🏆 PERFECT SCORE!"
    elif pct >= 80: return "🥇 Excellent!"
    elif pct >= 60: return "🥈 Good job!"
    elif pct >= 40: return "🥉 Keep practicing!"
    else:           return "📚 Keep studying!"

def play_quiz(name):
    print("\nChoose a category:")
    categories = list(QUESTIONS.keys()) + ["🎲 Random Mix"]
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat}")

    while True:
        try:
            choice = int(input("\nEnter number: "))
            if 1 <= choice <= len(categories):
                break
        except ValueError:
            pass
        print("Invalid choice.")

    if choice == len(categories):
        all_q = [q for qs in QUESTIONS.values() for q in qs]
        questions = random.sample(all_q, min(10, len(all_q)))
        category = "Random Mix"
    else:
        category = categories[choice - 1]
        questions = random.sample(QUESTIONS[category], len(QUESTIONS[category]))

    try:
        num = int(input(f"How many questions? (1–{len(questions)}): "))
        num = max(1, min(num, len(questions)))
    except ValueError:
        num = len(questions)

    questions = questions[:num]
    score = 0

    print(f"\n🎯 Starting '{category}' quiz — {num} questions. Good luck, {name}!\n")
    time.sleep(1)

    for i, item in enumerate(questions, 1):
        print(f"  Q{i}/{num}: {item['q']}")
        opts = item["options"][:]
        random.shuffle(opts)
        for j, opt in enumerate(opts, 1):
            print(f"    {j}. {opt}")

        start = time.time()
        while True:
            try:
                ans = int(input("  Your answer (1–4): "))
                if 1 <= ans <= 4:
                    break
            except ValueError:
                pass
            print("  Enter a number between 1 and 4.")

        elapsed = round(time.time() - start, 1)

        if opts[ans - 1] == item["answer"]:
            print(f"  ✅ Correct! ({elapsed}s)\n")
            score += 1
        else:
            print(f"  ❌ Wrong! Answer: {item['answer']} ({elapsed}s)\n")

        time.sleep(0.5)

    grade = get_grade(score, num)
    print("=" * 45)
    print(f"  🎉 Quiz Over! {name}'s Score: {score}/{num}")
    print(f"  {grade}")
    print("=" * 45)

    save_score(name, score, num, category)
    return score, num

def main():
    print("=" * 45)
    print("       🧠 BrainBurst — Python Quiz Game")
    print("=" * 45)
    name = input("\nEnter your name: ").strip() or "Player"

    while True:
        print(f"\nHello, {name}! What would you like to do?")
        print("  1. Play Quiz")
        print("  2. View Leaderboard")
        print("  3. Exit")

        choice = input("\nChoose (1/2/3): ").strip()

        if choice == "1":
            play_quiz(name)
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print(f"\n👋 Thanks for playing, {name}! Keep learning!\n")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
