def run_quiz():
    """Simple quiz game."""
    print("Welcome to the Artificial Intelligence Quiz!")
    name = input("What's your name? ")
    print(f"Hi {name}, let's begin!\n")

    questions = [
        {"question": "What is the primary goal of Artificial Intelligence?", "options": ["To replace humans", "To enhance decision-making", "To create perfect robots", "To eliminate all errors"], "answer": "B"},
        {"question": "Which of these is a common application of AI?", "options": ["Weather forecasting", "Self-driving cars", "Online shopping", "Video editing"], "answer": "B"},
        {"question": "What does NLP stand for in AI?", "options": ["Natural Learning Process", "Natural Language Processing", "Neural Language Processing", "Non-linear Processing"], "answer": "B"},
        {"question": "What is Machine Learning?", "options": ["A method to learn coding", "A subset of AI focused on pattern recognition", "A tool to build apps", "A type of computer hardware"], "answer": "B"},
        {"question": "Which algorithm is often used for image recognition in AI?", "options": ["Linear Regression", "Convolutional Neural Networks (CNNs)", "Decision Trees", "Random Forest"], "answer": "B"}
    ]

    score = 0
    for i, q in enumerate(questions, start=1):
        print(f"Q{i}. {q['question']}")
        for idx, option in enumerate(q['options'], start=65): 
            print(f"{chr(idx)}. {option}")

        user_answer = input("Your answer: ").strip().upper()
        if user_answer == q['answer']:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was {q['answer']}\n")

    print(f"Your final score is: {score} out of {len(questions)}")
    if score == len(questions):
        print(f"Excellent job, {name}!")
    elif score >=3 :
        print(f"Good effort, {name}!")
    else:
        print(f"Better luck next time, {name}!")

if __name__ == "__main__":
    run_quiz()
