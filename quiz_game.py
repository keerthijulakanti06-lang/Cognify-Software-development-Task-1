
print("       COGNIFYZ QUIZ GAME    ")
name = input("Enter your name: ")

print("\nWelcome", name, "!")
print("Answer the following questions.")
print("Each correct answer carries 1 mark.\n")

score = 0

# Question 1
print("1. Which language is used for AI?")
print("A. Python")
print("B. HTML")
print("C. CSS")

answer = input("Enter your answer: ").upper()
if answer == "A":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! Correct answer is A.")

# Question 2
print("\n2. Which company developed Python?")
print("A. Microsoft")
print("B. Python Software Foundation")
print("C. Google")

answer = input("Enter your answer: ").upper()

if answer == "B":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! Correct answer is B.")

# Question 3
print("\n3. Which symbol is used for comments in Python?")
print("A. //")
print("B. #")
print("C. @")

answer = input("Enter your answer: ").upper()

if answer == "B":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! Correct answer is B.")

# Question 4
print("\n4. Which function displays output in Python?")
print("A. print()")
print("B. input()")
print("C. type()")

answer = input("Enter your answer: ").upper()

if answer == "A":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! Correct answer is A.")

# Question 5
print("\n5. Which data type stores True or False?")
print("A. String")
print("B. Integer")
print("C. Boolean")

answer = input("Enter your answer: ").upper()

if answer == "C":
    print("Correct answer!")
    score += 1
else:
    print("Wrong answer! Correct answer is C.")

# Final Result

print("           QUIZ RESULT    ")
print("Player Name:", name)
print("Your Score:", score, "/ 5")

if score == 5:
    print("Excellent! Perfect score!")
elif score >= 3:
    print("Good job! Keep learning.")
else:
    print("Keep practicing. You can do it!")

print("\nThank you for playing!")

