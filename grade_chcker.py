score = int(input("Enter your score(0-100): "))


if score < 0 or score > 100:
        print("Invalid score! please inter a number between 0 and 100.")
elif score >= 80:
        print("grade: A+")
elif score >= 70:
        print("grade: A")
elif score >= 60:
        print("grade: A-")
elif score >= 50:
        print("grade: B")
else:
        print("grade: Faid")
