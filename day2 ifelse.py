percentage = float(input("Enter your percentage: "))
backlog = int(input("Enter number of backlogs: "))

if percentage >= 60 and backlog == 0:
    print("You are eligible for the job.")
else:
    print("Sorry! You need at least 60% and no backlogs to be eligible.")