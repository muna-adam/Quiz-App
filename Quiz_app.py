score = 0

print("Welcome to the quiz!")

while True:
    print("1) Start the quiz")
    print("2) Exit the quiz")

    choice = input("Choose: ")

    if choice == "1":

        print("What keyword is used to create a loop in Python?")
        print("a) repeat")
        print("b) while")
        print("c) loop")

        answer = input("Answer: ")

        if answer == "b":
            print("Correct")
            score += 1
        else:
            print("Wrong")

        print("Which function is used to get input from the user?")
        print("a) print()")
        print("b) input()")
        print("c) get()")

        answer = input("Answer: ")

        if answer == "b":
            print("Correct")
            score += 1
        else:
            print("Wrong")

        print("Which symbol is used for comments in Python?")
        print("a) //")
        print("b) #")
        print("c) <--")

        answer = input("Answer: ")

        if answer == "b":
            print("Correct")
            score += 1
        else:
            print("Wrong")

        print("What keyword is used for conditions in Python?")
        print("a) if")
        print("b) check")
        print("c) when")

        answer = input("Answer: ")

        if answer == "a":
            print("Correct")
            score += 1
        else:
            print("Wrong")

        print("Final Score:", score)

    elif choice == "2":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
