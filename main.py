print("welcome to quiz fuckers")

questions = {
    "question1": "What is the capital of France? :",
    "question2": "Who wrote 'Romeo and Juliet'? :",
    "question3": "What is the largest planet in our solar system? :",
    "question4": "Which element has the chemical symbol O? :",
    "question5": "Who was the first President of the United States? :"
}

answers = {
    "answer1": "Paris",
    "answer2": "Shakespeare",
    "answer3": "Jupiter",
    "answer4": "Oxygen",
    "answer5": "George Washington"
}

def quiz():
    score = 0 
    i=0
    
    for i in range(len(questions)):
        input_answer = input(questions[f"question{i+1}"])
        if input_answer.lower() == answers[f"answer{i+1}"].lower():
            score += 1

    print(f"your score is {score} out of {len(questions)}")



if __name__ == "__main__":
    quiz()
