import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_answer(goal: str) -> str:
    """Generate the first answer."""
    if "welcome" in goal.lower():
        return "Welcome to our application."

    return f"Here is an answer for your goal: {goal}"


def improve_answer(answer: str) -> str:
    """Improve the answer by adding warmth and clarity."""
    if "glad" not in answer.lower():
        return answer + " We are glad to have you here."

    if "help" not in answer.lower():
        return answer + " Please let us know how we can help."

    return answer


def check_answer(answer: str) -> tuple[bool, list[str]]:
    """Check the answer and return missing requirements."""
    required_words = ["welcome", "glad", "help"]
    missing_words = [
        word for word in required_words
        if word not in answer.lower()
    ]

    return len(missing_words) == 0, missing_words


def run_loop(goal: str, max_attempts: int = 5) -> str:
    """Generate, check, and improve an answer."""
    answer = generate_answer(goal)

    for attempt in range(1, max_attempts + 1):
        print(f"\nAttempt {attempt}")
        print(f"Current answer: {answer}")

        passed, missing_words = check_answer(answer)

        if passed:
            print("✅ Answer passed the quality check.")
            return answer

        print(f"❌ Missing requirements: {', '.join(missing_words)}")
        answer = improve_answer(answer)

    print("⚠️ Maximum attempts reached.")
    return answer


def main() -> None:
    goal = input("Enter your goal: ").strip()

    if not goal:
        print("❌ Goal cannot be empty.")
        return

    final_answer = run_loop(goal)

    print("\nFinal answer:")
    print(final_answer)


if __name__ == "__main__":
    main()
