import random
import time


def python_quiz():
    return {
        "Who developed Python?": "guido van rossum",
        "What keyword is used to define a function?": "def",
        "Which loop is used when the number of iterations is unknown?": "while",
        "What function is used to take user input?": "input",
        "What data type is used to store True or False?": "bool"
    }


def ai_quiz():
    return {
        "What does AI stand for?": "artificial intelligence",
        "What does ML stand for?": "machine learning",
        "Which company created ChatGPT?": "openai",
        "What does NLP stand for?": "natural language processing",
        "What is the full form of LLM?": "large language model"
    }


def science_quiz():
    return {
        "What planet is known as the Red Planet?": "mars",
        "What is the chemical symbol of water?": "h2o",
        "What is the center of our solar system?": "sun",
        "What gas do humans breathe in?": "oxygen",
        "What force pulls objects toward Earth?": "gravity"
    }


def play_quiz(questions):

    score = 0
    total_time = 0

    question_list = list(questions.items())
    random.shuffle(question_list)

    for question, answer in question_list:

        print("\n" + "=" * 50)
        print("Question:")
        print(question)

        start_time = time.time()

        user_answer = input("Your Answer: ").lower().strip()

        end_time = time.time()

        time_taken = round(end_time - start_time, 2)
        total_time += time_taken

        if user_answer == answer:
            score += 10
            print("✅ Correct!")
        else:
            print("❌ Wrong!")
            print("Correct Answer:", answer)

        print(f"⏱️ Time Taken: {time_taken} seconds")
        print(f"🎯 Current Score: {score}")

    return score, total_time


def show_result(score, total_time):

    print("\n" + "=" * 50)
    print("                QUIZ REPORT")
    print("=" * 50)

    percentage = (score / 50) * 100
    average_time = total_time / 5

    print(f"🏆 Final Score: {score}/50")
    print(f"📊 Percentage: {percentage:.0f}%")
    print(f"⏱️ Total Time: {total_time:.2f} seconds")
    print(f"⚡ Average Time Per Question: {average_time:.2f} seconds")

    print()

    if percentage >= 90:
        print("🥇 Quiz Champion")

    elif percentage >= 75:
        print("🚀 Advanced Learner")

    elif percentage >= 50:
        print("👍 Good Effort")

    else:
        print("📚 Keep Practicing")


def main():

    print("=" * 50)
    print("            QUIZ MASTER PRO")
    print("=" * 50)

    start = input("Do you want to play the quiz? (yes/no): ")

    if start.lower() != "yes":
        print("Thank you! Have a great day.")
        return

    while True:

        print("\nChoose a Category:")
        print("1. Python Quiz")
        print("2. AI Quiz")
        print("3. Science Quiz")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            score, total_time = play_quiz(python_quiz())

        elif choice == "2":
            score, total_time = play_quiz(ai_quiz())

        elif choice == "3":
            score, total_time = play_quiz(science_quiz())

        else:
            print("❌ Invalid Choice!")
            continue

        show_result(score, total_time)

        again = input("\nDo you want to play again? (yes/no): ")

        if again.lower() != "yes":
            print("\n🎉 Thank you for playing Quiz Master Pro!")
            break


if __name__ == "__main__":
    main()