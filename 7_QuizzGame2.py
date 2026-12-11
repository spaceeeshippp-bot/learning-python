# Challenge : Create a quiz game.
# 1. Add 10 questions
questions= (
    ('1. Which language is primarily used for Ai development?'),
    ('2. Which company developed windows?'),
    ('3. What does HTML stands for?'),
    ('4. Which language is used to style web pages?'),
    ('5. Which technology stores data in tables?'),
    ('6. Which company developed Android?'),
    ('7. Which protocol is used for secure web browsing?'),
    ('8. Which language is commonly used for web interactivity?'),
    ('9. Which tool is used to track code changes?'),
    ('10. Which AI chatbot is developed by OpenAI?')
)

options= (
    ('(A). JavaScript (B). Python (C). SQL'),
    ('(A). Sharma Sweets (B). Microsoft (C). Flipkart'),
    ('(A). How To Mark Language (B). How To Mail Longer (C). None'),
    ('(A). CSS (B). Python (C). SQL'),
    ('(A). JavaScript (B). Python (C). SQL'),
    ('(A). Sharma Electronics (B). Xiaomi (C). Google'),
    ('(A). HTTP (B). php (C). HTTPS'),
    ('(A). JavaScript (B). HTML (C). CSS'),
    ('(A). Git (B). GitHUb (C). Both'),
    ('(A). Anthropic Claude (B). ChatGPT (C). ChatBot')
)

question_no= 0
answers= (
    ('B'), ('B'), ('C'), ('A'), ('C'), ('C'), ('C'), ('A'), ('A'), ('B')
)
# 2. Show a msg for wrong answers
for question in questions:
    print()
    print(question)
    for option in options[question_no]:
        print(option)
        
        user= input('Enter your options: ')
        if user in answers:
            print('Correct!')
        else:
            print(f'Incorrect! The correct answer was {answers[question_no]}')
    question_no += 1
# 3. Display the correct answer if user gets the wrong

# 4. Add different difficulty level
# 5. Add a replay option
# 6. Track the highest score