import json
import random

DATA_FILE = "flashcards.json"

STARTER_CARDS = [
    {
        "id": 1,
        "subject": "Java",
        "question": "What is JVM?",
        "answer": "Java Virtual Machine; runs Java bytecode on any platform.",
        "attempts": 0,
        "correct": 0,
    },
    {
        "id": 2,
        "subject": "Dbms",
        "question": "What is a Primary Key?",
        "answer": "A unique, non-null identifier for each row in a table.",
        "attempts": 0,
        "correct": 0,
    },
    {
        "id": 3,
        "subject": "Os",
        "question": "What is a Deadlock?",
        "answer": (
            "A state where processes wait forever for resources held by each"
            " other."
        ),
        "attempts": 0,
        "correct": 0,
    },
]


def load_cards():
  try:
    with open(DATA_FILE, "r", encoding="utf-8") as f:
      data = json.load(f)
      return data if data else [c.copy() for c in STARTER_CARDS]
  except Exception:
    return [c.copy() for c in STARTER_CARDS]


def save_cards(cards):
  try:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
      json.dump(cards, f, indent=2)
  except Exception:
    pass


def add_card(cards):
  subject = input("Subject (e.g., Java, DBMS, Python): ").strip().title()
  question = input("Question / Concept: ").strip()
  answer = input("Short Answer: ").strip()

  if not subject or not question or not answer:
    print("All fields are required. Card not saved.")
    return

  next_id = max((c["id"] for c in cards), default=0) + 1
  card = {
      "id": next_id,
      "subject": subject,
      "question": question,
      "answer": answer,
      "attempts": 0,
      "correct": 0,
  }
  cards.append(card)
  save_cards(cards)
  print(f"Saved! (Card ID: {card['id']})")


def view_cards(cards):
  if not cards:
    print("No flashcards saved yet.")
    return

  filter_sub = (
      input("Filter by subject (or press Enter for ALL): ").strip().title()
  )
  filtered = [c for c in cards if not filter_sub or c["subject"] == filter_sub]

  if not filtered:
    print(f"No flashcards found for '{filter_sub}'.")
    return

  print(f"\n--- Flashcards ({len(filtered)}) ---")
  for c in filtered:
    if c["attempts"] > 0:
      pct = int((c["correct"] / c["attempts"]) * 100)
      status = f"{pct}%"
    else:
      status = "New"
    print(f"ID {c['id']} | [{c['subject']}] {c['question']} ({status})")


def take_quiz(cards):
  if not cards:
    print("No flashcards available. Add some first!")
    return

  filter_sub = (
      input("Quiz subject (or press Enter for ALL): ").strip().title()
  )
  pool = [c for c in cards if not filter_sub or c["subject"] == filter_sub]

  if not pool:
    print(f"No cards found for '{filter_sub}'.")
    return

  random.shuffle(pool)
  score = 0

  for c in pool[:5]:
    print(f"\n[{c['subject']}] Q: {c['question']}")
    input("Think of your answer, then press Enter to reveal...")
    print(f"Answer: {c['answer']}")
    ans = input("Did you get it right? (y/n): ").strip().lower()

    c["attempts"] += 1
    if ans == "y":
      c["correct"] += 1
      score += 1

  save_cards(cards)
  print(f"\nQuiz finished! Score: {score}/{len(pool[:5])}")


def show_weak_topics(cards):
  weak = [
      c
      for c in cards
      if c["attempts"] > 0 and (c["correct"] / c["attempts"]) < 0.6
  ]
  if not weak:
    print("No weak topics (<60% accuracy) right now!")
    return

  print("\n--- Weak Topics to Revise ---")
  for c in weak:
    pct = int((c["correct"] / c["attempts"]) * 100)
    print(
        f"ID {c['id']} | [{c['subject']}] {c['question']} ->"
        f" {c['correct']}/{c['attempts']} ({pct}%)"
    )


def delete_card(cards):
  if not cards:
    print("No flashcards to delete.")
    return

  print("\n--- Current Cards ---")
  for c in cards:
    print(f"ID {c['id']} | [{c['subject']}] {c['question']}")

  raw_id = input("Enter Card ID to delete (or 0 to cancel): ").strip()
  if not raw_id.isdigit():
    print("Please enter a valid number.")
    return

  target_id = int(raw_id)
  if target_id == 0:
    print("Cancelled.")
    return

  for i, c in enumerate(cards):
    if c["id"] == target_id:
      removed = cards.pop(i)
      save_cards(cards)
      print(f"Deleted: [{removed['subject']}] {removed['question']}")
      return

  print("Card ID not found.")


def main():
  cards = load_cards()
  while True:
    print("\n=== ExamPulse CLI (BCA Revision Tracker) ===")
    print("1. Add Card   | 2. View Cards | 3. Quick Quiz")
    print("4. Weak List  | 5. Delete Card | 6. Exit")
    choice = input("Choose (1-6): ").strip()

    if choice == "1":
      add_card(cards)
    elif choice == "2":
      view_cards(cards)
    elif choice == "3":
      take_quiz(cards)
    elif choice == "4":
      show_weak_topics(cards)
    elif choice == "5":
      delete_card(cards)
    elif choice == "6":
      print("Goodbye! Keep revising.")
      break
    else:
      print("Please enter a valid option (1-6).")


if __name__ == "__main__":
  main()
  
