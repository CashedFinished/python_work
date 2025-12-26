# Python Quiz Game

# Ordered and unchangeable
questions = ('How many elements are their in a period table ? : ',
             'Which animal lays the largest eggs ? : ',
             'What is the most abundant gas in Earths atmosphere? : ',
             'How many bones are in the human body ? : ',
             'What planet in the solar system is the hottest ? : ')

options = (("A. 116", "B.117", "C.118", "D.119"),
           ("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
           ("A. Nitrogen", "B. Oxygen", "C. Carbon-Dioxide", "D. Hydrogen"),
           ("A. 206 ", "B. 207", "C. 208", "D. 209"),
           ("A. Mercury ", "B. Venus", "C. Earth", "D. Mars"))

answers = ("C", "D", "A", "A", "B")

# A list for 'guesses' so we'll be able to append to it
guesses = []
score = 0
question_num = 0

# Displays the question & possible answers, corresponding to the question number
for question in questions:
    print(question)
    print("-----------")
    for option in options[question_num]:
        print(option)

# Prompts the user to answer the questions with multiple choice
    guess = input("Enter (A, B , C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT")
    else:
        print("INCORRECT")
        print(f"The correct answer is {answers[question_num]} .")
    question_num += 1

print("-----------")
print("  Results  ")
print("-----------")

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")