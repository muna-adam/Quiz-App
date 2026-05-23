
score = 0
print("kusoo dhawoow su'aalahaan")


while True:
    print("1) start the quiz")
    print("2) exit the quiz")

    choice = input("dooro: ")

    if choice == "1":

        print("What keyword is used to create a loop in Python?")
        print("a) repeat")
        print("b) while")
        print("c) loop")

        dooro_jawaabta = input("jawaab: ")

        if dooro_jawaabta == "b":
            print("Correct")
            score += 1
        else:
            print("Wrong")
        

        print("Which function is used to get input from the user?")
        print("a) print()")
        print("b) input()")
        print("c) get()")

        dooro_jawaabta = input("jawaab: ")

        if dooro_jawaabta == "b":
            print("Correct")
            score += 1
        else:
            print("Wrong")
            

        print("Which symbol is used for comments in Python?")
        print("a) //")
        print("b) #")
        print("c) <--")

        dooro_jawaabta = input("jawaab: ")

        if dooro_jawaabta == "#":
            print("Correct")
            score += 1
        else:
            print("Wrong")
           

        print("What keyword is used for conditions in Python?")
        print("a) if")
        print("b) check")
        print("c) when")

        dooro_jawaabta = input("jawaab: ")

        if dooro_jawaabta == "a":
            print("Correct")
            score += 1
        else:
            print("Wrong")
            
        print("Final Score:", score)

    elif choice == "2":
        print("goodbye")
        break

    else:
        print("invalid choice")
