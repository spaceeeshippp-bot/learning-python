# Quiz

questions = ['1. What is the brain of a computer?',
             '2. National bird of india?',
             '3. National Animal of India?']

options= ['A. UPS B. CPU C. Monitor D. None',
          'A. Hen B. Tiger C. Gorrrila D. None',
          'A. Lion B. Elephant C. None D. Tiger']
correct= ('B', 'D', 'D')
score= 0
question_num= 0
for q in questions:
    print("\n")
    print(q)
    
    for o in options[question_num]:
        print(o, end="")
    
    print()
    answer= input("What's your answer?: ").upper()
    if answer in correct:
        print('Correct!')
        score+=1
    else:
        print('Incorrect!')
    
    question_num+=1
print(f'Total Score: {score}')
        