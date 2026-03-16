     #Project - 1

  #Simple Calculator


'''while True:
    number1 = float(input("Enter the first number: "))
    operator = input("Enter the operation you want to perform (+,-,*,/): ")
    number2 = float(input("Enter the second number: "))

    if operator == '+':
        result = number1 + number2
    elif operator == '-':
        result = number1 - number2
    elif operator == '*':
        result = number1 * number2
    elif operator == '/':
        if number2 == 0:
            print("Can't divide by 0")
            continue
        result = number1 / number2
    else:
        print("Invalid operator entered")
        continue

    print(number1, operator, number2, '=', result)'''



       #Project - 2


    #Number Guessing Game


'''import random

num = random.randint(1,100)

attempts = 0

while True :
    guess = int(input('Guess the number (1-100):'))
    if (guess == num):
        print('Correct! You guessed the number')
        break
    elif (guess < num):
        print('Too low')
        attempts=attempts+1
    elif (guess > num):
        print('Too high')
        attempts=attempts+1
print('number of attempts=',attempts+1)  '''





       #Project - 3

    #To-Do List Manager


'''tasks=[]

while True :
    print('1.Add Task')
    print('2.View Task')
    print('3.Delete Task')
    print('4.Exit')

    choice = input ('Enter choice')

    if choice == '1':
        task = input('Enter your Task')
        tasks.append(task)
    
    elif choice == '2':
        for t in tasks:
            print(t)
            
    elif choice == '3':
        task = input('Enter task to delete')
        tasks.remove(task)
        
    elif choice == '4':
        break
            '''
    

     
              