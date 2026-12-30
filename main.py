import datetime

while (True):
    print("====================================")
    print("           PERSONAL DIARY           ")
    print("====================================")
    print("1. Write a new entry\n2. View all entries\n3. Search diary entries\n4. Exit\n")
    task = int(input("Enter the task: "))

    if (task == 1):
        file = open("diary.txt", "a")
        today = datetime.datetime.now()
        formatted = today.strftime("%d-%m-%Y")
        file.write("\n")
        file.write(formatted)
        content = input("Enter your entry: ")
        file.write("\n")
        file.write(content)
        file.write("\n---\n")
        file.close()

    elif (task == 2):
        file = open("diary.txt", "r")
        content = file.read()
        print(content)
        file.close()

    elif (task == 3):
        file = open("diary.txt", "r")
        keyword = input("Enter the keyword you want to search: ").strip()
        keyword = keyword.lower()
        found = False
        if keyword == "":
            print("Please enter a keyword!")
        while True:
            line = file.readline()
            if line == "" and found == False:
                print("Diary has ended and keyword not found")
            if line == "":
                break
            if keyword in line.lower():
                found = True
                print(line) 
        file.close()

    elif (task == 4):
        print("Thank you for coming:)")
        break

    else:
        print("Invalid input")